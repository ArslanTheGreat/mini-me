#!/usr/bin/env python3
"""Check a `.rbxmx` animation against the pose table it came from, offline, with nothing installed.

    python3 tools/check_rbxmx.py --file blender/out/hg-swing.rbxmx --clip hg-swing

It reads the file back as XML - it does not trust the writer - and refuses it when:

  * the root is not a `KeyframeSequence`, or `Loop`/`Priority` are not what the clip asks for;
  * a key time is not `frame / fps` for a whole frame, or two keys share a time;
  * a key sits past the clip's last frame, or a key from the table is missing;
  * a pose names something that is not an R15 part, or an R15 part in the table is absent;
  * an angle comes back more than 0.01 degrees away from the table;
  * the contact key is not there when `--contact` is given.

Exit code 0 means every check passed. Exit code 1 lists every fault it found. It reads no network and
imports nothing outside the standard library.
"""
from __future__ import annotations

import argparse
import math
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import pose_to_rbxmx as tables  # noqa: E402

TOLERANCE = 0.01


def matrix_of(node: ET.Element) -> list[list[float]]:
    """The rotation out of a Pose's CoordinateFrame, or the identity when it has none."""
    frame = node.find("./Properties/CoordinateFrame[@name='CFrame']")
    if frame is None:
        return [[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]]
    return [[float(frame.findtext(f"R{r}{c}", "0")) for c in range(3)] for r in range(3)]


def poses_of(keyframe: ET.Element) -> dict[str, tuple[float, float, float]]:
    """Walk the nested Pose items and return bone -> (rx, ry, rz), in file order."""
    found: dict[str, tuple[float, float, float]] = {}

    def walk(node: ET.Element) -> None:
        for item in node.findall("./Item[@class='Pose']"):
            name = item.findtext("./Properties/string[@name='Name']", "")
            found[name] = tables.matrix_euler(matrix_of(item))
            walk(item)

    walk(keyframe)
    return found


def angles_close(a, b, tol: float = TOLERANCE) -> bool:
    return all(abs(x - y) <= tol for x, y in zip(a, b))


def check(path: Path, table: dict, priority: str | None = None, loop: bool | None = None,
          contact: int | None = None, frames_expected: int | None = None) -> list[str]:
    """Every fault in the file, as short lines. An empty list means it passes."""
    faults: list[str] = []
    try:
        root = ET.parse(path).getroot()
    except (OSError, ET.ParseError) as error:
        return [f"cannot read {path}: {error}"]
    item = root.find("./Item[@class='KeyframeSequence']")
    if item is None:
        return [f"{path.name}: the root is not a KeyframeSequence"]

    loop_text = item.findtext("./Properties/bool[@name='Loop']")
    if loop is not None and (loop_text == "true") != loop:
        faults.append(f"Loop is {loop_text}, the clip asks for {'true' if loop else 'false'}")
    token = item.findtext("./Properties/token[@name='Priority']")
    if priority is not None and token != str(tables.PRIORITY[priority]):
        faults.append(f"Priority is {token}, the clip asks for {priority} ({tables.PRIORITY[priority]})")

    keys = table[1]
    fps = table[2]
    last_frame = table[0] if frames_expected is None else frames_expected
    keyframes = item.findall("./Item[@class='Keyframe']")
    if not keyframes:
        return faults + ["the sequence has no Keyframe"]

    seen: dict[int, dict] = {}
    for keyframe in keyframes:
        time = float(keyframe.findtext("./Properties/float[@name='Time']", "-1"))
        frame = time * fps
        whole = round(frame)
        if abs(frame - whole) > 1e-6:
            faults.append(f"time {time} is not frame / {fps:g} for a whole frame")
            continue
        if whole > last_frame:
            faults.append(f"key at frame {whole} is past the last frame ({last_frame})")
        if whole in seen:
            faults.append(f"two keys share frame {whole}")
        seen[whole] = poses_of(keyframe)

    want = set(keys)
    missing = sorted(want - set(seen))
    extra = sorted(set(seen) - want)
    if missing:
        faults.append(f"the table has keys at {missing} but the file has none")
    if extra:
        faults.append(f"the file has keys at {extra} that the table does not")
    if contact is not None and contact not in seen:
        faults.append(f"the contact key at frame {contact} ({contact / fps:.3f} s) is missing")

    for frame in sorted(set(seen) & want):
        got = seen[frame]
        wanted = keys[frame]
        unknown = sorted(set(got) - set(tables.R15))
        if unknown:
            faults.append(f"frame {frame}: not an R15 part: {', '.join(unknown)}")
        empty = sorted(set(tables.R15) - set(got))
        if empty:
            faults.append(f"frame {frame}: no Pose for {', '.join(empty)}")
        absent = sorted(set(wanted) - set(got))
        if absent:
            faults.append(f"frame {frame}: missing pose for {', '.join(absent)}")
        for bone in sorted(set(got) & set(wanted)):
            if not angles_close(got[bone], wanted[bone]):
                faults.append(
                    f"frame {frame} {bone}: {tuple(round(v, 3) for v in got[bone])} "
                    f"is not {tuple(wanted[bone])}"
                )
    return faults


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Check a .rbxmx animation against its pose table, offline")
    ap.add_argument("--file", required=True, help="the .rbxmx to check")
    ap.add_argument("--clip", required=True, help="clip name in the pose file")
    ap.add_argument("--poses", default=str(ROOT / "blender" / "poses.py"), help="pose table file")
    ap.add_argument("--priority", default="Action", help="expected AnimationPriority")
    ap.add_argument("--loop", action="store_true", help="expect Loop = true")
    ap.add_argument("--contact", type=int, help="frame the contact key must be on")
    ap.add_argument("--frames", type=int, help="the clip's last frame, when the table is not the source")
    args = ap.parse_args(argv)

    try:
        clips = tables.load_clips(Path(args.poses))
    except (OSError, ValueError) as error:
        print(f"[check] {error}")
        return 2
    if args.clip not in clips:
        print(f"[check] no clip {args.clip!r} in {args.poses}")
        return 2
    faults = check(Path(args.file), clips[args.clip], args.priority, args.loop, args.contact, args.frames)
    if faults:
        for line in faults:
            print(f"[check] refused: {line}")
        print(f"[check] {len(faults)} fault(s) in {args.file}")
        return 1
    frames, keys, fps = clips[args.clip]
    print(f"[check] {args.file} is a {args.clip} clip: {len(keys)} keys, last frame {frames}, "
          f"{fps:g} fps, angles back within {TOLERANCE} deg")
    return 0


if __name__ == "__main__":
    sys.exit(main())
