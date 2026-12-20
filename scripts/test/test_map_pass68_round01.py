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


class Pass68Round01(unittest.TestCase):
    def test_round_01(self):
        text = cap("end-to-end-proof.log")
        self.assertIn("PASS68 END TO END PROOF OK", text)
        self.assertIn("END_TO_END_ONE_RUN=1", text)
        self.assertIn("STEP_SPAWN=1", text)


if __name__ == "__main__":
    unittest.main()
