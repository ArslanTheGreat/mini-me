"""Map audit pass 26 round 16: HG_DeepGate counts and wires gates with a non-string Target attribute (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass26Round16(unittest.TestCase):
    def test_deep_gate_target_string(self) -> None:
        raw = (MAP / "Top" / "HG_DeepGate.luau").read_text(encoding="utf-8")
        self.assertIn("local function hasStringTarget(gate)", raw)
        helper = raw[raw.index("local function hasStringTarget(gate)"):raw.index("local function yawOf")]
        self.assertIn('type(target) == "string" and target ~= ""', helper)
        count = raw[raw.index("local function gateCount()"):raw.index("local function yawOf")]
        self.assertIn("if hasStringTarget(m) then", count)
        tail = raw[raw.index("if holder then"):]
        self.assertIn("if hasStringTarget(gate) then", tail)
        self.assertNotIn('if m:IsA("Model") and m:GetAttribute("Target") then', count)

if __name__ == "__main__":
    unittest.main()
