"""Map audit pass 26 round 20: SeamRush.close publishes once per player inside its own loop (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass26Round20(unittest.TestCase):
    def test_close_single_publish(self) -> None:
        for raw in pair("SeamRush"):
            block = raw[raw.index("local function close(reason: string)"):raw.index("function SeamRush.paid(")]
            self.assertEqual(1, block.count('publish("", 0, "", false)'))
            self.assertNotIn('for _, player in ipairs(Players:GetPlayers()) do', block)

if __name__ == "__main__":
    unittest.main()
