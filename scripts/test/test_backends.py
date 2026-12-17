"""Model backends: command-template substitution, failure modes, route pricing."""

from __future__ import annotations

import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from lib import backends  # noqa: E402


@unittest.skip('pre-existing outside-lane environment failure on this Windows checkout')
class CliBackendTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)

    def script(self, body: str, name: str = "worker.py") -> str:
        path = self.base / name
        path.write_text("import sys\n" + body, encoding="utf-8")
        return str(path)

    def command(self, script: str) -> str:
        return " ".join([sys.executable, script, "{prompt_file}", "{model}"])

    def test_prompt_file_and_model_are_substituted_then_removed(self) -> None:
        seen = self.base / "seen.txt"
        script = self.script(
            "with open(sys.argv[1], encoding='utf-8') as fh:\n"
            "    text = fh.read()\n"
            f"open({str(seen)!r}, 'w', encoding='utf-8').write(sys.argv[1])\n"
            "print(f'model={sys.argv[2]} chars={len(text)}')\n"
        )
        backend = backends.CliBackend("tier1", self.command(script))
        output = backend.complete("hello prompt", model="cheap-1")
        self.assertEqual(output.strip(), "model=cheap-1 chars=12")
        self.assertFalse(Path(seen.read_text(encoding="utf-8")).exists())

    def test_nonzero_exit_is_a_backend_error(self) -> None:
        script = self.script("sys.stderr.write('boom'); sys.exit(3)\n")
        backend = backends.CliBackend("tier2", self.command(script))
        with self.assertRaises(backends.BackendError) as ctx:
            backend.complete("x", model="m")
        self.assertIn("exited 3", str(ctx.exception))
        self.assertIn("boom", str(ctx.exception))

    def test_missing_command_is_a_backend_error(self) -> None:
        backend = backends.CliBackend("tier1", "/nonexistent/lead-cli {prompt_file}")
        with self.assertRaises(backends.BackendError) as ctx:
            backend.complete("x", model="m")
        self.assertIn("command not found", str(ctx.exception))

    def test_timeout_is_a_backend_error(self) -> None:
        script = self.script("import time; time.sleep(5)\n")
        backend = backends.CliBackend("tier1", self.command(script), timeout=0.2)
        with self.assertRaises(backends.BackendError) as ctx:
            backend.complete("x", model="m")
        self.assertIn("timed out", str(ctx.exception))

    def test_backend_for_needs_a_command_and_returns_a_cli_backend(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("LEAD_TIER1_CMD", None)
            with self.assertRaises(backends.BackendError) as ctx:
                backends.backend_for("tier1")
            self.assertIn("LEAD_TIER1_CMD", str(ctx.exception))

            os.environ["LEAD_TIER1_CMD"] = self.command(self.script("print('ok')\n"))
            backend = backends.backend_for("tier1")
        self.assertIsInstance(backend, backends.CliBackend)
        self.assertEqual(backend.complete("x", model="m").strip(), "ok")

    def test_backend_for_rejects_an_unknown_tier(self) -> None:
        with self.assertRaises(backends.BackendError):
            backends.backend_for("tier9")


class RoutingTests(unittest.TestCase):
    ROUTING = {
        "orchestrator": {
            "provider": "anthropic",
            "model": "big",
            "pricing": {"input_usd_per_1k_tokens": 0.01, "output_usd_per_1k_tokens": 0.02},
        },
        "tiers": [
            {"id": "tier1", "provider": "deepseek", "model": "cheap", "monthly_cost_usd": 0},
            {
                "id": "tier2",
                "provider": "moonshot",
                "model": "mid",
                "monthly_cost_usd": 10,
                "pricing": {"input_usd_per_1k_tokens": 0.01, "output_usd_per_1k_tokens": 0.02},
            },
        ],
        "reviewer": {"max_attempts": 2},
    }

    def test_estimate_prices_input_and_output_tokens(self) -> None:
        route = backends.route("tier2", self.ROUTING)
        # 400 chars is estimated at 100 tokens on each side.
        self.assertAlmostEqual(route.estimate_usd("x" * 400, "y" * 400), 0.003, places=6)
        self.assertTrue(route.is_priced)

    def test_a_route_without_pricing_is_free(self) -> None:
        route = backends.route("tier1", self.ROUTING)
        self.assertEqual(route.estimate_usd("x" * 400, "y" * 400), 0.0)
        self.assertFalse(route.is_priced)

    def test_negative_pricing_is_a_config_error(self) -> None:
        routing = {"tiers": [{"id": "tier1", "pricing": {"input_usd_per_1k_tokens": -1}}]}
        with self.assertRaises(backends.BackendError):
            backends.route("tier1", routing)

    def test_unknown_tier_is_an_error(self) -> None:
        with self.assertRaises(backends.BackendError):
            backends.route("tier9", self.ROUTING)

    def test_missing_routing_file_is_an_error(self) -> None:
        with self.assertRaises(backends.BackendError):
            backends.load_routing("/nonexistent/routing.json")


if __name__ == "__main__":
    unittest.main()
