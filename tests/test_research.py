import copy
import json
import unittest
from scripts.research import ROOT, validate, render

class ResearchTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "data/projects.json").read_text(encoding="utf-8"))

    def test_database(self):
        validate(self.data)

    def test_duplicate(self):
        self.data["projects"].append(copy.deepcopy(self.data["projects"][0]))
        with self.assertRaises(ValueError):
            validate(self.data)

    def test_incomplete_verified(self):
        self.data["projects"][0]["status"] = "verified"
        self.data["projects"][0]["scores"] = None
        with self.assertRaises(ValueError):
            validate(self.data)

    def test_ledger(self):
        self.assertEqual(render(self.data), (ROOT / "data/research.md").read_text(encoding="utf-8"))

    def test_table(self):
        rows = [line for line in render(self.data).splitlines() if line.startswith("|")]
        self.assertEqual(len(rows), len(self.data["projects"]) + 2)
        self.assertTrue(all(row.count("|") == 6 for row in rows))
