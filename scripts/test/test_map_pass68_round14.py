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


class Pass68Round14(unittest.TestCase):
    def test_round_14(self):
        text = doc()
        for needle in ("walk", "stairs", "houses", "doors", "rides"):
            self.assertIn(needle, text, "world summary missing " + needle)


if __name__ == "__main__":
    unittest.main()
