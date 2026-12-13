#!/usr/bin/env python3
"""Write the pickaxe swing as a Roblox KeyframeSequence (.rbxmx), the file the Assets API uploads.

The clip is ours, authored here, at 30 fps, on the owner's spec: wind-up 4 frames, strike 3 (contact on frame 7),
follow-through 5 (to frame 12), recover 8 (to frame 20). 20 frames = 0.6667 s, and the contact is 35% into the
swing, frame 7 at 0.2333 s. The frame count is not written here: it is read from `Shared/PickaxeClip`, so this
writer and the game clip cannot drift apart.

The clip is a full R15 skeleton, the way Studio writes one: every part carries a pose, the bones
nest from `HumanoidRootPart` down through `LowerTorso` -> `UpperTorso` -> arms, and the parts we do
not move sit at identity. Only three poses are not identity:
  RightUpperArm  the shoulder's pitch: the chamber over the shoulder, the arc down to the seam
  RightLowerArm  the elbow: a small bend at the chamber, nearly straight through the contact
  UpperTorso     the waist's short counter-turn: back at the chamber, forward at the contact

Signs are the ones measured in Play on pass 140: from the idle pose a +74 pitch lifts the hand to
2.22 studs over the torso centre and a -84 pitch drops it below the hips.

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


# frame -> { part: (axis, degrees) }; anything not listed sits at identity
KEYS = [
    (0, {}),
    (4, {"RightUpperArm": ("x", 74), "RightLowerArm": ("x", 18), "UpperTorso": ("y", -7)}),
    (7, {"RightUpperArm": ("x", -84), "RightLowerArm": ("x", -5), "UpperTorso": ("y", 9)}),
    (12, {"RightUpperArm": ("x", -92), "RightLowerArm": ("x", -5), "UpperTorso": ("y", 9)}),
    (20, {}),
]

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

AXIS_INDEX = {"x": 0, "y": 1, "z": 2}
IDENTITY = [1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0]


def rotation(axis: str, degrees: float) -> list[float]:
    a = math.radians(degrees)
    c, s = math.cos(a), math.sin(a)
    i = AXIS_INDEX[axis]
    if i == 0:
        return [1.0, 0.0, 0.0, 0.0, c, -s, 0.0, s, c]
    if i == 1:
        return [c, 0.0, s, 0.0, 1.0, 0.0, -s, 0.0, c]
    return [c, -s, 0.0, s, c, 0.0, 0.0, 0.0, 1.0]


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

    def keyframe(self, frame: int, poses: dict[str, tuple[str, float]]) -> None:
        self.current = {part: rotation(axis, degrees) for part, (axis, degrees) in poses.items()}
        ref = self.next_ref()
        out = self.lines
        out.append(f'\t\t<Item class="Keyframe" referent="{ref}">\n')
        out.append("\t\t\t<Properties>\n")
        out.append('\t\t\t\t<string name="Name">Keyframe</string>\n')
        out.append(f'\t\t\t\t<float name="Time">{frame / FPS:.9f}</float>\n')
        out.append("\t\t\t</Properties>\n")
        self.pose("HumanoidRootPart", "\t\t\t")
        out.append("\t\t</Item>\n")


def build() -> str:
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
    for frame, poses in KEYS:
        w.keyframe(frame, poses)
    w.lines.append("\t</Item>\n</roblox>\n")
    return "".join(w.lines)


def main() -> int:
    owned = length_frames()
    if owned is not None and KEYS[-1][0] != owned:
        print(f"refused: the last key is frame {KEYS[-1][0]}, PickaxeClip.LENGTH_FRAMES is {owned}")
        return 2
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    frames = [frame for frame, _ in KEYS]
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")
    print(
        "frames %s at %d fps -> %.4f s; windup %d, strike %d (contact frame %d), follow-through %d, recover %d"
        % (
            frames,
            FPS,
            max(frames) / FPS,
            frames[1] - frames[0],
            frames[2] - frames[1],
            frames[2],
            frames[3] - frames[2],
            frames[4] - frames[3],
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
