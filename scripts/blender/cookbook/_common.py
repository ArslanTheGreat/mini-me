"""One rig for every cookbook page: the same 10k-face mesh, one stopwatch, one record.

Every technique module has the same three names:
    fast(bm)   the bmesh or modifier route we now use;
    slow(bm)   the route we avoid (operator per element, or a modifier applied per object);
    demo()     returns the measured record.

`run_all.py` calls demo() on each module, prints the table and stamps the measured seconds
back into each module's docstring, so the number in the code is a real number from a real run
on this machine.
"""
from __future__ import annotations

import json
import os
import time

import bmesh
import bpy
from mathutils import Matrix

FACES = 10000  # the face budget the timings are quoted against


def base_bm(target: int = FACES) -> bmesh.types.BMesh:
    """A sphere with about `target` triangles, plus a few sharp features to edit."""
    bm = bmesh.new()
    u = 74
    v = 74
    bmesh.ops.create_uvsphere(bm, u_segments=u, v_segments=v, radius=1.5, matrix=Matrix())
    for i, vert in enumerate(sorted(bm.verts, key=lambda x: x.co.z)[:12]):
        vert.co.x += 0.25 * (1 if i % 2 else -1)
    bm.normal_update()
    return bm


def tris(bm: bmesh.types.BMesh) -> int:
    return sum(max(1, len(f.verts) - 2) for f in bm.faces)


def to_obj(bm, name="Cook"):
    mesh = bpy.data.meshes.new(name + "Mesh")
    bm.to_mesh(mesh)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    bpy.context.view_layer.objects.active = obj
    return obj


def from_obj(obj) -> bmesh.types.BMesh:
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    bpy.data.objects.remove(obj, do_unlink=True)
    return bm


def op_slow(bm, op, repeat=6):
    """The route to avoid: write the mesh out, enter Edit mode, run an operator `repeat` times.

    Each call rebuilds the depsgraph and pushes undo, which is where the seconds go.
    """
    obj = to_obj(bm)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    for _ in range(repeat):
        op()
    bpy.ops.object.mode_set(mode="OBJECT")
    return from_obj(obj)


def timed(fn, bm):
    start = time.perf_counter()
    out = fn(bm)
    return time.perf_counter() - start, out


def measure(key: str, fast, slow, note: str = "") -> dict:
    bm = base_bm()
    faces, triangles = len(bm.faces), tris(bm)
    fast_bm = bm.copy()
    fast_s, _ = timed(fast, fast_bm)
    fast_bm.free()
    slow_bm = bm.copy()
    slow_s, _ = timed(slow, slow_bm)
    slow_bm.free()
    bm.free()
    record = {"key": key, "faces": faces, "tris": triangles,
              "fast_s": round(fast_s, 4), "slow_s": round(slow_s, 4),
              "ratio": round(slow_s / fast_s, 1) if fast_s else 0.0, "note": note}
    path = os.environ.get("COOKBOOK_OUT")
    if path:
        with open(path, "a", encoding="utf-8") as handle:
            handle.write(json.dumps(record) + "\n")
    print(f"[cook] {key}: fast {fast_s:.3f} s, slow {slow_s:.3f} s on {triangles} tris", flush=True)
    return record
