"""Pickaxe feel pass 8 round 20: summary, proof doc, ledger rows, parity and scope (TEST ONLY)."""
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
class Round20Pass8Close(unittest.TestCase):
    def test_summary_docs_ledger_parity_and_scope(self):
        j = code(JUICE)
        self.assertIn("PickaxeJuice.FEEL_PASS = 8", j)
        fs = j[j.index("function PickaxeJuice.feelSummary"):j.index("function PickaxeJuice.profile")]
        self.assertIn("PickaxeJuice.FEEL_PASS", fs)
        self.assertIn("pass 8", fs)
        self.assertIn('PickaxeJuice.linger("slashSeconds", 1.0)', fs)
        for s in ("streak reach/bar/pitch/afterglow/warm", "stagger/glow/hot/up/volume", "span/tint/size/hold/tail", "pass 7 push/settle/lean/stagger/flash/heat/hold", "pass 8 core/scale/wave/tilt/barheight"):
            self.assertIn(s, fs)
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS = 8", c)
        for s in ("PickaxeCarry.RUN_STOP = 0.018", "PickaxeCarry.SPRINT_HEAD_DROP = 0.010", "PickaxeCarry.STRAFE_RUN_LEAN = 0.35", "PickaxeCarry.TURN_RUN_SWAY = 0.4", "PickaxeCarry.LAND_HEAD = 0.03", "PickaxeCarry.AIR_RISE_HEAD = 0.02", "PickaxeCarry.AIR_WALK_CUT = 0.5", "PickaxeCarry.LAND_STRAFE_SWAY = 0.012", "PickaxeCarry.DROP_RETURN_STAGE = { 1.0, 0.9, 1.1 }", "PickaxeCarry.LEAN_RETURN_STAGE = { 1.0, 0.9, 1.1 }", "PickaxeCarry.LIFT_RETURN_STAGE = { 1.0, 1.1, 0.9 }", "PickaxeCarry.RETURN_HOLD_BACK_CUT = 0.25", "PickaxeCarry.TELEPORT_DIST = 60"):
            self.assertIn(s, c)
        self.assertIn('print("[Pick] carry ready: pickaxe slung over the right shoulder unless swinging")', text(CARRY))
        self.assertIn('print("[Pick] carry feel pass 8 ready: run stop, sprint head, strafe run lean, turn run sway, landing head, air rise, air walk cut, landing strafe sway, stage return timings, return back cut")', text(CARRY))
        self.assertIn('print("[Juice] feel ready: " .. Juice.fxSummary())', text(JCLIENT))
        self.assertIn('print("[Juice] feel pass 8 ready: " .. Juice.feelSummary())', text(JCLIENT))
        self.assertNotIn("feel pass 7 ready", text(CARRY))
        self.assertNotIn("feel pass 7 ready", text(JCLIENT))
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
        proof = ROOT / "docs/PICKAXE-AUDIT-PASS8.md"
        self.assertTrue(proof.is_file(), "pass 8 proof doc missing")
        pdoc = text(proof)
        for n in range(1, 21):
            self.assertIn(f"## Round {n:02d}", pdoc, f"round {n} missing from pass 8 doc")
        self.assertIn("Studio Play", pdoc)
        tests = sorted((ROOT / "scripts/test").glob("test_pickaxe_feel_pass8_round*.py"))
        self.assertEqual(20, len(tests), "twenty pass 8 round test files")
        ledger = text(ROOT / "docs/PROOF-LEDGER.md")
        rows = re.findall(r"^\| pickaxe feel pass 8 \| (\d\d) \|.*\| TEST ONLY \|$", ledger, flags=re.M)
        self.assertEqual([f"{n:02d}" for n in range(1, 21)], rows)
if __name__ == "__main__":
    unittest.main()
