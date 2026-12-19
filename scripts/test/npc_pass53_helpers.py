"""NPC audit pass 53 helpers: TownFolk seats and walker loops against the night map (TEST ONLY)."""
from __future__ import annotations

import math
import re
from pathlib import Path

from scripts.test import card_pass54_pin as C

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"

BODY = 0.95
PLINTH_HALF = 1.3
MEET_RADIUS = 14.0
QUEUE_POSTS = tuple((4122.0 + i * 2.2, 800.0) for i in range(4))


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def folk(path: Path):
    src = text(path)
    block = src[src.index("local FOLK = {"):src.index("local function floorAt")]
    rows = {}
    pattern = r'id = "([^"]+)".*?x = (\d+),\s*z = (\d+),.*?look = Vector3\.new\((\d+), 0, (\d+)\)'
    for ident, x, z, lx, lz in re.findall(pattern, block, re.S):
        rows[ident] = {"x": int(x), "z": int(z), "look_x": int(lx), "look_z": int(lz)}
    loops = {}
    for ident in ("walker_one", "walker_two"):
        match = re.search(rf'id = "{ident}".*?loop = \{{(.*?)\}}', block, re.S)
        assert match, ident
        loops[ident] = [(int(px), int(pz)) for px, pz in re.findall(r"Vector3\.new\((\d+), 0, (\d+)\)", match.group(1))]
    return rows, loops


def _body_y():
    return (0.2, 0.8, 1.4, 2.0)


def point_inside_named(name: str, x: float, z: float, yvals=None) -> bool:
    for p in C.map_parts():
        if p.get("name") != name or not p.get("cc"):
            continue
        sx, sy, sz = p["s"]
        for yy in (yvals or _body_y()):
            lx, ly, lz = C._local(p, x, yy, z)
            if abs(lx) <= sx / 2 and abs(ly) <= sy / 2 and abs(lz) <= sz / 2:
                return True
    return False


def body_hits_named(name: str, x: float, z: float, r: float = BODY) -> bool:
    if point_inside_named(name, x, z):
        return True
    for k in range(12):
        ang = k * math.pi / 6
        px, pz = x + math.cos(ang) * r, z + math.sin(ang) * r
        if point_inside_named(name, px, pz):
            return True
    return False


def loop_points(points, step: float = 0.25):
    out = []
    for i, a in enumerate(points):
        b = points[(i + 1) % len(points)]
        dx, dz = b[0] - a[0], b[1] - a[1]
        length = math.hypot(dx, dz)
        count = max(1, int(math.ceil(length / step)))
        for k in range(count):
            t = k / count
            out.append((a[0] + dx * t, a[1] + dz * t))
    return out


def loop_hits_map_part(name: str, points, r: float = 0.7) -> bool:
    for x, z in loop_points(points):
        if body_hits_named(name, x, z, r):
            return True
    return False


def _plaza_spot(ident: str):
    for spot in C.spots():
        if spot["id"] == ident:
            return spot
    raise AssertionError("missing spot " + ident)


def loop_hits_plinth(points, ident: str) -> bool:
    spot = _plaza_spot(ident)
    reach = PLINTH_HALF + BODY
    for x, z in loop_points(points):
        if abs(x - spot["x"]) <= reach and abs(z - spot["z"]) <= reach:
            return True
    return False


def loop_min_find_distance(points, zone: str, ident: str | None = None) -> tuple[float, str]:
    best = (1e9, "")
    for spot in C.spots():
        if spot["zone"] != zone:
            continue
        if ident is not None and spot["id"] != ident:
            continue
        for x, z in loop_points(points):
            d = math.hypot(x - spot["x"], z - spot["z"])
            if d < best[0]:
                best = (d, spot["id"])
    return best


def loop_hits_queue_posts(points) -> bool:
    reach = 0.09 + 0.7
    for x, z in loop_points(points):
        for px, pz in QUEUE_POSTS:
            if abs(x - px) <= reach and abs(z - pz) <= reach:
                return True
    return False


def floor_top(x: float, z: float) -> float | None:
    best = None
    for p in C.map_parts():
        if not p.get("cc"):
            continue
        if abs(p["p"][0] - x) > max(p["s"][0], p["s"][2]) / 2 + 8:
            continue
        if abs(p["p"][2] - z) > max(p["s"][0], p["s"][2]) / 2 + 8:
            continue
        for top in C._top_hits(p, x, z):
            if -1.0 <= top <= 10.0 and (best is None or top > best):
                best = top
    return best


def loop_hits_find_ground(points, zone: str) -> bool:
    for spot in C.spots():
        if spot["zone"] != zone:
            continue
        for x, z in loop_points(points):
            if abs(x - spot["x"]) <= 4.0 and abs(z - spot["z"]) <= 4.0:
                return True
    return False


def check_round(n: int) -> None:
    town_beta = BETA / "server/TownFolk.luau"
    town_map = MAP / "Server/TownFolk.luau"
    assert text(town_beta) == text(town_map), "BETA and map TownFolk copies must match"
    rows, loops = folk(town_beta)
    toby = loops["walker_one"]
    rowe = loops["walker_two"]

    if n == 1:
        s = rows["well_keeper"]
        assert not point_inside_named("PlazaWellHead", s["x"], s["z"]), "Sedge seat is inside the solid PlazaWellHead"
    elif n == 2:
        s = rows["well_keeper"]
        assert not point_inside_named("PlazaWellHead", s["look_x"], s["look_z"]), "Sedge look target is inside the solid PlazaWellHead"
    elif n == 3:
        s = rows["queue_one"]
        assert not body_hits_named("PlazaWellHead", s["x"], s["z"], 1.5), "Ida seat clips the solid PlazaWellHead"
    elif n == 4:
        s = rows["queue_two"]
        assert not body_hits_named("Forge_Mass", s["x"], s["z"], 0.5), "Nell seat is inside the solid Forge_Mass"
    elif n == 5:
        s = rows["sweeper"]
        assert not body_hits_named("Forge_Mass", s["x"], s["z"], 0.5), "Pip seat is inside the solid Forge_Mass"
    elif n == 6:
        floors = [floor_top(x, z) for x, z in rowe]
        assert all(f is not None and f <= 0.2 for f in floors), "Rowe waypoint floor is raised: " + str(floors)
    elif n == 7:
        assert not loop_hits_map_part("Dais", rowe, 0.7), "Rowe loop clips the solid Dais"
    elif n == 8:
        assert not loop_hits_plinth(rowe, "bess"), "Rowe loop clips Bess find plinth"
    elif n == 9:
        assert not loop_hits_plinth(rowe, "ivo"), "Rowe loop clips Ivo find plinth"
    elif n == 10:
        assert not loop_hits_plinth(rowe, "lune"), "Rowe loop clips Lune find plinth"
    elif n == 11:
        assert not loop_hits_plinth(rowe, "greta"), "Rowe loop clips Greta find plinth"
    elif n == 12:
        best, ident = loop_min_find_distance(rowe, "plaza")
        assert best >= MEET_RADIUS, f"Rowe loop enters the 14-stud meet radius of {ident} at {best:.2f}"
    elif n == 13:
        assert not loop_hits_queue_posts(toby), "Toby loop hits solid Clutter queue rail posts"
    elif n == 14:
        assert not any(point_inside_named("Brazier", x, z) for x, z in toby), "Toby waypoint is inside the solid Brazier"
    elif n == 15:
        assert not loop_hits_map_part("Brazier", toby, 0.7), "Toby loop segment passes through the solid Brazier"
    elif n == 16:
        floors = [floor_top(x, z) for x, z in toby]
        assert all(f is not None for f in floors), "Toby waypoint has no floor: " + str(floors)
        assert max(floors) <= 0.2 and max(floors) - min(floors) <= 0.15, "Toby waypoint floor is uneven: " + str(floors)
    elif n == 17:
        best, ident = loop_min_find_distance(toby, "cutting", "tove")
        assert best >= MEET_RADIUS, f"Toby loop enters Tove meet radius at {best:.2f}"
    elif n == 18:
        best, ident = loop_min_find_distance(toby, "cutting", "pippa")
        assert best >= MEET_RADIUS, f"Toby loop enters Pippa meet radius at {best:.2f}"
    elif n == 19:
        best, ident = loop_min_find_distance(toby, "cutting", "mica")
        assert best >= MEET_RADIUS, f"Toby loop enters Mica meet radius at {best:.2f}"
    elif n == 20:
        assert not loop_hits_find_ground(rowe, "plaza"), "Rowe loop crosses plaza find ground pads"
    else:
        raise AssertionError("unknown round " + str(n))
