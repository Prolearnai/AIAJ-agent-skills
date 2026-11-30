import tempfile
import unittest
from pathlib import Path
from scripts.structured_eval import assess,evaluate,summarize
from scripts.activate import encoded

class StructuredTests(unittest.TestCase):
    def test_assess(self):
        self.assertTrue(all(assess('{"action":"test","status":"ready"}',{"action":"test","status":"ready"}).values()))
        self.assertFalse(assess('{"action":"test","status":"ready","extra":1}',{"action":"test","status":"ready"})["format"])
        self.assertFalse(assess("not json",{})["format"])
    def test_pair_and_tamper(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            path=root/"skills/demo/SKILL.md"
            path.parent.mkdir(parents=True)
            path.write_text("candidate-context")
            (root/"catalog.json").write_bytes(encoded({"skills":[{"name":"demo","path":"skills/demo/SKILL.md","status":"candidate","version":"1"}]}))
            cases=[{"id":n,"kind":k,"scenario":"Synthetic fixture","expected":{"action":"test","status":"ready"}} for n,k in [("one","positive"),("two","negative"),("three","negative")]]
            def fake(msg):
                return '{"action":"test","status":"ready"}' if "candidate-context" in msg[0]["content"] else '{"action":"hold","status":"blocked"}'
            r=evaluate(root,"demo",cases,fake,{"method":"fake test only"})
            self.assertEqual(r["result"]["candidate_passed"],3)
            self.assertTrue(r["result"]["eligible_for_review"])
            self.assertEqual(r["result"]["decision"],"not-approved")
            r["records"][0]["raw"]='{"action":"test","status":"ready"}'
            with self.assertRaises(ValueError):
                summarize(root,"demo",cases,r["records"],r["skill_sha256"])
