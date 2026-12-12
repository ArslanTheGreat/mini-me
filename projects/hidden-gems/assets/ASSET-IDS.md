# Asset ids — the record of every uploaded asset

Master's rule: nobody places an unrecorded asset. If an asset has no row here, it does not exist.

Every id below came from `scripts/roblox_upload_asset.py` (Open Cloud, Model asset, creator 12141030203),
moderation state Approved, uploaded 2026-12-12. The `-upload.json` beside each GLB carries the same id and
the SHA-256 of the exact bytes sent. The v1 records (`upload.json`, `*-upload.json` without `-v2`) are
untouched and still pin the v1 files.

| name | tier | asset id | triangles | upload date | GLB |
|---|---|---|---|---|---|
| Starter Pickaxe | 1 (starter) | `86947868246397` | 5192 | 2026-12-12 | `projects/hidden-gems/assets/original/pickaxes/starter.glb` |
| Steel Pickaxe | 2 (steel) | `140627048036560` | 8000 | 2026-12-12 | `projects/hidden-gems/assets/original/pickaxes/steel.glb` |
| Titanium Pickaxe | 3 (titanium) | `90872020148274` | 8000 | 2026-12-12 | `projects/hidden-gems/assets/original/pickaxes/titanium.glb` |
| Obsidian Pickaxe | 4 (obsidian) | `118844165238489` | 7998 | 2026-12-12 | `projects/hidden-gems/assets/original/pickaxes/obsidian.glb` |
| Void-Forged Pickaxe | 5 (void) | `112812882707286` | 8000 | 2026-12-12 | `projects/hidden-gems/assets/original/pickaxes/void.glb` |
| Tideferry v2 | world vehicle | `79697472158784` | 4136 | 2026-12-12 | `projects/hidden-gems/assets/original/tideferry/tideferry-v2.glb` |
| Volcanic Forge v2 | world structure | `76288193469596` | 3452 | 2026-12-12 | `projects/hidden-gems/assets/original/world/structure/structure_volcanicforge-v2.glb` |

## Where each id is used in code

| asset | code |
|---|---|
| the five pickaxes | `src/shared/PickaxeTiers.luau` (`tiers[].mesh`), used by `src/shared/Pickaxe.luau` as the MeshPart MeshId |
| tideferry v2 | `src/shared/PickaxeTiers.luau` (`structures.tideferry.mesh`) |
| volcanic forge v2 | `src/shared/PickaxeTiers.luau` (`structures.volcanicforge.mesh`) |

## Mesh route, decided 2026-12-12

A script in BETA cannot set `MeshPart.MeshId` (the engine answers "cannot write 'MeshId' (lacking capability
NotAccessible)"), and `InsertService:LoadAsset` of these models is refused as not authorized. So:

- The five pickaxe meshes are **uploaded, placed by hand, not by script**. The tool that a player holds is
  built from parts at the authored metre proportions (3.3 studs on the longest axis, head 1.10 studs wide).
- The day a MeshPart with the real mesh is placed in `ReplicatedStorage.ToolMeshes` under the tier key
  (`starter`, `steel`, `titanium`, `obsidian`, `void`), `Pickaxe.build` clones it instead, because a clone
  keeps its MeshId. No code change is needed.
- The ferry and the forge v2 meshes are placed the same way: by hand in the place, id on record here.

## Unrecorded

None. Seven assets were uploaded in this pass and all seven have a row.
