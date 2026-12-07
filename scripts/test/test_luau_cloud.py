"""Open Cloud Luau Execution: request shape, polling, logs, and honest failures."""

from __future__ import annotations

import io
import json
import os
import sys
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from lib import luau_cloud  # noqa: E402

CREDS = {
    "ROBLOX_API_KEY": "test-key",
    "ROBLOX_UNIVERSE_ID": "123",
    "ROBLOX_PLACE_ID": "456",
}
TASK_PATH = (
    "universes/123/places/456/versions/13/luau-execution-sessions/session-1/tasks/task-1"
)


class FakeResponse:
    def __init__(self, body: dict, status: int = 200) -> None:
        self.body = json.dumps(body).encode("utf-8")
        self.status = status

    def read(self) -> bytes:
        return self.body

    def __enter__(self):
        return self

    def __exit__(self, *exc) -> bool:
        return False


class ScriptedOpener:
    """Answer requests in order; each entry is a body or an HTTPError."""

    def __init__(self, responses: list) -> None:
        self.responses = list(responses)
        self.calls: list = []

    def __call__(self, request, timeout=None):
        self.calls.append(request)
        if not self.responses:
            raise AssertionError(f"unexpected request {request.get_method()} {request.full_url}")
        response = self.responses.pop(0)
        if isinstance(response, Exception):
            raise response
        return FakeResponse(response)


def http_error(url: str, code: int, body: dict) -> urllib.error.HTTPError:
    return urllib.error.HTTPError(
        url, code, "refused", {}, io.BytesIO(json.dumps(body).encode("utf-8"))
    )


class LuauCloudTests(unittest.TestCase):
    def run_script(self, opener, **kwargs):
        return luau_cloud.run(
            "return 'ok'",
            key="test-key",
            universe="123",
            place="456",
            opener=opener,
            sleep=lambda _: None,
            **kwargs,
        )

    def test_polls_a_task_to_completion_and_returns_results_and_logs(self) -> None:
        opener = ScriptedOpener(
            [
                {"path": TASK_PATH, "state": "QUEUED"},
                {"path": TASK_PATH, "state": "PROCESSING"},
                {
                    "path": TASK_PATH,
                    "state": "COMPLETE",
                    "output": {"results": [{"ok": True, "failures": []}]},
                },
                {"luauExecutionSessionTaskLogs": [{"messages": ["world=present", "spawns=1"]}]},
            ]
        )
        result = self.run_script(opener)

        self.assertTrue(result.ok)
        self.assertEqual(result.state, "COMPLETE")
        self.assertEqual(result.results, [{"ok": True, "failures": []}])
        self.assertEqual(result.logs, ["world=present", "spawns=1"])

        create = opener.calls[0]
        self.assertEqual(create.get_method(), "POST")
        self.assertIn("/universes/123/places/456/luau-execution-session-tasks", create.full_url)
        self.assertEqual(create.get_header("X-api-key"), "test-key")
        body = json.loads(create.data.decode("utf-8"))
        self.assertIn("return 'ok'", body["script"])
        self.assertEqual(body["timeout"], "180s")

        poll = opener.calls[1]
        self.assertEqual(poll.get_method(), "GET")
        self.assertIn(f"/cloud/v2/{TASK_PATH}", poll.full_url)
        logs = opener.calls[-1]
        self.assertIn(f"/cloud/v2/{TASK_PATH}/logs", logs.full_url)
        self.assertIn("view=FLAT", logs.full_url)

    def test_a_specific_version_uses_the_versioned_create_endpoint(self) -> None:
        opener = ScriptedOpener(
            [
                {
                    "path": TASK_PATH,
                    "state": "COMPLETE",
                    "output": {"results": [{"ok": True, "failures": []}]},
                },
                {"luauExecutionSessionTaskLogs": []},
            ]
        )
        result = self.run_script(opener, version="13")
        self.assertTrue(result.ok)
        self.assertIn("/versions/13/luau-execution-session-tasks", opener.calls[0].full_url)

    def test_a_completed_task_with_a_failed_assertion_is_not_a_pass(self) -> None:
        result = luau_cloud.LuauResult(
            state="COMPLETE",
            task={
                "output": {
                    "results": [
                        {"ok": False, "failures": ["HiddenGemsWorld after boot"]}
                    ]
                }
            },
        )
        self.assertFalse(result.ok)
        self.assertIs(result.asserted_ok, False)
        self.assertEqual(result.failures, ["HiddenGemsWorld after boot"])
        self.assertIn("assertion: FAILED", luau_cloud.describe(result))
        self.assertIn("HiddenGemsWorld after boot", result.failure_detail or "")

    def test_a_completed_task_with_a_passing_assertion_is_a_pass(self) -> None:
        result = luau_cloud.LuauResult(
            state="COMPLETE",
            task={"output": {"results": [{"ok": True, "failures": []}]}},
        )
        self.assertTrue(result.ok)
        self.assertIs(result.asserted_ok, True)
        self.assertIsNone(result.failure_detail)

    def test_a_completed_task_without_an_assertion_is_not_a_pass(self) -> None:
        for results in ([], [None], ["done"]):
            result = luau_cloud.LuauResult(
                state="COMPLETE", task={"output": {"results": results}}
            )
            self.assertFalse(result.ok)
            self.assertIsNone(result.asserted_ok)
            self.assertIn("no structured assertion", result.failure_detail or "")

    def test_ok_true_with_failures_is_not_a_pass(self) -> None:
        result = luau_cloud.LuauResult(
            state="COMPLETE",
            task={
                "output": {
                    "results": [{"ok": True, "failures": ["HiddenGemsWorld after boot"]}]
                }
            },
        )
        self.assertFalse(result.ok)
        self.assertIs(result.asserted_ok, False)
        self.assertIn("HiddenGemsWorld after boot", result.failure_detail or "")

    def test_a_failed_task_keeps_its_error_and_logs(self) -> None:
        opener = ScriptedOpener(
            [
                {"path": TASK_PATH, "state": "QUEUED"},
                {
                    "path": TASK_PATH,
                    "state": "FAILED",
                    "error": {"code": "SCRIPT_ERROR", "message": "attempt to index nil"},
                },
                {"luauExecutionSessionTaskLogs": [{"messages": ["starting"]}]},
            ]
        )
        result = self.run_script(opener)
        self.assertFalse(result.ok)
        self.assertEqual(result.state, "FAILED")
        self.assertIn("SCRIPT_ERROR", result.error or "")
        self.assertIn("attempt to index nil", result.error or "")
        self.assertEqual(result.logs, ["starting"])
        self.assertIn("state: FAILED", luau_cloud.describe(result))

    def test_a_403_names_the_missing_luau_scope(self) -> None:
        opener = ScriptedOpener(
            [http_error("https://apis.roblox.com", 403, {"errors": [{"message": "Scope not authorized."}]})]
        )
        with self.assertRaises(luau_cloud.LuauFailed) as ctx:
            self.run_script(opener)
        message = str(ctx.exception)
        self.assertIn("HTTP 403", message)
        self.assertIn("Scope not authorized", message)
        self.assertIn("luau-execution-session:write", message)
        self.assertIn("Access Permissions", message)

    def test_a_network_error_is_reported_as_a_failure(self) -> None:
        opener = ScriptedOpener([urllib.error.URLError("dns is down")])
        with self.assertRaises(luau_cloud.LuauFailed) as ctx:
            self.run_script(opener)
        self.assertIn("dns is down", str(ctx.exception))

    def test_missing_credentials_send_nothing(self) -> None:
        opener = ScriptedOpener([])
        with mock.patch.dict(os.environ, {}, clear=False):
            for name in CREDS:
                os.environ.pop(name, None)
            with self.assertRaises(luau_cloud.LuauUnavailable) as ctx:
                luau_cloud.run("return 1", opener=opener, sleep=lambda _: None)
        self.assertIn("ROBLOX_API_KEY", str(ctx.exception))
        self.assertEqual(opener.calls, [])

    def test_empty_script_is_refused_before_the_request(self) -> None:
        with self.assertRaises(luau_cloud.LuauUnavailable):
            luau_cloud.create_task(
                "   ", universe="123", place="456", key="test-key", opener=ScriptedOpener([])
            )

    def test_logs_follow_pagination(self) -> None:
        opener = ScriptedOpener(
            [
                {
                    "luauExecutionSessionTaskLogs": [{"messages": ["first"]}],
                    "nextPageToken": "page two",
                },
                {"luauExecutionSessionTaskLogs": [{"messages": ["second"]}]},
            ]
        )
        logs = luau_cloud.get_logs(TASK_PATH, key="test-key", opener=opener)
        self.assertEqual(logs, ["first", "second"])
        self.assertIn("pageToken=page%20two", opener.calls[1].full_url)

    def test_a_failed_task_keeps_a_logs_error_instead_of_hiding_it(self) -> None:
        opener = ScriptedOpener(
            [
                {"path": TASK_PATH, "state": "QUEUED"},
                {
                    "path": TASK_PATH,
                    "state": "FAILED",
                    "error": {"code": "SCRIPT_ERROR", "message": "boom"},
                },
                http_error("https://apis.roblox.com", 403, {"message": "no read scope"}),
            ]
        )
        result = self.run_script(opener)
        self.assertFalse(result.ok)
        self.assertIn("no read scope", result.logs_error or "")
        self.assertIn("logs unavailable", luau_cloud.describe(result))

    def test_an_unknown_task_state_times_out(self) -> None:
        opener = ScriptedOpener(
            [
                {"path": TASK_PATH, "state": "QUEUED"},
                {"path": TASK_PATH, "state": "PROCESSING"},
            ]
        )
        with mock.patch("lib.luau_cloud.time.monotonic", side_effect=[0.0, 10_000.0]):
            with self.assertRaises(luau_cloud.LuauFailed) as ctx:
                self.run_script(opener, timeout=0)
        self.assertIn("did not finish", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()
