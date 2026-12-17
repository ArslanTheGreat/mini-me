# LUAU-LSP TRIAGE - `projects/hidden-gems-beta/src`

Read on **2026-12-16**. Scope: `projects/hidden-gems-beta/src` only. Repo work only, no Studio.
No source, test, existing doc or board file was edited for this report; only this new doc and the
board heading were added.

## Command and run

Tool installed into the gitignored `.tools/` folder with the recorded version pin:

```bash
bash scripts/setup_tools.sh luau-lsp
.tools/luau-lsp analyze --definitions=.tools/globalTypes.d.luau \
  $(find projects/hidden-gems-beta/src -name '*.luau' | sort)
```

- `luau-lsp` **1.70.1** (`.tools/luau-lsp`), definitions `.tools/globalTypes.d.luau`
  (20,016 lines).
- Exit code **1**; the log starts with `sourcemap is disabled`, so Roblox paths cannot resolve
  to files.
- **141 `.luau` files** scanned on the synced `origin/main`; **352 findings in 69 files**.
- Recorded in `docs/SKILLS-HUNT.md` on **2026-12-12**: 340 findings in 56 files
  (248 `TypeError`, 62 `LocalUnused`, 12 `FunctionUnused`, 9 `LocalShadow`, 1 `ImportUnused`).
  That is not the current tree: those category numbers add to 332, not 340, and the tree now
  has 141 `.luau` files, not 298. This report uses the fresh 2026-12-16 run and keeps the
  recorded row for comparison. The old examples
  (`VillageCavern.luau` lines 529/854) are gone from the current file.

## Counts by category

| Category | Recorded 2026-12-12 | Fresh 2026-12-16 |
| --- | ---: | ---: |
| `TypeError` | 248 | **333** |
| `SameLineStatement` | - | **6** |
| `LocalUnused` | 62 | **5** |
| `LocalShadow` | 9 | **4** |
| `DuplicateFunction` | - | **2** |
| `ImportUnused` | 1 | **1** |
| `CommentDirective` | - | **1** |
| `FunctionUnused` | 12 | **0** |
| **Total** | **340 stated (332 listed)** | **352** |

Folder split of the fresh run: `client` 90 findings in 25 files, `server` 224 in 33 files,
`shared` 38 in 11 files.

## Top files by finding count

All paths below are under `projects/hidden-gems-beta/src/`.

| # | File | Total | `TypeError` | Other |
| ---: | --- | ---: | ---: | --- |
| 1 | `server/VillageCavern.luau` | 95 | 95 | - |
| 2 | `shared/Config.luau` | 17 | 17 | - |
| 3 | `server/CuttingHouse.luau` | 16 | 16 | - |
| 4 | `client/VillageSnipeHud.luau` | 11 | 7 | `LocalUnused` 1, `SameLineStatement` 3 |
| 5 | `server/GirlCards.luau` | 11 | 11 | - |
| 6 | `server/Shop.luau` | 11 | 8 | `LocalShadow` 1, `DuplicateFunction` 2 |
| 7 | `server/DebugProbe.luau` | 10 | 10 | - |
| 8 | `server/SeamRush.luau` | 10 | 10 | - |
| 9 | `client/HudClient.luau` | 9 | 5 | `ImportUnused` 1, `CommentDirective` 1, `LocalUnused` 1, `SameLineStatement` 1 |
| 10 | `server/PhysicalMining.luau` | 8 | 8 | - |
| 11 | `client/QualityClient.luau` | 7 | 5 | `LocalShadow` 2 |
| 12 | `server/MiningService.luau` | 7 | 7 | - |
| 13 | `shared/Landing.luau` | 7 | 7 | - |
| 14 | `client/VillageReveal.luau` | 6 | 6 | - |
| 15 | `server/Claim.luau` | 6 | 6 | - |
| 16 | `server/MineLife.luau` | 6 | 6 | - |
| 17 | `client/BagClient.luau` | 5 | 4 | `SameLineStatement` 1 |
| 18 | `client/HudButtons.luau` | 5 | 4 | `SameLineStatement` 1 |
| 19 | `client/MineLifeClient.luau` | 5 | 4 | `LocalUnused` 1 |
| 20 | `client/UltimateBar.luau` | 5 | 5 | - |

`server/VillageCavern.luau` alone holds 84 require-path findings and 11 real type findings;
it is not 95 separate source bugs.

## LocalUnused and LocalShadow (fix these first)

### LocalUnused - 5

| File:line:col | Variable | Source line | Safe action / risk |
| --- | --- | --- | --- |
| `projects/hidden-gems-beta/src/client/HudClient.luau:10:7` | `TweenService` | `local TweenService = game:GetService("TweenService")` | Remove or prefix `_TweenService`. No side effect. Risk low. |
| `projects/hidden-gems-beta/src/client/MineLifeClient.luau:393:16` | `stage` | `local action, stage, fromStage = PickaxeClip.patternStep(pattern, dt)` | Rename to `_stage` to keep the return position. Risk low. |
| `projects/hidden-gems-beta/src/client/VillageSnipeHud.luau:8:7` | `TweenService` | `local TweenService = game:GetService("TweenService")` | Remove or prefix `_TweenService`. No side effect. Risk low. |
| `projects/hidden-gems-beta/src/server/DeepWell.luau:543:8` | `light` | `local light = face and face:FindFirstChild("PortalGlow")` | Remove or prefix `_light`; no later use. Risk low (the lookup has no side effect). |
| `projects/hidden-gems-beta/src/shared/HudLayout.luau:89:8` | `margin` | `local margin = math.max(HudLayout.TALK_MARGIN, vp.short * 0.02)` | Remove or prefix `_margin`; not used in the layout calculation. Risk low. |

### LocalShadow - 4

| File:line:col | Shadow | Detail | Safe action / risk |
| --- | --- | --- | --- |
| `projects/hidden-gems-beta/src/client/GearPanel.luau:189:16` | `layout` | Shadows the `UIListLayout` declared at line 89. The function is used at lines 230 and 232. | Rename the object at line 89 (for example `tabLayout`) or the function to `relayout`. Risk low, no behaviour change. |
| `projects/hidden-gems-beta/src/client/QualityClient.luau:134:7` | `ROW` | Shadows a global variable already read at line 109 (`if ROW and ROW.root ...`). | Move `local ROW = nil` above `setLow` (before line 109) and keep one declaration. Risk medium: `setLow` currently sees global `ROW` as nil. |
| `projects/hidden-gems-beta/src/client/QualityClient.luau:142:16` | `paintRow` | Shadows a global function already called at line 110. | Forward-declare `local paintRow` above `setLow`, then assign the function later. Risk medium: after the fix the quality row really repaints; check in Play. |
| `projects/hidden-gems-beta/src/server/Shop.luau:228:7` | `Wallet` | Shadows `local function Wallet()` at line 44. Lines 229 and 246 use the module table (`Wallet.balance`). | Rename the local at line 228 (for example `WalletMod`) or reuse the helper. Risk medium: duplicate `Shop.state`/`Shop.buy` definitions are nearby; do not delete them in this step. |

## Other non-TypeError findings in the fresh run

- **`SameLineStatement` - 6 (syntax only, low risk):**
  `client/BagClient.luau:35:42`, `client/HudButtons.luau:324:37`,
  `client/HudClient.luau:73:48`, `client/VillageSnipeHud.luau:209:39`,
  `client/VillageSnipeHud.luau:392:36`, `client/VillageSnipeHud.luau:565:55`.
- **`DuplicateFunction` - 2 (higher risk):** `server/Shop.luau:229:10` redefines
  `Shop.state` (also line 82), and `server/Shop.luau:246:10` redefines `Shop.buy` (also
  line 121). The second definitions win at runtime. They also explain the argument-count
  error at `Shop.luau:210` (three arguments passed to the earlier two-argument signature).
- **`ImportUnused` - 1 (low risk):** `client/HudClient.luau:2:7` `Notices`. Prefix with
  `_Notices` to keep the require's load side effects, or remove after checking
  `HudNotices`.
- **`CommentDirective` - 1 (low risk):** `client/HudClient.luau:3:1` `--!nonstrict` is
  after the first statement, so it is ignored. Move it to line 1 only if nonstrict is
  intended for the whole file; otherwise delete it.

## TypeError clusters by cause

Counts add to **333**.

| Cause | Findings | Locations / detail | Fix direction |
| --- | ---: | --- | --- |
| Require/sourcemap resolution noise | **270** | `Unknown require` 131 (43 `unsupported path`: 41 in `VillageCavern`, plus `Config.luau:6` and `Mining.luau:6`; 88 named paths, led by `Shared/Config` 17, `Shared/CloseButton` 9, `Shared/HudLayout` 7, `Shared/Roster` 5, and `PickaxeClient.luau:32` for `Shared/Pickaxe`). `Value of type 'Instance?' could be nil` on `require(...)` lines 139 (130 use `:WaitForChild`). 43 lines carry both messages. | Do not rewrite requires for the linter. Enable a sourcemap/baseline if possible; treat as analyzer noise until then. |
| Nilable `Instance` outside `require` | **4** | `client/BagClient.luau:34` (two findings on `FindFirstChild("FieldBag")`) and `server/PhysicalMining.luau:116,119` (`FindFirstChild`/`WaitForChild`). | Add an explicit nil guard/assert where the value is used. Risk low; `BagClient` already guards at line 35, so check the guard narrows before changing. |
| Expected type mismatch | **25** | `shared/Config.luau:436-439,449-454` (14: mixed positional table rows of string/number/`Color3`); `server/VillageCavern.luau:308-309,312,318` (8: mixed `pieces` tuples); `client/VillageReveal.luau:159,212,269` (3: connection nil, string/number from `GetAttribute`). | Type-only annotations/named records. Risk low; no runtime change expected. |
| Roblox API key missing on external type | **18** | `Key '<x>' not found in external type '<y>'`; examples: `game.ReplicatedStorage` (`HudClient:1`, `VillageSnipeHud:1`, `Save:25`), `game.TextService` (`HudLayout:293`, `VillageSnipeHud:196`), `game.ServerStorage` (`Save:19`), `ReplicatedStorage.Shared` (`MiningService:3`, `Save:9`), and `script.Parent` child keys (`MiningService:6-7`, `Mining:6`, `Config:6`, `HudButtons:810`). | Prefer explicit `:GetService`/`:WaitForChild` where source style is wrong; otherwise sourcemap noise. Risk low for style-only edits; re-test module loading. |
| Table key missing from inferred table shape | **9** | `shared/Landing.luau:220,221,224,225,228,229` (6; `connection`, `stateConnection`, `diedConnection` used before the table literal declares them); `client/GuidanceHud.luau:308` (`beamHome.name`); `client/VillageSnipeHud.luau:565` (`panelRects.lastHint`); `server/BlockyBody.luau:246` (`BlockyBody._started`). | Initialize fields in the literal/table shape or add a local type. Risk low; verify `Landing` state cleanup still behaves the same. |
| Unknown global | **4** | `client/QualityClient.luau:109` (three `ROW` reads) and `client/QualityClient.luau:110` (`paintRow()`). | Same root as the two `QualityClient` `LocalShadow` rows: hoist/forward-declare the locals. Risk medium (behaviour fix; Play check). |
| Other | **3** | `client/PhotoModeClient.luau:23` (union `BillboardGui \| ProximityPrompt` property write); `server/Shop.luau:210` (argument count, tied to duplicate `Shop.buy`); `client/VillageReveal.luau:154` (`Camera` equality type comparison). | Narrow the union per branch; resolve the Shop duplicate; type `boundCamera` as `Camera?`. Risk low for PhotoMode/VillageReveal, high for Shop until Outfitters is verified. |

## Suggested order of safe fixes with risk notes

Before Batch 1, keep the 270 require/sourcemap findings out of the "fix list": they are one
tooling problem, not 270 source edits. If a sourcemap cannot be produced, record the baseline
instead of changing requires to make the analyzer quiet.

### Batch 1 - unused locals and imports (low risk)

Files: `client/HudClient.luau` (`TweenService` line 10, `Notices` line 2),
`client/MineLifeClient.luau` line 393, `client/VillageSnipeHud.luau` line 8,
`server/DeepWell.luau` line 543, `shared/HudLayout.luau` line 89.

Use `_` prefixes where removing a require could change module load order or return positions.
Expected result: 5 `LocalUnused` and 1 `ImportUnused` clear; no runtime behaviour change.

### Batch 2 - LocalShadow ordering and renaming (low to medium risk)

Files: `client/GearPanel.luau` (line 89/189 `layout`; low risk),
`client/QualityClient.luau` (lines 109/134/142 `ROW` and `paintRow`; medium risk),
`server/Shop.luau` (line 228 `Wallet`; medium risk).

`GearPanel` is a pure rename. `QualityClient` fixes four `Unknown global` findings as well as
two shadows, but it changes what `setLow` paints, so check the settings row in Play.
`Shop` rename leaves the duplicate `Shop.state`/`Shop.buy` definitions alone for Batch 6; do
not remove either definition until `Outfitters.state`/`Outfitters.request` are verified.

### Batch 3 - type-only annotations (low risk)

Files and locations: `shared/Config.luau` lines 436-439 and 449-454 (14 findings),
`server/VillageCavern.luau` lines 308-309/312/318 (8), `shared/Landing.luau` lines
220-229 (6), `server/BlockyBody.luau` line 246 (1), `client/GuidanceHud.luau` line 308
(1), `client/VillageSnipeHud.luau` line 565 (1), `client/PhotoModeClient.luau` line 23
(1), `client/VillageReveal.luau` lines 154/159/212/269 (4).

Prefer named record fields or explicit local types over casts. No runtime logic changes;
run the analyzer and the existing focused tests after the batch.

### Batch 4 - mechanical syntax lints (low risk)

Files: `client/HudClient.luau` line 3 (`--!nonstrict` placement),
`client/BagClient.luau` line 35, `client/HudButtons.luau` line 324,
`client/HudClient.luau` line 73, `client/VillageSnipeHud.luau` lines 209/392/565
(`SameLineStatement`).

Adding semicolons/newlines is syntax only. Moving `--!nonstrict` activates nonstrict checking
for the file instead of ignoring it; verify the finding count does not hide a real error.

### Batch 5 - require/sourcemap and API-key noise (medium risk, mostly tooling)

Files with the largest counts: `server/VillageCavern.luau` (84 require findings),
`server/CuttingHouse.luau`, `server/GirlCards.luau`, `server/DebugProbe.luau`,
`server/SeamRush.luau`, `client/HudClient.luau`, `server/PhysicalMining.luau`, plus the 18
external-type key findings. Do not mass-rewrite requires. Prefer a sourcemap/baseline; change
`game.X` to `game:GetService("X")` only where it is also the correct runtime style, and re-test
module loading.

### Batch 6 - Shop duplicate definitions and argument count (high risk)

File: `server/Shop.luau` lines 82 vs 229 (`Shop.state`), 121 vs 246 (`Shop.buy`), and the
line 210 argument-count mismatch. The second definitions override the first; removing the
wrong pair would break `Shop.start()` or the live `Outfitters` panel. Review both paths, then
Play-test shop state and purchase.

## Top three safe fix batches

1. **Unused declarations (Batch 1):** `client/HudClient.luau`, `client/MineLifeClient.luau`,
   `client/VillageSnipeHud.luau`, `server/DeepWell.luau`, `shared/HudLayout.luau`.
2. **Type-only annotations (Batch 3):** `shared/Config.luau`, `server/VillageCavern.luau`,
   `shared/Landing.luau`, `server/BlockyBody.luau`, `client/GuidanceHud.luau`,
   `client/VillageSnipeHud.luau`, `client/PhotoModeClient.luau`, `client/VillageReveal.luau`.
3. **Low-risk LocalShadow rename (Batch 2, first item):** `client/GearPanel.luau` (`layout`
   at lines 89/189). Follow with `client/QualityClient.luau` and `server/Shop.luau` only after
   a Play check of the settings row and shop flow.

## Batch 3 - remaining unused local (2026-12-17)

Fresh `luau-lsp` **1.70.1** run on `origin/main` after Batches 1 and 2 (`079584d2`,
`00394525`): **307 findings** (298 `TypeError`, 6 `SameLineStatement`, 2 `LocalUnused`,
1 `CommentDirective`). `LocalShadow`, `ImportUnused`, `FunctionUnused` and `DuplicateFunction`
are at 0. The 5 `LocalUnused` and 4 `LocalShadow` rows listed above are all cleared by the two
earlier batches.

This batch fixed one unused local that appeared after this report:

| File:line:col | Variable | Action |
| --- | --- | --- |
| `projects/hidden-gems-beta/src/server/CreatureShells.luau:140:8` | `wanted` | Renamed to `_wanted` so the `WANTED` table stays read and the dead value is ignored; no code reads it. `scripts/test/test_map_pass5_round11.py` mirrors the new name. |

After this batch the fresh run has **306 findings** (298 `TypeError`, 6 `SameLineStatement`,
1 `LocalUnused`, 1 `CommentDirective`).

Left untouched on purpose: `client/PhotoModeClient.luau:16:7` `watchedGui` is a Movement Audit
Pass 1 file (round 08) and `scripts/test/test_movement_pass1_round08.py` checks that line.
The remaining 6 `SameLineStatement` and 1 `CommentDirective` findings are left for another
batch. No `TypeError` finding was touched.
