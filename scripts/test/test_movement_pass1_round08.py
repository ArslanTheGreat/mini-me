"""Movement audit pass 1 round 8: photo mode binds a late PlayerGui and its new GUIs.

Test only; no Studio Play claim.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PHOTO = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PhotoModeClient.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MovementPass1Round08Test(unittest.TestCase):
    def test_photo_mode_hides_a_late_playergui_without_losing_hidden_state(self) -> None:
        code = strip_comments(PHOTO.read_text(encoding="utf-8"))
        self.assertIn("local guiWatch = nil", code)
        self.assertIn("local watchedGui = nil", code)
        self.assertIn("local function hideGui()", code)
        self.assertIn("guiWatch = gui.ChildAdded:Connect(function(g)", code)
        self.assertIn('if on and g:IsA("ScreenGui") and g.Enabled and not hidden[g] then', code)
        hide = code[code.index("local function hide()"):code.index("local function show()")]
        self.assertIn("hideGui()", hide)
        self.assertIn("player.ChildAdded:Connect(function(child)", code)
        self.assertIn('if on and child:IsA("PlayerGui") then', code)
        self.assertIn("hideGui()", code[code.index("player.ChildAdded:Connect(function(child)"):])
        show = code[code.index("local function show()"):code.index("local function toggle()")]
        self.assertIn("guiWatch:Disconnect()", show)


if __name__ == "__main__":
    unittest.main()
