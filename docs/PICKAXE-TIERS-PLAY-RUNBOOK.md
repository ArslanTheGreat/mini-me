# PICKAXE-TIERS-PLAY-RUNBOOK - hand templates and one Play buy proof

Queue item: `plans/QUEUE-REPO.md` NEXT 3, "Pickaxe tiers look different in hand". Repo/doc side
only, TEST ONLY. No Studio call, no save, no publish. This page is for the Studio chat that holds
Studio for the Play pass.

Rules for the Studio chat:

- **One Studio owner.** Confirm no other chat owns Studio before the pass (`docs/PLAY-PROOF-PROTOCOL.md`).
- **No save without the SAVE-LOCK.** Read `SAVE-LOCK.md` first. Only the holder saves, through
  `scripts/place_snapshot.py` / `save_place`, and never while another side holds the lock.
- **No publish.** Nothing here publishes.
- **Do not edit a tier number in Studio.** `PickaxeLadder.luau` is the one truth
  (`docs/PICKAXE-LADDER.md`). No new upload is needed.

## Code side is ready (checked in repo, no game code changed)

`PickaxeLadder.luau`, `PickaxeTiers.luau`, `Pickaxe.luau`, `ToolOwn.luau` already map the eight
rungs to the five owned meshes:

| tier `pick` | key | name | `borrow` / `template` | asset id | tris |
| --- | --- | --- | --- | --- | --- |
| 1 | `wood` | Wood Pickaxe | `starter` | `86947868246397` | 5192 |
| 2 | `stone` | Stone Pickaxe | `starter` | `86947868246397` | 5192 |
| 3 | `copper` | Copper Pickaxe | `steel` | `140627048036560` | 8000 |
| 4 | `iron` | Iron Pickaxe | `steel` | `140627048036560` | 8000 |
| 5 | `gold` | Gold Pickaxe | `titanium` | `90872020148274` | 8000 |
| 6 | `crystal` | Crystal Pickaxe | `titanium` | `90872020148274` | 8000 |
| 7 | `obsidian` | Obsidian Pickaxe | `obsidian` | `118844165238489` | 7998 |
| 8 | `uranium` | Uranium Pickaxe | `void` | `112812882707286` | 8000 |

- `PickaxeTiers.tiers[i].template` reads `row.borrow`; `mesh`, `meshPart`, `tris`, `glb` come
  from `PickaxeLadder.OWNED_MESHES[borrow]` and `OWNED_META[borrow]`.
- `Pickaxe.build` clones `ReplicatedStorage.ToolMeshes.<template>` and stamps `MeshTemplate`
  and `HandleKind` ("mesh" or "parts") on the Tool.
- `ToolOwn.sync` and `ToolOwn.equip` rebuild a pickaxe whose tier, name, template or handle
  kind is stale, and the `BETA_Pick` attribute change runs `ToolOwn.sync` then hands the
  pickaxe back.

## Step 1 - place the five MeshParts (Studio Edit, by hand)

Folder: `ReplicatedStorage.ToolMeshes` (keep the folder name). Each child must be a **MeshPart**
with the exact name below.

| exact child name | parent path | owned asset id | what to do |
| --- | --- | --- | --- |
| `starter` | `ReplicatedStorage.ToolMeshes.starter` | `86947868246397` | **Replace** the existing CC0 starter MeshPart (MeshId `135832411190704`). |
| `steel` | `ReplicatedStorage.ToolMeshes.steel` | `140627048036560` | Create. |
| `titanium` | `ReplicatedStorage.ToolMeshes.titanium` | `90872020148274` | Create. |
| `obsidian` | `ReplicatedStorage.ToolMeshes.obsidian` | `118844165238489` | Create. |
| `void` | `ReplicatedStorage.ToolMeshes.void` | `112812882707286` | Create. |

For each one:

1. Insert the owned Model asset by id (`InsertService` / Studio asset insert / MCP
   `insert_asset` on the numeric id above). These are the five approved uploads recorded in
   `projects/hidden-gems/assets/ASSET-IDS.md`; do not re-upload.
2. Take the single `MeshPart` out of the inserted Model (keep its `SurfaceAppearance` child if it
   has one), delete the rest of the inserted Model, and parent the MeshPart directly under
   `ReplicatedStorage.ToolMeshes`.
3. Rename it to the exact child name from the table. Set `Anchored = true`, `CanCollide = false`,
   `CanTouch = false`, `CanQuery = false`. Make sure no script came with it.
4. Orientation must be the same as the Blender spec: pickaxe head at **-X**, butt at **+X**.
   The grip frame (`C1 = +0.3833 * Size.X`, R6 basis) assumes head at -X.

## Step 2 - read back that every rung points at the right template (Edit command bar)

Run this in Studio Edit and keep the printed lines with the proof:

```lua
local Tiers = require(game.ReplicatedStorage.Shared.PickaxeTiers)
for i, t in ipairs(Tiers.tiers) do
  print(i, t.key, t.name, t.template, t.mesh, t.tris)
end
for _, name in ipairs({"starter", "steel", "titanium", "obsidian", "void"}) do
  local p = game.ReplicatedStorage.ToolMeshes:FindFirstChild(name)
  print(name, p and p.ClassName, p and p:IsA("MeshPart"), p and p:IsA("MeshPart") and p.MeshId)
end
```

Expected: the eight rows carry `starter, starter, steel, steel, titanium, titanium, obsidian, void`,
the five asset ids above, and all five children print `MeshPart true rbxassetid://...` (non-empty).
If any child is missing or not a `MeshPart`, `Pickaxe.build` falls back to the two-part handle and
prints the missing-template line; fix the placement before Play.

## Step 3 - one Play pass: tier 2 then a later borrowed rung

One Play pass only, one Studio call at a time. Use the real shop buy first; the server grant is
the fallback.

1. Press Play as the player. The wood pickaxe is handed out (`BETA_Pick` = 1). Console shows:
   `[Pick] Wood Pickaxe: mesh template ReplicatedStorage.ToolMeshes.starter`.
2. **Buy tier 2 (Stone Pickaxe, 250 Shards + 20 Glimmer)** in the Gear tab of the shop while
   holding the pickaxe. Expected console lines:
   - `[Pick] Stone Pickaxe: mesh template ReplicatedStorage.ToolMeshes.starter`
   - `[ToolOwn] <name> tools: pickaxe(stone)`
   - `[ToolOwn] <name> equip pickaxe -> in hand Stone Pickaxe`
   - `[Pick] gripped Stone Pickaxe: Motor6D Right Arm -> Handle, ...`
3. **Later borrowed rung: Copper Pickaxe, tier 3 (650 Shards + 45 Glimmer).** Buy it (or on the
   server command bar grant the tier: `game.Players:GetPlayers()[1]:SetAttribute("BETA_Pick", 3)`;
   use the **Server** view, a client write does not replicate). Expected:
   - `[Pick] Copper Pickaxe: mesh template ReplicatedStorage.ToolMeshes.steel`
   - `[ToolOwn] <name> tools: pickaxe(copper)`
   - `[ToolOwn] <name> equip pickaxe -> in hand Copper Pickaxe`
   - `[Pick] fit Copper Pickaxe: handle ... scale x..., head span ...`
4. Read the tool attributes in Play on the pickaxe in hand:
   `Tier` = `stone` or `copper`, `MeshTemplate` = `starter` or `steel`, `HandleKind` = `mesh`,
   and the `Handle` is a `MeshPart` (not the two-part fallback).
5. Check the blade in the hand is the new mesh for each rung (the stone buy still uses
   `starter`; copper must show the `steel` blade). One swing after copper to check the grip and
   head position.

The exact log line to look for on each build is:
`[Pick] <name>: mesh template ReplicatedStorage.ToolMeshes.<borrow>` (for example
`[Pick] Copper Pickaxe: mesh template ReplicatedStorage.ToolMeshes.steel`).

## Step 4 - capture 5 frames f01 to f05 (per `docs/PLAY-PROOF-PROTOCOL.md`)

Save under `captures/pickaxe-tiers-01/` (or your chosen short lowercase name):

- `f01-wood-in-hand.jpg` - start: Wood Pickaxe with starter mesh.
- `f02-stone-bought.jpg` - key moment: after the tier 2 buy/grant, Stone Pickaxe in hand.
- `f03-copper-new-blade.jpg` - key moment: after the later rung, Copper Pickaxe with the steel blade.
- `f04-copper-swing.jpg` - early motion/contact: one swing with the new blade.
- `f05-copper-rest.jpg` - rest/after: pickaxe settled in the hand.

Write `proof.md` and `proof.json` with the commit, place version (read only), the console log
lines, the five frame names, what was seen, what was not seen, play passes = 1, timeouts. On a
first timeout make at most one more single call; on a second timeout stop, write
`Studio not answering`, mark `result: "blocked"`, do not retry. No saved proof, no PASS.

## Open items (repo-side check)

1. **Shop buy path is place-only.** `Shop.buy` wraps `Outfitters`, which is not in the repo
   (Boofy's file). The repo proves a `BETA_Pick` change runs `ToolOwn.sync` + equip and rebuilds
   a stale pickaxe, but it cannot prove the shop buy writes `BETA_Pick` or calls `ToolOwn`.
   The Play pass must show the hand swap after the real buy. If it does not, record it as an
   open item and test the Server `BETA_Pick` grant separately.
2. **Borrowed meshes are unproven in hand.** Only `starter` has ever been placed. The four new
   templates (`steel`, `titanium`, `obsidian`, `void`) need the Play check for size (fit to 3.3
   studs), grip and head-at-(-X) orientation. If a borrowed mesh sits wrong, the fix is placement
   orientation/scale in Studio, not a tier number in code.
3. **Starter replacement.** `ReplicatedStorage.ToolMeshes.starter` is still the CC0 mesh
   (`135832411190704`) until Step 1 replaces it with the owned starter (`86947868246397`).
   `PickaxeTiers.mesh` keeps the CC0 record; it is not read by the eight tier rows.
4. No game-code bug found in the four files, so no game code was changed.
