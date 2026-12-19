"""World pass 6 round 11: BETA Guidance board pad/givers must require board and all givers like the map."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "Guidance.luau"
class T(unittest.TestCase):
    def test_board_pad_and_givers(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            pad = s[s.index("local function boardPad"):s.index("local function buildGivers")]
            giv = s[s.index("local function buildGivers"):s.index("-- ---------------------------------------------------------------- the loop", s.index("local function buildGivers"))]
            self.assertIn("if not (board and board:IsA(\"BasePart\")) then\n\t\treturn nil\n\tend", pad, str(p))
            self.assertIn("local bpos = board.Position", pad, str(p))
            # NPC pass 13 round 19 (994edb35) checks padZ before placing the pad.
            self.assertIn("local padZ = bpos.Z + 4.4", pad, str(p))
            self.assertIn("pad.Position = Vector3.new(bpos.X, y, padZ)", pad, str(p))
            self.assertNotIn("pad.Position = Vector3.new(SPAWN.X", pad, str(p))
            self.assertIn("local boardReady = board ~= nil and board:IsA(\"BasePart\")", giv, str(p))
            self.assertIn("local allHere = boardReady and marlow ~= nil and sedge ~= nil and bram ~= nil", giv, str(p))
            self.assertIn("local boardHost = bodyOf(board) or bodyOf(post) or boardPad(board, post)", giv, str(p))
            self.assertIn("{ boardHost, \"Quest board\" },", giv, str(p))
            self.assertNotIn("{ bodyOf(post), \"Quest board\" },", giv, str(p))
            self.assertIn("builtGivers = allHere and count > 0", giv, str(p))
if __name__ == "__main__": unittest.main()
