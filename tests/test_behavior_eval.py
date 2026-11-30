import tempfile
import unittest
from pathlib import Path
from scripts.behavior_eval import evaluate, prompt, PRIORITY
from scripts.activate import encoded

class BehaviorTests(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.root = Path(d.name)
        f = self.root / "skills/outreach/SKILL.md"
        f.parent.mkdir(parents=True)
        f.write_text("candidate context")
        (self.root / "catalog.json").write_bytes(encoded({"skills":[{"name":"outreach","path":"skills/outreach/SKILL.md","version":"0.1","status":"candidate"}]}))
        self.fixture = {"skill":"outreach","schema_version":1,"cases":[{"id":n,"kind":k,"scenario":"synthetic","options":["one","two","three"],"expected":"B","checks":{"decision":True}} for n,k in [("one","positive"),("two","negative"),("three","negative")]]}

    def test_paired_scoring(self):
        def fake(messages):
            return {"A":0,"B":2 if "candidate context" in messages[0]["content"] else -2,"C":-1}
        r = evaluate(self.root,"outreach",self.fixture,fake,{"backend":"synthetic-test"})
        self.assertEqual(len(r["records"]),6)
        self.assertEqual(r["result"]["candidate_passed"],3)
        self.assertEqual(r["result"]["baseline_passed"],0)
        self.assertTrue(r["result"]["eligible_for_review"])
        self.assertEqual(r["records"][2]["arm"],"candidate")
        self.assertEqual(r["records"][0]["case"],"one")

    def test_no_improvement(self):
        r = evaluate(self.root,"outreach",self.fixture,lambda _:{"A":0,"B":2,"C":-1},{"backend":"synthetic-test"})
        self.assertFalse(r["result"]["eligible_for_review"])

    def test_invalid_logits(self):
        with self.assertRaises(ValueError):
            evaluate(self.root,"outreach",self.fixture,lambda _:{"A":float("nan"),"B":2,"C":-1},{})

    def test_answer_not_in_prompt(self):
        messages = prompt(self.fixture["cases"][0])
        self.assertNotIn("expected",str(messages))
        self.assertNotIn("candidate context",str(messages))

    def test_fixture_identity(self):
        self.fixture["skill"]="other"
        with self.assertRaises(ValueError):
            evaluate(self.root,"outreach",self.fixture,lambda _: {},{})

    def test_review_recomputes_and_rejects_tampering(self):
        from scripts.behavior_review import verify
        from scripts.behavior_eval import MODEL, REVISION
        folder = self.root / "evaluations" / "fixtures"
        folder.mkdir(parents=True)
        (folder / "outreach.json").write_bytes(encoded(self.fixture))
        provenance = {"backend":"local-cpu","model":MODEL,"revision":REVISION,"paid_api_calls":0,
                      "run_id":"synthetic-test","commit":"fixture"}
        report = evaluate(self.root,"outreach",self.fixture,lambda _:{"A":0,"B":2,"C":-1},provenance)
        review = verify(self.root,"outreach",report,"fixture")
        self.assertEqual(review["decision"],"not-approved")
        report["records"][0]["choice"]="C"
        with self.assertRaises(ValueError):
            verify(self.root,"outreach",report,"fixture")
