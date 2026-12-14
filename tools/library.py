"""Index the course references and build reading lists without network requests."""
from collections import Counter, defaultdict
from html import escape
import json
import re
from urllib.parse import urlsplit

import markdown
from bs4 import BeautifulSoup

BASE = "https://github.com/bananawalnut/memory-and-meaning"
GROUPS = [
    ("Papers and thesis", ("Paper", "Thesis")),
    ("Courses", ("Course",)),
    ("Lectures and class sessions", ("Lecture",)),
    ("Tutorials", ("Tutorial",)),
    ("Books and readings", ("Book", "Reading")),
    ("Exercises", ("Practice",)),
    ("Data, models and code", ("Data", "Model", "Code")),
    ("Guides and documentation", ("Guide",)),
]


def urls(work):
    return [work["url"], *work.get("sameAs", [])]


def validate(works):
    by_url = {}
    ids = set()
    genres = {item for _, group in GROUPS for item in group}
    for work in works:
        key = work["@id"]
        if key in ids or not re.fullmatch(re.escape(BASE) + r"#ref-[0-9]{4,}", key):
            raise ValueError(f"Invalid or duplicate resource ID {key}")
        ids.add(key)
        if not work["name"].strip() or not work["@type"] or work["genre"] not in genres:
            raise ValueError(f"Incomplete record {key}")
        for url in urls(work):
            parsed = urlsplit(url)
            if parsed.scheme != "https" or not parsed.hostname or parsed.username:
                raise ValueError(f"Expected public HTTPS link for {key}")
            if url in by_url:
                raise ValueError(f"Duplicate URL {url}")
            by_url[url] = key
    return by_url


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def github_slug(title):
    return re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")


def section_info(section, name, path, heading):
    """Return a display label, a repository location and a reader destination."""
    if heading is None:
        return name, path, section
    title = heading.get_text()
    github = github_slug(title)
    anchor = f"{section}-{slug(title)}"
    label = title.split(" · ")[0]
    if re.fullmatch(r"[A-Z]\d{2,3}", label):
        anchor = "week-" + label
    elif label.startswith("Lab "):
        anchor = "lab-" + label[4:6]
    elif heading.name == "h3":
        return section_info(section, name, path, heading.find_previous_sibling("h2"))
    elif label.startswith("Term "):
        label += " overview"
    return label, f"{path}#{github}", anchor


def collect(root, chapters, by_url):
    """Use the order of first citation within a lesson, including required links."""
    uses = defaultdict(list)
    lists = {}
    for section, name, path in chapters:
        if section == "library":
            continue
        source = (root / path).read_text(encoding="utf-8")
        doc = BeautifulSoup(markdown.markdown(source, extensions=["tables", "fenced_code"]),
                            "html.parser")
        heading = None
        for el in doc.select("h2, h3, a[href]"):
            if el.name != "a":
                heading = el
                continue
            url = el["href"]
            if url.startswith(BASE + "/archive/") or not url.startswith(("http:", "https:")):
                continue
            if url not in by_url:
                raise ValueError(f"Catalogue entry missing for {url} in {path}")
            work_id = by_url[url]
            where = section_info(section, name, path, heading)
            label, target, anchor = where
            if where in uses[work_id]:
                continue
            uses[work_id].append(where)
            reading = lists.setdefault(anchor, {
                "@id": f"{BASE}#list-{anchor}",
                "@type": "ItemList",
                "name": f"{name} · {heading.get_text()}" if heading else name,
                "url": f"{BASE}/blob/main/{target}",
                "itemListElement": [],
            })
            items = reading["itemListElement"]
            items.append({"@type": "ListItem", "position": len(items) + 1,
                          "item": {"@id": work_id}})
    return uses, list(lists.values())


def byline(work):
    names = [a["name"] for a in work.get("author", [])]
    if not names:
        return work["genre"]
    authors = " & ".join(names) if len(names) <= 2 else names[0] + " et al."
    return f"{authors} ({work['datePublished']})"


def alternate(url):
    if "#page=" in url:
        return "p. " + url.split("#page=")[1]
    if "/pdf/" in url or url.endswith(".pdf"):
        return "PDF"
    host = urlsplit(url).hostname
    return {"arxiv.org": "HTML", "pubmed.ncbi.nlm.nih.gov": "PubMed",
            "doi.org": "DOI", "www.sciencedirect.com": "Journal",
            "api.datacite.org": "DataCite record"}.get(host, host)


def row(work, places, offline):
    title = escape(work["name"]).replace("|", "&#124;")
    links = [f'[{title}]({work["url"]})']
    if offline:
        names = [a["name"] for a in work.get("author", [])]
        terms = [*names, *work.get("identifier", []), work.get("keywords", "")]
        links[0] += f'<span hidden data-search="{escape(" ".join(terms))}"></span>'
    links.extend(f"[{alternate(u)}]({u})" for u in work.get("sameAs", []))
    locations = []
    for label, path, fragment in places:
        target = "#" + fragment if offline else "../" + path
        locations.append(f"[{label}]({target})")
    return "| " + " | ".join([" · ".join(links), escape(byline(work)),
                               ", ".join(locations) or "Further reading"]) + " |"


def render(works, uses, offline):
    counts = Counter(w["genre"] for w in works)
    parts = [
        "# Resource library",
        f"Browse **{len(works)} resources**, including **{counts['Paper']} papers**, "
        f"**{counts['Thesis']} thesis** and **{counts['Lecture']} lectures and class sessions**. "
        "Follow a title to its source or a week code back to the lesson. "
        "Further reading includes material beyond the assigned lessons.",
        "Dates refer to the listed edition, preprint or conference. "
        "Hosted material may require access through the publisher. "
        "Alternate links lead to the same work.",
    ]
    if not offline:
        parts += [" · ".join(f"[{title}](#{slug(title)})" for title, _ in GROUPS),
                  "[Catalogue](catalog.jsonld) · [Ordered readings](reading-lists.jsonld) "
                  "· [How to add a source](../tools/README.md)"]
    for title, genres in GROUPS:
        records = [w for w in works if w["genre"] in genres]
        parts.append("## " + title)
        groups = sorted({w.get("keywords", "") for w in records})
        for subject in groups:
            if subject:
                parts.append("### " + subject)
            group = [w for w in records if w.get("keywords", "") == subject]
            group.sort(key=lambda w: (w.get("datePublished", ""), w["name"].casefold()))
            table = ["| Source | Credit or type | Used in |", "| --- | --- | --- |"]
            table.extend(row(w, uses[w["@id"]], offline) for w in group)
            parts.append("\n".join(table))
    return "\n\n".join(parts) + "\n"


def build_library(root, chapters):
    data = json.loads((root / "resources/catalog.jsonld").read_text(encoding="utf-8"))
    works = data["@graph"]
    by_url = validate(works)
    uses, lists = collect(root, chapters, by_url)
    manifest = {"@context": data["@context"], "@graph": lists}
    files = {
        root / "resources/README.md": render(works, uses, False),
        root / "resources/reading-lists.jsonld": json.dumps(
            manifest, ensure_ascii=False, indent=2) + "\n",
    }
    return render(works, uses, True), files
