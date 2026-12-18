"""Pass 336 pickaxe chop audit (TEST ONLY): 20 rounds on the pass 335 open problems.

Repo-side audit only. No Studio Play ran in this chat, no save and no lock were touched, so
every round is TEST ONLY and docs/R6-ACCEPTANCE.md rows 7 and 10 stay OPEN.

Real faults fixed with the smallest honest source change:
- round 03: a fresh server starts os.clock() near 0 and `lastSwing[player] or 0` refused the
  very first swing as cooldown for the first tool.gap seconds; the gate now checks the stored
  last swing (nil means no cooldown).
- round 06: Config.picks had only two tier names, so Pick 3+ seams refused with generic
  "better pick"; Config.picks now names all eight PickaxeLadder tiers (with the article rule
  kept for Iron and Obsidian).
- round 10: the reach refusal printed 13.0 next to "reach is 13" for a 13.01 refusal; it now
  prints two decimals.
- round 12: the contact study main text still carried pre-audit numbers (3.03 minimum, 3.04
  seam height, 0.50 shoulder ahead, 2.37, 2.8 crouch, 2.70 separation); it now carries the
  pass 334 corrections beside the pass 334 audit record.

Real Luau execution runs the actual PickaxeHit, PickaxeClip, Config, PickaxeLadder and headless
PhysicalMining modules through the shared test shims when a `luau` binary is present.
"""

from __future__ import annotations

import importlib.util
import json
import math
import re
import shutil
import subprocess
import tempfile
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
REPORT = ROOT / "docs" / "PICKAXE-AUDIT-PASS336.md"
PASS335_REPORT = ROOT / "docs" / "PICKAXE-AUDIT-PASS335.md"
PASS335_TEST = ROOT / "scripts" / "test" / "test_pickaxe_pass335.py"
STUDY = ROOT / "docs" / "PICKAXE-CONTACT-STUDY.md"
BLOCKER = ROOT / "docs" / "PICKAXE-SWING-BLOCKER.md"
LEDGER = ROOT / "docs" / "PROOF-LEDGER.md"
FEED = ROOT / "projects" / "hidden-gems" / "progress.json"
README = ROOT / "README.md"
BOARD = ROOT / "BOARD-BUFFY.md"


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def code_only(source: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in source.splitlines())


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


def _run_luau(source: str) -> str:
    binary = luau_binary()
    if not binary:
        raise unittest.SkipTest("no luau binary: run bash scripts/setup_tools.sh luau")
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "spec.luau"
        path.write_text(source, encoding="utf-8")
        run = subprocess.run([binary, str(path)], cwd=folder,
                             capture_output=True, text=True, timeout=60)
    if run.returncode != 0:
        raise AssertionError(run.stdout + run.stderr)
    return run.stdout


def _bare_module():
    path = Path(__file__).with_name("test_bare_hands.py")
    spec = importlib.util.spec_from_file_location("_pass336_bare_hands", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_BARE = _bare_module()
_MINING_COMMON = r'''
local aim = Vector3.new(0, 0, -1)
local bad = 0
local function want(ok, what)
    if not ok then bad += 1; print("BAD " .. what) end
end
local function placeSeam(seam, dist)
    for _, part in ipairs(seam:GetDescendants()) do
        if part:IsA("BasePart") then
            part.Position = Vector3.new(0, 0, 6 - dist)
            part.CFrame = CFrame.new(0, 0, 6 - dist)
        end
    end
end
local function setTier(player, tier)
    for _, child in ipairs(player.Character:GetChildren()) do
        if child.ClassName == "Tool" then child:SetAttribute("Tier", tier) end
    end
end
'''


def _run_mining(body: str) -> str:
    prefix = _BARE.SPEC.split('local Mining = require("./Harness")')[0]
    script = (prefix + 'local Mining = require("./Harness")\n' + _MINING_COMMON + body
              + '\nassert(bad == 0, "pass 336 mining checks failed, BAD=" .. tostring(bad))\n')
    return _BARE._run_luau_spec(script)


def _run_config(body: str) -> str:
    prefix = _BARE.SPEC.split('local Mining = require("./Harness")')[0]
    script = (
        prefix
        + 'local Mining = require("./Harness")\n'
        + "local Config = ConfigMod\n"
        + "local PickaxeLadder = PickaxeLadderMod\n"
        + "local bad = 0\n"
        + "local function want(ok, what) if not ok then bad += 1; print('BAD ' .. what) end end\n"
        + body
        + "\nassert(bad == 0, 'pass 336 config checks failed BAD=' .. tostring(bad))\n"
    )
    return _BARE._run_luau_spec(script)


def _run_hit(body: str) -> str:
    clip = re.sub(r"\nreturn PickaxeClip\s*$", "", text(CLIP).rstrip())
    hit = text(HIT).replace(
        'local PickaxeClip = require(script.Parent:WaitForChild("PickaxeClip"))', "")
    header = (
        "local Enum = { AnimationPriority = { Action2 = 0 } }\n"
        "if not math.clamp then\n"
        "\tmath.clamp = function(x, lo, hi) return math.max(lo, math.min(hi, x)) end\n"
        "end\n"
    )
    script = (
        header
        + "local PickaxeClip = (function()\n" + clip + "\n\treturn PickaxeClip\nend)()\n"
        + "local PickaxeHit = (function()\n" + hit + "\nend)()\n"
        + body
    )
    return _run_luau(script)


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass336Audit(unittest.TestCase):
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
        cls.study_raw = text(STUDY)
        cls.study = cls.study_raw.split("## Pass 334 audit", 1)[0]
        cls.report = text(REPORT)

    # Round 01
    def test_round01_tree_rebase_scope_and_baseline(self) -> None:
        for path in (HIT, CLIP, SWING, PICKAXE, LADDER, CONFIG, MINING, MININGSERVICE,
                     STUDY, PASS335_REPORT, BLOCKER, REPORT):
            self.assertTrue(path.is_file(), str(path) + " is missing")
        self.assertIn("Pickaxe chop audit pass 336", self.report)
        self.assertIn("TEST ONLY", self.report)
        self.assertIn("No Studio Play", self.report)
        self.assertIn("2499 tests", self.report)
        self.assertIn("rows 7 and 10", self.report)
        self.assertIn("OPEN", self.report)
        # Pass 337 contact/bloom work landed before this pass; it stays in place.
        self.assertIn("function PickaxeSwing.flatAimYaw", self.swing)
        self.assertIn("function PickaxeSwing.faceAim", self.swing)
        self.assertIn("flash = false", code_only(text(JUICE)))

    # Round 02
    def test_round02_pass335_fixes_stay_in_place(self) -> None:
        self.assertIn("PickaxeSwing.CLOCK_EPS = 1e-6", self.swing)
        self.assertIn("state.elapsed >= (state.contactTime or PickaxeClip.CONTACT_TIME) - PickaxeSwing.CLOCK_EPS", self.swing)
        self.assertIn("state.elapsed >= PickaxeClip.LENGTH - PickaxeSwing.CLOCK_EPS", self.swing)
        self.assertIn("if not n or not (n >= 1) then", self.hit)
        self.assertIn("local REACH = PickaxeHit.REACH", self.mining)
        out = _run_hit(r'''
assert(PickaxeHit.inRange(13, 0.11) == true, "13 studs in arc hits")
assert(PickaxeHit.inRange(13.01, 0.11) == false, "13.01 refused")
assert(PickaxeHit.powerMeets(2, 3) == false, "tier 2 is short of 3")
assert(PickaxeHit.powerOf(0 / 0) == 1, "NaN clamps to 1")
print("R02_OK")
''')
        self.assertIn("R02_OK", out)

    # Round 03
    def test_round03_fresh_server_first_swing_has_no_cooldown_fix(self) -> None:
        self.assertIn("local last = lastSwing[player]", self.mining)
        self.assertIn("if last and now - last < tool.gap then", self.mining)
        self.assertNotIn("lastSwing[player] or 0", self.mining)
        out = _run_mining(r'''
local seam = makeSeam("Seam_fresh", 4, 1)
HG.FOLDERS = { makeFolder(seam) }
local p = makePlayer("Fresh", 1, true)
setTier(p, "wood")
HG.CLOCK = 0.02
local first = Mining.strike(p, aim)
want(first == true, "fresh server first swing at 0.02 s must land, refusal="
    .. tostring(p:GetAttribute("HG_LastRefusal")))
want(seam:GetAttribute("MineStr") == 1, "first swing lands MineStr 1")
want(p:GetAttribute("HG_LastRefusal") == nil, "no refusal on the first swing")
HG.CLOCK = 0.22
local second = Mining.strike(p, aim)
want(second == false, "second click inside the gap is refused")
want(seam:GetAttribute("MineStr") == 1, "cooldown leaves MineStr at 1")
want(p:GetAttribute("HG_LastRefusal") == "the pick is still on cooldown, 0.70 s of 0.90 s left",
    "cooldown text: " .. tostring(p:GetAttribute("HG_LastRefusal")))
HG.CLOCK = 0.92
want(Mining.strike(p, aim) == true, "after the gap a new swing lands")
want(seam:GetAttribute("MineStr") == 2, "second swing lands MineStr 2")
print("R03_OK")
''')
        self.assertIn("R03_OK", out)

    # Round 04
    def test_round04_clock_zero_still_arms_cooldown(self) -> None:
        out = _run_mining(r'''
local seam = makeSeam("Seam_zero_clock", 4, 1)
HG.FOLDERS = { makeFolder(seam) }
local p = makePlayer("ZeroClock", 1, true)
setTier(p, "wood")
HG.CLOCK = 0
want(Mining.strike(p, aim) == true, "first swing at clock 0 must land")
want(seam:GetAttribute("MineStr") == 1, "clock 0 first swing lands MineStr 1")
HG.CLOCK = 0.05
local second = Mining.strike(p, aim)
want(second == false, "clock 0 is a real last swing (0 is truthy in Lua), second click refused")
want(p:GetAttribute("HG_LastRefusal") == "the pick is still on cooldown, 0.85 s of 0.90 s left",
    "cooldown from clock 0: " .. tostring(p:GetAttribute("HG_LastRefusal")))
HG.CLOCK = 0.90
want(Mining.strike(p, aim) == true, "clock 0.90 reaches the gap and lands")
want(seam:GetAttribute("MineStr") == 2, "MineStr 2 after the gap")
print("R04_OK")
''')
        self.assertIn("R04_OK", out)

    # Round 05
    def test_round05_fresh_refusal_does_not_spend_the_swing(self) -> None:
        cooldown = self.mining.index("local last = lastSwing[player]")
        ore = self.mining.index("local oreNode, oreFace = oreNodeNear(player, aim)")
        seam = self.mining.index("local seam, _score, why, seamFace = nearestSeam(player, aim)")
        self.assertLess(cooldown, ore)
        self.assertLess(cooldown, seam)
        self.assertIn("lastSwing[leaving] = nil", self.mining)
        out = _run_mining(r'''
local seam = makeSeam("Seam_need_then_ok", 4, 3)
HG.FOLDERS = { makeFolder(seam) }
local p = makePlayer("RefusalThenHit", 1, true)
setTier(p, "wood")
HG.CLOCK = 0.10
want(Mining.strike(p, aim) == false, "tier refusal at fresh clock")
want(p:GetAttribute("HG_LastRefusal") == "This seam needs a Copper Pickaxe.",
    "tier refusal text: " .. tostring(p:GetAttribute("HG_LastRefusal")))
seam:SetAttribute("Pick", 1)
want(Mining.strike(p, aim) == true, "same clock, lower requirement lands; refusal set no cooldown")
want(seam:GetAttribute("MineStr") == 1, "refusal did not spend the swing")
print("R05_OK")
''')
        self.assertIn("R05_OK", out)

    # Round 06
    def test_round06_config_picks_names_all_eight_tiers_fix(self) -> None:
        self.assertIn("Config.picks = picks", self.config)
        self.assertIn("for i = 3, #PickaxeLadder.rows do", self.config)
        self.assertNotIn("'Uranium Pickaxe'", self.config)
        out = _run_config(r'''
want(type(Config.picks) == "table", "picks is a table")
want(#Config.picks == 8, "eight tier names, got " .. tostring(#Config.picks))
want(Config.picks[1] == "Starter pick", "tier 1 Starter pick")
want(Config.picks[2] == "Guild pick", "tier 2 Guild pick")
for i = 3, 8 do
    want(Config.picks[i] == PickaxeLadder.rows[i].name,
        "tier " .. i .. " matches ladder, got " .. tostring(Config.picks[i]))
end
want(Config.picks[3] == "Copper Pickaxe" and Config.picks[4] == "Iron Pickaxe"
    and Config.picks[5] == "Gold Pickaxe", "tiers 3-5 names")
want(Config.picks[6] == "Crystal Pickaxe" and Config.picks[7] == "Obsidian Pickaxe"
    and Config.picks[8] == "Uranium Pickaxe", "tiers 6-8 names")
want(Config.picks[9] == nil, "tier 9 stays nil for the generic fallback")
print("R06_OK")
''')
        self.assertIn("R06_OK", out)

    # Round 07
    def test_round07_tier_refusal_names_the_needed_pick_fix(self) -> None:
        out = _run_mining(r'''
local cases = {
    { name = "Copper", pick = 3, tier = "stone", text = "This seam needs a Copper Pickaxe." },
    { name = "Iron", pick = 4, tier = "wood", text = "This seam needs an Iron Pickaxe." },
    { name = "Gold", pick = 5, tier = "wood", text = "This seam needs a Gold Pickaxe." },
    { name = "Crystal", pick = 6, tier = "wood", text = "This seam needs a Crystal Pickaxe." },
    { name = "Obsidian", pick = 7, tier = "wood", text = "This seam needs an Obsidian Pickaxe." },
    { name = "Uranium", pick = 8, tier = "wood", text = "This seam needs a Uranium Pickaxe." },
    { name = "Guild", pick = 2, tier = "wood", text = "This seam needs a Guild pick." },
}
for i, c in ipairs(cases) do
    local seam = makeSeam("Seam_" .. c.name, 4, c.pick)
    HG.FOLDERS = { makeFolder(seam) }
    local p = makePlayer("Tier_" .. c.name, 1, true)
    setTier(p, c.tier)
    HG.CLOCK = 10 * i
    want(Mining.strike(p, aim) == false, c.name .. " seam refuses the test pick")
    want(p:GetAttribute("HG_LastRefusal") == c.text,
        c.name .. " refusal: " .. tostring(p:GetAttribute("HG_LastRefusal")))
    want(p:GetAttribute("BETA_Toast") == c.text,
        c.name .. " toast: " .. tostring(p:GetAttribute("BETA_Toast")))
    want(seam:GetAttribute("MineStr") == nil, c.name .. " seam untouched")
end
local high = makeSeam("Seam_high", 4, 9)
HG.FOLDERS = { makeFolder(high) }
local pHigh = makePlayer("Tier_high", 1, true)
setTier(pHigh, "uranium")
HG.CLOCK = 200
want(PickaxeHitMod.powerMeets(8, 9) == false, "tier 8 is short of requirement 9")
want(Mining.strike(pHigh, aim) == false, "Pick 9 seam refuses even uranium")
want(pHigh:GetAttribute("HG_LastRefusal") == "This seam needs a better pick.",
    "tier 9 fallback: " .. tostring(pHigh:GetAttribute("HG_LastRefusal")))
local exact = makeSeam("Seam_exact", 4, 5)
HG.FOLDERS = { makeFolder(exact) }
local pGold = makePlayer("Tier_gold", 1, true)
setTier(pGold, "gold")
HG.CLOCK = 210
want(Mining.strike(pGold, aim) == true, "tier 5 gold pick meets a Pick 5 seam")
want(exact:GetAttribute("MineStr") == 1, "exact tier lands one hit")
print("R07_OK")
''')
        self.assertIn("R07_OK", out)

    # Round 08
    def test_round08_tier_refusal_leaves_seam_and_gate_clean(self) -> None:
        out = _run_mining(r'''
local seam = makeSeam("Seam_need5", 4, 5)
HG.FOLDERS = { makeFolder(seam) }
local p = makePlayer("CleanRefusal", 1, true)
setTier(p, "wood")
HG.CLOCK = 0.25
want(Mining.strike(p, aim) == false, "tier refusal")
want(seam:GetAttribute("MineStr") == nil, "tier refusal leaves MineStr nil")
want(seam:GetAttribute("Mine_HitWall") == nil and seam:GetAttribute("Mine_SwingAt") == nil,
    "tier refusal sets no hit clock on the seam")
want(p:GetAttribute("HG_LastRefusal") == "This seam needs a Gold Pickaxe.",
    "pick 5 refusal: " .. tostring(p:GetAttribute("HG_LastRefusal")))
seam:SetAttribute("Pick", 1)
want(Mining.strike(p, aim) == true, "same fresh clock lands after requirement drops")
want(seam:GetAttribute("MineStr") == 1, "lands MineStr 1")
HG.CLOCK = 0.35
want(Mining.strike(p, aim) == false, "second click after a landed fresh swing is on cooldown")
want(seam:GetAttribute("MineStr") == 1, "cooldown leaves MineStr at 1")
want(p:GetAttribute("HG_LastRefusal") == "the pick is still on cooldown, 0.80 s of 0.90 s left",
    "normal cooldown text: " .. tostring(p:GetAttribute("HG_LastRefusal")))
print("R08_OK")
''')
        self.assertIn("R08_OK", out)

    # Round 09
    def test_round09_mining_service_prompt_uses_the_same_names(self) -> None:
        self.assertIn("Config.picks[need]", self.miningservice_raw)
        self.assertIn("This seam needs", self.miningservice_raw)
        self.assertIn("string.sub(picked, 1, 1) == 'I'", self.miningservice_raw)
        self.assertIn("article .. ' ' .. (picked or 'better pick')", self.miningservice_raw)
        self.assertIn('string.format("This seam needs a %s.", Config.picks[need] or "better pick")',
                      self.mining_raw)
        self.assertIn('string.format("This seam needs an %s.", picked)', self.mining_raw)

    # Round 10
    def test_round10_range_refusal_precision_fix(self) -> None:
        self.assertIn('local shown = string.format("%.2f", nearestD)', self.mining_raw)
        self.assertIn('string.format("nearest seam %s is %s studs away, reach is %d", tostring(nearestName), shown, REACH)',
                      self.mining_raw)
        self.assertIn('shown = string.format("%." .. decimals .. "f", nearestD)', self.mining_raw)
        self.assertNotIn("is %.1f studs away, reach is", self.mining)
        out = _run_mining(r'''
local s2 = makeSeam("Seam_at1301", 4, 1)
placeSeam(s2, 13.01)
HG.FOLDERS = { makeFolder(s2) }
local p2 = makePlayer("Range1301", 1, true)
setTier(p2, "wood")
HG.CLOCK = 20
want(Mining.strike(p2, aim) == false, "13.01 refused")
want(p2:GetAttribute("HG_LastRefusal") == "nearest seam Seam_at1301 is 13.01 studs away, reach is 13 (aim 0.00,0.00,-1.00)",
    "13.01 text: " .. tostring(p2:GetAttribute("HG_LastRefusal")))
local s3 = makeSeam("Seam_13256", 4, 1)
placeSeam(s3, 13.256)
HG.FOLDERS = { makeFolder(s3) }
local p3 = makePlayer("Range13256", 1, true)
setTier(p3, "wood")
HG.CLOCK = 30
want(Mining.strike(p3, aim) == false, "13.256 refused")
want(p3:GetAttribute("HG_LastRefusal") == "nearest seam Seam_13256 is 13.26 studs away, reach is 13 (aim 0.00,0.00,-1.00)",
    "13.256 text: " .. tostring(p3:GetAttribute("HG_LastRefusal")))
local edge = makeSeam("Seam_edge13", 4, 1)
placeSeam(edge, 13.0)
HG.FOLDERS = { makeFolder(edge) }
local pEdge = makePlayer("Range1300", 1, true)
setTier(pEdge, "wood")
HG.CLOCK = 40
want(Mining.strike(pEdge, aim) == true, "13.00 still lands")
print("R10_OK")
''')
        self.assertIn("R10_OK", out)

    # Round 11
    def test_round11_other_refusal_texts_stay_unchanged(self) -> None:
        out = _run_mining(r'''
local sBack = makeSeam("Seam_back", 4, 1)
for _, part in ipairs(sBack:GetDescendants()) do
    if part:IsA("BasePart") then
        part.Position = Vector3.new(0, 0, 14)
        part.CFrame = CFrame.new(0, 0, 14)
    end
end
HG.FOLDERS = { makeFolder(sBack) }
local pBack = makePlayer("Back", 1, true)
setTier(pBack, "wood")
HG.CLOCK = 200
want(Mining.strike(pBack, aim) == false, "behind arc refused")
want(pBack:GetAttribute("HG_LastRefusal") == "nearest seam Seam_back is behind the swing, 4.0 studs away (aim 0.00,0.00,-1.00)",
    "behind text: " .. tostring(pBack:GetAttribute("HG_LastRefusal")))
local sNeed = makeSeam("Seam_need", 4, 2)
HG.FOLDERS = { makeFolder(sNeed) }
local pNeed = makePlayer("Need", 1, true)
setTier(pNeed, "wood")
HG.CLOCK = 220
want(Mining.strike(pNeed, aim) == false, "tier refusal")
want(pNeed:GetAttribute("HG_LastRefusal") == "This seam needs a Guild pick.",
    "Guild text: " .. tostring(pNeed:GetAttribute("HG_LastRefusal")))
want(pNeed:GetAttribute("BETA_Toast") == "This seam needs a Guild pick.", "Guild toast unchanged")
local sMiss = makeSeam("Seam_hit_once", 4, 1)
HG.FOLDERS = { makeFolder(sMiss) }
local pHit = makePlayer("HitOnce", 1, true)
setTier(pHit, "wood")
HG.CLOCK = 240
want(Mining.strike(pHit, aim) == true, "first swing lands")
HG.CLOCK = 240.1
want(Mining.strike(pHit, aim) == false, "second swing refused")
want(pHit:GetAttribute("HG_LastRefusal") == "the pick is still on cooldown, 0.80 s of 0.90 s left",
    "cooldown text unchanged: " .. tostring(pHit:GetAttribute("HG_LastRefusal")))
print("R11_OK")
''')
        self.assertIn("R11_OK", out)

    # Round 12
    def test_round12_contact_study_main_text_uses_pass334_numbers(self) -> None:
        self.assertIn("## Pass 334 audit", self.study_raw)
        self.assertIn("## Pass 337: Play R2 shot 11", self.study_raw)
        for needle in ("3.10", "3.03", "3.09", "2.984", "0.426", "0.565", "2.444", "2.01", "2.80"):
            self.assertIn(needle, self.study, "study main text missing " + needle)
        for stale in ("minimum about 3.03 studs\naway", "`3.04` studs above the planted sole",
                      "`0.50` studs ahead of the hip", "`2.37` studs from the shoulder",
                      "about `2.8` studs or more", "at least `2.70` studs",
                      "seam still at the `3.03` minimum"):
            self.assertNotIn(stale, self.study, "stale main-text phrase: " + stale)
        # The pass 334 audit record and pass 337 section keep their own numbers.
        audit = self.study_raw.split("## Pass 334 audit", 1)[1]
        self.assertIn("raw `3.104`", audit)
        self.assertIn("`3.09` above sole", audit)
        self.assertIn("aheadF 0.426", audit)

    # Round 13
    def test_round13_pass334_corrections_recomputed(self) -> None:
        up_target = 0.64 - 2.9444
        seam_right, seam_up, seam_ahead = 0.802, -0.688, 5.520
        raw = []
        for lateral in (0.802, 0.0, 2.64):
            raw.append(math.sqrt((lateral - seam_right) ** 2 + (up_target - seam_up) ** 2
                                 + (2.87 - seam_ahead) ** 2))
        self.assertAlmostEqual(3.104, raw[0], delta=0.002)
        self.assertAlmostEqual(3.206, raw[1], delta=0.002)
        self.assertAlmostEqual(3.608, raw[2], delta=0.002)
        corrected = [round(value - 0.07, 2) for value in raw]
        self.assertEqual([3.03, 3.14, 3.54], corrected)
        self.assertAlmostEqual(5.09 - 2.00, 3.09, delta=1e-9)
        self.assertAlmostEqual(2.9444 + 0.04, 2.9844, delta=1e-9)
        yaw, pitch = math.radians(30), math.radians(8)
        x, y, z = 1.0, 0.5, 0.0
        x1 = math.cos(yaw) * x + math.sin(yaw) * z
        z1 = -math.sin(yaw) * x + math.cos(yaw) * z
        y2 = math.cos(pitch) * y - math.sin(pitch) * z1
        z2 = math.sin(pitch) * y + math.cos(pitch) * z1
        ahead_f = -z2
        up = y2
        self.assertAlmostEqual(0.426, ahead_f, delta=0.001)
        self.assertAlmostEqual(0.565, up, delta=0.001)
        gap = 2.87 - ahead_f
        self.assertAlmostEqual(2.444, gap, delta=0.001)
        room = math.sqrt(2.592 ** 2 - gap ** 2)
        self.assertAlmostEqual(0.863, room, delta=0.002)
        below_root = 2.9444 - 0.64
        crouch = below_root + up - room
        self.assertAlmostEqual(2.006, crouch, delta=0.01)
        at_one_five = math.sqrt(gap ** 2 + (below_root + up - 1.5) ** 2)
        self.assertAlmostEqual(2.80, at_one_five, delta=0.01)
        self.assertGreater(at_one_five, 2.592)

    # Round 14
    def test_round14_pass337_contact_and_bloom_work_untouched(self) -> None:
        self.assertIn("function PickaxeSwing.flatAimYaw", self.swing)
        self.assertIn("function PickaxeSwing.faceAim", self.swing)
        self.assertIn("HG_SwingFaceYaw", self.swing)
        self.assertIn("flash = false", code_only(text(JUICE)))
        self.assertIn("if state.fired then", self.swing)
        self.assertTrue((ROOT / "scripts" / "test" / "test_pickaxe_contact_pass337.py").is_file())
        # This pass touched no contact pose/bloom file: its edits are the hit gate, config,
        # refusals, study main text and tests.
        self.assertIn("local last = lastSwing[player]", self.mining)
        self.assertIn("Config.picks = picks", self.config)

    # Round 15
    def test_round15_locked_pose_and_grip_values_untouched(self) -> None:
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

    # Round 16
    def test_round16_forge_hit_gate_still_verified_real_luau(self) -> None:
        out = _run_hit(r'''
assert(PickaxeHit.REACH == 13, "reach 13")
assert(PickaxeHit.FACING_MIN == 0.1, "facing floor 0.1")
assert(PickaxeHit.inRange(13, 1.0) == true, "13 lands")
assert(PickaxeHit.inRange(13.0001, 1.0) == false, "13.0001 refused")
assert(PickaxeHit.inRange(5, 0.1) == false, "facing 0.1 refused")
assert(PickaxeHit.inRange(5, 0.1000001) == true, "facing just over 0.1 accepted")
assert(PickaxeHit.inRange(5, 1.0, "25") == true, "explicit reach 25")
assert(PickaxeHit.powerMeets(3, 3) == true and PickaxeHit.powerMeets(2, 3) == false, "power gate")
assert(PickaxeHit.powerOf("garbage") == 1 and PickaxeHit.powerOf(0) == 1, "power floor 1")
assert(PickaxeHit.powerOf(0 / 0) == 1, "NaN floor 1")
local ok, why = PickaxeHit.canHit(1, 5, 5, 0.0)
assert(ok == false and why == "range", "range first")
ok, why = PickaxeHit.canHit(1, 5, 5, 0.9)
assert(ok == false and why == "power", "power second")
ok, why = PickaxeHit.canHit(5, 5, 13, 0.1000001)
assert(ok == true and why == "hit", "edge hit")
assert(PickaxeHit.CONTACT_FRAME == 7 and math.abs(PickaxeHit.CONTACT_TIME - 7 / 30) < 1e-9,
    "contact frame 7 at 7/30")
print("R16_OK")
''')
        self.assertIn("R16_OK", out)

    # Round 17
    def test_round17_existing_test_pins_aligned(self) -> None:
        p335 = text(PASS335_TEST)
        self.assertIn("nearest seam Seam_at1301 is 13.01 studs away", p335)
        self.assertIn("nearest seam Seam_far is 13.01 studs away", p335)
        self.assertIn("This seam needs a Copper Pickaxe.", p335)
        self.assertIn("local shown = string.format(\"%.2f\", nearestD)", p335)
        self.assertIn("studs away, reach is %d", p335)
        self.assertIn('"pickaxe chop audit pass 335" in topic.lower()', p335)
        self.assertNotIn("nearest seam Seam_at1301 is 13.0 studs away", p335)
        self.assertNotIn("This seam needs a better pick.\",\n    \"Pick 3 refusal", p335)
        # The source-pin lines kept for old gates still match the source.
        self.assertIn('string.format("This seam needs a %s.", Config.picks[need] or "better pick")',
                      self.mining_raw)
        self.assertIn('Config.picks[need] or "better pick"', self.mining_raw)

    # Round 18
    def test_round18_report_feed_ledger_and_count_mirror(self) -> None:
        if not REPORT.is_file():
            self.fail("docs/PICKAXE-AUDIT-PASS336.md must exist")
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
        self.assertTrue(any("Pickaxe audit pass 336" in title for title in titles),
                        "progress feed needs the pass 336 feature")
        notes = feed.get("not_proven", [])
        pass336 = [row for row in notes if "Pickaxe audit pass 336" in row]
        self.assertEqual(1, len(pass336), "progress feed needs one pass 336 not-proven line")
        self.assertIn("rows 7 and 10", pass336[0])
        self.assertIn("OPEN", pass336[0])
        ledger = text(LEDGER)
        self.assertRegex(ledger, r"\| pickaxe clip 8860 \| 9 \| Pass 336 ")
        readme = text(README)
        match = re.search(r"^# (\d+) tests, stdlib only", readme, re.M)
        self.assertIsNotNone(match, "README test count line missing")
        mirror = int(match.group(1))
        self.assertGreaterEqual(mirror, 2519)
        self.assertIn("with %d Python tests mirrored" % mirror, " ".join(str(c) for c in feed["checks"]))
        self.assertIn("Pickaxe audit pass 336", text(BLOCKER))

    # Round 19
    def test_round19_board_heading_keeps_the_claim_and_older_headings(self) -> None:
        board = text(BOARD)
        first = board[board.index("### ["):]
        self.assertTrue(first.splitlines()[0].startswith("### [") and "FROM: " in first.splitlines()[0])
        self.assertTrue(first.splitlines()[2].startswith("**claim holds;"), first.splitlines()[2][:80])
        topics = re.findall(r"^### \[[^\]]+\] FROM: BUCK\n\n(\*\*[^\n]+)$", board, re.M)
        ours = [topic for topic in topics
                if topic.startswith("**claim holds;") and "pickaxe chop audit pass 336" in topic.lower()]
        self.assertEqual(1, len(ours), "the pass 336 board heading must be present once")
        self.assertIn("claim holds; Forge-style stat-driven pickaxe hit", board)
        self.assertIn("claim holds; movement audit pass 6", board)
        for path in ("SAVE-LOCK.md", "BOARD-BOOFY.md", "plans/BOOFY-CLAIM.md"):
            self.assertTrue((ROOT / path).exists(), path + " must stay in place")

    # Round 20
    def test_round20_closeout_records_open_debt(self) -> None:
        report = text(REPORT)
        for needle in ("rows 7 and 10", "OPEN", "No Studio Play", "TEST ONLY", "PICKAXE-AUDIT-PASS336",
                       "fresh server", "Config.picks", "Copper Pickaxe", "13.01", "3.10", "2.984",
                       "0.426", "2.444", "2.01", "test_every_push_posts", "test_standing_rules",
                       "17 map", "Luau", "New problems"):
            self.assertIn(needle, report, "report missing " + needle)
        self.assertIn("flash = false", code_only(text(JUICE)))
        self.assertIn("## Pass 337: Play R2 shot 11", self.study_raw)


if __name__ == "__main__":
    unittest.main()
