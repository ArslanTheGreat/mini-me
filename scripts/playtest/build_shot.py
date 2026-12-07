#!/usr/bin/env python3
"""One screenshot of a finished build, taken through the Studio MCP client.

Verification proves the place compiles and type-checks; it does not show anyone what it looks
like. Runs that have no playtest therefore take a single edit-mode capture, so the Discord
thread still has a picture of what was built.

The capture comes from Roblox Studio's own `screen_capture` tool: this script writes a strict
prompt, runs the operator's MCP client through ``LEAD_MCP_PLAYTEST_CMD`` (or ``--cmd``), and
accepts only a file the client actually wrote under ``--out``.

    python3 scripts/playtest/build_shot.py projects/x/build/Game.rbxlx --out projects/x/captures

Exit codes: 0 a capture was written, 2 bad input, 3 no MCP client configured, 5 the client
failed or wrote no image.
"""

from __future__ import annotations

import argparse
import os
import sys
import tempfile
import time
from pathlib import Path

PLAYTEST_DIR = Path(__file__).resolve().parent
if str(PLAYTEST_DIR) not in sys.path:
    sys.path.insert(0, str(PLAYTEST_DIR))

from mcp_playtest import ENV_VAR, VerdictError, expand_command, run_client  # noqa: E402

EXIT_OK = 0
EXIT_BAD_INPUT = 2
EXIT_NEEDS_REVIEW = 3
EXIT_BACKEND = 5

DEFAULT_NAME = "build.png"
DEFAULT_TIMEOUT = 900
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp"}


def build_prompt(place: Path, out_dir: Path, name: str) -> str:
    return "\n".join(
        [
            "# Studio MCP build screenshot",
            "",
            f"- Place file: `{place}`",
            f"- Save the screenshot as `{out_dir / name}`",
            "",
            "You are looking at a build that already passed its automated checks. This is a",
            "picture for the operator, not a playtest.",
            "",
            "## Steps",
            "",
            "1. Call `get_studio_state`. If the Studio MCP tools are unavailable or Studio is",
            "   not open, exit non-zero with a clear error instead of making something up.",
            f"2. Open `{place}`, or confirm the open place matches it. Do not start a playtest.",
            "3. Frame the scene so the build is readable: use `screen_capture` with a camera",
            "   position and look-at target that show the main area rather than the void.",
            "4. Save that image to the path above with the exact filename.",
            "",
            "Do not edit the place, do not save it, do not publish, and do not install assets.",
            "",
            "## Response",
            "",
            "Print exactly one JSON object as the last thing on stdout:",
            "",
            "```json",
            '{"captures": ["' + name + '"]}',
            "```",
            "",
        ]
    )


def newest_image(out_dir: Path, since: float, name: str = DEFAULT_NAME) -> Path | None:
    """The capture this run wrote: prefer the requested name, else the newest new image.

    `since` is not optional on purpose: an image left by an earlier run must never be
    mistaken for this run's screenshot.
    """
    for candidate in (out_dir / name, out_dir / DEFAULT_NAME):
        if (
            candidate.is_file()
            and candidate.stat().st_size > 0
            and candidate.stat().st_mtime >= since
        ):
            return candidate
    fresh = [
        path
        for path in out_dir.iterdir()
        if path.is_file()
        and path.suffix.lower() in IMAGE_SUFFIXES
        and path.stat().st_size > 0
        and path.stat().st_mtime >= since
    ]
    return max(fresh, key=lambda path: path.stat().st_mtime) if fresh else None


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="build_shot", description="Take one edit-mode screenshot of a built place"
    )
    parser.add_argument("place", help="built .rbxlx/.rbxl to photograph")
    parser.add_argument("--out", required=True, help="directory for the screenshot")
    parser.add_argument("--cmd", help=f"client command template (default: ${ENV_VAR})")
    parser.add_argument("--name", default=DEFAULT_NAME, help="file name to ask for")
    parser.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT)
    parser.add_argument(
        "--keep-prompt", action="store_true", help="write the prompt into --out as build-shot-prompt.md"
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    place = Path(args.place).expanduser()
    out_dir = Path(args.out).expanduser()
    if not place.is_file():
        print(f"build_shot: no_place: not a file: {place}", file=sys.stderr)
        return EXIT_BAD_INPUT
    out_dir.mkdir(parents=True, exist_ok=True)

    template = (args.cmd if args.cmd is not None else os.environ.get(ENV_VAR, "")).strip()
    if not template:
        print(
            f"needs review: set {ENV_VAR} (or --cmd) so a Studio MCP client can take the shot",
            file=sys.stderr,
        )
        return EXIT_NEEDS_REVIEW

    prompt = build_prompt(place, out_dir, args.name)
    if args.keep_prompt:
        prompt_file = out_dir / "build-shot-prompt.md"
        prompt_file.write_text(prompt, encoding="utf-8")
        cleanup = False
    else:
        handle = tempfile.NamedTemporaryFile(
            "w", suffix=".md", prefix="build-shot-", dir=out_dir, delete=False, encoding="utf-8"
        )
        handle.write(prompt)
        handle.close()
        prompt_file = Path(handle.name)
        cleanup = True

    # Clear the target first: a client that writes nothing must not leave last run's shot in
    # place to be read back as this run's evidence.
    (out_dir / args.name).unlink(missing_ok=True)
    started = time.time() - 1
    try:
        argv_out = expand_command(template, prompt_file=prompt_file, place=place, out_dir=out_dir)
        if not argv_out:
            print(f"needs review: {ENV_VAR} is empty after substitution", file=sys.stderr)
            return EXIT_NEEDS_REVIEW
        try:
            code, stdout, stderr = run_client(argv_out, args.timeout)
        except VerdictError as exc:
            print(f"build_shot: backend_error: {exc}", file=sys.stderr)
            return EXIT_BACKEND
    finally:
        if cleanup:
            prompt_file.unlink(missing_ok=True)

    if code != 0:
        print(f"build_shot: client exited {code}: {(stderr or stdout).strip()[:300]}", file=sys.stderr)
        return EXIT_BACKEND
    capture = newest_image(out_dir, started, args.name)
    if capture is None:
        print(
            f"build_shot: no_capture: the client wrote no image under {out_dir}",
            file=sys.stderr,
        )
        return EXIT_BACKEND
    print(capture)
    return EXIT_OK


if __name__ == "__main__":
    raise SystemExit(main())
