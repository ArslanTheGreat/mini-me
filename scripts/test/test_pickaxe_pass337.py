"""Pass 337 pickaxe chop audit (TEST ONLY): 20 rounds on the pass 336 open problems.

Repo-side audit only. No Studio Play ran in this chat, no save and no lock were touched, so
every round is TEST ONLY and docs/R6-ACCEPTANCE.md rows 7 and 10 stay OPEN.

Pass 336 open problems handled here:
- round 07: Config.picks copied six PickaxeLadder names; tiers 3-8 are now derived from
  PickaxeLadder.rows so a name cannot drift from the ladder.
- round 09/10: MiningService.onPrompt formatted its refusal from the raw Pick attribute while
  PhysicalMining.strike normalized it first; the prompt now uses the same normalization and
  article rule, without changing the owner-call gate rule (profile.pick vs equipped tool tier).
- round 11: reach refusal used %.2f, so a refused 13.004 seam printed 13.00 beside reach 13;
  it now adds decimals only when the printed value would round down to the reach.
- re-verified by test: pass 335 swing clock frame 7 and NaN clamp, fresh-server first swing,
  Pick 3+ names, range precision, pass 337 flatAimYaw/faceAim and flash off, PickaxeHit reach
  13 / facing > 0.1 / level gate / one hit per click.

Real Luau execution runs the actual PickaxeHit, PickaxeClip, PickaxeSwing, PickaxeJuice,
Config, PickaxeLadder and headless PhysicalMining modules through the shared test shims when a
`luau` binary is present.
"""

from __future__ import annotations

import importlib.util
import json
import math
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
SHARED = SRC / "shared"
SERVER = SRC / "server"
HIT = SHARED / "PickaxeHit.luau"
CLIP = SHARED / "PickaxeClip.luau"
SWING = SHARED / "PickaxeSwing.luau"
PICKAXE = SHARED / "Pickaxe.luau"
LADDER = SHARED / "PickaxeLadder.luau"
CONFIG = SHARED / "Config.luau"
JUICE = SHARED / "PickaxeJuice.luau"
MINING = SERVER / "PhysicalMining.luau"
MININGSERVICE = SERVER / "MiningService.luau"
REPORT = ROOT / "docs" / "PICKAXE-AUDIT-PASS337.md"
PASS336_REPORT = ROOT / "docs" / "PICKAXE-AUDIT-PASS336.md"
PASS336_TEST = ROOT / "scripts" / "test" / "test_pickaxe_pass336.py"
PASS335_TEST = ROOT / "scripts" / "test" / "test_pickaxe_pass335.py"
STUDY = ROOT / "docs" / "PICKAXE-CONTACT-STUDY.md"
ACCEPT = ROOT / "docs" / "R6-ACCEPTANCE.md"
BLOCKER = ROOT / "docs" / "PICKAXE-SWING-BLOCKER.md"
LEDGER = ROOT / "docs" / "PROOF-LEDGER.md"
FEED = ROOT / "projects" / "hidden-gems" / "progress.json"
README = ROOT / "README.md"
BOARD = ROOT / "BOARD-BUFFY.md"


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def code_only(source: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in source.splitlines())


def _load(filename: str, name: str):
    path = Path(__file__).with_name(filename)
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_P336 = _load("test_pickaxe_pass336.py", "_pass337_p336")
_P335 = _load("test_pickaxe_pass335.py", "_pass337_p335")
_run_mining = _P336._run_mining
_run_config = _P336._run_config
_run_hit = _P336._run_hit
_run_luau = _P336._run_luau
_run_swing = _P335._run_swing
_BARE = _P336._BARE


def _run_juice(body: str) -> str:
    prefix = _BARE.SPEC.split('local Mining = require("./Harness")')[0]
    juice = re.sub(r'^local PickaxeClip = require\([^\n]+\n', '', text(JUICE), flags=re.M)
    juice = re.sub(r'^local PickaxeLadder = require\([^\n]+\n', '', juice, flags=re.M)
    script = (
        prefix
        + 'local Mining = require("./Harness")\n'
        + "local PickaxeClip = PickaxeClipMod\n"
        + "local PickaxeLadder = PickaxeLadderMod\n"
        + "local PickaxeJuice = (function()\n" + juice + "\nend)()\n"
        + body
    )
    return _BARE._run_luau_spec(script)


def _need_line(name: str | None) -> str:
    picked = name or "better pick"
    article = "an" if picked[0] in "IO" else "a"
    return f"This seam needs {article} {picked}."


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass337Audit(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.hit_raw = text(HIT)
        cls.hit = code_only(cls.hit_raw)
        cls.clip_raw = text(CLIP)
        cls.clip = code_only(cls.clip_raw)
        cls.swing_raw = text(SWING)
        cls.swing = code_only(cls.swing_raw)
        cls.pickaxe = code_only(text(PICKAXE))
        cls.mining_raw = text(MINING)
        cls.mining = code_only(cls.mining_raw)
        cls.config_raw = text(CONFIG)
        cls.config = code_only(cls.config_raw)
        cls.miningservice_raw = text(MININGSERVICE)
        cls.miningservice = code_only(cls.miningservice_raw)
        cls.study_raw = text(STUDY)
        cls.study = cls.study_raw.split("## Pass 334 audit", 1)[0]
        cls.accept = text(ACCEPT)

    # Round 01
    def test_round01_tree_rebase_scope_and_baseline(self) -> None:
        for path in (HIT, CLIP, SWING, PICKAXE, LADDER, CONFIG, MINING, MININGSERVICE,
                     JUICE, STUDY, ACCEPT, PASS336_REPORT, BLOCKER, REPORT):
            self.assertTrue(path.is_file(), str(path) + " is missing")
        report = text(REPORT)
        self.assertIn("Pickaxe chop audit pass 337", report)
        self.assertIn("TEST ONLY", report)
        self.assertIn("No Studio Play", report)
        self.assertIn("rows 7 and 10", report)
        self.assertIn("OPEN", report)
        self.assertIn("2691 tests", report)
        self.assertIn("41 failures", report)
        # Pass 337 contact/bloom work and pass 336 behavior remain in place.
        self.assertIn("function PickaxeSwing.flatAimYaw", self.swing)
        self.assertIn("function PickaxeSwing.faceAim", self.swing)
        self.assertIn("flash = false", code_only(text(JUICE)))
        self.assertIn("local last = lastSwing[player]", self.mining)

    # Round 02
    def test_round02_pass335_swing_clock_frame7_reverified(self) -> None:
        self.assertIn("PickaxeSwing.CLOCK_EPS = 1e-6", self.swing)
        out = _run_swing(r'''
local cases = {
    { 30, 7, 20 },
    { 60, 14, 40 },
    { 90, 21, 60 },
    { 120, 28, 80 },
    { 144, 34, 96 },
}
for _, case in ipairs(cases) do
    local fps, wantContact, wantEnd = case[1], case[2], case[3]
    local character, impacts, endTick = drive(fps, nil)
    assert(#impacts == 1, "fps " .. fps .. " one impact, got " .. #impacts)
    assert(impacts[1].tick == wantContact, "fps " .. fps .. " contact tick " .. impacts[1].tick
        .. " want " .. wantContact)
    assert(endTick == wantEnd, "fps " .. fps .. " end tick " .. tostring(endTick) .. " want " .. wantEnd)
    assert(character:GetAttribute("HG_ImpactFrame") == 7, "contact frame attribute 7")
    assert(character:GetAttribute("HG_SwingDone") == true, "swing done at the end")
end
assert(PickaxeSwing.CLOCK_EPS == 1e-6, "swing tolerance 1e-6")
print("R02_OK")
''')
        self.assertIn("R02_OK", out)

    # Round 03
    def test_round03_pass335_nan_clamp_and_power_gate_reverified(self) -> None:
        self.assertIn("if not n or not (n >= 1) then", self.hit)
        out = _run_hit(r'''
local nan = 0 / 0
assert(PickaxeHit.powerOf(nan) == 1, "NaN clamps to 1")
assert(PickaxeHit.powerOf(0) == 1 and PickaxeHit.powerOf(-3) == 1, "zero and negative clamp to 1")
assert(PickaxeHit.powerOf("garbage") == 1, "garbage clamps to 1")
assert(PickaxeHit.powerOf("3.9") == 3, "string floors to 3")
assert(PickaxeHit.powerOf(3.9) == 3, "float floors to 3")
assert(PickaxeHit.powerMeets(nan, 1) == true, "NaN pick is tier 1")
assert(PickaxeHit.powerMeets(nan, 2) == false, "NaN pick refuses tier 2")
assert(PickaxeHit.powerMeets(3, 3) == true and PickaxeHit.powerMeets(2, 3) == false, "tier gate")
for tier = 1, 8 do
    assert(PickaxeHit.powerMeets(tier, tier) == true, "tier " .. tier .. " meets itself")
    if tier < 8 then
        assert(PickaxeHit.powerMeets(tier, tier + 1) == false, "tier " .. tier .. " is short of " .. (tier + 1))
    end
end
print("R03_OK")
''')
        self.assertIn("R03_OK", out)

    # Round 04
    def test_round04_pass337_face_aim_and_flash_off_reverified(self) -> None:
        self.assertIn("function PickaxeSwing.flatAimYaw(aim): number?", self.swing)
        self.assertIn("return math.deg(math.atan2(-flat.X, -flat.Z))", self.swing)
        self.assertIn("function PickaxeSwing.faceAim(character, aim): boolean", self.swing)
        out = _run_swing(r'''
local function near(a, b) return math.abs(a - b) < 1e-6 end
assert(PickaxeSwing.flatAimYaw(Vector3.new(0, 0, -1)) == 0, "forward aim yaw 0")
assert(near(PickaxeSwing.flatAimYaw(Vector3.new(1, 0, 0)), -90), "right aim yaw -90")
assert(near(PickaxeSwing.flatAimYaw(Vector3.new(-1, 0, 0)), 90), "left aim yaw 90")
assert(near(math.abs(PickaxeSwing.flatAimYaw(Vector3.new(0, 0, 1))), 180), "back aim yaw 180")
assert(PickaxeSwing.flatAimYaw(Vector3.new(0, 1, 0)) == nil, "vertical aim has no yaw")
assert(PickaxeSwing.flatAimYaw(nil) == nil, "nil aim has no yaw")
local character = makeCharacter()
local root = character:FindFirstChild("HumanoidRootPart")
root.Position = Vector3.new(1, 2, 3)
local align = node("AlignOrientation", "HG_Turn")
root:Add(align)
assert(PickaxeSwing.faceAim(character, Vector3.new(1, 0, -1)) == true, "diagonal aim faces")
assert(near(character:GetAttribute("HG_SwingFaceYaw"), -45), "face yaw -45, got "
    .. tostring(character:GetAttribute("HG_SwingFaceYaw")))
assert(align.CFrame ~= nil, "HG_Turn target moved")
assert(PickaxeSwing.faceAim(character, Vector3.new(0, 1, 0)) == false, "vertical aim refused")
assert(PickaxeSwing.faceAim(nil, Vector3.new(0, 0, -1)) == false, "nil character refused")
print("R04_OK")
''')
        self.assertIn("R04_OK", out)
        out = _run_juice(r'''
assert(PickaxeJuice.CONFIG.flash == false, "hit flash bloom is off")
assert(PickaxeJuice.on("flash") == false, "flash switch reports off")
assert(PickaxeJuice.on("chips") == true, "chips stay on")
assert(PickaxeJuice.CONFIG.enabled == true, "juice enabled")
local first, last = PickaxeJuice.windowFrames()
assert(first == 0 and last > 0, "window starts at 0 and has an end")
print("R04_J_OK")
''')
        self.assertIn("R04_J_OK", out)

    # Round 05
    def test_round05_pickaxe_hit_reach_facing_level_gate_reverified(self) -> None:
        out = _run_hit(r'''
assert(PickaxeHit.REACH == 13, "reach 13")
assert(PickaxeHit.FACING_MIN == 0.1, "facing floor 0.1")
assert(PickaxeHit.inRange(13, 1.0) == true, "13 lands")
assert(PickaxeHit.inRange(13.0001, 1.0) == false, "13.0001 refused")
assert(PickaxeHit.inRange(13.01, 1.0) == false, "13.01 refused")
assert(PickaxeHit.inRange(0, 1.0) == true, "zero distance in range")
assert(PickaxeHit.inRange(5, 0.1) == false, "facing 0.1 refused")
assert(PickaxeHit.inRange(5, 0.1000001) == true, "facing over 0.1 accepted")
assert(PickaxeHit.inRange(5, 1.0, "25") == true, "explicit reach 25 string")
assert(PickaxeHit.inRange(20, 1.0, 20) == true, "explicit reach 20 accepts 20")
assert(PickaxeHit.inRange(20.01, 1.0, 20) == false, "explicit reach 20 refuses 20.01")
assert(PickaxeHit.inRange("garbage", 1.0) == false, "bad distance refuses")
assert(PickaxeHit.inRange(5, nil) == false, "nil facing refuses")
local ok, why = PickaxeHit.canHit(1, 5, 5, 0.0)
assert(ok == false and why == "range", "range reason first")
ok, why = PickaxeHit.canHit(1, 5, 5, 0.9)
assert(ok == false and why == "power", "power reason second")
ok, why = PickaxeHit.canHit(5, 5, 13, 0.1000001)
assert(ok == true and why == "hit", "edge hit")
assert(PickaxeHit.CONTACT_FRAME == 7 and PickaxeHit.CONTACT_FRAME == PickaxeClip.CONTACT_FRAME, "frame 7")
assert(math.abs(PickaxeHit.CONTACT_TIME - 7 / 30) < 1e-9, "contact time 7/30")
print("R05_OK")
''')
        self.assertIn("R05_OK", out)

    # Round 06
    def test_round06_fresh_server_first_swing_reverified(self) -> None:
        self.assertIn("if last and now - last < tool.gap then", self.mining)
        out = _run_mining(r'''
local seam = makeSeam("Seam_fresh337", 4, 1)
local folder = makeFolder(seam)
local p = makePlayer("Fresh337", 1, true)
setTier(p, "wood")
HG.FOLDERS = { folder }
HG.CLOCK = 0.02
want(Mining.strike(p, aim) == true, "fresh server first swing at 0.02 lands")
want(seam:GetAttribute("MineStr") == 1, "first swing MineStr 1")
want(p:GetAttribute("HG_LastRefusal") == nil, "no refusal on first swing")
HG.CLOCK = 0.22
want(Mining.strike(p, aim) == false, "second click in gap refused")
want(p:GetAttribute("HG_LastRefusal") == "the pick is still on cooldown, 0.70 s of 0.90 s left",
    "cooldown text: " .. tostring(p:GetAttribute("HG_LastRefusal")))
local seam0 = makeSeam("Seam_clock0_337", 4, 1)
HG.FOLDERS = { makeFolder(seam0) }
local p0 = makePlayer("Clock0_337", 1, true)
setTier(p0, "wood")
HG.CLOCK = 0
want(Mining.strike(p0, aim) == true, "clock 0 first swing lands")
HG.CLOCK = 0.05
want(Mining.strike(p0, aim) == false, "clock 0 still arms cooldown")
want(p0:GetAttribute("HG_LastRefusal") == "the pick is still on cooldown, 0.85 s of 0.90 s left",
    "clock 0 text: " .. tostring(p0:GetAttribute("HG_LastRefusal")))
print("R06_OK")
''')
        self.assertIn("R06_OK", out)

    # Round 07
    def test_round07_config_picks_derived_from_ladder_fix(self) -> None:
        self.assertIn("Config.picks = picks", self.config)
        self.assertIn("for i = 3, #PickaxeLadder.rows do", self.config)
        self.assertIn("picks[i] = PickaxeLadder.rows[i].name", self.config)
        for literal in ("'Copper Pickaxe'", "'Iron Pickaxe'", "'Gold Pickaxe'",
                        "'Crystal Pickaxe'", "'Obsidian Pickaxe'", "'Uranium Pickaxe'"):
            self.assertNotIn(literal, self.config, literal + " must come from the ladder")
        out = _run_config(r'''
want(type(Config.picks) == "table", "picks is a table")
want(#Config.picks == 8, "eight tier names, got " .. tostring(#Config.picks))
want(Config.picks[1] == "Starter pick", "tier 1 Starter pick")
want(Config.picks[2] == "Guild pick", "tier 2 Guild pick")
for i = 3, 8 do
    want(Config.picks[i] == PickaxeLadder.rows[i].name,
        "tier " .. i .. " matches ladder, got " .. tostring(Config.picks[i]))
end
want(Config.picks[9] == nil, "tier 9 stays nil")
want(Config.picks[3] == "Copper Pickaxe" and Config.picks[4] == "Iron Pickaxe"
    and Config.picks[5] == "Gold Pickaxe", "tiers 3-5 names")
want(Config.picks[6] == "Crystal Pickaxe" and Config.picks[7] == "Obsidian Pickaxe"
    and Config.picks[8] == "Uranium Pickaxe", "tiers 6-8 names")
print("R07_OK")
''')
        self.assertIn("R07_OK", out)

    # Round 08
    def test_round08_tier_refusal_names_and_articles_reverified(self) -> None:
        cases = [
            ("Copper", 3, "stone", _need_line("Copper Pickaxe")),
            ("Iron", 4, "wood", _need_line("Iron Pickaxe")),
            ("Gold", 5, "wood", _need_line("Gold Pickaxe")),
            ("Crystal", 6, "wood", _need_line("Crystal Pickaxe")),
            ("Obsidian", 7, "wood", _need_line("Obsidian Pickaxe")),
            ("Uranium", 8, "wood", _need_line("Uranium Pickaxe")),
            ("Guild", 2, "wood", _need_line("Guild pick")),
            ("Fallback", 9, "uranium", _need_line(None)),
        ]
        self.assertEqual("This seam needs an Iron Pickaxe.", _need_line("Iron Pickaxe"))
        self.assertEqual("This seam needs an Obsidian Pickaxe.", _need_line("Obsidian Pickaxe"))
        self.assertEqual("This seam needs a Uranium Pickaxe.", _need_line("Uranium Pickaxe"))
        rows = ",\n".join(
            '    { name = "%s", pick = %d, tier = "%s", text = "%s" }' % row for row in cases)
        out = _run_mining("""
local cases = {
""" + rows + """
}
for i, c in ipairs(cases) do
    local seam = makeSeam("Seam_" .. c.name, 4, c.pick)
    HG.FOLDERS = { makeFolder(seam) }
    local p = makePlayer("Tier_" .. c.name, 1, true)
    setTier(p, c.tier)
    HG.CLOCK = 10 * i
    want(Mining.strike(p, aim) == false, c.name .. " seam refuses")
    want(p:GetAttribute("HG_LastRefusal") == c.text,
        c.name .. " refusal: " .. tostring(p:GetAttribute("HG_LastRefusal")))
    want(p:GetAttribute("BETA_Toast") == c.text,
        c.name .. " toast: " .. tostring(p:GetAttribute("BETA_Toast")))
    want(seam:GetAttribute("MineStr") == nil, c.name .. " seam untouched")
end
local exact = makeSeam("Seam_exact337", 4, 5)
HG.FOLDERS = { makeFolder(exact) }
local pGold = makePlayer("Gold337", 1, true)
setTier(pGold, "gold")
HG.CLOCK = 100
want(Mining.strike(pGold, aim) == true, "tier 5 meets Pick 5")
want(exact:GetAttribute("MineStr") == 1, "exact tier lands one hit")
print("R08_OK")
""")
        self.assertIn("R08_OK", out)

    # Round 09
    def test_round09_prompt_refusal_text_agreement_fix(self) -> None:
        self.assertIn("local need = tonumber(model:GetAttribute('Pick')) or 1", self.miningservice)
        self.assertIn("if not (need >= 1) then", self.miningservice)
        self.assertIn("need = math.max(1, math.floor(need))", self.miningservice)
        self.assertIn("if (profile.pick or 1) < need then", self.miningservice)
        self.assertNotIn("PickaxeHit", self.miningservice)
        self.assertIn("local picked = Config.picks[need]", self.miningservice)
        self.assertIn("string.sub(picked, 1, 1) == 'I'", self.miningservice)
        self.assertIn("string.sub(picked, 1, 1) == 'O'", self.miningservice)
        self.assertIn("'better pick'", self.miningservice)
        self.assertIn("'This seam needs ' .. article .. ' '", self.miningservice)
        self.assertIn("local picked = Config.picks[need]", self.mining)
        self.assertIn('string.sub(picked, 1, 1) == "I"', self.mining)
        self.assertIn('string.sub(picked, 1, 1) == "O"', self.mining)
        self.assertIn('Config.picks[need] or "better pick"', self.mining)
        self.assertIn('string.format("This seam needs a %s.", Config.picks[need] or "better pick")',
                      self.mining_raw)
        self.assertIn('string.format("This seam needs an %s.", picked)', self.mining_raw)
        self.assertIn('string.format("This seam needs a %s.", Config.picks[need] or "better pick")',
                      self.mining_raw)

    # Round 10
    def test_round10_prompt_need_normalization_matches_strike_fix(self) -> None:
        self.assertIn('local need = tonumber(seam:GetAttribute("Pick")) or 1', self.mining)
        self.assertIn('if type(need) ~= "number" or not (need >= 1) then', self.mining)
        self.assertIn("need = math.max(1, math.floor(need))", self.mining)
        out = _run_mining(r'''
local function check(pickValue, expected, label)
    local seam = makeSeam("Seam_" .. label, 4, 1)
    seam:SetAttribute("Pick", pickValue)
    HG.FOLDERS = { makeFolder(seam) }
    local p = makePlayer("Norm_" .. label, 1, true)
    setTier(p, "wood")
    HG.CLOCK = 10
    want(Mining.strike(p, aim) == false, label .. " refused for wood pick")
    want(p:GetAttribute("HG_LastRefusal") == expected, label .. " text: "
        .. tostring(p:GetAttribute("HG_LastRefusal")))
end
check(3.9, "This seam needs a Copper Pickaxe.", "Float39")
check("3.9", "This seam needs a Copper Pickaxe.", "String39")
for i, value in ipairs({ 0, -2, 0 / 0 }) do
    local seam = makeSeam("Seam_clamp" .. i, 4, 1)
    seam:SetAttribute("Pick", value)
    HG.FOLDERS = { makeFolder(seam) }
    local p = makePlayer("Clamp" .. i, 1, true)
    setTier(p, "wood")
    HG.CLOCK = 20 + i
    want(Mining.strike(p, aim) == true, "Pick " .. tostring(value) .. " falls back to 1 and lands")
end
print("R10_OK")
''')
        self.assertIn("R10_OK", out)

    # Round 11
    def test_round11_reach_precision_adaptive_fix(self) -> None:
        self.assertIn('local shown = string.format("%.2f", nearestD)', self.mining)
        self.assertIn('for decimals = 3, 9 do', self.mining)
        self.assertIn('shown = string.format("%." .. decimals .. "f", nearestD)', self.mining)
        self.assertIn('if (tonumber(shown) or 0) > REACH then', self.mining)
        self.assertIn('string.format("nearest seam %s is %s studs away, reach is %d", tostring(nearestName), shown, REACH)',
                      self.mining_raw)
        out = _run_mining(r'''
local cases = {
    { name = "Seam_at1301_337", dist = 13.01, text = "13.01" },
    { name = "Seam_13256_337", dist = 13.256, text = "13.26" },
    { name = "Seam_13004_337", dist = 13.004, text = "13.004" },
    { name = "Seam_130004_337", dist = 13.0004, text = "13.0004" },
}
for i, c in ipairs(cases) do
    local seam = makeSeam(c.name, 4, 1)
    placeSeam(seam, c.dist)
    HG.FOLDERS = { makeFolder(seam) }
    local p = makePlayer("Reach" .. i, 1, true)
    setTier(p, "wood")
    HG.CLOCK = 10 * i
    want(Mining.strike(p, aim) == false, c.text .. " refused")
    local expected = string.format("nearest seam %s is %s studs away, reach is 13 (aim 0.00,0.00,-1.00)", c.name, c.text)
    want(p:GetAttribute("HG_LastRefusal") == expected, c.text .. " text: "
        .. tostring(p:GetAttribute("HG_LastRefusal")))
end
local edge = makeSeam("Seam_edge13_337", 4, 1)
placeSeam(edge, 13.0)
HG.FOLDERS = { makeFolder(edge) }
local pEdge = makePlayer("Edge337", 1, true)
setTier(pEdge, "wood")
HG.CLOCK = 80
want(Mining.strike(pEdge, aim) == true, "13.00 lands")
print("R11_OK")
''')
        self.assertIn("R11_OK", out)

    # Round 12
    def test_round12_refusal_texts_and_seam_state_regression(self) -> None:
        out = _run_mining(r'''
local sBack = makeSeam("Seam_back337", 4, 1)
for _, part in ipairs(sBack:GetDescendants()) do
    if part:IsA("BasePart") then
        part.Position = Vector3.new(0, 0, 14)
        part.CFrame = CFrame.new(0, 0, 14)
    end
end
HG.FOLDERS = { makeFolder(sBack) }
local pBack = makePlayer("Back337", 1, true)
setTier(pBack, "wood")
HG.CLOCK = 100
want(Mining.strike(pBack, aim) == false, "behind arc refused")
want(pBack:GetAttribute("HG_LastRefusal") == "nearest seam Seam_back337 is behind the swing, 4.0 studs away (aim 0.00,0.00,-1.00)",
    "behind text: " .. tostring(pBack:GetAttribute("HG_LastRefusal")))
local seam = makeSeam("Seam_need5_337", 4, 5)
HG.FOLDERS = { makeFolder(seam) }
local p = makePlayer("Need5_337", 1, true)
setTier(p, "wood")
HG.CLOCK = 0.25
want(Mining.strike(p, aim) == false, "tier refusal")
want(p:GetAttribute("HG_LastRefusal") == "This seam needs a Gold Pickaxe.",
    "Gold text: " .. tostring(p:GetAttribute("HG_LastRefusal")))
want(seam:GetAttribute("MineStr") == nil and p:GetAttribute("Mine_HitWall") == nil
    and p:GetAttribute("Mine_SwingAt") == nil, "refusal leaves seam and hit clocks untouched")
seam:SetAttribute("Pick", 1)
want(Mining.strike(p, aim) == true, "same fresh clock lands after requirement drops")
HG.CLOCK = 0.35
want(Mining.strike(p, aim) == false, "second click in gap refused")
want(p:GetAttribute("HG_LastRefusal") == "the pick is still on cooldown, 0.80 s of 0.90 s left",
    "cooldown text: " .. tostring(p:GetAttribute("HG_LastRefusal")))
print("R12_OK")
''')
        self.assertIn("R12_OK", out)

    # Round 13
    def test_round13_locked_pose_grip_and_scope_untouched(self) -> None:
        for row in (
            "strikeKey(4, 60, 0, -45, 0)",
            "strikeKey(7, -30, -40, -45, 30)",
            "strikeKey(12, -30, 0, -65, 30)",
            "strikeKey(7, -30, 55, -45, 30)",
            "strikeKey(7, -30, -55, -45, 30)",
        ):
            self.assertIn(row, self.clip)
        for line in (
            "PickaxeClip.ROOT_CAP_DEG = 8",
            "PickaxeClip.PITCH_CAP_DEG = 95",
            "PickaxeClip.FPS = 30",
            "PickaxeClip.LENGTH_FRAMES = 20",
            "PickaxeClip.CONTACT_FRAME = 7",
            "PickaxeClip.CONTACT_TIME = 7 / 30",
            "PickaxeClip.PATTERN_CONTACT_FRAMES = { 7, 7, 7 }",
            "PickaxeClip.PATTERN_HOLD_FRAMES = { 2, 2, 2 }",
            "PickaxeClip.PATTERN_NEXT = { 2, 3, 1 }",
        ):
            self.assertIn(line, self.clip)
        self.assertIn("Pickaxe.GRIP_LEAN_OUT_DEG = 0", self.pickaxe)
        self.assertIn("Pickaxe.GRIP_LEAN_FORWARD_DEG = 45", self.pickaxe)
        self.assertIn("Pickaxe.GRIP_FROM_BUTT_M = 0.10", self.pickaxe)
        for forbidden in ("HG_Head", "headEnd", "pickHead", "PickHead"):
            self.assertNotIn(forbidden, self.mining)
        # No movement file is pinned or edited by this pass's tests.
        self.assertNotIn("MoveStride", self.mining)
        self.assertNotIn("MovePose", self.swing)

    # Round 14
    def test_round14_old_pins_aligned(self) -> None:
        p335 = text(PASS335_TEST)
        p336 = text(PASS336_TEST)
        self.assertIn('local shown = string.format("%.2f", nearestD)', p335)
        self.assertIn("studs away, reach is %d", p335)
        self.assertIn('"Config.picks = picks"', p336)
        self.assertIn("for i = 3, #PickaxeLadder.rows do", p336)
        self.assertIn("shown = string.format(\"%.\" .. decimals .. \"f\", nearestD)", p336)
        self.assertIn("pickaxe chop audit pass 335", p335)
        self.assertIn("pickaxe chop audit pass 336", p336)
        # Kept source pins still match the source.
        self.assertIn('string.format("This seam needs a %s.", Config.picks[need] or "better pick")',
                      self.mining_raw)
        self.assertIn("local last = lastSwing[player]", self.mining)
        self.assertIn("if last and now - last < tool.gap then", self.mining)

    # Round 15
    def test_round15_one_hit_per_click_and_shared_seam_count(self) -> None:
        out = _run_mining(r'''
local seam = makeSeam("Seam_once337", 4, 1)
HG.FOLDERS = { makeFolder(seam) }
local p = makePlayer("Once337", 1, true)
setTier(p, "wood")
HG.CLOCK = 10
want(Mining.strike(p, aim) == true, "click 1 lands")
want(seam:GetAttribute("MineStr") == 1, "MineStr 1 after one click")
local wall = p:GetAttribute("Mine_HitWall")
want(wall ~= nil, "hit wall clock set on land")
local swingAt = p:GetAttribute("Mine_SwingAt")
want(Mining.strike(p, aim) == false, "same click in gap refused")
want(seam:GetAttribute("MineStr") == 1, "refused click does not add a hit")
want(p:GetAttribute("Mine_HitWall") == wall, "refused click leaves hit wall clock")
want(p:GetAttribute("Mine_SwingAt") == swingAt, "refused click leaves swing clock")
HG.CLOCK = 10.9
want(Mining.strike(p, aim) == true, "click after gap lands")
want(seam:GetAttribute("MineStr") == 2, "MineStr 2 after second click")
print("R15_OK")
''')
        self.assertIn("R15_OK", out)

    # Round 16
    def test_round16_report_feed_ledger_blocker_and_mirror(self) -> None:
        report = text(REPORT)
        rounds = list(re.finditer(r"^### Round (\d{2}) - .+$", report, re.M))
        self.assertEqual([f"{i:02d}" for i in range(1, 21)],
                         [match.group(1) for match in rounds])
        for index, match in enumerate(rounds):
            end = rounds[index + 1].start() if index + 1 < len(rounds) else len(report)
            block = report[match.start():end]
            for marker in ("**Roasted:**", "**Fixed:**", "**Verified:**", "**New problems:**"):
                self.assertEqual(1, block.count(marker),
                                 f"{match.group(1)} needs exactly one {marker}")
        feed = json.loads(text(FEED))
        titles = [row.get("title", "") for row in feed.get("features", [])]
        self.assertTrue(any("Pickaxe audit pass 337" in title for title in titles),
                        "progress feed needs the pass 337 feature")
        notes = [row for row in feed.get("not_proven", []) if "Pickaxe audit pass 337" in row]
        self.assertEqual(1, len(notes), "progress feed needs one pass 337 not-proven line")
        self.assertIn("rows 7 and 10", notes[0])
        self.assertIn("OPEN", notes[0])
        self.assertRegex(text(LEDGER), r"\| pickaxe clip 8860 \| 10 \| Pass 337 ")
        self.assertIn("Pickaxe audit pass 337", text(BLOCKER))
        readme = text(README)
        match = re.search(r"^# (\d+) tests, stdlib only", readme, re.M)
        self.assertIsNotNone(match)
        mirror = int(match.group(1))
        self.assertGreaterEqual(mirror, 2889)
        self.assertIn(f"with {mirror} Python tests mirrored",
                      " ".join(str(row) for row in feed["checks"]))
        # The pass 337 report keeps its historical suite size; the live mirror moves as other
        # streams add tests, so only require that the report still records a valid suite size.
        report_counts = [int(n) for n in re.findall(r"Ran (\d+) tests", report)]
        self.assertTrue(report_counts, "pass 337 report needs a Ran N tests line")
        self.assertGreaterEqual(max(report_counts), 2889)

    # Round 17
    def test_round17_board_heading_claims_and_older_headings(self) -> None:
        board = text(BOARD)
        ours = re.findall(
            r"^### \[2026-\d\d-\d\d \d\d:\d\d\] FROM: BUCK\n\n"
            r"(\*\*claim holds; [^\n]*pickaxe chop audit pass 337[^\n]*\*\*)$",
            board, re.M | re.I)
        self.assertEqual(1, len(ours), "the pass 337 board heading must be present once FROM BUCK")
        self.assertIn("TEST ONLY", ours[0])
        self.assertIn("claim holds; pickaxe pass 337: R6 contact rig model", board)
        self.assertIn("claim holds; pickaxe chop audit pass 336", board)
        self.assertIn("claim holds; movement audit pass 6", board)
        for path in ("SAVE-LOCK.md", "BOARD-BOOFY.md", "plans/BOOFY-CLAIM.md"):
            self.assertTrue((ROOT / path).exists(), path + " must stay in place")

    # Round 18
    def test_round18_contact_study_and_acceptance_rows_stay_open(self) -> None:
        self.assertIn("## Pass 334 audit", self.study_raw)
        self.assertIn("## Pass 337: Play R2 shot 11", self.study_raw)
        for needle in ("3.10", "3.03", "3.09", "2.984", "0.426", "0.565", "2.444", "2.01", "2.80"):
            self.assertIn(needle, self.study, "study main text missing " + needle)
        self.assertIn("4 OPEN** (rows 2, 4, 7, 10)", self.accept)
        row7 = [line for line in self.accept.splitlines()
                if line.startswith("| 7 | Pickaxe swings")]
        row10 = [line for line in self.accept.splitlines()
                 if line.startswith("| 10 | Swing works after a respawn")]
        self.assertEqual(1, len(row7))
        self.assertEqual(1, len(row10))
        self.assertIn("**OPEN**", row7[0])
        self.assertIn("**OPEN**", row10[0])

    # Round 19
    def test_round19_gate_rule_preserved_and_owner_call_recorded(self) -> None:
        self.assertIn("if (profile.pick or 1) < need then", self.miningservice)
        self.assertNotIn("PickaxeHit", self.miningservice)
        self.assertIn("if not PickaxeHit.powerMeets(tierPick, need) then", self.mining)
        self.assertIn("PickaxeLadder", self.mining)
        report = text(REPORT)
        for needle in ("profile.pick", "PickaxeHit.powerMeets", "gate rule", "owner call"):
            self.assertIn(needle, report)
        feed = json.loads(text(FEED))
        notes = [row for row in feed.get("not_proven", []) if "Pickaxe audit pass 337" in row]
        self.assertEqual(1, len(notes))
        self.assertIn("profile.pick", notes[0])
        self.assertIn("equipped tool tier", notes[0])
        detail = [row["detail"] for row in feed.get("features", [])
                  if "Pickaxe audit pass 337" in row.get("title", "")]
        self.assertEqual(1, len(detail))
        self.assertIn("profile.pick", detail[0])
        self.assertIn("gate rule", detail[0])
        self.assertIn("owner call", detail[0])
        self.assertIn("profile.pick", text(BLOCKER).split("## Pass 337", 1)[-1])

    # Round 20
    def test_round20_closeout_records_open_debt(self) -> None:
        report = text(REPORT)
        for needle in ("Pickaxe chop audit pass 337", "TEST ONLY", "No Studio Play", "rows 7 and 10",
                       "OPEN", "PICKAXE-AUDIT-PASS337", "2691 tests", "41 failures", "profile.pick",
                       "PickaxeHit.powerMeets", "Config.picks", "PickaxeLadder.rows", "13.004",
                       "fresh", "flatAimYaw", "faceAim", "flash = false", "owner call", "New problems",
                       "test_every_push_posts", "test_standing_rules", "map", "20"):
            self.assertIn(needle, report, "report missing " + needle)
        self.assertIn("flash = false", code_only(text(JUICE)))
        self.assertIn("## Pass 337: Play R2 shot 11", self.study_raw)


if __name__ == "__main__":
    unittest.main()
