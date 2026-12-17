"""Pickaxe feel pass 2 round 20: summary, proof doc, ledger rows, parity and scope (TEST ONLY)."""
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
class Round20Close(unittest.TestCase):
    def test_summary_docs_ledger_parity_and_scope(self):
        j = code(JUICE)
        self.assertIn("PickaxeJuice.FEEL_PASS = 7", j)
        self.assertIn("function PickaxeJuice.feelSummary(): string", j)
        fs = j[j.index("function PickaxeJuice.feelSummary"):j.index("function PickaxeJuice.profile")]
        self.assertIn("PickaxeJuice.FEEL_PASS", fs)
        self.assertIn('PickaxeJuice.linger("slashSeconds", 1.0)', fs)
        self.assertIn("PickaxeCarry.FEEL_PASS = 7", code(CARRY))
        self.assertIn('print("[Pick] carry ready: pickaxe slung over the right shoulder unless swinging")', text(CARRY))
        self.assertIn('print("[Pick] carry feel pass 7 ready: run push, landing strafe cut, strafe push, turn start, walk lean, walk stop, bounce cut, turn exit boost, stage drop/lean/lift depth, return strafe hold")', text(CARRY))
        jc = text(JCLIENT)
        self.assertIn('print("[Juice] feel ready: " .. Juice.fxSummary())', jc)
        self.assertIn('print("[Juice] feel pass 7 ready: " .. Juice.feelSummary())', jc)
        pairs = [(CARRY, MAP / "Client/PickaxeCarry.luau"), (JUICE, MAP / "Shared/PickaxeJuice.luau"),
                 (JCLIENT, MAP / "Client/PickaxeJuiceClient.luau")]
        for beta, copy in pairs:
            self.assertTrue(copy.is_file(), str(copy))
            self.assertEqual(beta.read_bytes(), copy.read_bytes(), str(copy) + " must match BETA byte for byte")
        for path in (CARRY, JUICE, JCLIENT):
            c = code(path)
            self.assertNotIn(".Transform", c, path.name)
            self.assertNotIn("R15", c, path.name)
        for banned in ("WalkSpeed", "MoveDirection", "Velocity", "HG_MoveState", "IsRunning", "FloorMaterial"):
            self.assertNotIn(banned, code(CARRY))
        proof = ROOT / "docs/PICKAXE-AUDIT-PASS2.md"
        self.assertTrue(proof.is_file(), "pass 2 proof doc missing")
        pdoc = text(proof)
        for n in range(1, 21):
            self.assertIn(f"## Round {n:02d}", pdoc, f"round {n} missing from pass 2 doc")
        self.assertIn("Studio Play", pdoc)
        tests = sorted((ROOT / "scripts/test").glob("test_pickaxe_feel_pass2_round*.py"))
        self.assertEqual(20, len(tests), "twenty pass 2 round test files")
        ledger = text(ROOT / "docs/PROOF-LEDGER.md")
        rows = re.findall(r"^\| pickaxe feel pass 2 \| (\d\d) \|.*\| TEST ONLY \|$", ledger, flags=re.M)
        self.assertEqual([f"{n:02d}" for n in range(1, 21)], rows)
if __name__ == "__main__":
    unittest.main()
