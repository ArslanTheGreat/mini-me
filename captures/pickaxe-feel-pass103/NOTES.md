# Pickaxe Feel Pass 103 notes (TEST ONLY)

Closed 2026-12-19 18:17 CST (Saturday). Fix commit `973a58492`. TEST ONLY, 0 Studio Play frames, no save, no publish.

Focus: target 1 shared 18 px mouse/touch slop, target 2 focus loss mid-drag and mid-swing ends Carry and Juice clean, target 3 two fingers during a swing then one lifts, target 4 eight-tier 0.3833 grip fraction and real handle length measurement. MineLifeClient stays protected and unedited; one-hit-per-click, held mouse press repeat and pattern-reset faults stay reported owner decisions. Pass 98 Part A stands. No protected, ride, movement, mine, HUD, origin or Save file was touched.

## Fixes in lane
1. Target 1: Juice records `mouseStart` from `UserInputService:GetMouseLocation()` on press and measures straight-line `(mousePos - startPos).Magnitude` with the same strict `> TOUCH_DRAG_SLOP` (18) as touch `(pos - startPos).Magnitude`. Mouse and touch edge tests use the same numbers: 18 px and under false, 18.001 px true. GetMouseDelta accumulation remains only as fallback; no second input path. `mouseStart` clears on release, focus, look reset and character watch.
2. Target 2: Juice `WindowFocusReleased` clears touch and mouse memory, all finger records, swing/combo/arc timing, bumps tier epoch and calls `clearLook()`, cancelling frame tween, impact frame/bar, numbers, slash pool and pooled sounds. Carry adds `focusLostClean` on `WindowFocusReleased` behind pcall: keeps the tool, drops stray RightGrip, clears every swing and pose field, restores `HGGrip.C0` and `Right Shoulder.C0`, and on a live swing clears attributes, resets weight and writes one `HG_PickSwingReset`.
3. Target 3: Juice adds `touchActive` tracking every finger. Secondary touches and lifts never replace the primary drag or touch swing timing; primary lift with another finger down keeps drag lock and refreshes `touchWall`; drag lock clears only on the last finger lift. `clearStaleTouch` times out when primary is nil but another finger remains.
4. Target 4: Carry `tierGripXFor` measures the longest axis of `Handle.Size` (X, Y or Z) and computes `0.3833 * length`; stowed `carryBasis` uses that measured grip X with matching C1 fallback. All five owned GLBs measure 1.15 m tall (longest axis Y) and fit to 3.3 studs, so stowed grip is 1.26489 for all eight tiers. Protected `Pickaxe.luau` uses `size.X`, giving 0.0963-0.0993 for every borrowed Y-long tier mesh; in-hand fraction does not land on the shaft and is reported as a protected geometry question.
5. Carry hash pins refreshed to `bd6320474f426ef4` across 11 earlier test files.

## Real mesh measurements (native extents x root scale)
| Mesh | X | Y | Z | Longest | Protected in-hand C1 X | Measured grip X |
| --- | ---: | ---: | ---: | --- | ---: | ---: |
| starter | 0.088794 | 1.150000 | 0.562264 | Y | 0.09767 | 1.26489 |
| steel | 0.089132 | 1.150000 | 0.580522 | Y | 0.09804 | 1.26489 |
| titanium | 0.090263 | 1.150000 | 0.606409 | Y | 0.09928 | 1.26489 |
| obsidian | 0.087551 | 1.150000 | 0.577031 | Y | 0.09630 | 1.26489 |
| void | 0.088548 | 1.150000 | 0.604296 | Y | 0.09739 | 1.26489 |

## Outside-lane findings (reported only)
- Target 4 protected geometry: all five owned pickaxe meshes (all eight ladder tiers borrow them) have longest axis Y; protected `Pickaxe.luau` `GripC1 = GRIP_FROM_CENTRE * size.X` gives 0.0963-0.0993 instead of 1.26489 in hand. Protected `Pickaxe.luau` / `Tools.luau` geometry question. Studio placement of the five MeshParts is also owed per `ASSET-IDS.md`.
- Target 1 protected `MineLifeClient.luau`: mouse press repeat, touch-only drag cancel in `finishPress`, and no `HG_PickSwingReset` pattern reset listener. Owner decisions; no edit.
- Pass 98 Part A stands: 37 BETA/map mismatch files, origin commits `cd93ddcee`, `8f0f137a2`, `439ef1ae3`, PickaxeSwing `RENDER_PRIORITY` +16 and old price/glimmer pins. Arslan and Boofy decision.
- `MineLifeClient` still does not read ride, card open or TalkOpen; `ToolOwn.equip` still drops second fast double tap as equip busy.
- Protected Pickaxe.luau, Tools.luau, PickaxeJuice.luau, MineLifeClient.luau, Save.luau, ride, movement, mine, origin files, Boofy's HUD files and SAVE-LOCK.md untouched.

## Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.073s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.110s OK`.
- Focused pickaxe: `Ran 2381 tests in 3.086s FAILED (failures=195, errors=56, skipped=227)`; 2361 baseline tests + 20 pass 103 tests, same 251 baseline failures and errors, 0 new failure names.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.235s FAILED (failures=20)`; all 20 are outside-lane PhysicalMining parity failures.
- Parser test: `Ran 3 tests in 0.001s OK (skipped=3)` (no Luau parser binary).
- Full count mirror: 10334 tests (10314 + 20).


## Fresh origin merge before push

- Origin/main `c30cc3a53` merged keeping both sides at `4194a2924`; final count mirror `10435` (10415 origin + 20 pass 103). Merged pass 103 20 OK; focused pickaxe 2381 tests 195 failures 56 errors skipped 227 same baseline; pass 95-98 80 tests 20 outside-lane failures; parser skipped 3; ledger clean (`TEST ONLY: 6862 rows`); `QUEUE OK`. Logs under `logs/merged-*.log`.


## Second fresh origin merge before push

- Origin/main `3d976b1e2` (NPC audit pass 58) merged keeping both sides at `12bc082f8`; final count mirror `10455` (10435 origin + 20 pass 103). Merged pass 103 20 OK; focused pickaxe 2381 tests 195 failures 56 errors skipped 227; pass 95-98 80 tests 20 outside-lane failures; ledger clean (`TEST ONLY: 6882 rows`); `QUEUE OK`. Logs under `logs/merged2-*.log`.
