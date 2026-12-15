#!/usr/bin/env python3
"""Write the pickaxe swing as a Roblox KeyframeSequence (.rbxmx), the file the Assets API uploads.

The timings are ours, authored here, at 30 fps, on the owner's spec: 20 frames = 0.6667 s, with the contact at
frame 7 = 0.2333 s. The keys and angles are NOT authored here: they are read from `Shared/PickaxeClip.KEYS`, the
same table the game samples, so this writer cannot drift from the clip.

The clip is a full R15 skeleton, the way Studio writes one: every part carries a pose, the bones
nest from `HumanoidRootPart` down through `LowerTorso` -> `UpperTorso` -> arms, and the parts we do
not move sit at identity.

Example:
  python3 scripts/pickaxe_swing_clip.py
"""

from __future__ import annotations

import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "projects" / "hidden-gems" / "assets" / "original" / "pickaxe-swing" / "pickaxe-swing.rbxmx"

FPS = 30
CLIP_FILE = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeClip.luau"


def length_frames() -> int | None:
    """The clip length `PickaxeClip` owns, so this writer cannot outlive or overrun the game clip."""
    if not CLIP_FILE.exists():
        return None
    found = re.search(r"PickaxeClip\.LENGTH_FRAMES = (\d+)", CLIP_FILE.read_text(encoding="utf-8"))
    return int(found.group(1)) if found else None


def read_keys(path: Path = CLIP_FILE) -> list[tuple[int, dict[str, float]]]:
    """The game's own key table, one `(frame, angles)` row per key, read fresh from `PickaxeClip.KEYS`."""
    if not path.exists():
        raise ValueError(f"missing clip file: {path}")
    text = path.read_text(encoding="utf-8")
    block = re.search(r"PickaxeClip\.KEYS\s*=\s*\{(.*?)\n\}", text, re.S)
    if not block:
        raise ValueError(f"{path} has no PickaxeClip.KEYS table")
    rows: list[tuple[int, dict[str, float]]] = []
    for line in block.group(1).splitlines():
        match = re.search(r"\{\s*frame\s*=\s*(\d+)\s*,(.*?)\}", line)
        if not match:
            continue
        angles = {name: float(value) for name, value in re.findall(r"(\w+)\s*=\s*(-?[\d.]+)", match.group(2))}
        rows.append((int(match.group(1)), angles))
    if not rows:
        raise ValueError(f"{path} has an empty PickaxeClip.KEYS table")
    return rows


# Kept as a module-level view for callers that want to inspect what the writer reads. `build()` re-reads the file.
KEYS = read_keys()

# The R15 hierarchy Studio writes: part name -> children.
SKELETON = {
    "HumanoidRootPart": ["LowerTorso"],
    "LowerTorso": ["UpperTorso", "LeftUpperLeg", "RightUpperLeg"],
    "UpperTorso": ["Head", "LeftUpperArm", "RightUpperArm"],
    "LeftUpperArm": ["LeftLowerArm"],
    "LeftLowerArm": ["LeftHand"],
    "RightUpperArm": ["RightLowerArm"],
    "RightLowerArm": ["RightHand"],
    "LeftUpperLeg": ["LeftLowerLeg"],
    "LeftLowerLeg": ["LeftFoot"],
    "RightUpperLeg": ["RightLowerLeg"],
    "RightLowerLeg": ["RightFoot"],
    "Head": [],
    "LeftHand": [],
    "RightHand": [],
    "LeftFoot": [],
    "RightFoot": [],
}

# Enum.AnimationPriority.Action2
PRIORITY_ACTION2 = 3
# Enum.PoseEasingStyle.Cubic, Enum.PoseEasingDirection.InOut
EASING_STYLE_CUBIC = 2
EASING_DIRECTION_IN_OUT = 2

IDENTITY = [1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0]


def rotation(axis: str, degrees: float) -> list[float]:
    a = math.radians(degrees)
    c, s = math.cos(a), math.sin(a)
    if axis == "x":
        return [1.0, 0.0, 0.0, 0.0, c, -s, 0.0, s, c]
    if axis == "y":
        return [c, 0.0, s, 0.0, 1.0, 0.0, -s, 0.0, c]
    return [c, -s, 0.0, s, c, 0.0, 0.0, 0.0, 1.0]


def multiply(a: list[float], b: list[float]) -> list[float]:
    return [
        sum(a[r * 3 + k] * b[k * 3 + c] for k in range(3))
        for r in range(3)
        for c in range(3)
    ]


def poses_for(angles: dict[str, float]) -> dict[str, list[float]]:
    """Map the clip's joint angles to the R15 parts the writer poses."""
    poses: dict[str, list[float]] = {}
    pitch = angles.get("RightShoulder", 0.0)
    roll = angles.get("RightShoulderRoll", 0.0)
    if pitch or roll:
        poses["RightUpperArm"] = multiply(rotation("x", pitch), rotation("z", roll))
    elbow = angles.get("RightElbow", 0.0)
    if elbow:
        poses["RightLowerArm"] = rotation("x", elbow)
    wrist = angles.get("RightWrist", angles.get("Wrist", 0.0))
    if wrist:
        poses["RightHand"] = rotation("x", wrist)
    waist = angles.get("Waist", 0.0)
    if waist:
        poses["UpperTorso"] = rotation("y", waist)
    return poses


def cframe_xml(rotation_values: list[float], indent: str) -> str:
    m = rotation_values
    rows = "".join(
        f"{indent}<R{i}{j}>{m[i * 3 + j]:.9f}</R{i}{j}>\n" for i in range(3) for j in range(3)
    )
    return (
        f'{indent}<CoordinateFrame name="CFrame">\n'
        f"{indent}<X>0</X>\n{indent}<Y>0</Y>\n{indent}<Z>0</Z>\n{rows}{indent}</CoordinateFrame>\n"
    )


class Writer:
    def __init__(self) -> None:
        self.referent = 0
        self.lines: list[str] = []

    def next_ref(self) -> str:
        self.referent += 1
        return f"RBX{self.referent}"

    def pose(self, part: str, indent: str) -> None:
        ref = self.next_ref()
        out = self.lines
        out.append(f'{indent}<Item class="Pose" referent="{ref}">\n')
        out.append(f"{indent}\t<Properties>\n")
        out.append(cframe_xml(self.current.get(part, IDENTITY), indent + "\t\t"))
        out.append(f'{indent}\t\t<token name="EasingDirection">{EASING_DIRECTION_IN_OUT}</token>\n')
        out.append(f'{indent}\t\t<token name="EasingStyle">{EASING_STYLE_CUBIC}</token>\n')
        out.append(f'{indent}\t\t<float name="MaskWeight">0</float>\n')
        out.append(f'{indent}\t\t<string name="Name">{part}</string>\n')
        out.append(f'{indent}\t\t<float name="Weight">1</float>\n')
        out.append(f"{indent}\t</Properties>\n")
        for child in SKELETON.get(part, []):
            self.pose(child, indent + "\t")
        out.append(f"{indent}</Item>\n")

    def keyframe(self, frame: int, poses: dict[str, list[float]]) -> None:
        self.current = poses
        ref = self.next_ref()
        out = self.lines
        out.append(f'\t\t<Item class="Keyframe" referent="{ref}">\n')
        out.append("\t\t\t<Properties>\n")
        out.append('\t\t\t\t<string name="Name">Keyframe</string>\n')
        out.append(f'\t\t\t\t<float name="Time">{frame / FPS:.9f}</float>\n')
        out.append("\t\t\t</Properties>\n")
        self.pose("HumanoidRootPart", "\t\t\t")
        out.append("\t\t</Item>\n")


def build(rows: list[tuple[int, dict[str, float]]] | None = None) -> str:
    rows = read_keys() if rows is None else rows
    w = Writer()
    w.current = {}
    w.lines = [
        '<roblox xmlns:xmime="http://www.w3.org/2005/05/xmlmime" '
        'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" '
        'xsi:noNamespaceSchemaLocation="http://www.roblox.com/roblox.xsd" version="4">\n',
        "\t<Item class=\"KeyframeSequence\" referent=\"RBX0\">\n",
        "\t\t<Properties>\n",
        '\t\t\t<bool name="Loop">false</bool>\n',
        '\t\t\t<string name="Name">HG Pickaxe Swing</string>\n',
        f'\t\t\t<token name="Priority">{PRIORITY_ACTION2}</token>\n',
        "\t\t</Properties>\n",
    ]
    for frame, angles in rows:
        w.keyframe(frame, poses_for(angles))
    w.lines.append("\t</Item>\n</roblox>\n")
    return "".join(w.lines)


def main() -> int:
    rows = read_keys()
    owned = length_frames()
    if owned is not None and rows[-1][0] != owned:
        print(f"refused: the last key is frame {rows[-1][0]}, PickaxeClip.LENGTH_FRAMES is {owned}")
        return 2
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(rows), encoding="utf-8")
    frames = [frame for frame, _ in rows]
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")
    print(
        "frames %s at %d fps -> %.4f s; %d keys read from PickaxeClip.KEYS"
        % (frames, FPS, max(frames) / FPS, len(frames))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
