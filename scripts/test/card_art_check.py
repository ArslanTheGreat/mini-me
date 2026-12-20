#!/usr/bin/env python3
"""Check a folder of dropped card art against the artist contract.

Run: python3 scripts/test/card_art_check.py <folder>
TEST ONLY. Reads the named folder and the roster; writes nothing.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ROSTER = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "Roster.luau"
WANT_W = 132
WANT_H = 200
MAX_BYTES = 512 * 1024
SOF_MARKERS = {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}


def girl_ids() -> list[str]:
    text = ROSTER.read_text(encoding="utf-8")
    match = re.search(r"local ROWS = \{(.*?)\n\}", text, re.S)
    if not match:
        raise RuntimeError("cannot read girl rows from Roster.luau")
    return re.findall(r'^\s*\{\s*"([a-z]+)"', match.group(1), re.M)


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
    ids = girl_ids()
    expected = {f"{girl}.jpg": girl for girl in ids}
    files = sorted((p for p in folder.iterdir() if p.is_file()), key=lambda p: p.name)

    wrong_name: list[str] = []
    for path in files:
        if path.name not in expected:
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
        if size_bytes > MAX_BYTES:
            print(f"TOO LARGE {name}: {size_bytes} bytes, max {MAX_BYTES} bytes (512 KB)")
            too_large.append(name)
            continue
        try:
            width, height = jpeg_size(path.read_bytes())
        except (OSError, ValueError) as exc:
            print(f"NOT IMAGE {name}: {exc}")
            not_image.append(name)
            continue
        bad = False
        if width * WANT_H != height * WANT_W:
            print(f"WRONG ASPECT {name}: {width} x {height}, need 33:50 (0.66)")
            wrong_aspect.append(name)
            bad = True
        if width != WANT_W or height != WANT_H:
            print(f"WRONG SIZE {name}: {width} x {height}, need 132 x 200")
            wrong_size.append(name)
            bad = True
        if not bad:
            print(f"OK {name}: 132 x 200")
            ok.append(name)

    parts = []
    if missing:
        parts.append(f"{len(missing)} missing")
    if wrong_name:
        parts.append(f"{len(wrong_name)} wrong name")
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
    return check(Path(argv[0]))


if __name__ == "__main__":
    raise SystemExit(main())
