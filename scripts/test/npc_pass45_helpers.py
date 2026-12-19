"""Shared checks for NPC pass 45 fail-first play-fault rounds."""

from __future__ import annotations

from scripts.test import npc_v794_helpers as H


def check_fix(pair, *, section=None, needles=(), flat=(), absent=()) -> None:
    beta, map_path = pair
    beta_text = H.text(beta)
    assert beta_text == H.text(map_path), f"BETA and map copies differ: {beta} vs {map_path}"
    code = H.code_only(beta_text)
    block = code
    if section is not None:
        start, end = section
        assert start in code, f"missing section start {start!r} in {beta}"
        assert end in code, f"missing section end {end!r} in {beta}"
        start_at = code.index(start)
        end_at = code.index(end, start_at)
        block = code[start_at:end_at]
    flat_text = " ".join(block.split())
    for needle in needles:
        assert needle in block, f"missing {needle!r} in {beta}"
    for needle in flat:
        assert needle in flat_text, f"missing {needle!r} in {beta}"
    for needle in absent:
        assert needle not in flat_text, f"unexpected {needle!r} in {beta}"
