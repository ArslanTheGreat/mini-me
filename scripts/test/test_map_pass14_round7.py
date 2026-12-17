"""Pass 14 round 7: UltimateBoot calls GirlUltimate.start() without pcall, so a start throw kills the boot script with no warning."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/UltimateBoot.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass14Round7(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")

    def test_start_is_pcall_protected(self) -> None:
        self.assertIn("local okStart, started = pcall(GirlUltimate.start)", self.raw)

    def test_failed_start_warns_and_returns(self) -> None:
        self.assertIn('warn("[Ultimate] boot could not start GirlUltimate: " .. tostring(started))', self.raw)
        self.assertLess(self.raw.index("local okStart, started = pcall(GirlUltimate.start)"), self.raw.index("if started then"))

    def test_boot_start_simulation(self) -> None:
        self.assertIn("local okStart, started = pcall(GirlUltimate.start)", self.raw)
        events = []
        def boot(start):
            try:
                value = start()
            except Exception as exc:
                events.append("warn:" + str(exc))
                return None
            if value:
                events.append("started")
            return value
        boot(lambda: (_ for _ in ()).throw(RuntimeError("boom")))
        boot(lambda: "ready")
        self.assertEqual(["warn:boom", "started"], events)

if __name__ == "__main__":
    unittest.main()
