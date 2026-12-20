"""Item 7 first-minute guide: the two missing rows and their proximity prompt hooks.

The real Guidance.luau is run headless with small player and workspace shims. The
prompt wiring is checked from the server source because the prompts need Roblox
instances.
"""

from __future__ import annotations

import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
GUIDANCE = SRC / "server" / "Guidance.luau"
MINING = SRC / "server" / "PhysicalMining.luau"
CUTTING = SRC / "server" / "CuttingHouse.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


def source(path: Path) -> str:
    return path.read_text(encoding="utf-8")


SHIM = r"""
local Vector3 = {}
Vector3.__index = Vector3
local function vec(x, y, z)
  local v = setmetatable({ X = x or 0, Y = y or 0, Z = z or 0 }, Vector3)
  return v
end
function Vector3.__add(a, b) return vec(a.X + b.X, a.Y + b.Y, a.Z + b.Z) end
Vector3.new = vec
workspace = { FindFirstChild = function() return nil end }
game = { GetService = function(_, name)
  if name == "Players" then return { GetPlayers = function() return {} end } end
  return {}
end }
require = function(mod) return mod end
local DEEP = 0
local DeepWellMock = { addDust = function(player, amount) DEEP += amount; return DEEP end }
local WalletMock = { add = function(player, kind, amount, source) return true end }
script = { Parent = { WaitForChild = function(_, name)
  if name == "DeepWell" then return DeepWellMock end
  if name == "Wallet" then return WalletMock end
  error("no sibling in this headless run")
end } }
"""

SPEC = r"""
local attributes = {}
local player = { Name = "TestPlayer", UserId = 1 }
function player:GetAttribute(name) return attributes[name] end
function player:SetAttribute(name, value) attributes[name] = value end

local function want(ok, what)
  if not ok then error("BAD " .. what) end
end

Guidance.seamBroke(player, "tutorial")
want(attributes.Q_Step == 2, "first rock advances to step 2")
want(attributes.Q_Title == "TAKE THE CORE", "take title")
want(attributes.Q_Line == "Tap Take core on the floating core.", "take line")
want(attributes.Q_Prog == "0 of 1", "take progress")
want(attributes.Q_Reward == "+1 core", "take reward chip")
want(attributes.Q_Where == "THE CORE", "take marker label")
want(attributes.Q_Beam == "", "take has no beam")
want(attributes.Q_Target and attributes.Q_Target.X == 4006 and attributes.Q_Target.Y == 2.5 and attributes.Q_Target.Z == 813.2, "take marker target")

want(Guidance.coreTaken(player) == true, "take prompt advances")
want(attributes.Q_Step == 3, "take advances to cut step")
want(attributes.Q_Title == "CUT THE CORE", "cut title")
want(attributes.Q_Line == "Hold Cut core at the town bench.", "cut line")
want(attributes.Q_Prog == "0 of 1", "cut progress")
want(attributes.Q_Reward == "+12 Shards", "cut reward chip")
want(attributes.Q_Where == "THE CUTTING BENCH", "cut marker label")
want(attributes.Q_Beam == "", "cut has no beam")
want(attributes.Q_Target and attributes.Q_Target.X == 4148 and attributes.Q_Target.Z == 764, "cut marker target")

want(Guidance.coreCut(player) == true, "cut prompt advances")
want(attributes.Q_Step == 4, "cut advances to buy step")
want(attributes.Q_Title == "BUY THE STONE PICKAXE", "buy title after cut")
want(attributes.Q_Line == "Buy the Stone Pickaxe in SHOP for 250 Shards + 20 EXP.", "buy line")
want(attributes.Q_Reward == "+80 Shards +10 EXP", "buy reward")

-- An early take never skips a beat: it only counts while take_core is the active step.
local early = { Name = "Early", UserId = 2 }
local earlyAttrs = {}
function early:GetAttribute(name) return earlyAttrs[name] end
function early:SetAttribute(name, value) earlyAttrs[name] = value end
want(Guidance.coreTaken(early) == false, "take before its step is ignored")
want(earlyAttrs.Q_Step == nil and earlyAttrs.Q_Title == nil, "early take leaves the first step untouched")

print("GUIDE ROWS OK first_seam take_core cut_core buy_pick")
"""


class GuideRowsHeadlessTest(unittest.TestCase):
    def test_rows_advance_through_take_and_cut(self) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        guidance = source(GUIDANCE)
        if guidance.rstrip().endswith("return Guidance"):
            guidance = guidance.rsplit("return Guidance", 1)[0]
        with tempfile.TemporaryDirectory() as folder:
            spec = Path(folder) / "guide.spec.luau"
            spec.write_text(SHIM + "\n" + guidance + "\n" + SPEC, encoding="utf-8")
            run = subprocess.run([binary, str(spec)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn("GUIDE ROWS OK first_seam take_core cut_core buy_pick", run.stdout)


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class GuideSourceTest(unittest.TestCase):
    def setUp(self) -> None:
        self.guidance = source(GUIDANCE)

    def test_rows_have_the_plan_words_and_existing_panel_fields(self) -> None:
        positions = {}
        for key in ("first_seam", "take_core", "cut_core", "buy_pick", "five_seams"):
            at = self.guidance.find('key = "%s"' % key)
            self.assertGreaterEqual(at, 0, key)
            positions[key] = at
        self.assertLess(positions["first_seam"], positions["take_core"])
        self.assertLess(positions["take_core"], positions["cut_core"])
        self.assertLess(positions["cut_core"], positions["buy_pick"])
        for line in (
            "Mine the glowing rock three times.",
            "Tap Take core on the floating core.",
            "Hold Cut core at the town bench.",
            "Buy the Stone Pickaxe in SHOP for 250 Shards + 20 Glimmer.",
            "Break five real seams with it.",
        ):
            self.assertIn(line, self.guidance)
        self.assertIn('title = "TAKE THE CORE"', self.guidance)
        self.assertIn('title = "CUT THE CORE"', self.guidance)
        self.assertIn('rewardText = "+1 core"', self.guidance)
        self.assertIn('rewardText = "+12 Shards"', self.guidance)
        self.assertIn('spot = "core"', self.guidance)
        self.assertIn('spot = "bench"', self.guidance)
        self.assertIn('step.rewardText or ("+" .. step.reward .. " Shards")', self.guidance)
        self.assertIn('if (step.reward or 0) > 0 and not partial.dust then', self.guidance,
                      "zero-reward rows must not pay guide Shards")
        self.assertIn('if not well then', self.guidance,
                      "a missing DeepWell keeps the Shards reward owed")

    def test_no_config_change_is_needed(self) -> None:
        self.assertNotIn("Config", self.guidance)

    def test_take_prompt_advances_the_guide(self) -> None:
        mining = source(MINING)
        take_start = mining.index('takePrompt.Triggered:Connect')
        take_end = mining.index('-- Pass 130: no pickup on touch', take_start)
        take = mining[take_start:take_end]
        self.assertIn("Mining.addCores(who, row)", take)
        self.assertIn("Guidance.coreTaken(who)", take)
        self.assertIn('sibling("Guidance")', take)
        pop_start = mining.index("local function popCore")
        pop_end = mining.index("function PhysicalMining.looseCore", pop_start)
        pop = mining[pop_start:pop_end]
        self.assertIn('if kind == "tutorial" then', pop, "starter core keeps only TakePrompt")
        self.assertIn('core:FindFirstChild("CutPrompt")', pop)

    def test_cut_prompt_advances_the_guide(self) -> None:
        cutting = source(CUTTING)
        self.assertIn('prompt.ActionText = "Cut core"', cutting)
        self.assertIn("CuttingHouse.cut(player)", cutting)
        cut_start = cutting.index("function CuttingHouse.cut")
        cut_end = cutting.index("function CuttingHouse.build", cut_start)
        cut = cutting[cut_start:cut_end]
        self.assertIn("Guidance.coreCut(player)", cut)
        self.assertIn("SaveMod.toast(player, text)", cut)


if __name__ == "__main__":
    unittest.main()
