#!/usr/bin/env python3
"""Turn a gameplay clip into a spec a Blender animation can be built from: a contact sheet, a
timing table, and the numbers that matter.

A clip gives us the timing and the pose order. It does not give us joint angles: the picture is a flat
view of a rig we do not have, so this tool measures screen motion - where the brightest moving region
is, and when that motion turns around or stops - and it says so. Every label it prints is a
suggestion; a person looks at the contact sheet and confirms it.

Usage:
    python3 scripts/clip_poses.py --frames <folder of png/jpg> [--fps 10] [--name pickaxe-swing]
    python3 scripts/clip_poses.py --mp4 <clip.mp4> --fps 10

A frame folder is the normal input here: this workspace has no ffmpeg, so the tool says one line and
reads frames instead. With ffmpeg installed, `--mp4` samples the clip at `--fps` and writes the frames
to `captures/clips/<name>/src/` first.

Writes, under `captures/clips/<name>/`:
    frames.png   one small picture per frame, labelled, so the whole move is visible at a glance
    timing.md    frame, time, label and the reason for every detected boundary
    numbers.json length in frames and seconds, the spike frame (likely contact), the two turnarounds

Exit code 0 when it measured something, 3 when it found no motion (a still clip is a result, not an
error, but it must not pass as a spec).
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
CAPTURES = ROOT / "captures" / "clips"

SCALE_W = 160          # frames are measured at this width; the sheet uses the same size
TILE_GAP = 4
LABEL_BAR = 14
COLUMNS = 6
MIN_SPEED = 0.6        # scaled pixels per frame: below this, the clip is still
TURN = 0.6             # a direction sign change under this is noise, not a turnaround

LABELS = ("idle", "windup start", "windup peak", "strike start", "contact", "follow", "recover", "loop")

NOT_MEASURED = (
    "joint angles: the clip is a flat picture of a rig we do not have, so no shoulder, elbow or wrist angle is claimed",
    "depth: a 2D centroid cannot say how far the limb moved toward or away from the camera",
    "intent: the labels come from shape change only, so a person confirms them against the contact sheet",
)


def natural_key(path: Path):
    return [int(part) if part.isdigit() else part.lower() for part in __import__("re").split(r"(\d+)", path.name)]


def frames_in(folder: Path) -> list[Path]:
    files = [p for p in folder.iterdir() if p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".bmp"}]
    return sorted(files, key=natural_key)


def load(folder: Path) -> list[np.ndarray]:
    out = []
    for path in frames_in(folder):
        with Image.open(path) as img:
            grey = img.convert("L")
            width = min(SCALE_W, grey.width)
            height = max(1, round(grey.height * width / grey.width))
            out.append(np.asarray(grey.resize((width, height), Image.BILINEAR), dtype=np.float32))
    return out


def measure(frames: list[np.ndarray]) -> list[dict]:
    """Where the brightest moving region is, frame by frame, and how far it went."""
    series = [{"frame": 0, "x": 0.0, "y": 0.0, "dx": 0.0, "dy": 0.0, "speed": 0.0, "changed": 0.0}]
    for i in range(1, len(frames)):
        diff = np.abs(frames[i] - frames[i - 1])
        weight = diff * (frames[i] / 255.0)          # brightest moving region: move weight times light
        total = float(weight.sum())
        changed = float((diff > 12).mean())
        if total <= 1e-6:
            row = {"frame": i, "x": 0.0, "y": 0.0, "dx": 0.0, "dy": 0.0, "speed": 0.0, "changed": changed}
        else:
            ys, xs = np.indices(weight.shape, dtype=np.float32)
            x = float((weight * xs).sum() / total)
            y = float((weight * ys).sum() / total)
            prev = series[-1]
            dx, dy = x - prev["x"], y - prev["y"]
            row = {"frame": i, "x": x, "y": y, "dx": dx, "dy": dy,
                   "speed": float(np.hypot(dx, dy)), "changed": changed}
        series.append(row)
    return series


def turnarounds(series: list[dict], spike: int) -> tuple[int | None, int | None, str]:
    """The frames where motion turns around on its main axis, before and after the spike."""
    axis = "dx" if sum(abs(r["dx"]) for r in series) >= sum(abs(r["dy"]) for r in series) else "dy"
    turns = []
    for i in range(1, len(series) - 1):
        a, b = series[i][axis], series[i + 1][axis]
        if abs(a) >= TURN and abs(b) >= TURN and (a > 0) != (b > 0):
            turns.append((i, abs(a) + abs(b)))
    before = [t for t in turns if t[0] < spike]
    after = [t for t in turns if t[0] > spike]
    chamber = max(before, key=lambda t: t[1])[0] if before else None
    follow = max(after, key=lambda t: t[1])[0] if after else None
    return chamber, follow, axis


def first_rise(series: list[dict], peak: float, start: int, end: int, share: float) -> int | None:
    for row in series[start:end]:
        if row["speed"] >= peak * share:
            return row["frame"]
    return None


def boundaries(series: list[dict], spike: int, chamber: int | None, follow: int | None, last: int) -> list[dict]:
    peak = max(r["speed"] for r in series)
    out = [{"frame": 0, "label": "idle", "why": "first frame: the clip starts here"}]
    rise = first_rise(series, peak, 1, (chamber or spike) + 1, 0.15)
    if rise is not None:
        out.append({"frame": rise, "label": "windup start", "why": "motion first passes 15% of its peak"})
    if chamber is not None:
        out.append({"frame": chamber, "label": "windup peak",
                    "why": "the main axis of motion turns around before the spike"})
    strike = first_rise(series, peak, (chamber or 0) + 1, spike + 1, 0.6)
    if strike is not None and strike != spike:
        out.append({"frame": strike, "label": "strike start", "why": "motion passes 60% of its peak, going into the spike"})
    out.append({"frame": spike, "label": "contact", "why": "biggest motion spike: the likely contact"})
    if follow is not None:
        out.append({"frame": follow, "label": "follow", "why": "the main axis turns around after the spike"})
        stop = next((r["frame"] for r in series[follow + 1:] if r["speed"] < peak * 0.15), None)
        if stop is not None:
            out.append({"frame": stop, "label": "recover", "why": "motion falls under 15% of its peak"})
    out.append({"frame": last, "label": "loop", "why": "last frame: where the clip stops"})
    kept = []
    for row in out:
        if not kept or row["frame"] > kept[-1]["frame"]:
            kept.append(row)
    return kept


def sheet(frames: list[np.ndarray], marks: dict[int, str], dest: Path) -> tuple[int, int]:
    if not frames:
        raise SystemExit("no frames: nothing to draw")
    h, w = frames[0].shape
    rows = (len(frames) + COLUMNS - 1) // COLUMNS
    width = COLUMNS * w + (COLUMNS + 1) * TILE_GAP
    height = rows * (h + LABEL_BAR) + (rows + 1) * TILE_GAP
    canvas = Image.new("RGB", (width, height), (18, 20, 24))
    draw = ImageDraw.Draw(canvas)
    for i, grey in enumerate(frames):
        col, row = i % COLUMNS, i // COLUMNS
        x = TILE_GAP + col * (w + TILE_GAP)
        y = TILE_GAP + row * (h + LABEL_BAR + TILE_GAP)
        canvas.paste(Image.fromarray(grey.astype(np.uint8)).convert("RGB"), (x, y))
        text = f"{i}" + (f" {marks[i]}" if i in marks else "")
        draw.text((x + 2, y + h + 1), text, fill=(235, 226, 200))
    dest.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(dest)
    return width, height


def timing_markdown(name: str, rows: list[dict], fps: float) -> str:
    lines = [f"# {name}: timing, from shape change only", "",
             "Every label here is a **suggestion**. The tool cannot know intent; it marks where the motion",
             "starts, turns around and stops. Look at `frames.png` and confirm or rename each row.", "",
             f"Rate: {fps:g} frames a second. Time is the frame divided by the rate.", "",
             "| frame | time (s) | label (suggested) | why |", "| --- | --- | --- | --- |"]
    for row in rows:
        lines.append(f"| {row['frame']} | {row['frame'] / fps:.2f} | {row['label']} | {row['why']} |")
    lines += ["", "No joint angle is measured or claimed. The numbers are screen positions of the brightest",
              "moving region, in a scaled frame, not a rig."]
    return "\n".join(lines) + "\n"


def probe_mp4(path: Path) -> Path:
    if not shutil.which("ffmpeg"):
        print("ffmpeg is not here, so this tool reads a frame folder: pass --frames <folder>.")
        raise SystemExit(2)
    work = Path(tempfile.mkdtemp(prefix="clip-"))
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(path),
                    "-vsync", "0", str(work / "f%05d.png")], check=True)
    return work


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Turn a clip into a contact sheet, a timing table and the numbers.")
    ap.add_argument("--frames", type=Path, help="folder of png/jpg frames, already sampled")
    ap.add_argument("--mp4", type=Path, help="a video clip; needs ffmpeg, which this workspace does not have")
    ap.add_argument("--fps", type=float, default=10.0, help="frames a second, for the time column (default 10)")
    ap.add_argument("--name", help="clip name, used for the output folder")
    ap.add_argument("--out", type=Path, default=CAPTURES, help="where captures/clips/<name>/ goes")
    args = ap.parse_args(argv)

    folder = args.frames
    if args.mp4:
        folder = probe_mp4(args.mp4)
    if not folder or not folder.is_dir():
        print("no input: pass --frames <folder> (or --mp4 <clip> with ffmpeg installed)")
        return 2
    name = args.name or folder.resolve().name
    frames = load(folder)
    if len(frames) < 2:
        print(f"too few frames in {folder}: {len(frames)}. A timing table needs at least two.")
        return 2

    series = measure(frames)
    peak = max(r["speed"] for r in series)
    dest = args.out / name
    dest.mkdir(parents=True, exist_ok=True)
    print(f"[clip] {name}: {len(frames)} frames at {args.fps:g} fps = {len(frames) / args.fps:.2f} s")

    if peak < MIN_SPEED:
        print("[clip] no motion found: every frame is the same picture, or the motion is under "
              f"{MIN_SPEED} scaled px per frame. No contact, no turnaround, no numbers.")
        sheet(frames, {0: "still"}, dest / "frames.png")
        (dest / "numbers.json").write_text(json.dumps({
            "clip": name, "source": str(folder), "fps": args.fps, "frames": len(frames),
            "seconds": round(len(frames) / args.fps, 3), "motion_found": False,
            "speed_peak": round(peak, 3), "contact": None, "chamber": None, "follow_end": None,
            "not_measured": list(NOT_MEASURED)}, indent=2) + "\n", encoding="utf-8")
        (dest / "timing.md").write_text(timing_markdown(
            name, [{"frame": 0, "label": "idle", "why": "no motion in this clip"}], args.fps), encoding="utf-8")
        print(f"[clip] wrote {dest}/frames.png, timing.md, numbers.json")
        return 3

    spike = max(series, key=lambda r: r["speed"])["frame"]
    chamber, follow, axis = turnarounds(series, spike)
    rows = boundaries(series, spike, chamber, follow, len(frames) - 1)
    w, h = sheet(frames, {r["frame"]: r["label"] for r in rows}, dest / "frames.png")

    numbers = {
        "clip": name,
        "source": str(folder),
        "fps": args.fps,
        "frames": len(frames),
        "seconds": round(len(frames) / args.fps, 3),
        "sheet": f"captures/clips/{name}/frames.png",
        "sheet_size": [w, h],
        "motion_found": True,
        "axis": axis,
        "speed_peak": round(peak, 3),
        "contact": {"frame": spike, "time_s": round(spike / args.fps, 3), "how": "biggest motion spike"},
        "chamber": None if chamber is None else {"frame": chamber, "time_s": round(chamber / args.fps, 3)},
        "follow_end": None if follow is None else {"frame": follow, "time_s": round(follow / args.fps, 3)},
        "table": rows,
        "not_measured": list(NOT_MEASURED),
    }
    (dest / "numbers.json").write_text(json.dumps(numbers, indent=2) + "\n", encoding="utf-8")
    (dest / "timing.md").write_text(timing_markdown(name, rows, args.fps), encoding="utf-8")

    print(f"[clip] contact: frame {spike} ({spike / args.fps:.2f} s), biggest spike {peak:.2f} on the {axis} axis")
    if chamber is None:
        print("[clip] no chamber found: the motion never turns around before the spike. I do not guess one.")
    else:
        print(f"[clip] chamber (likely windup peak): frame {chamber} ({chamber / args.fps:.2f} s)")
    if follow is None:
        print("[clip] no follow turnaround found: the motion never turns back after the spike.")
    else:
        print(f"[clip] end of follow: frame {follow} ({follow / args.fps:.2f} s)")
    print("[clip] timing, suggested labels, a person confirms each row:")
    for row in rows:
        print(f"       frame {row['frame']:4d}  {row['frame'] / args.fps:6.2f} s  {row['label']:<12} {row['why']}")
    print(f"[clip] not measured: {NOT_MEASURED[0]}")
    print(f"[clip] wrote {dest}/frames.png ({w} x {h}), timing.md, numbers.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
