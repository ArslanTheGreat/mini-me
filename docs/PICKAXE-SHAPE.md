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
