import json
import re
import unittest

from scripts.ranking import rank, WEIGHTS
from scripts.research import ROOT


class CollectionTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "data/projects.json").read_text(encoding="utf-8"))

    def test_incomplete(self):
        self.data["projects"][0]["status"] = "candidate"
        with self.assertRaises(ValueError):
            rank(self.data)

    def test_editorial_weights_and_ties(self):
        self.assertEqual(sum(WEIGHTS.values()), 100)
        projects = self.data["projects"]
        for p in projects:
            p.update({k: "fixture" for k, v in p.items() if v is None})
            p.update(status="verified", scores=dict.fromkeys(WEIGHTS, 5))
        projects[0]["scores"].update(creativity=6)
        projects[1]["scores"].update(absurdity=6)
        projects[2]["scores"].update(uselessness=6)
        self.assertEqual(rank(self.data)[:3], [
            (projects[2]["repository"], 5.5), (projects[1]["repository"], 5.15),
            (projects[0]["repository"], 5.15)])

    def test_catalog_links(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        desk = (ROOT / "data/review.md").read_text(encoding="utf-8")
        for p in self.data["projects"]:
            self.assertIn(f"[{p['repository']}]({p['url']})", readme)
            self.assertRegex(desk, re.escape(p["url"]) + r"/tree/[a-f0-9]{40}\)")
        for doc in ["README.md", "CONTRIBUTING.md", "data/review.md"]:
            path = ROOT / doc
            for link in re.findall(r"\]\(([^)#]+)", path.read_text(encoding="utf-8")):
                if not link.startswith("https://"):
                    self.assertTrue((path.parent / link).exists(), link)
