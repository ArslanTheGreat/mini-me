import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CAP = ROOT / "captures" / "map-audit-pass67"


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def cap(name):
    p = CAP / name
    return p.read_text(encoding="utf-8") if p.exists() else ""


class Pass67Round07(unittest.TestCase):
    def test_round_07(self):
        for rel in ("projects/hidden-gems/Client/TravelDoorsClient.luau", "projects/hidden-gems-beta/src/client/TravelDoorsClient.luau"):
            c = read(rel)
            self.assertIn("local old = playerGui:FindFirstChild(\"HG_TravelLine\")", c, rel)
            self.assertIn("old:Destroy()", c, rel)
            self.assertIn("gui.Name = \"HG_TravelLine\"", c, rel)
        for m in ("ABA_SINGLE_LINE=1", "ABA_NO_STACK=1", "ABA_REPLACED_CLIENT=1"):
            self.assertIn(m, cap("real-proof.log"), "missing " + m)


if __name__ == "__main__":
    unittest.main()
