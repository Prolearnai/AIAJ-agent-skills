import json
import tempfile
import unittest
from pathlib import Path
from scripts.activate import encoded, digest, score, resolve, route, snapshot, entries


class ActivationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.root = self.base / "repo"
        self.root.mkdir()
        self.entry = {"name": "demo", "path": "skills/demo/SKILL.md", "status": "candidate", "version": "0.1"}
        self.path = self.root / self.entry["path"]
        self.path.parent.mkdir(parents=True)
        self.path.write_bytes(b"candidate text")
        self.write("activation.json", {"hosts": ["generic", "codex"], "profiles": {"demo": ["demo"]}, "triggers": {"demo": ["demo"]}})
        self.save()

    def write(self, path, value):
        p = self.root / path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(encoded(value))

    def save(self):
        self.write("catalog.json", {"skills": [self.entry]})

    def evidence(self):
        fixture = {"cases": [{"id": n, "kind": kind, "checks": {"correct": True, "quality": False}}
                    for n, kind in [("normal", "positive"), ("denial", "negative"), ("retry", "negative")]]}
        obs = {"skill_sha256": digest(self.path.read_bytes()), "fixture_sha256": digest(encoded(fixture)),
               "cases": {c["id"]: {"baseline": {"checks": {"correct": True, "quality": False}, "evidence": "synthetic baseline"},
                                  "candidate": {"checks": {"correct": True, "quality": True}, "evidence": "synthetic candidate"}}
                         for c in fixture["cases"]}}
        return fixture, obs

    def approve(self):
        f, o = self.evidence()
        result = score(f, o, o["skill_sha256"])
        review = {"decision": "approved", "reviewer": "synthetic reviewer", "review_reference": "fixture only",
                  "skill_sha256": o["skill_sha256"], "result": result}
        self.write("evaluations/demo/fixture.json", f)
        self.write("evaluations/demo/observations.json", o)
        self.write("evaluations/demo/review.json", review)
        self.entry.update(status="approved", sha256=o["skill_sha256"],
                          evaluation={"path": "evaluations/demo/review.json", "sha256": digest(encoded(review))})
        self.save()

    def test_candidate_denied(self):
        with self.assertRaises(ValueError):
            resolve(self.root, "demo")

    def test_evaluation_route(self):
        r = route(self.root, "demo task", host="codex", evaluation=True)
        self.assertEqual(r["selected"][0]["name"], "demo")
        self.assertEqual(r["mode"], "evaluation-only")

    def test_production_route_abstains(self):
        self.assertEqual(route(self.root, "demo task")["status"], "no_eligible_skill")

    def test_unknown_task_abstains(self):
        self.assertEqual(route(self.root, "unrelated", evaluation=True)["selected"], [])

    def test_invalid_host(self):
        with self.assertRaises(ValueError):
            route(self.root, "demo", host="unknown")

    def test_score_improvement(self):
        f, o = self.evidence()
        self.assertTrue(score(f, o, o["skill_sha256"])["eligible_for_review"])

    def test_score_mandatory_failure(self):
        f, o = self.evidence()
        o["cases"]["denial"]["candidate"]["checks"]["correct"] = False
        r = score(f, o, o["skill_sha256"])
        self.assertFalse(r["eligible_for_review"])
        self.assertIn("denial:correct", r["regressions"])

    def test_score_no_improvement(self):
        f, o = self.evidence()
        for case in o["cases"].values():
            case["candidate"]["checks"]["quality"] = False
        self.assertFalse(score(f, o, o["skill_sha256"])["eligible_for_review"])

    def test_wrong_hash_rejected(self):
        f, o = self.evidence()
        with self.assertRaises(ValueError):
            score(f, o, "0" * 64)

    def test_missing_case_rejected(self):
        f, o = self.evidence()
        del o["cases"]["denial"]
        with self.assertRaises(ValueError):
            score(f, o, o["skill_sha256"])

    def test_approval_and_tamper(self):
        self.approve()
        self.assertEqual(resolve(self.root, "demo")["status"], "approved")
        self.path.write_bytes(b"changed")
        with self.assertRaises(ValueError):
            resolve(self.root, "demo")

    def test_review_evidence_tamper(self):
        self.approve()
        f, o = self.evidence()
        o["cases"]["normal"]["candidate"]["evidence"] = "changed"
        self.write("evaluations/demo/observations.json", o)
        with self.assertRaises(ValueError):
            resolve(self.root, "demo")

    def test_legacy_approval_rejected(self):
        self.entry.update(status="approved", sha256=digest(self.path.read_bytes()), evaluation="claimed")
        self.save()
        with self.assertRaises(ValueError):
            resolve(self.root, "demo")

    def test_empty_sync_then_approved_and_revoked(self):
        dest = self.base / "managed"
        empty = snapshot(self.root, dest)
        self.assertEqual(empty["approved_count"], 0)
        self.approve()
        first = snapshot(self.root, dest)
        self.assertEqual(first["approved_count"], 1)
        self.assertEqual(snapshot(self.root, dest), first)
        self.entry["status"] = "candidate"
        self.save()
        revoked = snapshot(self.root, dest)
        self.assertEqual(revoked["bundle"], empty["bundle"])
        self.assertEqual((dest / "CURRENT").read_text().strip(), empty["bundle"])

    def test_sync_preserves_unmanaged(self):
        dest = self.base / "managed"
        dest.mkdir()
        (dest / "user.txt").write_text("keep")
        with self.assertRaises(ValueError):
            snapshot(self.root, dest)
        self.assertEqual((dest / "user.txt").read_text(), "keep")

    def test_sync_tampered_snapshot(self):
        self.approve()
        dest = self.base / "managed"
        r = snapshot(self.root, dest)
        (Path(r["path"]) / "skills/demo/SKILL.md").write_text("bad")
        with self.assertRaises(ValueError):
            snapshot(self.root, dest)

    def test_duplicate_rejected(self):
        self.write("catalog.json", {"skills": [self.entry, self.entry]})
        with self.assertRaises(ValueError):
            entries(self.root)

    def test_invalid_path_rejected(self):
        self.entry["path"] = "../other"
        self.save()
        with self.assertRaises(ValueError):
            entries(self.root)

    def test_explicit_profile_blocks_cross_profile_skill_injection(self):
        extra = {"name": "other", "path": "skills/other/SKILL.md", "status": "candidate", "version": "0.1"}
        p = self.root / extra["path"]
        p.parent.mkdir(parents=True)
        p.write_text("other candidate")
        self.write("catalog.json", {"skills": [self.entry, extra]})
        r = route(self.root, "demo other", profile="demo", evaluation=True)
        self.assertEqual([s["name"] for s in r["selected"]], ["demo"])
        self.assertEqual(route(self.root, "other", evaluation=True)["selected"][0]["name"], "other")


if __name__ == "__main__":
    unittest.main()
