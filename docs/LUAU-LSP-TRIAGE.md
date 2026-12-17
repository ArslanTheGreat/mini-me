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

## Batch 4 - TypeError grouping and safe type/service fixes (2026-12-17)

Fresh `luau-lsp` **1.70.1** run on the synced tree after Batch 3 (`922c7708`), with the same
command as above (no sourcemap): exit 1, **306 findings** in **141 `.luau` files**: **298
`TypeError`**, 6 `SameLineStatement`, 1 `LocalUnused` (`PhotoModeClient` `watchedGui`, left
alone because it is pinned by the movement test) and 1 `CommentDirective`. `LocalShadow`,
`ImportUnused`, `FunctionUnused` and `DuplicateFunction` stay at 0.

The 298 `TypeError` findings group by root cause as follows.

| Root cause | Count | Notes |
| --- | ---: | --- |
| Require/sourcemap resolution noise | **274** | 134 `Unknown require` (43 `unsupported path`; 91 named paths, led by `Config` 17, `CloseButton` 9, `HudLayout` 7, `Seams` 6) plus 140 `Value of type 'Instance?' could be nil` on `require(...)` lines (131 have `WaitForChild` nearby, 9 use direct child access). No source edits; enable a sourcemap/baseline or leave as analyzer noise. |
| `script.Parent` nilability outside `require` | **4** | `client/BagClient.luau:34:15` (two findings on one line) and `server/PhysicalMining.luau:116:15,119:11`. Runtime assumes a running script has a parent; `BagClient` guards `field` after the lookup and `PhysicalMining` wraps its wait in `pcall`. |
| Roblox external-type key gap / direct child access | **15** | 12 left after Batch 4. 6 `game.Service` direct-property uses, 8 `script.Parent` or `ReplicatedStorage` child keys, 1 `ReplicatedStorage` key. Fix style only if the runtime load path stays the same. |
| Missing `BasePart` annotation on `FindFirstChild` result | **3** | `server/VillageCavern.luau:1218-1220` (`sp.Position` where `sp` is an `Instance?`). Fixed with type-only casts; no runtime guard was added. |
| Optional-type narrowing false positive | **1** | `client/MineLifeClient.luau:159:2` (`Tween?` local assigned on the previous line, then `:Play()`). File left untouched because it is in the pickaxe stream. |
| Table-shape declaration-order false positive | **1** | `server/Save.luau:172:3` `Key 'toast' not found in table 'Save'`; `Save.toast` is declared after `Save.load` but exists before `Save.load` is called. File left otherwise unchanged. |

### Grouped list by file and cause (all 298 pre-fix findings)

Counts are `TypeError` findings only. `External key / Instance property` includes the 3
`VillageCavern` `Position` findings. `Other type/shape` is the `Tween?` and `Save.toast` pair.

| File | Unknown require | Nil on require | `script.Parent` nil | External key / Instance property | Other type/shape | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `client/BagClient.luau` | 2 | 0 | 2 | 0 | 0 | 4 |
| `client/BetaClientLink.luau` | 1 | 3 | 0 | 0 | 0 | 4 |
| `client/DeepWellClient.luau` | 1 | 0 | 0 | 0 | 0 | 1 |
| `client/GearPanel.luau` | 1 | 0 | 0 | 0 | 0 | 1 |
| `client/GirlCardsClient.luau` | 4 | 0 | 0 | 0 | 0 | 4 |
| `client/GirlCompanions.luau` | 1 | 0 | 0 | 0 | 0 | 1 |
| `client/GuidanceHud.luau` | 1 | 0 | 0 | 0 | 0 | 1 |
| `client/HudButtons.luau` | 1 | 2 | 0 | 1 | 0 | 4 |
| `client/HudClient.luau` | 2 | 1 | 0 | 2 | 0 | 5 |
| `client/Locomotion.luau` | 2 | 2 | 0 | 0 | 0 | 4 |
| `client/MineLifeClient.luau` | 4 | 0 | 0 | 0 | 1 | 5 |
| `client/MoveFeel.luau` | 1 | 0 | 0 | 0 | 0 | 1 |
| `client/MovePoseRunner.luau` | 3 | 0 | 0 | 0 | 0 | 3 |
| `client/PickaxeClient.luau` | 3 | 0 | 0 | 0 | 0 | 3 |
| `client/PickaxeJuiceClient.luau` | 2 | 0 | 0 | 0 | 0 | 2 |
| `client/PlayerMoves.luau` | 3 | 0 | 0 | 0 | 0 | 3 |
| `client/QualityClient.luau` | 1 | 0 | 0 | 0 | 0 | 1 |
| `client/SprintBar.luau` | 2 | 0 | 0 | 0 | 0 | 2 |
| `client/StancePoseRunner.luau` | 1 | 0 | 0 | 0 | 0 | 1 |
| `client/TalkBox.luau` | 2 | 0 | 0 | 0 | 0 | 2 |
| `client/UltimateBar.luau` | 1 | 4 | 0 | 0 | 0 | 5 |
| `client/UndergroundLight.luau` | 1 | 0 | 0 | 0 | 0 | 1 |
| `client/VillageReveal.luau` | 2 | 0 | 0 | 0 | 0 | 2 |
| `client/VillageSnipeHud.luau` | 2 | 1 | 0 | 3 | 0 | 6 |
| `server/BlockyBody.luau` | 2 | 0 | 0 | 0 | 0 | 2 |
| `server/Claim.luau` | 2 | 4 | 0 | 0 | 0 | 6 |
| `server/Clutter.luau` | 1 | 0 | 0 | 0 | 0 | 1 |
| `server/CreatureLife.luau` | 0 | 1 | 0 | 0 | 0 | 1 |
| `server/CuttingHouse.luau` | 1 | 15 | 0 | 0 | 0 | 16 |
| `server/DayCycle.luau` | 0 | 1 | 0 | 0 | 0 | 1 |
| `server/DebugProbe.luau` | 0 | 10 | 0 | 0 | 0 | 10 |
| `server/DeepWell.luau` | 1 | 2 | 0 | 0 | 0 | 3 |
| `server/FindTruth.luau` | 0 | 1 | 0 | 0 | 0 | 1 |
| `server/FloorPatch.luau` | 0 | 1 | 0 | 0 | 0 | 1 |
| `server/GirlCards.luau` | 1 | 10 | 0 | 0 | 0 | 11 |
| `server/GirlGear.luau` | 0 | 2 | 0 | 0 | 0 | 2 |
| `server/GirlUltimate.luau` | 2 | 1 | 0 | 0 | 0 | 3 |
| `server/GreatTreeRoute.luau` | 1 | 0 | 0 | 0 | 0 | 1 |
| `server/Guidance.luau` | 1 | 3 | 0 | 0 | 0 | 4 |
| `server/Hoverboard.luau` | 1 | 0 | 0 | 0 | 0 | 1 |
| `server/MineLife.luau` | 1 | 5 | 0 | 0 | 0 | 6 |
| `server/MiningService.luau` | 3 | 2 | 0 | 3 | 0 | 8 |
| `server/OreNodes.luau` | 2 | 0 | 0 | 0 | 0 | 2 |
| `server/PhysicalMining.luau` | 6 | 1 | 2 | 0 | 0 | 9 |
| `server/PickaxeOwn.luau` | 0 | 1 | 0 | 0 | 0 | 1 |
| `server/RusticForms.luau` | 1 | 0 | 0 | 0 | 0 | 1 |
| `server/RusticLook.luau` | 0 | 1 | 0 | 0 | 0 | 1 |
| `server/Save.luau` | 2 | 0 | 0 | 3 | 1 | 6 |
| `server/SeamRush.luau` | 3 | 8 | 0 | 0 | 0 | 11 |
| `server/Shop.luau` | 2 | 5 | 0 | 0 | 0 | 7 |
| `server/ToolOwn.luau` | 3 | 0 | 0 | 0 | 0 | 3 |
| `server/ToolUse.luau` | 1 | 2 | 0 | 0 | 0 | 3 |
| `server/TownFolk.luau` | 0 | 1 | 0 | 0 | 0 | 1 |
| `server/TravelDoors.luau` | 1 | 1 | 0 | 0 | 0 | 2 |
| `server/VillageCavern.luau` | 43 | 41 | 0 | 3 | 0 | 87 |
| `server/Wallet.luau` | 1 | 1 | 0 | 0 | 0 | 2 |
| `server/ZoneLight.luau` | 1 | 0 | 0 | 0 | 0 | 1 |
| `shared/CardArt.luau` | 1 | 1 | 0 | 0 | 0 | 2 |
| `shared/Config.luau` | 1 | 1 | 0 | 1 | 0 | 3 |
| `shared/HudLayout.luau` | 0 | 0 | 0 | 1 | 0 | 1 |
| `shared/Landing.luau` | 1 | 0 | 0 | 0 | 0 | 1 |
| `shared/Mining.luau` | 1 | 1 | 0 | 1 | 0 | 3 |
| `shared/Pickaxe.luau` | 0 | 1 | 0 | 0 | 0 | 1 |
| `shared/PickaxeJuice.luau` | 0 | 2 | 0 | 0 | 0 | 2 |
| `shared/PickaxeSwing.luau` | 1 | 0 | 0 | 0 | 0 | 1 |
| `shared/PickaxeTiers.luau` | 0 | 1 | 0 | 0 | 0 | 1 |
| `shared/Roster.luau` | 1 | 0 | 0 | 0 | 0 | 1 |
| `shared/Tools.luau` | 1 | 0 | 0 | 0 | 0 | 1 |

### Non-require findings in detail (24)

| File:line:col | Finding | Likely root cause | Batch 4 |
| --- | --- | --- | --- |
| `client/BagClient.luau:34:15` | `Value of type 'Instance?' could be nil` (two findings on the line) | Luau narrowing false positive on `script.Parent.Parent` | left |
| `client/HudButtons.luau:810:23` | `Key 'FieldBag' not found in external type 'Instance'` | Roblox external-type key gap / direct child access | left |
| `client/HudClient.luau:1:19` | `Key 'ReplicatedStorage' not found in external type 'DataModel'` | Roblox external-type key gap / direct service property | left |
| `client/HudClient.luau:2:26` | `Key 'HudNotices' not found in external type 'Instance'` | Roblox external-type key gap / direct child access | left |
| `client/MineLifeClient.luau:159:2` | `Value of type 'Tween?' could be nil` | Optional-type narrowing false positive | left (pickaxe stream) |
| `client/VillageSnipeHud.luau:1:19` | `Key 'ReplicatedStorage' not found in external type 'DataModel'` | Roblox external-type key gap / direct service property | left |
| `client/VillageSnipeHud.luau:2:25` | `Key 'HudNotices' not found in external type 'Instance'` | Roblox external-type key gap / direct child access | left |
| `client/VillageSnipeHud.luau:196:11` | `Key 'TextService' not found in external type 'DataModel'` | Roblox external-type key gap / direct service property | fixed with `:GetService("TextService")` |
| `server/MiningService.luau:3:16` | `Key 'Shared' not found in external type 'ReplicatedStorage'` | Roblox external-type key gap / direct child access | left |
| `server/MiningService.luau:6:22` | `Key 'Save' not found in external type 'Instance'` | Roblox external-type key gap / direct child access | left |
| `server/MiningService.luau:7:23` | `Key 'Nodes' not found in external type 'Instance'` | Roblox external-type key gap / direct child access | left |
| `server/PhysicalMining.luau:116:15` | `Value of type 'Instance?' could be nil` | Luau narrowing false positive on `script.Parent` | left |
| `server/PhysicalMining.luau:119:11` | `Value of type 'Instance?' could be nil` | Luau narrowing false positive on `script.Parent` | left |
| `server/Save.luau:9:24` | `Key 'Shared' not found in external type 'ReplicatedStorage'` | Roblox external-type key gap / direct child access | left |
| `server/Save.luau:19:65` | `Key 'ServerStorage' not found in external type 'DataModel'` | Roblox external-type key gap / direct service property | fixed with `:GetService("ServerStorage")` |
| `server/Save.luau:25:23` | `Key 'ReplicatedStorage' not found in external type 'DataModel'` | Roblox external-type key gap / direct service property | left |
| `server/Save.luau:172:3` | `Key 'toast' not found in table 'Save'` | Table-shape declaration-order false positive | left |
| `server/VillageCavern.luau:1218:29` | `Key 'Position' not found in external type 'Instance'` | Missing `BasePart` annotation on `FindFirstChild` result | fixed with `(sp :: BasePart)` |
| `server/VillageCavern.luau:1219:25` | `Key 'Position' not found in external type 'Instance'` | Missing `BasePart` annotation on `FindFirstChild` result | fixed with `(sp :: BasePart)` |
| `server/VillageCavern.luau:1220:25` | `Key 'Position' not found in external type 'Instance'` | Missing `BasePart` annotation on `FindFirstChild` result | fixed with `(sp :: BasePart)` |
| `shared/Config.luau:6:31` | `Key 'PickaxeLadder' not found in external type 'Instance'` | Roblox external-type key gap / direct child access | left |
| `shared/HudLayout.luau:292:10` | `Key 'TextService' not found in external type 'DataModel'` | Roblox external-type key gap / direct service property | fixed with `:GetService("TextService")` |
| `shared/Mining.luau:6:24` | `Key 'Config' not found in external type 'Instance'` | Roblox external-type key gap / direct child access | left |

### Batch 4 fixes (6 TypeError findings cleared)

| File:line | Change | Findings cleared |
| --- | --- | ---: |
| `client/VillageSnipeHud.luau:196` | `game.TextService` changed to `game:GetService("TextService")` | 1 |
| `server/Save.luau:19` | `game.ServerStorage` changed to `game:GetService("ServerStorage")` | 1 |
| `shared/HudLayout.luau:292` | `game.TextService` changed to `game:GetService("TextService")` | 1 |
| `server/VillageCavern.luau:1218-1220` | Type-only `(sp :: BasePart)` casts on the three `sp.Position` reads; no runtime guard added | 3 |

All changes are type/service style only: `:GetService(...)` returns the same service as the direct
DataModel property, and Luau type assertions are erased at runtime. No movement, pickaxe,
`RusticShapes.luau`, `SAVE-LOCK.md`, `BOARD-BOOFY.md`, parked chibis/mine or Studio work was
touched.

After Batch 4, the fresh run has **300 findings**: **292 `TypeError`**, 6 `SameLineStatement`,
1 `LocalUnused`, 1 `CommentDirective`. The remaining TypeError split is 274 require/sourcemap
noise, 4 `script.Parent` nilability, 12 external-type keys, 1 `Tween?` narrowing and 1
`Save.toast` table-shape false positive. Focused tests (`test_talk_box`, `test_hud_and_zones`,
`test_map_pass6_round6`, `test_map_pass5_round4`, `test_map_pass4_round9`,
`test_all_luau_parse`) passed with 17 skips; `test_all_luau_parse` checked 141 files with 0
syntax errors.

### Open items

- **No confirmed real game bug in this TypeError set.** All 298 are static type checks or tooling/
  analysis noise; no gameplay logic was changed.
- `server/Save.luau:172` `Save.toast`: false positive from declaration order (`Save.toast` is defined
  after `Save.load` but before any caller can invoke `Save.load`). Moving the function would break
  `scripts/test/test_map_pass6_round6.py`, which slices the source at `function Save.toast`.
- `client/MineLifeClient.luau:159` `pickupTween:Play()`: optional-type false positive; the value is
  assigned from `TweenService:Create` immediately before use. Left alone because the file is in
  the pickaxe stream.
- `client/BagClient.luau:34` (`script.Parent.Parent`) and `server/PhysicalMining.luau:116,119`
  (`script.Parent`): nilability false positives; runtime assumes these script parents exist. No
  change.
- `server/VillageCavern.luau:1218-1220`: the casts record that `HG_Spawn` must be a `BasePart`.
  They add no runtime check; keep that map-node assumption if the node is ever rebuilt.
- The remaining 274 require/sourcemap findings and 12 external-key findings stay for Batch 5 or a
  sourcemap/baseline. Do not mass-rewrite requires just to silence the analyzer.

## Batch 5 - remaining non-noise TypeError triage (2026-12-17)

Fresh `luau-lsp` **1.70.1** run on the synced tree before this batch, with the same command as
above (no sourcemap): exit 1, **142 `.luau` files** scanned, **302 findings**: **294
`TypeError`**, 6 `SameLineStatement`, 1 `LocalUnused` (`PhotoModeClient` `watchedGui`, still
left alone because it is pinned by the movement test) and 1 `CommentDirective`. The two extra
TypeError findings against Batch 4's 292 come from the two local movement-audit commits already
on this worktree (`7ad278c3`, `4bbdcfc7`), which add `MoveStride.luau` as the 142nd file and
require/sourcemap noise; no movement file was edited in this batch.

Pre-batch `TypeError` split: **276 require/sourcemap noise** (135 `Unknown require` + 141
`Value of type 'Instance?' could be nil` on require lines), **4 `script.Parent` nilability**
(`BagClient` 2, `PhysicalMining` 2), **12 external-type keys**, **1 `Tween?` narrowing**
(`MineLifeClient:159`) and **1 `Save.toast` false positive**.

### Checked groups and decisions

| Group | Findings | Decision |
| --- | ---: | --- |
| `script.Parent` nilability | 4 | Fixed 2 in `BagClient.luau:34` with a type-only cast; left 2 in `PhysicalMining.luau:116,119` as an open item (false positive; pickaxe-stream file and line 119 is pinned by `test_ore_grades.py`). |
| External-type keys | 12 | Fixed 10 with type-only casts or `:WaitForChild` style; left 2 in `Config.luau:6` and `Mining.luau:6` as open items (exact lines pinned by tests; `Mining.luau` is byte-pinned to the recovered file). |
| `Tween?` narrowing | 1 | Left unchanged as an open item: false positive, and `MineLifeClient.luau` is in the pickaxe stream. |
| `Save.toast` false positive | 1 | Fixed with a type-only annotation on `local Save`; the call site and `Save.toast` function stay where the tests slice them. |
| Require/sourcemap noise | 276 | Not targeted. No sourcemap or require-path rewrite was made for this group. |

### Batch 5 fixes (13 named findings cleared)

| File:line | Change | Findings cleared |
| --- | --- | ---: |
| `client/BagClient.luau:34` | `(script.Parent :: any).Parent:FindFirstChild("FieldBag")` type-only cast | 2 (`script.Parent` nilability) |
| `client/HudButtons.luau:810` | `require((script.Parent :: any).Parent.FieldBag)` type-only cast | 3 (key + 2 paired nil) |
| `client/HudClient.luau:1` | `game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("HudLayout")` | 1 (external key) |
| `client/HudClient.luau:2` | `require((script.Parent :: any).HudNotices)` type-only cast | 2 (key + 1 paired nil) |
| `client/VillageSnipeHud.luau:1` | `game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("HudLayout")` | 1 (external key) |
| `client/VillageSnipeHud.luau:2` | `require((script.Parent :: any).HudNotices)` type-only cast | 2 (key + 1 paired nil) |
| `server/MiningService.luau:3` | `game:GetService('ReplicatedStorage'):WaitForChild("Shared")` | 1 (external key) |
| `server/MiningService.luau:6` | `require((script.Parent :: any).Save)` type-only cast | 2 (key + 1 paired nil) |
| `server/MiningService.luau:7` | `require((script.Parent :: any).Nodes)` type-only cast | 2 (key + 1 paired nil) |
| `server/Save.luau:9` | `require((game:GetService('ReplicatedStorage') :: any).Shared.Config)` type-only cast | 1 (external key) |
| `server/Save.luau:25` | `require((game :: any).ReplicatedStorage.Shared.WalletLogic)` type-only cast | 1 (external key) |
| `server/Save.luau:14` | `local Save: any = {}` type-only annotation so `Save.toast` is visible to `Save.load` | 1 (`Save.toast`) |

All changes are type-only casts/annotations or service/child wait style: type assertions and
annotations are erased at runtime, and `:WaitForChild(...)` on an existing child returns that
same child. No movement, pickaxe, `RusticShapes.luau`, `SAVE-LOCK.md`, `BOARD-BOOFY.md`, parked
chibis/mine or Studio work was touched.

### Counts after Batch 5

The fresh run on this tree has **281 findings**: **273 `TypeError`**, 6 `SameLineStatement`,
1 `LocalUnused`, 1 `CommentDirective`. The 273 TypeError split is **268 require/sourcemap
noise** (133 `Unknown require` + 135 `Instance?` nil on require lines), **2 `script.Parent`
nilability** (`PhysicalMining:116,119`), **2 external-type keys** (`Config:6`, `Mining:6`; each
also keeps its paired nil message in the 135) and **1 `Tween?` narrowing** (`MineLifeClient:159`).

21 TypeError findings cleared in total: the 13 named findings above plus 8 same-line
require/sourcemap findings that the casts on those lines also cleared (6 paired `Instance?`
nilability messages on the four `script.Parent` require lines and 2 `Unknown require` messages on
`Save.luau:9,25`). The require/sourcemap group was not edited as a batch and no sourcemap or
require-path rewrite was made.

### Open items after Batch 5

- **No confirmed real game bug in this set.** All remaining findings are static type checks or
  tooling/analysis noise; no gameplay logic was changed.
- `server/PhysicalMining.luau:116,119` `script.Parent` nilability: false positive (a running
  script has a parent). Left unchanged because the file is in the pickaxe stream and line 119 is
  pinned by `scripts/test/test_ore_grades.py` (`script.Parent:WaitForChild(name, SIBLING_TIMEOUT)`).
  A cast or typed local would need a coordinated test change.
- `client/MineLifeClient.luau:159` `pickupTween:Play()`: optional-type false positive; the tween
  is assigned immediately before `:Play()`. Left unchanged because the file is in the pickaxe
  stream. A cast such as `(pickupTween :: Tween):Play()` would clear it when that stream is open.
- `shared/Config.luau:6` and `shared/Mining.luau:6`: external-type key plus paired nilability
  false positives on `script.Parent` require lines. Tests pin the exact strings (`test_module_contract`
  asserts `require(script.Parent.Config)` and byte-pins `Mining.luau` to the recovered file;
  `test_first_two_minutes_audit` and `test_bare_hands` replace the exact `PickaxeLadder`/`Config`
  require lines), so they are left for a sourcemap/baseline or a test-coordinated change.
- `server/Save.luau:172` `Save.toast`: false positive fixed with `local Save: any = {}`; do not
  move `function Save.toast` above `Save.load`, because `scripts/test/test_map_pass6_round6.py`
  slices `Save.push` at `function Save.toast(player, text)`.
- The remaining 268 require/sourcemap findings stay for a sourcemap/baseline or a later focused
  batch. Do not mass-rewrite requires just to silence the analyzer.

## Batch 6 - safe syntax lints (2026-12-17)

Fresh `luau-lsp` **1.70.1** run on the synced tree before this batch (`origin/main` at
`1ae92f14`, same command as above, no sourcemap): exit 1, **142 `.luau` files**, **281
findings**: **273 `TypeError`**, 6 `SameLineStatement`, 1 `LocalUnused` (`PhotoModeClient`
`watchedGui`, still left alone because it is pinned by the movement test) and 1
`CommentDirective`.

This batch fixed the 6 `SameLineStatement` findings and the 1 `CommentDirective` finding. Only
statement line breaks and a comment directive moved; no behaviour and no `TypeError` finding
was touched.

| File:line | Change |
| --- | --- |
| `client/BagClient.luau:35` | Split `if field then require(field).bind(snipe) return end` onto separate lines, with `require(field).bind(snipe)` then `return` inside the `if`. |
| `client/HudButtons.luau:324` | Split `if compact then facet(18,18,18,45) return end` onto separate lines. |
| `client/HudClient.luau:3` | Moved `--!nonstrict` to line 1 so it applies to the whole file; it was ignored because it sat after the first two statements. |
| `client/HudClient.luau:73` | Split the `while ... do n/=H.Radix i+=1 end` loop body onto separate lines. |
| `client/VillageSnipeHud.luau:209` | Split `if changed then changed:Disconnect() changed=nil end` onto separate lines. |
| `client/VillageSnipeHud.luau:392` | Split the `H.bind` callback `placeRow(p) task.defer(jumpLayout)` onto separate lines. |
| `client/VillageSnipeHud.luau:565` | Split `if panelRects.lastHint~=hint then Notices.push(hint) panelRects.lastHint=hint end` onto separate lines. |

All changes keep the same statement order, conditions and values. No test pinned the exact
text of these lines, and the source checks that read these files still pass.

### Counts after Batch 6

Fresh run on this tree: **274 findings** in 142 `.luau` files: **273 `TypeError`**, 1
`LocalUnused` (`PhotoModeClient` `watchedGui`), 0 `SameLineStatement` and 0 `CommentDirective`.
`LocalShadow`, `ImportUnused`, `FunctionUnused` and `DuplicateFunction` stay at 0.

Full suite on the final rebased tree (including the newer `origin/main` commits): **2070
tests**, 4 failures: 2 pre-existing count mirror failures (`test_count_mirror`: README and feed
say 2068 tests while the suite holds 2070, already on `origin/main`), `test_every_push_posts` on
older heading-less commits, and `test_standing_rules` for the silent `BOARD-BOOFY.md`; 230 skips.
`test_map_pass3_round20` passes on this tree after the test update in `7c3539c6`.

### Open items after Batch 6

- `client/PhotoModeClient.luau:16` `watchedGui` (`LocalUnused`) stays untouched: movement file
  and line pinned by `scripts/test/test_movement_pass1_round08.py`.
- `server/PhysicalMining.luau:116,119`, `client/MineLifeClient.luau:159`, `shared/Config.luau:6`
  and `shared/Mining.luau:6` stay open as recorded in Batch 5 for the same pin/test reasons.
- The 273 remaining `TypeError` findings are the same groups as Batch 5 (268 require/sourcemap
  noise, 2 `script.Parent` nilability, 2 external-type keys, 1 `Tween?` narrowing); none were
  touched in this batch.
- The earlier planned `Batch 6 - Shop duplicate definitions and argument count` item in the
  suggested order above is still open and was not part of this batch; `server/Shop.luau` was
  not touched.

## Batch 7 - require/sourcemap investigation and test count mirror (2026-12-17)

Fresh `luau-lsp` **1.70.1** run on the synced tree (`origin/main` at `b6e1b1ad`, after the map
pass 8 round 1 commit) with the old documented command (no `--sourcemap`): exit 1, **142
`.luau` files**, **276 findings**: **275 `TypeError`** and 1 `LocalUnused`
(`PhotoModeClient` `watchedGui`, still left alone because it is pinned by the movement test).
The 2 extra TypeErrors against Batch 6's 273 come from `65c26523` (map pass 8 round 1), which
adds require/sourcemap noise.

### Where the require/sourcemap findings come from

- The repository already has the sourcemap tooling: `Makefile` target `sourcemap` runs
  `rojo sourcemap default.project.json -o ../../sourcemap.json` inside
  `projects/hidden-gems-beta`, and target `lint` runs `luau-lsp analyze` from that project
  directory with `--sourcemap=../../sourcemap.json`.
- `sourcemap.json` is **not missing by accident**: it is generated, gitignored
  (`.gitignore`: `sourcemap.json`), and was simply absent on this fresh checkout. The old
  documented command in the earlier batches did not pass `--sourcemap`, so every `require`
  was unresolved.
- Running from the repo root with `projects/hidden-gems-beta/src/...` paths and
  `--sourcemap=sourcemap.json` still reports 136 `TypeError` findings, because the paths in
  the Rojo sourcemap are relative to `projects/hidden-gems-beta`. Run from that project
  directory, as `make lint` does.

Exact command that clears the noise (from the repo root):

```bash
bash scripts/setup_tools.sh rojo luau-lsp
make sourcemap
make lint
```

`make lint` exits 1 while findings remain; `make sourcemap` writes the gitignored
`sourcemap.json` (13,621 bytes on this tree).

### Findings without and with the sourcemap

| Category | No sourcemap | With `make sourcemap` + `make lint` |
| --- | ---: | ---: |
| `Unknown require` | 135 | 1 |
| `Value of type 'Instance?' could be nil` on require lines | 135 | 0 |
| `Value of type 'Instance?' could be nil` (`script.Parent`, `PhysicalMining:116,119`) | 2 | 0 |
| External-type key (`Config:6`, `Mining:6`) | 2 | 0 |
| `Value of type 'Tween?' could be nil` (`MineLifeClient:159`) | 1 | 1 |
| `LocalUnused` (`PhotoModeClient:16` `watchedGui`) | 1 | 1 |
| **Total** | **276** | **3** |

The sourcemap clears **273 findings** (272 `TypeError` plus 0 `LocalUnused`: every
`Unknown require` except `Outfitters`, every `Instance?` nilability finding, and both
external-type keys). No require path, game source, test, or existing doc entry was edited for
this group. Only this Batch 7 section was added.

### Remaining findings after the sourcemap (3)

- `server/Shop.luau` (game path `game/ServerScriptService/BetaServer/Shop`, line 120 col 20)
  `Unknown require: game/ServerScriptService/Outfitters`. `Outfitters` is not a module in
  `projects/hidden-gems-beta/src` or its `default.project.json` tree, so the generated
  sourcemap cannot map it. Left untouched; no require edit was made to silence it.
- `client/MineLifeClient.luau:159:2` `Value of type 'Tween?' could be nil` - open from
  Batch 5; file is in the pickaxe stream.
- `client/PhotoModeClient.luau:16:7` `LocalUnused` `watchedGui` - open from Batch 3;
  movement file and line pinned by `scripts/test/test_movement_pass1_round08.py`.

### Test count mirror

The full suite on this tree ran **2093 tests** before the mirror sync: the 2 count-mirror
failures (`test_count_mirror`: README and feed said 2091 while the suite holds 2093) plus 2
pre-existing failures (`test_every_push_posts` on older headingless commits and
`test_standing_rules` for the silent `BOARD-BOOFY.md`). After the sync, a fresh-checkout run
(no `.tools`) gives **2093 tests, 2 failures, 235 skips** - only the 2 pre-existing failures.
With the pinned `.tools` toolchain installed (rojo 7.7.1, luau 0.749, luau-lsp 1.70.1), 4
Luau-spec harness tests (`test_bare_hands`, `test_first_two_minutes_audit`,
`test_map_pass4_round18` x2) run instead of skipping and fail on current `origin/main`; they
are unrelated to this doc-only change. `test_pipeline` needs `rojo` plus `luau-analyze` in
`.tools`. The mirror was synced to **2093** (`python3 scripts/maintain.py --write --tests
2093`), which updates only the README header and the first `Python tests` feed check line.

## Batch 8 - `Outfitters` require open item (2026-12-17)

Scope: `projects/hidden-gems-beta/src` only. Repo work only, no Studio. No game source, require,
test or earlier doc entry was changed; only this section and the board heading were added.
The other two findings after the sourcemap (`client/MineLifeClient.luau:159` `Tween?` in the
pickaxe stream and `client/PhotoModeClient.luau:16` `watchedGui` in the movement stream, pinned
by `scripts/test/test_movement_pass1_round08.py`) are left alone as recorded in Batch 7.

### Where the require is

- `projects/hidden-gems-beta/src/server/Shop.luau:120:20`:
  `local Outfitters = require(script.Parent.Parent:WaitForChild("Outfitters"))`.
- `projects/hidden-gems-beta/default.project.json` maps `ServerScriptService/BetaServer` to
  `src/server`, so `Shop` sits at `ServerScriptService/BetaServer/Shop` and `script.Parent.Parent`
  is `ServerScriptService`. The target is `ServerScriptService/Outfitters`, a sibling of
  `BetaServer`, not a child of `src/server`.

### What the search found

- `glob **/*Outfitters*`: **0 files** in the whole repo.
- `code_search Outfitters`: no `.luau` file other than `Shop.luau` uses the name. In the beta
  tree the only matches are `server/Shop.luau` (lines 4, 118, 120, 123, 140) and a comment in
  `shared/Config.luau:323`. It is not in `projects/hidden-gems-beta`, `projects/hidden-gems`,
  `src` or `scripts` as a script or module.
- It is a live-only place script. `docs/SAVE-SAFETY.md` section 3 lists `Outfitters` as Boofy's
  place-only script: never write it from `src` and never create a repo file with that name.
  `scripts/test/test_save_safety.py` guards that list (`PLACE_ONLY` includes `Outfitters`), and
  `SAVE-LOCK.md` carries `Outfitters` on the read-only list.

### Can the sourcemap be taught the path?

No safe way was found:

- `make sourcemap` runs `rojo sourcemap default.project.json -o ../../sourcemap.json`. A Rojo
  project entry must point at a real source file or folder, and a `luau-lsp` sourcemap maps a
  require only to a source file it can read. There is no `Outfitters.luau` in the repo, so an
  entry with no `$path` gives the analyzer no module to resolve, and an entry with a missing
  `$path` makes Rojo fail. A stub file is forbidden by `docs/SAVE-SAFETY.md` and would be
  caught by `scripts/test/test_save_safety.py`.
- A documented mapping outside the project file does not add a file either; `luau-lsp` has no
  way to resolve an unknown require without the target source.
- Changing the require line in `Shop.luau` is not safe: `Shop` is Boofy's read-only synced
  v650 script (`docs/SAVE-SAFETY.md`), `scripts/test/test_first_two_minutes_audit.py:1024-1026`
  replaces that exact require line by string, and `scripts/test/test_shop_pickaxe.py` checks the
  delegation to `Outfitters.state` and `Outfitters.request`.

Open item: the 1 `Unknown require: game/ServerScriptService/Outfitters` finding stays until
`Outfitters` exists in the repo tree by a decision outside this task (or the analyzer is given
an external definition). No code change was made in this batch.

## Batch 7 follow-up - Luau spec harness fixes (2026-12-17)

Installed the pinned toolchain with `bash scripts/setup_tools.sh rojo luau luau-lsp`
(rojo 7.7.1, luau 0.749, luau-lsp 1.70.1) and ran the 4 Luau-spec tests that fail when
`.tools` is present. All 4 were stale test harnesses after later source commits; no game
source bug was found and no game source was edited.

| Test | Cause | Fix |
| --- | --- | --- |
| `test_bare_hands` | `PhysicalMining.luau:27` now requires `Shared/PickaxeLadder` (`c67304e8`) and the harness did not replace that require, so module load hit `no child Shared`. | The harness replaces the `PickaxeLadder` require with `PickaxeLadderMod`, which it already builds. |
| `test_first_two_minutes_audit` (`test_starter_rock_pays_first_reward_and_one_fixed_core`) | Same new `PickaxeLadder` require in `PhysicalMining.luau` (`c67304e8`); `_phys_spec` did not replace it. | Same require replacement to the existing `PickaxeLadderMod`. |
| `test_map_pass4_round18` (both specs) | `onCorePop` now rejects non-`Vector3` payloads (`19af992c`), but the shim's `point()` table had no `Vector3` type, so both drops returned early. `showBannerNow` now calls `bannerTween:Cancel()` (`ee418bf6`), but the `TweenService` mock had no `Cancel`. | `point()` carries `__type = "Vector3"`, the shim defines `typeof`, and the tween mock has a no-op `Cancel`. |

No test was weakened or skipped again. The 4 target tests pass with the toolchain present.
Full suite with the pinned toolchain present on the rebased tree: **2168 tests, 3 failures,
9 skips**. Remaining
failures: `test_every_push_posts` (older heading-less commits), `test_standing_rules`
(`BOARD-BOOFY.md` silent), and `test_project_tree` (`server/ServerGuard.luau` looks up
`ReplicatedStorage.HG_Beta_PlaceInfo`, which `default.project.json` does not build).
The last one is pre-existing and outside these 4 harnesses.

## Batch 9 - final cleanup (2026-12-17)

Scope: `projects/hidden-gems-beta/src` only. Repo work only, no Studio. Re-ran the tooling the
repo now documents (`make sourcemap` and `make lint` from the repo root, after
`bash scripts/setup_tools.sh rojo luau-lsp`): rojo 7.7.1, luau-lsp 1.70.1, globalTypes.d.luau
20,016 lines. `make lint` still exits 2 (the analyzer exits 1) while findings remain.

### Findings before this batch

The source tree moved since Batch 7 (`origin/main` at `79c5197e`), so two new table-shape
findings were present on this run: `NpcTalk.dressed` (map pass 9) and `MovePoseRunner.flatYaw`
(movement pass 4). Raw output: **8 lines**. Unique file:line findings: **6** in 5 files
(`MovePoseRunner.luau:194` and `:645` are each printed twice by `make lint`).

| File:line | Finding | Cause |
| --- | --- | --- |
| `server/NpcTalk.luau:73:10` | `TypeError: Key 'dressed' not found in table 'NpcTalk'` | Table-shape declaration-order false positive: `NpcTalk.dressed` was first assigned later in `start`, yet read in the second-start guard. |
| `server/Shop.luau:120:20` | `TypeError: Unknown require: game/ServerScriptService/Outfitters` | Place-only script, absent from the repo (Batch 7/8). |
| `client/PhotoModeClient.luau:16:7` | `LocalUnused: watchedGui` | Movement file; line pinned by `scripts/test/test_movement_pass1_round08.py` (Batch 3/7). |
| `client/MovePoseRunner.luau:194:20` | `TypeError: Key 'flatYaw' not found in table 'MovePoseRunner'` | Table-shape declaration-order false positive: `MovePoseRunner.flatYaw` is declared at line 714 after its call sites; movement file. |
| `client/MovePoseRunner.luau:645:26` | `TypeError: Key 'flatYaw' not found in table 'MovePoseRunner'` | Same helper, same cause; movement file. |
| `client/MineLifeClient.luau:159:2` | `TypeError: Value of type 'Tween?' could be nil` | Optional-narrowing false positive; pickaxe stream file (Batch 4/5/7). |

### Fix in this batch (1 finding cleared)

| File:line | Change | Findings cleared |
| --- | --- | ---: |
| `server/NpcTalk.luau` | Added `NpcTalk.dressed = 0` at the top of the module, beside the other `NpcTalk` fields, with a comment that `start` sets it and the second-start guard reads it. The read still has `or 0`; no runtime behaviour changes. | 1 |

Added `scripts/test/test_luau_lsp_batch9.py` (source check that `NpcTalk.dressed = 0` is declared
once, after `local NpcTalk = {}` and before `function NpcTalk.start()`).

### Findings after this batch

Fresh `make lint`: **7 raw lines**, **5 unique findings** in 4 files: 4 `TypeError` and 1
`LocalUnused`. No `SameLineStatement`, `CommentDirective`, `LocalShadow`, `ImportUnused`,
`DuplicateFunction` or `FunctionUnused` findings remain.

### Final disposition of the 5 open findings

| File:line | Disposition | Reason |
| --- | --- | --- |
| `server/Shop.luau:120` `Outfitters` require | **External / place-only, open** | `ServerScriptService/Outfitters` is Boofy's place-only script and is not in the repo; a stub is forbidden by `docs/SAVE-SAFETY.md` and guarded by `scripts/test/test_save_safety.py`; `Shop.luau` is Boofy's read-only synced copy. |
| `client/PhotoModeClient.luau:16` `watchedGui` | **Movement file, open** | Movement stream is locked and out of scope for this batch; the line is pinned by `scripts/test/test_movement_pass1_round08.py`. |
| `client/MovePoseRunner.luau:194`, `:645` `flatYaw` | **Movement file, open** | Movement stream is locked and out of scope; same declaration-order false positive as `Save.toast` and `NpcTalk.dressed`, cleared when the movement stream is open. |
| `client/MineLifeClient.luau:159` `Tween?` | **Pickaxe file, open** | Pickaxe stream is out of scope; the tween is assigned immediately before `:Play()`. |

No finding was silenced with a lint directive or a weakened test. No movement file, pickaxe
file, `RusticShapes.luau`, `SAVE-LOCK.md`, `BOARD-BOOFY.md`, parked chibis/mine file or Studio
work was touched.
