import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "lab"))

from app_vulnerable import create_database as vulnerable_db, authenticate as vulnerable_auth
from app_secure import create_database as secure_db, authenticate as secure_auth

class SQLInjectionLabTests(unittest.TestCase):
    def test_legitimate_login_works_in_both_examples(self):
        self.assertTrue(vulnerable_auth(vulnerable_db(), "alice", "demo-password"))
        self.assertTrue(secure_auth(secure_db(), "alice", "demo-password"))

    def test_injection_bypasses_vulnerable_demo(self):
        # Payload inofensivo, limitado à base SQLite em memória deste laboratório.
        self.assertTrue(vulnerable_auth(vulnerable_db(), "' OR '1'='1' -- ", "x"))

    def test_parameterized_query_blocks_same_injection(self):
        self.assertFalse(secure_auth(secure_db(), "' OR '1'='1' -- ", "x"))

if __name__ == "__main__":
    unittest.main()
