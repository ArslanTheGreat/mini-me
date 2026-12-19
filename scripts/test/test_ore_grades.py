"""Pass 146: the ore nodes on W02 and W03 and the drop contract that pays them.

Master's rule: one letter a node, roman numerals. A map node wears `Grade` as 'I' to 'V'; the core table
counts in 1 to 5. `GradeLabel.number` is the one place the letter is turned back into a number, and this
file runs that file headless (it uses no Roblox API) and reads the wiring from the source.
"""

from __future__ import annotations

import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta"
SRC = BETA / "src"
GRADE = SRC / "shared" / "GradeLabel.luau"
ORE = SRC / "server" / "OreNodes.luau"
MINING = SRC / "server" / "PhysicalMining.luau"
SEAMS = SRC / "shared" / "Seams.luau"
CONFIG = SRC / "shared" / "Config.luau"


def _luau() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.exists():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


LUAU = _luau()

SPEC = """
local GradeLabel = require("./GradeLabel")
assert(GradeLabel.number("I") == 1, "I")
assert(GradeLabel.number("III") == 3, "III")
assert(GradeLabel.number("V") == 5, "V")
assert(GradeLabel.number(4) == 4, "a number stays a number")
assert(GradeLabel.number("junk") == 1, "junk reads as I")
assert(GradeLabel.number(nil) == 1, "nil reads as I")
assert(GradeLabel.letter(1) == "I", "letter 1")
assert(GradeLabel.letter(5) == "V", "letter 5")
assert(GradeLabel.letter(9) == "V", "letter is clamped")
print("letter and number agree")
"""


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class GradeLetterTest(unittest.TestCase):
    def test_the_letter_and_the_number_agree(self) -> None:
        if LUAU is None:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        with tempfile.TemporaryDirectory() as tmp:
            spec = Path(tmp) / "grade_number.spec.luau"
            (Path(tmp) / "GradeLabel.luau").write_text(text(GRADE), encoding="utf-8")
            spec.write_text(SPEC, encoding="utf-8")
            run = subprocess.run([LUAU, str(spec)], capture_output=True, text=True, timeout=60)
        self.assertEqual(run.returncode, 0, run.stderr or run.stdout)
        self.assertIn("letter and number agree", run.stdout)

    def test_the_letters_are_the_five_the_owner_named(self) -> None:
        config = text(CONFIG)
        self.assertIn("Config.gradeNames = { 'I', 'II', 'III', 'IV', 'V' }", config)
        grade = text(GRADE)
        self.assertIn('local LETTERS = { "I", "II", "III", "IV", "V" }', grade)


class OreNodeWiringTest(unittest.TestCase):
    def test_six_nodes_a_map_and_one_letter_each(self) -> None:
        ore = text(ORE)
        self.assertIn("OreNodes.SIX = 6", ore)
        self.assertIn('string.sub(child.Name, 1, 7) == "HG_Ore_"', ore)
        self.assertIn('node:SetAttribute("Grade", shown)', ore, "one letter a node")
        self.assertIn('node:SetAttribute("GradeNumber", number)', ore)
        self.assertIn('node:SetAttribute("SeamTier", "seam")', ore, "the strike reads the same tier as the town")
        # Pass 44 round 19 (source commit 15154081): seamHits is sanitized before the Hits stamp.
        self.assertIn("local seamHits = Config.seamHits", ore)
        self.assertIn("node:SetAttribute(\"Hits\", seamHits)", ore)
        # it adopts, it never builds or removes
        for bad in ('Instance.new("Part")', ":Destroy()", "PivotTo", ":Clone()"):
            self.assertNotIn(bad, ore, bad)

    def test_the_cut_reads_a_map_node_and_pays_its_letter(self) -> None:
        mining = text(MINING)
        seams = text(SEAMS)
        # Pass 295 (fac706a): one SeamTier finder replaced the fixed BETA_Nodes / HG_Ore_* folder list.
        # Pass 50 round 12: the finder module is captured and checked before Seams.folders() runs.
        self.assertIn('local Seams = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("Seams"))', mining, "the strike uses the one SeamTier finder")
        self.assertIn("return Seams.folders()", mining, "the strike uses the one SeamTier finder")
        self.assertIn('item:GetAttribute("SeamTier") ~= nil', seams, "the finder walks every SeamTier model")
        self.assertIn('m:GetAttribute("Cavern") == true or type(m:GetAttribute("Grade")) == "string"', mining)
        self.assertIn('m:GetAttribute("SeamTier") ~= nil', mining, "a map node with SeamTier is a seam")
        self.assertIn("forced = GradeLabel.number(shown)", mining, "the letter becomes the core's grade")
        self.assertIn("spawnCore(pivot * CFrame.new(0, 0.5, 1.2), player, tier, forced)", mining)
        # the letter path sits inside popCore, before the core is made
        pop = mining.split("local function popCore(", 1)[1].split("\nend", 1)[0]
        self.assertIn('seam:GetAttribute("Grade")', pop)
        self.assertIn("GradeLabel.number(shown)", pop)
        self.assertLess(pop.index("GradeLabel.number(shown)"), pop.index("spawnCore("))

    def test_the_mine_folders_and_the_map_folders_are_one_list(self) -> None:
        mining = text(MINING)
        seams = text(SEAMS)
        # Pass 295 (fac706a): Seams.folders() returns the parent of every SeamTier model, mine and map alike.
        self.assertIn("local function seamFolders(): { any }", mining)
        self.assertIn('local Seams = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("Seams"))', mining)
        self.assertIn("return Seams.folders()", mining)
        self.assertIn("for _, folder in ipairs(folders) do", mining)
        self.assertIn("for _, item in ipairs(workspace:GetDescendants()) do", seams)
        self.assertIn('if item:IsA("Model") and item:GetAttribute("SeamTier") ~= nil then', seams)
        self.assertIn("function Seams.folders(): { Instance }", seams)
        self.assertIn("local parent = entry.model.Parent", seams)
        self.assertIn("table.insert(out, parent)", seams)
        self.assertNotIn('workspace:FindFirstChild("BETA_Nodes")', mining, "the old fixed folder list is gone")
        self.assertNotIn('string.sub(child.Name, 1, 7) == "HG_Ore_"', mining, "the old fixed map folder list is gone")

    def test_a_place_that_already_says_stone_keeps_stone(self) -> None:
        """Pass 149: the boot writes a default tier only when the node has none."""
        ore = text(ORE)
        guarded = ore.split('if node:GetAttribute("SeamTier") == nil then', 1)
        self.assertEqual(len(guarded), 2, "SeamTier must be written only when it is missing")
        self.assertIn('node:SetAttribute("SeamTier", "seam")', guarded[1], "the default lives inside the guard")
        before = ore.split('if node:GetAttribute("SeamTier") == nil then', 1)[0]
        self.assertNotIn('node:SetAttribute("SeamTier", "seam")', before, "nothing writes the tier before the guard")

    def test_the_drop_carries_the_letter_the_node_wears(self) -> None:
        """Pass 149: a IV node drops a IV core. The letter comes from Config, not from a second helper."""
        mining = text(MINING)
        spawn = mining.split("local function spawnCore(", 1)[1].split("\nend", 1)[0]
        self.assertIn("row.gradeName = Config.gradeNames[row.grade]", spawn)
        self.assertNotIn("SharedMining.gradeName(row.grade)", spawn, "a missing helper must not leave a random letter")
        pop = mining.split("local function popCore(", 1)[1].split("\nend", 1)[0]
        self.assertIn('seam:GetAttribute("Grade")', pop)
        self.assertIn("GradeLabel.number(shown)", pop)
        self.assertIn('seam:GetAttribute("GradeNumber")', pop, "a node with no letter still pays its number")
        self.assertLess(pop.index("GradeLabel.number(shown)"), pop.index("spawnCore("))

    def test_it_starts_on_the_server(self) -> None:
        cavern = text(SRC / "server" / "VillageCavern.luau")
        self.assertIn('require(script.Parent:WaitForChild("OreNodes"))', cavern)
        self.assertIn("OreNodes.start()", cavern)


class SiblingTest(unittest.TestCase):
    """Pass 149: a missing sibling degrades, it never waits for ever."""

    NAMES = ("MiningService", "GirlGear", "DeepWell", "VillageCavern", "Guidance", "SeamRush",
             "CuttingHouse", "Wallet")

    def test_every_wait_has_a_timeout(self) -> None:
        mining = text(MINING)
        self.assertIn("local SIBLING_TIMEOUT = 2", mining)
        self.assertIn("script.Parent:WaitForChild(name, SIBLING_TIMEOUT)", mining)
        for line in mining.splitlines():
            if "script.Parent:WaitForChild(" not in line:
                continue
            name = re.search(r'script\.Parent:WaitForChild\("([^"]+)"', line)
            if not name or name.group(1) == "MineAir":
                continue
            self.assertRegex(line, r'WaitForChild\("[^"]+", (?:\d+|SIBLING_TIMEOUT)\)',
                             "a wait with no timeout hangs the place: " + line.strip())

    def test_the_eight_siblings_go_through_the_helper(self) -> None:
        mining = text(MINING)
        for name in self.NAMES:
            self.assertIn('"%s"' % name, mining)
            self.assertNotIn('script.Parent:WaitForChild("%s")' % name, mining,
                             "%s is still waited on without a timeout" % name)
        self.assertIn("PhysicalMining.sibling = sibling", mining)

    def test_a_missing_service_still_breaks_the_seam(self) -> None:
        mining = text(MINING)
        self.assertIn('local MiningService = sibling("MiningService")', mining)
        self.assertIn("local ok = false\n\tif MiningService then", mining, "the service is optional")
        self.assertIn('local Mining = sibling("MiningService")', mining, "the take prompt asks the helper")
        self.assertIn("Cores are not kept in this place", mining, "and says so in plain words")
        self.assertIn('print("[Shards] no DeepWell here, so no Shards are banked (the seam still breaks)")', mining)
        self.assertIn('seam:SetAttribute("Spent", true)', mining, "the swing finishes without the service")

    def test_the_travel_doors_wait_for_save_with_a_timeout(self) -> None:
        doors = text(SRC / "server" / "TravelDoors.luau")
        self.assertIn('script.Parent:WaitForChild("Save", 5)', doors)
        self.assertIn("local Save = nil", doors, "a map place has no Save, and the doors still work")


if __name__ == "__main__":
    unittest.main()
