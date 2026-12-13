"""Build a Roblox R15 armature in Blender, headless.

Bone names match the R15 rig exactly, parented the way Roblox parents them, so a pose
written here reads the same as a pose in the KeyframeSequence we export.
Run: LD_LIBRARY_PATH=$PWD/.tools/libs2 .tools/blender-4.5.0-linux-x64/blender -b -P blender/r15_rig.py
"""
import bpy, math, sys, os

R15 = [
    ("HumanoidRootPart", None, (0, 0, 0), (0, 0, 0.2)),
    ("LowerTorso", "HumanoidRootPart", (0, 0, 0), (0, 0, 0.7)),
    ("UpperTorso", "LowerTorso", (0, 0, 0.7), (0, 0, 1.5)),
    ("Head", "UpperTorso", (0, 0, 1.5), (0, 0, 2.0)),
    ("LeftUpperArm", "UpperTorso", (0.4, 0, 1.45), (0.95, 0, 1.45)),
    ("LeftLowerArm", "LeftUpperArm", (0.95, 0, 1.45), (1.45, 0, 1.45)),
    ("LeftHand", "LeftLowerArm", (1.45, 0, 1.45), (1.85, 0, 1.45)),
    ("RightUpperArm", "UpperTorso", (-0.4, 0, 1.45), (-0.95, 0, 1.45)),
    ("RightLowerArm", "RightUpperArm", (-0.95, 0, 1.45), (-1.45, 0, 1.45)),
    ("RightHand", "RightLowerArm", (-1.45, 0, 1.45), (-1.85, 0, 1.45)),
    ("LeftUpperLeg", "LowerTorso", (0.25, 0, -0.1), (0.25, 0, -1.0)),
    ("LeftLowerLeg", "LeftUpperLeg", (0.25, 0, -1.0), (0.25, 0, -1.9)),
    ("LeftFoot", "LeftLowerLeg", (0.25, 0, -1.9), (0.25, 0, -2.05)),
    ("RightUpperLeg", "LowerTorso", (-0.25, 0, -0.1), (-0.25, 0, -1.0)),
    ("RightLowerLeg", "RightUpperLeg", (-0.25, 0, -1.0), (-0.25, 0, -1.9)),
    ("RightFoot", "RightLowerLeg", (-0.25, 0, -1.9), (-0.25, 0, -2.05)),
]

def build():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    arm_data = bpy.data.armatures.new("R15")
    arm = bpy.data.objects.new("R15", arm_data)
    bpy.context.collection.objects.link(arm)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")
    made = {}
    for name, parent, head, tail in R15:
        b = arm_data.edit_bones.new(name)
        b.head, b.tail = head, tail
        if parent:
            b.parent = made[parent]
        made[name] = b
    bpy.ops.object.mode_set(mode="OBJECT")
    return arm

if __name__ == "__main__":
    arm = build()
    print("R15 rig:", len(arm.data.bones), "bones")
    print("names:", ",".join(b.name for b in arm.data.bones))
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "r15-rig.blend")
    bpy.ops.wm.save_as_mainfile(filepath=out)
    print("saved", out)
