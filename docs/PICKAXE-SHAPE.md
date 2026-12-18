# PICKAXE-SHAPE - why the BETA pickaxe drew as a plain block on a stick

Repo-side investigation, TEST ONLY, 0 Studio Play frames. No save, no publish. Protected
`Pickaxe.luau` was read only and is unchanged (`sha256 153f021c...`, 18367 bytes in BETA and
map). This page records what the repo can prove and the exact Studio Edit steps for the
guardian. It does not guess the live contents of the BETA place.

## Short answer

The older 15070-byte BETA `Pickaxe.luau` does **not** always build the part fallback. It already
clones `ReplicatedStorage.ToolMeshes.<template>` when that child is a `MeshPart`, and falls back
to the two plain parts only when the template is missing or is not a `MeshPart`.

The plain block on a stick is the two-part fallback (`Handle` cylinder 3.30 x 0.18 x 0.18 and
welded `Head` 0.24 x 0.30 x 2.20). With the old script and the current tier records, Play takes
that path only when `ReplicatedStorage.ToolMeshes` or the wanted child (`starter` for Wood and
Stone) is missing, renamed, or not a `MeshPart`. Repo records say `ToolMeshes.starter` was a
MeshPart with MeshId `rbxassetid://135832411190704` in BETA at v401, but no repo record checks
it after the v794 restore or in the current v828 place. A read-only guardian probe of the Edit
datamodel must say which of the three cases is true. The fix is content and place-side only:
push main's `Pickaxe.luau` and `Tools.luau` content into the Studio Edit datamodel (content
from main, no source edit) and, if absent or not a MeshPart, place the starter MeshPart from
`ToolMeshes` by hand.

## 1. Older BETA `Pickaxe.luau` (15070 bytes): never forces the fallback

- `docs/V794-VS-MAIN-AUDIT.md` line 155 records BETA `ReplicatedStorage.Shared.Pickaxe` at
  `15070` bytes. `baseline/pickaxe-v794/shared/Pickaxe.luau` is `15070` bytes, sha256
  `3ede88cba891...`, the same bytes as the v794 restore commit `cdca180fc`
  (`Complete v794 restore: restore all BETA v794 scripts`). The current main file is `18367`
  bytes, sha256 `153f021c...`.
- The 15070-byte file already contains the pass-142 mesh path and the pass-154 fallback:
  - `meshTemplate(record)` finds `ReplicatedStorage:FindFirstChild("ToolMeshes")`, takes
    `record.template or "starter"`, and returns the child only when `template:IsA("MeshPart")`.
  - `Pickaxe.build` sets `HandleKind` to `mesh` or `parts`, uses
    `template and template:Clone() or fallbackHandle()`, and calls `fallbackHead(tool, handle)`
    only `if not template`.
  - The print line names the path:
    `[Pick] <name>: mesh template ReplicatedStorage.ToolMeshes.<template>` or
    `[Pick] <name>: no mesh in ReplicatedStorage.ToolMeshes.<template>, part fallback stands in (shaft 3.30 x 0.18 x 0.18, head 2.20)`.
- `git diff cdca180fc 5744b8a3a -- .../Pickaxe.luau` adds only input guards (Pass 21-29 and
  Pass 47: non-Instance arguments, non-finite sizes, bad tier indices and non-table config).
  The mesh lookup, clone and fallback choice did not change between 15070 and 18367.
- Older BETA `Tools.luau` is `11773` bytes, the same bytes as pass 154 `45605926e` and the v794
  restore. It wraps `Pickaxe.build` for `id == "pickaxe"` and does not build a pickaxe shape
  itself. Main `Tools.luau` is `20629` bytes (`sha256 9fd4a447...`); the extra code is input
  guards plus the tier look (`applyPickaxeLook`: tint, trim, wrap and `SurfaceAppearance`).
  The old `Tools.luau` is not the reason the shape is a block.

## 2. Does the mesh template exist in the place per repo records?

Records that show it **did** exist in BETA:

- `captures/p154/PICKAXE-RUN-PLAY.md` (BETA place `102583151469622`, Play on saved v401,
  13 Dec 2026): read in Edit before the save, `ReplicatedStorage.ToolMeshes.starter` was a
  `MeshPart`, `rbxassetid://135832411190704`, size 0.857 x 0.074 x 0.578 studs. In the same
  Play session both paths were proved: mesh present gave `HandleKind=mesh`, `Handle(MeshPart)`;
  the folder was renamed inside Play only gave `HandleKind=parts`, `Handle(Part)+Head(Part)`,
  then renamed back. Nothing was saved from that session.
- `docs/ASSET-REGISTER.md`: `135832411190704` is `ReplicatedStorage.ToolMeshes.starter` in the
  place; the MeshPart is the grab3d CC0 pickaxe (Model `90558398660798`, 5,640 triangles).
- `projects/hidden-gems/assets/ASSET-IDS.md` line 20 and
  `projects/hidden-gems/assets/cc0/grab3d/pickaxe/README.md`: the MeshPart was cloned into
  `ReplicatedStorage.ToolMeshes.starter`.
- `docs/PICKAXE-TIERS-PLAY-RUNBOOK.md` (Step 1) and `docs/PICKAXE-LADDER.md` (lines 95-100,
  16 Dec 2026) say the current `ToolMeshes.starter` is still the CC0 starter MeshPart
  (`135832411190704`) and must be replaced with the owned starter (`86947868246397`). They
  also say the other four borrowed templates do not exist yet and must be created:
  `steel` (`140627048036560`), `titanium` (`90872020148274`), `obsidian`
  (`118844165238489`), `void` (`112812882707286`).

What the repo does **not** hold:

- `baseline/pickaxe-v794` is a script snapshot only (20 `.luau` files and a README). It has no
  place instance list, so it cannot prove whether the v794 place kept
  `ReplicatedStorage.ToolMeshes`.
- There is no `.rbxlx`/`.rbxl` or parts snapshot of the BETA place in the repo; the only
  `Hidden Gems.rbxlx` is the Rojo map build.
- Guardian sweep 23 (14:02 CST, recorded in `docs/BUCK-HANDOFF.md` and `BOARD-BUFFY.md`) read
  the Edit scripts only. It reported `Pickaxe.luau` 15070 vs main 18367 and `Tools.luau` 11773
  vs main 20629, plus the other pickaxe scripts SAME. It did not record the children of
  `ReplicatedStorage.ToolMeshes`, a MeshId, or a `ClassName`.

So repo records prove the template existed at v401 and that the 16 Dec docs treated it as still
present, but no record proves it survived the v794 restore or is present in the current BETA
saved place (v828 per earlier guardian records). The current Play report of a plain block is
direct evidence that the lookup is failing now for `starter`: either the `ToolMeshes` folder is
gone, the `starter` child is gone or differently named, or `starter` is not a `MeshPart`. The
old `Pickaxe.luau` and old `Tools.luau` cannot cause that by themselves.

## 3. Exact minimal fix (no protected source edit)

The rule is content from main into the Studio Edit datamodel, no repository source edit, no
save and no publish. Protected `Pickaxe.luau` stays untouched in the repo.

### Step A - read-only Edit probe (guardian, BETA Studio Edit)

Run this in the Studio Edit command bar and keep the printed lines with the proof:

```lua
local rs = game:GetService("ReplicatedStorage")
local folder = rs:FindFirstChild("ToolMeshes")
print("ToolMeshes", folder and folder.ClassName)
if folder then
  for _, child in ipairs(folder:GetChildren()) do
    print(" child", child.Name, child.ClassName, child:IsA("MeshPart") and child.MeshId or "-",
      child:IsA("BasePart") and tostring(child.Size) or "-")
  end
end
local shared = rs:FindFirstChild("Shared")
for _, name in ipairs({"Pickaxe", "Tools", "PickaxeTiers", "PickaxeLadder"}) do
  local scriptObj = shared and shared:FindFirstChild(name)
  print(" script", name, scriptObj and #scriptObj.Source or "missing")
end
```

- If `ToolMeshes` is missing, or `starter` is missing or prints anything other than
  `MeshPart true rbxassetid://...`, Step C is required.
- If `starter` is already a `MeshPart` with a non-empty MeshId and Play still shows a plain
  block, stop and capture the `[Pick]` Output line and the tool's `HandleKind`, `MeshTemplate`
  and `Handle` class before changing anything.

### Step B - push main content into BETA Studio Edit (guardian, content only)

- Write main's `projects/hidden-gems-beta/src/shared/Pickaxe.luau` (`18367` bytes, sha256
  `153f021c0278137f5499ebb58839867f75ea01c7d9daf3606bb0de189edcfd92`) into
  `ReplicatedStorage.Shared.Pickaxe` and verify bytes equal main after the write.
- Write main's `projects/hidden-gems-beta/src/shared/Tools.luau` (`20629` bytes, sha256
  `9fd4a447163c380d70f90855ab637e15b40622ccd1e71cd1e6d6f79bc17ff4d4`) into
  `ReplicatedStorage.Shared.Tools` and verify bytes equal main after the write.
- Confirm `PickaxeTiers` (main sha256 `aa014206...`) and `PickaxeLadder` (main sha256
  `08406d63...`) in Edit are SAME as main; if not, push those two content copies too so the
  template map matches main. Confirm `ToolOwn` still matches main (`6772df17...`).
- This is not an edit to the protected file in the repo. It only makes the Studio Edit script
  content match main, with no save and no publish.

### Step C - place the starter MeshPart by hand (Studio Edit)

The place must have:

- Folder `ReplicatedStorage.ToolMeshes` (exact name).
- Child `starter`, a **MeshPart** from the placed CC0 asset:
  - MeshId `rbxassetid://135832411190704` (the MeshPart inside Model `90558398660798`), or the
    owned starter MeshPart `86947868246397` if replacing it per the runbook.
  - Properties on the placed MeshPart: `Anchored = true`, `CanCollide = false`,
    `CanTouch = false`, `CanQuery = false`; keep its `SurfaceAppearance` if present; remove any
    scripts that came with the asset.
  - Head at `-X`, butt at `+X`, matching the grip frame (`C1 = +0.3833 * Size.X`). The CC0
    MeshPart measured `0.857 x 0.074 x 0.578` and `Pickaxe.fit` scales it to about
    `3.300 x 0.285 x 2.225` studs.
- The old v401 record says the folder was renamed inside Play only and renamed back; if a
  leftover `ToolMeshes2` or similar exists, restore the exact name `ToolMeshes` and child name
  `starter`, or move the MeshPart back under `ToolMeshes.starter`.

For tiers 3-8 to show a mesh too (not required to fix Wood/Stone today), create the four owned
Blender MeshParts described in `docs/PICKAXE-TIERS-PLAY-RUNBOOK.md` Step 1 under
`ReplicatedStorage.ToolMeshes`: `steel` `140627048036560`, `titanium` `90872020148274`,
`obsidian` `118844165238489`, `void` `112812882707286`. Until they exist, Copper, Iron, Gold,
Crystal, Obsidian and Uranium still take the part fallback and print the missing-template line.
Wood and Stone use `starter`.

### Step D - fresh Play and what Master should see

1. Switch Studio to Edit, confirm Steps A-C, then press Play again. A Play session that started
   before the Edit writes keeps the old scripts.
2. Output should show `[Pick] Wood Pickaxe: mesh template ReplicatedStorage.ToolMeshes.starter`.
   If it instead shows `no mesh in ReplicatedStorage.ToolMeshes.starter, part fallback stands
   in`, the template is still missing or not a MeshPart; repeat Step A/C.
3. The tool in hand should read `HandleKind = mesh`, `MeshTemplate = starter`, and its `Handle`
   should be a **MeshPart** with the MeshId above, fitted near `3.300 x 0.285 x 2.225` studs.
4. Master should see a stylised pickaxe: curved steel head, honey-wood handle, leather grip and
   thin gold ring (5,640-triangle CC0 mesh), head up from the right fist with the shaft on the
   shoulder; not a rectangular block welded to a cylinder. The grip and carry motion stay on
   the existing `Motor6D` `HGGrip` and Right Shoulder `C0` path.
5. With only `starter` placed, Wood and Stone show the mesh; higher tiers show the mesh only
   after their borrowed template MeshParts are placed. With none of `steel`, `titanium`,
   `obsidian`, `void`, those tiers still look like the fallback on purpose.

## 4. Tests that pin mesh vs fallback, and tier template fields

Existing focused tests were run here on main and pass:

```text
python3 -m unittest scripts.test.test_pickaxe_tier_templates scripts.test.test_pickaxe_assets scripts.test.test_r6_audit_round11 -q
Ran 48 tests in 0.031s
OK
```

Tests that pin the mesh/fallback source behaviour (all offline source checks; none can see the
live place):

- `scripts/test/test_pickaxe_assets.py`
  - `test_the_handle_is_the_imported_mesh`: pins `FindFirstChild("ToolMeshes")`,
    `template:Clone()`, no `mesh.MeshId =` write, and `PickaxeTiers.mesh` values `asset =
    90558398660798`, `meshPart = 135832411190704`, `triangles = 5640`, `template = "starter"`.
  - `test_there_is_no_modelled_pickaxe_left`: pins removal of the old modelled pickaxe code.
- `scripts/test/test_pickaxe_tier_templates.py`
  - `test_each_rung_names_its_borrowed_template`: pins wood/stone -> `starter`, copper/iron ->
    `steel`, gold/crystal -> `titanium`, obsidian -> `obsidian`, uranium -> `void`.
  - `test_tier_rows_read_borrow_and_its_mesh_metadata_from_the_ladder`: pins `template = borrow`,
    `mesh = ownedMesh`, `meshPart = ownedMesh`, `tris = meta.tris`, `glb = meta.glb` and that
    the old shared starter template did not come back.
  - `test_owned_mesh_ids_and_metadata_match_asset_ids`: checks all five `OWNED_MESHES` ids,
    triangle counts and GLB files against `projects/hidden-gems/assets/ASSET-IDS.md`; the five
    GLB files exist on disk.
  - `test_pickaxe_build_clones_the_borrowed_template_and_stamps_it`: pins `record.template or
    "starter"`, `MeshTemplate` attribute and the `"mesh template ReplicatedStorage.ToolMeshes."`
    print string.
  - `test_toolown_rebuilds_on_beta_pick_or_template_change_before_equip`: pins `ToolOwn`
    rebuilding a stale pickaxe on tier, `MeshTemplate` or `HandleKind` mismatch.
- `scripts/test/test_r6_audit_round11.py`: pins `fallbackHead` at `-handle.Size.X / 2 + 0.22`
  on the far `-X` end, `fallbackHead(tool, handle)` called from `Pickaxe.build`, and the
  fallback geometry clearance from the R6 fist.
- `scripts/test/test_pickaxe_pass23_round02.py`: pins the handle-size guard after
  `template and template:Clone() or fallbackHandle()`.
- `scripts/test/test_pickaxe_pass26_round01.py` and `test_pickaxe_pass24_round05.py`: slice
  `Pickaxe.gripFrames` up to `meshTemplate`, so they depend on this structure.
- `scripts/test/test_pickaxe_pass48_round20.py`: pins `local wanted = record and record.template`
  in `ToolOwn`.
- `scripts/test/test_project_tree.py`: allows `ToolMeshes` as a hand-placed folder, so a place
  without a Rojo entry for it is expected.

Tier template map on main (`PickaxeTiers.tiers` reads `PickaxeLadder.rows`):

| tier | key | template (`borrow`) | mesh = meshPart id | placed template in BETA per records |
| --- | --- | --- | --- | --- |
| 1 | wood | `starter` | `86947868246397` | `starter` recorded at v401 as CC0 MeshPart `135832411190704`; current state unverified |
| 2 | stone | `starter` | `86947868246397` | same as wood |
| 3 | copper | `steel` | `140627048036560` | `steel` not placed per 16 Dec docs |
| 4 | iron | `steel` | `140627048036560` | `steel` not placed |
| 5 | gold | `titanium` | `90872020148274` | `titanium` not placed |
| 6 | crystal | `titanium` | `90872020148274` | `titanium` not placed |
| 7 | obsidian | `obsidian` | `118844165238489` | `obsidian` not placed |
| 8 | uranium | `void` | `112812882707286` | `void` not placed |

All eight `meshPart`/`mesh`/`template` fields are valid records: every template name is one of
the five keys in `PickaxeLadder.OWNED_MESHES`, every id has an `ASSET-IDS.md` row, and every GLB
exists. The gap is place placement: only `starter` is recorded as ever placed, and it is not
recorded in the current BETA place.

## Safety and limits

- TEST ONLY, 0 Studio Play frames; no save, no publish; no Studio bridge on this VM.
- No repository source changed. `Pickaxe.luau` stays protected and unedited; BETA and map
  copies stay byte-identical at `153f021c...`.
- The live BETA Edit contents were not read here; Step A is the missing read-only proof.
- `SAVE-LOCK.md`, Boofy's 13 read-only files and movement stay untouched.

## 5. Follow-up 2026-12-18 16:05 CST - starter mesh truth and the missing steel/titanium/obsidian/void templates

Repo and Roblox asset investigation only. TEST ONLY, 0 Studio Play frames, no source edit, no
save, no publish. The guardian push `00aebd286` (15:30 CST) and the walk-around check
(15:37 CST) are read and kept. Protected `Pickaxe.luau` is still `18367` bytes, sha256
`153f021c...`, in BETA and map.

### 5.1 What the place has now

- Guardian read-only Edit probe (15:30 CST): `ReplicatedStorage.ToolMeshes` is a Folder with
  one child `starter`: MeshPart, MeshId `rbxassetid://135832411190704`, Size
  `0.857 x 0.074 x 0.578`, `Anchored = true`, `CanCollide = false`, `CanTouch = false`,
  `CanQuery = false`, `Massless = true`, child `SurfaceAppearance`, no scripts, parent
  `ReplicatedStorage` (not Workspace).
- Main content was written into Studio Edit and byte-verified: `Shared.Pickaxe` 18367 bytes
  sha256 `153f021c...`, `Shared.Tools` 20629 bytes sha256 `9fd4a447...`; `PickaxeTiers`,
  `PickaxeLadder` and `ToolOwn` already matched main and were not written.
- Guardian live Play (session started before those Edit writes) read Wood Pickaxe
  `HandleKind=mesh`, `MeshTemplate=starter`, `Handle=MeshPart`, Size
  `3.300 x 0.285 x 2.225`, MeshId `rbxassetid://135832411190704`. Output had
  `[Pick] Wood Pickaxe: mesh template ReplicatedStorage.ToolMeshes.starter`.
- Only `starter` exists. Copper and higher tiers still print the fallback, for example
  `Copper Pickaxe: no mesh in ReplicatedStorage.ToolMeshes.steel, part fallback stands in
  (shaft 3.30 x 0.18 x 0.18, head 2.20)`; that is the plain block on a stick.
- No fresh Play look confirmation from Master yet.

### 5.2 The real `starter` mesh and whether a texture or SurfaceAppearance is needed

`starter` is the CC0 grab3d pickaxe, not a flat block and not textureless:

- Roblox asset API (`economy.roblox.com/v2/assets/<id>/details`, 18 Dec 2026):
  `135832411190704` is a Mesh (`AssetTypeId 4`, name `mesh`), creator `Mundane_Lion`, created
  `2026-12-13T00:34:28Z`; model `90558398660798` is `HG Pickaxe grab3d CC0 timber`, Model
  (`AssetTypeId 10`), created `2026-12-13T00:34:34Z`.
- Repo `projects/hidden-gems/assets/cc0/grab3d/pickaxe/pickaxe.glb` (526,068 bytes, sha256
  `4d4934af...`): one mesh, one primitive, one material `pickaxe_body_pbr`, three embedded
  PBR images (base colour, normal, metallic-roughness; 2K per its README).
- Its authored dimensions are X `-0.47..+0.387` (0.857 studs long), Y `0..0.074` (0.074
  thick), Z `-0.289..+0.289` (0.578 across the head). The stylised curved steel head,
  honey-wood handle, leather grip and gold ring come from that mesh and its colour map.
- So `TextureID` empty, `Material = Plastic`, grey `Color = (163, 162, 165)` and raw Size
  `0.857 x 0.074 x 0.578` (shown as `0.86 x 0.07 x 0.58`) are normal for this MeshPart. Its
  look comes from the child `SurfaceAppearance` maps, which override `TextureID`, `Material`
  and `Color`. The 0.074 Y side is the pickaxe's thin side at its true 0.857 m size, not a
  flat plate. `Pickaxe.fit` scales the longest axis x3.85 to `3.300 x 0.285 x 2.225`.
- **No texture upload or mesh replacement is needed** while the child `SurfaceAppearance`
  has non-empty maps. The guardian probe printed only the child's class, so add this
  read-only check in Edit (command bar) and keep the lines with the proof:

```lua
local starter = game.ReplicatedStorage.ToolMeshes:FindFirstChild("starter")
local sa = starter and starter:FindFirstChildOfClass("SurfaceAppearance")
print("starter", starter and starter.ClassName, starter and starter.MeshId, starter and tostring(starter.Size))
print("sa", sa and sa.ColorMap, sa and sa.NormalMap, sa and sa.MetalnessMap, sa and sa.RoughnessMap,
  sa and tostring(sa.Color), sa and tostring(sa.Transparency), sa and sa.AlphaMode)
```

  Expected: `ColorMap`, `NormalMap`, `MetalnessMap` and `RoughnessMap` each print a non-empty
  `rbxassetid://...`; `Color` white; `Transparency` 0. If any map is empty or the mesh looks
  untextured grey in fresh Play, insert Model `90558398660798` again, take its MeshPart with
  its `SurfaceAppearance`, rename it `starter`, and set the flags in 5.4; a script cannot
  write `MeshPart.MeshId`.

### 5.3 The four owned Blender pickaxes are not single-MeshPart drop-ins

All five owned ids are Approved Model assets created 2026-12-12 (Roblox API, 18 Dec 2026):
`86947868246397` Starter, `140627048036560` Steel, `90872020148274` Titanium,
`118844165238489` Obsidian, `112812882707286` Void-Forged. Their GLBs under
`projects/hidden-gems/assets/original/pickaxes/` are 3.58 MB to 3.98 MB and are not one-piece
MeshParts:

| key | GLB primitive count / materials | embedded textures | authored axes in GLB |
| --- | --- | --- | --- |
| `starter` | 4: `dark_oak`, `leather`, `forged_iron`, `gem_crystal` | 12 (3 PBR maps each, 1024) | handle along Y, head at +Y, pick tip -Z, thin along X |
| `steel` | 4: same four | 12 | same |
| `titanium` | 4: same four | 12 | same |
| `obsidian` | 5: same four + `cave_rock` | 15 (1024) | same |
| `void` | 5: same four + `cave_rock` | 15 (2048 maps) | same |

- **They split on import.** `docs/GLB-MODELS.md` records one material per MeshPart; extra
  material slots become extra MeshParts. Inserting one owned Model gives 4 or 5 MeshParts,
  not the "single MeshPart" that `docs/PICKAXE-TIERS-PLAY-RUNBOOK.md` Step 1 expects.
  `Pickaxe.build` clones exactly one `MeshPart` template as `Handle`, so cloning one chunk
  would show only that material's faces (for example the handle without the head).
- **Their axis is wrong for the grip.** The GLBs run along Y (head at +Y, about 1.15 m
  after node scale); `Pickaxe.gripFrames` and `C1 = +0.3833 * Size.X` expect the placed
  mesh's long axis along X with the head at -X and the butt at +X (the CC0 layout).
  Rotating a template's CFrame does not rotate mesh-local axes, because `HGGrip` sets the
  part frame from `C0`/`C1`. A clean owned template needs a re-export rotated in mesh data.
- The owned meshes do carry their own textures (12 or 15 embedded maps), so a single-material
  re-export would also need a SurfaceAppearance; they are not texture-free.

### 5.4 Options for the missing `steel`, `titanium`, `obsidian`, `void`

| option | what it does | source change | verdict |
| --- | --- | --- | --- |
| **A. Clone `starter` under the four names in Studio Edit** | Place 4 exact copies of the CC0 MeshPart as `steel`, `titanium`, `obsidian`, `void`. All 8 tiers use the CC0 mesh; existing `PickaxeTiers.LOOK` + `Tools.applyPickaxeLook` already tint each tier, add wrap/collar/pommel trim and use flat Slate for obsidian/uranium. | none | **Recommended now.** Zero repo edit, zero model/feel edit, all tiers print the mesh path and show a real pickaxe with distinct colour/material. |
| **B. Change every rung's `borrow` to `starter`** | Edit `PickaxeLadder.rows` so all eight tiers name `starter`; same visual result as A through the ladder instead of the place. | `PickaxeLadder.luau` data edit + pins/docs | Not needed today. It changes the tier template identity, breaks `test_pickaxe_tier_templates` pins (`WANT_BORROW`, all five `OWNED_MESHES` used) and needs a guardian push of Ladder. Keep only as fallback if Master wants the ladder itself to read `starter` for all eight. |
| **C. Add four owned MeshPart templates from the current uploads** | Place `steel`, `titanium`, `obsidian`, `void` from the owned Blender GLBs. | none for placement, but blocked by 5.3 | Blocked: import gives 4-5 MeshParts and wrong axis. Needs new single-primitive, single-atlas, head-at-`-X` GLB re-exports, new Model uploads, new `ASSET-IDS.md` / register / ladder id rows and Master approval. |

### 5.5 Recommended fix - exact Studio Edit steps (guardian, BETA Studio Edit)

No repository source, no `PickaxeLadder` edit, no `Pickaxe.luau` edit, no save, no publish.

1. Run the read-only `SurfaceAppearance` probe in 5.2 and keep the lines.
2. In Studio **Edit** (not only the running Play datamodel), select
   `ReplicatedStorage.ToolMeshes.starter` and duplicate it four times. Rename the four new
   children to the exact names `steel`, `titanium`, `obsidian`, `void`. Leave `starter`
   unchanged. Do not rotate, do not resize, do not change MeshId, do not add `TextureID`.
3. Each of the five children must read:

| property / child | required value |
| --- | --- |
| parent | `ReplicatedStorage.ToolMeshes` (Folder) |
| Name | `starter`, `steel`, `titanium`, `obsidian`, `void` (exact, lowercase) |
| ClassName | `MeshPart` (`IsA("MeshPart") = true`) |
| MeshId | `rbxassetid://135832411190704` (all five, the CC0 grab3d mesh) |
| Size | `Vector3.new(0.857, 0.074, 0.578)` (keep the starter's exact size) |
| Anchored | `true` |
| CanCollide / CanTouch / CanQuery | `false` / `false` / `false` |
| Massless | `true` |
| Transparency | `0` |
| child | exactly one `SurfaceAppearance` with maps from `starter`; no scripts, no extra parts |
| TextureID / Material / Color | leave as `starter` has them (empty / `Plastic` / grey); `SurfaceAppearance` supplies the look |

4. Read back all five in Edit with this read-only snippet and keep the lines:

```lua
for _, name in ipairs({"starter", "steel", "titanium", "obsidian", "void"}) do
  local p = game.ReplicatedStorage.ToolMeshes:FindFirstChild(name)
  local sa = p and p:FindFirstChildOfClass("SurfaceAppearance")
  print(name, p and p.ClassName, p and p:IsA("MeshPart"), p and p.MeshId, p and tostring(p.Size),
    p and p.Anchored, p and p.CanCollide, p and p.CanQuery, sa and "SurfaceAppearance" or "no SA")
end
```

5. Start a **fresh** Play (a Play session that began before the Edit duplicates does not see
   them). Check `Output` and the tool attributes. Expected first build line per rung:
   - Wood / Stone: `[Pick] <name>: mesh template ReplicatedStorage.ToolMeshes.starter`
   - Copper / Iron: `[Pick] <name>: mesh template ReplicatedStorage.ToolMeshes.steel`
   - Gold / Crystal: `[Pick] <name>: mesh template ReplicatedStorage.ToolMeshes.titanium`
   - Obsidian: `[Pick] Obsidian Pickaxe: mesh template ReplicatedStorage.ToolMeshes.obsidian`
   - Uranium: `[Pick] Uranium Pickaxe: mesh template ReplicatedStorage.ToolMeshes.void`
   No tier prints `part fallback stands in`.
6. Each tool should read `HandleKind = mesh`, `MeshTemplate` = its template name, and
   `Handle` a MeshPart near `3.300 x 0.285 x 2.225` with MeshId
   `rbxassetid://135832411190704`. The existing tier look still applies: wood tint
   `188,154,112`, stone `148,152,150`, copper `176,116,78`, iron `142,148,152`, gold
   `176,148,92`, crystal `132,156,164`, obsidian `54,58,64` with `flat = true` (removes the
   cloned `SurfaceAppearance`, Material `Slate`), uranium `132,148,126` with `flat = true`
   (`Slate`); trim/wrap parts are the same `HG_Look_Wrap`, `HG_Look_Collar`, `HG_Look_Pommel`.
   Use the Server view `player:SetAttribute("BETA_Pick", n)` to check a tier quickly.
7. No save and no publish. If Master confirms the look, the next Play proof can be the
   pass 57-60 checklist and the tier look check in `docs/PICKAXE-FEEL.md`.

### 5.6 What Master must approve

1. **Option A now:** clone `starter` to `steel`, `titanium`, `obsidian`, `void` in BETA
   Edit so all eight tiers show the CC0 pickaxe with the existing tier tint and trim. This
   keeps every code file, the pickaxe model and the feel scripts unchanged; the four higher
   templates then have the same silhouette as `starter`, separated by colour/material.
2. **Option C later, only if per-tier blade shapes are wanted:** approve new single-material
   GLB re-exports of the owned Blender picks (one primitive/atlas, head at -X, butt at +X),
   new Model uploads and new `ASSET-IDS.md` / register / ladder id rows. Until then the owned
   uploaded GLBs cannot be used as single-MeshPart templates.
3. **Fresh Play look:** confirm Wood Pickaxe on the CC0 starter shows the textured curved
   pickaxe (not a grey flat plate). If it does not, approve re-inserting Model
   `90558398660798` to refresh `SurfaceAppearance` maps as in 5.2.
4. No pass 61 and no model/feel edit until Master approves.

### 5.7 Checks run for this follow-up (repo side, TEST ONLY)

- `python3 scripts/proof_ledger.py --check` and `python3 scripts/queue_check.py` after the
  docs edits and origin merge.
- Focused pinned tests: `test_pickaxe_tier_templates`, `test_pickaxe_assets`,
  `test_pickaxe_tier_look`, `test_claim_heading`, `test_post_heading`.
- Protected `Pickaxe.luau` sha256 `153f021c...`, 18367 bytes, BETA and map copies equal.
