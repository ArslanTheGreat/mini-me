"""World pass 1 round 1: GearPanel buttons must use Activated, not mouse-only clicks."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GearPanel.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GearPanel.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class GearPanelActivatedTest(unittest.TestCase):
    def test_every_gear_button_uses_activated(self) -> None:
        src = read(BETA)
        self.assertNotIn("MouseButton1Click", src)
        for needle in (
            "tab.Activated:Connect",
            "row.button.Activated:Connect",
            "fitBest.Activated:Connect",
            "takeOff.Activated:Connect",
            "close.Activated:Connect",
        ):
            self.assertIn(needle, src)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
