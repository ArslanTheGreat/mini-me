"""The auto-pull watcher's mapping, skip list and changed-file logic, with no network."""

from __future__ import annotations

import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "playtest"))

import auto_pull  # noqa: E402
import deploy  # noqa: E402

READ_ONLY = (
    "HudLayout",
    "HudButtons",
    "HudClient",
    "VillageSnipeHud",
    "Shop",
    "Outfitters",
    "FieldBag",
    "HudNotices",
    "BagClient",
    "Config",
    "Guidance",
)


class MappingTest(unittest.TestCase):
    def test_each_folder_maps_to_its_deploy_place_folder(self) -> None:
        rows = {
            "projects/hidden-gems-beta/src/shared/PickaxeClip.luau": "ReplicatedStorage.Shared.PickaxeClip",
            "projects/hidden-gems-beta/src/server/PhysicalMining.luau": "ServerScriptService.BetaServer.PhysicalMining",
            "projects/hidden-gems-beta/src/client/SprintWind.luau": "StarterPlayer.StarterPlayerScripts.BetaClient.SprintWind",
        }
        for repo_path, expected in rows.items():
            with self.subTest(repo_path=repo_path):
                self.assertEqual(expected, auto_pull.place_path_for(repo_path))
        self.assertEqual(dict(deploy.FOLDERS), {
            "shared": "ReplicatedStorage.Shared",
            "server": "ServerScriptService.BetaServer",
            "client": "StarterPlayer.StarterPlayerScripts.BetaClient",
        })

    def test_nested_paths_and_non_luau_and_unknown_folders_are_refused(self) -> None:
        self.assertEqual(
            "ReplicatedStorage.Shared.Sub.Girl",
            auto_pull.place_path_for("projects/hidden-gems-beta/src/shared/Sub/Girl.luau"),
        )
        self.assertIsNone(auto_pull.place_path_for("projects/hidden-gems-beta/src/shared/README.md"))
        self.assertIsNone(auto_pull.place_path_for("projects/hidden-gems-beta/src/other/Thing.luau"))
        self.assertEqual(
            "StarterPlayer.StarterPlayerScripts.BetaClient.SprintBar",
            auto_pull.place_path_for("src\\client\\SprintBar.luau"),
        )


class SkipListTest(unittest.TestCase):
    def test_the_read_only_list_is_exact(self) -> None:
        self.assertEqual(READ_ONLY, auto_pull.READ_ONLY)
        for name in READ_ONLY:
            with self.subTest(name=name):
                self.assertTrue(auto_pull.is_read_only(f"projects/hidden-gems-beta/src/client/{name}.luau"))
                self.assertTrue(auto_pull.is_read_only(f"server/{name}.luau"))
        self.assertFalse(auto_pull.is_read_only("projects/hidden-gems-beta/src/client/SprintWind.luau"))
        self.assertFalse(auto_pull.is_read_only("projects/hidden-gems-beta/src/client/FootDust.luau"))

    def test_read_only_files_are_skipped_even_when_changed(self) -> None:
        entries = [
            ("projects/hidden-gems-beta/src/client/HudLayout.luau", "StarterPlayer.StarterPlayerScripts.BetaClient.HudLayout", "new"),
            ("projects/hidden-gems-beta/src/client/SprintWind.luau", "StarterPlayer.StarterPlayerScripts.BetaClient.SprintWind", "wind"),
        ]
        sources = {
            "StarterPlayer.StarterPlayerScripts.BetaClient.HudLayout": "old",
            "StarterPlayer.StarterPlayerScripts.BetaClient.SprintWind": None,
        }
        to_push, skipped = auto_pull.changed_files(entries, sources)
        self.assertEqual([entries[1]], to_push)
        self.assertEqual([(entries[0][0], entries[0][1])], skipped)

    def test_missing_leaf_is_created_before_the_source_is_pushed(self) -> None:
        code = auto_pull.ensure_leaf_code("StarterPlayer.StarterPlayerScripts.BetaClient.SprintBar", "return {}")
        self.assertIn('Instance.new("LocalScript")', code)
        self.assertIn('s.Name = "SprintBar"', code)
        self.assertIn("s.Parent = n2", code)
        module = auto_pull.ensure_leaf_code(
            "StarterPlayer.StarterPlayerScripts.BetaClient.SprintStamina", "local Stamina = {}\nreturn Stamina\n"
        )
        self.assertIn('Instance.new("ModuleScript")', module)
        self.assertIn('s.Name = "SprintStamina"', module)


class ChangedFileTest(unittest.TestCase):
    def test_same_hash_with_trailing_newline_is_not_pushed(self) -> None:
        entries = [("projects/hidden-gems-beta/src/shared/A.luau", "ReplicatedStorage.Shared.A", "local a = 1\n")]
        sources = {"ReplicatedStorage.Shared.A": "local a = 1"}
        to_push, skipped = auto_pull.changed_files(entries, sources)
        self.assertEqual([], to_push)
        self.assertEqual([], skipped)

    def test_different_hash_and_missing_place_script_are_pushed(self) -> None:
        entries = [
            ("projects/hidden-gems-beta/src/shared/A.luau", "ReplicatedStorage.Shared.A", "local a = 2\n"),
            ("projects/hidden-gems-beta/src/server/B.luau", "ServerScriptService.BetaServer.B", "return {}\n"),
            ("projects/hidden-gems-beta/src/client/C.luau", "StarterPlayer.StarterPlayerScripts.BetaClient.C", "same"),
        ]
        sources = {
            "ReplicatedStorage.Shared.A": "local a = 1",
            "ServerScriptService.BetaServer.B": None,
            "StarterPlayer.StarterPlayerScripts.BetaClient.C": "same\n",
        }
        to_push, _skipped = auto_pull.changed_files(entries, sources)
        self.assertEqual([entries[0], entries[1]], to_push)
        self.assertEqual(deploy.sha("local a = 1"), auto_pull._hash_text("local a = 1\n"))


class SyncTest(unittest.TestCase):
    class FakeBridge:
        def __init__(self) -> None:
            self.actions: list[tuple] = []
            self.version = 681
            self.source_map: dict[str, str | None] = {}

        def place_version(self) -> int:
            return self.version

        def sources(self, place_paths: list[str]) -> dict[str, str | None]:
            self.actions.append(("sources", list(place_paths)))
            return {path: self.source_map.get(path) for path in place_paths}

        def ensure_leaf(self, place_path: str, source: str) -> str:
            self.actions.append(("ensure", place_path))
            return f"CREATED {place_path}"

        def push(self, place_path: str, source: str) -> str:
            self.actions.append(("push", place_path))
            return f"OK {place_path} 1 lines"

    def test_stale_open_place_stops_before_any_read_or_push(self) -> None:
        bridge = self.FakeBridge()
        bridge.version = 674
        out = io.StringIO()
        puller = auto_pull.AutoPuller(root=ROOT, bridge=bridge, out=lambda line: print(line, file=out))
        puller.newest_version = 681
        self.assertEqual("stale", puller.sync("a" * 40))
        self.assertIn("older than newest known 681", out.getvalue())
        self.assertEqual([], bridge.actions)

    def test_sync_creates_missing_leaf_and_pushes_only_changed_non_read_only(self) -> None:
        bridge = self.FakeBridge()
        bridge.source_map = {
            "ReplicatedStorage.Shared.Same": "same\n",
            "StarterPlayer.StarterPlayerScripts.BetaClient.Changed": "old\n",
        }
        records = [
            ("projects/hidden-gems-beta/src/shared/Same.luau", "ReplicatedStorage.Shared.Same"),
            ("projects/hidden-gems-beta/src/client/Changed.luau", "StarterPlayer.StarterPlayerScripts.BetaClient.Changed"),
            ("projects/hidden-gems-beta/src/client/SprintBar.luau", "StarterPlayer.StarterPlayerScripts.BetaClient.SprintBar"),
            ("projects/hidden-gems-beta/src/client/HudLayout.luau", "StarterPlayer.StarterPlayerScripts.BetaClient.HudLayout"),
        ]
        sources = {
            "projects/hidden-gems-beta/src/shared/Same.luau": "same",
            "projects/hidden-gems-beta/src/client/Changed.luau": "new\n",
            "projects/hidden-gems-beta/src/client/SprintBar.luau": "return {}\n",
            "projects/hidden-gems-beta/src/client/HudLayout.luau": "hud\n",
        }
        out = io.StringIO()
        puller = auto_pull.AutoPuller(root=ROOT, bridge=bridge, out=lambda line: print(line, file=out))
        puller.newest_version = 681
        with mock.patch.object(auto_pull, "origin_files", return_value=records), \
                mock.patch.object(auto_pull, "origin_source", side_effect=lambda _root, path: sources[path]):
            self.assertEqual("ok", puller.sync("b" * 40))
        self.assertIn(("ensure", "StarterPlayer.StarterPlayerScripts.BetaClient.SprintBar"), bridge.actions)
        pushed = [place for action, place in bridge.actions if action == "push"]
        self.assertEqual([
            "StarterPlayer.StarterPlayerScripts.BetaClient.Changed",
            "StarterPlayer.StarterPlayerScripts.BetaClient.SprintBar",
        ], pushed)
        self.assertIn("read-only skipped: HudLayout", out.getvalue())
        self.assertNotIn("HudLayout ->", out.getvalue())
        self.assertEqual(2, out.getvalue().count("auto-pull: pushed"))


class LocalSetupTest(unittest.TestCase):
    def test_token_is_read_from_the_secrets_file_and_never_in_the_error(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "bridge-secrets.txt"
            path.write_text("ROBLOX_MCP_BRIDGE_URL=http://127.0.0.1:8787\nROBLOX_MCP_BRIDGE_TOKEN=secret-value\n", encoding="utf-8")
            self.assertEqual("secret-value", auto_pull.read_token(path))
            path.write_text("ROBLOX_MCP_BRIDGE_URL=http://127.0.0.1:8787\n", encoding="utf-8")
            with self.assertRaises(auto_pull.AutoPullError) as caught:
                auto_pull.read_token(path)
            self.assertNotIn("secret-value", str(caught.exception))

    def test_cli_has_once_and_maps_no_network(self) -> None:
        args = auto_pull.build_parser().parse_args(["--once"])
        self.assertTrue(args.once)
        self.assertEqual(20.0, auto_pull.POLL_SECONDS)
        self.assertEqual("http://127.0.0.1:8787", auto_pull.BRIDGE_URL)


if __name__ == "__main__":
    unittest.main()
