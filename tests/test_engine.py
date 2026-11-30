import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from scripts.acquire import discover, inspect_repo
from scripts.resolve_skill import resolve

ITEM = {"full_name": "example/skills", "default_branch": "main",
        "license": {"spdx_id": "MIT"}, "stargazers_count": 10}
def fake(path, params=None):
    if path == "/search/repositories":
        return {"items": [ITEM]}
    if "/commits/" in path:
        return {"sha": "a" * 40}
    return {"tree": [{"path": "skills/demo/SKILL.md", "mode": "100644", "type": "blob", "size": 100},
                     {"path": "bad/SKILL.md", "mode": "120000", "type": "blob", "size": 100}]}

class EngineTests(unittest.TestCase):
    def test_discovery_deduplicates_and_quarantines(self):
        report = discover(5, fake)
        self.assertEqual(len(report["candidates"]), 1)
        c = report["candidates"][0]
        self.assertEqual(c["status"], "quarantined")
        self.assertEqual(c["skill_paths"], ["skills/demo/SKILL.md"])
        self.assertTrue(c["license_screen"])

    def test_unlicensed_never_approved(self):
        c = inspect_repo(dict(ITEM, license=None), fake)
        self.assertFalse(c["license_screen"])
        self.assertEqual(c["status"], "quarantined")

    def test_private_rejected(self):
        self.assertIsNone(inspect_repo(dict(ITEM, private=True), fake))

    def test_partial_failure(self):
        def broken(*args): raise TimeoutError()
        self.assertEqual(discover(5, broken)["status"], "partial")

    def test_resolver_candidate_and_integrity(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            path = root / "skills/demo/SKILL.md"
            path.parent.mkdir(parents=True)
            path.write_text("demo")
            item = {"name": "demo", "path": "skills/demo/SKILL.md", "status": "candidate", "version": "0.1"}
            catalog = root / "catalog.json"
            def save(): catalog.write_text(json.dumps({"skills": [item]}))
            save()
            with self.assertRaises(ValueError): resolve("demo", root)
            self.assertEqual(resolve("demo", root, True)["content"], "demo")
            item.update(status="approved", sha256=hashlib.sha256(b"demo").hexdigest(), evaluation="reviewed fixture")
            save()
            self.assertEqual(resolve("demo", root)["status"], "approved")
            path.write_text("tampered")
            with self.assertRaises(ValueError): resolve("demo", root)
            with self.assertRaises(ValueError): resolve("../demo", root)

if __name__ == "__main__":
    unittest.main()
