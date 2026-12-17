"""Save safety: a save writes only the named changed list, and src never shadows a place-only script.

These tests run with no Studio. They stub `push_one`, then check that `tools/deploy.py` and
`tools/beta_push.py` refuse an empty changed list, accept only exact names, and write exactly the
named files. They also read the place-only table in `docs/SAVE-SAFETY.md` and fail if
`projects/hidden-gems-beta/src` ever gains a file that would shadow one of Boofy's scripts.
"""

from __future__ import annotations

import io
import re
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "scripts"))

import beta_push  # noqa: E402
import beta_bridge  # noqa: E402
import deploy  # noqa: E402

DOC = ROOT / "docs" / "SAVE-SAFETY.md"
# b8d5b427 (Round 12 source sync) brought the live v781 FieldBag copy into
# src/starter/FieldBag.luau and mapped it in default.project.json; it is now a synced read-only
# script like HudLayout and Shop, not a place-only script.
PLACE_ONLY = {"HudNotices", "Outfitters", "Boot"}
READ_ONLY_SYNCED = {"HudLayout", "Shop", "FieldBag"}
READ_ONLY = PLACE_ONLY | READ_ONLY_SYNCED


class PushOnlyChangedTest(unittest.TestCase):
    def setUp(self) -> None:
        self.files = deploy.repo_files()

    def test_select_changed_requires_exact_existing_names(self) -> None:
        with self.assertRaises(deploy.DeployError):
            deploy.select_changed(self.files, [])
        with self.assertRaises(deploy.DeployError):
            deploy.select_changed(self.files, ["Shop"])  # a substring must never select Shop.luau
        with self.assertRaises(deploy.DeployError):
            deploy.select_changed(self.files, ["shared/NotAFile.luau"])
        chosen = deploy.select_changed(self.files, [
            "projects/hidden-gems-beta/src/shared/HudLayout.luau",
            "server/Shop.luau",
        ])
        self.assertEqual(
            {deploy.SRC / "shared" / "HudLayout.luau", deploy.SRC / "server" / "Shop.luau"},
            {path for path, _place in chosen},
        )
        self.assertEqual(2, len(chosen), "one changed name must select one file, never every file")
        by_name = deploy.select_changed(self.files, ["HudLayout.luau"])
        self.assertEqual(1, len(by_name))
        self.assertEqual("ReplicatedStorage.Shared.HudLayout", by_name[0][1])

    def test_deploy_push_refuses_empty_and_writes_only_named_files(self) -> None:
        calls: list[tuple[str, str]] = []

        def fake_push(place_path: str, source: str, datamodel: str = "Edit") -> str:
            calls.append((place_path, source))
            return "OK"

        with mock.patch.object(deploy, "push_one", side_effect=fake_push), \
                mock.patch.object(deploy, "assert_cloud_place", return_value=True):
            out = io.StringIO()
            with redirect_stdout(out):
                code = deploy.push([])
            self.assertEqual(2, code)
            self.assertEqual([], calls, "an empty changed list must make zero writes")
            self.assertIn("refused", out.getvalue())

            with redirect_stdout(io.StringIO()):
                code = deploy.push(["shared/HudLayout.luau", "projects/hidden-gems-beta/src/server/Shop.luau"])
            self.assertEqual(0, code)
            self.assertEqual(2, len(calls), "only the two named files may be written")
            self.assertEqual(
                ["ReplicatedStorage.Shared.HudLayout", "ServerScriptService.BetaServer.Shop"],
                [place for place, _source in calls],
            )
            self.assertEqual((deploy.SRC / "shared" / "HudLayout.luau").read_text(encoding="utf-8"),
                             calls[0][1])

            before = len(calls)
            with redirect_stdout(io.StringIO()):
                code = deploy.push(["Shop"])
            self.assertEqual(2, code)
            self.assertEqual(before, len(calls), "an unknown substring must not write anything")

    def test_beta_push_refuses_empty_and_writes_only_named_files(self) -> None:
        calls: list[tuple[str, str]] = []

        def fake_push(place_path: str, source: str, datamodel: str = "Edit") -> str:
            calls.append((place_path, source))
            return "OK"

        with mock.patch.object(beta_push, "push_one", side_effect=fake_push), \
                mock.patch.object(deploy, "assert_cloud_place", return_value=True):
            with mock.patch.object(sys, "argv", ["beta_push.py"]):
                with redirect_stdout(io.StringIO()):
                    code = beta_push.main()
            self.assertEqual(2, code)
            self.assertEqual([], calls, "no names must mean no writes from beta_push")

            with mock.patch.object(sys, "argv", [
                "beta_push.py",
                "projects/hidden-gems-beta/src/shared/PickaxeClip.luau",
                "shared/HudLayout.luau",
            ]):
                with redirect_stdout(io.StringIO()):
                    code = beta_push.main()
            self.assertEqual(0, code)
            self.assertEqual(
                ["ReplicatedStorage.Shared.PickaxeClip", "ReplicatedStorage.Shared.HudLayout"],
                [place for place, _source in calls],
            )
            self.assertEqual(2, len(calls), "beta_push must write only the two named files")

        with mock.patch.object(deploy, "assert_cloud_place", return_value=False), \
                mock.patch.object(beta_push, "push_one") as write:
            with mock.patch.object(sys, "argv", ["beta_push.py", "shared/Config.luau"]):
                with redirect_stdout(io.StringIO()):
                    code = beta_push.main()
            self.assertEqual(2, code)
            write.assert_not_called()


class CloudPlaceGuardTest(unittest.TestCase):
    def test_live_ids_write(self) -> None:
        writes: list[str] = []

        def fake_luau(code: str, datamodel: str = "Edit", timeout: float = 180.0) -> str:
            writes.append(code)
            return "OK ReplicatedStorage.Shared.Config 1 lines"

        with mock.patch.object(deploy, "place_identity",
                               return_value=(deploy.EXPECTED_PLACE_ID, deploy.EXPECTED_GAME_ID, "BETA")), \
                mock.patch.object(deploy, "ensure_edit", return_value="Edit"), \
                mock.patch.object(deploy, "luau", side_effect=fake_luau):
            answer = deploy.push_one("ReplicatedStorage.Shared.Config", "return {}")
        self.assertTrue(answer.startswith("OK"))
        self.assertEqual(1, len(writes), "the live ids must allow exactly one write")

    def test_place_id_zero_refuses_and_writes_nothing(self) -> None:
        with mock.patch.object(deploy, "place_identity", return_value=("0", "0", "place")), \
                mock.patch.object(deploy, "luau") as write:
            answer = deploy.push_one("ReplicatedStorage.Shared.Config", "return {}")
        self.assertTrue(answer.startswith("REFUSED"))
        write.assert_not_called()

    def test_wrong_non_zero_place_id_refuses_and_writes_nothing(self) -> None:
        with mock.patch.object(deploy, "place_identity",
                               return_value=("123456789", deploy.EXPECTED_GAME_ID, "other")), \
                mock.patch.object(deploy, "luau") as write:
            answer = deploy.push_one("ReplicatedStorage.Shared.Config", "return {}")
        self.assertTrue(answer.startswith("REFUSED"))
        write.assert_not_called()

    def test_push_refuses_before_any_file_is_selected(self) -> None:
        with mock.patch.object(deploy, "assert_cloud_place", return_value=False), \
                mock.patch.object(deploy, "push_one") as write:
            code = deploy.push(["shared/Config.luau"])
        self.assertEqual(2, code)
        write.assert_not_called()


class BridgeCloudPlaceGuardTest(unittest.TestCase):
    def setUp(self) -> None:
        beta_bridge.reset_identity()
        self.addCleanup(beta_bridge.reset_identity)

    def test_live_ids_allow_edit_write_and_cache_identity_per_studio(self) -> None:
        seen: list[tuple[str, str]] = []

        def fake_raw(url_: str, token_: str, timeout_: float, tool: str, **args) -> dict:
            code = str(args.get("code") or "")
            kind = "identity" if "game.PlaceId" in code else "write"
            seen.append((str(args.get("studio_id") or ""), kind))
            if kind == "identity":
                return {"content": [{"type": "text",
                        "text": "102583151469622|10783977372|BETA"}]}
            return {"content": [{"type": "text", "text": "ok"}]}

        with mock.patch.object(beta_bridge, "raw_call", side_effect=fake_raw), \
                mock.patch.object(beta_bridge, "url", return_value="http://x"), \
                mock.patch.object(beta_bridge, "token", return_value="t"):
            result = beta_bridge.call("execute_luau", code="return 1", datamodel_type="Edit",
                                      studio_id="sid-a")
            beta_bridge.call("execute_luau", code="return 2", datamodel_type="Edit", studio_id="sid-a")
            beta_bridge.call("execute_luau", code="return 3", datamodel_type="Edit", studio_id="sid-b")
        self.assertEqual("ok", beta_bridge.result_text(result))
        self.assertEqual([
            ("sid-a", "identity"), ("sid-a", "write"), ("sid-a", "write"),
            ("sid-b", "identity"), ("sid-b", "write"),
        ], seen, "one identity read per Studio window; the cache is used")

    def test_place_id_zero_refuses_edit_write(self) -> None:
        out = io.StringIO()
        with mock.patch.object(beta_bridge, "_identity", return_value=("0", "0", "place")), \
                mock.patch.object(beta_bridge, "raw_call") as raw, \
                mock.patch.object(beta_bridge, "url", return_value="http://x"), \
                mock.patch.object(beta_bridge, "token", return_value="t"), \
                redirect_stdout(out):
            with self.assertRaises(beta_bridge.CloudPlaceRefused):
                beta_bridge.call("execute_luau", code="return 1", datamodel_type="Edit")
        raw.assert_not_called()
        self.assertIn("StudioId=", out.getvalue())
        self.assertIn("PlaceId=0", out.getvalue())

    def test_place_id_zero_refuses_save(self) -> None:
        with mock.patch.object(beta_bridge, "_identity", return_value=("0", "0", "place")), \
                mock.patch.object(beta_bridge, "raw_call") as raw, \
                mock.patch.object(beta_bridge, "url", return_value="http://x"), \
                mock.patch.object(beta_bridge, "token", return_value="t"), \
                redirect_stdout(io.StringIO()):
            with self.assertRaises(beta_bridge.CloudPlaceRefused):
                beta_bridge.call("save_place", timeout=300)
        raw.assert_not_called()

    def test_reads_do_not_call_the_guard(self) -> None:
        with mock.patch.object(beta_bridge, "_identity",
                               side_effect=AssertionError("a read called the guard")), \
                mock.patch.object(beta_bridge, "raw_call",
                                  return_value={"content": [{"type": "text", "text": "ok"}]}) as raw, \
                mock.patch.object(beta_bridge, "url", return_value="http://x"), \
                mock.patch.object(beta_bridge, "token", return_value="t"):
            for tool in ("get_studio_state", "script_search", "list_place", "screen_capture",
                         "get_version_history"):
                self.assertEqual("ok", beta_bridge.text(tool))
        self.assertEqual(5, raw.call_count)


class PlaceOnlyGuardTest(unittest.TestCase):
    def test_doc_lists_the_known_place_only_scripts(self) -> None:
        text = DOC.read_text(encoding="utf-8")
        listed = set(re.findall(r"^\|\s*`([A-Za-z0-9_]+)`\s*\|\s*Boofy\s*\|", text, re.M))
        self.assertEqual(READ_ONLY, listed, "the read-only tables must name every known Boofy script")

    def test_no_src_file_shadows_a_place_only_script(self) -> None:
        text = DOC.read_text(encoding="utf-8")
        listed = set(re.findall(r"^\|\s*`([A-Za-z0-9_]+)`\s*\|\s*Boofy\s*\|", text, re.M))
        self.assertTrue(PLACE_ONLY <= listed, "place-only table is missing a known script")
        self.assertTrue(READ_ONLY_SYNCED <= listed, "read-only list is missing a synced script")
        src_names = {path.stem: path.relative_to(ROOT).as_posix() for path in deploy.SRC.rglob("*.luau")}
        shadowing = sorted(src_names[name] for name in PLACE_ONLY if name in src_names)
        self.assertEqual([], shadowing,
                         "src gains a file that would shadow Boofy's place-only script(s): %s"
                         % ", ".join(shadowing))

    def test_doc_names_the_backup_and_keep_five_rule(self) -> None:
        text = DOC.read_text(encoding="utf-8")
        for phrase in ("captures/save-safety/", "gitignored", "last five", "scripts/place_scripts.py extract",
                       "place_snapshot.py", "Window > Version History", "Open Local Copy"):
            self.assertIn(phrase, text, "docs/SAVE-SAFETY.md is missing: %s" % phrase)


if __name__ == "__main__":
    unittest.main()
