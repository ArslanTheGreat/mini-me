"""The auto-pull watcher's mapping, skip list, zip source and quiet retries, with no network."""

from __future__ import annotations

import io
import json
import sys
import tempfile
import unittest
import zipfile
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


def make_zip(files: dict[str, str], root: str = "mini-me-main") -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        for path, text in files.items():
            name = f"{root}/{path}" if root else path
            archive.writestr(name, text)
    return buffer.getvalue()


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
        # b8d5b427 added src/starter/FieldBag.luau, mapped under StarterPlayer.StarterPlayerScripts.
        self.assertEqual(dict(deploy.FOLDERS), {
            "shared": "ReplicatedStorage.Shared",
            "server": "ServerScriptService.BetaServer",
            "client": "StarterPlayer.StarterPlayerScripts.BetaClient",
            "starter": "StarterPlayer.StarterPlayerScripts",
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
        archive = make_zip({
            "projects/hidden-gems-beta/src/shared/Same.luau": "same",
            "projects/hidden-gems-beta/src/client/Changed.luau": "new\n",
            "projects/hidden-gems-beta/src/client/SprintBar.luau": "return {}\n",
            "projects/hidden-gems-beta/src/client/HudLayout.luau": "hud\n",
        })
        out = io.StringIO()
        puller = auto_pull.AutoPuller(root=ROOT, bridge=bridge, out=lambda line: print(line, file=out))
        puller.newest_version = 681
        with mock.patch.object(auto_pull, "download_main_zip", return_value=archive):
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


class NoGitSourceTest(unittest.TestCase):
    def test_the_watcher_uses_no_git_or_subprocess(self) -> None:
        text = Path(auto_pull.__file__).read_text(encoding="utf-8")
        self.assertNotIn("import subprocess", text)
        self.assertNotIn("subprocess.", text)
        for name in ("git_fetch", "origin_rev", "origin_files", "origin_source"):
            self.assertFalse(hasattr(auto_pull, name), name)
        self.assertTrue(auto_pull.COMMITS_API.endswith("/repos/ArslanTheGreat/mini-me/commits/main"))
        self.assertTrue(auto_pull.ZIP_URL.endswith("/ArslanTheGreat/mini-me/zip/refs/heads/main"))

    def test_commit_id_comes_from_the_api_and_304_reuses_it(self) -> None:
        sha = "c" * 40
        body = json.dumps({"sha": sha}).encode("utf-8")
        with mock.patch.object(auto_pull, "http_get", return_value=auto_pull.HttpResult(200, body, '"etag-1"')) as get:
            self.assertEqual((sha, '"etag-1"'), auto_pull.fetch_latest_rev())
        self.assertEqual((auto_pull.COMMITS_API, 15.0, "", "application/vnd.github+json"), get.call_args.args)

        with mock.patch.object(auto_pull, "http_get", return_value=auto_pull.HttpResult(304, b"", '"etag-1"')) as get:
            self.assertEqual((sha, '"etag-1"'), auto_pull.fetch_latest_rev('"etag-1"', sha))
        self.assertEqual('"etag-1"', get.call_args.args[2])

        with mock.patch.object(auto_pull, "http_get", side_effect=OSError("offline")):
            self.assertEqual((None, '"etag-1"'), auto_pull.fetch_latest_rev('"etag-1"', sha))
        with mock.patch.object(auto_pull, "http_get", return_value=auto_pull.HttpResult(200, b"not json", "")):
            self.assertEqual((None, ""), auto_pull.fetch_latest_rev())

    def test_zip_parser_reads_only_mapped_luau_under_src(self) -> None:
        data = make_zip({
            "projects/hidden-gems-beta/src/shared/A.luau": "local a = 1\n",
            "projects/hidden-gems-beta/src/client/SprintBar.luau": "return {}\n",
            "projects/hidden-gems-beta/src/shared/Sub/Girl.luau": "return 'g'\n",
            "projects/hidden-gems-beta/src/shared/README.md": "doc\n",
            "projects/hidden-gems-beta/src/other/Nope.luau": "return 1\n",
            "projects/other/Thing.luau": "return 2\n",
        })
        self.assertEqual([
            ("projects/hidden-gems-beta/src/client/SprintBar.luau", "return {}\n"),
            ("projects/hidden-gems-beta/src/shared/A.luau", "local a = 1\n"),
            ("projects/hidden-gems-beta/src/shared/Sub/Girl.luau", "return 'g'\n"),
        ], auto_pull.parse_zip_sources(data))

    def test_zip_is_downloaded_once_per_commit_id(self) -> None:
        bridge = SyncTest.FakeBridge()
        out = io.StringIO()
        puller = auto_pull.AutoPuller(root=ROOT, bridge=bridge, out=lambda line: print(line, file=out))
        first = make_zip({"projects/hidden-gems-beta/src/shared/A.luau": "one\n"})
        second = make_zip({"projects/hidden-gems-beta/src/shared/A.luau": "two\n"})
        rev_one, rev_two = "a" * 40, "b" * 40
        with mock.patch.object(auto_pull, "download_main_zip", side_effect=[first, second]) as download:
            rows_one = puller.revision_files(rev_one)
            self.assertEqual(rows_one, puller.revision_files(rev_one))
            self.assertEqual(1, download.call_count)
            rows_two = puller.revision_files(rev_two)
            self.assertEqual(2, download.call_count)
        self.assertEqual([("projects/hidden-gems-beta/src/shared/A.luau", "one\n")], rows_one)
        self.assertEqual([("projects/hidden-gems-beta/src/shared/A.luau", "two\n")], rows_two)

    def test_zip_download_streams_chunks_into_a_temp_file(self) -> None:
        class FakeResponse:
            def __init__(self) -> None:
                self.chunks = [b"ab", b"cd", b""]

            def read(self, size: int = -1) -> bytes:
                return self.chunks.pop(0)

            def __enter__(self):
                return self

            def __exit__(self, *args) -> bool:
                return False

        with mock.patch.object(auto_pull.urllib.request, "urlopen", return_value=FakeResponse()):
            spool = auto_pull.download_main_zip()
        self.assertIsNotNone(spool)
        try:
            self.assertEqual(b"abcd", spool.read())
        finally:
            spool.close()

    def test_parse_zip_sources_accepts_a_temp_file(self) -> None:
        data = make_zip({"projects/hidden-gems-beta/src/shared/A.luau": "local a = 1\n"})
        with tempfile.TemporaryFile() as handle:
            handle.write(data)
            handle.seek(0)
            self.assertEqual([
                ("projects/hidden-gems-beta/src/shared/A.luau", "local a = 1\n"),
            ], auto_pull.parse_zip_sources(handle))

    def test_failed_zip_download_prints_one_quiet_line(self) -> None:
        bridge = SyncTest.FakeBridge()
        out = io.StringIO()
        puller = auto_pull.AutoPuller(root=ROOT, bridge=bridge, out=lambda line: print(line, file=out))
        puller.newest_version = 681
        with mock.patch.object(auto_pull, "download_main_zip", return_value=None):
            for _ in range(3):
                self.assertEqual("silent", puller.sync("d" * 40))
        self.assertEqual(1, out.getvalue().count("GitHub unreachable"))

    def test_github_unreachable_prints_one_line_until_state_changes(self) -> None:
        out = io.StringIO()
        puller = auto_pull.AutoPuller(root=ROOT, bridge=SyncTest.FakeBridge(), out=lambda line: print(line, file=out))
        with mock.patch.object(auto_pull, "fetch_latest_rev", return_value=(None, "")):
            for _ in range(5):
                self.assertIsNone(puller.fetch_rev())
        self.assertEqual(1, out.getvalue().count("GitHub unreachable"))
        with mock.patch.object(auto_pull, "fetch_latest_rev", return_value=("e" * 40, '"etag"')):
            self.assertEqual("e" * 40, puller.fetch_rev())
            self.assertEqual("e" * 40, puller.fetch_rev())
        self.assertEqual(1, out.getvalue().count("GitHub reachable again"))
        with mock.patch.object(auto_pull, "fetch_latest_rev", return_value=(None, "")):
            self.assertIsNone(puller.fetch_rev())
        self.assertEqual(2, out.getvalue().count("GitHub unreachable"))

    def test_run_does_not_spam_when_github_is_down(self) -> None:
        class StopLoop(Exception):
            pass

        out = io.StringIO()
        puller = auto_pull.AutoPuller(root=ROOT, bridge=SyncTest.FakeBridge(), out=lambda line: print(line, file=out))
        slept: list[float] = []

        def fake_sleep(seconds: float) -> None:
            slept.append(seconds)
            if len(slept) >= 3:
                raise StopLoop

        with mock.patch.object(auto_pull, "fetch_latest_rev", return_value=(None, "")):
            with self.assertRaises(StopLoop):
                auto_pull.run(puller, interval=20.0, sleep=fake_sleep)
        self.assertEqual([20.0, 20.0, 20.0], slept)
        self.assertEqual(1, out.getvalue().count("GitHub unreachable"))

    def test_bridge_silent_prints_one_line_and_never_the_token(self) -> None:
        class DeadBridge:
            def place_version(self) -> int:
                raise auto_pull.BridgeSilent("ROBLOX_MCP_BRIDGE_TOKEN=secret-value")

            def sources(self, place_paths):
                raise auto_pull.BridgeSilent("secret-value")

            def ensure_leaf(self, place_path, source):
                raise auto_pull.BridgeSilent("secret-value")

            def push(self, place_path, source):
                raise auto_pull.BridgeSilent("secret-value")

        out = io.StringIO()
        puller = auto_pull.AutoPuller(root=ROOT, bridge=DeadBridge(), out=lambda line: print(line, file=out))
        puller.newest_version = 681
        for _ in range(4):
            self.assertEqual("silent", puller.sync("f" * 40))
        self.assertEqual(1, out.getvalue().count("bridge silent"))
        self.assertNotIn("secret-value", out.getvalue())

        live = SyncTest.FakeBridge()
        live.version = 674
        puller.bridge = live
        self.assertEqual("stale", puller.sync("f" * 40))
        self.assertEqual("stale", puller.sync("f" * 40))
        self.assertEqual(1, out.getvalue().count("bridge answering again"))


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
        self.assertEqual(15.0, auto_pull.HTTP_TIMEOUT)
        self.assertIn("api.github.com", auto_pull.COMMITS_API)
        self.assertIn("codeload.github.com", auto_pull.ZIP_URL)


if __name__ == "__main__":
    unittest.main()
