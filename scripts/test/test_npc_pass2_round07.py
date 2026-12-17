"""NPC pass 2 round 7: TownFolk floorAt and clearAt trust non-finite coordinates."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass2_helpers as h


class NpcPass2Round07(unittest.TestCase):
    def test_floor_and_clear_guards_reject_non_finite_numbers(self) -> None:
        town = h.town_source()
        floor = town[town.index("local function floorAt"):town.index("local function clearAt")]
        clear = town[town.index("local function clearAt"):town.index("local doors")]
        self.assertIn("if not finiteNumber(x) or not finiteNumber(z) or not finiteNumber(fromY) then", floor)
        self.assertLess(floor.index("if not finiteNumber(x) or not finiteNumber(z) or not finiteNumber(fromY) then"), floor.index("RaycastParams.new()"))
        self.assertIn("if not finiteNumber(x) or not finiteNumber(y) or not finiteNumber(z) then", clear)
        self.assertLess(clear.index("if not finiteNumber(x) or not finiteNumber(y) or not finiteNumber(z) then"), clear.index("OverlapParams.new()"))
        self.assertIn("local function finiteNumber(v): boolean", town)
        self.assertEqual(h.text(h.MAP / "Server" / "TownFolk.luau"), town)
        self.assertIn("return nil", floor[floor.index("finiteNumber(x)"):])
        self.assertIn("return false", clear[clear.index("finiteNumber(x)"):])
        prefix = (
            "local function want(ok, what) if not ok then error('BAD ' .. what) end end\n"
            "local raycasts, overlaps = 0, 0\n"
            "local Enum = setmetatable({}, { __index = function(t, k) return setmetatable({}, { __index = function(s, sk) return { Name = sk } end }) end })\n"
            "local function Vector3new(x, y, z) return { X = x, Y = y, Z = z } end\n"
            "Vector3 = { new = Vector3new }\n"
            "CFrame = { new = function(x, y, z) return { Position = Vector3new(x, y, z) } end }\n"
            "RaycastParams = { new = function() return {} end }\n"
            "OverlapParams = { new = function() return {} end }\n"
            "workspace = { FindFirstChild = function() return nil end }\n"
            "function workspace:Raycast(...) raycasts += 1 return nil end\n"
            "function workspace:GetPartBoundsInBox(...) overlaps += 1 return {} end\n"
            "local function finiteNumber(v) return type(v) == 'number' and v == v and v ~= math.huge and v ~= -math.huge end\n"
        )
        spec = r"""
for _, bad in ipairs({ 0 / 0, math.huge, -math.huge }) do
  local ok, hit = pcall(function() return floorAt(bad, 0, 20) end)
  want(ok, "floorAt must not error on non-finite x")
  want(hit == nil, "floorAt must return nil for non-finite x")
  local ok2, clear = pcall(function() return clearAt(0, bad, 0) end)
  want(ok2, "clearAt must not error on non-finite y")
  want(clear == false, "clearAt must return false for non-finite y")
end
want(raycasts == 0 and overlaps == 0, "non-finite coords must not raycast or overlap")
want(floorAt(0, 0, 20) == nil and raycasts == 1, "finite coords still raycast")
want(clearAt(0, 0, 0) == true and overlaps == 1, "finite coords still overlap-check")
print("PASS NPC P2 R07")
"""
        snippet = floor + "\n" + clear
        # Drop the duplicate guard helper from the snippet so the prefix helper is used.
        snippet = snippet.replace("local function finiteNumber(v) return type(v) == 'number' and v == v and v ~= math.huge and v ~= -math.huge end", "")
        h.run_text(prefix, snippet, spec, "PASS NPC P2 R07")


if __name__ == "__main__":
    unittest.main()
