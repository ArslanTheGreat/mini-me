# Pickaxe Feel Pass 102 notes (TEST ONLY)

Closed 2026-12-19 17:50 CST (Saturday). Fix commit `61a425065`. TEST ONLY, 0 Studio Play frames, no save, no publish.

Focus: target 1 mouse hold and drag, target 2 two pickaxes in the Backpack swapped quickly, target 3 swing lands exactly when the server changes the tool, target 4 head-to-shaft offset for all eight tiers in hand and stowed. MineLifeClient stays protected and unedited; pattern-reset need stays a reported owner decision. Pass 98 Part A parity report stands and no origin file or map copy outside the lane was touched.

## Fixes in lane
1. Target 1: Juice adds mouse drag memory (`mouseHeld`, `mouseDragDistance`, `mouseDragging`) polled on Heartbeat with `IsMouseButtonPressed(MouseButton1)` and `GetMouseDelta()`, same 18 px slop as touch, no second input path. `swingSlash`, `HG_SwingFrameNow` watcher and `onImpact` return while dragging; look reset, focus loss, release and character reset clear the memory. Protected `MineLifeClient` mouse press starts with `beginPress(input, false)`, held press pattern loop repeats and `finishPress` applies the slop cancel only to touch: reported owner decision, not edited.
2. Target 2: Carry `clearOtherPickaxes(character, keepTool)` clears carry flags on every non-equipped pickaxe in character and Backpack on double attach and fresh attach; old state detaches before new state starts. Juice `bindTool` rejects a pickaxe not parented to `player.Character`; ChildAdded releases old before binding; ChildRemoved releases at once.
3. Target 3: Carry matching detach clears every swing, lean, drop, weight, swapAbort, suspend and pose field before restore and drops state; late old-tool unequip keeps active tool; watchers detach only when state matches; step missing-parent branch restores, resets once and drops state. Juice `onImpact` drops old tool on parent mismatch and after tier sync, bumps tier epoch, clears impact tier and arc clock; releaseTool and clearLook clear swing timing, touch and mouse memory and bump tier epoch.
4. Target 4: Carry `gripXFromCFrame` and `tierGripXFor(st)` read live per-tier grip X from `GripC1` attribute, `joint.C1` or `0.3833 * Handle.Size.X` with 0.25..1.5 clamp and 1.265 fallback. Stowed `carryBasis` overrides `passC1X` with the live tier value and uses a matching C1 fallback; in hand keeps protected `GripC0` and `joint.C1`, so all eight tiers share the same 0.3833 grip fraction in hand and stowed.
5. Carry hash pins refreshed to `67db11f168ba770b`.

## Outside-lane findings (reported only)
- Target 1 mouse hold repeat and mouse drag cancel in protected `MineLifeClient.luau`: `onSwingAction` calls `beginPress(input, false)`, held press starts `startPatternLoop()` and keeps swinging after recovery/server confirmation, and `finishPress` applies `TOUCH_TAP_SLOP` only when `press.touch` is true. Owner decision; not edited.
- Target 1 pattern reset: protected `MineLifeClient.luau` still has no `HG_PickSwingReset` listener; owner decision, not edited.
- Target 4 protected geometry: `Pickaxe.luau` uses `GripC1.X = 0.3833 * Handle.Size.X` after fitting the longest axis to 3.3; if a tier mesh's longest axis is not X, its in-hand grip fraction belongs to protected `Pickaxe.luau` / `Tools.luau`. Reported only.
- Pass 98 Part A stands: 37 BETA/map mismatch files, origin commits `cd93ddcee`, `8f0f137a2`, `439ef1ae3`, PickaxeSwing `RENDER_PRIORITY` +16 and old price/glimmer pins. Decision stays with Arslan and Boofy.
- `MineLifeClient` still does not read ride, card open or TalkOpen; `ToolOwn.equip` still drops second fast double tap as equip busy.
- Protected Pickaxe.luau, Tools.luau, PickaxeJuice.luau, MineLifeClient.luau, Save.luau, ride, movement, mine, origin files, Boofy's 13 HUD files and `SAVE-LOCK.md` untouched.

## Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.066s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.070s OK`.
- Focused pickaxe: `Ran 2361 tests in 5.233s FAILED (failures=195, errors=56, skipped=227)`; 2341 baseline tests + 20 pass 102 tests, same total 251 baseline failures and errors, 0 new failure names.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.260s FAILED (failures=20)`; all 20 are outside-lane PhysicalMining parity failures.
- Parser test: `Ran 3 tests in 0.002s OK (skipped=3)` (no Luau parser binary).


## Fresh origin merge

- Origin/main `28086325e` (card audit pass 64) merged into pass 102 keeping both sides at `ad1f7aa87`; merged test count `10274` (origin card pass 64 adds 25 tests; pass 102 adds 20). Merged tree: pass 102 `Ran 20 tests in 0.045s OK`; focused pickaxe `Ran 2361 tests in 2.833s FAILED (failures=195, errors=56, skipped=227)` same baseline; pass 95-98 `Ran 80 tests in 0.243s FAILED (failures=20)` same outside-lane failures; ledger clean (`TEST ONLY: 6702 rows`); `QUEUE OK`.


## Final fresh origin merge before push

- Origin/main moved again to `465331df4` (card audit pass 65 and map audit pass 59) and merged keeping both sides at `a2566e284`; final merged test count `10314`. Merged tree: pass 102 `Ran 20 tests in 0.082s OK`; focused pickaxe `Ran 2361 tests in 3.772s FAILED (failures=195, errors=56, skipped=227)` same baseline; pass 95-98 `Ran 80 tests in 0.243s FAILED (failures=20)` same outside-lane failures; ledger clean (`TEST ONLY: 6742 rows`); `QUEUE OK`.
