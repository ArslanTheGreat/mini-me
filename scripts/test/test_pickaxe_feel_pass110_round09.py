"""Pickaxe feel pass 110 round 09: target 1 step 7: rejoin with same save confirmed stone kept, first click one swing, ready once per session (TEST ONLY)."""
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
class PickaxeFeelPass110Round09Test(unittest.TestCase):
    def test_round_09_rejoin_save(self):
        self.assertTrue(DOC.exists(), "pass 110 doc missing")
        self.assertTrue(LOG.exists(), "pass 110 session log missing")
        doc = txt(DOC)
        log = txt(LOG)
        tail = log[log.index("STEP 7 rejoin with same save"):]
        self.assertIn("STEP 7 rejoin with same save: CONFIRMED", tail)
        self.assertIn("same save unchanged", txt(SCRIPT))
        self.assertIn("join binds saved stone", txt(SCRIPT))
        self.assertIn("ready lines once per session only", txt(SCRIPT))
        self.assertIn("session_swings=6 session_arcs=6 ready_lines=4", log)
        self.assertIn("rejoin with same save", doc.lower())
        parity(self)
if __name__ == "__main__":
    unittest.main()
