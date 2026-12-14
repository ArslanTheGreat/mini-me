"""The R15 walk, authored in Blender and exported for Roblox.

Facing: the character faces -Y. Bone axes were measured with cal.py and cal2.py, so every
number below is a plain local Euler turn on that bone:
  LowerTorso  +X tilts the chest forward      Head -X keeps the head level
  UpperLeg    -X swings the leg forward       LowerLeg +X bends the knee
  UpperArm    -X drops the arm to the side    UpperArm Z+ swings the left arm back
  LowerArm    +X bends the elbow forward once the upper arm hangs down
Run: LD_LIBRARY_PATH=$PWD/.tools/libs2 .tools/blender-4.5.0-linux-x64/blender -b -P blender/walk.py
"""
import bpy, math, os, sys
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r15_rig

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30
CYCLE = 24          # frames for one full stride, 0.80 s
LEAN = 4.0          # body pitch, the owner's 3 to 5
HIP = 14.0          # upper leg swing each way
KNEE = 18.0         # knee bend on the swing leg
ANKLE = 6.0
SWING = 18.0        # shoulder swing
ELBOW = 70.0        # held bend; 90 on a 0.9 long forearm reads as a straight arm forward
DROP = 68.0         # upper arm hangs beside the trunk, a little out
OPEN = 6.0          # taken off the drop so the elbows stay clear of the hips
BOUNCE = 0.10       # studs of hip rise, once per stride
NAMES = None


def clear(arm):
    for pb in arm.pose.bones:
        pb.rotation_mode = "XYZ"
        pb.rotation_euler = (0.0, 0.0, 0.0)
        pb.location = (0.0, 0.0, 0.0)


def pose_at(arm, p):
    clear(arm)
    b = arm.pose.bones
    tau = math.pi * 2
    s = math.sin(tau * p)
    c = math.cos(tau * p)
    left, right = s, -s
    knee_l = max(0.0, math.sin(tau * p - math.pi / 2))     # highest as the leg swings through
    knee_r = max(0.0, math.sin(tau * p + math.pi / 2))
    r = math.radians

    b["LowerTorso"].rotation_euler = (r(LEAN), 0, 0)
    b["Head"].rotation_euler = (r(-LEAN), 0, 0)
    b["HumanoidRootPart"].location = (0, 0, BOUNCE * abs(c))

    b["LeftUpperLeg"].rotation_euler = (r(-HIP * left), 0, 0)
    b["RightUpperLeg"].rotation_euler = (r(-HIP * right), 0, 0)
    b["LeftLowerLeg"].rotation_euler = (r(KNEE * knee_l), 0, 0)
    b["RightLowerLeg"].rotation_euler = (r(KNEE * knee_r), 0, 0)
    b["LeftFoot"].rotation_euler = (r(-ANKLE * knee_l), 0, 0)
    b["RightFoot"].rotation_euler = (r(-ANKLE * knee_r), 0, 0)

    # one expression for both arms, which makes them swing opposite each other
    b["LeftUpperArm"].rotation_euler = (r(-(DROP - OPEN)), 0, r(SWING * left))
    b["RightUpperArm"].rotation_euler = (r(-(DROP - OPEN)), 0, r(SWING * left))
    b["LeftLowerArm"].rotation_euler = (r(ELBOW), 0, 0)
    b["RightLowerArm"].rotation_euler = (r(ELBOW), 0, 0)


def build_action(arm, name="HG_walk", keys=8):
    arm.animation_data_create()
    act = bpy.data.actions.new(name)
    arm.animation_data.action = act
    for i in range(keys + 1):          # the last key repeats the first, so the loop closes
        pose_at(arm, (i % keys) / keys)
        f = 1 + i * CYCLE / keys
        for pb in arm.pose.bones:
            pb.keyframe_insert("rotation_euler", frame=f)
            pb.keyframe_insert("location", frame=f)
    for fc in act.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "BEZIER"
    return act


def report(arm):
    scene = bpy.context.scene
    for f in (1, 4, 7, 10, 13, 16, 19, 22):
        scene.frame_set(f)
        dg = bpy.context.evaluated_depsgraph_get()
        a = arm.evaluated_get(dg)
        tip = lambda n: a.matrix_world @ a.pose.bones[n].tail
        lf, rf, lh, rh = tip("LeftFoot"), tip("RightFoot"), tip("LeftHand"), tip("RightHand")
        lt = a.pose.bones["LowerTorso"]
        d = (a.matrix_world @ lt.tail) - (a.matrix_world @ lt.head)
        lean = math.degrees(d.angle(Vector((0, 0, 1)), 0.0))
        print(f"f{f:02d} footL z{lf.z:+.2f} y{lf.y:+.2f} | footR z{rf.z:+.2f} y{rf.y:+.2f} "
              f"| handL y{lh.y:+.2f} z{lh.z:+.2f} | handR y{rh.y:+.2f} z{rh.z:+.2f} | lean {lean:.1f}")


def render_check(arm):
    """Four stills on the CPU, so the pose can be looked at without a display."""
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 12
    scene.render.resolution_x = 360
    scene.render.resolution_y = 480
    cam_data = bpy.data.cameras.new("Cam")
    cam = bpy.data.objects.new("Cam", cam_data)
    bpy.context.collection.objects.link(cam)
    cam.location = (0, -8, 1.0)
    cam.rotation_euler = (math.radians(90), 0, 0)
    scene.camera = cam
    sun = bpy.data.objects.new("Sun", bpy.data.lights.new("Sun", "SUN"))
    bpy.context.collection.objects.link(sun)
    sun.rotation_euler = (math.radians(60), 0, math.radians(25))
    sun.data.energy = 4
    out = os.path.join(HERE, "preview")
    os.makedirs(out, exist_ok=True)
    for f in (1, 7, 13, 19):
        scene.frame_set(f)
        scene.render.filepath = os.path.join(out, f"bwalk-{f:02d}.png")
        bpy.ops.render.render(write_still=True)
    print("rendered to", out)


if __name__ == "__main__":
    arm = r15_rig.build()
    act = build_action(arm)
    print("action", act.name, "frames", tuple(act.frame_range))
    report(arm)
    bpy.context.scene.render.fps = FPS
    bpy.context.scene.frame_start = 1
    bpy.context.scene.frame_end = CYCLE
    render_check(arm)
    fbx = os.path.join(HERE, "HG_walk.fbx")
    bpy.ops.export_scene.fbx(filepath=fbx, use_selection=False, bake_anim=True,
                             bake_anim_use_all_bones=True, bake_anim_use_nla_strips=False,
                             bake_anim_force_startend_keying=True, add_leaf_bones=False)
    print("exported", fbx)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, "walk.blend"))
