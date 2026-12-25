import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from detector import detect  # noqa: E402

BASELINE = json.loads((ROOT / "src" / "baseline.json").read_text(encoding="utf-8"))


def rules(name):
    lines = (ROOT / "samples" / name).read_text(encoding="utf-8").splitlines()
    return {a["rule"] for a in detect(lines, BASELINE)}


class DetectorTest(unittest.TestCase):
    def test_clean_log_has_no_alerts(self):
        self.assertEqual(rules("clean.log"), set())

    def test_attack_log_triggers_all_rules(self):
        self.assertEqual(rules("attack.log"), {
            "signature_common_username", "success_after_failures", "brute_force_attempt",
            "dormant_account_login", "unknown_source_ip", "off_hours_login",
        })

    def test_few_failures_from_unknown_ip(self):
        found = rules("slow.log")
        self.assertIn("failures_then_unknown_ip", found)
        self.assertNotIn("success_after_failures", found)

    def test_failed_brute_force_is_reported(self):
        self.assertIn("brute_force_attempt", rules("failed_bruteforce.log"))

    def test_ip_rotation_is_counted_by_account(self):
        self.assertIn("success_after_failures", rules("rotate.log"))


if __name__ == "__main__":
    unittest.main()
