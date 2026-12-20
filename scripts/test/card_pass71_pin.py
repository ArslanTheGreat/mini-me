"""Shared reads and models for Card Audit Pass 71: full party spacing, stop/start, find plinth and B hide."""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass70_pin import (
    ROOT, ROSTER, MAP_ROSTER, ART, MAP_ART, CLIENT, MAP_CLIENT, SERVER, MAP_SERVER,
    COMP, MAP_COMP, TRUTH, MAP_TRUTH, GROUND_SERVER, MAP_GROUND_SERVER,
    read, mirror, between, roster_rows, model_npc_avoid,
)

REPORT = ROOT / "docs" / "CARD-AUDIT-PASS71.md"


def report_text(case) -> str:
    case.assertTrue(REPORT.is_file(), "docs/CARD-AUDIT-PASS71.md must exist with the pass 71 report")
    return read(REPORT)


def comp() -> str:
    return read(COMP)


def loop_src() -> str:
    src = comp()
    return src[src.index("RunService.RenderStepped:Connect(function(dt)"):]


def model_party_spacing(points: list[tuple[float, float, float]], spacing: float = 4.2,
                        back: tuple[float, float, float] = (0.0, 0.0, 1.0)) -> list[tuple[float, float, float]]:
    placed: list[tuple[float, float, float]] = []
    for point in points:
        cand = point
        for _ in range(2):
            for other in placed:
                dx = cand[0] - other[0]
                dz = cand[2] - other[2]
                dist = math.sqrt(dx * dx + dz * dz)
                if dist < spacing:
                    need = spacing - dist
                    cand = (cand[0] + back[0] * need, cand[1], cand[2] + back[2] * need)
        placed.append(cand)
    return placed


def model_stair_clamp(y: float, floor_y: float, half_h: float = 2.6, margin: float = 0.35,
                      max_float: float = 2.4) -> float:
    min_y = floor_y + half_h + margin
    max_y = min_y + max_float
    return min(max(y, min_y), max_y)


def model_still(moved: float, dt: float, still_for: float, epsilon: float = 0.08,
                settle: float = 1.2) -> tuple[float, bool]:
    if moved <= epsilon:
        still_for += dt
    else:
        still_for = 0.0
    return still_for, still_for >= settle


def model_lerp(start: float, target: float, rate: float, dt: float) -> float:
    return start + (target - start) * max(0.0, min(1.0, dt * rate))


def model_b_roundtrip(enabled: list[bool], slots: list[int]) -> tuple[list[bool], list[bool], list[int], list[int]]:
    off = [False for _ in enabled]
    on = [True for _ in enabled]
    return off, on, list(slots), list(slots)
