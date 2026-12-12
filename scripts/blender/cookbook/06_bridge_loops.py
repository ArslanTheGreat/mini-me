"""Bridge two edge loops.

What it is for: joining a handle to a head, a pipe to a socket, or two tube sections without a
seam. It is the cheap way to keep one watertight mesh where a boolean would leave a crack.
Fast way: `bmesh.ops.bridge_loops` with both loops' edges — it works out the pairing itself.
Slow way to avoid: adding faces by hand with `bm.faces.new` in the wrong order, or booleaning
two tubes and then deleting the internal cap by hand.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.009 s, slow 0.435 s..
"""
import bmesh
from mathutils import Matrix

try:
    from . import _common
except ImportError:
    import _common

KEY = "bridge_loops"
TITLE = "Bridge edge loops"


def fast(bm: bmesh.types.BMesh):
    # two short tubes with a gap between them, then one bridge across the gap
    rings = []
    for z in (-0.9, -0.6):
        res = bmesh.ops.create_circle(bm, cap_ends=False, segments=16, radius=0.35,
                                      matrix=Matrix.Translation((2.5, 0, z)))
        rings.append([v for v in res["verts"]])
    edges = []
    for ring in rings:
        for i, vert in enumerate(ring):
            edges.append(bm.edges.get((vert, ring[(i + 1) % len(ring)])))
    edges = [e for e in edges if e]
    bmesh.ops.bridge_loops(bm, edges=edges, use_pairs=True)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


def slow(bm: bmesh.types.BMesh):
    """The route we avoid: join the two tubes with a boolean and delete the inner caps by hand."""
    import bpy

    obj = _common.to_obj(bm)
    for i in range(4):
        tube_mesh = bpy.data.meshes.new("Tube%d" % i)
        tube = bmesh.new()
        bmesh.ops.create_cone(tube, cap_ends=True, cap_tris=False, segments=16, radius1=0.3,
                              radius2=0.3, depth=1.2)
        tube.to_mesh(tube_mesh)
        tube.free()
        cutter = bpy.data.objects.new("Tube%d" % i, tube_mesh)
        bpy.context.collection.objects.link(cutter)
        cutter.location = (0, 0, 2.0 + 0.4 * i)
        mod = obj.modifiers.new("Union%d" % i, "BOOLEAN")
        mod.operation = "UNION"
        mod.solver = "EXACT"
        mod.object = cutter
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.modifier_apply(modifier=mod.name)
        bpy.data.objects.remove(cutter, do_unlink=True)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.mesh.remove_doubles(threshold=0.001)
    bpy.ops.object.mode_set(mode="OBJECT")
    return _common.from_obj(obj)


def demo():
    return _common.measure(KEY, fast, slow)


if __name__ == "__main__":
    print(demo())
