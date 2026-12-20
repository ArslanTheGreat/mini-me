"""Pass 112 generator: 20 fail-first Studio Play pack checks (TEST ONLY docs task)."""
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
    walk = d.split("## Phone-only sitting")[0]
    phone = d.split("## Phone-only sitting")[1].split("## Where these steps come from")[0]
    steps = re.findall(r"^- \\[ \\] \\*\\*Step (\\d+) \\[(Laptop|Phone|Both)\\]\\*\\* (.+?) \\*\\*Expected:\\*\\* (.+)$", walk, re.M)
    psteps = re.findall(r"^- \\[ \\] \\*\\*Step (\\d+)\\*\\* (.+?) \\*\\*Expected:\\*\\* (.+)$", phone, re.M)
    return d, walk, phone, steps, psteps
def linked(t):
    t.assertTrue(DOC.exists(), "Studio Play pack missing")
    for path, name in ((OWNER, "OWNER-DECISIONS"), (BUCK, "BUCK-HANDOFF"), (CURRENT, "CURRENT-STATE")):
        t.assertIn("STUDIO-PLAY-PACK.md", txt(path), name + " link missing")
    top = txt(BOARD)
    first = top[top.index("### ["):]
    block = first.split("\\n\\n")[1]
    t.assertIn("STUDIO-PLAY-PACK.md", block, "board heading does not point at pack")
class PickaxeFeelPass112Round{n:02d}Test(unittest.TestCase):
    def test_round_{n:02d}_{slug}(self):
        linked(self)
        d, walk, phone, steps, psteps = parts()
{body}
if __name__ == "__main__":
    unittest.main()
'''
tests = [
("pack says a Play run is the only way to close items and states TEST ONLY no source change", "scope", '''        self.assertIn("A Studio Play run is the only thing that can close these items", d)
        self.assertIn("TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish", d)
        self.assertIn("R6 only, C0 only, no Right Shoulder.Transform, no R15", d)
        self.assertIn("no player source, protected file, card art, Gemkin data or ladder changed", d)
        self.assertIn("Boofy HUD files untouched", d)
        self.assertIn("60 steps", d)
        self.assertIn("44 on laptop or either device, 16 phone only", d)'''),
("walk has 60 numbered steps in order, each with a tick box", "numbering", '''        self.assertEqual(len(steps), 60)
        self.assertEqual([int(s[0]) for s in steps], list(range(1, 61)))
        for num, dev, action, expected in steps:
            self.assertTrue(action.strip(), num)
            self.assertTrue(expected.strip(), num)
        self.assertEqual(d.count("- [ ] **Step "), 60 + 16)'''),
("every step has a device tag and one expected result; 16 phone and 44 laptop or both", "tags_expected", '''        tags = [s[1] for s in steps]
        self.assertEqual(tags.count("Phone"), 16)
        self.assertEqual(tags.count("Laptop") + tags.count("Both"), 44)
        self.assertTrue(all(s[3].strip() for s in steps))
        self.assertIn("Tags: **[Laptop]** = laptop only, **[Phone]** = phone only, **[Both]** = either device", d)'''),
("failure reporting is by step number with a clear example", "failure_report", '''        self.assertIn("report only the step number and what you saw", d)
        self.assertIn("step 14: reveal played twice", d)
        self.assertIn("step 24: two wait lines showed", d)'''),
("groups follow world order: spawn, plaza, bench, travel door, Great Tree, cave, deep, death, card, pickaxe", "world_order", '''        headers = ["## 1. Spawn and street", "## 2. Plaza", "## 3. Cutting House bench", "## 4. Travel door both ways", "## 5. Great Tree route with a full party", "## 6. Cave", "## 7. Deep zone", "## 8. Death and respawn", "## 9. Card page and a find", "## 10. Pickaxe basics"]
        pos = [d.index(h) for h in headers]
        self.assertEqual(pos, sorted(pos))
        for lo, hi, label in ((1, 8, "1. Spawn"), (9, 16, "2. Plaza"), (17, 20, "3. Bench"), (21, 28, "4. Door"), (29, 32, "5. Tree"), (33, 35, "6. Cave"), (36, 38, "7. Deep"), (39, 41, "8. Death"), (42, 46, "9. Card"), (47, 60, "10. Pickaxe")):
            nums = [int(s[0]) for s in steps if lo <= int(s[0]) <= hi]
            self.assertEqual(nums, list(range(lo, hi + 1)), label)
            self.assertIn(f"steps {lo}-{hi}", d)'''),
("spawn and street steps cover cold boot, hints, talk text, guide hide, narrow bar and lantern", "spawn_street", '''        chunk = "\\n".join(" ".join(s) for s in steps if int(s[0]) <= 8)
        for needle in ("Cold boot on the laptop", "Cold boot on the phone", "Guidance hint", "does not dodge the old banner rect", "one banner shows, the next queues", "Ready?", "Get ready: now", "Hide the guide", "two-row bottom bar", "Hold the lantern"):
            self.assertIn(needle, chunk)'''),
("plaza steps cover close pair, reward, card page, filters, reveal, party and wall clip", "plaza", '''        chunk = "\\n".join(" ".join(s) for s in steps if 9 <= int(s[0]) <= 16)
        for needle in ("anwe and coby", "5.00 studs", "25 Shards and 3 EXP", "Open the card page over the world party cards", "family and rank filters", "sum to 43", "reveal cinema", "full party of three", "leave and rejoin", "cliff edge"):
            self.assertIn(needle, chunk)'''),
("Cutting House bench steps cover solid bench, cut core, card wall and locked hint", "bench", '''        chunk = "\\n".join(" ".join(s) for s in steps if 17 <= int(s[0]) <= 20)
        for needle in ("Cutting House bench", "sits on solid ground", "Talk to Bram", "cut a core", "beside the Cutting House wall", "does not clip", "bottom of the mine", "320 px"):
            self.assertIn(needle, chunk)'''),
("travel door steps cover wait line, phone fit, card page, A-B-A, failed route, mute, both ways and leave zone", "travel", '''        chunk = "\\n".join(" ".join(s) for s in steps if 21 <= int(s[0]) <= 28)
        for needle in ("Wait 8", "Wait 1", "280 px", "no wrap and no clipping", "card page open from `Wait 8` through cooldown end", "door A, then door B, then door A", "one wait line only", "This route is not open yet.", "street bed stays muted", "other place and come back", "Leave the door zone", "teleport away"):
            self.assertIn(needle, chunk)'''),
("Great Tree route steps cover full party, door arrival, settle and stair clamp and card page", "great_tree", '''        chunk = "\\n".join(" ".join(s) for s in steps if 29 <= int(s[0]) <= 32)
        for needle in ("full party of three", "Great Tree route", "stairs and deck", "travel door to another zone", "same slots", "stand still for 1.2 s", "settle without jitter", "stair clamp", "Open the card page with the full party"):
            self.assertIn(needle, chunk)'''),
("cave and deep steps cover zone entry, 14 stud find prompt, hint, deep floor and wall clip", "cave_deep", '''        chunk = "\\n".join(" ".join(s) for s in steps if 33 <= int(s[0]) <= 38)
        for needle in ("cave at the mine mouth", "zone changes", "cave find spot", "within 14 studs and not at 15", "mine mouth", "hint and open a talk box", "deep tunnel to the bottom of the mine", "bottom of the mine", "deep find spot", "deep zone wall", "no NPC hovers"):
            self.assertIn(needle, chunk)'''),
("death and respawn steps cover cross-zone arrival, mid-swing respawn and ride or card page clear", "death", '''        chunk = "\\n".join(" ".join(s) for s in steps if 39 <= int(s[0]) <= 41)
        for needle in ("Die in the cave or deep zone", "respawn in another zone", "once each in the same slots", "does not walk back", "Die during a pickaxe swing", "no stuck pose", "first click is one swing starting straight down", "Die while riding or with the card page open", "ride and card page clear"):
            self.assertIn(needle, chunk)'''),
("card page and find steps cover wait line, locked veil, reward, page close and longest hints at 280", "card_find", '''        chunk = "\\n".join(" ".join(s) for s in steps if 42 <= int(s[0]) <= 46)
        for needle in ("travel wait line, open the card page", "line hides under the page", "locked girl", "veil drops on meet", "face and detail show the same hint", "25 Shards and 3 EXP once", "repeat pays zero", "Close the page after a reveal", "party stays in place", "280 px", "Wellmouth street", "Wellmouth plaza", "Cutting House bench", "bottom of the mine", "Great Tree route"):
            self.assertIn(needle, chunk)'''),
("pickaxe basics steps cover carry, three-swing pattern, hold check, gaps, pitch, reach, grip, fallback, swaps, lantern, rejoin, output and seam", "pickaxe_basics", '''        chunk = "\\n".join(" ".join(s) for s in steps if 47 <= int(s[0]) <= 60)
        for needle in ("wood pickaxe", "rests on the shoulder", "straight down, left diagonal, right diagonal", "one click makes one arc and one hit", "Hold the mouse button", "MINE-HIT", "0.703 s uranium", "no beat is skipped", "higher pitch and smaller arc", "every neighbour pair differs", "13.0 hits and 13.2 never hits", "20% bigger", "eight tiers in hand", "GRIP", "missing MeshPart", "visible part fallback", "30 times in 10 seconds", "lantern, then bare hand", "leave the game at once", "ready lines once per session", "tagged fault twice in one second", "PRINTS", "no marker, feel pass tag or ready token", "carry and swing all eight tiers"):
            self.assertIn(needle, chunk)'''),
("phone-only sitting gathers every Phone step with the same numbers and one expected line each", "phone_sitting", '''        pnums = [int(p[0]) for p in psteps]
        pn_walk = [int(s[0]) for s in steps if s[1] == "Phone"]
        self.assertEqual(pnums, pn_walk)
        self.assertEqual(pnums, [2, 7, 12, 13, 14, 15, 19, 20, 22, 29, 32, 43, 44, 45, 46, 60])
        self.assertEqual(len(pnums), 16)
        self.assertIn("## Phone-only sitting (do these 16 steps together)", d)
        self.assertIn("Do these steps in one sitting on the phone", d)
        for num, action, expected in psteps:
            self.assertTrue(action.strip() and expected.strip(), num)'''),
("phone-only steps are one contiguous block that comes after the main walk", "phone_order", '''        self.assertLess(d.index("## 10. Pickaxe basics"), d.index("## Phone-only sitting"))
        phone_block = d[d.index("## Phone-only sitting"):d.index("## Where these steps come from")]
        self.assertEqual(phone_block.count("- [ ] **Step "), 16)
        self.assertNotIn("[Laptop]", phone_block)
        self.assertNotIn("[Both]", phone_block)
        self.assertIn("same numbers as above", phone_block)'''),
("pack is linked from OWNER-DECISIONS, BUCK-HANDOFF and CURRENT-STATE and one Central-time BUCK heading points at it", "links", '''        for path, name in ((OWNER, "OWNER-DECISIONS.md"), (BUCK, "BUCK-HANDOFF.md"), (CURRENT, "CURRENT-STATE.md")):
            self.assertIn("STUDIO-PLAY-PACK.md", txt(path), name)
        top = txt(BOARD)
        first = top[top.index("### ["):]
        heading = first.splitlines()[0]
        block = first.split("\\n\\n")[1]
        self.assertIn("FROM: BUCK", heading)
        self.assertIn("CST", heading)
        self.assertIn("STUDIO-PLAY-PACK.md", block)'''),
("pack sources come from all four lanes", "sources", '''        tail = d[d.index("## Where these steps come from"):]
        for needle in ("Pickaxe lane", "Card lane", "NPC lane", "Map lane", "PICKAXE-FEEL-PASS104.md", "PICKAXE-FEEL-PASS110.md", "CARD-AUDIT-PASS73.md", "NPC-AUDIT-PASS64.md", "MAP-AUDIT-PASS67.md"):
            self.assertIn(needle, tail)'''),
("docs guards: no player source, protected file, ladder, card art or Gemkin data changed", "guards", '''        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], "8c60774110486de2")
        self.assertEqual(hashlib.sha256(CLIENT.read_bytes()).hexdigest()[:16], "5d12a3da7253bdc5")
        self.assertEqual(len(JUICE.read_bytes()), 39766)
        for path in (CARRY, CLIENT, JUICE, PICKAXE, MINELIFE, SAVE, PHYSICAL, LADDER, GEMKIN_M, GEMKIN_P):
            self.assertNotIn("FEEL_PASS_112", txt(path))
        self.assertIn('price = 0, exp = 0, speed = 1.00, gap = 0.900', txt(LADDER))
        self.assertIn('price = 48000, exp = 3000, speed = 1.28, gap = 0.703', txt(LADDER))
        self.assertIn("no player source, protected file, card art, Gemkin data or ladder changed", d)
        self.assertIn("Boofy HUD files untouched", d)'''),
("close-out names docs only, 0 Studio Play frames, no Studio writes, no save, no publish", "closeout", '''        tail = d[d.index("## Close-out"):]
        self.assertIn("Pass 112 is TEST ONLY: docs, tests and close-out only", tail)
        self.assertIn("No player source, protected file, card art, Gemkin data or ladder changed", tail)
        self.assertIn("0 Studio Play frames, no Studio writes, no save, no publish", tail)
        self.assertIn("Boofy HUD files untouched", tail)'''),
]
assert len(tests) == 20, len(tests)
for i, (title, slug, body) in enumerate(tests, 1):
    (OUT / f"test_pickaxe_feel_pass112_round{i:02d}.py").write_text(HEAD.format(n=i, title=title, slug=slug, body=body), encoding="utf-8")
print("wrote", len(tests), "tests")
