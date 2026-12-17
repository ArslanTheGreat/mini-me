"""The live BETA mining wiring: every Roster girl carries her live mining data.

Live `GemkinMine` builds its ability table by looping `Roster.all` and reading `girl.mining.abilities`,
and reads `Roster.byId[id].mining` for stats and swing cycle. Before this fix live `Roster` had no
`.mining` field, so the runner saw zero girls. `HudButtons.crystalCard` also reads `girl.mining.role`
and `girl.mining.mineral` and returned early for the same reason.

The data below is the live 50-girl mining table from `docs/GIRLS-LIVE-READ-RAW.md` section 1.3:
43 Roster ids plus 7 `notyet` live-only girls (`roselle`, `isolde`, `nellmoon`, `sakura`, `oren`,
`vireo`, `halo`) and 100 abilities. The four first-ability name differences (`pippa`, `anwe`, `lyn`,
`letty`) keep both names: the repo Roster sentence keeps the repo name and `girl.mining.abilities`
keeps the live mining-table name. The canonical-name choice stays open.
"""

from __future__ import annotations

import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
ROSTER = SRC / "shared" / "Roster.luau"
HUDBUTTONS = SRC / "client" / "HudButtons.luau"

EXTRA_IDS = ("roselle", "isolde", "nellmoon", "sakura", "oren", "vireo", "halo")
NAME_DIFFS = {
    "pippa": ("Brave Stand", "Spark Chorus", "Good Cheer"),
    "anwe": ("Bark Skin", "Bark Wrap", "Green Rest"),
    "lyn": ("Low Guard", "Low Cradle", "Violet Pad"),
    "letty": ("Hearth Guard", "Hearth Bloom", "Kiln Sweep"),
}
ABILITY_TYPES = {"passive", "triggered", "conditional"}
MINING_RARITIES = {"Common", "Uncommon", "Rare", "Epic", "Legendary", "Mythical", "Diamond"}


def roster_text() -> str:
    return ROSTER.read_text(encoding="utf-8")


def roster_rows(text: str) -> dict[str, str]:
    """id -> ability sentence for every row in `local ROWS` (43 old + 7 notyet)."""
    block = text[text.index("local ROWS = {"):]
    block = block[: block.index("\n}\n") + 3]
    rows = {}
    for match in re.finditer(r'^\t\{ "(\w+)", "[^"]+", "([^"]+)", "([^"]+)", "([^"]+)", "([^"]+)",',
                             block, re.M):
        rows[match.group(1)] = match.group(5)
    return rows


def mining_block(text: str) -> str:
    start = text.find("local MINING = {")
    if start < 0:
        return ""
    end = text.index("\n}\n", start) + 3
    return text[start:end]


def mining_rows(text: str) -> dict[str, dict]:
    block = mining_block(text)
    out = {}
    for match in re.finditer(r"^\t(\w+) = \{\n(.*?)^\t\},\n", block, re.S | re.M):
        gid, body = match.group(1), match.group(2)
        def num(field: str) -> int:
            found = re.search(r"\b%s = (\d+)" % field, body)
            return int(found.group(1)) if found else -1
        def word(field: str) -> str:
            found = re.search(r'\b%s = "([^"]*)"' % field, body)
            return found.group(1) if found else ""
        abilities = [
            {
                "name": a.group(1),
                "type": a.group(2),
                "quality": int(a.group(3)),
                "bonusPercent": int(a.group(4)),
                "effect": a.group(5),
                "offline": a.group(6) == "true",
            }
            for a in re.finditer(
                r'\{ name = "([^"]+)", type = "([^"]+)", quality = (\d+), bonusPercent = (\d+), '
                r'effect = "([^"]+)", offline = (true|false) \}', body)
        ]
        out[gid] = {
            "tier": num("tier"),
            "rarity": word("rarity"),
            "mineral": word("mineral"),
            "role": word("role"),
            "Power": num("Power"),
            "Speed": num("Speed"),
            "Luck": num("Luck"),
            "Endurance": num("Endurance"),
            "total": num("total"),
            "personality": word("personality"),
            "abilities": abilities,
        }
    return out


def _luau() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.exists():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


LUAU = _luau()


def gemkinmine_visible_girls(text: str) -> int:
    """Count girls as the live GemkinMine `Roster.all` loop does: a row with `mining` attached."""
    rows = roster_rows(text)
    mining = mining_rows(text)
    attached = "g.mining = MINING[g.id]" in text
    if not attached:
        return 0
    return sum(1 for gid in rows if gid in mining)


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class GemkinMineReadContract(unittest.TestCase):
    def test_gemkinmine_loop_sees_50_girls_and_100_abilities(self) -> None:
        text = roster_text()
        rows = roster_rows(text)
        mining = mining_rows(text)
        self.assertEqual(len(rows), 50, "Roster.all must hold 43 girls plus the 7 notyet mining girls")
        self.assertEqual(set(mining), set(rows), "every Roster row must have one mining row")
        abilities = sum(len(row["abilities"]) for row in mining.values())
        self.assertEqual(abilities, 100, "50 girls x 2 abilities = 100 live mining abilities")
        self.assertIn("g.mining = MINING[g.id]", text, "Roster must attach .mining to every row")
        self.assertEqual(
            gemkinmine_visible_girls(text), 50,
            "GemkinMine reads Roster.all girls with .mining; a missing field made it see 0 girls",
        )

    def test_stats_abilities_and_player_fields_match_the_live_table(self) -> None:
        text = roster_text()
        mining = mining_rows(text)
        self.assertEqual(len(mining), 50)
        for gid, row in mining.items():
            with self.subTest(girl=gid):
                self.assertIn(row["tier"], (1, 2, 3, 4, 5))
                self.assertIn(row["rarity"], MINING_RARITIES)
                self.assertTrue(row["mineral"] and row["role"] and row["personality"])
                for stat in ("Power", "Speed", "Luck", "Endurance"):
                    self.assertGreater(row[stat], 0, f"{gid} {stat}")
                self.assertEqual(row["total"], row["Power"] + row["Speed"] + row["Luck"] + row["Endurance"])
                self.assertEqual(len(row["abilities"]), 2)
                for ability in row["abilities"]:
                    self.assertIn(ability["type"], ABILITY_TYPES)
                    self.assertTrue(ability["name"] and ability["effect"])
                    self.assertTrue(1 <= ability["quality"] <= 20)
                    self.assertGreater(ability["bonusPercent"], 0)
        mica = mining["mica"]
        self.assertEqual((mica["tier"], mica["Power"], mica["Speed"], mica["Luck"], mica["Endurance"]),
                         (1, 17, 18, 12, 9))
        self.assertEqual([a["name"] for a in mica["abilities"]], ["Steady Hand", "Thin Sheet"])
        # the recorded GemkinMine swing numbers for Mica are above zero once .mining exists
        progress = 0.05887 * mica["Power"]
        cycle = min(0.4, 0.58 / (1 + 0.5 * mica["Speed"] / 20))
        self.assertGreater(progress, 0, "Mica swing progress must not be 0")
        self.assertAlmostEqual(progress, 1.00079, places=5)
        self.assertGreater(cycle, 0, "Mica swing cycle must not be 0")
        # HudButtons.crystalCard no longer returns early: role and mineral are on girl.mining
        hud = HUDBUTTONS.read_text(encoding="utf-8")
        self.assertIn("girl.mining", hud)
        self.assertIn("p.role", hud)
        self.assertIn("p.mineral", hud)
        self.assertTrue(mica["role"] and mica["mineral"])

    def test_four_ability_name_diffs_keep_both_names(self) -> None:
        text = roster_text()
        rows = roster_rows(text)
        mining = mining_rows(text)
        for gid, (repo_name, live_first, live_second) in NAME_DIFFS.items():
            with self.subTest(girl=gid):
                self.assertTrue(rows[gid].startswith(repo_name + ":"), rows[gid])
                names = [a["name"] for a in mining[gid]["abilities"]]
                self.assertEqual(names, [live_first, live_second])
        # the other 39 Roster girls keep the same first ability name in both tables
        for gid, sentence in rows.items():
            if gid in NAME_DIFFS or gid in EXTRA_IDS:
                continue
            with self.subTest(girl=gid):
                self.assertEqual(sentence.split(":", 1)[0], mining[gid]["abilities"][0]["name"])

    def test_seven_live_only_girls_are_notyet_rows(self) -> None:
        text = roster_text()
        rows = roster_rows(text)
        mining = mining_rows(text)
        for gid in EXTRA_IDS:
            with self.subTest(girl=gid):
                self.assertIn(gid, rows)
                self.assertIn(gid, mining)
                self.assertRegex(
                    text, r'\{ "%s", "[^"]+", "[^"]+", "[^"]+", "[^"]+", "[^"]+",'
                          r' "[^"]*", "[^"]*", "[^"]*", "[^"]*", "notyet", \d+ \}' % gid,
                    f"{gid} must be a Roster row in zone notyet")
        self.assertRegex(
            text, r'notyet = \{ name = "not placed yet", base = Vector3\.new\([^)]*\), built = false \}')
        self.assertEqual(
            [gid for gid, sentence in rows.items() if gid in EXTRA_IDS and sentence],
            list(EXTRA_IDS) if all(rows[g] for g in EXTRA_IDS) else [],
            "the 7 notyet rows need a readable first-ability sentence",
        )


ROBLOX_STUB = """local Color3 = { fromRGB = function(r, g, b) return { r = r, g = g, b = b } end }
local vecMT = { __add = function(a, b) return { X = a.X + b.X, Y = a.Y + b.Y, Z = a.Z + b.Z } end }
local Vector3 = { new = function(x, y, z) return setmetatable({ X = x, Y = y, Z = z }, vecMT) end }
"""

SPEC = r"""
local Roster = require("./Roster")

local bad, checks = 0, 0
local function want(ok, what)
	checks += 1
	if not ok then
		bad += 1
		print("BAD " .. what)
	end
end

-- what the live GemkinMine Roster.all loop sees: girls with girl.mining.abilities
local withMining, abilities = 0, 0
for _, girl in ipairs(Roster.all) do
	if girl.mining and type(girl.mining.abilities) == "table" then
		withMining += 1
		abilities += #girl.mining.abilities
	end
end
want(#Roster.all == 50, "Roster.all holds 50 girls (43 + 7 notyet), got " .. tostring(#Roster.all))
want(withMining == 50, "GemkinMine sees 50 girls with mining data, got " .. tostring(withMining))
want(abilities == 100, "GemkinMine sees 100 abilities, got " .. tostring(abilities))

local mica = Roster.byId.mica
want(mica ~= nil and mica.mining ~= nil, "Roster.byId.mica.mining exists")
if mica and mica.mining then
	local p = mica.mining
	want(p.tier == 1 and p.rarity == "Common", "Mica tier 1 Common")
	want(p.Power == 17 and p.Speed == 18 and p.Luck == 12 and p.Endurance == 9, "Mica stats 17/18/12/9")
	want(p.total == 56 and p.role == "precision" and p.mineral == "Mica", "Mica total/role/mineral")
	want(#p.abilities == 2 and p.abilities[1].name == "Steady Hand" and p.abilities[2].name == "Thin Sheet",
		"Mica abilities Steady Hand + Thin Sheet")
	want(p.abilities[1].type == "triggered" and p.abilities[1].quality == 19 and p.abilities[1].bonusPercent == 15,
		"Mica ability 1 detail")
	want(p.abilities[2].type == "passive" and p.abilities[2].quality == 20 and p.abilities[2].bonusPercent == 8,
		"Mica ability 2 detail")
	local progress = 0.05887 * p.Power
	local cycle = math.min(0.4, 0.58 / (1 + 0.5 * p.Speed / 20))
	want(progress > 0, "Mica swing progress is above 0, got " .. tostring(progress))
	want(math.abs(progress - 1.00079) < 0.0001, "Mica progress 1.00079, got " .. tostring(progress))
	want(cycle > 0, "Mica swing cycle is above 0, got " .. tostring(cycle))
	want(type(mica.name) == "string" and mica.name ~= "" and type(p.role) == "string" and type(p.mineral) == "string",
		"cuts text inputs and HudButtons crystalCard fields are present")
end

-- HudButtons returns early without girl.mining; every girl the panel can get now has role + mineral
local complete = 0
for _, girl in ipairs(Roster.all) do
	local p = girl.mining
	if p and type(p.role) == "string" and p.role ~= "" and type(p.mineral) == "string" and p.mineral ~= ""
		and type(p.rarity) == "string" and type(p.tier) == "number" then
		complete += 1
	end
end
want(complete == 50, "all 50 girls carry role, mineral, rarity and tier for Party and HudButtons, got " .. tostring(complete))

-- the 4 ability-name differences: both names stay readable
want(Roster.byId.pippa.ability:find("Brave Stand", 1, true) == 1, "Pippa Roster sentence keeps Brave Stand")
want(Roster.byId.pippa.mining.abilities[1].name == "Spark Chorus", "Pippa live mining name is Spark Chorus")
want(Roster.byId.anwe.ability:find("Bark Skin", 1, true) == 1, "Anwe Roster sentence keeps Bark Skin")
want(Roster.byId.anwe.mining.abilities[1].name == "Bark Wrap", "Anwe live mining name is Bark Wrap")
want(Roster.byId.lyn.ability:find("Low Guard", 1, true) == 1, "Lyn Roster sentence keeps Low Guard")
want(Roster.byId.lyn.mining.abilities[1].name == "Low Cradle", "Lyn live mining name is Low Cradle")
want(Roster.byId.letty.ability:find("Hearth Guard", 1, true) == 1, "Letty Roster sentence keeps Hearth Guard")
want(Roster.byId.letty.mining.abilities[1].name == "Hearth Bloom", "Letty live mining name is Hearth Bloom")

-- 7 live-only girls exist, are unplaced and keep their mining rows
for _, id in ipairs({ "roselle", "isolde", "nellmoon", "sakura", "oren", "vireo", "halo" }) do
	local g = Roster.byId[id]
	want(g ~= nil and g.zone == "notyet" and g.zoneName == "not placed yet", id .. " is a notyet row")
	want(g ~= nil and g.mining ~= nil and #g.mining.abilities == 2, id .. " has 2 mining abilities")
end
want(#Roster.placed() == 43, "Roster.placed stays the 43 world girls, got " .. tostring(#Roster.placed()))
want(#Roster.unplaced() == 7, "Roster.unplaced holds the 7 notyet girls, got " .. tostring(#Roster.unplaced()))

print(string.format("checks %d, bad %d", checks, bad))
print("Verdict " .. ((bad == 0) and "PASS" or "FAIL"))
"""


class GemkinMineHeadless(unittest.TestCase):
    def test_roster_runs_and_gemkinmine_sees_all_50(self) -> None:
        if LUAU is None:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = ROSTER.read_text(encoding="utf-8")
        harness = source.replace(
            'local ReplicatedStorage = game:GetService("ReplicatedStorage")\n', ""
        ).replace(
            'require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("TreeRoute"))',
            'require("./TreeRoute")',
        )
        harness = ROBLOX_STUB + harness
        self.assertNotIn("game:GetService", harness.split("local TreeRoute")[0],
                         "the headless harness must not leave a Roblox service call in Roster")
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "TreeRoute.luau").write_text("return { byId = {} }\n", encoding="utf-8")
            (folder / "Roster.luau").write_text(harness, encoding="utf-8")
            (folder / "roster.spec.luau").write_text(SPEC, encoding="utf-8")
            run = subprocess.run([LUAU, str(folder / "roster.spec.luau")],
                                 capture_output=True, text=True, timeout=120)
        combined = (run.stdout or "") + "\n" + (run.stderr or "")
        self.assertEqual(run.returncode, 0, combined)
        self.assertIn("Verdict PASS", run.stdout, combined)


if __name__ == "__main__":
    unittest.main()
