"""Shared checks for NPC pass 48 fail-first guidance and talk-flow rounds."""

from __future__ import annotations

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass46_helpers import check_fix

__all__ = ["check_fix", "check_guidance"]


def check_guidance(*, section=None, needles=(), flat=(), absent=()) -> None:
    for path in (H.BETA / "server/Guidance.luau", H.MAP / "Server/Guidance.luau"):
        code = H.code_only(H.text(path))
        block = code
        if section is not None:
            start, end = section
            assert start in code, f"missing section start {start!r} in {path}"
            assert end in code, f"missing section end {end!r} in {path}"
            start_at = code.index(start)
            end_at = code.index(end, start_at)
            block = code[start_at:end_at]
        flat_text = " ".join(block.split())
        for needle in needles:
            assert needle in block, f"missing {needle!r} in {path}"
        for needle in flat:
            assert needle in flat_text, f"missing {needle!r} in {path}"
        for needle in absent:
            assert needle not in flat_text, f"unexpected {needle!r} in {path}"
