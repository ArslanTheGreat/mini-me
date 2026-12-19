"""Map audit pass 27 round 8: RusticFinish.sweep builds into a destroyed folder (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass27Round8(unittest.TestCase):
    def test_finish_sweep_folder_guard(self) -> None:
        for raw in pair("RusticFinish"):
            block = raw[raw.index("function Finish.sweep()"):]
            guard = "if not folder.Parent then"
            self.assertIn(guard, block)
            self.assertLess(block.index(guard), block.index("workspace:GetDescendants()") if "sweep" == "domes" else block.index("local route" if "sweep" == "climb" else "local town"))
            self.assertIn("return", block[block.index(guard):block.index(guard) + 120])

if __name__ == "__main__":
    unittest.main()
