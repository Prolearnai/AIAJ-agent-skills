import tempfile
import unittest
from pathlib import Path
from scripts.activate import encoded,digest
from scripts.structured_eval import evaluate,MODEL,REVISION
from scripts.stage_structured_review import stage

class StageTests(unittest.TestCase):
    def test_stage_does_not_approve(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            path=root/"skills/demo/SKILL.md"
            path.parent.mkdir(parents=True)
            path.write_text("candidate-context")
            cat={"skills":[{"name":"demo","path":"skills/demo/SKILL.md","status":"candidate","version":"1"}]}
            (root/"catalog.json").write_bytes(encoded(cat))
            cases=[{"id":n,"kind":k,"scenario":"Synthetic fixture","expected":{"action":"test","status":"ready"}} for n,k in [("one","positive"),("two","negative"),("three","negative")]]
            (root/"evaluations").mkdir()
            (root/"evaluations/structured-v1.json").write_bytes(encoded({"skills":{"demo":cases}}))
            commit="a"*40
            provenance={"model":MODEL,"revision":REVISION,"commit":commit,"run_id":"123","paid_api_calls":0,"method":"greedy generated JSON"}
            def fake(msg):
                return '{"action":"test","status":"ready"}' if "candidate-context" in msg[0]["content"] else '{"action":"hold","status":"blocked"}'
            r=evaluate(root,"demo",cases,fake,provenance)
            package=stage(root,r,commit,"123")
            self.assertIn("review-request.json",package)
            self.assertNotIn("review.json",package)
            self.assertEqual((root/"catalog.json").read_bytes(),encoded(cat))
            self.assertTrue(package["review-request.json"]["result"]["eligible_for_review"])
            with self.assertRaises(ValueError):
                stage(root,r,commit,"124")
            r["records"][0]["raw"]="invalid"
            with self.assertRaises(ValueError):
                stage(root,r,commit,"123")
