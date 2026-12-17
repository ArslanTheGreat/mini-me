"""Pickaxe feel pass 1 round 20: summary print, proof doc, ledger rows, parity and scope (TEST ONLY)."""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"
JUICE = SRC / "shared" / "PickaxeJuice.luau"
JUICE_CLIENT = SRC / "client" / "PickaxeJuiceClient.luau"
CARRY = SRC / "client" / "PickaxeCarry.luau"
PICKAXE_CLIENT = SRC / "client" / "PickaxeClient.luau"


def raw(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in raw(path).splitlines())


class Round20PassClose(unittest.TestCase):
    def test_summary_docs_ledger_parity_and_scope(self) -> None:
        j = code(JUICE)
        self.assertIn("function PickaxeJuice.fxSummary(): string", j)
        summary = j[j.index("function PickaxeJuice.fxSummary"):j.index("function PickaxeJuice.profile")]
        for part in ('if PickaxeJuice.on("sparks") then "on" else "off"', 'if PickaxeJuice.on("impactFrames") then "on" else "off"',
                     'PickaxeJuice.linger("impactFrameSeconds", 0.06)', 'PickaxeJuice.linger("slashSeconds", 1.0)'):
            self.assertIn(part, summary)
        jc = raw(JUICE_CLIENT)
        self.assertIn('print("[Juice] feel ready: " .. Juice.fxSummary())', jc)
        self.assertIn('print(string.format("[Juice] ready: %s, hit juice only, %d tier profiles",', jc)

        pairs = [
            (CARRY, MAP / "Client" / "PickaxeCarry.luau"),
            (PICKAXE_CLIENT, MAP / "Client" / "PickaxeClient.luau"),
            (JUICE, MAP / "Shared" / "PickaxeJuice.luau"),
            (JUICE_CLIENT, MAP / "Client" / "PickaxeJuiceClient.luau"),
        ]
        for beta, copy in pairs:
            self.assertTrue(copy.is_file(), str(copy))
            self.assertEqual(beta.read_bytes(), copy.read_bytes(), str(copy) + " must match BETA byte for byte")

        for path in (CARRY, PICKAXE_CLIENT, JUICE, JUICE_CLIENT):
            c = code(path)
            self.assertNotIn(".Transform", c, path.name)
            self.assertNotIn("R15", c, path.name)

        proof = ROOT / "docs" / "PICKAXE-AUDIT-PASS1.md"
        self.assertTrue(proof.is_file(), "pass 1 proof doc missing")
        pdoc = raw(proof)
        for n in range(1, 21):
            self.assertIn(f"## Round {n:02d}", pdoc, f"round {n} missing from pass 1 doc")
        self.assertIn("PICKAXE-FEEL-RESEARCH.md", pdoc)
        self.assertIn("Studio Play", pdoc)

        research = ROOT / "docs" / "PICKAXE-FEEL-RESEARCH.md"
        self.assertTrue(research.is_file())
        rdoc = raw(research)
        self.assertGreaterEqual(len(re.findall(r"https?://", rdoc)), 4)
        self.assertIn("shoulder", rdoc.lower())
        self.assertIn("impact frame", rdoc.lower())
        self.assertIn("spark", rdoc.lower())

        tests = sorted((ROOT / "scripts" / "test").glob("test_pickaxe_anim_pass1_round*.py"))
        self.assertEqual(20, len(tests), "twenty round test files")

        ledger = raw(ROOT / "docs" / "PROOF-LEDGER.md")
        rows = re.findall(r"^\| pickaxe feel pass 1 \| (\d\d) \|.*\| TEST ONLY \|$", ledger, flags=re.M)
        self.assertEqual([f"{n:02d}" for n in range(1, 21)], rows)


if __name__ == "__main__":
    unittest.main()
