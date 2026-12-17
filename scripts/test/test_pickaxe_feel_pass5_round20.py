"""Pickaxe feel pass 5 round 20: summary, proof doc, ledger rows, parity and scope (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = SRC / "client/PickaxeCarry.luau"
JUICE = SRC / "shared/PickaxeJuice.luau"
JCLIENT = SRC / "client/PickaxeJuiceClient.luau"
def text(p): return p.read_text(encoding="utf-8")
def code(p): return "\n".join(l.split("--",1)[0] for l in text(p).splitlines())
class Round20Pass5Close(unittest.TestCase):
    def test_summary_docs_ledger_parity_and_scope(self):
        j = code(JUICE)
        self.assertIn("PickaxeJuice.FEEL_PASS = 7", j)
        fs = j[j.index("function PickaxeJuice.feelSummary"):j.index("function PickaxeJuice.profile")]
        self.assertIn("PickaxeJuice.FEEL_PASS", fs)
        self.assertIn("pass 7", fs)
        self.assertIn('PickaxeJuice.linger("slashSeconds", 1.0)', fs)
        self.assertIn("streak reach/bar/pitch/afterglow/warm", fs)
        self.assertIn("stagger/glow/hot/up/volume", fs)
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS = 7", c)
        for s in ("PickaxeCarry.SHIFT_DIP = 0.018", "PickaxeCarry.TURN_LEAD = 0.03", "PickaxeCarry.STRAFE_FLIP = 0.022", "PickaxeCarry.LAND_FALL_BOOST = 0.35", "PickaxeCarry.STAGE_LEAN = { 0, -0.012, 0.012 }", "PickaxeCarry.TELEPORT_DIST = 60"):
            self.assertIn(s, c)
        self.assertIn('print("[Pick] carry ready: pickaxe slung over the right shoulder unless swinging")', text(CARRY))
        self.assertIn('print("[Pick] carry feel pass 7 ready: run push, landing strafe cut, strafe push, turn start, walk lean, walk stop, bounce cut, turn exit boost, stage drop/lean/lift depth, return strafe hold")', text(CARRY))
        self.assertIn('print("[Juice] feel ready: " .. Juice.fxSummary())', text(JCLIENT))
        self.assertIn('print("[Juice] feel pass 7 ready: " .. Juice.feelSummary())', text(JCLIENT))
        self.assertNotIn("feel pass 4 ready", text(CARRY))
        self.assertNotIn("feel pass 4 ready", text(JCLIENT))
        for flag in ("trail = false,", "aura = false,", "flash = false,"):
            self.assertIn(flag, j)
        pairs = [(CARRY, MAP / "Client/PickaxeCarry.luau"), (JUICE, MAP / "Shared/PickaxeJuice.luau"),
                 (JCLIENT, MAP / "Client/PickaxeJuiceClient.luau")]
        for beta, copy in pairs:
            self.assertTrue(copy.is_file(), str(copy))
            self.assertEqual(beta.read_bytes(), copy.read_bytes(), str(copy) + " must match BETA byte for byte")
        for path in (CARRY, JUICE, JCLIENT):
            src = code(path)
            self.assertNotIn(".Transform", src, path.name)
            self.assertNotIn("R15", src, path.name)
        for banned in ("WalkSpeed", "MoveDirection", "Velocity", "HG_MoveState", "IsRunning", "FloorMaterial"):
            self.assertNotIn(banned, c)
        for toolword in ("PointLight", "Attachment", "Trail", "Aura"):
            self.assertNotIn(toolword, code(JCLIENT))
        proof = ROOT / "docs/PICKAXE-AUDIT-PASS5.md"
        self.assertTrue(proof.is_file(), "pass 5 proof doc missing")
        pdoc = text(proof)
        for n in range(1, 21):
            self.assertIn(f"## Round {n:02d}", pdoc, f"round {n} missing from pass 5 doc")
        self.assertIn("Studio Play", pdoc)
        tests = sorted((ROOT / "scripts/test").glob("test_pickaxe_feel_pass5_round*.py"))
        self.assertEqual(20, len(tests), "twenty pass 5 round test files")
        ledger = text(ROOT / "docs/PROOF-LEDGER.md")
        rows = re.findall(r"^\| pickaxe feel pass 5 \| (\d\d) \|.*\| TEST ONLY \|$", ledger, flags=re.M)
        self.assertEqual([f"{n:02d}" for n in range(1, 21)], rows)
if __name__ == "__main__":
    unittest.main()
