#!/usr/bin/env python3
"""Check a folder of dropped card art against the artist contract.

Run: python3 scripts/test/card_art_check.py <folder>
TEST ONLY. Reads the named folder, Roster.luau and CardArt.luau; writes nothing.
"""
from __future__ import annotations

import ast
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ROSTER = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "Roster.luau"
CARDART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
SOF_MARKERS = {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}


def girl_ids() -> list[str]:
    text = ROSTER.read_text(encoding="utf-8")
    match = re.search(r"local ROWS = \{(.*?)\n\}", text, re.S)
    if not match:
        raise RuntimeError("cannot read girl rows from Roster.luau")
    return re.findall(r'^\s*\{\s*"([a-z]+)"', match.group(1), re.M)


def _int_expr(expr: str) -> int:
    node = ast.parse(expr, mode="eval").body

    def ev(n):
        if isinstance(n, ast.Constant) and isinstance(n.value, int):
            return n.value
        if isinstance(n, ast.BinOp) and isinstance(n.op, (ast.Mult, ast.Add, ast.Sub)):
            left, right = ev(n.left), ev(n.right)
            if isinstance(n.op, ast.Mult):
                return left * right
            if isinstance(n.op, ast.Add):
                return left + right
            return left - right
        raise ValueError("not a whole number expression")

    return int(ev(node))


def load_limits() -> tuple[int, int, int]:
    """Read CardArt.W, CardArt.H and CardArt.ART_MAX_BYTES from the real CardArt source."""
    text = CARDART.read_text(encoding="utf-8")
    patterns = {
        "W": r"CardArt\.W = ([^\n]+)",
        "H": r"CardArt\.H = ([^\n]+)",
        "ART_MAX_BYTES": r"CardArt\.ART_MAX_BYTES = ([^\n]+)",
    }
    out = {}
    for key in ("W", "H", "ART_MAX_BYTES"):
        match = re.search(patterns[key], text)
        if not match:
            raise RuntimeError(f"CardArt.{key} is missing from CardArt.luau")
        out[key] = _int_expr(match.group(1).strip())
    return out["W"], out["H"], out["ART_MAX_BYTES"]


def jpeg_size(data: bytes) -> tuple[int, int]:
    """Return (width, height) only for a structurally valid JPEG; raise ValueError otherwise."""
    if len(data) < 4 or data[:2] != b"\xff\xd8":
        raise ValueError("not a JPEG file")
    i = 2
    n = len(data)
    width = height = None
    saw_dqt = False
    while i + 1 < n:
        if data[i] != 0xFF:
            raise ValueError("bad JPEG marker")
        while i < n and data[i] == 0xFF:
            i += 1
        if i >= n:
            raise ValueError("truncated JPEG")
        marker = data[i]
        i += 1
        if marker == 0xD9:
            raise ValueError("JPEG has no image data")
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            continue
        if i + 2 > n:
            raise ValueError("truncated JPEG segment")
        length = int.from_bytes(data[i:i + 2], "big")
        if length < 2 or i + length > n:
            raise ValueError("bad JPEG segment length")
        payload = data[i + 2:i + length]
        if marker == 0xDB:
            saw_dqt = True
        if marker in SOF_MARKERS:
            if len(payload) < 6 or payload[0] != 8:
                raise ValueError("bad JPEG frame header")
            height = int.from_bytes(payload[1:3], "big")
            width = int.from_bytes(payload[3:5], "big")
            components = payload[5]
            if components < 1 or len(payload) < 6 + 3 * components:
                raise ValueError("bad JPEG frame header")
            if width < 1 or height < 1:
                raise ValueError("bad JPEG size")
        if marker == 0xDA:
            if width is None or height is None:
                raise ValueError("JPEG has no frame size")
            if not saw_dqt:
                raise ValueError("JPEG has no quantisation table")
            end = data.find(b"\xff\xd9", i + length)
            if end == -1:
                raise ValueError("truncated JPEG, no end marker")
            if end <= i + length:
                raise ValueError("JPEG has no image data")
            return width, height
        i += length
    raise ValueError("truncated JPEG")


def check(folder: Path) -> int:
    if not folder.is_dir():
        print(f"ERROR folder not found: {folder}")
        print("CARD ART CHECK: FAIL - folder not found")
        return 1
    want_w, want_h, max_bytes = load_limits()
    g = math.gcd(want_w, want_h)
    aspect_text = f"{want_w // g}:{want_h // g} ({want_w / want_h:.2f})"
    size_text = f"{want_w} x {want_h}"
    kb_text = f"{max_bytes // 1024} KB"
    ids = girl_ids()
    expected = {f"{girl}.jpg": girl for girl in ids}
    canonical = {name.casefold(): name for name in expected}
    files = sorted((p for p in folder.iterdir() if p.is_file()), key=lambda p: p.name)

    # Only .jpg files can be girl files. System junk, notes and other extra files are ignored.
    jpg_files = [p for p in files if p.name.casefold().endswith(".jpg")]

    duplicate_case: list[list[str]] = []
    groups: dict[str, list[str]] = {}
    for path in jpg_files:
        groups.setdefault(path.name.casefold(), []).append(path.name)
    for key in sorted(groups):
        names = sorted(groups[key])
        if len(names) > 1:
            keep = canonical.get(key, key)
            print(f"DUPLICATE CASE {' and '.join(names)}: same girl id on Windows; keep only {keep}")
            duplicate_case.append(names)

    wrong_name: list[str] = []
    wrong_case: list[str] = []
    for path in jpg_files:
        if path.name in expected:
            continue
        canon = canonical.get(path.name.casefold())
        if canon is not None and path.name != canon:
            print(f"WRONG CASE {path.name}: must be exactly {canon} (lower case)")
            wrong_case.append(path.name)
        elif canon is None:
            print(f"WRONG NAME {path.name}: expected one of the 43 girl file names like sable.jpg")
            wrong_name.append(path.name)

    missing: list[str] = []
    wrong_aspect: list[str] = []
    wrong_size: list[str] = []
    not_image: list[str] = []
    too_large: list[str] = []
    ok: list[str] = []

    for girl in ids:
        name = f"{girl}.jpg"
        path = folder / name
        if not path.is_file():
            print(f"MISSING {name}: no file for girl id {girl}")
            missing.append(girl)
            continue
        size_bytes = path.stat().st_size
        if size_bytes > max_bytes:
            print(f"TOO LARGE {name}: {size_bytes} bytes, max {max_bytes} bytes ({kb_text})")
            too_large.append(name)
            continue
        try:
            width, height = jpeg_size(path.read_bytes())
        except (OSError, ValueError) as exc:
            print(f"NOT IMAGE {name}: {exc}")
            not_image.append(name)
            continue
        bad = False
        if width * want_h != height * want_w:
            print(f"WRONG ASPECT {name}: {width} x {height}, need {aspect_text}")
            wrong_aspect.append(name)
            bad = True
        if width != want_w or height != want_h:
            print(f"WRONG SIZE {name}: {width} x {height}, need {size_text}")
            wrong_size.append(name)
            bad = True
        if not bad:
            print(f"OK {name}: {size_text}")
            ok.append(name)

    parts = []
    if missing:
        parts.append(f"{len(missing)} missing")
    if wrong_name:
        parts.append(f"{len(wrong_name)} wrong name")
    if wrong_case:
        parts.append(f"{len(wrong_case)} wrong case")
    if duplicate_case:
        parts.append(f"{len(duplicate_case)} duplicate case")
    if wrong_aspect:
        parts.append(f"{len(wrong_aspect)} wrong aspect")
    if wrong_size:
        parts.append(f"{len(wrong_size)} wrong size")
    if too_large:
        parts.append(f"{len(too_large)} too large")
    if not_image:
        parts.append(f"{len(not_image)} not image")
    if not parts:
        print(f"CARD ART CHECK: OK - {len(ok)}/{len(ids)} files ready")
        return 0
    print(f"CARD ART CHECK: FAIL - {len(ids) - len(ok)} of {len(ids)} not ready: " + ", ".join(parts))
    return 1


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        print("Usage: python3 scripts/test/card_art_check.py <folder>")
        print("CARD ART CHECK: FAIL - give one folder path to check")
        return 1
    try:
        return check(Path(argv[0]))
    except Exception as exc:  # pragma: no cover - defensive path
        print(f"ERROR {exc}")
        print("CARD ART CHECK: FAIL - checker could not read the lane constants")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
