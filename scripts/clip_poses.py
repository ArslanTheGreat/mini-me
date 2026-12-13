#!/usr/bin/env python3
"""Turn a gameplay clip into a spec a Blender animation can be built from: a contact sheet, a
timing table, and the numbers that matter - one move at a time.

Plain Python 3 and nothing else: PGM, PPM and PNG frames are read and the contact sheet is written
with `zlib` and `struct` only. There is no numpy, no PIL, no pip step. A frame it cannot read makes it
stop and name the file - it never guesses.

Three things make the measurement honest on a real phone clip:
  * a CUT is not a swing. A frame where 55% or more of the full frame changes is recorded as a cut, the
    measurement is reset there, and it can never be a contact. Cuts are printed as their own list.
  * burned-in text is not a limb. By default motion is measured in the middle band of the frame - the
    middle 60% of the height and the middle 80% of the width - so subtitles, a name plate and a progress
    bar are outside the measurement. `--band h:w` changes it.
  * one swing at a time. `--segment 14.0:15.2` reports one move's length, chamber, contact and follow
    inside that range, and says so if a cut falls inside it.

Usage:
    python3 scripts/clip_poses.py --frames <folder of pgm/ppm/png> --fps 30 --name seraph \
        --segment 14.0:15.2
    python3 scripts/clip_poses.py --mp4 <clip.mp4> --fps 30 --name seraph --segment 14.0:15.2

Make frames on a machine with ffmpeg:
    ffmpeg -i clip.mp4 -vf fps=30 frames/f%04d.png
    ffmpeg -i clip.mp4 -vf fps=30,format=gray -f image2 frames/f%04d.pgm

Writes, under `captures/clips/<name>/`: frames.png, timing.md, numbers.json. Exits 0 when it measured
motion, 3 when it found no motion, 2 when the input is missing or a frame cannot be read.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import time
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CAPTURES = ROOT / "captures" / "clips"

SCALE_W = 160          # frames are measured at this width; the sheet uses the same size
TILE_GAP = 4
LABEL_BAR = 14
COLUMNS = 6
MIN_SPEED = 0.6        # grey levels of change: below this the clip is still
TURN = 0.45            # scaled px a step must reach, each side of a sign change, to count as a turn
CUT_SHARE = 0.55       # this share of the full frame changing at once is a cut, not a limb
PIXEL_CHANGE = 25      # grey levels: a pixel moved by less than this has not changed scene
BAND = (0.6, 0.8)      # middle 60% of the height, middle 80% of the width
GREY = " .,:;irsXA253hMHGS#9B&@"

LABELS = ("idle", "windup start", "windup peak", "strike start", "contact", "follow", "recover", "loop")

NOT_MEASURED = (
    "joint angles: the clip is a flat picture of a rig we do not have, so no shoulder, elbow or wrist angle is claimed",
    "depth: a 2D centroid cannot say how far the limb moved toward or away from the camera",
    "intent: the labels come from shape change only, so a person confirms them against the contact sheet",
)

# 3 x 5 digits and the few letters the sheet needs. One bit per pixel, five rows each.
FONT = {
    "0": ("111", "101", "101", "101", "111"), "1": ("010", "110", "010", "010", "111"),
    "2": ("111", "001", "111", "100", "111"), "3": ("111", "001", "111", "001", "111"),
    "4": ("101", "101", "111", "001", "001"), "5": ("111", "100", "111", "001", "111"),
    "6": ("111", "100", "111", "101", "111"), "7": ("111", "001", "010", "010", "010"),
    "8": ("111", "101", "111", "101", "111"), "9": ("111", "101", "111", "001", "111"),
    "c": ("000", "011", "100", "100", "011"), "u": ("000", "101", "101", "101", "011"),
    "t": ("010", "111", "010", "010", "001"), "a": ("000", "011", "101", "101", "011"),
    "i": ("010", "000", "010", "010", "010"), "d": ("001", "001", "011", "101", "011"),
    "l": ("100", "100", "100", "100", "110"), "e": ("000", "011", "111", "100", "011"),
    "f": ("011", "100", "110", "100", "100"), "o": ("000", "010", "101", "101", "010"),
    "w": ("000", "101", "101", "111", "101"), "n": ("000", "101", "111", "111", "101"),
    "p": ("000", "110", "101", "110", "100"), "k": ("100", "101", "110", "101", "101"),
    "s": ("000", "011", "010", "110", "011"), "r": ("000", "101", "110", "100", "100"),
    "v": ("000", "101", "101", "101", "010"), "y": ("000", "101", "101", "011", "110"),
    "-": ("000", "000", "111", "000", "000"), ":": ("000", "010", "000", "010", "000"),
    " ": ("000", "000", "000", "000", "000"),
}


class FrameError(Exception):
    """A frame that cannot be read, with the file named."""


def natural_key(path: Path):
    return [int(part) if part.isdigit() else part.lower() for part in re.split(r"(\d+)", path.name)]


def frames_in(folder: Path) -> list[Path]:
    files = [p for p in folder.iterdir() if p.suffix.lower() in {".pgm", ".ppm", ".png"}]
    return sorted(files, key=natural_key)


# ---------------------------------------------------------------- readers: no package, no numpy

def _tokens(raw: bytes) -> tuple[list[str], int]:
    """The ascii header tokens of a netpbm file, and the offset of the first data byte."""
    out, i = [], 0
    while len(out) < 4:
        while i < len(raw) and raw[i:i + 1].isspace():
            i += 1
        if i < len(raw) and raw[i:i + 1] == b"#":
            while i < len(raw) and raw[i:i + 1] not in (b"\n", b"\r"):
                i += 1
            continue
        start = i
        while i < len(raw) and not raw[i:i + 1].isspace():
            i += 1
        if start == i:
            break
        out.append(raw[start:i].decode("ascii"))
    return out, i + 1


def read_netpbm(path: Path) -> tuple[int, int, bytearray]:
    raw = path.read_bytes()
    tokens, at = _tokens(raw)
    if len(tokens) < 4:
        raise FrameError(f"{path}: not a PGM or PPM header")
    magic, width, height, top = tokens[0], int(tokens[1]), int(tokens[2]), int(tokens[3])
    if magic not in ("P2", "P3", "P5", "P6"):
        raise FrameError(f"{path}: {magic} is not a PGM or PPM file")
    channels = 3 if magic in ("P3", "P6") else 1
    size = width * height * channels
    if magic in ("P5", "P6"):
        data = raw[at:at + size]
        if len(data) < size:
            raise FrameError(f"{path}: holds {len(data)} of {size} pixel bytes")
        if top > 255:
            data = bytes(data[0::2])            # 16 bit samples, high byte
    else:
        numbers = raw[at:].split()
        if len(numbers) < size:
            raise FrameError(f"{path}: holds {len(numbers)} of {size} ascii samples")
        scale = 255.0 / max(top, 1)
        data = bytes(min(255, round(int(n) * scale)) for n in numbers[:size])
    if channels == 3:
        grey = bytearray(width * height)
        for i in range(width * height):
            r, g, b = data[3 * i], data[3 * i + 1], data[3 * i + 2]
            grey[i] = (r * 77 + g * 150 + b * 29) >> 8
        return width, height, grey
    return width, height, bytearray(data)


def _paeth(a: int, b: int, c: int) -> int:
    p = a + b - c
    pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
    if pa <= pb and pa <= pc:
        return a
    return b if pb <= pc else c


def read_png(path: Path) -> tuple[int, int, bytearray]:
    raw = path.read_bytes()
    if raw[:8] != b"\x89PNG\r\n\x1a\n":
        raise FrameError(f"{path}: not a PNG file")
    at, idat, header = 8, [], None
    while at + 8 <= len(raw):
        length = struct.unpack(">I", raw[at:at + 4])[0]
        kind = raw[at + 4:at + 8]
        body = raw[at + 8:at + 8 + length]
        if kind == b"IHDR":
            header = struct.unpack(">IIBBBBB", body)
        elif kind == b"IDAT":
            idat.append(body)
        elif kind == b"IEND":
            break
        at += 12 + length
    if header is None:
        raise FrameError(f"{path}: no IHDR")
    width, height, depth, colour, _comp, _filter, interlace = header
    if depth != 8 or interlace != 0 or colour not in (0, 2, 4, 6):
        raise FrameError(f"{path}: only 8 bit, non-interlaced grey, RGB or RGBA PNG is read "
                         f"(got depth {depth}, colour {colour}, interlace {interlace})")
    channels = {0: 1, 2: 3, 4: 2, 6: 4}[colour]
    stride = width * channels
    try:
        data = zlib.decompress(b"".join(idat))
    except zlib.error as bad:
        raise FrameError(f"{path}: its pixels do not decompress ({bad})") from bad
    if len(data) < height * (stride + 1):
        raise FrameError(f"{path}: holds {len(data)} bytes, needs {height * (stride + 1)}")
    rows, prior, at = [], bytearray(stride), 0
    for _ in range(height):
        kind = data[at]
        line = bytearray(data[at + 1:at + 1 + stride])
        at += stride + 1
        if kind == 1:
            for i in range(channels, stride):
                line[i] = (line[i] + line[i - channels]) & 0xFF
        elif kind == 2:
            for i in range(stride):
                line[i] = (line[i] + prior[i]) & 0xFF
        elif kind == 3:
            for i in range(stride):
                left = line[i - channels] if i >= channels else 0
                line[i] = (line[i] + ((left + prior[i]) >> 1)) & 0xFF
        elif kind == 4:
            for i in range(stride):
                left = line[i - channels] if i >= channels else 0
                upleft = prior[i - channels] if i >= channels else 0
                line[i] = (line[i] + _paeth(left, prior[i], upleft)) & 0xFF
        elif kind != 0:
            raise FrameError(f"{path}: unknown filter {kind} on a row")
        rows.append(line)
        prior = line
    grey = bytearray(width * height)
    if colour in (0, 4):
        for y, line in enumerate(rows):
            grey[y * width:(y + 1) * width] = line[0::channels]
    else:
        for y, line in enumerate(rows):
            base = y * width
            for x in range(width):
                i = x * channels
                grey[base + x] = (line[i] * 77 + line[i + 1] * 150 + line[i + 2] * 29) >> 8
    return width, height, grey


def read_frame(path: Path) -> tuple[int, int, bytearray]:
    suffix = path.suffix.lower()
    try:
        if suffix in (".pgm", ".ppm"):
            return read_netpbm(path)
        if suffix == ".png":
            return read_png(path)
    except FrameError:
        raise
    except Exception as bad:                     # a broken file must name itself, never guess
        raise FrameError(f"{path}: cannot be read ({bad})") from bad
    raise FrameError(f"{path}: {suffix} is not a frame this tool reads (pgm, ppm, png)")


def load(folder: Path) -> list[dict]:
    """Every frame, scaled to SCALE_W wide and to one common height, as bytes of grey."""
    frames = []
    for path in frames_in(folder):
        width, height, grey = read_frame(path)
        frames.append({"path": path, **scale(width, height, grey)})
    if not frames:
        return frames
    w0, h0 = frames[0]["w"], frames[0]["h"]
    for frame in frames:
        if (frame["w"], frame["h"]) != (w0, h0):
            frame.update(fit(frame, w0, h0))
    return frames


def fit(frame: dict, w0: int, h0: int) -> dict:
    """One frame brought to the common size by nearest pixel, so every frame is comparable."""
    w, h, px = frame["w"], frame["h"], frame["px"]
    out = bytearray(w0 * h0)
    for y in range(h0):
        src = min(h - 1, y * h // h0)
        base = src * w
        row = y * w0
        for x in range(w0):
            out[row + x] = px[base + min(w - 1, x * w // w0)]
    return {"w": w0, "h": h0, "px": out}


def scale(width: int, height: int, grey: bytearray, target: int = SCALE_W) -> dict:
    """Box-average down to `target` wide. Pure Python: one pass over the source pixels."""
    if width <= target:
        return {"w": width, "h": height, "px": grey}
    out_w = target
    out_h = max(1, round(height * target / width))
    out = bytearray(out_w * out_h)
    xstep = width / out_w
    ystep = height / out_h
    for oy in range(out_h):
        y0, y1 = int(oy * ystep), max(int(oy * ystep) + 1, int((oy + 1) * ystep))
        for ox in range(out_w):
            x0, x1 = int(ox * xstep), max(int(ox * xstep) + 1, int((ox + 1) * xstep))
            total = count = 0
            for y in range(y0, min(y1, height)):
                base = y * width
                for x in range(x0, min(x1, width)):
                    total += grey[base + x]
                    count += 1
            out[oy * out_w + ox] = total // max(count, 1)
    return {"w": out_w, "h": out_h, "px": out}


def band_box(width: int, height: int, band: tuple[float, float]) -> tuple[int, int, int, int]:
    y0 = int(round(height * (1 - band[0]) / 2))
    x0 = int(round(width * (1 - band[1]) / 2))
    return x0, y0, width - x0, height - y0


def measure(frames: list[dict], band: tuple[float, float] = BAND) -> list[dict]:
    """Cut share on the full frame, motion inside the band. A cut resets the motion."""
    series: list[dict] = []
    prev = None
    x = y = None
    for i, frame in enumerate(frames):
        w, h, px = frame["w"], frame["h"], frame["px"]
        if prev is None:
            series.append({"frame": 0, "x": 0.0, "y": 0.0, "dx": 0.0, "dy": 0.0, "speed": 0.0,
                           "energy": 0.0, "changed": 0.0, "cut_share": 0.0, "cut": False})
            prev = px
            continue
        changed = 0
        for j in range(len(px)):
            if abs(px[j] - prev[j]) > PIXEL_CHANGE:
                changed += 1
        cut_share = changed / len(px)
        cut = cut_share >= CUT_SHARE
        x0, y0, x1, y1 = band_box(w, h, band)
        total = weight = 0
        sx = sy = 0.0
        energy = 0
        for row in range(y0, y1):
            base = row * w
            for col in range(x0, x1):
                k = base + col
                diff = abs(px[k] - prev[k])
                if not diff:
                    continue
                energy += diff
                weight += diff
                sx += diff * (px[k] / 255.0) * col
                sy += diff * (px[k] / 255.0) * row
                total += 1
        span = max(1, (y1 - y0) * (x1 - x0))
        mean_energy = energy / span
        if cut or weight <= 1e-6:
            series.append({"frame": i, "x": 0.0, "y": 0.0, "dx": 0.0, "dy": 0.0, "speed": 0.0,
                           "energy": mean_energy, "changed": total / span, "cut_share": cut_share,
                           "cut": cut})
            if cut:
                x = y = None
            prev = px
            continue
        cx = sx / weight
        cy = sy / weight
        if x is None:
            dx = dy = 0.0
        else:
            dx, dy = cx - x, cy - y
        series.append({"frame": i, "x": cx, "y": cy, "dx": dx, "dy": dy,
                       "speed": (dx * dx + dy * dy) ** 0.5, "energy": mean_energy,
                       "changed": total / span, "cut_share": cut_share, "cut": False})
        x, y = cx, cy
        prev = px
    return series


# ---------------------------------------------------------------- PNG writer: zlib and struct

def _chunk(kind: bytes, body: bytes) -> bytes:
    return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body) & 0xFFFFFFFF)


def write_png(path: Path, width: int, height: int, rgb: bytearray) -> None:
    rows = bytearray()
    for y in range(height):
        rows.append(0)
        rows += rgb[y * width * 3:(y + 1) * width * 3]
    data = (b"\x89PNG\r\n\x1a\n"
            + _chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
            + _chunk(b"IDAT", zlib.compress(bytes(rows), 6))
            + _chunk(b"IEND", b""))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


# ---------------------------------------------------------------- analysis

def motion_rows(series: list[dict], start: int, end: int) -> list[dict]:
    return [r for r in series[start:end + 1] if not r["cut"]]


def turnarounds(rows: list[dict], spike: int) -> tuple[int | None, int | None, str]:
    """A turnaround is a sign change on the main axis, a real step on both sides of it.

    The bar is 0.45 scaled px each side: low enough to catch a slow windup (about 1 px a frame on a
    1200 wide frame), high enough that a still clip or pixel noise cannot make one. The owner's seraph
    clip was measured with the older 0.6 bar and no reversal was found in either segment; that is about
    the segment edges, see `docs/CLIP-POSES.md`.
    """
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


# ---------------------------------------------------------------- the sheet

def _text(rgb: bytearray, width: int, x: int, y: int, text: str, colour: tuple[int, int, int]) -> None:
    for ch in text:
        glyph = FONT.get(ch) or FONT.get(ch.lower()) or FONT[" "]
        for row, bits in enumerate(glyph):
            for col, bit in enumerate(bits):
                if bit == "1":
                    at = ((y + row) * width + x + col) * 3
                    if 0 <= at < len(rgb) - 2:
                        rgb[at:at + 3] = bytes(colour)
        x += 4


def _rect(rgb: bytearray, width: int, x: int, y: int, w: int, h: int, colour: tuple[int, int, int]) -> None:
    for row in range(y, y + h):
        base = (row * width + x) * 3
        for col in range(w):
            at = base + col * 3
            if 0 <= at < len(rgb) - 2:
                rgb[at:at + 3] = bytes(colour)


def sheet(frames: list[dict], marks: dict[int, str], cuts: set[int], dest: Path) -> tuple[int, int]:
    if not frames:
        raise SystemExit("no frames: nothing to draw")
    h, w = frames[0]["h"], frames[0]["w"]
    rows = (len(frames) + COLUMNS - 1) // COLUMNS
    width = COLUMNS * w + (COLUMNS + 1) * TILE_GAP
    height = rows * (h + LABEL_BAR) + (rows + 1) * TILE_GAP
    rgb = bytearray(b"\x12\x14\x18" * (width * height))
    for i, frame in enumerate(frames):
        col, row = i % COLUMNS, i // COLUMNS
        x = TILE_GAP + col * (w + TILE_GAP)
        y = TILE_GAP + row * (h + LABEL_BAR + TILE_GAP)
        px = frame["px"]
        for ty in range(frame["h"]):
            base = ((y + ty) * width + x) * 3
            src = ty * frame["w"]
            for tx in range(frame["w"]):
                v = px[src + tx]
                rgb[base + tx * 3:base + tx * 3 + 3] = bytes((v, v, v))
        colour = (235, 226, 200)
        if frame_index_cut(i, cuts):
            colour = (232, 92, 74)
        elif marks.get(i) == "contact":
            colour = (240, 196, 92)
        _text(rgb, width, x + 1, y + h + 1, str(i), colour)
        if marks.get(i):
            _text(rgb, width, x + 1 + 4 * (len(str(i)) + 1), y + h + 1, str(marks[i])[:9], colour)
    write_png(dest, width, height, rgb)
    return width, height


def frame_index_cut(i: int, cuts: set[int]) -> bool:
    return i in cuts


# ---------------------------------------------------------------- output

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
              "moving region, in the middle band of a scaled frame, not a rig.",
              "", "The sheet marks a cut in red and the contact in gold; every other mark is paper."]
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
    if not rows or max(r["energy"] for r in rows) < MIN_SPEED:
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
    ap.add_argument("--frames", type=Path, help="folder of pgm/ppm/png frames, already sampled")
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
    started = time.perf_counter()
    try:
        frames = load(folder)
    except FrameError as bad:
        print(f"[clip] cannot read this frame: {bad}")
        print("[clip] the tool stops here. It does not guess a picture it cannot read.")
        return 2
    if len(frames) < 2:
        print(f"too few frames in {folder}: {len(frames)}. A timing table needs at least two.")
        return 2
    load_ms = (time.perf_counter() - started) * 1000 / max(len(frames), 1)

    series = measure(frames, band)
    cuts = [r["frame"] for r in series if r["cut"]]
    dest = args.out / name
    dest.mkdir(parents=True, exist_ok=True)
    print(f"[clip] {name}: {len(frames)} frames at {args.fps:g} fps = {len(frames) / args.fps:.2f} s")
    print(f"[clip] read at {load_ms:.1f} ms a frame, plain Python, no package")
    print(f"[clip] measured in the middle band {band[0]:g} x {band[1]:g} of the frame, so burned-in text is out")
    if cuts:
        print(f"[clip] cuts, not moves ({len(cuts)}): " +
              ", ".join(f"{c} ({c / args.fps:.2f} s)" for c in cuts))
    else:
        print("[clip] cuts: none")

    if not segments:
        segments = [(0.0, (len(frames) - 1) / args.fps)]
    reports = [segment_report(series, args.fps, a, b, len(frames)) for a, b in segments]
    marks = {r["frame"]: r["label"] for rep in reports for r in rep["table"]}
    w, h = sheet(frames, marks, set(cuts), dest / "frames.png")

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
        "read_ms_per_frame": round(load_ms, 2),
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
        print("[clip]   chamber (likely windup peak): " + (
            "not found - the motion never turns around before the spike. I do not guess one."
            if rep["chamber"] is None else
            f"frame {rep['chamber']['frame']} ({rep['chamber']['time_s']:.3f} s)"))
        print(f"[clip]   contact (likely): frame {rep['contact']['frame']} ({rep['contact']['time_s']:.3f} s), "
              f"change {rep['energy_peak']:.2f}")
        print("[clip]   end of follow: " + (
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
