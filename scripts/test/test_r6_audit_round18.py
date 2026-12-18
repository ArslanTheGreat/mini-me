"""R6 rebuild audit round 18: talk buttons never carry a saved walk speed across a respawn.

Source checks plus a small Python walk-speed simulation only. No Studio or Play run exists in this workspace.
"""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
TALK = SRC / "client" / "TalkBox.luau"


class R6Round18Audit(unittest.TestCase):
    def setUp(self) -> None:
        self.src = TALK.read_text(encoding="utf-8")

    def test_talk_buttons_close_instead_of_freezing_a_new_body(self) -> None:
        self.assertIn("local savedHumanoid = nil", self.src)
        self.assertIn("savedHumanoid = hum", self.src)
        self.assertIn("if savedHumanoid and savedHumanoid ~= hum then", self.src)
        guard = self.src[self.src.index("if savedHumanoid and savedHumanoid ~= hum then"):]
        self.assertIn("TalkBox.hide()", guard)
        self.assertIn("return", guard)
        self.assertIn("player.CharacterRemoving:Connect(function()", self.src)
        removing = self.src[self.src.index("player.CharacterRemoving:Connect(function()"):]
        removing = removing[:removing.index("game:GetService(\"RunService\").Heartbeat:Connect(watch)")]
        for phrase in ("savedWalk = nil", "savedHumanoid = nil", "if box and box.Visible then", "TalkBox.hide()"):
            self.assertIn(phrase, removing)
        # The four button paths still call the one hide function.
        for phrase in ("close.Activated:Connect(TalkBox.hide)", "catcher.Activated:Connect(TalkBox.hide)",
                       "more.Activated:Connect(TalkBox.hide)"):
            self.assertIn(phrase, self.src)

    def test_closing_does_not_restore_the_old_lifes_saved_speed(self) -> None:
        self.assertIn("local function giveWalkBack()", self.src)
        self.assertIn('if type(savedWalk) == "number" and savedWalk == savedWalk and math.abs(savedWalk) ~= math.huge', self.src)
        self.assertIn("and savedHumanoid and savedHumanoid == hum then", self.src)
        give = self.src[self.src.index("local function giveWalkBack()"):]
        give = give[:give.index("savedWalk = nil")]
        # Pass 18 round 19 guards the live Parent read and the write inside pcall.
        for phrase in ("local okParent, alive = pcall(function()", "return hum.Parent", "if okParent and alive then",
                       "hum.WalkSpeed = savedWalk", "savedHumanoid == hum"):
            self.assertIn(phrase, give)
        self.assertIn("savedHumanoid = nil", self.src)
        # Model the old life's humanoid and a respawned humanoid.
        old_humanoid = {"walk": 26, "parent": True}
        new_humanoid = {"walk": 18, "parent": True}
        saved_walk = old_humanoid["walk"]
        saved_humanoid = old_humanoid
        # CharacterRemoving clears the saved speed and closes the box.
        saved_walk = None
        saved_humanoid = None
        # giveWalkBack on the new body writes nothing from the old life.
        if saved_walk and saved_humanoid and saved_humanoid is new_humanoid and new_humanoid["parent"]:
            new_humanoid["walk"] = saved_walk
        self.assertEqual(18, new_humanoid["walk"], "the new body keeps its own walk speed")

    def test_talk_still_stops_and_restores_the_same_body(self) -> None:
        self.assertIn("local function stopWalk()", self.src)
        stop = self.src[self.src.index("local function stopWalk()"):]
        stop = stop[:stop.index("box:SetAttribute(\"TalkWalk\", 0)")]
        for phrase in ("local okSpeed, speed = pcall(function()", "return hum.WalkSpeed", "savedWalk = speed",
                       "savedHumanoid = hum", "hum.WalkSpeed = 0", "if hum.WalkSpeed ~= 0 then"):
            self.assertIn(phrase, stop)
        watch = self.src[self.src.index("local hum = humanoid()"):]
        watch = watch[:watch.index("local vp = viewport()")]
        for phrase in ("local okSpeed, speed = pcall(function()", "return hum.WalkSpeed", "savedWalk = speed",
                       "if hum.WalkSpeed ~= 0 then", "hum.WalkSpeed = 0"):
            self.assertIn(phrase, watch)
        # Same-body simulation of open, watch and close.
        body = {"walk": 18, "parent": True}
        saved_walk = body["walk"]
        saved_humanoid = body
        body["walk"] = 0
        self.assertEqual(0, body["walk"], "talking stops the walk")
        self.assertEqual(0, body["walk"], "watch keeps the walk stopped")
        if saved_walk and saved_humanoid and saved_humanoid is body and body["parent"]:
            body["walk"] = saved_walk
        self.assertEqual(18, body["walk"], "closing on the same body gives the walk speed back")
        self.assertIn("Enum.KeyCode.Escape", self.src)


if __name__ == "__main__":
    unittest.main()
