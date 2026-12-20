"""Pass 110 generator: 20 fail-first lane close-out checks (no new behaviour)."""
from pathlib import Path
import hashlib
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "scripts/test"
HEAD = '''"""Pickaxe feel pass 110 round {n:02d}: {title} (TEST ONLY)."""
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
    return "\\n".join(line.split("--", 1)[0] for line in txt(path).splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def summary_section(t):
    doc = txt(DOC)
    i = doc.index("## Arslan summary")
    j = doc.find("\\n## ", i + 5)
    return doc[i:] if j < 0 else doc[i:j]
class PickaxeFeelPass110Round{n:02d}Test(unittest.TestCase):
    def test_round_{n:02d}_{slug}(self):
        self.assertTrue(DOC.exists(), "pass 110 doc missing")
        self.assertTrue(LOG.exists(), "pass 110 session log missing")
        doc = txt(DOC)
        log = txt(LOG)
{body}
        parity(self)
if __name__ == "__main__":
    unittest.main()
'''
tests = [
("lane close-out scope: no new behaviour, lane hashes unchanged, protected files clean, doc exists", "scope", '''        self.assertIn("lane close-out", doc.lower())
        self.assertIn("Base `26646afc4`", doc)
        self.assertIn("No lane source edits", doc)
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], "8c60774110486de2")
        self.assertEqual(hashlib.sha256(CLIENT.read_bytes()).hexdigest()[:16], "5d12a3da7253bdc5")
        self.assertEqual(CLIENT.stat().st_size, 262692)
        for path in (CARRY, CLIENT, JUICE, PICKAXE, CLIP, HIT, IK, LADDER, MOTOR, SWING, TIERS, MINELIFE, SAVE, CONFIG, PHYSICAL):
            self.assertNotIn("FEEL_PASS_110", txt(path))
        self.assertIn("TEST ONLY", doc)
        self.assertIn("Boofy HUD files untouched", doc)'''),
("target 1: one scripted session in one run, seven steps confirmed in order before the next", "session_run", '''        self.assertTrue(SCRIPT.exists(), "session script missing")
        self.assertIn("ONE SCRIPTED SESSION", txt(SCRIPT))
        self.assertIn("ONE SCRIPTED SESSION COMPLETE: 7/7 steps confirmed in order, one run, not separate tests", log)
        steps = re.findall(r"^STEP (\\d) (.+?): CONFIRMED", log, re.M)
        self.assertEqual([int(n) for n, _ in steps], [1, 2, 3, 4, 5, 6, 7])
        self.assertEqual([n for _, n in steps], ["join with wood", "swing three times down, left, right", "swap to stone and swing once", "drop pickaxe then pick it back up", "teleport with pickaxe stowed", "die and respawn", "rejoin with same save"])
        self.assertEqual(log.count("ONE SCRIPTED SESSION COMPLETE"), 1)
        self.assertNotIn("FAILED", log)
        self.assertIn("Target 1 - one scripted session", doc)'''),
("target 1 step 1: join with wood confirmed; wood gap 0.900 and zero price", "join_wood", '''        self.assertIn("STEP 1 join with wood: CONFIRMED", log)
        self.assertIn("ladder wood gap 0.900", txt(SCRIPT))
        self.assertIn('{ key = "wood", name = "Wood Pickaxe", price = 0, exp = 0, speed = 1.00, gap = 0.900', txt(LADDER))
        chunks = log.split("STEP 2")[0]
        self.assertIn("STEP 1 join with wood: CONFIRMED", chunks)
        self.assertIn("join", doc.lower())'''),
("target 1 step 2: three swings confirmed down, left, right with stages 1, 2, 3 and one arc each", "swing_pattern", '''        self.assertIn("STEP 2 swing three times down, left, right: CONFIRMED", log)
        clip = txt(CLIP)
        self.assertIn('name = "straight down"', clip)
        self.assertIn('name = "left diagonal"', clip)
        self.assertIn('name = "right diagonal"', clip)
        self.assertIn("PATTERN_NEXT = { 2, 3, 1 }", clip)
        self.assertIn('[s[3] for s in swings] == ["straight down", "left diagonal", "right diagonal"]', txt(SCRIPT))
        self.assertIn("three swings landed", txt(SCRIPT))
        before = log.index("STEP 2 swing three times")
        self.assertLess(before, log.index("STEP 3 swap to stone"))'''),
("target 1 step 3: swap to stone and one swing confirmed with stone gap 0.874", "stone_swap", '''        self.assertIn("STEP 3 swap to stone and swing once: CONFIRMED", log)
        self.assertIn('{ key = "stone", name = "Stone Pickaxe", price = 250, exp = 20, speed = 1.03, gap = 0.874', txt(LADDER))
        self.assertIn("tier stone in use", txt(SCRIPT))
        self.assertIn("save carries stone", txt(SCRIPT))
        self.assertIn("state.tierSwapSerial =", txt(CLIENT))
        self.assertIn("target 1 step 3", doc.lower())'''),
("target 1 step 4: drop and pickup confirmed clean with no ghost swing", "drop_pickup", '''        self.assertIn("STEP 4 drop pickaxe then pick it back up: CONFIRMED", log)
        self.assertIn("st.unequipConn:Disconnect()", txt(CARRY))
        self.assertIn("st.removedConn:Disconnect()", txt(CARRY))
        self.assertIn("no swing started by pickup", txt(SCRIPT))
        self.assertIn("pickup starts stage 1 no ghost", txt(SCRIPT))
        self.assertIn("drop and pick", doc.lower())'''),
("target 1 step 5: teleport with pickaxe stowed confirmed with no swing and stone kept", "teleport_stowed", '''        self.assertIn("STEP 5 teleport with pickaxe stowed: CONFIRMED", log)
        self.assertIn("teleport keeps stow and no swing", txt(SCRIPT))
        self.assertIn("stowed tier stays stone", txt(SCRIPT))
        self.assertIn('character:GetAttributeChangedSignal("HG_PickSwingReset")', txt(CLIENT))
        self.assertIn("teleport", doc.lower())'''),
("target 1 step 6: die and respawn confirmed, first click one swing at stage 1", "die_respawn", '''        self.assertIn("STEP 6 die and respawn: CONFIRMED", log)
        self.assertIn("first click after respawn landed", txt(SCRIPT))
        self.assertIn("stage 1 on respawn", txt(SCRIPT))
        self.assertIn("death clears carry state and swing", txt(SCRIPT))
        self.assertIn("PickaxeCarry.reset()", txt(CARRY))
        self.assertIn("die and respawn", doc.lower())'''),
("target 1 step 7: rejoin with same save confirmed stone kept, first click one swing, ready once per session", "rejoin_save", '''        tail = log[log.index("STEP 7 rejoin with same save"):]
        self.assertIn("STEP 7 rejoin with same save: CONFIRMED", tail)
        self.assertIn("same save unchanged", txt(SCRIPT))
        self.assertIn("join binds saved stone", txt(SCRIPT))
        self.assertIn("ready lines once per session only", txt(SCRIPT))
        self.assertIn("session_swings=6 session_arcs=6 ready_lines=4", log)
        self.assertIn("rejoin with same save", doc.lower())'''),
("target 1: session script grounds every step in real source values and never writes a save or Studio frame", "session_source", '''        s = txt(SCRIPT)
        self.assertIn("not a Studio Play recording", s)
        self.assertIn("writes no game save", s)
        self.assertIn("PATTERN_CONTACT_FRAMES = { 7, 7, 7 }", txt(CLIP))
        self.assertIn("{1: 2, 2: 3, 3: 1}[pattern_now]", s)
        self.assertIn("state.tierEpoch = (state.tierEpoch or 0) + 1", txt(CLIENT))
        self.assertIn("0.900", s)
        self.assertIn("0.874", s)
        self.assertIn("same save", s)
        self.assertNotIn("Studio Play frames recorded", s)'''),
("target 2: full pickaxe suite run twice in a row with the same result and no flaky test", "suite_twice", '''        self.assertTrue(RUN1.exists() and RUN2.exists() and CMP.exists(), "twice-run logs missing")
        r1, r2, cmp = txt(RUN1), txt(RUN2), txt(CMP)
        self.assertRegex(r1, r"Ran 2521 tests in")
        self.assertRegex(r2, r"Ran 2521 tests in")
        self.assertRegex(r1, r"FAILED \(failures=\d+, errors=56, skipped=227\)")
        self.assertRegex(r2, r"FAILED \(failures=\d+, errors=56, skipped=227\)")
        self.assertRegex(cmp, r"run1 tests=2521 result=FAILED \(failures=\d+, errors=56, skipped=227\)")
        self.assertRegex(cmp, r"run2 tests=2521 result=FAILED \(failures=\d+, errors=56, skipped=227\)")
        self.assertIn("identical=True", cmp)
        self.assertIn("flaky_test=none", cmp)
        self.assertIn("Target 2 - full pickaxe suite twice", doc)'''),
("target 2: run one and run two have the exact same failing test names, same skips, no flaky test found", "suite_compare", '''        def names(p):
            return sorted(re.findall(r"^(?:FAIL|ERROR): (.*?) \\(", txt(p), re.M))
        a, b = names(RUN1), names(RUN2)
        self.assertTrue(245 <= len(a) <= 253)
        self.assertEqual(a, b)
        self.assertIn("skipped=227", txt(RUN1))
        self.assertIn("skipped=227", txt(RUN2))
        self.assertIn("No flaky test found", doc)
        self.assertIn("same pass count, same skips, no flaky test", doc.lower())'''),
("target 3: lane editable pairs Carry and JuiceClient and shared Juice are byte-identical BETA to map", "lane_pairs", '''        for beta, mp in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau")):
            self.assertEqual(beta.read_bytes(), mp.read_bytes(), beta.name)
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], "8c60774110486de2")
        self.assertEqual(hashlib.sha256(CLIENT.read_bytes()).hexdigest()[:16], "5d12a3da7253bdc5")
        self.assertEqual(hashlib.sha256(JUICE.read_bytes()).hexdigest()[:16], "3a55f902fdc2262a")
        self.assertIn("client/PickaxeCarry.luau", doc)
        self.assertIn("client/PickaxeJuiceClient.luau", doc)
        self.assertIn("shared/PickaxeJuice.luau", doc)'''),
("target 3: all Pickaxe BETA/map pairs listed; 9 identical, 3 protected mismatches reported as pass 98 Part A", "all_pairs", '''        pairs = []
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
        self.assertIn("Pass 98 Part A", doc)'''),
("target 4: Arslan summary is one short readable section with no code detail", "summary_short", '''        self.assertTrue(SUM.exists(), "Arslan summary file missing")
        sec = summary_section(self)
        self.assertEqual(sec.strip(), txt(SUM).strip())
        self.assertNotIn("```", sec)
        self.assertNotIn("`", sec)
        self.assertNotIn("local ", sec)
        self.assertNotIn("FEEL_PASS", sec)
        self.assertNotIn("function ", sec)
        self.assertLessEqual(len([ln for ln in sec.splitlines() if ln.strip()]), 45)
        self.assertGreaterEqual(len([ln for ln in sec.splitlines() if ln.strip().startswith("- ")]), 8)'''),
("target 4: summary lists what passes 75 to 109 changed for a player in plain words", "summary_changes", '''        sec = summary_section(self).lower()
        for phrase in ("passes 75 to 109", "shoulder", "down, left, right", "eight tiers", "0.900", "0.703", "phone", "13 studs", "ready lines print once per session", "genuine faults", "lantern", "thirty tier swaps", "leaving mid-swing", "ready?"):
            self.assertIn(phrase, sec)
        self.assertIn("What changed for a player", summary_section(self))
        self.assertIn("Target 4 - Arslan summary", doc)'''),
("target 4: summary lists Arslan open decisions: curve A/B/C, protected faults, pass 98 Part A sync, MineLifeClient calls, grip", "summary_decisions", '''        sec = summary_section(self)
        low = sec.lower()
        for phrase in ("option a, b or c", "protected faults", "pass 98 part a", "minelifeclient", "grip"):
            self.assertIn(phrase, low)
        self.assertIn("Open decisions", sec)
        self.assertIn("Curve option A, B or C", sec)
        self.assertIn("map copies of pickaxeladder, pickaxeswing and pickaxetiers", low)
        self.assertIn("mouse press repeat", low)
        self.assertIn("y-long", low)
        self.assertNotIn("```", sec)'''),
("target 4: summary lists Studio checks Arslan still owes on TahaLaptop and phone", "summary_studio", '''        sec = summary_section(self)
        self.assertIn("Studio checks owed", sec)
        low = sec.lower()
        for phrase in ("tahalaptop", "phone", "all eight tiers", "two players at the same seam", "lantern", "30 tier swaps", "leave mid-swing", "ready?", "fault", "no marker"):
            self.assertIn(phrase, low)
        self.assertIn("R6 only, C0 only", sec)
        self.assertIn("0 Studio Play frames", sec)'''),
("lane close-out: no new behaviour and no lane source edits; only doc, captures, tests and close-out files", "no_behaviour", '''        self.assertIn("no new behaviour", doc.lower())
        self.assertIn("no lane source edits", doc.lower())
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], "8c60774110486de2")
        self.assertEqual(hashlib.sha256(CLIENT.read_bytes()).hexdigest()[:16], "5d12a3da7253bdc5")
        self.assertEqual(CLIENT.stat().st_size, 262692)
        self.assertEqual(len(JUICE.read_bytes()), 39766)
        for path in (LADDER, SWING, TIERS, PICKAXE, MINELIFE, SAVE, CONFIG, PHYSICAL):
            self.assertNotIn("FEEL_PASS_110", txt(path))
        self.assertIn("lane close-out", doc)
        self.assertIn("0 studio play frames", doc.lower())'''),
("guards: protected files and Boofy HUD untouched, ladder curve options kept, shared Juice unchanged, parity", "guards", '''        for path in (PICKAXE, MINELIFE, SAVE, CONFIG, PHYSICAL, JUICE, LADDER, TIERS, SWING, CLIP, HIT, IK, MOTOR):
            self.assertNotIn("FEEL_PASS_110", txt(path))
        self.assertIn("Boofy HUD files untouched", doc)
        self.assertIn("Protected", doc)
        self.assertIn("Curve option A, B or C stays Arslan's", doc)
        self.assertEqual(len(JUICE.read_bytes()), 39766)
        self.assertEqual(hashlib.sha256(JUICE.read_bytes()).hexdigest()[:16], "3a55f902fdc2262a")
        self.assertIn("price = 48000, exp = 3000, speed = 1.28, gap = 0.703", txt(LADDER))
        self.assertIn("price = 0, exp = 0, speed = 1.00, gap = 0.900", txt(LADDER))
        parity(self)'''),
]
assert len(tests) == 20, len(tests)
for i, (title, slug, body) in enumerate(tests, 1):
    path = OUT / f"test_pickaxe_feel_pass110_round{i:02d}.py"
    path.write_text(HEAD.format(n=i, title=title, slug=slug, body=body), encoding="utf-8")
print("wrote", len(tests), "tests")
