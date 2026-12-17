"""Pickaxe feel pass 7 round 20: summary, proof doc, ledger rows, parity and scope (TEST ONLY)."""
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
class Round20Pass7Close(unittest.TestCase):
    def test_summary_docs_ledger_parity_and_scope(self):
        j = code(JUICE)
        self.assertIn("PickaxeJuice.FEEL_PASS = 7", j)
        fs = j[j.index("function PickaxeJuice.feelSummary"):j.index("function PickaxeJuice.profile")]
        self.assertIn("PickaxeJuice.FEEL_PASS", fs)
        self.assertIn("pass 7", fs)
        self.assertIn('PickaxeJuice.linger("slashSeconds", 1.0)', fs)
        for s in ("streak reach/bar/pitch/afterglow/warm", "stagger/glow/hot/up/volume", "span/tint/size/hold/tail", "pass 7 push/settle/lean/stagger/flash/heat/hold"):
            self.assertIn(s, fs)
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS = 7", c)
        for s in ("PickaxeCarry.RUN_PUSH = 0.022", "PickaxeCarry.LAND_STRAFE_CUT = 0.25", "PickaxeCarry.STRAFE_PUSH = 0.012", "PickaxeCarry.TURN_START = 0.014", "PickaxeCarry.WALK_LEAN = 0.010", "PickaxeCarry.WALK_STOP = 0.014", "PickaxeCarry.LAND_REBOUND_MOVE_CUT = 0.4", "PickaxeCarry.TURN_EXIT_RUN = 0.5", "PickaxeCarry.DROP_DEPTH_STAGE = { 1.0, 0.88, 1.18 }", "PickaxeCarry.LEAN_DEPTH_STAGE = { 1.0, 1.1, 0.9 }", "PickaxeCarry.LIFT_DEPTH_STAGE = { 1.0, 0.92, 1.12 }", "PickaxeCarry.RETURN_HOLD_STRAFE_CUT = 0.2", "PickaxeCarry.TELEPORT_DIST = 60"):
            self.assertIn(s, c)
        self.assertIn('print("[Pick] carry ready: pickaxe slung over the right shoulder unless swinging")', text(CARRY))
        self.assertIn('print("[Pick] carry feel pass 7 ready: run push, landing strafe cut, strafe push, turn start, walk lean, walk stop, bounce cut, turn exit boost, stage drop/lean/lift depth, return strafe hold")', text(CARRY))
        self.assertIn('print("[Juice] feel ready: " .. Juice.fxSummary())', text(JCLIENT))
        self.assertIn('print("[Juice] feel pass 7 ready: " .. Juice.feelSummary())', text(JCLIENT))
        self.assertNotIn("feel pass 6 ready", text(CARRY))
        self.assertNotIn("feel pass 6 ready", text(JCLIENT))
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
        proof = ROOT / "docs/PICKAXE-AUDIT-PASS7.md"
        self.assertTrue(proof.is_file(), "pass 7 proof doc missing")
        pdoc = text(proof)
        for n in range(1, 21):
            self.assertIn(f"## Round {n:02d}", pdoc, f"round {n} missing from pass 7 doc")
        self.assertIn("Studio Play", pdoc)
        tests = sorted((ROOT / "scripts/test").glob("test_pickaxe_feel_pass7_round*.py"))
        self.assertEqual(20, len(tests), "twenty pass 7 round test files")
        ledger = text(ROOT / "docs/PROOF-LEDGER.md")
        rows = re.findall(r"^\| pickaxe feel pass 7 \| (\d\d) \|.*\| TEST ONLY \|$", ledger, flags=re.M)
        self.assertEqual([f"{n:02d}" for n in range(1, 21)], rows)
if __name__ == "__main__":
    unittest.main()
