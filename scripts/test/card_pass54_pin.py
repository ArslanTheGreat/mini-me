"""Shared reads for Card Audit Pass 54: find spots in Roster.placed() against the map."""
from __future__ import annotations

import functools
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass51_pin import ROSTER, read, mirror, roster_rows

ROOT = Path(__file__).resolve().parents[2]
MAP_ROSTER = ROOT / "projects" / "hidden-gems" / "Shared" / "Roster.luau"
TREE_ROUTE = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "TreeRoute.luau"
ROUTE = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "GreatTreeRoute.luau"
VILLAGE = ROOT / "projects" / "hidden-gems-beta" / "extracted" / "village" / "village-datamodel.json"
SERVER = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "GirlCards.luau"

MINE_ZONES = ("cave", "deep")

# Zone bounds measured from the map modules in the repo:
# street: Clutter corridor (3700,902)-(4300,902) plus the 3680..4040 lantern line;
# plaza: spawn/door/plaza walk area west of the climb junction (Clutter, TravelDoors, RouteScan);
# cutting: RouteScan bench region x 4120..4180, z 736..800;
# tree: GreatTreeRoute deck and bridge span x 4124..4160, z 762..786, y 22.8..40.4.
ZONE_BOUNDS = {
    "street": (3680.0, 4300.0, 878.0, 922.0),
    "plaza": (4010.0, 4104.0, 780.0, 830.0),
    "cutting": (4120.0, 4180.0, 736.0, 800.0),
}
TREE_BOUNDS = (4124.0, 4160.0, 762.0, 786.0)

# GreatTreeRoute surfaces, read from the deck/bridge/hollow calls in the map source.
TREE_SURFACES = {
    "orla": ("deck(4124, 22.8, zLine, 6, 6)", 23.0),
    "brannoc": ("bridge(4127, 22.8, zLine, 4138.5, 22.8, zLine, 2.6)", 22.91),
    "ode": ("deck(4141, 22.8, zLine, 5, 5)", 23.0),
    "sera": ("deck(4160, 33.6, zLine, 9, 9)", 33.8),
    "dora": ('part("Hollow floor", CFrame.new(4160, 33.4, 779)', 33.6),
    "ede": ("deck(4160, 40.2, 762, 7, 7)", 40.4),
}


def zone_bases(path: Path = ROSTER) -> dict[str, tuple[float, float, float]]:
    src = read(path)
    block = src[src.index("Roster.zones = {"):]
    block = block[:block.index("\n}\n")]
    out = {}
    for m in re.finditer(r'(\w+) = \{ name = "[^"]+", base = Vector3\.new\(([-0-9.]+), ([-0-9.]+), ([-0-9.]+)\)', block):
        out[m.group(1)] = (float(m.group(2)), float(m.group(3)), float(m.group(4)))
    return out


def tree_stops(path: Path = TREE_ROUTE) -> dict[str, tuple[float, float, float]]:
    src = read(path)
    out = {}
    for m in re.finditer(r'id = "([a-z]+)".*?pos = Vector3\.new\(([-0-9.]+), ([-0-9.]+), ([-0-9.]+)\)', src):
        out[m.group(1)] = (float(m.group(2)), float(m.group(3)), float(m.group(4)))
    return out


def spots(path: Path = ROSTER) -> list[dict]:
    bases = zone_bases(path)
    stops = tree_stops()
    out = []
    for r in roster_rows():
        slot = int(r["slot"])
        zone = r["zone"]
        if zone == "tree":
            x, y, z = stops[r["id"]]
        else:
            bx, by, bz = bases[zone]
            x = bx + ((slot - 1) % 6) * 5 - 12
            y = by
            z = bz + ((slot - 1) // 6) * 5 - 2
        out.append({"id": r["id"], "zone": zone, "slot": slot, "x": x, "y": y, "z": z})
    return out


ABOVE = [s for s in spots() if s["zone"] not in MINE_ZONES]
GROUND = [s for s in ABOVE if s["zone"] != "tree"]
TREE = [s for s in ABOVE if s["zone"] == "tree"]
MINE = [s for s in spots() if s["zone"] in MINE_ZONES]

MINE_PATH_WORDS = ("workings", "abyss", "mine", "cavern", "seam")


@functools.lru_cache(maxsize=1)
def map_parts() -> tuple[dict, ...]:
    data = json.loads(VILLAGE.read_text(encoding="utf-8"))
    kept = []
    for p in data.get("parts", []):
        if not p.get("cc"):
            continue
        path = str(p.get("path", "")).lower()
        if any(word in path for word in MINE_PATH_WORDS):
            continue
        kept.append(p)
    return tuple(kept)


def _local(part: dict, x: float, y: float, z: float) -> tuple[float, float, float]:
    r = part["r"]
    c = part["p"]
    dx, dy, dz = x - c[0], y - c[1], z - c[2]
    return (
        r[0] * dx + r[3] * dy + r[6] * dz,
        r[1] * dx + r[4] * dy + r[7] * dz,
        r[2] * dx + r[5] * dy + r[8] * dz,
    )


def _top_hits(part: dict, x: float, z: float) -> list[float]:
    r = part["r"]
    c = part["p"]
    s = part["s"]
    dx, dz = x - c[0], z - c[2]
    lx0 = r[0] * dx + r[6] * dz
    ly0 = r[1] * dx + r[7] * dz
    lz0 = r[2] * dx + r[8] * dz
    ax, ay, az = r[3], r[4], r[5]
    if abs(ay) < 1e-9:
        return []
    out = []
    for sy in (s[1] / 2, -s[1] / 2):
        dy = (sy - ly0) / ay
        lx = lx0 + ax * dy
        lz = lz0 + az * dy
        if abs(lx) <= s[0] / 2 + 1e-6 and abs(lz) <= s[2] / 2 + 1e-6:
            out.append(c[1] + dy)
    return out


@functools.lru_cache(maxsize=None)
def floor_at(x: float, z: float) -> float | None:
    best = None
    for p in map_parts():
        if abs(p["p"][0] - x) > max(p["s"][0], p["s"][2]) / 2 + 6 or abs(p["p"][2] - z) > max(p["s"][0], p["s"][2]) / 2 + 6:
            continue
        for top in _top_hits(p, x, z):
            if -1.0 <= top <= 1.0 and (best is None or top > best):
                best = top
    return best


def _inside(part: dict, x: float, y: float, z: float) -> bool:
    lx, ly, lz = _local(part, x, y, z)
    sx, sy, sz = part["s"]
    return abs(lx) <= sx / 2 and abs(ly) <= sy / 2 and abs(lz) <= sz / 2


@functools.lru_cache(maxsize=None)
def solid_hits(x: float, y: float, z: float) -> tuple[str, ...]:
    found = []
    for p in map_parts():
        if abs(p["p"][0] - x) > max(p["s"][0], p["s"][2]) / 2 + 4 or abs(p["p"][2] - z) > max(p["s"][0], p["s"][2]) / 2 + 4:
            continue
        hit = False
        for ox, oz in ((0, 0), (1.3, 0), (-1.3, 0), (0, 1.3), (0, -1.3)):
            for yy in (y + 0.3, y + 1.0, y + 2.0, y + 3.0, y + 4.0, y + 5.0, y + 5.7):
                if _inside(p, x + ox, yy, z + oz):
                    hit = True
                    break
            if hit:
                break
        if hit:
            found.append(str(p.get("name", "part")) + "@" + str(p.get("path", ""))[-40:])
    return tuple(found)


def bench_overlap(spot: dict) -> bool:
    # CuttingHouse plinth is 5.2 x 3.4 at (4148, 764); the find plinth is 2.6 x 2.6.
    return abs(spot["x"] - 4148) < 2.6 + 1.3 and abs(spot["z"] - 764) < 1.7 + 1.3


def door_clear(spot: dict) -> bool:
    for dx, dz in ((4022.0, 802.0), (4022.0, 816.0)):
        if ((spot["x"] - dx) ** 2 + (spot["z"] - dz) ** 2) ** 0.5 < 6.0:
            return False
    return True


def claim_clear(spot: dict) -> bool:
    # Claim.scanSpots starts at x 4210, z 650, with a 20 stud plot footprint.
    return not (4199.0 <= spot["x"] <= 4531.0 and 639.0 <= spot["z"] <= 837.0)


def on_floor(spot: dict, tol: float = 0.25) -> bool:
    floor = floor_at(spot["x"], spot["z"])
    return floor is not None and abs(spot["y"] - floor) <= tol


def walkable(spot: dict) -> bool:
    if not on_floor(spot) or solid_hits(spot["x"], spot["y"], spot["z"]):
        return False
    floor0 = floor_at(spot["x"], spot["z"])
    good = 0
    for ox, oz in ((2.0, 0.0), (-2.0, 0.0), (0.0, 2.0), (0.0, -2.0)):
        floor = floor_at(spot["x"] + ox, spot["z"] + oz)
        if floor is not None and abs(floor - floor0) <= 0.6 and not solid_hits(spot["x"] + ox, floor, spot["z"] + oz):
            good += 1
    return good >= 2


def tree_on_route(spot: dict) -> bool:
    src = read(ROUTE)
    call, top = TREE_SURFACES[spot["id"]]
    return call in src and abs(spot["y"] - top) <= 0.2


def in_zone(spot: dict) -> bool:
    if spot["zone"] == "tree":
        x0, x1, z0, z1 = TREE_BOUNDS
        return x0 <= spot["x"] <= x1 and z0 <= spot["z"] <= z1
    x0, x1, z0, z1 = ZONE_BOUNDS[spot["zone"]]
    return x0 <= spot["x"] <= x1 and z0 <= spot["z"] <= z1


def mine_within_radius() -> bool:
    bases = zone_bases()
    for s in MINE:
        bx, _, bz = bases[s["zone"]]
        if ((s["x"] - bx) ** 2 + (s["z"] - bz) ** 2) ** 0.5 >= 14.0:
            return False
    return True
