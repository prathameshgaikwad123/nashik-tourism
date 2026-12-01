"""JSON-LD rules from PR D1 (tools/schema-audit.py holds them): run the audit as a test."""
import os
import subprocess
import sys
import unittest

TOOLS = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))


class SchemaAudit(unittest.TestCase):
    def test_audit_passes(self):
        r = subprocess.run([sys.executable, os.path.join(TOOLS, "schema-audit.py")], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("rules hold", r.stdout)


if __name__ == "__main__":
    unittest.main()
