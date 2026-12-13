"""Render one check frame of an R15 pose: a blocky body on the rig, straight to captures/blender/.

Run (headless, no GPU, 8 Cycles CPU samples):
    LD_LIBRARY_PATH=$PWD/.tools/libs2 .tools/blender-4.5.0-linux-x64/blender -b -P blender/render_check.py -- --clip idle
    LD_LIBRARY_PATH=$PWD/.tools/libs2 .tools/blender-4.5.0-linux-x64/blender -b -P blender/render_check.py -- --clip swing --frame 7

--clip is one of idle, walk, swing, all (all renders the idle, both walk halves and every swing key).
The output is captures/blender/<clip>[-<frame>].png at the top of the repo.
"""
import math
import os
import sys

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import render_poses as poses  # noqa: E402  (the render view of blender/poses.py)
import r15_rig  # noqa: E402

OUT = os.path.normpath(os.path.join(HERE, "..", "captures", "blender"))

# A blocky body, one box per bone, sized like the R15 parts. `center` is the middle of the box, in the rest pose.
BODY = [
    ("HumanoidRootPart", (0, 0, 0.0), (0.9, 0.6, 0.35)),
    ("LowerTorso", (0, 0, 0.35), (0.85, 0.55, 0.7)),
    ("UpperTorso", (0, 0, 1.1), (0.95, 0.6, 0.8)),
    ("Head", (0, 0, 1.75), (0.7, 0.7, 0.7)),
    ("LeftUpperArm", (0.675, 0, 1.45), (0.5, 0.5, 0.9)),
    ("LeftLowerArm", (1.2, 0, 1.45), (0.4, 0.4, 0.85)),
    ("LeftHand", (1.65, 0, 1.45), (0.3, 0.35, 0.4)),
    ("RightUpperArm", (-0.675, 0, 1.45), (0.5, 0.5, 0.9)),
    ("RightLowerArm", (-1.2, 0, 1.45), (0.4, 0.4, 0.85)),
    ("RightHand", (-1.65, 0, 1.45), (0.3, 0.35, 0.4)),
    ("LeftUpperLeg", (0.25, 0, -0.55), (0.45, 0.45, 0.95)),
    ("LeftLowerLeg", (0.25, 0, -1.45), (0.4, 0.4, 0.9)),
    ("LeftFoot", (0.25, -0.1, -1.95), (0.42, 0.6, 0.3)),
    ("RightUpperLeg", (-0.25, 0, -0.55), (0.45, 0.45, 0.95)),
    ("RightLowerLeg", (-0.25, 0, -1.45), (0.4, 0.4, 0.9)),
    ("RightFoot", (-0.25, -0.1, -1.95), (0.42, 0.6, 0.3)),
]


def blocky_body(arm):
    """One mesh, one vertex group per bone weight 1.0, and one armature modifier. No GPU, no textures."""
    made = []
    for name, center, size in BODY:
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=center)
        cube = bpy.context.object
        cube.name = "Box_" + name
        cube.dimensions = size
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        group = cube.vertex_groups.new(name=name)
        group.add([v.index for v in cube.data.vertices], 1.0, "REPLACE")
        made.append(cube)
    bpy.ops.object.select_all(action="DESELECT")
    for cube in made:
        cube.select_set(True)
    bpy.context.view_layer.objects.active = made[0]
    bpy.ops.object.join()
    body = bpy.context.object
    body.name = "Body"
    body.parent = arm
    mod = body.modifiers.new("Armature", "ARMATURE")
    mod.object = arm
    mat = bpy.data.materials.new("Body")
    mat.diffuse_color = (0.72, 0.45, 0.3, 1.0)
    body.data.materials.append(mat)
    return body


def apply_pose(arm, pose):
    for bone in arm.pose.bones:
        bone.rotation_mode = "XYZ"
        bone.rotation_euler = (0.0, 0.0, 0.0)
    for name, angles in pose.items():
        bone = arm.pose.bones.get(name)
        if bone is None:
            print("no bone named", name)
            continue
        bone.rotation_euler = tuple(math.radians(a) for a in angles)
    bpy.context.view_layer.update()


def scene_setup(path):
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 8
    scene.cycles.use_denoising = False
    scene.render.resolution_x = 640
    scene.render.resolution_y = 640
    scene.render.resolution_percentage = 100
    scene.render.film_transparent = False
    scene.render.filepath = path
    scene.render.image_settings.file_format = "PNG"

    world = bpy.data.worlds.new("Check")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (0.06, 0.07, 0.09, 1.0)
    world.node_tree.nodes["Background"].inputs[1].default_value = 1.0
    scene.world = world

    cam_data = bpy.data.cameras.new("CheckCam")
    cam_data.lens = 45
    cam = bpy.data.objects.new("CheckCam", cam_data)
    cam.location = (4.2, -5.0, 2.1)
    bpy.context.collection.objects.link(cam)
    scene.camera = cam
    target = bpy.data.objects.new("CheckTarget", None)
    target.location = (0.0, 0.0, 0.55)
    bpy.context.collection.objects.link(target)
    track = cam.constraints.new("TRACK_TO")
    track.target = target
    track.track_axis = "TRACK_NEGATIVE_Z"
    track.up_axis = "UP_Y"

    sun_data = bpy.data.lights.new("Key", "SUN")
    sun_data.energy = 4.0
    sun = bpy.data.objects.new("Key", sun_data)
    sun.location = (3.0, -3.0, 6.0)
    sun.rotation_euler = (math.radians(50), 0.0, math.radians(35))
    bpy.context.collection.objects.link(sun)

    fill_data = bpy.data.lights.new("Fill", "AREA")
    fill_data.energy = 120.0
    fill_data.size = 4.0
    fill = bpy.data.objects.new("Fill", fill_data)
    fill.location = (-3.5, -2.5, 2.5)
    fill.rotation_euler = (math.radians(70), 0.0, math.radians(-55))
    bpy.context.collection.objects.link(fill)


def render(arm, pose, name):
    apply_pose(arm, pose)
    path = os.path.join(OUT, name + ".png")
    scene_setup(path)
    bpy.ops.render.render(write_still=True)
    print("rendered", path)
    return path


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    clip = "all"
    frame = None
    for i, a in enumerate(argv):
        if a == "--clip" and i + 1 < len(argv):
            clip = argv[i + 1]
        if a == "--frame" and i + 1 < len(argv):
            frame = int(argv[i + 1])
    os.makedirs(OUT, exist_ok=True)
    arm = r15_rig.build()
    print("R15 rig:", len(arm.data.bones), "bones")
    blocky_body(arm)

    done = []
    if clip in ("idle", "all"):
        done.append(render(arm, poses.IDLE, "idle"))
    if clip in ("walk", "all"):
        done.append(render(arm, poses.WALK_A, "walk-a"))
        done.append(render(arm, poses.WALK_B, "walk-b"))
    if clip in ("stairs", "all"):
        done.append(render(arm, poses.STAIRS, "stairs"))
    if clip in ("swing", "all"):
        frames = [frame] if frame is not None else sorted(poses.SWING_KEYS)
        for f in frames:
            done.append(render(arm, poses.SWING_KEYS[f], "swing-%02d" % f))
    print("renders:", len(done))
    print("paths:", " ".join(done))


if __name__ == "__main__":
    main()
