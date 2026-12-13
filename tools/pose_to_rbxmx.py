#!/usr/bin/env python3
"""Turn a pose table into the `.rbxmx` Roblox uploads as an Animation asset.

    python3 tools/pose_to_rbxmx.py --clip hg-swing --out blender/out/hg-swing.rbxmx

Input is a plain Python table in the shape of `blender/poses.py`:

    CLIPS = {"hg-swing": (20, {0: {"UpperTorso": (2, 0, 0), ...}, 4: {...}}, 30)}
    #        name         frames  keys: frame -> bone -> (rx, ry, rz) degrees      fps

Output is a `KeyframeSequence` with one `Keyframe` per key at `Time = frame / fps`, each holding a
`Pose` per R15 part, nested the way Roblox nests them, with `CFrame` built from the degrees. The
angles are an XYZ euler: X first, then Y, then Z, which is matrix `Rz * Ry * Rx`. Nothing outside the
standard library is used, so this runs on a plain Python 3.
"""
from __future__ import annotations

import argparse
import importlib.util
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# The one file that owns the frame count, the contact frame and the fps. A table that disagrees is refused.
CLIP_FILE = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeClip.luau"

# The R15 parts and their parents, in the order Roblox nests them. A pose name must be one of these.
R15_TREE: list[tuple[str, str | None]] = [
    ("HumanoidRootPart", None),
    ("LowerTorso", "HumanoidRootPart"),
    ("UpperTorso", "LowerTorso"),
    ("Head", "UpperTorso"),
    ("LeftUpperArm", "UpperTorso"),
    ("LeftLowerArm", "LeftUpperArm"),
    ("LeftHand", "LeftLowerArm"),
    ("RightUpperArm", "UpperTorso"),
    ("RightLowerArm", "RightUpperArm"),
    ("RightHand", "RightLowerArm"),
    ("LeftUpperLeg", "LowerTorso"),
    ("LeftLowerLeg", "LeftUpperLeg"),
    ("LeftFoot", "LeftLowerLeg"),
    ("RightUpperLeg", "LowerTorso"),
    ("RightLowerLeg", "RightUpperLeg"),
    ("RightFoot", "RightLowerLeg"),
]
R15 = [name for name, _ in R15_TREE]
PARENT = dict(R15_TREE)

# Roblox AnimationPriority: Idle 0, Movement 1, Action 2, Action2 3, Action3 4, Action4 5, Core 1000.
PRIORITY = {"Idle": 0, "Movement": 1, "Action": 2, "Action2": 3, "Action3": 4, "Action4": 5, "Core": 1000}


def load_clips(path: Path) -> dict:
    """Read a pose file as a module, so `blender/poses.py` stays plain Python with no import tricks."""
    spec = importlib.util.spec_from_file_location("pose_tables", path)
    if spec is None or spec.loader is None:
        raise ValueError(f"cannot read pose tables from {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    clips = getattr(module, "CLIPS", None)
    if not isinstance(clips, dict) or not clips:
        raise ValueError(f"{path} has no CLIPS dict")
    return clips


def clip_timing(path: Path = CLIP_FILE) -> dict | None:
    """The game clip's own numbers, read out of `PickaxeClip`, so a table cannot quietly disagree with it."""
    if not path.exists():
        return None
    text = path.read_text(encoding="utf-8")

    def whole(name: str) -> int | None:
        found = re.search(rf"PickaxeClip\.{name} = (\d+)", text)
        return int(found.group(1)) if found else None

    timing = {"frames": whole("LENGTH_FRAMES"), "fps": whole("FPS"), "contact": whole("CONTACT_FRAME")}
    return timing if all(v is not None for v in timing.values()) else None


def timing_fault(frames: int, keys: dict, fps: float, timing: dict | None) -> str | None:
    """One line saying how the table and the game clip disagree, or None when they agree."""
    if not timing:
        return None
    faults = []
    if timing.get("frames") is not None and frames != timing["frames"]:
        faults.append(f"the table ends on frame {frames}, PickaxeClip on frame {timing['frames']}")
    if float(fps) != float(timing["fps"]):
        faults.append(f"the table is {fps:g} fps, PickaxeClip is {timing['fps']} fps")
    if timing.get("contact") is not None and timing["contact"] not in keys:
        faults.append(f"the table has no key on the contact frame {timing['contact']}")
    return "; ".join(faults) if faults else None


def euler_matrix(rx: float, ry: float, rz: float) -> list[list[float]]:
    """Rotation for an XYZ euler in degrees: X, then Y, then Z, so `R = Rz * Ry * Rx`."""
    a, b, c = (math.radians(v) for v in (rx, ry, rz))
    ca, sa, cb, sb, cc, sc = math.cos(a), math.sin(a), math.cos(b), math.sin(b), math.cos(c), math.sin(c)
    return [
        [cc * cb, cc * sb * sa - sc * ca, cc * sb * ca + sc * sa],
        [sc * cb, sc * sb * sa + cc * ca, sc * sb * ca - cc * sa],
        [-sb, cb * sa, cb * ca],
    ]


def matrix_euler(m: list[list[float]]) -> tuple[float, float, float]:
    """The angles back out of the matrix, in the same XYZ order. Used by the checker to prove a round trip."""
    b = math.asin(max(-1.0, min(1.0, -m[2][0])))
    a = math.atan2(m[2][1], m[2][2])
    c = math.atan2(m[1][0], m[0][0])
    return math.degrees(a), math.degrees(b), math.degrees(c)


def build_tree(names: list[str]) -> dict[str, list]:
    """parent -> children, only the bones in `names`, keeping the R15 order."""
    children: dict[str, list] = {name: [] for name in names}
    roots: list[str] = []
    for name in names:
        parent = PARENT[name]
        if parent in children:
            children[parent].append(name)
        else:
            roots.append(name)
    return {"roots": roots, "children": children}


def cframe_xml(angles: tuple[float, float, float]) -> str:
    m = euler_matrix(*angles)
    return (
        "\t" * 6 + '<CoordinateFrame name="CFrame">\n'
        + "\t" * 7 + "<X>0</X>\n" + "\t" * 7 + "<Y>0</Y>\n" + "\t" * 7 + "<Z>0</Z>\n"
        + "\n".join(
            "\t" * 7 + "".join(f"<R{r}{c}>{m[r][c]:.9f}</R{r}{c}>" for c in range(3))
            for r in range(3)
        )
        + "\n" + "\t" * 6 + "</CoordinateFrame>\n"
    )


def pose_xml(out: list[str], name: str, angles: tuple[float, float, float], depth: int, ref: list[int]) -> None:
    tab = "\t" * depth
    out.append(f'{tab}<Item class="Pose" referent="RBX{ref[0]}">\n')
    ref[0] += 1
    out.append(tab + "\t<Properties>\n")
    out.append(cframe_xml(angles))
    out.append(tab + '\t\t<token name="EasingDirection">2</token>\n')
    out.append(tab + '\t\t<token name="EasingStyle">2</token>\n')
    out.append(tab + '\t\t<float name="MaskWeight">0</float>\n')
    out.append(tab + f'\t\t<string name="Name">{name}</string>\n')
    out.append(tab + '\t\t<float name="Weight">1</float>\n')
    out.append(tab + "\t</Properties>\n")


def keyframe_xml(out: list[str], frame: int, fps: float, pose: dict, depth: int, names: list[str],
                 ref: list[int]) -> None:
    tab = "\t" * depth
    tree = build_tree(names)
    out.append(f'{tab}<Item class="Keyframe" referent="RBX{ref[0]}">\n')
    ref[0] += 1
    out.append(tab + "\t<Properties>\n")
    out.append(tab + '\t\t<string name="Name">Keyframe</string>\n')
    out.append(tab + f'\t\t<float name="Time">{frame / fps:.9f}</float>\n')
    out.append(tab + "\t</Properties>\n")

    def walk(name: str, depth: int) -> None:
        pose_xml(out, name, pose.get(name, (0.0, 0.0, 0.0)), depth, ref)
        for child in tree["children"][name]:
            walk(child, depth + 1)
        out.append("\t" * depth + "</Item>\n")

    for root in tree["roots"]:
        walk(root, depth + 1)
    out.append(tab + "</Item>\n")


def build_rbxmx(name: str, frames: int, keys: dict, fps: float, priority: str = "Action",
                loop: bool = False, bones: list[str] | None = None) -> str:
    """The whole file as text. `frames` is the clip's last frame; a key past it is refused here too."""
    if fps <= 0:
        raise ValueError("fps must be more than 0")
    if priority not in PRIORITY:
        raise ValueError(f"priority {priority!r} is not one of {', '.join(PRIORITY)}")
    names = bones if bones is not None else list(R15)
    unknown = [b for b in names if b not in PARENT]
    if unknown:
        raise ValueError(f"not an R15 part: {', '.join(sorted(unknown))}")
    named = set()
    for pose in keys.values():
        named.update(pose)
    unknown = sorted(named - set(R15))
    if unknown:
        raise ValueError(f"not an R15 part: {', '.join(unknown)}")
    late = sorted(f for f in keys if f > frames)
    if late:
        raise ValueError(f"key at frame {late[-1]} is past the last frame ({frames})")
    out: list[str] = [
        '<roblox xmlns:xmime="http://www.w3.org/2005/05/xmlmime" '
        'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" '
        'xsi:noNamespaceSchemaLocation="http://www.roblox.com/roblox.xsd" version="4">\n',
        '\t<Meta name="ExplicitAutoJoints">true</Meta>\n',
        "\t<External>null</External>\n",
        "\t<External>nil</External>\n",
        '\t<Item class="KeyframeSequence" referent="RBX0">\n',
        "\t\t<Properties>\n",
        f'\t\t\t<bool name="Loop">{"true" if loop else "false"}</bool>\n',
        f'\t\t\t<string name="Name">{name}</string>\n',
        f'\t\t\t<token name="Priority">{PRIORITY[priority]}</token>\n',
        "\t\t</Properties>\n",
    ]
    ref = [1]
    for frame in sorted(keys):
        keyframe_xml(out, frame, fps, keys[frame], 2, names, ref)
    out.append("\t</Item>\n</roblox>\n")
    return "".join(out)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Export a pose table as a Roblox KeyframeSequence .rbxmx")
    ap.add_argument("--clip", help="clip name in the pose file, for example hg-swing")
    ap.add_argument("--poses", default=str(ROOT / "blender" / "poses.py"), help="pose table file")
    ap.add_argument("--out", help="file to write; defaults to blender/out/<clip>.rbxmx")
    ap.add_argument("--priority", default="Action", choices=list(PRIORITY), help="AnimationPriority")
    ap.add_argument("--loop", action="store_true", help="set Loop = true (off by default)")
    ap.add_argument("--name", help="the asset name; defaults to the clip name")
    ap.add_argument("--clip-file", default=str(CLIP_FILE), help="the file that owns the game clip's timing")
    ap.add_argument("--no-clip-file", action="store_true", help="do not compare with the game clip")
    ap.add_argument("--game-clip", default="hg-swing", help="the table clip the game plays (the timing is checked)")
    ap.add_argument("--list", action="store_true", help="print the clips in the pose file and stop")
    args = ap.parse_args(argv)

    try:
        clips = load_clips(Path(args.poses))
    except (OSError, ValueError) as error:
        print(f"[pose_to_rbxmx] {error}")
        return 2
    if args.list:
        for name, (frames, keys, fps) in clips.items():
            print(f"{name:12s} {frames:3d} frames at {fps:g} fps, {len(keys)} keys: {sorted(keys)}")
        return 0
    if not args.clip:
        print("[pose_to_rbxmx] give --clip (or --list)")
        return 2
    if args.clip not in clips:
        print(f"[pose_to_rbxmx] no clip {args.clip!r}; the file has {', '.join(sorted(clips))}")
        return 2
    frames, keys, fps = clips[args.clip]
    timing = None if args.no_clip_file else clip_timing(Path(args.clip_file))
    if timing and args.clip != args.game_clip:
        # another clip in the table (idle, walk): the fps must match, its length is its own
        timing = {"frames": None, "contact": None, "fps": timing["fps"]}
    clash = timing_fault(frames, keys, fps, timing)
    if clash:
        print(f"[pose_to_rbxmx] refused: {clash}")
        print(f"[pose_to_rbxmx] {args.clip_file} owns the frame count; edit the pose table to match it")
        return 2
    try:
        text = build_rbxmx(args.name or args.clip, frames, keys, fps, args.priority, args.loop)
    except ValueError as error:
        print(f"[pose_to_rbxmx] {error}")
        return 2
    out = Path(args.out) if args.out else ROOT / "blender" / "out" / f"{args.clip}.rbxmx"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"[pose_to_rbxmx] {args.clip}: {len(keys)} keys, {frames} frames at {fps:g} fps, "
          f"priority {args.priority}, loop {'true' if args.loop else 'false'}")
    print(f"[pose_to_rbxmx] wrote {out} ({out.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
