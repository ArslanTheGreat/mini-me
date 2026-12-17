"""The deploy walker and its gate, with no Studio.

The bug this guards is a list that went stale: 19 files pushed while `src/` held 114. These tests read the folder and
check that nothing is left out, that each folder maps to its place folder, and that the hash gate can tell a place
that matches from a place that does not.
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import deploy  # noqa: E402


class WalkerTest(unittest.TestCase):
    def setUp(self) -> None:
        self.files = deploy.repo_files()

    def test_every_luau_file_under_src_is_found(self) -> None:
        on_disk = {p for p in deploy.SRC.rglob("*.luau")}
        self.assertEqual(len(on_disk), len(self.files), "the walker misses files or counts one twice")
        self.assertEqual(on_disk, {path for path, _place in self.files})
        self.assertGreaterEqual(len(self.files), 100, "the folder holds more than a hundred files")

    def test_each_folder_maps_to_its_place_folder(self) -> None:
        # b8d5b427 added src/starter/FieldBag.luau, mapped by default.project.json under
        # StarterPlayer.StarterPlayerScripts.FieldBag.
        prefixes = {"shared": "ReplicatedStorage.Shared.", "server": "ServerScriptService.BetaServer.",
                    "client": "StarterPlayer.StarterPlayerScripts.BetaClient.",
                    "starter": "StarterPlayer.StarterPlayerScripts."}
        for path, place in self.files:
            folder = path.relative_to(deploy.SRC).parts[0]
            with self.subTest(path=path.name):
                self.assertIn(folder, prefixes)
                self.assertTrue(place.startswith(prefixes[folder]), f"{place} is not under {prefixes[folder]}")
                stem = path.stem
                self.assertTrue(place.endswith("." + stem), f"{place} does not end in the file's name")

    def test_the_files_the_owner_named_are_all_walked(self) -> None:
        # the ones a partial deploy left behind: the card, the paint, the doors, the light, the air, the crowns
        for name in ("GirlCompanions", "Chibi", "WorldPaint", "ToyPalette", "RusticLook", "BibleSweep",
                     "TravelDoors", "TravelDoorsClient", "AreaLight", "ZoneLight", "UndergroundLight",
                     "DayCycle", "RusticShapes", "RusticForms", "CardArt", "CardArtIds", "Roster"):
            with self.subTest(name=name):
                self.assertTrue(any(path.stem == name for path, _place in self.files), f"{name}.luau is not walked")

    def test_no_hand_written_list_is_left_behind(self) -> None:
        text = (ROOT / "tools" / "beta_push.py").read_text(encoding="utf-8")
        self.assertNotIn("FILES = [", text, "beta_push still carries a list")
        self.assertIn("repo_files", text)


class GateTest(unittest.TestCase):
    def test_the_same_text_hashes_the_same_and_one_letter_different_does_not(self) -> None:
        source = "local x = 1\nreturn x\n"
        self.assertEqual(deploy.sha(source), deploy.sha(source))
        self.assertNotEqual(deploy.sha(source), deploy.sha("local x = 2\nreturn x\n"))

    def test_a_table_with_one_different_row_says_different(self) -> None:
        path = deploy.SRC / "shared" / "Chibi.luau"
        place = "ReplicatedStorage.Shared.Chibi"
        same = deploy.build_table([(path, place, "a" * 64, "a" * 64)])
        self.assertIn("| same |", same)
        other = deploy.build_table([(path, place, "a" * 64, "b" * 64)])
        self.assertIn("**different**", other)

    def test_a_long_string_closer_inside_the_file_does_not_end_the_source_early(self) -> None:
        for source in ("local a = 1", "local s = [[x]]", "local s = [==[x]] too"):
            with self.subTest(source=source):
                body, tail = deploy.long_string(source)
                # the closer chosen for this file must not appear inside the file, or the source would end early
                self.assertNotIn(tail, source)
                self.assertTrue(tail.startswith("]"))
                self.assertEqual(len(body), len(tail))

    def test_check_refuses_while_a_row_differs(self) -> None:
        text = (ROOT / "tools" / "deploy.py").read_text(encoding="utf-8")
        self.assertIn("return 0 if different == 0 else 1", text)
        self.assertIn("no script in the place for", text, "a missing script must be named, not invented")


if __name__ == "__main__":
    unittest.main()
