"""Shared reads for Card Audit Pass 56: card lane cleanup and consistency."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects/hidden-gems-beta/src/shared/CardArt.luau"
MAP_ART = ROOT / "projects/hidden-gems/Shared/CardArt.luau"
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects/hidden-gems/Client/GirlCardsClient.luau"
COMP = ROOT / "projects/hidden-gems-beta/src/client/GirlCompanions.luau"
MAP_COMP = ROOT / "projects/hidden-gems/Client/GirlCompanions.luau"
SERVER = ROOT / "projects/hidden-gems-beta/src/server/GirlCards.luau"
MAP_SERVER = ROOT / "projects/hidden-gems/Server/GirlCards.luau"
TRUTH = ROOT / "projects/hidden-gems-beta/src/server/FindTruth.luau"
MAP_TRUTH = ROOT / "projects/hidden-gems/Server/FindTruth.luau"
GROUND = ROOT / "projects/hidden-gems-beta/src/server/FindGround.luau"
MAP_GROUND = ROOT / "projects/hidden-gems/Server/FindGround.luau"
FILES = [ART, CLIENT, COMP, SERVER, TRUTH, GROUND]
PAIRS = [(ART, MAP_ART), (CLIENT, MAP_CLIENT), (COMP, MAP_COMP), (SERVER, MAP_SERVER), (TRUTH, MAP_TRUTH), (GROUND, MAP_GROUND)]


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def between(src: str, start: str, end: str) -> str:
    return src[src.index(start):src.index(end)]


def assert_mirrors(test) -> None:
    for m in FILES:
        pair = next(b for a, b in PAIRS if a == m)
        test.assertEqual(read(m), read(pair), f"{m.name} BETA/map copies differ")


def uncalled_helpers(src: str) -> list[str]:
    code = "\n".join(line.split("--")[0] for line in src.splitlines())
    bad = []
    for m in re.finditer(r"^\s*local function (\w+)", code, re.M):
        name = m.group(1)
        refs = len(re.findall(r"\b" + re.escape(name) + r"\b", code)) - 1
        if refs <= 0:
            bad.append(name)
    return bad


_CONST_RE = re.compile(r"^local\s+([A-Z][A-Z0-9_]*)\s*=\s*([^\n]+)$", re.M)


def consts(src: str) -> dict[str, float]:
    raw = {m.group(1): m.group(2).strip() for m in _CONST_RE.finditer(src)}
    out: dict[str, float] = {}

    def value(name: str, seen=None) -> float:
        if name in out:
            return out[name]
        seen = set() if seen is None else seen
        assert name in raw, name
        assert name not in seen, name
        expr = raw[name]
        for ident in sorted(set(re.findall(r"\b[A-Z][A-Z0-9_]*\b", expr)), key=len, reverse=True):
            expr = re.sub(r"\b" + ident + r"\b", repr(value(ident, seen | {name})), expr)
        expr = expr.replace("math.sqrt", "sqrt").replace("*", "*")
        out[name] = float(eval(expr, {"__builtins__": {}}, {"sqrt": __import__("math").sqrt}))
        return out[name]

    for name in raw:
        try:
            value(name)
        except Exception:
            pass
    return out


def expr_value(src: str, expr: str) -> float:
    cs = consts(src)
    expr = expr.strip()
    for ident in sorted(cs, key=len, reverse=True):
        expr = re.sub(r"\b" + ident + r"\b", repr(cs[ident]), expr)
    expr = expr.replace("math.sqrt", "sqrt")
    return float(eval(expr, {"__builtins__": {}}, {"sqrt": __import__("math").sqrt}))
