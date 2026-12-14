"""Offline regression checks for the public catalogue and its reading lists."""
import json
import unittest

from build_reader import CHAPTERS, ROOT
from library import BASE, build_library, collect, validate


class LibraryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.works = json.loads((ROOT / "resources/catalog.jsonld").read_text(
            encoding="utf-8"))["@graph"]

    def test_reference_order_and_identity(self):
        by_url = validate(self.works)
        uses, lists = collect(ROOT, CHAPTERS, by_url)
        self.assertEqual(len(lists), len({node["@id"] for node in lists}))
        for reading in lists:
            items = reading["itemListElement"]
            ids = [element["item"]["@id"] for element in items]
            self.assertEqual(len(ids), len(set(ids)))
            self.assertTrue(set(ids) <= uses.keys())
            self.assertEqual([e["position"] for e in items], list(range(1, len(ids) + 1)))
        work = by_url["https://arxiv.org/abs/2008.06996"]
        self.assertEqual(work, by_url["https://arxiv.org/pdf/2008.06996"])
        self.assertIn("week-W56", [section for _, _, section in uses[work]])

    def test_duplicate_id_and_alias_rejected(self):
        first = self.works[0]
        with self.assertRaisesRegex(ValueError, "duplicate resource ID"):
            validate([first, first])
        alias = dict(first, **{"@id": BASE + "#ref-99999", "url": "https://example.org/",
                              "sameAs": [first["url"]]})
        with self.assertRaisesRegex(ValueError, "Duplicate URL"):
            validate([first, alias])

    def test_missing_source_rejected(self):
        with self.assertRaisesRegex(ValueError, "Catalogue entry missing"):
            collect(ROOT, CHAPTERS, {})

    def test_generated_lists_and_index_are_current(self):
        _, files = build_library(ROOT, CHAPTERS)
        for file, expected in files.items():
            self.assertEqual(file.read_text(encoding="utf-8"), expected)
