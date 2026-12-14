import bpy, math, sys, os
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r15_rig
arm = r15_rig.build()
bpy.context.view_layer.update()
def tip(name):
    dg = bpy.context.evaluated_depsgraph_get()
    a = arm.evaluated_get(dg)
    return a.matrix_world @ a.pose.bones[name].tail
base = {n: tip(n).copy() for n in ("RightHand","RightFoot","Head")}
print("rest", {k: tuple(round(v,2) for v in val) for k,val in base.items()})
for bone in ("RightUpperArm","RightLowerArm","RightUpperLeg","RightLowerLeg","LowerTorso","Head"):
    for ax in range(3):
        for pb in arm.pose.bones:
            pb.rotation_mode = "XYZ"; pb.rotation_euler = (0,0,0)
        bpy.context.view_layer.update()
        pb = arm.pose.bones[bone]
        e = [0,0,0]; e[ax] = math.radians(30); pb.rotation_euler = e
        bpy.context.view_layer.update()
        what = "RightHand" if "Arm" in bone else ("Head" if bone in ("LowerTorso","Head") else "RightFoot")
        t = tip(what)
        d = t - base[what]
        print(f"{bone:14s} axis{'XYZ'[ax]} +30 -> {what} delta x{d.x:+.2f} y{d.y:+.2f} z{d.z:+.2f}")
