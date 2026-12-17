"""Pass 7 round 19: SeamRush keeps one Died handler per carried core and disconnects it on bank."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass4_round10 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
RUSH = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamRush.luau"

SIGNAL = r"""
local function signal()
  local s = { handlers = {} }
  function s:Connect(fn)
    local conn = { Connected = true, fn = fn }
    table.insert(s.handlers, conn)
    function conn:Disconnect()
      if not self.Connected then return end
      self.Connected = false
      for i, c in ipairs(s.handlers) do if c == self then table.remove(s.handlers, i); break end end
    end
    return conn
  end
  function s:Fire(...)
    for _, c in ipairs(table.clone(s.handlers)) do if c.Connected then c.fn(...) end end
  end
  return s
end
"""

SHIM = base.SHIM.replace(
    "root.CFrame = newCF(0, 0, 0)",
    "root.CFrame = newCF(0, 0, 0)\n  root.Position = vec(0, 0, 0)",
).replace(
    "__sub = function(a, b) return vec(a.X - b.X, a.Y - b.Y, a.Z - b.Z) end,",
    "__sub = function(a, b) local r = vec(a.X - b.X, a.Y - b.Y, a.Z - b.Z); r.Magnitude = math.sqrt(r.X*r.X + r.Y*r.Y + r.Z*r.Z); return r end,",
).replace(
    "__add = function(a, b) return vec(a.X + b.X, a.Y + b.Y, a.Z + b.Z) end,",
    "__add = function(a, b) local r = vec(a.X + b.X, a.Y + b.Y, a.Z + b.Z); r.Magnitude = math.sqrt(r.X*r.X + r.Y*r.Y + r.Z*r.Z); return r end,",
).replace(
    """local function signal()
  local s = { handlers = {} }
  function s:Connect(fn) table.insert(self.handlers, fn); return { Disconnect = function() end } end
  function s:Fire(...) for _, fn in ipairs(self.handlers) do fn(...) end end
  return s
end""",
    SIGNAL,
)

SPEC_STACK = r"""
local p = newPlayer("Stack", 191)
PROFILES[191] = { cores = {} }
local ch, root, hum = newCharacter("Body")
p.Character = ch
SeamRush.paid(p, newSeam("timber"))
want(#hum.Died.handlers == 1, "one Died handler after the first core, got " .. tostring(#hum.Died.handlers))
root.Position = vec(4232, 3, 791)
runCarryOnce()
want(p:GetAttribute("Rush_Carry") == false, "first core banks at the shop")
want(#hum.Died.handlers == 0, "bank disconnects the old Died handler, got " .. tostring(#hum.Died.handlers))
SeamRush.paid(p, newSeam("timber"))
want(#hum.Died.handlers == 1, "second core keeps exactly one Died handler, got " .. tostring(#hum.Died.handlers))
hum.Died:Fire()
want(#PROFILES[191].cores == 2, "death banks the second core once, got " .. tostring(#PROFILES[191].cores))
want(#hum.Died.handlers == 0, "bank on death disconnects its handler, got " .. tostring(#hum.Died.handlers))
print("PASS7 R19 STACK OK")
"""

SPEC_OLD_HANDLER = r"""
local p = newPlayer("NewBody", 192)
PROFILES[192] = { cores = {} }
local oldCh, oldRoot, oldHum = newCharacter("Old")
p.Character = oldCh
SeamRush.paid(p, newSeam("dark"))
want(#oldHum.Died.handlers == 1, "old body has one Died handler")
local newCh, newRoot, newHum = newCharacter("New")
p.Character = newCh
runCarryOnce()
want(#PROFILES[192].cores == 1, "respawn bank pays the core once")
want(#oldHum.Died.handlers == 0, "respawn bank disconnects the old body's handler, got " .. tostring(#oldHum.Died.handlers))
oldHum.Died:Fire()
want(#PROFILES[192].cores == 1, "old body dying later does not bank a second core")
want(#newHum.Died.handlers == 0, "new body has no stale handler")
print("PASS7 R19 OLD OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass7Round19(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = RUSH.read_text(encoding="utf-8")
        self.give = self.raw[self.raw.index("local function giveHeavyCore"):self.raw.index("bankCore = function(player: Player)")]
        self.drop = self.raw[self.raw.index("local function dropCarryPart"):self.raw.index("-- ---------------------------------------------------------------- open and close")]

    def test_give_heavy_core_stores_and_disconnects_one_died_handler(self) -> None:
        self.assertIn("local diedConn", self.give)
        self.assertEqual(1, self.give.count("humanoid.Died:Connect(function()"))
        self.assertIn("held.character == ch and held.diedConn == diedConn", self.give)
        self.assertIn("diedConn = diedConn", self.give)
        self.assertLess(self.give.index("local diedConn"), self.give.index("carrier[player] = {"))
        self.assertIn("if held and held.diedConn then", self.drop)
        self.assertIn("held.diedConn:Disconnect()", self.drop)
        self.assertIn("held.diedConn = nil", self.drop)

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__RUSH_SOURCE__", self.raw) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "rush719.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_two_heavy_cores_on_one_body_keep_one_died_handler(self) -> None:
        self.run_headless(SPEC_STACK, "PASS7 R19 STACK OK")

    def test_respawn_bank_disconnects_the_old_body_handler(self) -> None:
        self.run_headless(SPEC_OLD_HANDLER, "PASS7 R19 OLD OK")


if __name__ == "__main__":
    unittest.main()
