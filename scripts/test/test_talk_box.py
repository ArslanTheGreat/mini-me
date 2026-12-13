"""Pass 146: the NPC talk box. One box, one voice, short lines, clear of the bag and the HUD.

The layout numbers come from the real `HudLayout` file, run headless through the same lua binary the grade
spec uses. The client and server rules are checked against the source, the way `test_travel_doors` does.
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
LAYOUT = BETA / "src" / "shared" / "HudLayout.luau"
TALK = BETA / "src" / "client" / "TalkBox.luau"
NPC = BETA / "src" / "server" / "NpcTalk.luau"
LINK = BETA / "src" / "client" / "BetaClientLink.luau"
CAVERN = BETA / "src" / "server" / "VillageCavern.luau"

def _luau() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.exists():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


LUAU = _luau()

# The screens the rule must hold on: a small phone, a tablet lying down, and the Play window.
SCREENS = [(320, 568), (800, 360), (2554, 1192)]
BAG_PANEL_H = 260  # BuildClient's PANEL_H

MEASURE = """
local HudLayout = require("./HudLayout")
local screens = {{ {screens} }}
for _, s in ipairs(screens) do
	local vp = HudLayout.viewport(s[1], s[2])
	local box = HudLayout.talkBox(vp)
	local bag = HudLayout.bagRect(vp, {bag_h})
	local bar = HudLayout.bottomBar(vp).row
	local top = HudLayout.topBar(vp)
	local banner = HudLayout.banner(vp)
	local guide = HudLayout.rect(12, 214, 566, 96)
	local hits = 0
	for _, other in ipairs({{ bar, top, banner, guide }}) do
		if HudLayout.crosses(box, other) then hits += 1 end
	end
	local bagHit = if HudLayout.crosses(box, bag) then 1 else 0
	local inside = box.x >= 0 and box.y >= 0 and box.x + box.w <= vp.w and box.y + box.h <= vp.h
	print(string.format("%dx%d box=%d,%d,%d,%d overlaps=%d bag=%d inside=%s gapToBar=%d",
		vp.w, vp.h, box.x, box.y, box.w, box.h, hits, bagHit, tostring(inside), bar.y - (box.y + box.h)))
end
"""


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class TalkBoxLayoutTest(unittest.TestCase):
    def setUp(self) -> None:
        self.src = text(TALK)
        self.npc = text(NPC)

    def test_the_box_never_covers_the_bag_the_bar_the_top_or_the_guide(self) -> None:
        if LUAU is None:
            self.skipTest("no luau binary on this machine")
        with tempfile.TemporaryDirectory() as tmp:
            script = Path(tmp) / "measure.luau"
            screens = ", ".join("{%d, %d}" % s for s in SCREENS)
            (Path(tmp) / "HudLayout.luau").write_text(text(LAYOUT), encoding="utf-8")
            script.write_text(MEASURE.format(bag_h=BAG_PANEL_H, screens=screens), encoding="utf-8")
            run = subprocess.run([LUAU, str(script)], capture_output=True, text=True, timeout=60)
        self.assertEqual(run.returncode, 0, run.stderr)
        lines = [line for line in run.stdout.splitlines() if "box=" in line]
        self.assertEqual(len(lines), len(SCREENS), run.stdout)
        for line in lines:
            self.assertIn("overlaps=0", line, line)
            self.assertIn("inside=true", line, line)
            gap = int(re.search(r"gapToBar=(-?\d+)", line).group(1))
            self.assertGreaterEqual(gap, 8, line)
            # On a 360 px tall screen the bag panel is 260 tall and no band is left, so there the box is
            # not moved: it hides while the bag is open (tested below). On the taller screens it stands
            # clear of the bag with the bag open.
            # On the Play window the box stands clear of the bag with the bag open. On a 360 px tall screen
            # the bag is 260 tall and the guide card takes the rest, so there the box hides while the bag is
            # open (tested below) instead of moving.
            if line.startswith("2554x") or line.startswith("320x"):
                self.assertIn("bag=0", line, line)

    def test_one_box_one_voice(self) -> None:
        self.assertEqual(self.src.count('Instance.new("ScreenGui")'), 1)
        self.assertEqual(self.src.count('box.Name = "HG_TalkBox"'), 1)
        self.assertEqual(self.src.count('Instance.new("TextLabel")'), 2, "who and one line, no more")
        # a new line replaces the old: `lines` is reset to one line, never appended to
        self.assertIn("lines = { line }", self.src)
        self.assertNotIn("table.insert(lines", self.src)

    def test_lines_are_short(self) -> None:
        self.assertIn("local MAX_LINE = 92", self.src)
        self.assertIn("if #one > MAX_LINE then", self.src)
        for line in re.findall(r'=\s*"([^"]{20,})"', self.npc):
            self.assertLessEqual(len(line), 92, f"NPC line too long ({len(line)}): {line}")

    def test_the_box_hides_while_the_bag_is_open(self) -> None:
        # The bag panel is 260 px tall. On a short screen there is no band left for the box, so the box
        # gives way instead: while the bag is on screen the box is hidden, and it comes back when it closes.
        self.assertIn('panels[#panels + 1] = "HG_Bag"', self.src)
        self.assertIn("if bagOpen() then", self.src)
        self.assertIn("box.Visible = false", self.src)
        self.assertIn("box.Visible = true", self.src)

    def test_the_box_closes_itself(self) -> None:
        self.assertIn("local SHOW_SECONDS = 5", self.src)
        self.assertIn("if hideAt <= 0 or os.clock() > hideAt then", self.src)
        self.assertIn("button.Activated:Connect", self.src)

    def test_the_server_makes_one_prompt_on_each_person_and_no_part(self) -> None:
        self.assertIn('prompt.Name = "HG_TalkPrompt"', self.npc)
        self.assertIn("prompt.HoldDuration = 0", self.npc)
        self.assertIn("prompt.RequiresLineOfSight = false", self.npc)
        self.assertIn("prompt.MaxActivationDistance = NpcTalk.REACH", self.npc)
        self.assertIn("Players:GetPlayerFromCharacter(model) == nil", self.npc, "a player is never a person")
        for bad in ('Instance.new("Part")', ":Destroy()", "PivotTo", ":MoveTo(", ":Clone()"):
            self.assertNotIn(bad, self.npc, bad)

    def test_the_one_remote_is_named_and_used_by_both_sides(self) -> None:
        self.assertIn('NpcTalk.REMOTE = "HG_Talk"', self.npc)
        self.assertIn('ReplicatedStorage:WaitForChild("HG_Talk", 30)', self.src)
        self.assertIn("remote:FireClient(player, model.Name, line)", self.npc)

    def test_it_starts_on_join(self) -> None:
        self.assertIn('script.Parent:WaitForChild("TalkBox", 20)', text(LINK))
        self.assertIn('require(script.Parent:WaitForChild("NpcTalk"))', text(CAVERN))


if __name__ == "__main__":
    unittest.main()
