"""Check course navigation and the relationship between weeks and lesson codes."""
import unittest
from urllib.parse import urldefrag

import markdown
from bs4 import BeautifulSoup

from build_reader import ROOT
from library import github_slug


def document(path):
    source = path.read_text(encoding="utf-8")
    return BeautifulSoup(markdown.markdown(source, extensions=["tables", "fenced_code"]),
                         "html.parser")


class SyllabusTests(unittest.TestCase):
    def test_local_links(self):
        paths = [ROOT / "README.md", *sorted((ROOT / "course").glob("*.md"))]
        anchors = {path: {github_slug(h.get_text()) for h in document(path).select("h1,h2,h3")}
                   for path in paths}
        for path in paths:
            for link in document(path).select("a[href]"):
                href = link["href"]
                if href.startswith(("https:", "http:")):
                    continue
                filename, fragment = urldefrag(href)
                target = (path.parent / filename).resolve() if filename else path
                self.assertTrue(target.exists(), f"{path.name} → {href}")
                if fragment:
                    self.assertIn(fragment, anchors[target], f"{path.name} → {href}")

    def test_weekly_tables(self):
        syllabus = document(ROOT / "course/README.md")
        tables = [table for table in syllabus.select("table") if table.th.text == "Week"]
        expected = [[f"P{i:02}" for i in range(1, 9)]]
        expected += [[f"W{i:02}" for i in range(start, start + 12)]
                     for start in range(1, 85, 12)]
        expected += [[f"{studio}{i:02}" for i in range(1, 13)] for studio in "ABCD"]
        expected += [[f"C{i}" for i in range(97, 109)]]
        for index, (table, codes) in enumerate(zip(tables, expected, strict=True)):
            for offset, (row, code) in enumerate(zip(table.select("tbody tr"), codes, strict=True)):
                week, lesson, task = row.select("td")
                link = lesson.a["href"]
                if index < 8:
                    self.assertEqual(week.text, code)
                    self.assertTrue(link.startswith(f"common-core.md#{code.lower()}--"))
                else:
                    self.assertEqual(int(week.text), (97 if index == 12 else 85) + offset)
                    self.assertTrue(lesson.text.startswith(code + " · "))
                    self.assertTrue(link.startswith(f"studios-and-capstone.md#{code.lower()}--"))
                self.assertTrue(task.text.strip())
        lab_ids = {link.text for link in syllabus.select('a[href*="practical-guide.md#lab-"]')}
        self.assertEqual(lab_ids, {f"Lab {i:02}" for i in range(13)})

    def test_reader_destination_for_each_lesson(self):
        doc = BeautifulSoup((ROOT / "reader/index.html").read_text(encoding="utf-8"),
                            "html.parser")
        targets = [link["href"] for link in doc.select("table.weeks td:nth-child(2) a")]
        lessons = ["#" + h["id"] for h in doc.select("h3.lesson")]
        self.assertEqual(targets, lessons)
        self.assertEqual(len(targets), 152)
        self.assertFalse(doc.select('a[href*=".md#"]'))
