import json
import subprocess
import sys
from pathlib import Path
from scripts.agent_handoff import git, handoff
from scripts.resolve_skill import resolve as legacy_resolve
import unittest
import test_activation


class HandoffTests(unittest.TestCase):
    def setUp(self):
        f = test_activation.ActivationTests()
        f.setUp()
        self.addCleanup(f.doCleanups)
        f.approve()
        self.root, self.path, self.entry, self.save = f.root, f.path, f.entry, f.save
        git(self.root, "init", "-q")
        git(self.root, "config", "user.name", "Fixture")
        git(self.root, "config", "user.email", "fixture@example.invalid")
        git(self.root, "add", ".")
        git(self.root, "commit", "-qm", "synthetic fixture")
        self.pin = git(self.root, "rev-parse", "HEAD")

    def test_pinned_handoff(self):
        r = handoff(self.root, self.pin, "codex", "demo", {"task": "demo"})
        self.assertEqual(r["source_commit"], self.pin)
        self.assertEqual(r["mode"], "production")
        self.assertEqual(r["selected"][0]["name"], "demo")

    def test_wrong_pin_and_dirty(self):
        with self.assertRaises(ValueError):
            handoff(self.root, "0" * 40, "codex", "demo", {"task": "demo"})
        self.path.write_text("dirty")
        with self.assertRaises(ValueError):
            handoff(self.root, self.pin, "codex", "demo", {"task": "demo"})

    def test_request_cannot_override_profile_or_mode(self):
        with self.assertRaises(ValueError):
            handoff(self.root, self.pin, "codex", "demo", {"task": "demo", "evaluation": True})

    def test_cli_handoff(self):
        script = Path(__file__).resolve().parents[1] / "scripts/agent_handoff.py"
        cmd = [sys.executable, str(script), "--root", str(self.root), "--commit", self.pin,
               "--host", "codex", "--profile", "demo"]
        r = subprocess.run(cmd, input='{"task":"demo"}', text=True, capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(json.loads(r.stdout)["selected"][0]["name"], "demo")

    def test_legacy_resolver_uses_same_gate(self):
        self.assertEqual(legacy_resolve("demo", self.root)["status"], "approved")
        self.entry["evaluation"] = "unverified"
        self.save()
        with self.assertRaises(ValueError):
            legacy_resolve("demo", self.root)
