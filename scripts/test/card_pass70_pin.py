"""Shared reads for Card Audit Pass 70: floating companion through travel, ride, NPC prompt and respawn."""
from __future__ import annotations

import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass68_pin import (
    ROOT, ROSTER, MAP_ROSTER, ART, MAP_ART, CLIENT, MAP_CLIENT, SERVER, MAP_SERVER,
    COMP, MAP_COMP, TRUTH, MAP_TRUTH, GROUND_SERVER, MAP_GROUND_SERVER,
    read, mirror, between, roster_rows,
)

REPORT = ROOT / "docs" / "CARD-AUDIT-PASS70.md"


def report_text(case) -> str:
    case.assertTrue(REPORT.is_file(), "docs/CARD-AUDIT-PASS70.md must exist with the pass 70 report")
    return read(REPORT)


def comp() -> str:
    return read(COMP)


def helper_block(start: str, end: str) -> str:
    return between(comp(), start, end)


def loop_src() -> str:
    return comp()[comp().index("RunService.RenderStepped:Connect(function(dt)"):]


def model_zone_snap(prev: tuple[float, float, float] | None, cur: tuple[float, float, float], dist: float = 48.0) -> bool:
    if prev is None:
        return False
    d = math.sqrt(sum((a - b) ** 2 for a, b in zip(cur, prev)))
    return d > dist


def model_ride_aside(root: tuple[float, float, float], target: tuple[float, float, float], index: int = 1) -> tuple[float, float, float]:
    need = 4.2 + max(0, min(3, index) - 1) * 0.8
    dx = target[0] - root[0]
    dz = target[2] - root[2]
    if dx < need:
        return (root[0] + need, target[1], target[2])
    return target


def model_npc_avoid(root: tuple[float, float, float], target: tuple[float, float, float],
                    prompts: list[tuple[float, float, float]], clearance: float = 4.5,
                    near: float = 14.0) -> tuple[float, float, float]:
    nearest = None
    best = near * near
    for p in prompts:
        dx, dy, dz = p[0] - root[0], p[1] - root[1], p[2] - root[2]
        flat = dx * dx + dz * dz
        if flat <= best and abs(dy) <= 8:
            best, nearest = flat, p
    if nearest is None:
        return target
    cx, cy, cz = target
    fx, fz = cx - nearest[0], cz - nearest[2]
    d = math.sqrt(fx * fx + fz * fz)
    if d < clearance:
        if d > 0.01:
            ux, uz = fx / d, fz / d
        else:
            ux, uz = 1.0, 0.0
        cx, cz = nearest[0] + ux * clearance, nearest[2] + uz * clearance
    # if the card sits between the player and the NPC along the talk line, move it to the right
    tx, tz = nearest[0] - root[0], nearest[2] - root[2]
    tl = math.sqrt(tx * tx + tz * tz)
    if tl > 0.01:
        ux, uz = tx / tl, tz / tl
        rx, rz = cx - root[0], cz - root[2]
        along = rx * ux + rz * uz
        sx, sz = rx - ux * along, rz - uz * along
        if along > 0 and math.sqrt(sx * sx + sz * sz) < clearance:
            cx, cz = root[0] + ux * along + clearance, root[2] + uz * along
    return (cx, cy, cz)
