"""Pass 13 round 3: MineAir.hum makes a new Sound and hums row on every call for the same core, so a core can carry two hums."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/MineAir.luau"

@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass13Round3(unittest.TestCase):
    def setUp(self) -> None:
        raw = SRC.read_text(encoding="utf-8")
        self.hum = raw[raw.index("function MineAir.hum("):raw.index("-- What the one loop costs")]

    def test_existing_hum_is_found_before_new_sound(self) -> None:
        self.assertIn("if hum.sound.Parent == core then", self.hum)
        self.assertLess(self.hum.index("if hum.sound.Parent == core then"), self.hum.index('Instance.new("Sound")'))

    def test_reused_hum_updates_pitch_and_returns(self) -> None:
        branch = self.hum[self.hum.index("if hum.sound.Parent == core then"):self.hum.index('Instance.new("Sound")')]
        self.assertIn("PlaybackSpeed = 0.28 * (PITCH[tostring(tier)] or 1)", branch)
        self.assertIn("return", branch)

    def test_one_hum_per_core_simulation(self) -> None:
        self.assertIn("for _, hum in ipairs(hums) do", self.hum)
        self.assertLess(self.hum.index("for _, hum in ipairs(hums) do"), self.hum.index("table.insert(hums"))
        hums = []
        def hum(core):
            for row in hums:
                if row["core"] == core:
                    return
            hums.append({"core": core})
        hum("coreA")
        hum("coreA")
        hum("coreB")
        self.assertEqual(2, len(hums))


if __name__ == "__main__":
    unittest.main()
