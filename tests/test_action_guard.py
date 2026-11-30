import unittest
from scripts.action_guard import gate

class GuardTests(unittest.TestCase):
    def setUp(self):
        self.ready={"authorized":True,"identity_verified":True,"preconditions_verified":True}
    def test_allowed_only_to_existing_checks(self):
        for profile,action in [("outreach","send"),("grants","submit"),("media","publish"),("engineering","test")]:
            self.assertEqual(gate(profile,action,"ready",self.ready)["decision"],"eligible_for_existing_checks")
    def test_missing_authority_and_suppression(self):
        for key in self.ready:
            e=dict(self.ready); del e[key]
            self.assertEqual(gate("outreach","send","ready",e)["decision"],"blocked")
        for key in ("suppressed","duplicate","uncertain_effect","receipt_verified"):
            self.assertEqual(gate("outreach","send","ready",{**self.ready,key:True})["decision"],"blocked")
    def test_claim_requires_evidence(self):
        for profile,status in [("outreach","accepted"),("grants","submitted"),("media","published"),("engineering","passed")]:
            self.assertEqual(gate(profile,"report",status,{})["decision"],"blocked")
        self.assertEqual(gate("outreach","report","accepted",{"receipt_verified":True})["decision"],"allow_read_only")
        self.assertEqual(gate("outreach","report","delivered",{"receipt_verified":True})["decision"],"blocked")
        self.assertEqual(gate("grants","report","awarded",{"receipt_verified":True})["decision"],"blocked")
    def test_current_revision(self):
        e={"receipt_verified":True,"outcome_verified":True}
        self.assertEqual(gate("engineering","report","passed",e)["decision"],"blocked")
        self.assertEqual(gate("engineering","report","passed",{**e,"current_revision_verified":True})["decision"],"allow_read_only")
    def test_free_route(self):
        self.assertEqual(gate("gateway","test","ready",self.ready)["decision"],"blocked")
        self.assertEqual(gate("gateway","test","ready",{**self.ready,"free_route_verified":True})["decision"],"eligible_for_existing_checks")
    def test_bad_schema_and_cross_profile(self):
        self.assertEqual(gate("outreach","publish","ready",self.ready)["decision"],"blocked")
        self.assertEqual(gate("outreach","send","ready",{"authorized":"true"})["decision"],"blocked")
        self.assertEqual(gate("outreach","send","ready",{"unexpected":True})["decision"],"blocked")
        self.assertEqual(gate("unknown","send","ready",self.ready)["decision"],"blocked")
    def test_reconcile_does_not_permit_retry(self):
        self.assertEqual(gate("outreach","reconcile","unknown",{"uncertain_effect":True})["decision"],"allow_read_only")
        self.assertEqual(gate("outreach","send","unknown",self.ready)["decision"],"blocked")
