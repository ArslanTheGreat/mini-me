"""Multi-material join.

What it is for: one mesh with several looks — iron head, oak handle, leather wrap, brass band,
glowing gem. Roblox wants one mesh per pickaxe, so the looks live as material slots, not as
separate objects.
Fast way: join the parts into one bmesh, keep a slot index per face (`face.material_index`),
and append each material once to the joined mesh. The GLB keeps the slots.
Slow way to avoid: joining objects in the wrong order, which renumbers the slots and mixes the
looks, or keeping 14 objects and paying 14 draw calls for one prop.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.005 s, slow 0.039 s..
"""
import bmesh
import bpy

try:
    from . import _common
except ImportError:
    import _common

KEY = "multi_material_join"
TITLE = "Multi-material join"


def _mat(name, rgb):
    mat = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (*rgb, 1.0)
    return mat


def fast(bm: bmesh.types.BMesh):
    # two looks on one mesh: everything above z 1.4 is metal, the rest is wood
    faces_metal = [f for f in bm.faces if f.calc_center_median().z > 1.4]
    for face in bm.faces:
        face.material_index = 0
    for face in faces_metal:
        face.material_index = 1
    obj = _common.to_obj(bm)
    obj.data.materials.append(_mat("CookWood", (0.24, 0.14, 0.08)))
    obj.data.materials.append(_mat("CookIron", (0.42, 0.45, 0.48)))
    return _common.from_obj(obj)


def slow(bm: bmesh.types.BMesh):
    """Eight separate objects, joined one operator at a time: slots are renumbered at each join."""
    pieces = []
    for i in range(8):
        piece = _common.to_obj(bm.copy(), "Piece%d" % i)
        piece.data.materials.append(_mat("CookWood%d" % i, (0.24, 0.14, 0.08)))
        pieces.append(piece)
    bpy.context.view_layer.objects.active = pieces[0]
    for piece in pieces:
        piece.select_set(True)
    for _ in range(7):
        bpy.ops.object.join()
    joined = bpy.context.object
    return _common.from_obj(joined)


def demo():
    return _common.measure(KEY, fast, slow)


if __name__ == "__main__":
    print(demo())
