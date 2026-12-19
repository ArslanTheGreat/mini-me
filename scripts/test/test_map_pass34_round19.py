"""Map audit pass 34 round 19: RusticLook.classify reads Name on a non-Instance part (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass34Round19(unittest.TestCase):
    def test_look_classify_guard(self) -> None:
        for raw in pair("RusticLook"):
            block = raw[raw.index('local function classify(p)'):raw.index('local function paintTarget(inst)')]
            # World pass 17 round 6: the guard also rejects a non-BasePart Instance in the same check.
            self.assertIn('if typeof(p) ~= "Instance" or not p:IsA("BasePart") then', block)
            self.assertLess(block.index('if typeof(p) ~= "Instance" or not p:IsA("BasePart") then'), block.index('local n = string.lower(p.Name)'), block)
            self.assertIn('return P.stoneGrey, M.Slate', block)
            self.assertLess(block.index('return P.stoneGrey, M.Slate'), block.index('local n = string.lower(p.Name)'), block)


if __name__ == "__main__":
    unittest.main()
