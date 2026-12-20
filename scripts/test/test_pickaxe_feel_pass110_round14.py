"""Pickaxe feel pass 110 round 14: target 3: all Pickaxe BETA/map pairs listed; 9 identical, 3 protected mismatches reported as pass 98 Part A (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
PICKAXE = BETA / "shared/Pickaxe.luau"
CLIP = BETA / "shared/PickaxeClip.luau"
HIT = BETA / "shared/PickaxeHit.luau"
IK = BETA / "shared/PickaxeIK.luau"
LADDER = BETA / "shared/PickaxeLadder.luau"
MOTOR = BETA / "shared/PickaxeMotorChain.luau"
SWING = BETA / "shared/PickaxeSwing.luau"
TIERS = BETA / "shared/PickaxeTiers.luau"
MINELIFE = BETA / "client/MineLifeClient.luau"
SAVE = BETA / "server/Save.luau"
CONFIG = BETA / "shared/Config.luau"
PHYSICAL = BETA / "server/PhysicalMining.luau"
DOC = ROOT / "docs/PICKAXE-FEEL-PASS110.md"
SUM = ROOT / "captures/pickaxe-feel-pass110/ARSLAN-SUMMARY.md"
BASE = ROOT / "captures/pickaxe-feel-pass110"
LOG = BASE / "logs/session.txt"
RUN1 = BASE / "logs/run1.txt"
RUN2 = BASE / "logs/run2.txt"
CMP = BASE / "logs/compare.txt"
SCRIPT = BASE / "session.py"
def txt(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in txt(path).splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def summary_section(t):
    doc = txt(DOC)
    i = doc.index("## Arslan summary")
    j = doc.find("\n## ", i + 5)
    return doc[i:] if j < 0 else doc[i:j]
class PickaxeFeelPass110Round14Test(unittest.TestCase):
    def test_round_14_all_pairs(self):
        self.assertTrue(DOC.exists(), "pass 110 doc missing")
        self.assertTrue(LOG.exists(), "pass 110 session log missing")
        doc = txt(DOC)
        log = txt(LOG)
        pairs = []
        for sub, cap in (("client", "Client"), ("shared", "Shared")):
            for f in sorted((BETA / sub).glob("Pickaxe*.luau")):
                m = MAP / cap / f.name
                if m.exists():
                    pairs.append((sub + "/" + f.name, hashlib.sha256(f.read_bytes()).hexdigest()[:16], hashlib.sha256(m.read_bytes()).hexdigest()[:16], f.read_bytes() == m.read_bytes()))
        self.assertEqual(len(pairs), 12)
        identical = [p for p in pairs if p[3]]
        mismatch = [p for p in pairs if not p[3]]
        self.assertEqual(len(identical), 9)
        self.assertEqual([p[0] for p in mismatch], ["shared/PickaxeLadder.luau", "shared/PickaxeSwing.luau", "shared/PickaxeTiers.luau"])
        for name, hb, hm, same in pairs:
            self.assertIn(name, doc)
            if same:
                self.assertEqual(hb, hm)
            else:
                self.assertNotEqual(hb, hm)
        self.assertIn("9 identical", doc)
        self.assertIn("3 protected mismatches", doc)
        self.assertIn("Pass 98 Part A", doc)
        parity(self)
if __name__ == "__main__":
    unittest.main()
