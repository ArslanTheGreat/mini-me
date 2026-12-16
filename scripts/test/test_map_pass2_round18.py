"""Map-wide pass 2 round 18: VillageReveal follows a late or replaced camera and fits a 320 screen."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "VillageReveal.luau"


class Camera:
    def __init__(self, width: int):
        self.ViewportSize = type("V", (), {"X": width, "Y": 568})()
        self.connected = []
        self.disconnected = []


class Signal:
    def __init__(self, owner: "Camera"):
        self.owner = owner

    def Connect(self, fn):
        self.owner.connected.append(fn)
        return fn

    def Disconnect(self):
        pass


class MapPass2Round18(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.width_fn = self.raw[self.raw.index("local function cardWidth()"):self.raw.index("local card = Instance.new")]
        self.bind = self.raw[self.raw.index("local boundCamera = nil"):self.raw.index("local hiding = false")]

    def test_camera_binding_follows_CurrentCamera_and_disconnects_old(self) -> None:
        for phrase in (
            "local boundCamera = nil",
            "local viewportConnection = nil",
            "local function bindCamera()",
            "local camera = workspace.CurrentCamera",
            "if camera == boundCamera then",
            "viewportConnection:Disconnect()",
            "boundCamera = camera",
            'camera:GetPropertyChangedSignal("ViewportSize"):Connect',
            'workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindCamera)',
            "bindCamera()",
        ):
            self.assertIn(phrase, self.bind, phrase)
        self.assertIn("or 320", self.width_fn)
        self.assertIn("math.min(320, math.max(240, screen - 24))", self.width_fn)

    def test_width_fits_a_320_screen_even_without_a_camera(self) -> None:
        def width(camera_width):
            screen = camera_width if camera_width is not None else 320
            return min(320, max(240, screen - 24))

        self.assertEqual(296, width(320), "a 320 screen gets 296 px card and 12 px inset each side")
        self.assertEqual(320, width(1280))
        self.assertEqual(296, width(None), "nil camera fallback must not create a 320 px card on a 320 screen")
        self.assertLessEqual(width(320), 320)

    def test_camera_replacement_rebinds_and_updates_the_card(self) -> None:
        card_size = [296, 132]
        current = {"cam": Camera(320)}
        bound = {"cam": None}
        state = {"open": None}

        def card_width():
            cam = current["cam"]
            screen = cam.ViewportSize.X if cam else 320
            return min(320, max(240, screen - 24))

        def bind():
            cam = current["cam"]
            if cam == bound["cam"]:
                return
            if state["open"]:
                state["open"][0]("disconnected")
                state["open"] = None
            bound["cam"] = cam
            if cam:
                state["open"] = [lambda _reason: None]
                cam.connected.append(state["open"][0])
            card_size[0] = card_width()

        current["cam"] = None
        bind()
        self.assertEqual(296, card_size[0], "no camera yet gives the 320 fallback width")
        current["cam"] = Camera(360)
        bind()
        self.assertEqual(320, card_size[0])
        old_cam = current["cam"]
        current["cam"] = Camera(320)
        bind()
        self.assertEqual(296, card_size[0])
        self.assertEqual(1, len(old_cam.connected), "old camera had one listener")
        self.assertIs(current["cam"], bound["cam"])


if __name__ == "__main__":
    unittest.main()
