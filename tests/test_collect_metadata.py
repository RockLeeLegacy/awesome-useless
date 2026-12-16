import io
import json
import unittest
from unittest.mock import patch
from scripts.collect_metadata import collect

class CollectorTests(unittest.TestCase):
    def setUp(self):
        self.raw = {"full_name": "example/project", "stargazers_count": 12,
                    "forks_count": 3, "language": "Python", "license": {"spdx_id": "MIT"},
                    "archived": False, "disabled": False, "pushed_at": "2026-01-01T00:00:00Z",
                    "default_branch": "main"}

    def fetch(self):
        with patch("urllib.request.urlopen", return_value=io.BytesIO(json.dumps(self.raw).encode())):
            return collect("example/project")

    def test_metadata(self):
        result = self.fetch()
        self.assertEqual((result["stars"], result["forks"], result["license"]), (12, 3, "MIT"))
        self.assertIn("observed_at", result)

    def test_missing_license(self):
        self.raw["license"] = None
        self.assertIsNone(self.fetch()["license"])

    def test_identity_mismatch(self):
        self.raw["full_name"] = "other/project"
        with self.assertRaises(ValueError):
            self.fetch()
