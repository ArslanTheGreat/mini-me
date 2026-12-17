"""World pass 1 round 12: AreaLight rig stops putting 2+ brightness and 90-stud lights in the town."""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "AreaLight.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "AreaLight.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class AreaLightRigTest(unittest.TestCase):
    def test_every_rig_call_is_below_the_cap(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            calls = re.findall(
                r'\b(?:spot|point)\("[^"]+",\s*(.+),\s*([0-9.]+),\s*([0-9.]+),\s*',
                src,
            )
            self.assertGreaterEqual(len(calls), 10, f"{path}: parsed {len(calls)} rig calls")
            for _, brightness, light_range in calls:
                self.assertLessEqual(float(brightness), 1.5, f"{path}: brightness {brightness}")
                self.assertLessEqual(float(light_range), 40.0, f"{path}: range {light_range}")
            for stale in (
                "bench spot 3.0",
                "mouth 2.4",
                "seam core 2.6",
                "lookout lantern 2.0",
                "under 3.1 brightness",
            ):
                self.assertNotIn(stale, src, path)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
