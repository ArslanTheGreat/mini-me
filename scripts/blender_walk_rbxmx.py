#!/usr/bin/env python3
"""Write `art/blender/HG_walk.rbxmx`: the Blender walk as a Roblox `KeyframeSequence`.

The numbers are the ones measured on the Blender rig in `art/blender/walk.py`, so this file is a
translation of that script, not a new clip:

    Root   lean 4 degrees forward on X, height +0.10 studs times |cos|
    Neck   minus 4 on X, so the head stays level
    Hip    minus 14 times sin on the left, plus 14 on the right
    Knee   plus 18 times the lift, lift = max(0, sin(2*pi*p - pi/2)), the right one a quarter later
    Ankle  minus 6 times the same lift
    Shoulder  minus 58 on X, plus 18 times sin on Z, the SAME numbers on both sides
    Elbow  plus 70 on X, both sides
    Wrist  no turn

24 frames at 30 fps, 8 keys, and the ninth key repeats the first so the loop closes.

    python3 scripts/blender_walk_rbxmx.py
"""

from __future__ import annotations

import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "art" / "blender" / "HG_walk.rbxmx"

FPS = 30
FRAMES = 24
KEYS = 8
LEAN = 4.0
HIP = 14.0
KNEE = 18.0
ANKLE = 6.0
SWING = 18.0
ELBOW = 70.0
DROP = 58.0
BOUNCE = 0.10

# The pose tree, nested the way the rig is: parent name -> children.
TREE = {
    "Root": ["Waist"],
    "Waist": ["Neck", "LeftShoulder", "RightShoulder"],
    "LeftShoulder": ["LeftElbow"],
    "LeftElbow": ["LeftWrist"],
    "RightShoulder": ["RightElbow"],
    "RightElbow": ["RightWrist"],
    "LeftHip": ["LeftKnee"],
    "LeftKnee": ["LeftAnkle"],
    "RightHip": ["RightKnee"],
    "RightKnee": ["RightAnkle"],
}
# The hips hang off the root as well, so the root's children are the waist and the two hips.
TREE["Root"] = ["Waist", "LeftHip", "RightHip"]


def rotation(x_deg: float, y_deg: float, z_deg: float) -> list[list[float]]:
    """Roblox `CFrame.Angles(x, y, z)`, which is Rx * Ry * Rz."""
    x, y, z = (math.radians(v) for v in (x_deg, y_deg, z_deg))
    cx, sx = math.cos(x), math.sin(x)
    cy, sy = math.cos(y), math.sin(y)
    cz, sz = math.cos(z), math.sin(z)
    rx = [[1, 0, 0], [0, cx, -sx], [0, sx, cx]]
    ry = [[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]
    rz = [[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]

    def mul(a, b):
        return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]

    return mul(mul(rx, ry), rz)


def pose_at(p: float) -> dict[str, tuple[list[list[float]], tuple[float, float, float]]]:
    """Every joint's local turn and offset at phase `p`, in degrees and studs."""
    tau = math.pi * 2
    s = math.sin(tau * p)
    c = math.cos(tau * p)
    lift_l = max(0.0, math.sin(tau * p - math.pi / 2))
    lift_r = max(0.0, math.sin(tau * p + math.pi / 2))
    out: dict[str, tuple[list[list[float]], tuple[float, float, float]]] = {}

    def put(name, x=0.0, y=0.0, z=0.0, offset=(0.0, 0.0, 0.0)):
        out[name] = (rotation(x, y, z), offset)

    put("Root", LEAN, offset=(0.0, BOUNCE * abs(c), 0.0))
    put("Waist")
    put("Neck", -LEAN)
    put("LeftHip", -HIP * s)
    put("RightHip", HIP * s)
    put("LeftKnee", KNEE * lift_l)
    put("RightKnee", KNEE * lift_r)
    put("LeftAnkle", -ANKLE * lift_l)
    put("RightAnkle", -ANKLE * lift_r)
    put("LeftShoulder", -DROP, 0.0, SWING * s)
    put("RightShoulder", -DROP, 0.0, SWING * s)
    put("LeftElbow", ELBOW)
    put("RightElbow", ELBOW)
    put("LeftWrist")
    put("RightWrist")
    return out


class Writer:
    def __init__(self) -> None:
        self.lines: list[str] = []
        self.next = 0

    def ref(self) -> str:
        self.next += 1
        return f"RBX{self.next - 1}"

    def open(self, depth: int, text: str) -> None:
        self.lines.append("\t" * depth + text)

    def pose(self, depth: int, name: str, turn, offset) -> None:
        m = turn
        self.open(depth, f'<Item class="Pose" referent="{self.ref()}">')
        self.open(depth + 1, "<Properties>")
        self.open(depth + 2, '<CoordinateFrame name="CFrame">')
        for tag, value in (
            ("X", offset[0]),
            ("Y", offset[1]),
            ("Z", offset[2]),
            ("R00", m[0][0]),
            ("R01", m[0][1]),
            ("R02", m[0][2]),
            ("R10", m[1][0]),
            ("R11", m[1][1]),
            ("R12", m[1][2]),
            ("R20", m[2][0]),
            ("R21", m[2][1]),
            ("R22", m[2][2]),
        ):
            self.open(depth + 3, f"<{tag}>{value:.9f}</{tag}>")
        self.open(depth + 2, "</CoordinateFrame>")
        self.open(depth + 2, '<token name="EasingDirection">2</token>')
        self.open(depth + 2, '<token name="EasingStyle">2</token>')
        self.open(depth + 2, '<float name="MaskWeight">0</float>')
        self.open(depth + 2, f'<string name="Name">{name}</string>')
        self.open(depth + 2, '<float name="Weight">1</float>')
        self.open(depth + 1, "</Properties>")
        for child in TREE.get(name, []):
            self.pose(depth + 1, child, *poses[child])
        self.open(depth, "</Item>")

    def keyframe(self, depth: int, time: float, poses_now) -> None:
        global poses
        poses = poses_now
        self.open(depth, f'<Item class="Keyframe" referent="{self.ref()}">')
        self.open(depth + 1, "<Properties>")
        self.open(depth + 2, '<string name="Name">Keyframe</string>')
        self.open(depth + 2, f'<float name="Time">{time:.9f}</float>')
        self.open(depth + 2, '<float name="Weight">1</float>')
        self.open(depth + 1, "</Properties>")
        self.pose(depth + 1, "Root", *poses["Root"])
        self.open(depth, "</Item>")


poses: dict = {}


def main() -> int:
    w = Writer()
    w.open(0, '<roblox xmlns:xmime="http://www.w3.org/2005/05/xmlmime" '
              'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" '
              'xsi:noNamespaceSchemaLocation="http://www.roblox.com/roblox.xsd" version="4">')
    w.open(1, f'<Item class="KeyframeSequence" referent="{w.ref()}">')
    w.open(2, "<Properties>")
    w.open(3, '<bool name="Loop">true</bool>')
    w.open(3, '<string name="Name">HG_walk</string>')
    w.open(3, '<token name="Priority">1</token>')
    w.open(2, "</Properties>")
    for i in range(KEYS + 1):
        phase = (i % KEYS) / KEYS
        w.keyframe(2, i * FRAMES / KEYS / FPS, pose_at(phase))
    w.open(1, "</Item>")
    w.open(0, "</roblox>")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(w.lines) + "\n", encoding="utf-8")
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes, {KEYS + 1} keys, {FRAMES} frames at {FPS} fps)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
