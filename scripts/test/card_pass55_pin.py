"""Shared reads for Card Audit Pass 55: find plinths, ground slabs, crests and unlock glow."""
from __future__ import annotations

import functools
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass54_pin import (
    ROSTER, MAP_ROSTER, GROUND, TREE, ABOVE, MINE, map_parts, _inside, floor_at, zone_bases,
)

ROOT = Path(__file__).resolve().parents[2]
SERVER = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "GirlCards.luau"
MAP_SERVER = ROOT / "projects" / "hidden-gems" / "Server" / "GirlCards.luau"
TRUTH = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FindTruth.luau"
MAP_TRUTH = ROOT / "projects" / "hidden-gems" / "Server" / "FindTruth.luau"
GROUND_SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FindGround.luau"
MAP_GROUND_SRC = ROOT / "projects" / "hidden-gems" / "Server" / "FindGround.luau"

CUTTING = [s for s in GROUND if s["zone"] == "cutting"]
BENCH_X, BENCH_Z = 4148.0, 764.0
BENCH_HX, BENCH_HZ = 2.6, 1.7


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def mirror(test, a: Path, b: Path) -> None:
    test.assertEqual(read(a), read(b), f"{a.name} BETA/map copies differ")


def _consts(src: str) -> dict[str, str]:
    out = {}
    for m in re.finditer(r"^local\s+([A-Z][A-Z0-9_]*)\s*=\s*([^\n]+)$", src, re.M):
        out[m.group(1)] = m.group(2).strip()
    return out


def _resolve(src: str, expr: str, seen=None) -> float:
    expr = expr.strip()
    seen = set() if seen is None else seen
    consts = _consts(src)
    for name in sorted(set(re.findall(r"\b[A-Z][A-Z0-9_]*\b", expr)), key=len, reverse=True):
        if name not in consts:
            raise KeyError(name)
        if name in seen:
            raise ValueError("recursive constant " + name)
        value = _resolve(src, consts[name], seen | {name})
        expr = re.sub(r"\b" + name + r"\b", repr(value), expr)
    expr = re.sub(r"\bmath\.sqrt\b", "sqrt", expr)
    if not re.fullmatch(r"(?:[0-9eE+\-*/().\s]|sqrt)+", expr):
        raise ValueError("unsafe expression " + expr)
    return float(eval(expr, {"__builtins__": {}}, {"sqrt": math.sqrt}))


def _one(src: str, pattern: str) -> float:
    m = re.search(pattern, src, re.S)
    if not m:
        raise AssertionError("pattern not found: " + pattern)
    return _resolve(src, m.group(1))


def _vec3(src: str, pattern: str) -> tuple[float, float, float]:
    m = re.search(pattern, src, re.S)
    if not m:
        raise AssertionError("pattern not found: " + pattern)
    return tuple(_resolve(src, m.group(i)) for i in (1, 2, 3))


def meet_radius(src: str) -> float:
    return _one(src, r"local MEET_RADIUS\s*=\s*([^\n]+)")


def girl_plinth_size(src: str) -> tuple[float, float, float]:
    return _vec3(src, r"plinth\.Size\s*=\s*Vector3\.new\(([^,]+),\s*([^,]+),\s*([^)]+)\)")


def girl_plinth_cf(src: str) -> float:
    return _one(src, r"plinth\.CFrame\s*=\s*CFrame\.new\(pos \+ Vector3\.new\(0,\s*([^,]+),\s*0\)\)")


def girl_ground_size(src: str) -> tuple[float, float, float]:
    return _vec3(src, r"ground\.Size\s*=\s*Vector3\.new\(([^,]+),\s*([^,]+),\s*([^)]+)\)")


def girl_ground_cf(src: str) -> float:
    return _one(src, r"ground\.CFrame\s*=\s*CFrame\.new\(pos \+ Vector3\.new\(0,\s*([^,]+),\s*0\)\)")


def girl_gem_cf(src: str) -> float:
    return _one(src, r"gem\.CFrame\s*=\s*CFrame\.new\(pos \+ Vector3\.new\(0,\s*([^,]+),\s*0\)\)")


def girl_label_offset(src: str) -> float:
    return _one(src, r"billboard\.StudsOffset\s*=\s*Vector3\.new\(0,\s*([^,]+),\s*0\)")


def girl_light_range(src: str) -> float:
    return _one(src, r"light\.Range\s*=\s*([^\n]+)")


def truth_step_size(src: str) -> tuple[float, float, float]:
    return _vec3(src, r"step\.Size\s*=\s*Vector3\.new\(([^,]+),\s*([^,]+),\s*([^)]+)\)")


def _signed_one(src: str, pattern: str) -> float:
    m = re.search(pattern, src, re.S)
    if not m:
        raise AssertionError("pattern not found: " + pattern)
    return _resolve(src, m.group(1) + "(" + m.group(2) + ")")


def truth_step_cf(src: str) -> float:
    return _signed_one(src, r"step\.CFrame\s*=\s*CFrame\.new\(pos\.X,\s*pos\.Y\s*([+-])\s*([^,]+),\s*pos\.Z\)")


def truth_plinth_cf(src: str) -> float:
    return _one(src, r"plinth\.CFrame\s*=\s*CFrame\.new\(pos\.X,\s*pos\.Y\s*\+\s*([^,]+),\s*pos\.Z\)")


def truth_gem_cf(src: str) -> float:
    return _one(src, r"gem\.CFrame\s*=\s*CFrame\.new\(pos\.X,\s*pos\.Y\s*\+\s*([^,]+),\s*pos\.Z\)")


def truth_light_range(src: str) -> float:
    return _one(src, r"light\.Range\s*=\s*([^\n]+)")


def fg_step_cf(src: str) -> float:
    return _signed_one(src, r"step\.CFrame\s*=\s*CFrame\.new\(p\.X,\s*p\.Y\s*([+-])\s*([^,]+),\s*p\.Z\)")


def fg_lip_cf(src: str) -> float:
    return _signed_one(src, r"lip\.CFrame\s*=\s*CFrame\.new\(p\.X \+ sx \* [^,]+,\s*p\.Y\s*([+-])\s*([^,]+),\s*p\.Z\)")


@functools.lru_cache(maxsize=1)
def solid_parts() -> tuple[tuple, ...]:
    out = []
    for p in map_parts():
        name = str(p.get("name", "")).lower()
        if "floor" in name or "patch" in name:
            continue
        r, s, c = p["r"], p["s"], p["p"]
        hx = abs(r[0]) * s[0] / 2 + abs(r[1]) * s[1] / 2 + abs(r[2]) * s[2] / 2
        hy = abs(r[3]) * s[0] / 2 + abs(r[4]) * s[1] / 2 + abs(r[5]) * s[2] / 2
        hz = abs(r[6]) * s[0] / 2 + abs(r[7]) * s[1] / 2 + abs(r[8]) * s[2] / 2
        out.append((p, c[0] - hx, c[0] + hx, c[1] - hy, c[1] + hy, c[2] - hz, c[2] + hz))
    return tuple(out)


@functools.lru_cache(maxsize=1024)
def box_solid_hits(x: float, z: float, half: float, y0: float, y1: float) -> tuple[str, ...]:
    out = []
    x0, x1, z0, z1 = x - half, x + half, z - half, z + half
    for p, px0, px1, py0, py1, pz0, pz1 in solid_parts():
        if px1 <= x0 or px0 >= x1 or pz1 <= z0 or pz0 >= z1 or py1 <= y0 or py0 >= y1:
            continue
        hit = False
        for ix in range(5):
            xx = x0 + 2 * half * ix / 4
            for iz in range(5):
                zz = z0 + 2 * half * iz / 4
                for iy in range(3):
                    yy = y0 + (y1 - y0) * iy / 2
                    if _inside(p, xx, yy, zz):
                        hit = True
                        break
                if hit:
                    break
            if hit:
                break
        if hit:
            out.append(str(p.get("name", "part")) + "@" + str(p.get("path", ""))[-40:])
    return tuple(out)


def ground_box(spot: dict, size: tuple[float, float, float], cf: float) -> tuple[float, float, float, float, float]:
    top = spot["y"] + cf + size[1] / 2
    bottom = top - size[1]
    return size[0] / 2, bottom, top, size[2] / 2, spot["x"]


def ground_hits(src: str, spot: dict) -> tuple[str, ...]:
    size = girl_ground_size(src)
    cf = girl_ground_cf(src)
    top = spot["y"] + cf + size[1] / 2
    bottom = top - size[1]
    half = max(size[0], size[2]) / 2
    # only test the part above the floor; buried volume under the map floor is anchoring
    floor = floor_at(spot["x"], spot["z"])
    y0 = max(bottom, (floor if floor is not None else spot["y"]) - 0.05)
    return box_solid_hits(spot["x"], spot["z"], half, y0, top)


def bench_gap(spot: dict, half: float) -> float:
    gx = max(0.0, abs(spot["x"] - BENCH_X) - half - BENCH_HX)
    gz = max(0.0, abs(spot["z"] - BENCH_Z) - half - BENCH_HZ)
    if gx > 0 and gz > 0:
        return math.hypot(gx, gz)
    return gx + gz


def slabs_overlap(a: dict, b: dict, half: float) -> bool:
    return abs(a["x"] - b["x"]) < 2 * half and abs(a["z"] - b["z"]) < 2 * half and abs(a["y"] - b["y"]) < 1.4
