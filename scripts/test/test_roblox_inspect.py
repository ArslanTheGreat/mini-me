"""CLI contract for the published-place inspector: a failed assertion is a failed exit."""

from __future__ import annotations

import contextlib
import io
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import roblox_inspect  # noqa: E402
from lib import luau_cloud  # noqa: E402


class InspectCliTests(unittest.TestCase):
    def test_a_failed_boot_assertion_exits_nonzero(self) -> None:
        broken = luau_cloud.LuauResult(
            state="COMPLETE",
            task={
                "output": {
                    "results": [
                        {"ok": False, "failures": ["HiddenGemsWorld after boot"]}
                    ]
                }
            },
        )
        out = io.StringIO()
        with mock.patch.object(luau_cloud, "run", return_value=broken):
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
                code = roblox_inspect.main(["--json"])
        self.assertEqual(code, 1)
        self.assertIn("HiddenGemsWorld after boot", out.getvalue())
        self.assertIn('"ok": false', out.getvalue())

    def test_a_passing_boot_assertion_exits_zero(self) -> None:
        good = luau_cloud.LuauResult(
            state="COMPLETE",
            task={"output": {"results": [{"ok": True, "failures": []}]}},
            logs=["world_after_boot=present"],
        )
        out = io.StringIO()
        with mock.patch.object(luau_cloud, "run", return_value=good):
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
                code = roblox_inspect.main([])
        self.assertEqual(code, 0)
        self.assertIn("assertion: ok", out.getvalue())
        self.assertIn("world_after_boot=present", out.getvalue())

    def test_a_provider_error_exits_nonzero_without_a_traceback(self) -> None:
        out = io.StringIO()
        with mock.patch.object(
            luau_cloud, "run", side_effect=luau_cloud.LuauUnavailable("add the Luau scopes")
        ):
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
                code = roblox_inspect.main([])
        self.assertEqual(code, 1)
        self.assertIn("add the Luau scopes", out.getvalue())


if __name__ == "__main__":
    unittest.main()
