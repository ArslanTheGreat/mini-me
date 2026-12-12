# Original Tideferry mesh

This is a project-owned 3D asset, not a KayKit/CC0 download. It was authored for Hidden Gems
in **Blender 4.5.14 LTS** in background mode. No third-party model, texture, logo or copied
game asset is included.

## Files

| File | Purpose |
| --- | --- |
| `tideferry.blend` | Editable Blender source, including the preview camera and lights |
| `tideferry.glb` | Self-contained GLB upload source; 13 solid PBR materials, no external textures |
| `tideferry-preview.png` | 800 × 500 Cycles CPU hero preview, not a game screenshot |
| `tideferry-front.png` | 640 × 480 orthographic front turnaround |
| `tideferry-side.png` | 640 × 480 orthographic side turnaround |
| `tideferry-top.png` | 640 × 480 orthographic top turnaround |
| `upload.json` | Approved Roblox asset metadata and SHA-256 |

## Geometry

- 892 triangles; one joined source mesh with 13 material slots.
- Roblox imports the GLB as **13 MeshParts**, one per material, all welded into one visual
  assembly by `src/server/VehicleBay.luau`.
- Bounds: **8.40 × 11.01 × 15.82 studs** (width × height × length).
- Pivot at the hull waterline centre; longest dimension scaled to the `OriginalAssets`
  `targetSize` of **15.8** studs.
- The hull is double-ended, so the runtime's long-axis correction cannot reverse the steering.
- Every imported part is non-colliding, non-queryable, massless and welded. The chassis and
  four seats remain the gameplay body. The primitive ferry stays as the fallback.

## Roblox asset

- **Asset ID:** `110614759292387`
- **Type:** `Model`
- **Display name:** Hidden Gems Tideferry (original)
- **Moderation:** Approved on 2026-12-08
- **Owner:** experience creator user `12141030203`
- **SHA-256:** `84b545315f8388b6fc25ab22a1786ea7edbe8996cc5ae3788efaa5e23044f46c`

## Rebuild

```bash
bash scripts/blender/run_blender.sh --background \
  --python scripts/blender/build_tideferry.py
```

The source spec is [`assets/specs/tideferry.md`](../../specs/tideferry.md). Re-upload with
[`scripts/roblox_upload_asset.py`](../../../../../scripts/roblox_upload_asset.py); the key
is read from `.env` and is never printed.

## Verification

- GLB round-trip in Blender: one source mesh, 13 materials, 892 triangles, expected bounds.
- Open Cloud upload: HTTP 200, operation completed, asset approved.
- Live place version 78 inspection: `ferry_original_mesh_parts=13`,
  `ferry_original_mesh_size=8.40×11.01×15.82`, `ferry_original_garage_loaded=true`, and the
  assembly probe reported **13 parts, 13 welds, all 10 fallback names hidden, collision-free**.
- The object-level clearance pass rejects low accessories inside the 2.4-stud seat band, and a
  second triangle-level pass checks the exported mesh against all four seat boxes. The stern
  cargo sits on a raised rack, the cabin back glass was removed, and the bow rail has no
  crossbar across the seats.
- **Not visually played.** No Roblox Studio viewport is available here. The hero and three
  turnaround previews were inspected; the in-game framing, sail motion (there is none) and
  ferry handling were not.
