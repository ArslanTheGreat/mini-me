#!/usr/bin/env python3
"""Turn a folder of PNG frames into the grey PGM form the clip fixture uses - nothing installed.

    python3 tools/png_to_pgm.py scripts/test/fixtures/seraph

Reads every `.png` in the folder with `scripts/clip_poses.py`'s own reader, scales it to 160 wide,
and writes `f001.pgm`, `f002.pgm` ... in the same order as the PNGs. The old PNGs are left in place, so
nothing is lost if the conversion is wrong.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import clip_poses  # noqa: E402


def main(argv: list[str]) -> int:
    folder = Path(argv[1]) if len(argv) > 1 else None
    if not folder or not folder.is_dir():
        print("usage: python3 tools/png_to_pgm.py <folder of png frames>")
        return 2
    pngs = sorted((p for p in folder.iterdir() if p.suffix.lower() == ".png"), key=clip_poses.natural_key)
    if not pngs:
        print(f"no PNG in {folder}")
        return 2
    for i, path in enumerate(pngs, 1):
        width, height, grey = clip_poses.read_frame(path)
        small = clip_poses.scale(width, height, grey)
        out = folder / f"f{i:03d}.pgm"
        out.write_bytes(b"P5\n%d %d\n255\n" % (small["w"], small["h"]) + bytes(small["px"]))
        print(f"{path.name} -> {out.name} ({small['w']} x {small['h']})")
    print(f"[png_to_pgm] {len(pngs)} frames converted in {folder}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
