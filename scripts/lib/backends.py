"""Model backends for the Lead OS (plan §5 routing, §2 runtime).

Routine work is dispatched to the free/cheap tiers; only decomposition and synthesis use
the orchestrator. Provider CLIs differ, so no flags are guessed here: each tier's command
is an operator-supplied template in the environment.

    # `{prompt_file}` is a path, so the command has to read it: `claude -p` reads stdin.
    LEAD_ORCHESTRATOR_CMD=sh -c "cat {prompt_file} | claude -p --tools '' --model opus"
    LEAD_TIER1_CMD=sh -c "cat {prompt_file} | claude -p --tools '' --model sonnet"
    LEAD_TIER2_CMD=sh -c "cat {prompt_file} | claude -p --tools '' --model sonnet"

`{model}` and `{prompt_file}` are substituted; everything else is passed through. Putting
`{prompt_file}` straight on a CLI's argument line passes the *path*, not the prompt text.

Each route may carry a token price table (`pricing.input_usd_per_1k_tokens` /
`output_usd_per_1k_tokens`). The overnight runner multiplies the estimated token count of
what it sent and received by those rates and charges the result to the department's Shield
cap. Routes with no rates cost nothing, which is correct for flat-rate and local models.
"""

from __future__ import annotations

import json
import os
import shlex
import subprocess
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Protocol

ROOT = Path(__file__).resolve().parents[2]
ROUTING_PATH = ROOT / "config" / "routing_config.json"
ENV_KEYS = {
    "orchestrator": "LEAD_ORCHESTRATOR_CMD",
    "tier1": "LEAD_TIER1_CMD",
    "tier2": "LEAD_TIER2_CMD",
}


class BackendError(Exception):
    """A backend is unconfigured, missing, or returned a failure."""


@dataclass(frozen=True)
class Route:
    tier: str
    provider: str
    model: str
    monthly_cost_usd: float | None
    input_usd_per_1k_tokens: float = 0.0
    output_usd_per_1k_tokens: float = 0.0

    def estimate_usd(self, prompt: str, reply: str) -> float:
        """Estimated cost of one call, from a chars/4 token estimate."""
        usd = (
            estimate_tokens(prompt) * self.input_usd_per_1k_tokens / 1000
            + estimate_tokens(reply) * self.output_usd_per_1k_tokens / 1000
        )
        # Nine decimal places: rounding to cents would make cheap routes look free.
        return round(usd, 9)

    @property
    def is_priced(self) -> bool:
        return self.input_usd_per_1k_tokens > 0 or self.output_usd_per_1k_tokens > 0


def estimate_tokens(text: str) -> int:
    """Cheap token estimate. Prices are approximate, so the count is too."""
    return max(1, (len(text) + 3) // 4)


def _pricing(entry: dict) -> tuple[float, float]:
    pricing = entry.get("pricing") or {}
    if not isinstance(pricing, dict):
        raise BackendError("routing 'pricing' must be an object")
    try:
        rates = (
            float(pricing.get("input_usd_per_1k_tokens") or 0.0),
            float(pricing.get("output_usd_per_1k_tokens") or 0.0),
        )
    except (TypeError, ValueError) as exc:
        raise BackendError(f"routing pricing must be numbers: {exc}") from exc
    if any(rate < 0 for rate in rates):
        raise BackendError("routing pricing rates must be non-negative")
    return rates


def load_routing(path: str | Path | None = None) -> dict:
    try:
        return json.loads(Path(path or ROUTING_PATH).read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise BackendError(f"routing config not found: {path or ROUTING_PATH}") from exc
    except json.JSONDecodeError as exc:
        raise BackendError(f"routing config is not valid JSON: {exc}") from exc


def route(tier: str, routing: dict | None = None) -> Route:
    routing = routing or load_routing()
    if tier == "orchestrator":
        entry = routing.get("orchestrator") or {}
        input_rate, output_rate = _pricing(entry)
        return Route(
            tier="orchestrator",
            provider=str(entry.get("provider", "unknown")),
            model=str(entry.get("model", "unknown")),
            monthly_cost_usd=None,
            input_usd_per_1k_tokens=input_rate,
            output_usd_per_1k_tokens=output_rate,
        )
    if tier == "reviewer":
        # The reviewer runs on the tier2 CLI, but it may be pointed at its own model and
        # price table; fall back to tier2 for whichever key is absent.
        base = next(
            (entry for entry in routing.get("tiers", []) if entry.get("id") == "tier2"), {}
        )
        merged = {**base, **(routing.get("reviewer") or {})}
        input_rate, output_rate = _pricing(merged)
        return Route(
            tier="reviewer",
            provider=str(merged.get("provider", "unknown")),
            model=str(merged.get("model", "unknown")),
            monthly_cost_usd=None,
            input_usd_per_1k_tokens=input_rate,
            output_usd_per_1k_tokens=output_rate,
        )
    for entry in routing.get("tiers", []):
        if entry.get("id") == tier:
            input_rate, output_rate = _pricing(entry)
            return Route(
                tier=tier,
                provider=str(entry.get("provider", "unknown")),
                model=str(entry.get("model", "unknown")),
                monthly_cost_usd=entry.get("monthly_cost_usd"),
                input_usd_per_1k_tokens=input_rate,
                output_usd_per_1k_tokens=output_rate,
            )
    raise BackendError(f"unknown routing tier: {tier}")


class Backend(Protocol):
    name: str

    def complete(self, prompt: str, *, model: str) -> str: ...


class DryBackend:
    """Deterministic offline backend for `--dry-run` and the tests.

    It exercises the full loop (plan, delegate, review, gate, digest) without touching a
    provider, and its review is explicitly labelled as not a real rubric evaluation.
    """

    name = "dry"

    def __init__(self, role: str = "worker") -> None:
        self.role = role

    def complete(self, prompt: str, *, model: str) -> str:
        if self.role == "orchestrator":
            return json.dumps(
                {
                    "tasks": [
                        {
                            "title": "Distil loop and retention notes into toolbox/roblox-game-design.md",
                            "tier": "tier1",
                            "acceptance": "Every claim cites a source or is marked TODO.",
                            "gated_action": None,
                        },
                        {
                            "title": "Draft the three-view spec for the first prototype",
                            "tier": "tier2",
                            "acceptance": "Hero shot, exploded diagram and turnaround sheet with stud dimensions.",
                            "gated_action": None,
                        },
                        {
                            "title": "Propose the release digest",
                            "tier": "tier1",
                            "acceptance": "Digest lists loop, QA results, known defects and ad credits.",
                            "gated_action": "publish",
                        },
                    ]
                }
            )
        if self.role == "reviewer":
            return json.dumps(
                {
                    "verdict": "pass",
                    "failing": [],
                    "notes": "dry-run review: the rubric was not actually evaluated",
                }
            )
        return (
            "# Dry-run artifact\n\n"
            "No model was called. Set the tier command environment variables to produce real work.\n"
        )


class CliBackend:
    """Runs an operator-supplied command template with the prompt in a temp file."""

    def __init__(self, tier: str, command: str, *, timeout: int = 900) -> None:
        self.tier = tier
        self.command = command
        self.timeout = timeout
        self.name = f"cli:{tier}"

    def complete(self, prompt: str, *, model: str) -> str:
        with tempfile.NamedTemporaryFile(
            "w", suffix=".md", prefix="lead-prompt-", delete=False, encoding="utf-8"
        ) as handle:
            handle.write(prompt)
            prompt_path = handle.name
        argv = [
            part.replace("{prompt_file}", prompt_path).replace("{model}", model)
            for part in shlex.split(self.command)
        ]
        try:
            proc = subprocess.run(
                argv, capture_output=True, text=True, timeout=self.timeout, cwd=ROOT
            )
        except FileNotFoundError as exc:
            raise BackendError(f"{self.tier}: command not found: {argv[0]}") from exc
        except subprocess.TimeoutExpired as exc:
            raise BackendError(f"{self.tier}: timed out after {self.timeout}s") from exc
        finally:
            Path(prompt_path).unlink(missing_ok=True)
        if proc.returncode != 0:
            detail = (proc.stderr or proc.stdout).strip()[:400]
            raise BackendError(f"{self.tier}: exited {proc.returncode}: {detail}")
        return proc.stdout


def backend_for(tier: str, routing: dict | None = None) -> Backend:
    env_key = ENV_KEYS.get(tier)
    if env_key is None:
        raise BackendError(f"no backend env key for tier: {tier}")
    command = os.environ.get(env_key, "").strip()
    if not command:
        raise BackendError(
            f"{tier} backend is not configured: set {env_key} "
            "(or run with --dry-run to exercise the loop offline)"
        )
    route(tier, routing)  # fail on an unknown tier before spawning anything
    return CliBackend(tier, command)
