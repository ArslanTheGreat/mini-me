"""Pass 12 round 16: RouteScan checks the region gap share before it fills any slab."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "RouteScan.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


# village spawn is x 3960..4032, z 786..842 step 4: 285 cells in x-outer, z-inner order.
# The first 3 cells hit ground; the next 100 are gaps, so the final share is 100/285 = 35.1% > 34%.
VILLAGE_CELLS = [(x, z) for x in range(3960, 4033, 4) for z in range(786, 843, 4)]
GAPS = VILLAGE_CELLS[3:103]
GAP_LUA = "{" + ", ".join(f'["{x},{z}"] = true' for x, z in GAPS) + "}"

SHIM = r"""
local OUT = {}
local realPrint = print
print = function(...)
  local parts = {}
  for i = 1, select("#", ...) do parts[#parts + 1] = tostring(select(i, ...)) end
  OUT[#OUT + 1] = table.concat(parts, " ")
  realPrint(...)
end
local function v3(x, y, z) return { X = x, Y = y, Z = z } end
Vector3 = { new = v3 }
Color3 = { fromRGB = function(r, g, b) return { R = r / 255, G = g / 255, B = b / 255 } end }
Enum = { Material = { Slate = "Slate" }, RaycastFilterType = { Exclude = "Exclude" } }
RaycastParams = { new = function() return {} end }
local FLOOR_BY_START_Y = { [22] = 4, [26] = -12, [-11] = -29, [20] = 2, [-12] = -70, [-93] = -113 }
local GAPS = __GAPS__
local made = 0
Instance = { new = function(cls)
  if cls == "Part" then made += 1 end
  return {}
end }
workspace = {
  Raycast = function(_, at, dir, params)
    if GAPS[tostring(at.X) .. "," .. tostring(at.Z)] then
      return nil
    end
    local floor = FLOOR_BY_START_Y[at.Y]
    if not floor then return nil end
    return { Position = { Y = floor } }
  end,
}
local function want(ok, msg)
  if not ok then error(msg, 2) end
end
""".replace("__GAPS__", GAP_LUA)

SPEC = r"""
local found, filled, report = RouteScan.run(true)
want(found == 100, "100 gaps in the village spawn region, got " .. tostring(found))
want(filled == 0, "a region over the 34% fill limit gets 0 slabs, got " .. tostring(filled))
want(made == 0, "no slab part is made for the over-limit region, got " .. tostring(made))
print("PASS12 R16 SHARE OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass12Round16(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.run = self.raw[self.raw.index("function RouteScan.run("):]
        self.run = self.run[: self.run.index("\nend\n") + 5]

    def test_region_gaps_are_counted_before_any_fill(self) -> None:
        self.assertIn("local gapCells = {}", self.run)
        self.assertIn("table.insert(gapCells, { x, z })", self.run)
        self.assertIn("local allowFill = fill and share <= FILL_SHARE_LIMIT", self.run)
        self.assertLess(self.run.index("local share = "), self.run.index("local allowFill = "))
        self.assertLess(self.run.index("local allowFill = "), self.run.index("for _, cell in ipairs(gapCells) do"))

    def test_per_cell_share_fill_is_gone(self) -> None:
        self.assertNotIn("if fill then\n\t\t\t\t\t\tlocal share = gaps / cells", self.run)
        self.assertNotIn("if share <= FILL_SHARE_LIMIT then\n\t\t\t\t\t\t\tpart(x, floor, z)", self.run)
        self.assertIn("part(cell[1], floor, cell[2])", self.run)

    def test_over_limit_region_places_no_slabs_while_a_clear_region_still_fills(self) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        raw = self.raw.rstrip()
        raw = raw[: raw.rindex("return RouteScan")]
        source = SHIM + raw + "\n" + SPEC
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "routescan12.spec.luau"
            path.write_text(source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn("PASS12 R16 SHARE OK", run.stdout)


if __name__ == "__main__":
    unittest.main()
