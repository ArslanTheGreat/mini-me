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


class Pass68Round03(unittest.TestCase):
    def test_round_03(self):
        text = cap("end-to-end-proof.log")
        for m in ("STEP_COME_BACK=1", "STEP_RETURN_CUE_ONCE=1", "STEP_BENCH_INDOOR=1", "STEP_BENCH_INDOOR_BED=1", "STEP_BENCH_STREET_OFF=1"):
            self.assertIn(m, text, "missing " + m)


if __name__ == "__main__":
    unittest.main()
