"""Pickaxe feel pass 110 round 10: target 1: session script grounds every step in real source values and never writes a save or Studio frame (TEST ONLY)."""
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
class PickaxeFeelPass110Round10Test(unittest.TestCase):
    def test_round_10_session_source(self):
        self.assertTrue(DOC.exists(), "pass 110 doc missing")
        self.assertTrue(LOG.exists(), "pass 110 session log missing")
        doc = txt(DOC)
        log = txt(LOG)
        s = txt(SCRIPT)
        self.assertIn("not a Studio Play recording", s)
        self.assertIn("writes no game save", s)
        self.assertIn("PATTERN_CONTACT_FRAMES = { 7, 7, 7 }", txt(CLIP))
        self.assertIn("{1: 2, 2: 3, 3: 1}[pattern_now]", s)
        self.assertIn("state.tierEpoch = (state.tierEpoch or 0) + 1", txt(CLIENT))
        self.assertIn("0.900", s)
        self.assertIn("0.874", s)
        self.assertIn("same save", s)
        self.assertNotIn("Studio Play frames recorded", s)
        parity(self)
if __name__ == "__main__":
    unittest.main()
