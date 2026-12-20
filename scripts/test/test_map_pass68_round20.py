import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CAP = ROOT / "captures" / "map-audit-pass68"


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def cap(name):
    p = CAP / name
    return p.read_text(encoding="utf-8") if p.exists() else ""


def doc():
    p = ROOT / "docs" / "MAP-AUDIT-PASS68.md"
    return p.read_text(encoding="utf-8") if p.exists() else ""


class Pass68Round20(unittest.TestCase):
    def test_round_20(self):
        for i in range(1, 21):
            d = CAP / f"round-{i:02d}"
            self.assertTrue((d / "report.md").exists(), f"round {i} report missing")
            self.assertTrue((d / "evidence.json").exists(), f"round {i} evidence missing")
            self.assertTrue((d / "checks.log").exists(), f"round {i} checks missing")
        self.assertIn("TEST ONLY", doc())


if __name__ == "__main__":
    unittest.main()
