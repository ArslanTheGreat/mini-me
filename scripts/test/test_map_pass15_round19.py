"""Pass 15 round 19: AreaLight.start sets started before the rebuild, so a throw during the rig build locks retry."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "AreaLight.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass15Round19(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function Light.start()"):self.raw.index("-- every rig light must sit near a floor")]

    def test_started_set_after_rebuild_and_check(self) -> None:
        start = self.start
        self.assertIn("started = true", start)
        old = start.index('workspace:FindFirstChild("HG_AreaLight")')
        self.assertIn("if started then\n\t\treturn\n\tend", start)
        self.assertLess(start.index("if started then"), old)
        self.assertLess(old, start.index("started = true"))
        self.assertLess(start.index("[Light] total lights"), start.index("started = true"))
        self.assertLess(start.index("Light.check()"), start.index("started = true"))

    def test_second_start_still_returns_early(self) -> None:
        start = self.start
        self.assertIn("if started then\n\t\treturn\n\tend", start)
        self.assertIn("started = true", start)
        self.assertLess(start.index('workspace:FindFirstChild("HG_AreaLight")'), start.index("started = true"))

    def test_failed_build_leaves_guard_open_for_retry(self) -> None:
        self.assertLess(self.start.index('workspace:FindFirstChild("HG_AreaLight")'), self.start.index("started = true"))
        started = False
        builds, destroyed, lights = 0, 0, 0

        def start(fail: bool = False, has_old: bool = False):
            nonlocal started, builds, destroyed, lights
            if started:
                return None
            lights = 0
            if has_old:
                destroyed += 1
                if fail:
                    raise RuntimeError("throw during rig build")
            builds += 1
            lights += 19
            started = True
            return lights

        with self.assertRaises(RuntimeError):
            start(True, True)
        self.assertFalse(started)
        self.assertEqual(19, start(False, False))
        self.assertIsNone(start(False, True))
        self.assertEqual((1, 1, 19), (builds, destroyed, lights))


if __name__ == "__main__":
    unittest.main()
