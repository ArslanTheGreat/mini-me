# GLB models in Roblox — practical note (15 Dec 2026)

GLB is one binary glTF with mesh, materials, textures and optionally rigs/animation. Best for authored props and optional custom-rigged creatures; not for the R6 player. Check each asset's licence yourself.

## 1. How a GLB gets into Roblox

- **Studio:** **File → Import** (Home tab Import; older name Import 3D / Ctrl+M). Pick the `.glb`; docs list `.fbx`/`.obj`/`.gltf` and describe `.glb`/`.gltf` import hierarchy. Drag-drop into the viewport is not documented officially — use File → Import. In Import Preview check warnings; set **Scale Unit** (`Studs` default, `Meter` for 1 unit = 1 m); keep **Upload to Roblox** on and use **Import Only As Model** for a tool/prop; click **Import**; right-click the asset → **Copy Asset ID** (Model ID).
- **Without Studio — Open Cloud:** `POST https://apis.roblox.com/assets/v1/assets` with `assetType: "Model"` and the `.glb` as `fileContent` (`model/gltf-binary`); API key needs `assets` read/write. Poll the returned Operation ID to moderation `Approved`. One asset per call, max **20 MB**; imports as a `Model` with `MeshPart`s and textures (permanent, uploaded as package). Open Cloud cannot archive/delete Models — use Creator Dashboard. GLB cannot be uploaded as assetType `Mesh` (`Mesh` accepts only Roblox internal `model/x-file-mesh-data` from Asset Delivery).
- **Creator Store:** distribution, not an import API; not needed for our own game. Upload is free. Public listing needs age/ID verification, account 2+ days and good standing; limits per 30 days: **200 models verified / 10 unverified**. Selling is USD only. No Robux for normal Development Item uploads; avatar/UGC fees do not apply.
- **With Studio MCP — yes:** built-in MCP `open_cloud_invoke` uploads from an approved local folder (publish/manage-assets permission; place must belong to a published game), then `insert_asset` inserts by numeric Model ID; `execute_luau` sets properties/clones. Official `rbx-import-asset` flow: upload GLB, wait for moderation, insert, fix scale/rotation/anchoring. Plain Luau cannot import a local `.glb` or upload. Our BETA build also refuses `MeshPart.MeshId` writes and `InsertService:LoadAsset`, so place once and clone.
- **Moderation:** async (`Reviewing` → `Approved`/`Rejected`), usually hours; unapproved assets are not usable by players. Record every used ID in `projects/hidden-gems/assets/ASSET-IDS.md`.

## 2. What survives import

- **Meshes/hierarchy:** static props become a `Model` of `MeshPart`(s) with `SurfaceAppearance`. Hierarchy: top `Model` → inner `Model` per glTF mesh → one `MeshPart` per primitive; nodes kept (name clashes get `_Node`). Set props `Anchored = true`.
- **Materials/textures:** PBR colour, OpenGL normal, roughness, metalness and emissive maps survive; basic textures and vertex colours too. **One material per MeshPart:** extra material slots become extra primitives/`MeshPart`s. One UV set in 0..1 only.
- **Rigs:** rigs and skinned meshes import. Root joint at origin; freeze transforms (scale 1, rotation 0); max 4 bone influences per vertex. `_Att` objects become `Attachment`s (caged/body meshes); `_OuterCage`/`_InnerCage` become WrapTarget/WrapLayer.
- **Animation:** glTF skeletal animation is real imported data in local `AnimSaves` (server-side; historically `ServerStorage/RBX_ANIMSAVES`), not just a viewport preview. Model import takes one track per export; Animation Clip Editor (glTF, 2026) handles multiple clips. It stays local: upload as an Animation asset and load through `Animator` to play in a live game. Check clip length/keys in Play — earlier uploads in this project loaded 0 keys.
- **Not kept:** blend shapes, multiple UV sets, one MeshPart with several materials; >20,000 tris is flagged/decimated. Material colours can drop; repaint in code if needed. Apply transforms/orientation in Blender first.

## 3. Limits, cost and where it does not fit

- **Mesh:** max **20,000 tris** per MeshPart (~65,535 vertices), **2,048 studs** per dimension, 4 bone influences/vertex, one material and one UV set per mesh. **Texture:** max **4096×4096**; small props/pickaxes **256–1024** (one 256×256 palette can cover a pack). **Upload:** one Model/call, **20 MB**; free for our use.
- **The stock R6 player avatar can never be a GLB.** The player stays six R6 rig parts (`Head`, `Torso`, `Left/Right Arm`, `Left/Right Leg`) with R6 Motor6D joints. GLB can supply held meshes, props or separate custom-rigged NPC/creatures, not the player body.
- **Not a fit for:** code-built collision/hitboxes, vein/crystal logic, boundary walls, runtime `MeshId` writes. Simple parts and the R6 crew stay unless a model genuinely looks better.

## 4. Free CC0 candidates (triangles as listed on the source page)

| Asset | Triangles | Licence | Link |
|---|---:|---|---|
| Grab3D Pickaxe (already in the project) | 5,640 | CC0 1.0 | [direct GLB](https://grab3d.com/dl/pickaxe/pickaxe.glb) · [page](https://grab3d.com/models/tools/pickaxe) |
| Kenney Survival Kit `tool-pickaxe` (upgraded: 220) | 148 | CC0 | [official pack](https://kenney.nl/assets/survival-kit) · [zip](https://kenney.nl/media/pages/assets/survival-kit/4065a8185b-1712149243/kenney_survival-kit.zip) · [Poly Pizza mirror, 100 tris](https://poly.pizza/m/UHZH2OoWCS) |
| Quaternius Stone Pickaxe (Diamond also 328) | 328 | CC0 per Poly Pizza listing | [Poly Pizza](https://poly.pizza/m/pvOeJ5EcpW) · [official pack](https://quaternius.com/packs/ultimaterpg.html) |
| Avramania Haystack 02, low-poly medieval | 2,768 | CC0 Public Domain | [Sketchfab](https://sketchfab.com/3d-models/haystack-02-low-poly-medieval-cc0-063ed22cd7d44b3490aa3b21acba0180) |
| Avramania Axe, low-poly medieval (Shovel 368) | 334 | CC0 Public Domain | [Sketchfab](https://sketchfab.com/3d-models/axe-low-poly-medieval-cc0-b8142e327147499a83add0dfcb1a32d9) |

Source notes: [Poly Pizza](https://poly.pizza/) is per-model licence (CC0 or CC-BY), no login for GLTF/GLB; Kenney's zip is CC0; Quaternius packs may be QAL v1.0 or CC0 — read the included licence. The [Sketchfab CC0 + Downloadable filter](https://sketchfab.com/search?features=downloadable&licenses=7c23a1ba438d4306920229c12afcb5f9&type=models) needs a free account; original downloads may be FBX/glTF/zip (re-export `.glb` in Blender), and the licence field beats "CC0" in the title.

## 5. What this means for Hidden Gems now

**Use GLB for:** one low-poly model per pickaxe tier (1–3k tris; existing Grab3D 5,640 reuse), hand tools (axe, shovel, hammer, lantern), village/camp/mine props (barrels, crates, fences, signposts, haystacks, workbenches, anvils, tents), world structures (ferry/forge already GLB), and optional custom-rigged creature NPCs. **Not for** the R6 player, code-built collision/gameplay geometry, or simple code parts. Creature rigs need Roblox-compatible bones plus separately uploaded, tested animations; keep the current crew for now.

**Steps when Master is in Studio:**

1. Prepare `.glb` in Blender: apply transforms; one material/mesh; <=20k tris/mesh; textures <=1–2K for props; origin at prop base or handle centre; pickaxe head **-X**, butt **+X**.
2. Studio → **File → Import** (Ctrl+M) → choose `.glb` → check warnings → Scale Unit (`Meter` if modelled in metres), `Upload to Roblox` on, `Import Only As Model` → **Import**; props `Anchored = true`; rename.
3. Right-click → **Copy Asset ID**; add a row to `projects/hidden-gems/assets/ASSET-IDS.md` (ID, source `.glb`, licence, tris) and save the `.glb` under `projects/hidden-gems/assets/`. No unrecorded assets.
4. Tool: move the imported MeshPart into `ReplicatedStorage.ToolMeshes.<name>` as the template (scripts clone it). Pickaxe: check 3.3-stud length, `HGGrip` on `Right Arm`, fit and one swing in Play; adjust grip only if origin/orientation differs. Props: keep a template in `ServerStorage`, clone/anchor from code. Creature: verify rig, upload animations, test in Play.
5. **No Studio window?** Run `python3 scripts/roblox_upload_asset.py --file <glb> --name "<name>" --creator-user-id 12141030203 --out <out>-upload.json` (free, 20 MB, polls moderation). When Approved, insert the Model by ID in Studio by hand or via MCP (`open_cloud_invoke` upload + `insert_asset`). Record the ID first.

Official references: [Studio Importer](https://create.roblox.com/docs/studio/importer) · [Open Cloud assets](https://create.roblox.com/docs/cloud/guides/usage-assets) · [Mesh requirements](https://create.roblox.com/docs/building-and-visuals/external-modeling/mesh-requirements) · [Texture specifications](https://create.roblox.com/docs/art/modeling/texture-specifications) · [Studio MCP](https://create.roblox.com/docs/studio/mcp) · [MCP + Open Cloud](https://create.roblox.com/docs/studio/mcp-open-cloud) · [Creator Store](https://create.roblox.com/docs/production/creator-store).
