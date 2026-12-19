"""Pickaxe feel pass 99 round 10: juice missing or unknown tier key falls back wood and bare hand stays nil (TEST ONLY)."""
from __future__ import annotations
import hashlib, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def txt(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def block(s, start, end):
    i = s.index(start)
    return s[i:s.index(end, i + len(start))]
def nblock(s, start):
    i = s.index(start)
    j = s.find("\nlocal function ", i + len(start))
    return s[i:] if j < 0 else s[i:j]
class PickaxeFeelPass99Round10Test(unittest.TestCase):
    def test_round_10_juice_fallback(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_99", ct)
        self.assertIn("FEEL_PASS_99", jt)
        h = block(j, "local function tierKeyOf(tool)", "local function tierKeyInHand()")
        self.assertIn('if not tool:IsA("Tool") or tool:GetAttribute("ToolId") ~= "pickaxe" then', h)
        self.assertIn("return nil", h[h.index("local function tierKeyOf(tool)"):h.index("local raw"):])
        self.assertIn('if type(raw) ~= "string" then', h)
        self.assertIn('raw = "wood"', h)
        self.assertIn('if raw ~= nil then', h)
        self.assertIn('return "wood"', h)
        self.assertTrue(h.rstrip().endswith("return nil\nend"))
        self.assertIn('if tierKeyInHand() == nil then', nblock(j, "local function swingSlash"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
