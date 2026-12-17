"""Pass 6 round 1: TravelDoors binds its watchers once across repeated starts."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass5_round13 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
DOORS = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "TravelDoors.luau"

SPEC_WELL = r"""
local holder = Doors.start()
want(holder ~= nil, "first Wellmouth start builds")
Doors.start()
Doors.start()
want(#PLAYERS.PlayerRemoving.handlers == 1, "one PlayerRemoving handler after three starts, got " .. tostring(#PLAYERS.PlayerRemoving.handlers))
want(#TELEPORT.TeleportInitFailed.handlers == 1, "one TeleportInitFailed handler after three starts, got " .. tostring(#TELEPORT.TeleportInitFailed.handlers))
want(#PLAYERS.PlayerAdded.handlers == 0, "Wellmouth has no arrival watcher")
print("PASS6 R1 WELL OK")
"""

SPEC_HOLLOW = r"""
local holder = Doors.start()
want(holder ~= nil, "first Hollow start builds")
Doors.start()
Doors.start()
want(#PLAYERS.PlayerRemoving.handlers == 1, "one PlayerRemoving handler after three Hollow starts, got " .. tostring(#PLAYERS.PlayerRemoving.handlers))
want(#TELEPORT.TeleportInitFailed.handlers == 1, "one TeleportInitFailed handler after three Hollow starts, got " .. tostring(#TELEPORT.TeleportInitFailed.handlers))
want(#PLAYERS.PlayerAdded.handlers == 1, "one PlayerAdded arrival watcher after three Hollow starts, got " .. tostring(#PLAYERS.PlayerAdded.handlers))
print("PASS6 R1 HOLLOW OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass6Round1(unittest.TestCase):
    def setUp(self) -> None:
        self.src = DOORS.read_text(encoding="utf-8")

    def test_watchers_are_guarded_before_connect(self) -> None:
        for phrase in (
            "local watchersBound = false",
            "local arrivalBound = false",
            "if not watchersBound then",
            "if layout.arrival and not arrivalBound then",
            "watchersBound = true",
            "arrivalBound = true",
        ):
            self.assertIn(phrase, self.src, phrase)
        start = self.src[self.src.index("function Doors.start()"):]
        self.assertLess(start.index("if not watchersBound then"), start.index("TeleportInitFailed:Connect"))
        self.assertLess(start.index("if layout.arrival and not arrivalBound then"), start.index("Players.PlayerAdded:Connect"))
        self.assertEqual(1, self.src.count("TeleportInitFailed:Connect"))
        self.assertEqual(1, self.src.count("Players.PlayerRemoving:Connect"))
        self.assertEqual(1, self.src.count("Players.PlayerAdded:Connect"))

    def run_spec(self, spec: str, marker: str, place: int) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        shim = base.SHIM.replace("__SAVE_ENABLED__", "true").replace("__PLACE_ID__", str(place))
        source = base.SETUP.replace("__DOORS_SOURCE__", self.src) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "doors6.spec.luau"
            path.write_text(shim + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_wellmouth_repeated_starts_keep_server_watchers_once(self) -> None:
        self.run_spec(SPEC_WELL, "PASS6 R1 WELL OK", 102583151469622)

    def test_map_place_repeated_starts_keep_arrival_watcher_once(self) -> None:
        self.run_spec(SPEC_HOLLOW, "PASS6 R1 HOLLOW OK", 107283362385679)


if __name__ == "__main__":
    unittest.main()
