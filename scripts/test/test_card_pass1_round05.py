"""Pass 1 round 5: framed art window on the wider card, with the drawn face kept in proportion.

The art window is now 84 x 50 (wider than the old 60 x 56). A 54 x 50 portrait stage keeps her
fallback face from stretching; her drawing parts stay the same and the uploaded picture still
sits in the frame over the drawn face, under the rarity band and token.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARDART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return CARDART.read_text(encoding="utf-8")


def rect(name: str) -> dict[str, float]:
    found = re.search(r"^CardArt\.%s = \{ ([^}]+) \}$" % name, src(), re.M)
    if not found:
        raise AssertionError("CardArt.%s is missing" % name)
    return {k: float(v) for k, v in re.findall(r"(\w+) = ([0-9.]+)", found.group(1))}


class CardPass1Round05(unittest.TestCase):
    def test_portrait_stage_keeps_the_old_face_aspect_inside_the_wide_art(self) -> None:
        stage = rect("STAGE")
        art = rect("PICTURE")
        self.assertEqual(stage, {"x": 15, "y": 0, "w": 54, "h": 50})
        self.assertGreaterEqual(stage["x"], 0)
        self.assertLessEqual(stage["x"] + stage["w"], art["w"], "stage stays inside the art window")
        self.assertLessEqual(stage["y"] + stage["h"], art["h"])
        old_aspect = 60 / 56
        self.assertLess(abs(stage["w"] / stage["h"] - old_aspect), 0.02,
                        "the stage keeps the old 60 x 56 portrait proportion")
        body = src()
        self.assertIn('local stage = frame(parent, "Portrait stage", UDim2.fromOffset(CardArt.STAGE.x, CardArt.STAGE.y),',
                      body)
        self.assertIn('local head = frame(stage, "Portrait"', body)
        self.assertIn("stage.ClipsDescendants = true", body)
        self.assertIn("portrait(art, g)", body)
        self.assertLess(body.index("portrait(art, g)"), body.index("if CardArt.hasPicture(g) then"))

    def test_art_window_has_a_1_px_edge_and_the_picture_still_sits_over_the_drawn_face(self) -> None:
        body = src()
        self.assertIn('artEdge.Name = "Art edge"', body)
        self.assertIn("artEdge.Color = FRAME_INK", body)
        self.assertIn("artEdge.Thickness = 1", body)
        self.assertIn("artEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border", body)
        self.assertIn('local art = frame(root, "Art", UDim2.fromOffset(CardArt.PICTURE.x, CardArt.PICTURE.y),',
                      body)
        self.assertIn("picture.ScaleType = Enum.ScaleType.Crop", body)
        self.assertIn("picture.ZIndex = 2", body)
        self.assertIn("picture.Parent = root", body)

    def test_her_drawn_face_parts_are_unchanged(self) -> None:
        body = src()
        for part in ('"Shoulders"', '"Collar"', '"Hair back"', '"Face"', '"Hair fringe"', '"Eye"', '"Brow"', '"Mouth"'):
            self.assertIn(part, body, "the fallback face keeps %s" % part)
        self.assertEqual(CARDART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
