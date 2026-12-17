"""Pass 7 round 5: the companion Changed event accepts only table state."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def src() -> str:
    return BETA.read_text(encoding="utf-8")


class CardPass7Round05(unittest.TestCase):
    def test_companion_changed_guard(self) -> None:
        body = src()
        clean = (
            'changedEvent.OnClientEvent:Connect(function(fresh)\n'
            '\tif type(fresh) == "table" then\n'
            '\t\tstate = fresh\n'
            '\tend\n'
            '\trefresh()\n'
            'end)'
        )
        self.assertIn(clean, body)
        self.assertNotIn("if fresh then", body)
        self.assertEqual(clean.count('if type(fresh) == "table" then'), 1)
        self.assertEqual(BETA.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
