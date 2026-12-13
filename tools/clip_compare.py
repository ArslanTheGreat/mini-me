#!/usr/bin/env python3
"""Put a captured game clip beside the owner's reference clip, frame for frame.

python3 tools/clip_compare.py --game captures/move.mp4 --ref clips/8865.mp4 \
    --out captures/compare/move-side.png --frames 8

Pulls N frames spread evenly across each clip and lays them out as two rows:
game on top, reference below, each pair in the same column.
"""
import argparse, os, shutil, subprocess, sys, tempfile


def ffmpeg_bin():
    return os.environ.get("FFMPEG") or shutil.which("ffmpeg") or "ffmpeg"


def duration(path, ff):
    out = subprocess.run([ff, "-hide_banner", "-i", path], capture_output=True, text=True).stderr
    for line in out.splitlines():
        if "Duration:" in line:
            stamp = line.split("Duration:")[1].split(",")[0].strip()
            h, m, s = stamp.split(":")
            return float(h) * 3600 + float(m) * 60 + float(s)
    raise SystemExit(f"could not read a duration from {path}")


def frames(path, count, outdir, tag, ff, width=320):
    dur = duration(path, ff)
    step = max(dur / count, 0.001)
    paths = []
    for i in range(count):
        seek = min(step * i + step / 2, max(dur - 0.05, 0))
        target = os.path.join(outdir, f"{tag}-{i:02d}.png")
        subprocess.run([ff, "-y", "-hide_banner", "-loglevel", "error", "-ss", f"{seek:.3f}",
                        "-i", path, "-frames:v", "1", "-vf", f"scale={width}:-2", target], check=False)
        if os.path.exists(target):
            paths.append(target)
    if not paths:
        raise SystemExit(f"no frames came out of {path}")
    return paths


def tile(rows, out, ff, count):
    args = [ff, "-y", "-hide_banner", "-loglevel", "error"]
    for row in rows:
        for p in row:
            args += ["-i", p]
    layout = "|".join(f"{(i % count) * 320}_{(i // count) * 240}" for i in range(len(rows) * count))
    inputs = "".join(f"[{i}:v]" for i in range(len(rows) * count))
    filt = f"{inputs}xstack=inputs={len(rows) * count}:layout={layout}:fill=black"
    args += ["-filter_complex", filt, "-frames:v", "1", out]
    subprocess.run(args, check=False)
    if not os.path.exists(out):
        raise SystemExit("the comparison picture was not written")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--game", required=True)
    ap.add_argument("--ref", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--frames", type=int, default=8)
    a = ap.parse_args()
    ff = ffmpeg_bin()
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        top = frames(a.game, a.frames, td, "game", ff)
        bottom = frames(a.ref, a.frames, td, "ref", ff)
        n = min(len(top), len(bottom))
        if n == 0:
            raise SystemExit("one of the clips gave no frames")
        tile([top[:n], bottom[:n]], a.out, ff, n)
    print(a.out)
    print(f"{n} frames per row - game on top, reference below")


if __name__ == "__main__":
    sys.exit(main())
