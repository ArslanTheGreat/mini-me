#!/usr/bin/env python3
"""Turn a playtest recording into a strict, reviewable verdict request.

The pipeline needs a judgement about *gameplay*, not about prose: does the first 90 seconds
work, does the mining loop complete, does the reveal happen, can the gem be assigned, are
there visible errors. That judgement needs pixels. This script:

1. validates ``manifest.json`` and the frames/video it points at,
2. writes ``review-request.md``: the playbook's Done Means lines, the harness log, and the
   exact frame paths, with a mandatory JSON response schema,
3. if ``LEAD_VISION_CMD`` is set, runs that command (``{prompt_file}`` and optional
   ``{images}`` placeholders) and re-emits its verdict,
4. otherwise leaves the request for a human or a configured vision model and exits 3.

It never invents a verdict. Exit codes:

    0  verdict pass
    1  verdict fail (another iteration is needed)
    2  bad manifest, missing video or missing frames
    3  no vision backend configured: request written, needs visual review
    5  backend failed, timed out, or returned an unusable verdict
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shlex
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
PLAYBOOK = ROOT / "playbooks" / "roblox.md"

EXIT_PASS = 0
EXIT_FAIL = 1
EXIT_BAD_INPUT = 2
EXIT_NEEDS_REVIEW = 3
EXIT_BACKEND = 5

DEFAULT_SCHEMA = (
    '{"verdict": "pass" or "fail", "failing": ["rubric line or frame problem", "..."], '
    '"notes": "what you actually saw, citing frame file names"}'
)


class ReviewError(Exception):
    """Bad input: the manifest cannot describe a reviewable playtest."""

    def __init__(self, code: str, message: str) -> None:
        super().__init__(f"{code}: {message}")
        self.code = code
        self.message = message


class BackendError(Exception):
    """The configured vision backend could not produce a verdict."""


# ----------------------------------------------------------------------- rubric
def load_rubric(playbook_path: str | Path | None = None) -> list[str]:
    """Return the unchecked Done Means lines, including wrapped continuations."""
    path = Path(playbook_path or PLAYBOOK)
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError as exc:
        raise ReviewError("no_playbook", f"playbook not found: {path}") from exc

    match = re.search(r"^## Done Means\s*$(.*?)(?=^## |\Z)", text, re.S | re.M)
    if not match:
        raise ReviewError("no_rubric", f"{path}: no '## Done Means' section")
    items: list[str] = []
    for line in match.group(1).splitlines():
        stripped = line.strip()
        if stripped.startswith("- [ ]"):
            items.append(stripped[5:].strip())
        elif items and stripped and line[:1].isspace() and not stripped.startswith("- "):
            items[-1] = items[-1] + " " + stripped
    if not items:
        raise ReviewError("no_rubric", f"{path}: Done Means has no '- [ ]' lines")
    return items


# --------------------------------------------------------------------- manifest
def _resolve(base: Path, value: str) -> Path:
    candidate = Path(value)
    return candidate if candidate.is_absolute() else (base / candidate).resolve()


def load_manifest(path: str | Path) -> dict[str, Any]:
    manifest_path = Path(path)
    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ReviewError("no_manifest", f"manifest not found: {manifest_path}") from exc
    except json.JSONDecodeError as exc:
        raise ReviewError("bad_manifest", f"{manifest_path}: not valid JSON: {exc}") from exc
    if not isinstance(data, dict):
        raise ReviewError("bad_manifest", f"{manifest_path}: expected a JSON object")

    base = manifest_path.parent
    place = data.get("place")
    recording = data.get("recording")
    frames_block = data.get("frames")
    if not isinstance(place, dict) or not place.get("sha256"):
        raise ReviewError("bad_manifest", "manifest.place.sha256 is missing")
    if not isinstance(recording, dict) or not recording.get("video"):
        raise ReviewError("bad_manifest", "manifest.recording.video is missing")
    if not isinstance(frames_block, dict) or not isinstance(frames_block.get("files"), list):
        raise ReviewError("bad_manifest", "manifest.frames.files must be a list")

    video = _resolve(base, str(recording["video"]))
    if not video.is_file():
        raise ReviewError("no_video", f"recorded video is missing: {video}")
    if video.stat().st_size <= 0:
        raise ReviewError("empty_video", f"recorded video is empty: {video}")

    frames: list[Path] = []
    for index, entry in enumerate(frames_block["files"]):
        frame = _resolve(base, str(entry))
        if not frame.is_file():
            raise ReviewError("no_frame", f"frame {index} is missing: {frame}")
        if frame.stat().st_size <= 0:
            raise ReviewError("empty_frame", f"frame {index} is empty: {frame}")
        frames.append(frame)
    if not frames:
        raise ReviewError("no_frames", "manifest lists no frames")

    harness = data.get("harness") if isinstance(data.get("harness"), dict) else {}
    return {
        "manifest": manifest_path,
        "place": place,
        "video": video,
        "frames": frames,
        "harness": harness,
        "recording": recording,
        "logs": data.get("logs") if isinstance(data.get("logs"), dict) else {},
    }


def sample_frames(frames: list[Path], limit: int) -> list[Path]:
    """Pick at most ``limit`` frames, always keeping the first and the last."""
    if limit <= 0 or len(frames) <= limit:
        return frames
    if limit == 1:
        return [frames[0]]
    last = len(frames) - 1
    indices = sorted({round(index * last / (limit - 1)) for index in range(limit)})
    return [frames[index] for index in indices]


# ----------------------------------------------------------------------- prompt
def build_request(manifest: dict[str, Any], rubric: list[str], frames: list[Path]) -> str:
    place = manifest["place"]
    harness = manifest["harness"]
    recording = manifest["recording"]
    excerpt = (manifest.get("logs") or {}).get("excerpt") or []

    lines = [
        "# Playtest visual review",
        "",
        f"- Place: `{place.get('path', 'unknown')}`",
        f"- SHA256: `{place.get('sha256')}`",
        f"- Recording: `{manifest['video']}`",
        f"- Harness: `{harness.get('kind', 'unknown')}` result **{harness.get('result', 'not-run')}**",
        f"- Recording length: {recording.get('seconds', '?')}s at {recording.get('fps', '?')} fps",
        f"- Frames provided: {len(frames)}",
        "",
        "You are reviewing a game build from its screen recording frames. Judge only what is",
        "visible. If a rubric line cannot be judged from the frames, list it as failing with",
        "the reason \"not observable\" rather than assuming it passed.",
        "",
        "## Rubric (playbooks/roblox.md → Done Means)",
        "",
    ]
    lines += [f"- [ ] {item}" for item in rubric]
    lines += ["", "## Frames", ""]
    for index, frame in enumerate(frames):
        lines.append(f"- frame {index}: `{frame}`")
    if excerpt:
        lines += ["", "## Harness log excerpt", "", "```", *[str(row) for row in excerpt], "```"]
    lines += [
        "",
        "## Response",
        "",
        "Return JSON only, no prose around it:",
        "",
        "```json",
        DEFAULT_SCHEMA,
        "```",
        "",
        "`failing` must quote the rubric line or name the frame that shows the problem.",
        "",
    ]
    return "\n".join(lines)


def _json_block(text: str) -> Any:
    body = text.strip()
    fence = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", body, re.S)
    if fence:
        body = fence.group(1)
    else:
        start, end = body.find("{"), body.rfind("}")
        if start >= 0 and end > start:
            body = body[start : end + 1]
    return json.loads(body)


def run_backend(command: str, prompt_path: Path, frames: list[Path], timeout: int) -> dict[str, Any]:
    quoted_images = " ".join(shlex.quote(str(frame)) for frame in frames)
    expanded = command.replace("{prompt_file}", str(prompt_path)).replace("{images}", quoted_images)
    argv = shlex.split(expanded, posix=(os.name != "nt"))
    if not argv:
        raise BackendError("LEAD_VISION_CMD is empty after substitution")
    try:
        proc = subprocess.run(
            argv, capture_output=True, text=True, timeout=timeout, cwd=str(ROOT)
        )
    except FileNotFoundError as exc:
        raise BackendError(f"vision command not found: {argv[0]}") from exc
    except subprocess.TimeoutExpired as exc:
        raise BackendError(f"vision command timed out after {timeout}s") from exc
    if proc.returncode != 0:
        detail = (proc.stderr or proc.stdout).strip()[:400]
        raise BackendError(f"vision command exited {proc.returncode}: {detail}")

    try:
        data = _json_block(proc.stdout)
    except json.JSONDecodeError as exc:
        raise BackendError(f"vision output was not JSON: {proc.stdout.strip()[:300]}") from exc
    if not isinstance(data, dict):
        raise BackendError("vision output must be a JSON object")
    verdict = str(data.get("verdict", "")).strip().lower()
    if verdict not in ("pass", "fail"):
        raise BackendError(f"verdict must be pass or fail, got: {data.get('verdict')!r}")
    failing = data.get("failing") or []
    if not isinstance(failing, list):
        failing = [str(failing)]
    return {
        "verdict": verdict,
        "failing": [str(row) for row in failing],
        "notes": str(data.get("notes", "")),
    }


# -------------------------------------------------------------------------- CLI
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="review_captures", description="Validate a playtest recording and request a verdict"
    )
    parser.add_argument("manifest", help="path to the playtest manifest.json")
    parser.add_argument("--playbook", help="playbook with the Done Means rubric")
    parser.add_argument("--out", help="where to write review-request.md")
    parser.add_argument("--emit", help="where to write the JSON verdict (review.json)")
    parser.add_argument("--max-frames", type=int, default=24, help="frames to include (default 24)")
    parser.add_argument("--timeout", type=int, default=900, help="vision backend timeout in seconds")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        rubric = load_rubric(args.playbook)
        manifest = load_manifest(args.manifest)
    except ReviewError as exc:
        print(f"review_captures: {exc.code}: {exc.message}", file=sys.stderr)
        return EXIT_BAD_INPUT

    frames = sample_frames(manifest["frames"], args.max_frames)
    request = build_request(manifest, rubric, frames)
    out_path = Path(args.out) if args.out else manifest["manifest"].parent / "review-request.md"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(request, encoding="utf-8")

    command = os.environ.get("LEAD_VISION_CMD", "").strip()
    if not command:
        print(f"needs visual review: {out_path}")
        print(
            "Set LEAD_VISION_CMD (with {prompt_file} and optional {images}) to have a vision "
            "model return a verdict.",
            file=sys.stderr,
        )
        return EXIT_NEEDS_REVIEW

    try:
        verdict = run_backend(command, out_path, frames, args.timeout)
    except BackendError as exc:
        print(f"review_captures: backend_error: {exc}", file=sys.stderr)
        return EXIT_BACKEND

    verdict_path = Path(args.emit) if args.emit else manifest["manifest"].parent / "review.json"
    payload = {
        **verdict,
        "manifest": str(manifest["manifest"]),
        "request": str(out_path),
        "frames": [str(frame) for frame in frames],
    }
    verdict_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(payload, indent=2))
    return EXIT_PASS if verdict["verdict"] == "pass" else EXIT_FAIL


if __name__ == "__main__":
    raise SystemExit(main())
