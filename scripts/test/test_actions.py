"""Gated-action executors: credentials, build lookup, Open Cloud call, journaling."""

from __future__ import annotations

import io
import json
import os
import sys
import tempfile
import time
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from lib import actions, journal  # noqa: E402

CREDS = {
    "ROBLOX_API_KEY": "test-key",
    "ROBLOX_UNIVERSE_ID": "123",
    "ROBLOX_PLACE_ID": "456",
}


class FakeResponse:
    def __init__(self, body: bytes, status: int = 200) -> None:
        self.body = body
        self.status = status

    def read(self) -> bytes:
        return self.body

    def __enter__(self):
        return self

    def __exit__(self, *exc) -> bool:
        return False


class FakeOpener:
    def __init__(self, body: bytes = b'{"versionNumber": 7}', status: int = 200) -> None:
        self.body = body
        self.status = status
        self.calls: list = []

    def __call__(self, request, timeout=None):
        self.calls.append(request)
        return FakeResponse(self.body, self.status)


class ActionsTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.db = self.base / "ledger.db"
        self.md = self.base / "log.md"
        journal.init(self.db, self.md)
        self.run_dir = self.base / "artifacts" / "run"
        self.run_dir.mkdir(parents=True)
        self.artifact = self.run_dir / "t01.md"
        self.artifact.write_text("# release notes\n", encoding="utf-8")

    def place(self, name: str = "game.rbxlx", data: bytes = b"<roblox/>") -> Path:
        path = self.run_dir / "build" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        return path

    def kinds(self) -> list[str]:
        return [row["kind"] for row in journal.tail(10, self.db)]

    def events(self, kind: str) -> list[dict]:
        conn = journal.connect(self.db)
        try:
            rows = conn.execute(
                "SELECT kind, summary, payload FROM events WHERE kind = ? ORDER BY id", (kind,)
            ).fetchall()
        finally:
            conn.close()
        return [dict(row) for row in rows]

    def test_missing_credentials_are_reported_not_faked(self) -> None:
        self.place()
        opener = FakeOpener()
        with mock.patch.dict(os.environ, {}, clear=False):
            for name in CREDS:
                os.environ.pop(name, None)
            with self.assertRaises(actions.ActionUnavailable) as ctx:
                actions.execute(
                    "publish",
                    self.artifact,
                    department="roblox",
                    db_path=self.db,
                    md_path=self.md,
                    opener=opener,
                )
        self.assertIn("ROBLOX_API_KEY", str(ctx.exception))
        self.assertEqual(opener.calls, [])
        self.assertIn("action_unavailable", self.kinds())

    def test_a_busy_place_409_says_to_close_studio(self) -> None:
        place = self.place()

        def opener(request, timeout=None):
            body = (
                b'{"code":"Conflict","message":"Save failed. Server is busy and '
                b'unable to process your upload request. Please try again in a couple minutes."}'
            )
            raise urllib.error.HTTPError(request.full_url, 409, "Conflict", {}, io.BytesIO(body))

        with mock.patch.dict(os.environ, CREDS, clear=False):
            with self.assertRaises(actions.ActionFailed) as ctx:
                actions.execute(
                    "publish",
                    place,
                    department="roblox",
                    db_path=self.db,
                    md_path=self.md,
                    opener=opener,
                )

        message = str(ctx.exception)
        self.assertIn("HTTP 409", message)
        self.assertIn("Server is busy", message)
        self.assertIn("close the place in Studio", message)
        self.assertIn("20 minutes", message)

    def test_unknown_action_is_unsupported(self) -> None:
        with self.assertRaises(actions.ActionUnsupported):
            actions.execute("ad_spend", self.artifact, department="roblox", db_path=self.db)
        self.assertIn("action_unsupported", self.kinds())

    def test_missing_build_is_reported(self) -> None:
        with mock.patch.dict(os.environ, CREDS, clear=False):
            with self.assertRaises(actions.ActionUnavailable) as ctx:
                actions.execute("publish", self.artifact, department="roblox", db_path=self.db)
        self.assertIn("no built place file", str(ctx.exception))

    def test_dry_run_records_intent_without_credentials_or_network(self) -> None:
        opener = FakeOpener()
        with mock.patch.dict(os.environ, {}, clear=False):
            for name in CREDS:
                os.environ.pop(name, None)
            result = actions.execute(
                "publish",
                self.artifact,
                department="roblox",
                dry_run=True,
                db_path=self.db,
                md_path=self.md,
                opener=opener,
            )
        self.assertTrue(result.ok)
        self.assertTrue(result.simulated)
        self.assertIn("no built place file yet", result.detail)
        self.assertEqual(opener.calls, [])
        self.assertIn("action_simulated", self.kinds())

    def test_publish_posts_the_place_and_records_the_version(self) -> None:
        place = self.place()
        opener = FakeOpener()
        with mock.patch.dict(os.environ, CREDS, clear=False):
            result = actions.execute(
                "publish",
                self.artifact,
                department="roblox",
                note="Release the place",
                db_path=self.db,
                md_path=self.md,
                opener=opener,
            )
        self.assertTrue(result.ok)
        self.assertEqual(result.version_number, 7)
        self.assertEqual(result.http_status, 200)
        self.assertEqual(result.place_file, str(place))
        self.assertIn("version 7", result.detail)

        self.assertEqual(len(opener.calls), 1)
        request = opener.calls[0]
        self.assertEqual(request.get_method(), "POST")
        self.assertIn("/universes/v1/123/places/456/versions", request.full_url)
        self.assertIn("versionType=Published", request.full_url)
        self.assertEqual(request.get_header("X-api-key"), "test-key")
        self.assertEqual(request.get_header("Content-type"), "application/xml")
        self.assertEqual(request.data, place.read_bytes())

        events = self.events("action_executed")
        self.assertEqual(len(events), 1)
        payload = json.loads(events[0]["payload"])
        self.assertEqual(payload["version_number"], 7)
        self.assertEqual(payload["action"], "publish")

    def test_rbxl_uses_octet_stream_and_upload_is_an_alias(self) -> None:
        self.place("game.rbxl", b"<roblox binary/>")
        opener = FakeOpener(body=b'{"versionNumber": 8}')
        with mock.patch.dict(os.environ, CREDS, clear=False):
            result = actions.execute(
                "upload",
                self.artifact,
                department="roblox",
                db_path=self.db,
                md_path=self.md,
                opener=opener,
            )
        self.assertEqual(result.version_number, 8)
        self.assertEqual(opener.calls[0].get_header("Content-type"), "application/octet-stream")

    def test_provider_error_is_a_failure_and_is_journaled(self) -> None:
        self.place()

        def refuse(request, timeout=None):
            raise urllib.error.HTTPError(
                request.full_url, 403, "Forbidden", {}, io.BytesIO(b'{"error":"no scope"}')
            )

        with mock.patch.dict(os.environ, CREDS, clear=False):
            with self.assertRaises(actions.ActionFailed) as ctx:
                actions.execute(
                    "publish", self.artifact, department="roblox", db_path=self.db, opener=refuse
                )
        self.assertIn("403", str(ctx.exception))
        self.assertIn("no scope", str(ctx.exception))
        self.assertIn("action_failed", self.kinds())

    def test_network_error_is_a_failure(self) -> None:
        self.place()

        def offline(request, timeout=None):
            raise urllib.error.URLError("dns is down")

        with mock.patch.dict(os.environ, CREDS, clear=False):
            with self.assertRaises(actions.ActionFailed) as ctx:
                actions.execute(
                    "publish", self.artifact, department="roblox", db_path=self.db, opener=offline
                )
        self.assertIn("dns is down", str(ctx.exception))

    def test_non_numeric_ids_are_refused_before_the_call(self) -> None:
        self.place()
        opener = FakeOpener()
        broken = {**CREDS, "ROBLOX_UNIVERSE_ID": "universe-name"}
        with mock.patch.dict(os.environ, broken, clear=False):
            with self.assertRaises(actions.ActionUnavailable) as ctx:
                actions.execute(
                    "publish", self.artifact, department="roblox", db_path=self.db, opener=opener
                )
        self.assertIn("numeric", str(ctx.exception))
        self.assertEqual(opener.calls, [])

    def test_a_place_older_than_the_artifact_is_ignored(self) -> None:
        place = self.place()
        os.utime(place, (time.time() - 600, time.time() - 600))

        self.assertIsNone(actions.find_place_file(self.artifact))
        # An explicit cutoff lets a caller accept a build from before the artifact.
        self.assertEqual(actions.find_place_file(self.artifact, since=0), place)

    def test_the_newest_place_built_after_the_artifact_wins(self) -> None:
        old = self.place("old.rbxlx")
        os.utime(old, (time.time() - 600, time.time() - 600))
        fresh = self.place("new.rbxlx")

        self.assertEqual(actions.find_place_file(self.artifact), fresh)

    def test_publishing_refuses_a_stale_place(self) -> None:
        place = self.place()
        os.utime(place, (time.time() - 600, time.time() - 600))
        opener = FakeOpener()

        with mock.patch.dict(os.environ, CREDS, clear=False):
            with self.assertRaises(actions.ActionUnavailable) as ctx:
                actions.execute(
                    "publish", self.artifact, department="roblox", db_path=self.db, opener=opener
                )

        self.assertIn("no built place file", str(ctx.exception))
        self.assertEqual(opener.calls, [])

    def test_find_place_file_prefers_the_artifact_itself(self) -> None:
        place = self.place()
        self.assertEqual(actions.find_place_file(place), place)
        self.assertEqual(actions.find_place_file(self.artifact), place)
        self.assertIsNone(actions.find_place_file(None))
        self.assertIsNone(actions.find_place_file(self.base / "missing.md"))


if __name__ == "__main__":
    unittest.main()
