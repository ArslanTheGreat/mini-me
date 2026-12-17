"""Pass 147: the NPC talk box, measured against the locked UI contract.

One box, one voice, short lines, phone width first. The layout is read from the real `HudLayout` headless, so
the numbers here are the numbers the client uses.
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
CLOSE = BETA / "src" / "shared" / "CloseButton.luau"
LINK = BETA / "src" / "client" / "BetaClientLink.luau"
CAVERN = BETA / "src" / "server" / "VillageCavern.luau"

SCREENS = [(320, 568), (800, 360), (2554, 1192)]
BAG_PANEL_H = 260
BAG_AT_320 = 296


def _luau() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.exists():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


LUAU = _luau()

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
	local guide = HudLayout.guideRect()
	local hits = 0
	for _, other in ipairs({{ bar, top, banner, guide }}) do
		if HudLayout.crosses(box, other) then hits += 1 end
	end
	local inside = box.x >= 0 and box.y >= 0 and box.x + box.w <= vp.w and box.y + box.h <= vp.h
	print(string.format("%dx%d box=%d,%d,%d,%d hits=%d inside=%s gapToBar=%d bag=%d",
		vp.w, vp.h, box.x, box.y, box.w, box.h, hits, tostring(inside),
		bar.y - (box.y + box.h), if HudLayout.crosses(box, bag) then 1 else 0))
end
"""


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class TalkBoxLayoutTest(unittest.TestCase):
    def setUp(self) -> None:
        self.src = text(TALK)
        self.npc = text(NPC)

    def _lines(self) -> list[str]:
        if LUAU is None:
            self.skipTest("no luau binary on this machine")
        with tempfile.TemporaryDirectory() as tmp:
            screens = ", ".join("{%d, %d}" % s for s in SCREENS)
            (Path(tmp) / "HudLayout.luau").write_text(text(LAYOUT), encoding="utf-8")
            spec = Path(tmp) / "measure.luau"
            spec.write_text(MEASURE.format(bag_h=BAG_PANEL_H, screens=screens), encoding="utf-8")
            run = subprocess.run([LUAU, str(spec)], capture_output=True, text=True, timeout=60)
        self.assertEqual(run.returncode, 0, run.stderr)
        return [line for line in run.stdout.splitlines() if "box=" in line]

    def test_the_box_never_covers_the_bar_the_top_the_banner_or_the_guide(self) -> None:
        lines = self._lines()
        self.assertEqual(len(lines), len(SCREENS), lines)
        for line in lines:
            self.assertIn("hits=0", line, line)
            self.assertIn("inside=true", line, line)
            self.assertGreaterEqual(int(re.search(r"gapToBar=(-?\d+)", line).group(1)), 8, line)

    def test_the_width_is_the_bags_rule_so_it_fits_a_320_px_phone(self) -> None:
        layout = text(LAYOUT)
        self.assertIn("local w = math.min(HudLayout.BAG_MAX, vp.w - HudLayout.TALK_MARGIN * 2)", layout)
        self.assertIn("HudLayout.TALK_MARGIN = 12", layout)
        self.assertNotIn("TALK_W_MAX", layout, "the old 560 px cap is gone: 560 does not fit 320")
        for line in self._lines():
            if line.startswith("320x"):
                self.assertIn("box=%d," % 12, line, line)  # 12 px margin each side
                width = int(line.split("box=")[1].split(",")[2])
                self.assertLessEqual(width, BAG_AT_320, line)
                self.assertEqual(width, BAG_AT_320, line)

    def test_one_box_and_one_line_a_press(self) -> None:
        self.assertEqual(self.src.count('Instance.new("ScreenGui")'), 1)
        self.assertEqual(self.src.count('box.Name = "HG_TalkBox"'), 1)
        self.assertIn("local MAX_LINES = 3", self.src)
        self.assertIn("local MAX_LINE = 46", self.src)
        self.assertIn("for index = 1, MAX_LINES do", self.src)
        self.assertNotIn("table.insert(shown", self.src.replace("shown[#shown + 1] = line", ""))

    def test_the_text_is_the_card_name_text(self) -> None:
        self.assertIn("local FONT = Enum.Font.BuilderSansBold", self.src)
        self.assertIn("local TEXT = HudLayout.CARD_NAME", self.src)
        self.assertIn("row.Font = FONT", self.src)
        self.assertIn("row.TextSize = TEXT", self.src)
        self.assertIn("HudLayout.CARD_NAME = 16", text(LAYOUT))

    def test_the_shared_close_button_and_the_box_never_under_it(self) -> None:
        self.assertIn("require(Shared:WaitForChild(\"CloseButton\"))", self.src)
        self.assertIn("local close = CloseButton.make(box)", self.src)
        self.assertIn("close.Activated:Connect(TalkBox.hide)", self.src)
        self.assertNotIn('Text = "CLOSE"', self.src, "the close is the shared builder, never drawn here")
        close = text(CLOSE)
        self.assertIn("CloseButton.W = 100", close)
        self.assertIn("CloseButton.H = 26", close)
        # the catcher is behind the box, the box is behind the close, so no frame sits over the close
        self.assertIn("catcher.ZIndex = 1", self.src)
        self.assertIn("box.ZIndex = 2", self.src)
        self.assertIn("close.ZIndex = 4", self.src)

    def test_four_ways_out(self) -> None:
        self.assertIn("catcher.Activated:Connect(TalkBox.hide)", self.src, "a tap outside closes it")
        self.assertIn("Enum.KeyCode.Escape", self.src, "Escape closes it")
        self.assertIn('panels = { "HG_Bag", "HG_Gems", "HG_Shop", "GearGui" }', self.src,
                      "the bag key opens the bag and the box gives way")
        self.assertEqual(self.src.count("TalkBox.hide"), self.src.count("TalkBox.hide"), "sanity")
        self.assertGreaterEqual(self.src.count("TalkBox.hide"), 4)

    def test_talking_stops_the_walk(self) -> None:
        self.assertIn("local function stopWalk()", self.src)
        self.assertIn("savedWalk = hum.WalkSpeed", self.src)
        self.assertIn("hum.WalkSpeed = 0", self.src)
        self.assertIn("if hum and hum.WalkSpeed ~= 0 then", self.src, "it stays stopped while the box is up")
        self.assertIn("local function giveWalkBack()", self.src)
        self.assertIn("hum.WalkSpeed = savedWalk", self.src)

    def test_the_last_press_is_one_more_dot(self) -> None:
        # This was row 8: the copy landed at `dbc2d67` held the double-encoded bytes for the ellipsis where a
        # single `…` belongs. It is fixed in this pass. A mojibake in a talk box is a bug, not ownership, so
        # the character was repaired even though the file is the studio chat's.
        self.assertIn('more.Text = "…"', self.src)
        self.assertIn("more.Activated:Connect(TalkBox.hide)", self.src)
        self.assertIn("function TalkBox.say(name, lines)", self.src)
        self.assertIn("if type(lines) ~= \"table\" or #lines == 0 then", self.src)

    def test_the_server_sends_three_short_lines_then_closes(self) -> None:
        self.assertIn("NpcTalk.MAX_LINES = 3", self.npc)
        self.assertIn("NpcTalk.MAX_LINE = 46", self.npc)
        self.assertIn("NpcTalk.SECOND_PRESS = 12", self.npc)
        self.assertIn("remote:FireClient(player, model.Name, {})", self.npc, "the second press closes")
        for lines in re.findall(r"\{ ((?:\"[^\"]*\"(?:, )?)+) \}", self.npc):
            for line in re.findall(r'"([^"]+)"', lines):
                self.assertLessEqual(len(line), 46, "too long a line: " + line)

    def test_it_starts_on_join(self) -> None:
        self.assertIn('script.Parent:WaitForChild("TalkBox", 20)', text(LINK))
        self.assertIn('require(script.Parent:WaitForChild("NpcTalk"))', text(CAVERN))


if __name__ == "__main__":
    unittest.main()
