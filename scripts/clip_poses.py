#!/usr/bin/env python3
"""Turn a gameplay clip into a spec a Blender animation can be built from: a contact sheet, a
timing table, and the numbers that matter - one move at a time.

A clip gives us the timing and the pose order. It does not give us joint angles: the picture is a flat
view of a rig we do not have, so an angle read from it would be a guess dressed as a number.

Three things make the measurement honest on a real phone clip:
  * a CUT is not a swing. A cut changes most of the picture at once. Any frame where 55% or more of the
    full frame changes is recorded as a cut, the measurement is reset there, and it can never be a
    contact. Cuts are printed as their own list.
  * burned-in text is not a limb. By default the motion is measured in the middle band of the frame -
    the middle 60% of the height and the middle 80% of the width - so subtitles, a progress bar and a
    watermark are outside the measurement. `--band h:w` changes it.
  * one swing at a time. `--segment 14.0:15.2` reports one move's length, chamber, contact and follow
    inside that time range, and says so if a cut falls inside it.

Usage:
    python3 scripts/clip_poses.py --frames <folder of png/jpg> --fps 30 --name seraph [--segment 14.0:15.2]
    python3 scripts/clip_poses.py --mp4 <clip.mp4> --fps 30 --name seraph --segment 14.0:15.2

A frame folder is the normal input here: this workspace has no ffmpeg. With ffmpeg installed, `--mp4`
samples the clip at `--fps` into a temporary folder first.

Writes, under `captures/clips/<name>/`: frames.png, timing.md, numbers.json. The exits: 0 when it
measured motion, 3 when it found no motion (a still clip is a result, not an error, but it must not pass
as a spec), 2 when the input is missing.
"""
from __future__ import annotations

import argparse
import json
import re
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
CUT_SHARE = 0.55       # this share of the full frame changing at once is a cut, not a limb
PIXEL_CHANGE = 25      # grey levels: a pixel moved by less than this has not changed scene
BAND = (0.6, 0.8)      # middle 60% of the height, middle 80% of the width

LABELS = ("idle", "windup start", "windup peak", "strike start", "contact", "follow", "recover", "loop")

NOT_MEASURED = (
    "joint angles: the clip is a flat picture of a rig we do not have, so no shoulder, elbow or wrist angle is claimed",
    "depth: a 2D centroid cannot say how far the limb moved toward or away from the camera",
    "intent: the labels come from shape change only, so a person confirms them against the contact sheet",
)


def natural_key(path: Path):
    return [int(part) if part.isdigit() else part.lower() for part in re.split(r"(\d+)", path.name)]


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


def band_of(frame: np.ndarray, band: tuple[float, float]) -> np.ndarray:
    """The middle band: text and bars live at the edges, a limb crosses the middle."""
    h, w = frame.shape
    y0 = int(round(h * (1 - band[0]) / 2))
    x0 = int(round(w * (1 - band[1]) / 2))
    return frame[y0:h - y0, x0:w - x0]


def measure(frames: list[np.ndarray], band: tuple[float, float] = BAND) -> list[dict]:
    """Cut share on the full frame, motion inside the band. A cut resets the motion."""
    series: list[dict] = []
    prev = None
    x = y = None
    for i, frame in enumerate(frames):
        if prev is None:
            series.append({"frame": 0, "x": 0.0, "y": 0.0, "dx": 0.0, "dy": 0.0, "speed": 0.0,
                           "energy": 0.0, "changed": 0.0, "cut_share": 0.0, "cut": False})
            prev, x, y = frame, None, None
            continue
        cut_share = float((np.abs(frame - prev) > PIXEL_CHANGE).mean())
        cut = cut_share >= CUT_SHARE
        region, before = band_of(frame, band), band_of(prev, band)
        diff = np.abs(region - before)
        weight = diff * (region / 255.0)          # brightest moving region: movement times light
        total = float(weight.sum())
        changed = float((diff > PIXEL_CHANGE).mean())
        energy = float(diff.mean())
        if cut or total <= 1e-6:
            series.append({"frame": i, "x": 0.0, "y": 0.0, "dx": 0.0, "dy": 0.0, "speed": 0.0,
                           "energy": energy, "changed": changed, "cut_share": cut_share, "cut": cut})
            if cut:
                x = y = None                       # a cut resets the measurement
            prev = frame
            continue
        ys, xs = np.indices(weight.shape, dtype=np.float32)
        cx = float((weight * xs).sum() / total)
        cy = float((weight * ys).sum() / total)
        if x is None:
            dx = dy = 0.0
        else:
            dx, dy = cx - x, cy - y
        series.append({"frame": i, "x": cx, "y": cy, "dx": dx, "dy": dy,
                       "speed": float(np.hypot(dx, dy)), "energy": energy, "changed": changed,
                       "cut_share": cut_share, "cut": False})
        x, y = cx, cy
        prev = frame
    return series


def motion_rows(series: list[dict], start: int, end: int) -> list[dict]:
    return [r for r in series[start:end + 1] if not r["cut"]]


def turnarounds(rows: list[dict], spike: int) -> tuple[int | None, int | None, str]:
    axis = "dx" if sum(abs(r["dx"]) for r in rows) >= sum(abs(r["dy"]) for r in rows) else "dy"
    turns = []
    for i in range(1, len(rows) - 1):
        a, b = rows[i][axis], rows[i + 1][axis]
        if abs(a) >= TURN and abs(b) >= TURN and (a > 0) != (b > 0):
            turns.append((rows[i]["frame"], abs(a) + abs(b)))
    before = [t for t in turns if t[0] < spike]
    after = [t for t in turns if t[0] > spike]
    chamber = max(before, key=lambda t: t[1])[0] if before else None
    follow = max(after, key=lambda t: t[1])[0] if after else None
    return chamber, follow, axis


def first_rise(rows: list[dict], peak: float, low: int, high: int, share: float) -> int | None:
    for row in rows:
        if low <= row["frame"] <= high and row["energy"] >= peak * share:
            return row["frame"]
    return None


def boundaries(rows: list[dict], spike: int, chamber: int | None, follow: int | None,
               first: int, last: int) -> list[dict]:
    peak = max(max(r["energy"] for r in rows), 1e-6)
    out = [{"frame": first, "label": "idle", "why": "first frame of the measured range"}]
    rise = first_rise(rows, peak, first + 1, (chamber or spike), 0.15)
    if rise is not None and rise != first:
        out.append({"frame": rise, "label": "windup start", "why": "motion first passes 15% of its peak"})
    if chamber is not None:
        out.append({"frame": chamber, "label": "windup peak",
                    "why": "the main axis of motion turns around before the spike"})
    strike = first_rise(rows, peak, (chamber or first) + 1, spike, 0.6)
    if strike is not None and strike != spike:
        out.append({"frame": strike, "label": "strike start",
                    "why": "motion passes 60% of its peak, going into the spike"})
    out.append({"frame": spike, "label": "contact", "why": "biggest frame change in the band: the likely contact"})
    if follow is not None:
        out.append({"frame": follow, "label": "follow", "why": "the main axis turns around after the spike"})
        stop = next((r["frame"] for r in rows if r["frame"] > follow and r["energy"] < peak * 0.15), None)
        if stop is not None and stop != last:
            out.append({"frame": stop, "label": "recover", "why": "motion falls under 15% of its peak"})
    out.append({"frame": last, "label": "loop", "why": "last frame of the measured range"})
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
        draw.text((x + 2, y + h + 1), f"{i}" + (f" {marks[i]}" if i in marks else ""), fill=(235, 226, 200))
    dest.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(dest)
    return width, height


def timing_markdown(name: str, fps: float, cuts: list[int], reports: list[dict]) -> str:
    lines = [f"# {name}: timing, from shape change only", "",
             "Every label here is a **suggestion**. The tool cannot know intent; it marks where the motion",
             "starts, turns around and stops. Look at `frames.png` and confirm or rename each row.", "",
             f"Rate: {fps:g} frames a second. Time is the frame divided by the rate.", "",
             "Cuts, which are not moves: " + (", ".join(f"{c} ({c / fps:.2f} s)" for c in cuts) if cuts else "none") + ".",
             "A cut changes most of the frame at once; the measurement is reset there and it is never a contact.", ""]
    moving = [r for r in reports if r["motion_found"]]
    if not moving:
        lines += ["**No motion found in this clip.** Every frame in the measured range is the same picture,",
                  "or the motion is too small to measure. There is no contact, no windup and no follow to",
                  "report, and none is guessed.", ""]
        return "\n".join(lines) + "\n"
    for rep in moving:
        chamber = "not found" if rep["chamber"] is None else f"frame {rep['chamber']['frame']} ({rep['chamber']['time_s']:.3f} s)"
        contact = f"frame {rep['contact']['frame']} ({rep['contact']['time_s']:.3f} s)"
        follow = "not found" if rep["follow_end"] is None else f"frame {rep['follow_end']['frame']} ({rep['follow_end']['time_s']:.3f} s)"
        lines += [f"## {rep['start_s']:.2f} to {rep['end_s']:.2f} s: {rep['frames']} frames, {rep['seconds']:.2f} s",
                  "", f"- chamber (likely windup peak): {chamber}",
                  f"- contact (likely): {contact}, biggest change {rep['energy_peak']:.2f}",
                  f"- end of follow: {follow}", ""]
        lines += ["| frame | time (s) | label (suggested) | why |", "| --- | --- | --- | --- |"]
        for row in rep["table"]:
            lines.append(f"| {row['frame']} | {row['frame'] / fps:.3f} | {row['label']} | {row['why']} |")
        if rep["cuts"]:
            lines.append("")
            lines.append(f"A cut falls inside this range: {rep['cuts']}. The numbers avoid it.")
        lines.append("")
    lines += ["No joint angle is measured or claimed. The numbers are screen positions of the brightest",
              "moving region, in the middle band of a scaled frame, not a rig."]
    return "\n".join(lines) + "\n"


def parse_segment(text: str) -> tuple[float, float]:
    start, _, end = text.partition(":")
    return float(start), float(end)


def probe_mp4(path: Path) -> Path:
    if not shutil.which("ffmpeg"):
        print("ffmpeg is not here, so this tool reads a frame folder: pass --frames <folder>.")
        raise SystemExit(2)
    work = Path(tempfile.mkdtemp(prefix="clip-"))
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(path),
                    "-vsync", "0", str(work / "f%05d.png")], check=True)
    return work


def segment_report(series: list[dict], fps: float, start_s: float, end_s: float,
                   frame_limit: int) -> dict:
    first = max(0, int(round(start_s * fps)))
    last = min(frame_limit - 1, int(round(end_s * fps)))
    rows = motion_rows(series, first, last)
    cuts = [r["frame"] for r in series[first:last + 1] if r["cut"]]
    report = {"start_s": start_s, "end_s": end_s, "first_frame": first, "last_frame": last,
              "frames": last - first + 1, "seconds": round((last - first + 1) / fps, 3),
              "cuts": cuts, "chamber": None, "contact": None, "follow_end": None, "table": []}
    if not rows or max(r.get("energy", 0.0) for r in rows) < MIN_SPEED:
        report["motion_found"] = False
        return report
    report["motion_found"] = True
    spike = max(rows, key=lambda r: r["energy"])["frame"]
    chamber, follow, axis = turnarounds(rows, spike)
    table = boundaries(rows, spike, chamber, follow, first, last)
    report.update({
        "axis": axis,
        "energy_peak": round(max(r["energy"] for r in rows), 3),
        "contact": {"frame": spike, "time_s": round(spike / fps, 3),
                    "how": "biggest frame change in the band: the likely contact"},
        "chamber": None if chamber is None else {"frame": chamber, "time_s": round(chamber / fps, 3)},
        "follow_end": None if follow is None else {"frame": follow, "time_s": round(follow / fps, 3)},
        "table": table,
    })
    return report


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Turn a clip into a contact sheet, a timing table and the numbers.")
    ap.add_argument("--frames", type=Path, help="folder of png/jpg frames, already sampled")
    ap.add_argument("--mp4", type=Path, help="a video clip; needs ffmpeg, which this workspace does not have")
    ap.add_argument("--fps", type=float, default=10.0, help="frames a second, for the time column (default 10)")
    ap.add_argument("--band", default="0.6:0.8",
                    help="middle band measured, as height:width shares (default 0.6:0.8)")
    ap.add_argument("--segment", action="append", default=[],
                    help="seconds to measure, start:end, repeatable; outside a segment nothing is measured")
    ap.add_argument("--name", help="clip name, used for the output folder")
    ap.add_argument("--out", type=Path, default=CAPTURES, help="where captures/clips/<name>/ goes")
    args = ap.parse_args(argv)

    band = parse_segment(args.band)
    segments = [parse_segment(s) for s in args.segment]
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

    series = measure(frames, band)
    cuts = [r["frame"] for r in series if r["cut"]]
    dest = args.out / name
    dest.mkdir(parents=True, exist_ok=True)
    print(f"[clip] {name}: {len(frames)} frames at {args.fps:g} fps = {len(frames) / args.fps:.2f} s")
    print(f"[clip] measured in the middle band {band[0]:g} x {band[1]:g} of the frame, so burned-in text is out")
    if cuts:
        print(f"[clip] cuts, not moves ({len(cuts)}): " +
              ", ".join(f"{c} ({c / args.fps:.2f} s)" for c in cuts))
    else:
        print("[clip] cuts: none")

    reports = [segment_report(series, args.fps, a, b, len(frames)) for a, b in segments] if segments else []
    if not reports:
        reports = [segment_report(series, args.fps, 0.0, (len(frames) - 1) / args.fps, len(frames))]
    marks = {r["frame"]: r["label"] for rep in reports for r in rep["table"]}
    for cut in cuts:
        marks.setdefault(cut, "cut")
    w, h = sheet(frames, marks, dest / "frames.png")

    peak = max((r["energy_peak"] for r in reports if r["motion_found"]), default=0.0)
    numbers = {
        "clip": name, "source": str(folder), "fps": args.fps, "frames": len(frames),
        "seconds": round(len(frames) / args.fps, 3),
        "band": {"height": band[0], "width": band[1]},
        "sheet": f"captures/clips/{name}/frames.png", "sheet_size": [w, h],
        "motion_found": any(r["motion_found"] for r in reports),
        "energy_peak": peak,
        "cuts": cuts,
        "segments": [{k: v for k, v in r.items() if k != "table"} for r in reports],
        "not_measured": list(NOT_MEASURED),
    }
    for key in ("contact", "chamber", "follow_end", "table"):
        numbers[key] = reports[0].get(key) if len(reports) == 1 else None
    if len(reports) == 1 and reports[0]["motion_found"]:
        numbers["axis"] = reports[0].get("axis")

    (dest / "numbers.json").write_text(json.dumps(numbers, indent=2) + "\n", encoding="utf-8")
    (dest / "timing.md").write_text(timing_markdown(name, args.fps, cuts, reports), encoding="utf-8")

    if not any(r["motion_found"] for r in reports):
        print("[clip] no motion found: every frame in the measured range is the same picture, or the motion "
              f"is under {MIN_SPEED} grey levels of change. No contact, no turnaround, no numbers.")
        print(f"[clip] wrote {dest}/frames.png, timing.md, numbers.json")
        return 3

    for rep in reports:
        span = f"{rep['start_s']:.2f} to {rep['end_s']:.2f} s"
        if not rep["motion_found"]:
            print(f"[clip] {span}: no motion found, so no numbers. I do not guess a contact.")
            continue
        print(f"[clip] {span}: {rep['frames']} frames, {rep['seconds']:.2f} s")
        print(f"[clip]   chamber (likely windup peak): " + (
            "not found - the motion never turns around before the spike. I do not guess one."
            if rep["chamber"] is None else
            f"frame {rep['chamber']['frame']} ({rep['chamber']['time_s']:.3f} s)"))
        print(f"[clip]   contact (likely): frame {rep['contact']['frame']} ({rep['contact']['time_s']:.3f} s), "
              f"change {rep['energy_peak']:.2f}")
        print(f"[clip]   end of follow: " + (
            "not found - the motion never turns back after the spike."
            if rep["follow_end"] is None else
            f"frame {rep['follow_end']['frame']} ({rep['follow_end']['time_s']:.3f} s)"))
        if rep["cuts"]:
            print(f"[clip]   cut inside the range: {rep['cuts']}. The numbers avoid it; check the sheet.")
        for row in rep["table"]:
            print(f"       frame {row['frame']:4d}  {row['frame'] / args.fps:6.3f} s  {row['label']:<12} {row['why']}")
    print("[clip] each label above is a suggestion: look at frames.png and confirm or rename it")
    print(f"[clip] not measured: {NOT_MEASURED[0]}")
    print(f"[clip] wrote {dest}/frames.png ({w} x {h}), timing.md, numbers.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
