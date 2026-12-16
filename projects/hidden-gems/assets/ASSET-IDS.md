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
| Pickaxe (grab3d, CC0) | every tier, the imported mesh | `90558398660798` | 5640 | 2026-12-13 | `projects/hidden-gems/assets/cc0/grab3d/pickaxe/pickaxe.glb` |
| Pickaxe mesh part (the mesh inside it) | the MeshPart in `ReplicatedStorage.ToolMeshes.starter` | `135832411190704` | 5640 | 2026-12-13 | `projects/hidden-gems/assets/cc0/grab3d/pickaxe/pickaxe.glb` |
| Pickaxe swing (ours) | the tool animation, Action2 | `74454413073147` | 0 | 2026-12-13 | `projects/hidden-gems/assets/original/pickaxe-swing/pickaxe-swing.rbxm` |
| Pickaxe swing retry (ours) | the one Studio retry the owner allowed; 5 keys sent, 0 read back | `02b4da28de1c9c01cd093d0417428647` | 0 | 2026-12-13 | built in Studio Edit from `Shared/PickaxeClip` |
| Locomotion idle (Roblox R15 default) | the player's idle, all R15 | `507766388` | 0 | 2026-12-13 | Roblox default pack, used by id, Roblox Terms of Use |
| Locomotion walk (Roblox R15 default) | the player's walk at 18 studs/s | `507777826` | 0 | 2026-12-13 | Roblox default pack, used by id, Roblox Terms of Use |
| Locomotion run (Roblox R15 default) | the player's sprint at 26 studs/s | `507767714` | 0 | 2026-12-13 | Roblox default pack, used by id, Roblox Terms of Use |
| Locomotion jump (Roblox R15 default) | the player's jump, one shot | `507765000` | 0 | 2026-12-13 | Roblox default pack, used by id, Roblox Terms of Use |
| Locomotion fall (Roblox R15 default) | the player's fall, looped | `507767968` | 0 | 2026-12-13 | Roblox default pack, used by id, Roblox Terms of Use |

## Where each id is used in code

| asset | code |
|---|---|
| the pickaxe meshes | `src/shared/PickaxeLadder.luau` (`OWNED_MESHES`, `OWNED_META`), read by `src/shared/PickaxeTiers.luau`; `src/shared/Pickaxe.luau` clones `ReplicatedStorage.ToolMeshes.<template>` where `template` is the rung's `borrow` (`starter`, `steel`, `titanium`, `obsidian`, `void`) |
| the pickaxe swing | `src/shared/PickaxeClip.luau` (`CLIP_ID`), played by `src/shared/PickaxeSwing.luau` at Action2 |
| the five locomotion clips | `src/shared/LocomotionSet.luau` (`IDS`), played by `src/client/Locomotion.luau`, one at a time. Pass 153: Roblox's Ninja Animation Package (bundle 75) - idle 656117400, walk 656121766, run 656118852, jump 656117878, fall 656115606 |
| tideferry v2 | `src/shared/PickaxeTiers.luau` (`structures.tideferry.mesh`) |
| volcanic forge v2 | `src/shared/PickaxeTiers.luau` (`structures.volcanicforge.mesh`) |

## Mesh route, decided 2026-12-12, used 2026-12-13

A script in BETA cannot set `MeshPart.MeshId` (the engine answers "cannot write 'MeshId' (lacking capability
NotAccessible)"), and `InsertService:LoadAsset` and `AssetService:CreateMeshPartAsync` both fail for these
assets in this build. So a mesh is **placed once, by hand** through the Studio asset insert, and a script
clones the placed part, because a clone keeps its MeshId.

- Pass 142 used that: `ReplicatedStorage.ToolMeshes.starter` is a MeshPart with MeshId
  `rbxassetid://135832411190704`, the mesh Roblox made from the grab3d GLB (Model asset `90558398660798`), with
  the SurfaceAppearance the import brought (colour, normal, metal and roughness at 2K). `Pickaxe.build` clones
  it as the tool's `Handle` and scales it to 3.3 studs on its longest axis.
- Pass 170 points each tier rung at its borrowed template: wood/stone `starter`, copper/iron `steel`,
  gold/crystal `titanium`, obsidian `obsidian`, uranium `void`. **Studio work still owed:** the owner must place
  the five already-owned Blender pick meshes as MeshParts under `ReplicatedStorage.ToolMeshes.starter`,
  `.steel`, `.titanium`, `.obsidian` and `.void` (ids above and in `PickaxeLadder.OWNED_MESHES`), replacing
  the CC0 `starter` part and creating the other four. Until then a missing template falls back to the part
  handle. No mesh was uploaded again.
- The ferry and the forge v2 meshes are placed the same way: by hand in the place, id on record here.
- The swing animation is a different route: `scripts/roblox_upload_asset.py --asset-type Animation` takes the
  `.rbxm` from `scripts/pickaxe_swing_clip.py`. The asset is Approved but the engine loads it with **0
  keyframes** (four uploads, two text and two binary, 13 Dec 2026). The owner allowed one more try through
  Studio: 5 keys sent, asset **02b4da28de1c9c01cd093d0417428647**, **0 read back** on 13 Dec 2026. That route
  is closed; `PickaxeSwing` drives the same five keys itself, and the answer is in the pickaxe README.
- Pass 189 tried the same route for the walk: `art/blender/HG_walk.rbxmx` (24 frames at 30 fps, 8 keys, loop
  closed, 15 nested poses, every weight 1) uploaded with `--asset-type Animation --content-type model/x-rbxm`
  as asset **136400383016824**, moderation Approved. In Play it loads with **Length 0.000** while the stock walk
  507777826 loads 0.667, so the engine reads no keyframes from it. `model/x-rbxm` is the only content type the
  API accepts for an animation (`application/xml`, `text/xml`, `application/octet-stream` and
  `application/x-rbxm` are all refused with "not supported yet"). The Open Cloud animation route is closed for
  our clips; the walk stays on the stock clip through `LocomotionSet.FALLBACK` until a clip is uploaded from
  Studio's Animation Editor.

## Unrecorded

None. Ten assets now have a row: the seven of pass 122 and the three of pass 142.
