"""Shared reads and models for Card Audit Pass 72: Great Tree route, cross-zone respawn, travel door and card page."""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass71_pin import (
    ROOT, ROSTER, MAP_ROSTER, ART, MAP_ART, CLIENT, MAP_CLIENT, SERVER, MAP_SERVER,
    COMP, MAP_COMP, TRUTH, MAP_TRUTH, GROUND_SERVER, MAP_GROUND_SERVER,
    read, mirror, between, roster_rows,
)

REPORT = ROOT / "docs" / "CARD-AUDIT-PASS72.md"


def report_text(case) -> str:
    case.assertTrue(REPORT.is_file(), "docs/CARD-AUDIT-PASS72.md must exist with the pass 72 report")
    return read(REPORT)


def comp() -> str:
    return read(COMP)


def loop_src() -> str:
    src = comp()
    return src[src.index("RunService.RenderStepped:Connect(function(dt)"):]


def model_route_guard(root_floor: float, floors: list[float | None], drop_limit: float = 4.5,
                      pullback_steps: int = 6, root_pos: tuple[float, float, float] = (0.0, 0.0, 0.0),
                      target: tuple[float, float, float] = (12.0, 0.0, 0.0)) -> tuple[float, float, float]:
    """Model routeGuardCFrame: reject a nil floor or a floor more than drop_limit below root, pull back to root."""
    cx, cy, cz = target
    rx, _, rz = root_pos
    for _ in range(pullback_steps):
        floor = floors[0] if floors else None
        if floor is not None and floor >= root_floor - drop_limit:
            break
        dx, dz = rx - cx, rz - cz
        flat = math.sqrt(dx * dx + dz * dz)
        if flat <= 0.65:
            cx, cz = rx + 2.6, rz
            break
        cx += dx / flat * 0.65
        cz += dz / flat * 0.65
        floors = floors[1:]
    floor = floors[0] if floors else None
    if floor is not None:
        cy = max(cy, floor + 2.6 + 0.35)
    return (cx, cy, cz)


def model_party_route(root_floor: float, route_targets: list[tuple[float, float, float]],
                      route_floors: list[float | None], spacing: float = 4.2) -> list[tuple[float, float, float]]:
    placed: list[tuple[float, float, float]] = []
    for target in route_targets:
        cand = model_route_guard(root_floor, route_floors, target=target)
        cand = (cand[0], target[1], target[2])
        for _ in range(2):
            for other in placed:
                d = math.sqrt((cand[0] - other[0]) ** 2 + (cand[2] - other[2]) ** 2)
                if d < spacing:
                    cand = (cand[0], cand[1], cand[2] + (spacing - d))
        placed.append(cand)
    return placed


def model_respawn_cards(old_cards: list[dict], old_root: tuple[float, float, float],
                        new_root: tuple[float, float, float]) -> list[dict]:
    """All cards snap to new root target with same ids and slots; no card keeps old death spot."""
    out = []
    for c in old_cards:
        out.append({"id": c["id"], "slot": c["slot"], "root": new_root, "old_root": old_root,
                    "at_new": new_root != old_root})
    return out


def model_travel_cards(cards: list[dict], old_place: str, new_place: str) -> list[dict]:
    return [{"id": c["id"], "slot": c["slot"], "place": new_place, "old_place": old_place,
             "arrived_once": True} for c in cards]


def model_overlay_roundtrip(cards: list[dict], open_page: bool) -> tuple[list[bool], list[int], list[str]]:
    enabled = [not open_page for _ in cards]
    slots = [c["slot"] for c in cards]
    ids = [c["id"] for c in cards]
    return enabled, slots, ids
