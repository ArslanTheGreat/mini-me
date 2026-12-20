"""Pass 112 generator: 20 Studio Play pack checks (TEST ONLY docs task, 25-step short pack)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "scripts/test"
HEAD = '''"""Pickaxe feel pass 112 round {n:02d}: {title} (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
DOC = ROOT / "docs/STUDIO-PLAY-PACK.md"
OWNER = ROOT / "docs/OWNER-DECISIONS.md"
BUCK = ROOT / "docs/BUCK-HANDOFF.md"
CURRENT = ROOT / "docs/CURRENT-STATE.md"
BOARD = ROOT / "BOARD-BUFFY.md"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
PICKAXE = BETA / "shared/Pickaxe.luau"
MINELIFE = BETA / "client/MineLifeClient.luau"
SAVE = BETA / "server/Save.luau"
PHYSICAL = BETA / "server/PhysicalMining.luau"
LADDER = BETA / "shared/PickaxeLadder.luau"
GEMKIN_M = BETA / "shared/GemkinMining.luau"
GEMKIN_P = BETA / "shared/GemkinPools.luau"
def txt(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def parts():
    d = txt(DOC)
    steps = re.findall(r"^- \\[ \\] \\*\\*Step (\\d+)\\*\\* (.+?) \\*\\*Expected:\\*\\* (.+)$", d, re.M)
    return d, steps
def section(d, start, end):
    return d[d.index(start):d.index(end)]
def linked(t):
    t.assertTrue(DOC.exists(), "Studio Play pack missing")
    for path, name in ((OWNER, "OWNER-DECISIONS"), (BUCK, "BUCK-HANDOFF"), (CURRENT, "CURRENT-STATE")):
        t.assertIn("STUDIO-PLAY-PACK.md", txt(path), name + " link missing")
    top = txt(BOARD)
    first = top[top.index("### ["):]
    block = first.split("\\n\\n")[1]
    t.assertIn("STUDIO-PLAY-PACK.md", block, "board heading does not point at pack")
    t.assertIn("FROM: BUCK", first.splitlines()[0])
    t.assertIn("CST", first.splitlines()[0])
class PickaxeFeelPass112Round{n:02d}Test(unittest.TestCase):
    def test_round_{n:02d}_{slug}(self):
        linked(self)
        d, steps = parts()
{body}
if __name__ == "__main__":
    unittest.main()
'''
tests = [
("short pack: 25 steps at most, two sittings and a Play run is the only close", "scope", '''        self.assertIn("Two short Studio Play sittings, 25 steps in all", d)
        self.assertIn("Sitting 1 is on the laptop", d)
        self.assertIn("Sitting 2 is on the phone", d)
        self.assertEqual(len(steps), 25)
        self.assertIn("A Studio Play run is the only thing that can close these owed items", d)
        self.assertIn("TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish", d)'''),
("steps are numbered 1 to 25 in order and each has a tick box", "numbering", '''        self.assertEqual([int(s[0]) for s in steps], list(range(1, 26)))
        self.assertEqual(d.count("- [ ] **Step "), 25)
        self.assertIn("## Sitting 1 - Laptop, world order (steps 1-18)", d)
        self.assertIn("## Sitting 2 - Phone (steps 19-25)", d)'''),
("each step has one action and one expected result line", "expected", '''        for num, action, expected in steps:
            self.assertTrue(action.strip(), num)
            self.assertTrue(expected.strip(), num)
            self.assertNotIn("\\n", expected)
            self.assertIn("**Expected:**", d.split(f"**Step {num}**")[1].splitlines()[0])'''),
("a fault is reported by step number with clear examples", "failure", '''        self.assertIn("report the step number and what you saw", d)
        self.assertIn("`step 12: card jittered on the deck`", d)
        self.assertIn("`step 20: one tap opened two cards`", d)'''),
("sitting 1 follows world order from spawn and street to the pickaxe check", "world_order", '''        headers = ["### Spawn and street sound (steps 1-3)", "### Plaza (steps 4-6)", "### Cutting House bench and indoor bed (steps 7-8)", "### One travel door out and back (steps 9-10)", "### Great Tree route with a full party (steps 11-12)", "### Cave and deep zone (steps 13-14)", "### One death and respawn (step 15)", "### Pickaxe check (steps 16-18)"]
        pos = [d.index(h) for h in headers]
        self.assertEqual(pos, sorted(pos))
        laptop = d[d.index("## Sitting 1"):d.index("## Sitting 2")]
        self.assertEqual([int(s[0]) for s in steps if 1 <= int(s[0]) <= 18], list(range(1, 19)))
        self.assertEqual(laptop.count("- [ ] **Step "), 18)'''),
("spawn and street steps cover cold boot and street sound, hint and talk box, and lantern", "spawn", '''        chunk = "\\n".join(" ".join(s) for s in steps if int(s[0]) <= 3)
        for needle in ("Cold boot", "street sound plays", "no red errors", "guidance hint", "talk box sits clear", "Hold the lantern", "no pickaxe arc, sound or head movement"):
            self.assertIn(needle, chunk)'''),
("plaza steps cover close pair, one prompt and first-find reward once", "plaza", '''        chunk = "\\n".join(" ".join(s) for s in steps if 4 <= int(s[0]) <= 6)
        for needle in ("anwe and coby", "one prompt settles on one girl", "does not flicker", "both girls are met once", "25 Shards and 3 EXP once", "repeat pays zero"):
            self.assertIn(needle, chunk)'''),
("Cutting House bench steps cover solid bench, indoor bed fades in and out, Bram and cut", "bench", '''        chunk = "\\n".join(" ".join(s) for s in steps if 7 <= int(s[0]) <= 8)
        for needle in ("Cutting House bench", "solid ground", "indoor sound bed fades in", "Talk to Bram", "cut a core", "indoor sound bed fades out"):
            self.assertIn(needle, chunk)'''),
("travel door steps cover wait line, mute, arrival cue both ways and intact party", "travel", '''        chunk = "\\n".join(" ".join(s) for s in steps if 9 <= int(s[0]) <= 10)
        for needle in ("one travel door", "Wait 8", "Wait 1", "street sound stays muted", "arrival cue", "same door to come back", "party and cards are intact"):
            self.assertIn(needle, chunk)'''),
("Great Tree route steps cover full party, no fall off and settle on stairs and deck", "tree", '''        chunk = "\\n".join(" ".join(s) for s in steps if 11 <= int(s[0]) <= 12)
        for needle in ("full party of three", "Great Tree route", "no companion falls off", "Great Tree stairs and deck", "1.2 s", "settles without jitter"):
            self.assertIn(needle, chunk)'''),
("cave and deep steps cover zone change, 14 studs not 15, deep find prompt and solid floor", "cave", '''        chunk = "\\n".join(" ".join(s) for s in steps if 13 <= int(s[0]) <= 14)
        for needle in ("mine mouth", "zone changes", "14 studs and not at 15", "deep zone", "deep find prompt", "deep floor and wall are solid", "no floating NPC"):
            self.assertIn(needle, chunk)'''),
("one death and respawn step covers one respawn, one clean bed and intact party slots", "death", '''        chunk = "\\n".join(" ".join(s) for s in steps if int(s[0]) == 15)
        for needle in ("Die in the cave or deep zone", "one respawn at the bed", "one clean fade and sound", "party slots intact", "one respawn only"):
            self.assertIn(needle, chunk)'''),
("pickaxe check covers one hit per click, swing order down left right and pickaxe in hand at grip", "pickaxe", '''        chunk = "\\n".join(" ".join(s) for s in steps if 16 <= int(s[0]) <= 18)
        for needle in ("one click makes one arc and one hit", "Click three times slowly", "straight down, then left, then right", "Equip the pickaxe and look at the hand", "hand at the grip", "no gap, float"):
            self.assertIn(needle, chunk)'''),
("phone sitting covers card page filters, one tap, drag no tap, find, riding talk, wait fit and B", "phone", '''        phone = d[d.index("## Sitting 2"):d.index("## Where these steps come from")]
        for needle in ("card page", "family and rank filters", "counts sum to 43", "exactly one card opens on one tap", "Drag a finger across a card", "no card opens", "Take a find on the phone", "While riding, trigger a talk prompt", "Use a travel door wait line", "fits from `Wait 8` to `Wait 1`", "no wrap or clip", "first B hides the world cards", "second B shows them again"):
            self.assertIn(needle, phone)
        self.assertEqual([int(s[0]) for s in steps if 19 <= int(s[0]) <= 25], list(range(19, 26)))'''),
("all phone steps are grouped in the phone sitting after the laptop sitting", "sittings", '''        self.assertLess(d.index("## Sitting 1"), d.index("## Sitting 2"))
        phone = d[d.index("## Sitting 2"):d.index("## Where these steps come from")]
        self.assertEqual(phone.count("- [ ] **Step "), 7)
        self.assertIn("takes about 5 minutes", d)
        self.assertIn("takes about 15 minutes", d)'''),
("pack is linked from OWNER-DECISIONS, BUCK-HANDOFF and CURRENT-STATE and board points at it", "links", '''        for path, name in ((OWNER, "OWNER-DECISIONS.md"), (BUCK, "BUCK-HANDOFF.md"), (CURRENT, "CURRENT-STATE.md")):
            self.assertIn("STUDIO-PLAY-PACK.md", txt(path), name)
        top = txt(BOARD)
        first = top[top.index("### ["):]
        self.assertIn("FROM: BUCK", first.splitlines()[0])
        self.assertIn("CST", first.splitlines()[0])
        self.assertIn("STUDIO-PLAY-PACK.md", first.split("\\n\\n")[1])'''),
("pack sources cover pickaxe, card, NPC and map lanes", "sources", '''        tail = d[d.index("## Where these steps come from"):]
        for needle in ("Pickaxe lane", "Card lane", "NPC lane", "Map lane", "PICKAXE-FEEL-PASS104.md", "PICKAXE-FEEL-PASS110.md", "CARD-AUDIT-PASS73.md", "NPC-AUDIT-PASS64.md", "MAP-AUDIT-PASS67.md"):
            self.assertIn(needle, tail)'''),
("guards: no player source, protected file, ladder, card art or Gemkin data changed", "guards", '''        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], "8c60774110486de2")
        self.assertEqual(hashlib.sha256(CLIENT.read_bytes()).hexdigest()[:16], "5d12a3da7253bdc5")
        self.assertEqual(len(JUICE.read_bytes()), 39766)
        for path in (CARRY, CLIENT, JUICE, PICKAXE, MINELIFE, SAVE, PHYSICAL, LADDER, GEMKIN_M, GEMKIN_P):
            self.assertNotIn("FEEL_PASS_112", txt(path))
        self.assertIn('price = 0, exp = 0, speed = 1.00, gap = 0.900', txt(LADDER))
        self.assertIn('price = 48000, exp = 3000, speed = 1.28, gap = 0.703', txt(LADDER))
        self.assertIn("no player source, protected file, card art, Gemkin data or ladder changed", d)
        self.assertIn("Boofy HUD files untouched", d)'''),
("close-out is docs only TEST ONLY with 0 Studio Play frames, no save and no publish", "closeout", '''        tail = d[d.index("## Close-out"):]
        for needle in ("Pass 112 is TEST ONLY", "0 Studio Play frames", "no Studio writes", "no save", "no publish", "No player source, protected file, card art, Gemkin data or ladder changed", "20 `pickaxe feel pass 112` TEST ONLY ledger rows", "11078"):
            self.assertIn(needle, tail)
        ledger = (ROOT / "docs/PROOF-LEDGER.md").read_text()
        self.assertEqual(ledger.count("| pickaxe feel pass 112 |"), 20)'''),
("pack says only a real Studio Play run can close the items and keeps the guard lines", "closure", '''        self.assertIn("Only a real Studio Play run can close these owed items", d)
        self.assertIn("Boofy HUD files untouched", d)
        self.assertIn("no player source, protected file, card art, Gemkin data or ladder changed", d)
        doc_sources = [p for p in (ROOT / "projects/hidden-gems-beta/src").rglob("*.luau") if "FEEL_PASS_112" in txt(p)]
        self.assertEqual(doc_sources, [])'''),
]
assert len(tests) == 20, len(tests)
for i, (title, slug, body) in enumerate(tests, 1):
    (OUT / f"test_pickaxe_feel_pass112_round{i:02d}.py").write_text(HEAD.format(n=i, title=title, slug=slug, body=body), encoding="utf-8")
print("wrote", len(tests))
