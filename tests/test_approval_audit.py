import unittest
import test_activation
from scripts.approval_audit import audit

class AuditTests(unittest.TestCase):
    def setUp(self):
        f = test_activation.ActivationTests()
        f.setUp()
        self.addCleanup(f.doCleanups)
        self.f = f
    def test_candidates_are_not_activation_ready(self):
        result = audit(self.f.root)
        self.assertTrue(result["valid"])
        self.assertFalse(result["activation_ready"])
    def test_verified_approval_and_invalidated_content(self):
        self.f.approve()
        self.assertTrue(audit(self.f.root)["activation_ready"])
        self.f.path.write_text("changed")
        self.assertFalse(audit(self.f.root)["valid"])
    def test_candidate_with_stale_approval(self):
        self.f.approve()
        self.f.entry["status"]="candidate"
        self.f.save()
        self.assertFalse(audit(self.f.root)["valid"])
