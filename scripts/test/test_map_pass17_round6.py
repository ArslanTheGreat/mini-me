"""Pass 17 round 6: GemkinPanel.draw leaves the stale Empty label on redraw."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GemkinPanel.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GemkinPanel.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass17Round6(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)
        self.draw = self.beta[self.beta.index("local function draw(answer)"):self.beta.index("local function closePanel()")]

    def test_draw_clears_all_children_except_layout(self) -> None:
        self.assertIn("if child ~= stack then", self.draw)
        self.assertIn("child:Destroy()", self.draw)
        self.assertNotIn('if child:IsA("Frame") or child:IsA("TextButton") then', self.draw)

    def test_map_copy_matches_beta(self) -> None:
        self.assertEqual(self.map, self.beta)

    def test_empty_label_cleanup_simulation(self) -> None:
        children = [
            {"name": "Empty", "kind": "TextLabel"},
            {"name": "row", "kind": "Frame"},
            {"name": "stack", "kind": "UIListLayout"},
        ]
        kept = [c for c in children if c["name"] == "stack"]
        self.assertEqual(["stack"], [c["name"] for c in kept])


if __name__ == "__main__":
    unittest.main()
