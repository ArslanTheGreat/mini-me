"""Item 6 first 30 seconds: the preplaced starter rock is registered, not rebuilt.

The rock model and the live guide step already exist. These checks prove the
registration writes the seam contract only, runs at module load and start, and
that the measured spawn-to-rock distance plus three swings is under 10 s.
"""

from __future__ import annotations

import json
import math
import pathlib
import re
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MINING = SRC / "server" / "PhysicalMining.luau"
CONFIG = SRC / "shared" / "Config.luau"
LADDER = SRC / "shared" / "PickaxeLadder.luau"
SNAPSHOT = ROOT / "captures" / "snapshots" / "before-i4.json"
LIVE_GUIDANCE = ROOT / "captures" / "pass329" / "v668-Guidance.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


def ensure_function() -> str:
    text = strip_comments(MINING.read_text(encoding="utf-8"))
    start = text.index("local function ensureStarterRock(): boolean")
    end = text.index("PhysicalMining.ensureStarterRock = ensureStarterRock", start)
    return text[start:end] + "PhysicalMining.ensureStarterRock = ensureStarterRock\n"


class StarterRockSourceTest(unittest.TestCase):
    def setUp(self) -> None:
        self.mining = strip_comments(MINING.read_text(encoding="utf-8"))
        self.fn = ensure_function()

    def test_ensure_runs_at_load_and_in_start(self) -> None:
        self.assertIn("PhysicalMining.ensureStarterRock = ensureStarterRock", self.mining)
        self.assertIn("ensureStarterRock()", self.mining.split("function PhysicalMining.start()", 1)[1])
        self.assertGreaterEqual(self.mining.count("ensureStarterRock()"), 2)

    def test_ensure_only_sets_attributes_and_never_rebuilds(self) -> None:
        for bad in ("Instance.new", ":Clone(", ":Destroy(", "PivotTo(", "SetAttribute(\"Cavern\"", "model.Parent"):
            self.assertNotIn(bad, self.fn, bad)
        for expected in (
            'setAttr("Cavern", true)',
            'setAttr("SeamTier", "tutorial")',
            'setAttr("Kind", "tutorial")',
            'setAttr("Hits", 3)',
            'setAttr("Pick", 1)',
            'setAttr("Spent", false)',
            'rock.PrimaryPart = body',
            "no rock is rebuilt here",
        ):
            self.assertIn(expected, self.fn, expected)
        self.assertIn('rock:GetAttribute("SeamTier") == nil', self.fn,
                      "an existing tier is left alone")
        self.assertIn('rock:GetAttribute("Grade") == nil', self.fn,
                      "an existing grade is left alone")

    def test_break_path_pays_shards_and_calls_the_guide(self) -> None:
        strike = self.mining.split("function PhysicalMining.strike", 1)[1]
        self.assertIn("DeepWell.addDust(player, amount)", strike)
        self.assertIn('Guidance.seamBroke(player, tier)', strike)
        self.assertIn("if hits >= needed and not seam:GetAttribute(\"PaidDust\") then", strike)

    def test_old_fixed_folder_finder_is_not_reintroduced(self) -> None:
        self.assertNotIn('workspace:FindFirstChild("BETA_Nodes")', self.mining)


class StarterRockHeadlessTest(unittest.TestCase):
    def test_ensure_sets_three_taps_and_keeps_the_model(self) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        spec = """-- test_starter_rock: run the real ensureStarterRock against a tiny model shim.
local function newPart(name)
  local p = { ClassName = "Part", Name = name, _attributes = {}, _children = {} }
  function p:IsA(c) return c == "Part" or c == "BasePart" or c == "Instance" end
  function p:GetAttribute(k) return self._attributes[k] end
  function p:SetAttribute(k, v) self._attributes[k] = v end
  function p:FindFirstChild() return nil end
  return p
end
local function newModel(name)
  local m = { ClassName = "Model", Name = name, _attributes = {}, _children = {}, PrimaryPart = nil }
  function m:IsA(c) return c == "Model" or c == "Instance" end
  function m:GetAttribute(k) return self._attributes[k] end
  function m:SetAttribute(k, v) self._attributes[k] = v end
  function m:FindFirstChild(n)
    for _, child in ipairs(self._children) do
      if child.Name == n then return child end
    end
    return nil
  end
  return m
end
Config = { nodes = { tutorial = { hits = 3, regrow = 5, guaranteedCore = true } } }
PhysicalMining = {}
local body = newPart("Body")
local rock = newModel("StarterRock")
table.insert(rock._children, body)
rock:SetAttribute("Spent", true)
rock:SetAttribute("PaidDust", true)
rock:SetAttribute("SeamTier", "village") -- existing value must be kept
local nodes = newModel("BETA_Nodes")
table.insert(nodes._children, rock)
workspace = { FindFirstChild = function(_, name) if name == "BETA_Nodes" then return nodes end return nil end }
""" + ensure_function() + """
assert(PhysicalMining.ensureStarterRock() == true, "starter rock must be found")
assert(rock:GetAttribute("Cavern") == true, "Cavern")
assert(rock:GetAttribute("Kind") == "tutorial", "Kind tutorial for the guaranteed core")
assert(rock:GetAttribute("Hits") == 3, "three taps")
assert(rock:GetAttribute("Pick") == 1, "starter pick")
assert(rock:GetAttribute("Regrow") == 5, "tutorial regrow")
assert(rock:GetAttribute("SeamTier") == "village", "an existing tier stays")
assert(rock:GetAttribute("Grade") == "I", "grade I default")
assert(rock:GetAttribute("GradeName") == "I", "grade name default")
assert(rock:GetAttribute("Spent") == false, "breakable on a fresh server")
assert(rock:GetAttribute("MineStr") == 0 and rock:GetAttribute("Stage") == 0, "clean hit state")
assert(rock:GetAttribute("PaidDust") == nil, "PaidDust cleared")
assert(rock.PrimaryPart == body, "Body is the pivot if none was set")
assert(rock.Name == "StarterRock" and rock.Parent == nil, "model is not rebuilt or moved")
local again = PhysicalMining.ensureStarterRock()
assert(again == true, "second ensure is idempotent")
assert(rock:GetAttribute("Hits") == 3 and rock:GetAttribute("Spent") == false)
-- No rock in the place: false, and still no rock is built.
workspace = { FindFirstChild = function() return nil end }
assert(PhysicalMining.ensureStarterRock() == false, "missing rock returns false")
print("STARTER ROCK OK hits=3 pick=1 kind=tutorial")
"""
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "spec.luau"
            path.write_text(spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn("STARTER ROCK OK hits=3 pick=1 kind=tutorial", run.stdout)


class StarterRockTimingTest(unittest.TestCase):
    def test_measured_spawn_distance_and_three_taps_are_under_ten_seconds(self) -> None:
        if not SNAPSHOT.exists():
            self.skipTest("no before-i4 snapshot in this workspace")
        data = json.loads(SNAPSHOT.read_text(encoding="utf-8"))
        parts = data["parts"] if isinstance(data, dict) else data
        spawn = next(p for p in parts if p.get("name") == "HG_Spawn")
        rock_parts = [p for p in parts if p.get("path", "").startswith("Workspace.BETA_Nodes.StarterRock.")]
        self.assertEqual(6, len(rock_parts), "the starter rock is the existing six-part model")
        sx, _, sz = spawn["pos"]
        min_x = min(p["pos"][0] - p["size"][0] / 2 for p in rock_parts)
        max_x = max(p["pos"][0] + p["size"][0] / 2 for p in rock_parts)
        min_z = min(p["pos"][2] - p["size"][2] / 2 for p in rock_parts)
        max_z = max(p["pos"][2] + p["size"][2] / 2 for p in rock_parts)
        dx = max(min_x - sx, sx - max_x, 0.0)
        dz = max(min_z - sz, sz - max_z, 0.0)
        distance = math.hypot(dx, dz)
        self.assertAlmostEqual(3.75, distance, places=2, msg="measured spawn to rock face")

        config = strip_comments(CONFIG.read_text(encoding="utf-8"))
        hits = int(re.search(r"tutorial = \{ hits = (\d+)", config).group(1))
        self.assertEqual(3, hits)
        interval = float(re.search(r"Config.hitInterval = ([\d.]+)", config).group(1))
        walk = float(re.search(r"Config.walkSpeed = (\d+)", config).group(1))
        ladder = strip_comments(LADDER.read_text(encoding="utf-8"))
        gaps = [float(x) for x in re.findall(r"key = \"\w+\".*?gap = ([\d.]+)", ladder)]
        self.assertTrue(gaps, "pick gaps read from PickaxeLadder")
        pick_gap = gaps[0]
        contact = 7 / 30  # PickaxeLadder.CONTACT_FRAME / 30 fps
        walk_seconds = distance / walk
        # Conservative: first tap only after arriving, then the slowest spacing (pick swing gap).
        physical_break = walk_seconds + contact + (hits - 1) * pick_gap
        prompt_break = walk_seconds + (hits - 1) * interval
        self.assertLess(physical_break, 10.0)
        self.assertLess(prompt_break, 10.0)
        self.assertAlmostEqual(0.2083, walk_seconds, places=3)

    def test_live_guide_first_step_already_points_at_the_starter_rock(self) -> None:
        if not LIVE_GUIDANCE.exists():
            self.skipTest("no live Guidance capture in this workspace")
        text = LIVE_GUIDANCE.read_text(encoding="utf-8")
        self.assertIn('key = "first_seam"', text)
        self.assertIn('title = "BREAK THE GLOWING ROCK"', text)
        self.assertIn("spot = \"starter\"", text)
        self.assertIn("reward = 250", text)
        self.assertIn("glimmer = 20", text)
        self.assertIn('nodes:FindFirstChild("StarterRock")', text)
        self.assertIn("Guidance.seamBroke", MINING.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
