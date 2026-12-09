#!/usr/bin/env python3
"""Headless 3-view + hero preview renderer (Linux/macOS, no Roblox Studio, no GPU, no Blender).

Gives an agent real PNGs to open and judge. Install once:

    pip install trimesh matplotlib numpy

Inputs (either or both):

    --glb path.glb [...]     any glTF/GLB mesh (KayKit assets, Blender exports)
    --parts parts.json       a Roblox-style part list (see below)

Output: <out>/<name>_front.png, _side.png, _top.png, _hero.png and <name>_sheet.png
(all four in one image).

parts.json:

    {"name": "pickaxe_t1", "parts": [
      {"shape": "box|cylinder|sphere|wedge", "size": [x,y,z], "pos": [x,y,z],
       "rot": [rx,ry,rz],                     # degrees, optional
       "color": "#8a5a2b", "neon": false, "label": "handle"}
    ]}

Cylinders are along the Y axis (Roblox convention for Part Shape=Cylinder is X; here Y keeps
it upright). Units are studs. The renderer prints the overall bounding box so it can be
compared with the spec's section 1.

This is a preview, not Roblox's renderer: lighting and materials are approximate. It answers
"does the silhouette read, are proportions right, is anything floating or detached", which is
what a spec-vs-reference comparison needs.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import trimesh  # noqa: E402
from mpl_toolkits.mplot3d.art3d import Poly3DCollection  # noqa: E402

VIEWS = {
    # name: (elev, azim) Y is up
    "front": (0, -90),
    "side": (0, 0),
    "top": (90, -90),
    "hero": (22, -55),
}


def _rot(deg):
    rx, ry, rz = (math.radians(v) for v in deg)
    m = trimesh.transformations.euler_matrix(rx, ry, rz, "sxyz")
    return m


def part_mesh(p: dict) -> trimesh.Trimesh:
    sx, sy, sz = p["size"]
    shape = p.get("shape", "box")
    if shape == "box":
        m = trimesh.creation.box(extents=(sx, sy, sz))
    elif shape == "cylinder":
        m = trimesh.creation.cylinder(radius=max(sx, sz) / 2, height=sy, sections=24)
        m.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, [1, 0, 0]))  # Z->Y up
        m.apply_scale([1, 1, 1])
    elif shape == "sphere":
        m = trimesh.creation.icosphere(subdivisions=2, radius=0.5)
        m.apply_scale([sx, sy, sz])
    elif shape == "wedge":
        v = np.array(
            [
                [-0.5, -0.5, -0.5],
                [0.5, -0.5, -0.5],
                [0.5, -0.5, 0.5],
                [-0.5, -0.5, 0.5],
                [-0.5, 0.5, 0.5],
                [0.5, 0.5, 0.5],
            ]
        )
        f = [[0, 2, 1], [0, 3, 2], [3, 4, 5], [3, 5, 2], [0, 4, 3], [1, 2, 5], [0, 1, 5], [0, 5, 4]]
        m = trimesh.Trimesh(vertices=v * [sx, sy, sz], faces=f)
    else:
        raise ValueError(f"unknown shape {shape!r}")
    m.apply_transform(_rot(p.get("rot", [0, 0, 0])))
    m.apply_translation(p["pos"])
    return m


def hex_rgb(h: str):
    h = h.lstrip("#")
    return tuple(int(h[i : i + 2], 16) / 255 for i in (0, 2, 4))


def collect(args):
    """Return list of (mesh, rgb, neon, label)."""
    items = []
    name = args.name
    for g in args.glb or []:
        sc = trimesh.load(g, force="scene")
        for geom in sc.dump():
            rgb = (0.7, 0.7, 0.75)
            vc = getattr(geom.visual, "main_color", None)
            if vc is not None:
                rgb = tuple(c / 255 for c in vc[:3])
            items.append((geom, rgb, False, Path(g).stem))
        name = name or Path(g).stem
    if args.parts:
        spec = json.loads(Path(args.parts).read_text())
        name = name or spec.get("name", "parts")
        for p in spec["parts"]:
            items.append(
                (
                    part_mesh(p),
                    hex_rgb(p.get("color", "#999999")),
                    bool(p.get("neon")),
                    p.get("label", ""),
                )
            )
    return name or "preview", items


def shade(mesh, base, neon, light):
    n = mesh.face_normals
    d = np.clip(n @ light, 0, 1)
    k = np.ones_like(d) if neon else 0.35 + 0.65 * d
    rgb = np.clip(np.array(base)[None, :] * k[:, None] + (0.25 if neon else 0), 0, 1)
    return rgb


def draw(ax, items, view, bounds):
    elev, azim = VIEWS[view]
    light = np.array([0.4, 0.8, 0.45])
    light /= np.linalg.norm(light)
    for mesh, base, neon, _ in items:
        tris = mesh.vertices[mesh.faces]
        # Matplotlib's Z is up; the Roblox/Y-up scene is plotted as (x, z, y).
        tris = tris[:, :, [0, 2, 1]]
        pc = Poly3DCollection(tris, linewidths=0.15, edgecolors=(0, 0, 0, 0.25))
        pc.set_facecolor(shade(mesh, base, neon, light))
        ax.add_collection3d(pc)
    lo, hi = bounds
    c = (lo + hi) / 2
    r = float(np.max(hi - lo)) / 2 * 1.05
    ax.set_xlim(c[0] - r, c[0] + r)
    ax.set_ylim(c[2] - r, c[2] + r)
    ax.set_zlim(c[1] - r, c[1] + r)
    ax.set_box_aspect((1, 1, 1))
    ax.view_init(elev=elev, azim=azim)
    ax.set_axis_off()
    ax.set_title(view, fontsize=9)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--glb", nargs="*")
    ap.add_argument("--parts")
    ap.add_argument("--name")
    ap.add_argument("--out", default="state/previews")
    a = ap.parse_args()
    if not a.glb and not a.parts:
        ap.error("give --glb and/or --parts")

    name, items = collect(a)
    if not items:
        print("no geometry found", file=sys.stderr)
        return 2
    allv = np.vstack([m.vertices for m, *_ in items])
    lo, hi = allv.min(0), allv.max(0)
    size = hi - lo
    print(f"{name}: {len(items)} parts, bbox X={size[0]:.2f} Y={size[1]:.2f} Z={size[2]:.2f} studs/units")
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    for v in VIEWS:
        fig = plt.figure(figsize=(4, 4), dpi=140)
        ax = fig.add_subplot(111, projection="3d")
        draw(ax, items, v, (lo, hi))
        fig.savefig(out / f"{name}_{v}.png", bbox_inches="tight", facecolor="white")
        plt.close(fig)
    fig = plt.figure(figsize=(10, 2.8), dpi=140)
    for i, v in enumerate(VIEWS):
        ax = fig.add_subplot(1, 4, i + 1, projection="3d")
        draw(ax, items, v, (lo, hi))
    fig.suptitle(f"{name} bbox {size[0]:.2f} x {size[1]:.2f} x {size[2]:.2f}", fontsize=9)
    fig.savefig(out / f"{name}_sheet.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"wrote {out}/{name}_sheet.png (+ front/side/top/hero)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
