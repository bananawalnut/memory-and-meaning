"""Build the offline edition from the repository's Markdown, figures and labs."""
import argparse
import re
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

import markdown
from bs4 import BeautifulSoup, Comment

from library import build_library, github_slug, slug

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "reader/index.html"
CHAPTERS = [
    ("start", "Start here", "course/start-here.md"),
    ("syllabus", "Syllabi and starting points", "course/README.md"),
    ("research", "Research programme", "research/programme.md"),
    ("figures", "Four experiments", "course/illustrations.md"),
    ("core", "Weekly syllabus", "course/common-core.md"),
    ("studios", "Studios & capstone", "course/studios-and-capstone.md"),
    ("labs", "Practical guide", "course/practical-guide.md"),
    ("library", "Resource library", "resources/README.md"),
    ("answers", "Answer book", "course/answer-book.md"),
]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def fragment(html):
    return BeautifulSoup(html, "html.parser")


def add_lesson(heading, answers):
    label = heading.get_text()
    code, title = label.split(" · ", 1)
    answer = answers.pop(label)
    heading["id"] = f"week-{code}"
    heading["class"] = "lesson"
    heading.clear()
    heading.append(fragment(f'<span class="code">{code}</span> {escape(title)}'))
    study = heading.find_next_sibling()
    if study.name != "p" or not study.get_text().startswith("Study"):
        raise ValueError(f"Expected reading list after {code}")
    study["class"] = "reading"
    task = study.find_next_sibling()
    if task.name != "p":
        raise ValueError(f"Expected exercise after {code}")
    task.insert_after(fragment(
        '<details class="key"><summary>Check your work</summary>'
        f'<p>{escape(answer)}</p></details>'
    ))


def add_lab(heading):
    number = heading.get_text()[4:6]
    heading["id"] = f"lab-{number}"
    script, = (ROOT / "labs").glob(f"{number}_*.py")
    label = script.name
    code = read(script)
    if number == "00":
        label += " and pilot.tsv"
        code += "\n\n" + read("labs/pilot.tsv")
    next_heading = heading.find_next_sibling(["h2", "h3"])
    next_heading.insert_before(fragment(
        f'<details class="key source"><summary>Inspect {escape(label)}</summary>'
        f'<pre><code>{escape(code)}</code></pre></details>'
    ))


def add_figures(doc):
    for comment in doc.find_all(string=lambda s: isinstance(s, Comment)):
        match = re.fullmatch(r"figure: ([a-z-]+)", comment.strip())
        if match:
            source = read(f"figures/{match[1]}.html")
            comment.replace_with(fragment(f"<figure>{source}</figure>"))


def chapter(section, name, path, answers, library):
    doc = fragment(markdown.markdown(
        library if section == "library" else read(path),
        extensions=["tables", "fenced_code", "sane_lists"]
    ))
    # Keep the GitHub heading text before lesson codes are restyled.
    headings = [(h, h.get_text()) for h in doc.select("h1, h2, h3")]
    # Capture only source links. The generated navigation already uses reader IDs.
    source_links = [] if section == "library" else doc.select("a[href]")
    doc.h1["id"] = section
    if section == "core":
        name = "Core lessons"
    links = [f'<a class="mainlink" href="#{section}">{escape(name)}</a>']
    for heading in doc.find_all("h2"):
        text = heading.get_text()
        heading["id"] = f"{section}-{slug(text)}"
        if section == "syllabus" and " · " in text and text.startswith(("Term ", "Studio ")):
            continue
        if section not in ("start", "answers"):
            if section == "core" and text.startswith("Term"):
                text = text.split(" · ")[-1]
            links.append(f'<a href="#{heading["id"]}">{escape(text)}</a>')

    for heading in doc.find_all("h3"):
        label = heading.get_text()
        if section in ("core", "studios") and re.match(r"^[A-Z]\d+ · ", label):
            add_lesson(heading, answers)
        elif section == "labs" and label.startswith("Lab "):
            add_lab(heading)
        elif section == "answers" and label.endswith(".py"):
            heading["id"] = f"run-{label[:2]}"
        else:
            heading["id"] = f"{section}-{slug(label)}"

    targets = {path: section}
    for heading, text in headings:
        targets[f"{path}#{github_slug(text)}"] = heading["id"]

    if section == "start":
        doc.h1.insert_after(fragment(
            '<div class="feature"><a href="#syllabus">Syllabi and starting points</a>'
            '<a href="#research">Research questions</a>'
            '<a href="#figures">Four experiments</a><a href="#core">Core lessons</a>'
            '<a href="#labs">Run a lab</a>'
            '<a href="#library">Resource library</a></div>'
        ))
    if section == "library":
        doc.h1.insert_after(fragment(
            '<div class="search" hidden><label for="find-work">Search the library</label>'
            '<input id="find-work" type="search" placeholder="Title, author or week code">'
            '<button type="button">Clear</button><output for="find-work" aria-live="polite">'
            '</output></div>'
        ))
    if section == "figures":
        add_figures(doc)
    if section == "labs":
        index = "".join(f'<a href="#{h["id"]}">{h["id"][4:]}</a>'
                        for h in doc.select('h3[id^="lab-"]'))
        doc.find("h2", string="Lab sequence").insert_after(
            fragment(f'<div class="labindex">{index}</div>')
        )
    for table in doc.find_all("table"):
        if section == "syllabus":
            table["class"] = "weeks" if table.th.get_text() == "Week" else "routes"
            for row in table.select("tbody tr"):
                for cell, title in zip(row.find_all("td"), table.thead.find_all("th")):
                    cell["data-label"] = title.get_text()
        table.wrap(doc.new_tag("div", attrs={"class": "tablebox", "tabindex": "0"}))

    nav = '<div class="navpart">' + "".join(links) + "</div>"
    return nav, doc, targets, source_links


def render_chapters(answers, library):
    # Resolve relative Markdown links only after all destination IDs are known.
    chapters = [chapter(*item, answers, library) for item in CHAPTERS]
    targets = {key: value for _, _, lookup, _ in chapters for key, value in lookup.items()}
    articles = []
    for (_, _, path), (_, doc, _, source_links) in zip(CHAPTERS, chapters, strict=True):
        for link in source_links:
            href = link["href"]
            url = urlsplit(href)
            if url.scheme or url.netloc:
                continue
            target = str(Path(path).parent / url.path) if url.path else path
            if url.fragment:
                target += "#" + url.fragment
            if target not in targets:
                raise ValueError(f"Unresolved link {href} in {path}")
            link["href"] = "#" + targets[target]
        back = '<p class="return"><a href="#contents">Contents ↑</a></p>'
        articles.append(f"<article>{doc}{back}</article>")
    return [part[0] for part in chapters], articles


def build():
    pairs = re.findall(r"^\*\*([A-Z]\d+ · .+?)\*\*  (.+)$",
                       read("course/answer-book.md"), re.MULTILINE)
    answers = dict(pairs)
    if len(answers) != len(pairs):
        raise ValueError("Duplicate answer keys")
    library, outputs = build_library(ROOT, CHAPTERS)
    nav, articles = render_chapters(answers, library)
    if answers:
        raise ValueError(f"Unused answers: {list(answers)}")
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Memory and Meaning · Research programme &amp; course</title>
<style>{read("tools/reader.css")}</style>
</head>
<body>
<div class="cover">
<nav id="contents" aria-label="Contents">
<div class="book">Memory &amp; Meaning</div>
{"".join(nav)}
</nav>
<main>{"".join(articles)}</main>
</div>
<script>{read("tools/library.js")}</script>
</body>
</html>
"""
    doc = fragment(html)
    ids = [el["id"] for el in doc.select("[id]")]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate element IDs")
    for link in doc.select('a[href^="#"]'):
        if link["href"][1:] not in ids:
            raise ValueError(f'Broken internal link {link["href"]}')
    for selector, count in [("h3.lesson", 152), ("details.source", 13), ("figure", 4)]:
        if len(doc.select(selector)) != count:
            raise ValueError(f"Expected {count} elements matching {selector}")
    outputs[OUTPUT] = html
    return outputs


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify the checked-in edition")
    args = parser.parse_args()
    for path, content in build().items():
        target = path.relative_to(ROOT)
        if args.check:
            if not path.exists() or read(path) != content:
                raise SystemExit(f"{target} is out of date. Run tools/build_reader.py.")
            print(f"Verified {target}")
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_text(content, encoding="utf-8", newline="\n")
            print(f"Built {target}")
