#!/usr/bin/env python3
"""Playtest a built place through Roblox Studio's built-in MCP server.

Roblox Studio ships an MCP server as a local process (stdio; on Windows the launcher is
``%LOCALAPPDATA%\\Roblox\\mcp.bat``). Its tools cover the whole test loop:

    get_studio_state, search_game_tree, inspect_instance, execute_luau,
    start_stop_play, get_console_output, screen_capture (screenshots and, during a
    playtest, video), character_navigation, user_keyboard_input, user_mouse_input, save_place

An MCP-capable client (Claude Code/Desktop, or Codex with Roblox's agent plugin) drives
those tools, and ``screen_capture`` returns image data straight to that client's model. When
the model is multimodal it *sees* the game, so this backend needs no ffmpeg and no separate
vision model.

Our pipeline cannot speak MCP itself, so it delegates the playtest: this script writes a
strict prompt, runs the operator's client through ``LEAD_MCP_PLAYTEST_CMD`` (or ``--cmd``),
and accepts only a JSON verdict that is backed by evidence.

Exit codes

    0  verdict pass, with at least one non-empty capture under --out
    1  verdict fail (another iteration is needed)
    2  bad input: missing place file or missing '## Done Means' rubric
    3  needs review: no MCP client configured, or the verdict is not backed by evidence
    5  the client failed, timed out, or printed unusable output

Nothing is faked: an unconfigured client, a pass without a capture, a fail without a failing
line and a contradictory pass-with-console-errors all stop with a code instead of a verdict.

    export LEAD_MCP_PLAYTEST_CMD='bash scripts/playtest/claude_mcp.sh'
    python3 scripts/playtest/mcp_playtest.py "projects/x/build/Game.rbxlx" \\
        --out projects/x/captures-mcp --keep-prompt

Before the client starts, ``LEAD_MCP_PROMPT_FILE``, ``LEAD_MCP_PLACE`` and ``LEAD_MCP_OUT``
are set in its environment, so a wrapper (like ``claude_mcp.sh`` / ``claude_mcp.ps1``) can
read the paths instead of having them spliced into a command string.
"""

from __future__ import annotations

import argparse
import json
import os
import shlex
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

PLAYTEST_DIR = Path(__file__).resolve().parent
ROOT = PLAYTEST_DIR.parents[1]
if str(PLAYTEST_DIR) not in sys.path:
    sys.path.insert(0, str(PLAYTEST_DIR))

from review_captures import ReviewError, load_rubric  # noqa: E402

EXIT_PASS = 0
EXIT_FAIL = 1
EXIT_BAD_INPUT = 2
EXIT_NEEDS_REVIEW = 3
EXIT_BACKEND = 5

ENV_VAR = "LEAD_MCP_PLAYTEST_CMD"
DEFAULT_PLAYBOOK = ROOT / "playbooks" / "roblox.md"
DEFAULT_MINUTES = 3
DEFAULT_TIMEOUT = 1800
SCHEMA = (
    '{"verdict": "pass" or "fail", "failing": ["rubric line or observation", "..."], '
    '"notes": "what you actually saw, citing capture file names", '
    '"captures": ["01-spawn.png", "..."], "console_errors": ["..."]}'
)


class VerdictError(Exception):
    """The client's output cannot be read as a verdict; this is a backend failure."""


class NeedsReview(Exception):
    """There is an answer, but it is not backed by evidence. Never upgrade it to a pass."""


# ------------------------------------------------------------------------ prompt
def build_prompt(place: Path, rubric: list[str], minutes: int, out: Path) -> str:
    lines = [
        "# Studio MCP playtest",
        "",
        f"- Place file: `{place}`",
        f"- Output directory for captures: `{out}`",
        f"- Time budget: under {minutes} minute(s) of play.",
        "",
        "You are testing a Roblox build through Roblox Studio's built-in MCP server, using",
        "only its tools. Do not read or edit this repository, do not publish, do not call",
        "`save_place` on a published place, and do not install or buy assets.",
        "",
        "## Steps",
        "",
        "1. Call `get_studio_state`. If the Studio MCP tools are unavailable or Studio is not",
        "   open, exit non-zero with a clear error instead of printing a verdict.",
        f"2. Open the place `{place}`, or confirm the open place matches it.",
        "3. Use `search_game_tree` / `inspect_instance` to confirm the important instances.",
        "4. Start a playtest with `start_stop_play`. If there is no player character, stop and",
        "   report it as failing rather than guessing.",
        "5. Walk a short route with `character_navigation`, and use `user_keyboard_input` /",
        "   `user_mouse_input` to exercise the core interaction end to end.",
        f"6. Take `screen_capture` shots at each key moment and save them under `{out}` with",
        "   descriptive names (`01-spawn.png`, `02-first-interaction.png`, `03-reveal.png`,",
        "   `04-inventory.png`, `05-end.png`). Cheap stills unless motion is the question;",
        "   `screen_capture` can record video during a playtest when it is.",
        "7. Read `get_console_output` during and after the run; collect every Luau error and",
        "   warning, not just the ones that crash the session.",
        "8. Stop the playtest with `start_stop_play`.",
        "",
        "## Rubric — judge each line from what you actually saw",
        "",
    ]
    lines += [f"- [ ] {item}" for item in rubric]
    lines += [
        "",
        "- A line you could not observe is failing, with the reason \"not observable\".",
        "- Any Luau error from `get_console_output` is failing.",
        "",
        "## Response",
        "",
        "Print exactly one JSON object as the last thing on stdout, with no prose after it:",
        "",
        "```json",
        SCHEMA,
        "```",
        "",
        f"`captures` must be files that exist under `{out}`; a pass without one is rejected.",
        "`failing` must quote the rubric line or name the capture that shows the problem.",
        "`notes` must describe what you saw, not what the code says.",
        "",
    ]
    return "\n".join(lines)


# ----------------------------------------------------------------------- verdict
def last_json_object(text: str) -> dict[str, Any]:
    """Return the rightmost JSON object in ``text`` (clients sometimes print a preamble)."""
    decoder = json.JSONDecoder()
    for index in range(len(text) - 1, -1, -1):
        if text[index] != "{":
            continue
        try:
            value, _ = decoder.raw_decode(text[index:])
        except json.JSONDecodeError:
            continue
        if isinstance(value, dict):
            return value
    raise VerdictError(f"no JSON object in the client output: {text.strip()[:300]!r}")


def _strings(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, (list, tuple)):
        return [str(item) for item in value]
    return [str(value)]


def capture_paths(entries: list[str], out_dir: Path) -> list[Path]:
    """Existing, non-empty files under ``out_dir``. Anything else is not evidence."""
    root = out_dir.resolve()
    kept: list[Path] = []
    for entry in entries:
        candidate = Path(entry)
        if not candidate.is_absolute():
            candidate = out_dir / candidate
        try:
            resolved = candidate.resolve()
        except OSError:
            continue
        if not resolved.is_relative_to(root):
            continue
        if resolved.is_file() and resolved.stat().st_size > 0:
            kept.append(resolved)
    return kept


def normalise(data: dict[str, Any], out_dir: Path) -> dict[str, Any]:
    """Validate a parsed verdict against the evidence rules."""
    verdict = str(data.get("verdict", "")).strip().lower()
    if verdict not in ("pass", "fail"):
        raise VerdictError(f"verdict must be 'pass' or 'fail', got {data.get('verdict')!r}")
    failing = _strings(data.get("failing"))
    console_errors = _strings(data.get("console_errors"))
    captures = capture_paths(_strings(data.get("captures")), out_dir)
    notes = str(data.get("notes", "")).strip()

    if verdict == "pass":
        if console_errors:
            raise NeedsReview(
                "verdict is pass but the console reported "
                f"{len(console_errors)} error(s): {console_errors[0][:120]}"
            )
        if not captures:
            raise NeedsReview(
                f"verdict is pass but no capture under {out_dir} exists and is non-empty"
            )
    elif not failing:
        raise NeedsReview("verdict is fail but `failing` is empty, so there is nothing to fix")

    return {
        "verdict": verdict,
        "failing": failing,
        "notes": notes,
        "captures": [str(path) for path in captures],
        "console_errors": console_errors,
    }


# ----------------------------------------------------------------------- running
def expand_command(
    template: str, *, prompt_file: Path, place: Path, out_dir: Path
) -> list[str]:
    argv = shlex.split(template, posix=(os.name != "nt"))
    return [
        part.replace("{prompt_file}", str(prompt_file))
        .replace("{place}", str(place))
        .replace("{out}", str(out_dir))
        for part in argv
    ]


def run_client(
    argv: list[str], timeout: int, env: dict[str, str] | None = None
) -> tuple[int, str, str]:
    """Run the MCP client, killing it on timeout. Returns (code, stdout, stderr)."""
    try:
        proc = subprocess.Popen(
            argv,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            cwd=str(ROOT),
            env=env,
        )
    except FileNotFoundError as exc:
        raise VerdictError(f"MCP client command not found: {argv[0]}") from exc
    except OSError as exc:
        raise VerdictError(f"could not start the MCP client: {exc}") from exc
    try:
        stdout, stderr = proc.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        proc.kill()
        stdout, stderr = proc.communicate()
        raise VerdictError(f"MCP client timed out after {timeout}s and was killed") from None
    return proc.returncode or 0, stdout or "", stderr or ""


# ---------------------------------------------------------------------- artifacts
def write_request(
    path: Path,
    prompt: str,
    *,
    outcome: str,
    detail: str = "",
    verdict: dict[str, Any] | None = None,
    raw_tail: str = "",
) -> None:
    lines = [prompt.rstrip(), "", "## Result", "", f"- Outcome: **{outcome}**"]
    if detail:
        lines.append(f"- Detail: {detail}")
    if verdict:
        lines.append(f"- Verdict: **{verdict['verdict']}**")
        if verdict["console_errors"]:
            lines += ["", "### Console errors", ""]
            lines += [f"- {row}" for row in verdict["console_errors"]]
        if verdict["captures"]:
            lines += ["", "### Captures", ""]
            lines += [f"- `{row}`" for row in verdict["captures"]]
    if raw_tail.strip():
        lines += ["", "### Client output (tail)", "", "```", raw_tail.strip()[-1500:], "```"]
    lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")


# -------------------------------------------------------------------------- CLI
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="mcp_playtest",
        description="Playtest a place through Roblox Studio's MCP server and parse a verdict",
    )
    parser.add_argument("place", help="built .rbxlx/.rbxl to playtest")
    parser.add_argument("--out", required=True, help="capture and review directory")
    parser.add_argument("--playbook", help="playbook with the Done Means rubric")
    parser.add_argument("--minutes", type=int, default=DEFAULT_MINUTES)
    parser.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT)
    parser.add_argument("--cmd", help=f"client command template (default: ${ENV_VAR})")
    parser.add_argument(
        "--keep-prompt", action="store_true", help="write the prompt into --out as mcp-prompt.md"
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    place = Path(args.place).expanduser()
    out_dir = Path(args.out).expanduser()
    out_dir.mkdir(parents=True, exist_ok=True)
    request_path = out_dir / "review-request.md"
    verdict_path = out_dir / "review.json"

    try:
        rubric = load_rubric(args.playbook or DEFAULT_PLAYBOOK)
    except ReviewError as exc:
        print(f"mcp_playtest: {exc.code}: {exc.message}", file=sys.stderr)
        return EXIT_BAD_INPUT
    if not place.is_file():
        print(f"mcp_playtest: no_place: not a file: {place}", file=sys.stderr)
        return EXIT_BAD_INPUT

    prompt = build_prompt(place, rubric, args.minutes, out_dir)
    template = (args.cmd if args.cmd is not None else os.environ.get(ENV_VAR, "")).strip()
    if not template:
        write_request(request_path, prompt, outcome="needs review: no MCP client configured")
        print(
            f"needs review: set {ENV_VAR} (or --cmd) to a one-shot command that runs your "
            "MCP client with {prompt_file}, {place} and {out}",
            file=sys.stderr,
        )
        print(
            "That client must have Roblox Studio open with the Studio MCP server enabled "
            "(local process over stdio; Windows launcher %LOCALAPPDATA%\\Roblox\\mcp.bat).",
            file=sys.stderr,
        )
        return EXIT_NEEDS_REVIEW

    if args.keep_prompt:
        prompt_file = out_dir / "mcp-prompt.md"
        prompt_file.write_text(prompt, encoding="utf-8")
        cleanup = False
    else:
        handle = tempfile.NamedTemporaryFile(
            "w", suffix=".md", prefix="mcp-playtest-", dir=out_dir, delete=False, encoding="utf-8"
        )
        handle.write(prompt)
        handle.close()
        prompt_file = Path(handle.name)
        cleanup = True

    try:
        argv_out = expand_command(template, prompt_file=prompt_file, place=place, out_dir=out_dir)
        if not argv_out:
            write_request(request_path, prompt, outcome="needs review: empty client command")
            print(f"needs review: {ENV_VAR} is empty after substitution", file=sys.stderr)
            return EXIT_NEEDS_REVIEW

        env = {
            **os.environ,
            "LEAD_MCP_PROMPT_FILE": str(prompt_file),
            "LEAD_MCP_PLACE": str(place),
            "LEAD_MCP_OUT": str(out_dir),
        }
        try:
            code, stdout, stderr = run_client(argv_out, args.timeout, env=env)
        except VerdictError as exc:
            write_request(request_path, prompt, outcome="backend failure", detail=str(exc))
            print(f"mcp_playtest: backend_error: {exc}", file=sys.stderr)
            return EXIT_BACKEND
        if code != 0:
            detail = (stderr or stdout).strip()[:400]
            write_request(
                request_path,
                prompt,
                outcome=f"backend failure: client exited {code}",
                detail=detail,
                raw_tail=stdout,
            )
            print(
                f"mcp_playtest: backend_error: MCP client exited {code}: {detail}", file=sys.stderr
            )
            return EXIT_BACKEND

        try:
            data = last_json_object(stdout)
        except VerdictError as exc:
            write_request(
                request_path, prompt, outcome="backend failure: unusable output",
                detail=str(exc), raw_tail=stdout,
            )
            print(f"mcp_playtest: backend_error: {exc}", file=sys.stderr)
            return EXIT_BACKEND

        try:
            verdict = normalise(data, out_dir)
        except NeedsReview as exc:
            payload = {
                "verdict": "needs_review",
                "reason": str(exc),
                "place": str(place),
                "prompt": str(prompt_file),
                "raw": data,
            }
            verdict_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
            write_request(
                request_path, prompt, outcome="needs review", detail=str(exc), raw_tail=stdout
            )
            print(f"needs review: {exc}", file=sys.stderr)
            return EXIT_NEEDS_REVIEW
        except VerdictError as exc:
            write_request(
                request_path, prompt, outcome="backend failure: bad verdict",
                detail=str(exc), raw_tail=stdout,
            )
            print(f"mcp_playtest: backend_error: {exc}", file=sys.stderr)
            return EXIT_BACKEND
    finally:
        if cleanup:
            prompt_file.unlink(missing_ok=True)

    payload = {
        **verdict,
        "backend": "studio-mcp",
        "place": str(place),
        "prompt": str(prompt_file) if args.keep_prompt else "temporary (use --keep-prompt)",
        "request": str(request_path),
    }
    verdict_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    write_request(
        request_path, prompt, outcome=verdict["verdict"], verdict=verdict, raw_tail=stdout
    )
    errors = f", {len(verdict['console_errors'])} console error(s)" if verdict["console_errors"] else ""
    print(
        f"studio-mcp: {verdict['verdict']} — {len(verdict['captures'])} capture(s){errors}"
        f" -> {verdict_path}"
    )
    return EXIT_PASS if verdict["verdict"] == "pass" else EXIT_FAIL


if __name__ == "__main__":
    raise SystemExit(main())
