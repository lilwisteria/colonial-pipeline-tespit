import json
import unittest
from pathlib import Path

from detector import detect

ROOT = Path(__file__).resolve().parent.parent
BASELINE = json.loads((ROOT / "baseline.json").read_text(encoding="utf-8"))


def rules(name):
    lines = (ROOT / "samples" / name).read_text(encoding="utf-8").splitlines()
    return {a["rule"] for a in detect(lines, BASELINE)}


class DetectorTest(unittest.TestCase):
    def test_clean_log_has_no_alerts(self):
        self.assertEqual(rules("clean.log"), set())

    def test_attack_log_triggers_all_rules(self):
        self.assertEqual(rules("attack.log"), {
            "signature_common_username", "success_after_failures",
            "dormant_account_login", "unknown_source_ip", "off_hours_login",
        })


if __name__ == "__main__":
    unittest.main()
