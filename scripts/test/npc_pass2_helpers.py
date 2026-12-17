"""Shared headless helpers for NPC pass 2 round tests (TEST ONLY, no Studio)."""

from __future__ import annotations

import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.test import test_npc_pass1 as p1  # noqa: E402

BETA = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"

text = p1.text
code_only = p1.code_only
luau_binary = p1.luau_binary


def run_text(prefix: str, source: str, spec: str, marker: str, strip_return: str = "") -> None:
    binary = luau_binary()
    if not binary:
        raise RuntimeError("no luau binary: run bash scripts/setup_tools.sh luau")
    if strip_return and source.rstrip().endswith(strip_return):
        source = source.rsplit(strip_return, 1)[0]
    prelude = "warn = function(...) end\n"
    with tempfile.TemporaryDirectory() as folder:
        path = pathlib.Path(folder) / "npc_p2.spec.luau"
        path.write_text(prelude + prefix + "\n" + source + "\n" + spec, encoding="utf-8")
        run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
    if run.returncode != 0:
        raise AssertionError(run.stdout + run.stderr)
    if marker not in run.stdout:
        raise AssertionError("marker missing: " + marker + "\n" + run.stdout + run.stderr)


def people_source() -> str:
    return text(BETA / "server" / "People.luau")


def town_source() -> str:
    return text(BETA / "server" / "TownFolk.luau")


def talk_source() -> str:
    return text(BETA / "server" / "NpcTalk.luau")


def run_people(spec: str, marker: str) -> None:
    run_text(p1.PEOPLE_SHIM, people_source(), spec, marker, "return People")


def run_npctalk(spec: str, marker: str, shim: str | None = None) -> None:
    run_text(p1.NPC_SHIM if shim is None else shim, talk_source(), spec, marker, "return NpcTalk")


def run_talkbox(spec: str, marker: str, shim: str) -> None:
    run_text(shim, text(BETA / "client" / "TalkBox.luau"), spec, marker, "return TalkBox")
