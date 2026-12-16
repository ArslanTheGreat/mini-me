"""Pass 3 round 2: GearPanel fits a 320 px phone: header clears the close button and follows the camera."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GearPanel.luau"


class MapPass3Round2(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.width_fn = self.raw[self.raw.index("local function screenWidth()"):self.raw.index("local function panelWidth()")]
        self.layout = self.raw[self.raw.index("local function layout()"):self.raw.index("workspace:GetPropertyChangedSignal(\"CurrentCamera\")")]
        self.bind = self.raw[self.raw.index("local boundCamera = nil"):self.raw.index("local function rowFor")]

    def test_panel_clamps_at_320_and_header_clears_close(self) -> None:
        self.assertIn("or 320", self.width_fn)
        self.assertNotIn("or 1280", self.width_fn)
        self.assertIn("math.min(352, math.max(240, screenWidth() - 24))", self.raw)
        self.assertIn("header.Size = UDim2.fromOffset(math.max(80, w - 126), 26)", self.layout)
        for phrase in ("local boundCamera = nil", "local hasBound = false", "if hasBound and camera == boundCamera then",
                       "local function bindCamera()", "viewportConnection:Disconnect()",
                       'camera:GetPropertyChangedSignal("ViewportSize"):Connect(layout)',
                       'workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindCamera)', "bindCamera()"):
            self.assertIn(phrase, self.bind, phrase)

    def test_header_and_close_do_not_overlap_at_320_or_normal_width(self) -> None:
        def panel_width(screen):
            return min(352, max(240, screen - 24))

        def header_right(w):
            return 14 + max(80, w - 126)

        def close_left(w):
            return w - (6 + 100)

        for screen in (320, 360, 390, 1280):
            w = panel_width(screen)
            self.assertLessEqual(w, screen - 24, f"panel must keep 12 px margins at {screen}")
            self.assertLessEqual(header_right(w) + 6, close_left(w), f"header must clear the close button at {screen}")
            self.assertGreaterEqual(close_left(w), 0)
        self.assertEqual(296, panel_width(320))
        self.assertEqual(352, panel_width(1280))
        fallback_screen = 320
        self.assertEqual(296, panel_width(fallback_screen), "nil camera falls back to 320 screen, giving 296 px")
        # The old fixed 220 px header overlapped the close button at 320.
        self.assertGreater(14 + 220, 296 - 106, "old 220 px header ran under CLOSE at 296 px")

    def test_rows_tabs_and_buttons_fit_inside_a_296_px_panel(self) -> None:
        w = 296
        inner = w - 24
        tab = (inner - 12) // 3
        self.assertLessEqual(tab * 3 + 12, inner, "three tabs and two 6 px gaps fit")
        self.assertGreaterEqual(tab, 44, "tab width stays a usable tap")
        button_w = (inner - 6) // 2
        self.assertLessEqual(12 + button_w * 2 + 6, w, "bottom buttons fit")
        self.assertLessEqual(56 + (inner - 150) + 12, inner - 82, "FIT button clears the item text")
        self.assertGreaterEqual(button_w, 44)
        # Camera rebinding updates layout on a late camera and a replacement camera.
        events = []
        current = {"cam": None}
        bound = {"cam": None, "has": False}
        open_conn = {"conn": None}

        def width():
            cam = current["cam"]
            return cam if cam is not None else 320

        def layout():
            events.append(min(352, max(240, width() - 24)))

        def bind():
            cam = current["cam"]
            if bound["has"] and cam == bound["cam"]:
                return
            open_conn["conn"] = None
            bound["has"] = True
            bound["cam"] = cam
            layout()

        bind()
        self.assertEqual(296, events[-1], "no camera yet gives the 320 fallback")
        current["cam"] = 1280
        bind()
        self.assertEqual(352, events[-1])
        current["cam"] = 320
        bind()
        self.assertEqual(296, events[-1])


if __name__ == "__main__":
    unittest.main()
