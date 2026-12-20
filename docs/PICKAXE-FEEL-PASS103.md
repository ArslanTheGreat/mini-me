# Pickaxe Feel Pass 103 (TEST ONLY)

Base `b9daf3ba8` on `main`. Fix/tests commit `973a58492`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. R6 only, C0 only.

Focus targets:
1. Mouse 18 px drag slop matches touch slop exactly, including a drag starting right at the 18 px edge.
2. Losing window focus mid-drag or mid-swing ends Carry and Juice clean, with no stuck drag memory and no sound or arc left running on focus return.
3. Two fingers on screen during a swing then one finger lifting: no second swing, no dropped swing, and drag lock clears only when all fingers lift.
4. The 0.3833 grip fraction against each of the eight tier meshes: measure each tier's real handle length and check the fraction lands the head on the shaft in hand and stowed; report any tier whose native handle is not the longest axis as a protected `Pickaxe.luau` / `Tools.luau` geometry question.

## Lane fixes

### Target 1 - one 18 px straight-line slop for mouse and touch (Juice)

`PickaxeJuiceClient.luau` now stores the mouse press origin `mouseStart` from `UserInputService:GetMouseLocation()` when the primary button goes down. `updateMouseDrag()` computes straight-line `(mousePos - startPos).Magnitude`, the same measurement touch uses with `(pos - startPos).Magnitude`, and compares both with the same strict `> TOUCH_DRAG_SLOP` where `TOUCH_DRAG_SLOP = 18`. At exactly 18 px both stay not dragging; at 18.001 px both drag. The old `GetMouseDelta()` / `delta.Magnitude` accumulation stays only as the fallback if mouse location is unavailable, so the pass 102 helper pins stay valid. `clearMouseMemory()`, release, focus loss, look reset and character watch clear `mouseStart` along with the mouse drag fields. No second input path was added; `updateMouseDrag()` still polls `IsMouseButtonPressed(MouseButton1)`.

Proof numbers (same function and same input array for both paths): offsets `(18, 0)`, `(0, 18)`, `(-18, 0)`, `(0, -18)`, `(17.999, 0)`, `(12.7279, 12.7279)` are all `false`; `(18.001, 0)` and `(13, 12.5)` are `true`. Both source comparisons are the same strict `> TOUCH_DRAG_SLOP`; no `>=` exists.

### Target 2 - focus loss mid-drag and mid-swing ends clean (Juice + Carry)

Juice `WindowFocusReleased` now clears touch drag memory (including every tracked finger), mouse drag memory, `swingSlashDone`, `lastComboPhase`, `lastSwingFrame`, `lastSwingWall` and `lastArcWall`, bumps `tierEpoch`, clears `impactTier`, and calls `clearLook()`. `clearLook()` cancels `frameTween`, hides and resets impact frame/bar, clears hit numbers and slash pool, and calls `stopHitSounds()`; `stopHitSounds()` increments `soundEpoch`, stops and destroys every pooled sound, and empties the pool so delayed layer, tail and break callbacks from the old tier cannot fire. Juice still writes no attributes (`SetAttribute` count is 0).

Carry connects `UserInputService.WindowFocusReleased` to `focusLostClean()` behind `pcall`. The handler keeps the equipped tool and carry state, drops any stray `RightGrip`, clears `wasSwinging`, `shoulderWake`, `returnHold`, `drop`, `swingLean`, `swingLift`, `swapAbort` and every pose field, restores `HGGrip.C0` and `Right Shoulder.C0` through `restore(st)`, and when a swing was active clears carry attributes, resets carry weight to 0 and writes one `HG_PickSwingReset`. No forbidden input listener was added; Carry remains R6 and C0 only. Focus return starts from clean rest/carry with no old arc, sound or stuck drag memory.

### Target 3 - two-finger swing and lift (Juice)

Juice keeps a `touchActive` table keyed by every finger down, cleared by `clearTouchMemory()`, `clearLook()`, character watch and focus loss. `TouchStarted` records every finger before checking whether the primary owner exists; a second finger returns without touching drag or swing timing, so it never starts a second arc or resets a live swing. `TouchEnded` removes only the lifted finger; a secondary lift returns immediately while the primary stays down. When the primary lifts while another finger remains, the primary fields clear but `touchDragging` and swing memory stay, with `touchWall` refreshed; drag lock clears with `touchDragging = false` only when the last finger lifts. `clearStaleTouch()` now also times out when the primary is nil but another tracked finger remains, so a lost final finger cannot leave the lock stuck.

Model proof: primary finger and second finger on screen during a swing; lifting the primary leaves the second active and keeps `swing_done = True` with `arcs = 1`; lifting the second clears `touchActive` and `touchDragging`, still with `arcs = 1` and `swing_done = True`. Drag case: primary drags past 18 px, second finger touches/moves/lifts, primary lift keeps drag lock `True`, final finger lift clears it to `False`.

### Target 4 - measured handle length and 0.3833 grip fraction (Carry)

Carry `tierGripXFor(st)` now measures the real handle length as the longest axis of `Handle.Size` (`X`, `Y`, `Z`), not only `X`. It keeps the protected `GripC1` / `joint.C1` read and the old `0.3833 * sx` clamp line, then overrides a protected `GripC1` or joint C1 when it disagrees with the measured length by more than 0.05. Stowed `carryBasis` uses this measured `tierGripXFor(state)` for `passC1X` with the matching C1 fallback; all eight tiers measure 3.3 studs along their real longest axis and get `passC1X = 0.3833 * 3.3 = 1.26489` (clamped 1.26489), so stowed fraction is 0.3833 for all eight.

#### Real tier mesh measurements (owned GLBs, stdlib parse of POSITION min/max x node scale)

| Tier | Borrowed mesh | Native X | Native Y | Native Z | Longest axis | Native longest (m) | Fitted longest (studs) | Protected C1 X (`0.3833 * Size.X`) | Measured grip X (`0.3833 * 3.3`) |
| --- | --- | ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: |
| wood | starter | 0.088794 | 1.150000 | 0.562264 | **Y** | 1.15 | 3.3 | 0.09767 | 1.26489 |
| stone | starter | 0.088794 | 1.150000 | 0.562264 | **Y** | 1.15 | 3.3 | 0.09767 | 1.26489 |
| copper | steel | 0.089132 | 1.150000 | 0.580522 | **Y** | 1.15 | 3.3 | 0.09804 | 1.26489 |
| iron | steel | 0.089132 | 1.150000 | 0.580522 | **Y** | 1.15 | 3.3 | 0.09804 | 1.26489 |
| gold | titanium | 0.090263 | 1.150000 | 0.606409 | **Y** | 1.15 | 3.3 | 0.09928 | 1.26489 |
| crystal | titanium | 0.090263 | 1.150000 | 0.606409 | **Y** | 1.15 | 3.3 | 0.09928 | 1.26489 |
| obsidian | obsidian | 0.087551 | 1.150000 | 0.577031 | **Y** | 1.15 | 3.3 | 0.09630 | 1.26489 |
| uranium | void | 0.088548 | 1.150000 | 0.604296 | **Y** | 1.15 | 3.3 | 0.09739 | 1.26489 |

GLB raw extents before root scale: starter X 0.338429 / Y 4.383086 / Z 2.143000; steel 0.338429 / 4.366468 / 2.204200; titanium 0.338808 / 4.316607 / 2.276200; obsidian 0.338808 / 4.450283 / 2.233000; void 0.338808 / 4.400214 / 2.312200. Every one scales to native height 1.15 m, and `Pickaxe.fit` scales the longest extent (Y) to 3.3 studs, leaving `Size.X` at only 0.251-0.259 studs.

#### In hand and stowed check

- **Stowed:** lane `carryBasis` uses measured `tierGripXFor` = 1.26489 with matching C1 fallback, so the fist sits at 0.3833 of the real 3.3-stud handle for all eight tiers. **Passes in lane.**
- **In hand:** protected `Pickaxe.luau` sets `GripC1 = CFrame.new(Pickaxe.GRIP_FROM_CENTRE * size.X, 0, 0)`. Because every one of the five borrowed tier meshes is Y-long, not X-long, its protected in-hand C1 X is only 0.0963-0.0993 instead of 1.26489 (a gap over 1.16 studs), and the protected mesh/axis orientation still assumes the X axis is the handle. Therefore the 0.3833 fraction **does not land the head on the shaft in hand** for any of the eight tiers under protected `Pickaxe.luau` / `Tools.luau` geometry. This is the protected geometry question required by target 4 and is reported only; no protected file was edited. The five owned meshes are also not yet placed as MeshParts in Studio (`ASSET-IDS.md` placement owed), so this needs the owner's Studio mesh check too.

## Files changed (lane only)

- `projects/hidden-gems-beta/src/client/PickaxeCarry.luau` and byte-identical `projects/hidden-gems/Client/PickaxeCarry.luau` (hash `bd6320474f426ef4`).
- `projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau` and byte-identical `projects/hidden-gems/Client/PickaxeJuiceClient.luau` (Juice shared file untouched, 39766 bytes, hash `3a55f902fdc2262a`).
- Carry hash pins refreshed across 11 older pass tests from `67db11f168ba770b` to `bd6320474f426ef4`.
- New pass 103 tests `scripts/test/test_pickaxe_feel_pass103_round01.py` .. `round20.py` and `captures/pickaxe-feel-pass103/gen_tests.py`.

## Lane guards

- `MineLifeClient.luau` protected and unedited: no `FEEL_PASS_103`, no `HG_PickSwingReset`, still has `beginPress(input, false)`, touch-only `TOUCH_TAP_SLOP = 18` cancel in `finishPress`, and `PickaxeClip.patternReset(pattern)`.
- One-hit-per-click, held mouse press repeat and pattern-reset faults in `MineLifeClient.luau` remain reported owner decisions; no listener added.
- Protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, `MineLifeClient.luau`, `Save.luau`, ride, movement, mine, origin files, Boofy's HUD files and `SAVE-LOCK.md` untouched.
- Juice has no `SetAttribute`; Carry has no `.Transform`, no `R15`, no forbidden input listeners.
- Pass 98 Part A parity sync stays an Arslan and Boofy decision (37 BETA/map mismatch files, origin commits `cd93ddcee`, `8f0f137a2`, `439ef1ae3`, PickaxeSwing `RENDER_PRIORITY` +16 and old price/glimmer pins).

## Outside-lane faults (reported only)

- Target 4 protected geometry: all five owned pickaxe GLBs (used by all eight tiers) have longest axis Y, not X; protected `Pickaxe.luau` `GripC1` uses `size.X` and protected `Tools.luau` placement assumes the X handle axis. In-hand grip fails the 0.3833 handle fraction by over 1.16 studs per tier until protected geometry or mesh orientation is fixed. Owner decision.
- Target 1 mouse press repeat and touch-only drag cancel in protected `MineLifeClient.luau` stand from pass 102; pattern-reset listener still has no `HG_PickSwingReset` reader. Owner decision.
- `MineLifeClient` still does not read ride, card open or TalkOpen; `ToolOwn.equip` still drops second fast double tap as equip busy.
- Pass 98 Part A stands; Arslan and Boofy decision.

## Checks

- Fail-first on pre-fix lane source: `Ran 20 tests in 0.073s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.110s OK`.
- Focused pickaxe `test_pickaxe*.py`: `Ran 2381 tests in 3.086s FAILED (failures=195, errors=56, skipped=227)`; 2361 baseline tests + 20 pass 103 tests, same 251 baseline failures and errors, 0 new failure names.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.235s FAILED (failures=20)`; all 20 are outside-lane PhysicalMining parity failures.
- Parser test: `Ran 3 tests in 0.001s OK (skipped=3)` (no Luau parser binary).
- Final full count mirror before close-out: `10334` tests (`10314` at pass 102 + 20 pass 103 tests).


## Close-out (2026-12-19 18:17 CST (Saturday))

Fix commit `973a58492`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

### Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.073s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.110s OK`.
- Focused pickaxe: `Ran 2381 tests in 3.086s FAILED (failures=195, errors=56, skipped=227)`; 2361 baseline tests + 20 pass 103 tests, same 251 baseline failures and errors, 0 new failure names.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.235s FAILED (failures=20)`; all 20 are outside-lane PhysicalMining parity failures.
- Parser test: `Ran 3 tests in 0.001s OK (skipped=3)` (no Luau parser binary).
- Full count mirror: `10334` tests (10314 at pass 102 + 20 pass 103).

### Proof (`captures/pickaxe-feel-pass103/`)
20 source SVG mockups with `frame.svg` and `note.md` each under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/` (fail-first, after-fix, focused pickaxe, pass 95-98, parser), `fix.patch`. Source mockups, not live Studio Play. TEST ONLY, 0 Studio Play frames, no save, no publish.

### Studio Play check for pass 103 (owed on TahaLaptop and the owner's phone)
1. Drag mouse and touch at and just past 18 px: both start dragging at the same distance; edge drags behave the same.
2. Lose focus mid-drag and mid-swing: Carry restores clean and Juice leaves no sound, arc, number or flash when focus returns.
3. Two fingers during a swing then one lifts: no second swing, no dropped swing; drag lock clears only when all fingers lift.
4. Stowed all eight tiers use measured grip X; in hand the Y-long owned meshes show the protected Pickaxe/Tools geometry fault for owner decision.
5. Ready prints: `[Carry] feel pass 103 ready:` and `[Juice] feel pass 103 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.


## Fresh origin merge before push

- Origin/main moved to `c30cc3a53` (map audit pass 60, NPC audit pass 57, card audit passes 66-68) and merged keeping both sides at `4194a2924`. Merged test count `10435` (`10415` origin + 20 pass 103 tests). Merged tree: pass 103 `Ran 20 tests in 0.090s OK`; focused pickaxe `Ran 2381 tests in 3.374s FAILED (failures=195, errors=56, skipped=227)` same baseline and same 251 failure names; pass 95/96/97/98 `Ran 80 tests in 0.236s FAILED (failures=20)` same outside-lane failures; parser `Ran 3 tests in 0.002s OK (skipped=3)`; ledger clean (`TEST ONLY: 6862 rows`); `QUEUE OK`; count mirror `10435`. All doc, queue, board, handoff, progress and capture conflicts kept both sides.


## Second fresh origin merge before push

- Origin/main moved to `3d976b1e2` (NPC audit pass 58) and merged keeping both sides at `12bc082f8`. Final merged test count `10455` (`10435` origin + 20 pass 103 tests). Merged tree: pass 103 `Ran 20 tests in 0.104s OK`; focused pickaxe `Ran 2381 tests in 3.440s FAILED (failures=195, errors=56, skipped=227)` same baseline; pass 95/96/97/98 `Ran 80 tests in 0.329s FAILED (failures=20)` same outside-lane failures; ledger clean (`TEST ONLY: 6882 rows`); `QUEUE OK`; count mirror `10455`. Conflicts in board, README, handoff, state, where-we-are and progress kept both sides.
