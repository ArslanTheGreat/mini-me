# Pickaxe Feel Pass 104 (TEST ONLY)

Base `ab49f1c30` on `main`. TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. R6 only, C0 only.

Lane source edits only in local `projects/hidden-gems-beta/src/client/PickaxeCarry.luau` and `projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau`, copied byte-identical to the map. Protected `MineLifeClient.luau`, `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, `Save.luau`, `PickaxeLadder.luau`, `PickaxeTiers.luau`, ride, movement, mine and origin files are unedited. Boofy HUD files untouched.

## Target 1 - in-hand grip today (numbers only, protected files unedited)

Protected `Pickaxe.luau` has `GRIP_FROM_CENTRE = 0.5 - (GRIP_FROM_BUTT_M / MESH_LENGTH_M) = 0.3833`, and `gripFrames` sets `c1 = CFrame.new(GRIP_FROM_CENTRE * size.X, 0, 0)`. All five owned tier meshes are Y-long after fitting the longest axis to 3.3 studs. The protected in-hand `C1` therefore uses `size.X` (0.25123 to 0.25901), not the 3.3-stud Y handle, and gives `C1.X = 0.09630` to `0.09928` for every tier. All eight tiers borrow one of these five meshes, so the hold fails for all eight.

### Exact per-tier numbers

| tier | borrowed mesh | fitted Size X | fitted Size Y | fitted Size Z | protected in-hand C1 X = 0.3833 * size.X | C1 fraction of 3.3 handle (C1.X / 3.3) | offset on +X side from shaft centre | inside +X shaft face (Size.X / 2 - C1.X) | correct longest-axis C1 = 0.3833 * 3.3 | error (correct - current) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| wood | starter | 0.25480 | 3.30000 | 1.61345 | 0.09767 | 0.0296 | 0.09767 | 0.02974 | 1.26489 | 1.16722 |
| stone | starter | 0.25480 | 3.30000 | 1.61345 | 0.09767 | 0.0296 | 0.09767 | 0.02974 | 1.26489 | 1.16722 |
| copper | steel | 0.25577 | 3.30000 | 1.66585 | 0.09804 | 0.0297 | 0.09804 | 0.02985 | 1.26489 | 1.16685 |
| iron | steel | 0.25577 | 3.30000 | 1.66585 | 0.09804 | 0.0297 | 0.09804 | 0.02985 | 1.26489 | 1.16685 |
| gold | titanium | 0.25901 | 3.30000 | 1.74013 | 0.09928 | 0.0301 | 0.09928 | 0.03023 | 1.26489 | 1.16561 |
| crystal | titanium | 0.25901 | 3.30000 | 1.74013 | 0.09928 | 0.0301 | 0.09928 | 0.03023 | 1.26489 | 1.16561 |
| obsidian | obsidian | 0.25123 | 3.30000 | 1.65583 | 0.09630 | 0.0292 | 0.09630 | 0.02932 | 1.26489 | 1.16859 |
| uranium | void | 0.25409 | 3.30000 | 1.73407 | 0.09739 | 0.0295 | 0.09739 | 0.02965 | 1.26489 | 1.16750 |

### Native GLB extents at root scale (metres)

| borrowed mesh | native X | native Y | native Z | longest axis |
| --- | ---: | ---: | ---: | --- |
| starter | 0.088794 | 1.150000 | 0.562264 | Y |
| steel | 0.089132 | 1.150000 | 0.580522 | Y |
| titanium | 0.090263 | 1.150000 | 0.606409 | Y |
| obsidian | 0.087551 | 1.150000 | 0.577031 | Y |
| void | 0.088548 | 1.150000 | 0.604296 | Y |

### Where the hand sits on the mesh today

- `C1 = (0.09630 to 0.09928, 0, 0)`: the hand sits at mid-shaft (`Y = 0`, halfway along the 3.3-stud handle, 1.65 studs from the butt) and only 0.09630 to 0.09928 studs out from the shaft centre toward the +X side. That is 0.02932 to 0.03023 studs inside the +X face, not on the handle axis, so the pickaxe turns crosswise in the hand.
- The hold should be `C1 = (0, 1.26489, 0)` on the longest axis Y (sign toward the butt per the mesh orientation): 1.26489 studs from centre, 0.3833 of the 3.3-stud handle, which is 0.38511 studs from the butt end (11.67% along the handle from the butt). Current `C1.Y = 0` places the hand 1.26489 studs too low and 0.097 studs sideways.
- The fix is in protected `Pickaxe.luau` (use the longest axis instead of `size.X`); no protected file is edited here. Owner decision.

## Target 2 - price check as on main now (report only)

Read from `PickaxeLadder.rows` and `PickaxeTiers.tiers` on main at base `ab49f1c30`. There is no Glimmer currency in the current ladder: rows carry `price` and `exp`, `PickaxeLadder.prices()` returns `{ shards = row.price, exp = row.exp }`, `PickaxeTiers.tiers[i]` copies `price = row.price` and `exp = row.exp`, `Config.economy.pickPrice` uses `price.shards` and `price.exp`, and `Save.luau`/`Wallet.luau` migrate old `glimmer` to `exp` once.

| tier | exact price (Shards) | exact currency key for Shards | exact second price | exact currency key for second price |
| --- | ---: | --- | ---: | --- |
| wood | 0 | `shards` | 0 | `exp` |
| stone | 250 | `shards` | 20 | `exp` |
| copper | 650 | `shards` | 45 | `exp` |
| iron | 1600 | `shards` | 100 | `exp` |
| gold | 3800 | `shards` | 220 | `exp` |
| crystal | 9000 | `shards` | 500 | `exp` |
| obsidian | 21000 | `shards` | 1200 | `exp` |
| uranium | 48000 | `shards` | 3000 | `exp` |

Plain answer: Stone today is **250 Shards plus 20 exp** (`price = 250` with key `shards`, `exp = 20` with key `exp`), not 20 Glimmer. Glimmer no longer exists in the ladder. Arslan's rule "250 Shards and 20 Glimmer" is therefore met in amount for the second cost only as `exp`; if the owner wants the second cost named Glimmer, that is a protected ladder/Save/Config decision, reported only.

## Target 3 - stowed fraction follows the longest axis

Carry `tierGripXFor(st)` reads handle `Size.X`, `Size.Y`, `Size.Z`, takes the longest axis, computes `math.clamp(0.3833 * length, 0.25, 1.5)` when the longest axis is not X, and overrides a mismatched `GripC1` or joint C1 when the difference is over 0.05. `carryBasis` uses that measured value for `passC1X` on stowed carry.

- X-long test mesh: `Size = (3.3, 0.18, 0.18)`. Longest axis X length 3.3 -> measured `0.3833 * 3.3 = 1.26489`; stowed `C1 = (1.26489, 0, 0)`, fraction `0.3833`. Protected X-long `GripC1` is also `1.26489`, so the head lands on the shaft end in the stowed pose with no mismatch.
- Y-long real tier (starter, wood/stone): fitted `Size = (0.25480, 3.30000, 1.61345)`. Longest axis Y length 3.3 -> measured `1.26489`; protected Y-long `GripC1 = 0.09767` is overridden because the difference `1.16722 > 0.05`; stowed `C1 = (0, 1.26489, 0)`, fraction `0.3833`.
- All eight tiers and the X-long test mesh give the same stowed grip magnitude `1.26489` (fraction `0.3833`); head stays on the shaft end on the longest axis.

## Target 4 - missing MeshPart tier fallback and one report

Protected `Pickaxe.build` already falls back to two visible Parts when `ReplicatedStorage.ToolMeshes.<template>` is missing: `HandleKind = "parts"`, fallback shaft `3.30 x 0.18 x 0.18` (X-long), fallback head `2.20`, and it prints its own `[Pick] <tier>: no mesh in ReplicatedStorage.ToolMeshes.<template>, part fallback stands in ...` line per build. Protected `Tools.build` still returns the pickaxe. No invisible pickaxe and no error in the fallback branch.

Lane change in local `PickaxeCarry.luau`:
- `meshTemplatePresent(templateName)` checks `ReplicatedStorage.ToolMeshes.<template>` for a `MeshPart` inside `pcall`, so a missing folder, missing part, non-MeshPart or bad tool never errors.
- `reportMissingTier(tool, tierNow)` reads `MeshTemplate` (or the tier borrow map as fallback), checks the template, and records `TIER_MISSING_REPORT[tierNow] = true` before one print: `[Carry] feel pass 104: tier <tier> missing MeshPart ReplicatedStorage.ToolMeshes.<template>; part fallback stands, no invisible pickaxe`. A repeated swap, attach or step on the same missing tier does not print again in the session. A different missing tier reports once for that tier.
- The report hooks run in `attach` (after the tier attribute), in `noteTierChange` before the same-tier early return (tier swap on held pickaxe), and in `step` after `noteTierChange` (same held tool / rebuilt fallback).
- Fallback carry stays on the visible Part handle with X-long size 3.3, so `tierGripXFor` measures `1.26489` and stowed carry lands head on shaft; carry `resolve` accepts the Part handle and HGGrip, so there is no drop and no error on a swap to a missing tier. `PickaxeJuiceClient` keeps the visible fallback bound with no phantom arc on bare hand; carry owns the missing tier report.
- Note: protected `Pickaxe.build` still prints its own `[Pick]` fallback line on each build; that is outside lane and reported, not edited. The lane's missing-tier report is once per tier per session.

## Outside-lane faults (reported only, no edits)

- Protected `Pickaxe.luau` in-hand grip uses `size.X` for Y-long owned meshes: `C1.X = 0.09630 to 0.09928` instead of longest-axis `1.26489`; all eight tiers affected. Owner decision.
- Target 2 `exp` second cost replaces old Glimmer; old ladder/progression tests that still regex `glimmer` are baseline outside-lane failures. No edit to `PickaxeLadder`/`PickaxeTiers`.
- Protected `Pickaxe.build` prints `[Pick] ... no mesh ...` per build on missing templates; lane reports once per tier. Owner decision if the protected line should also be deduped.
- Protected `MineLifeClient.luau` owner faults stand: mouse press repeat, touch-only drag cancel in `finishPress`, no `HG_PickSwingReset` pattern reset listener. No edit.
- Pass 98 Part A stands: BETA/map mismatch files, origin commits `cd93ddcee`, `8f0f137a2`, `439ef1ae3`, PickaxeSwing `RENDER_PRIORITY` +16 and old price/glimmer pins. Arslan and Boofy decision.
- Protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, `MineLifeClient.luau`, `Save.luau`, `PickaxeLadder.luau`, `PickaxeTiers.luau`, ride, movement, mine, origin files, Boofy HUD files and `SAVE-LOCK.md` untouched.

## Checks

Pending final runs. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. R6 only, C0 only.


## Close-out (2026-12-19 18:35 CST (Saturday))

Fix commit `5ffee2340`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

### Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.058s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.090s OK`.
- Focused pickaxe: `Ran 2401 tests in 3.000s FAILED (failures=195, errors=56, skipped=227)`; 2381 baseline tests + 20 pass 104 tests, same baseline 251 failures and errors, 0 new failure names.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.200s FAILED (failures=20)`; all 20 are outside-lane PhysicalMining parity failures.
- Parser test: `Ran 3 tests in 0.001s OK (skipped=3)` (no Luau parser binary).
- Full count mirror: `10475` tests (10455 at pass 103 + 20 pass 104).

### Proof (`captures/pickaxe-feel-pass104/`)
20 source SVG mockups with `frame.svg` and `note.md` each under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/` (fail-first, after-fix, focused pickaxe, pass 95-98, parser, focused baseline), `fix.patch`. Source mockups, not live Studio Play. TEST ONLY, 0 Studio Play frames, no save, no publish.

### Studio Play check for pass 104 (owed on TahaLaptop and the owner's phone)
1. In hand all eight tiers: record the crosswise hold for the owner's protected `Pickaxe.luau` decision (numbers in Target 1).
2. Shop Stone Pickaxe: confirm 250 Shards and 20 exp shown.
3. Stowed all eight tiers: head sits on shaft end; X-long future mesh will follow the longest axis.
4. Swap to a tier with no MeshPart placed: visible part fallback, no invisible pickaxe, no error, one missing tier report per missing tier.
5. Ready prints: `[Carry] feel pass 104 ready:` and `[Juice] feel pass 104 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.


## Fresh origin merge before push (2026-12-19 18:36 CST (Saturday))

- Origin/main moved to `b09f7a88c` (12 commits: card audit pass 69, NPC audit pass 59, map audit pass 61 and other lanes) and merged keeping both sides. Conflicts in `BOARD-BUFFY.md`, `README.md`, `docs/BUCK-HANDOFF.md`, `docs/CURRENT-STATE.md`, `docs/WHERE-WE-ARE.md` and `projects/hidden-gems/progress.json` kept both sides (markdown union ours then theirs; progress checks union ours then theirs). `docs/PROOF-LEDGER.md` and `plans/QUEUE-REPO.md` auto-merged.
- Merged test count `10535`. Merged tree checks: pass 104 `Ran 20 tests in 0.110s OK`; focused pickaxe `Ran 2401 tests in 3.486s FAILED (failures=195, errors=56, skipped=227)` same baseline and same failures; pass 95/96/97/98 `Ran 80 tests in 0.308s FAILED (failures=20)` same outside-lane failures; parser `Ran 3 tests in 0.001s OK (skipped=3)`; ledger clean (`TEST ONLY: 6962 rows`); `QUEUE OK`; count mirror `10535`.
