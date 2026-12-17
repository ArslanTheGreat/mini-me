"""Pass 9 round 9: the reveal cinema name uses a safe id fallback, never a raw table string."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass9Round09(unittest.TestCase):
    def test_cinema_name_safe_fallback(self) -> None:
        body = src()
        pinned = (
            '\tif not string.find(revealName, "%S") then\n'
            '\t\tcinemaName.Text = string.upper(tostring(girl.id))\n'
            '\tend'
        )
        self.assertIn(pinned, body)
        clean = (
            '\tif string.match(revealName, "%S") == nil then\n'
            '\t\tlocal revealFallback = (type(girl.id) == "string" or (type(girl.id) == "number" and girl.id == girl.id and girl.id ~= math.huge and girl.id ~= -math.huge)) and tostring(girl.id) or ""\n'
            '\t\trevealFallback = string.gsub(revealFallback, "%c+", " ")\n'
            '\t\tif not string.find(revealFallback, "%S") then\n'
            '\t\t\trevealFallback = ""\n'
            '\t\tend\n'
            '\t\tcinemaName.Text = string.upper(revealFallback)\n'
            '\tend'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index(pinned), body.index(clean))
        self.assertLess(body.index(clean), body.index("local camName = workspace.CurrentCamera"))
        self.assertEqual(body.count("local revealFallback ="), 1)
        self.assertEqual(body.count('string.find(revealName, "%S")'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
