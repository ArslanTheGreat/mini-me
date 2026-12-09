# 3D modeling workflow

Hidden Gems now has a real original 3D asset pipeline. The first asset is the **Tideferry**,
a 892-triangle low-poly sailing ship used by the level-1 water vehicle.

## What you need to do

**For me to keep modeling in this chat: nothing.** Blender 4.5 LTS is installed in the
sandbox's ignored `.tools/blender/` directory, and the existing Open Cloud key already has
`asset:write`. I can write the spec, build the mesh, render a preview, export and upload.

**To edit the source yourself:** install Blender 4.5 LTS on your own computer and open
`projects/hidden-gems/assets/original/tideferry/tideferry.blend`. The mesh uses solid
materials, so it opens without missing texture files. You do not need a plugin to inspect or
edit it.

**If you want me to drive your desktop Blender:** that is not possible from this chat. The
sandbox has no route to your home computer. A local Blender MCP bridge would need to listen on
a machine this chat can reach, and no such bridge is configured. The headless pipeline is the
supported path here.

## The rule: spec before geometry

Every model starts as a three-view, seven-landmark sheet in
`projects/hidden-gems/assets/specs/`. The Tideferry sheet is `tideferry.md`; the global rules
are in `specs/README.md`. The sheet fixes:

- front, side and top dimensions;
- Hero, Turnaround and Exploded views;
- seven landmark points;
- pivot and attachment;
- palette and materials;
- collision, LOD, fallback and part counts.

The primitive asset stays in the game until the uploaded mesh loads. A missing, rejected or
unapproved model must not remove a vehicle, seat or prompt.

## Build and preview

```bash
bash scripts/blender/run_blender.sh --background \
  --python scripts/blender/build_tideferry.py
```

This writes the `.blend`, `.glb` and a Cycles CPU preview to
`projects/hidden-gems/assets/original/tideferry/`. The Blender install itself is not committed;
the source script and outputs are. See `scripts/blender/README.md` for the one-time library
setup.

## Upload and wire the ID

```bash
python3 scripts/roblox_upload_asset.py \
  --file projects/hidden-gems/assets/original/tideferry/tideferry.glb \
  --name "Hidden Gems Tideferry (original)" \
  --creator-user-id 12141030203 \
  --out projects/hidden-gems/assets/original/tideferry/upload.json
```

The uploader reads `ROBLOX_API_KEY` from the environment or `.env`, polls the operation and
refuses a rejected asset. It never prints the key. Put the approved ID in
`src/shared/OriginalAssets.luau`, then build, inspect and publish.

## Importer detail

Roblox imports a Blender mesh with multiple materials as **one MeshPart per material**. The
Tideferry therefore loads as 13 MeshParts, not one. `VehicleBay` collects every descendant
`BasePart`, scales the whole model to the target length, centres its bounding box, rotates the
long axis onto chassis +Z when needed, then welds every part and hides the primitive
silhouette. The live inspector checks the real imported part count and garage preload.

## Verification and limits

- The GLB round-trip and the live Open Cloud inspection pass.
- No Roblox Studio viewport, mobile client or physics playtest is available here. The preview
  render shows the model; it does not prove how the mesh looks on a moving ferry, how the
  sails frame the seats, or how the assembly handles in water.
- Keep the primitive fallback in place. Do not make the mesh a collision body or move the
  chassis pivot onto the art.
