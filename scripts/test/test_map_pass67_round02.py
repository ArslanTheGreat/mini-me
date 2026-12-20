import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CAP = ROOT / "captures" / "map-audit-pass67"


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def cap(name):
    p = CAP / name
    return p.read_text(encoding="utf-8") if p.exists() else ""


class Pass67Round02(unittest.TestCase):
    def test_round_02(self):
        for rel in ("projects/hidden-gems/Client/TravelDoorsClient.luau", "projects/hidden-gems-beta/src/client/TravelDoorsClient.luau"):
            c = read(rel)
            block = c[c.index("local function syncCardLine()"):]
            block = block[:block.index("playerGui:GetAttributeChangedSignal(\"EdgeMenu\")")]
            self.assertIn("else\n\t\tclearLine()\n\tend", block, rel)
        self.assertIn("CARD_CLOSE_NO_STALE=1", cap("real-proof.log"))


if __name__ == "__main__":
    unittest.main()
