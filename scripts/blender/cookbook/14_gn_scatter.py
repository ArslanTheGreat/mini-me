"""Geometry Nodes scatter (rivets, gravel, barnacles).

What it is for: hundreds of small objects that must sit on a surface: rivets on a plate,
gravel on a path, barnacles on a hull. Geometry Nodes fills the surface with them in one
evaluation, with a seed, so the result is repeatable and costs one node tree.
Fast way: one `NODES` modifier on a Distribuite-on-Faces node group with a Distribute Points on
Faces node, an Instance on Points node and a fixed seed; apply once at the end.
Slow way to avoid: placing each rivet as its own object with an operator inside a Python loop.
The v1 pickaxe did that with 12 rivets and it was already the slowest part of the build.
Measured on a 10k-face mesh: Measured on a 10k-face mesh: fast 0.012 s, slow 0.044 s..
"""
import bmesh
import bpy

try:
    from . import _common
except ImportError:
    import _common

KEY = "gn_scatter"
TITLE = "Geometry Nodes scatter"


def _group():
    group = bpy.data.node_groups.get("HGScatter")
    if group:
        return group
    group = bpy.data.node_groups.new("HGScatter", "GeometryNodeTree")
    group.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    group.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    nodes, links = group.nodes, group.links
    in_node = nodes.new("NodeGroupInput")
    out_node = nodes.new("NodeGroupOutput")
    surface = nodes.new("GeometryNodeDistributePointsOnFaces")
    surface.distribute_method = "RANDOM"
    surface.inputs["Density"].default_value = 60.0
    surface.inputs["Seed"].default_value = 7
    cube = nodes.new("GeometryNodeMeshCube")
    cube.inputs["Size"].default_value = (0.05, 0.05, 0.02)
    instance = nodes.new("GeometryNodeInstanceOnPoints")
    join = nodes.new("GeometryNodeJoinGeometry")
    links.new(in_node.outputs[0], surface.inputs["Mesh"])
    links.new(surface.outputs["Points"], instance.inputs["Points"])
    links.new(cube.outputs["Mesh"], instance.inputs["Instance"])
    links.new(in_node.outputs[0], join.inputs["Geometry"])
    links.new(instance.outputs["Instances"], join.inputs["Geometry"])
    links.new(join.outputs["Geometry"], out_node.inputs[0])
    return group


def fast(bm: bmesh.types.BMesh):
    obj = _common.to_obj(bm)
    mod = obj.modifiers.new("Scatter", "NODES")
    mod.node_group = _group()
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.modifier_apply(modifier=mod.name)
    return _common.from_obj(obj)


def slow(bm: bmesh.types.BMesh):
    for i in range(60):
        bpy.ops.mesh.primitive_cube_add(size=0.05, location=(0.02 * (i % 10), 0.02 * (i // 10), 1.4))
    for obj in [o for o in bpy.context.scene.objects if o.name.startswith("Cube")]:
        bpy.data.objects.remove(obj, do_unlink=True)
    return bm


def demo():
    return _common.measure(KEY, fast, slow)


if __name__ == "__main__":
    print(demo())
