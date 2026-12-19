# Pickaxe Feel Pass 102 (TEST ONLY)

Four targets: mouse hold and drag (one click, one hit, one swing, no machine-gun and no swing on drag), two pickaxes in the Backpack swapped quickly (only the equipped one carries, no second attach, no ghost in hand), a swing that lands exactly when the server changes the tool (carry ends clean, no orphan state, no swing left running), and the head-to-shaft offset for all eight tiers in hand and stowed (same grip, no float or sink). TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. R6 only, C0 only, no `Right Shoulder.Transform`. Pass 98 Part A parity report stands; no origin file edited and no map copy synced outside the lane.

## Target 1: hold the mouse button down and drag
- `PickaxeJuiceClient.luau`: added mouse drag memory (`mouseHeld`, `mouseDragDistance`, `mouseDragging`) and a Heartbeat poll (`updateMouseDrag`) using `UserInputService:IsMouseButtonPressed(Enum.UserInputType.MouseButton1)` and `GetMouseDelta()`, with the same `TOUCH_DRAG_SLOP = 18` as touch and no second input listener path (`InputBegan` / `InputChanged` reserved by the protected owner). A press that moves more than the slop sets `mouseDragging`, clears `lastSwingFrame` and `lastSwingWall`, and resets only on a fresh press. `swingSlash`, the `HG_SwingFrameNow` watcher and `onImpact` all return while `mouseDragging` is true; look reset, focus loss, unequip and character reset clear the mouse memory.
- Outside-lane fault in protected `MineLifeClient.luau` (reported only, not edited): `onSwingAction` mouse Begin calls `beginPress(input, false)`, which starts `held` and `startPatternLoop()`; a held mouse press keeps the pattern loop running after recovery/server confirmation, which gives repeated swings while the button is held (machine-gun). `finishPress` applies the `TOUCH_TAP_SLOP` drag cancel only when `press.touch` is true, so a mouse drag never cancels the press in the owner file. One click one hit and one swing is an owner decision in protected `MineLifeClient`; the lane only stops drag arcs and drag hit juice.

## Target 2: two pickaxes in the Backpack swapped quickly
- `PickaxeCarry.luau`: added `clearOtherPickaxes(character, keepTool)` which clears carry flags on every pickaxe other than the equipped one in both the character and the Backpack. It runs on the same-tool double attach branch and on every fresh attach before the new state starts; the attach still detaches any old state first (`keepStow`, old stray grip drop, `PickaxeCarry.detach(state.tool, state.character)`) before `state = st`, so only one carry state and one equipped tool remain. A late old-tool unequip in `detach` keeps the active tool and clears the other pickaxes.
- `PickaxeJuiceClient.luau`: `bindTool` now rejects any pickaxe whose `Parent` is not `player.Character`, so a late or stale bind cannot leave a ghost in hand. `ChildAdded` keeps the deferred parent guard and releases the old tool before binding the new one; `ChildRemoved` still releases at once.

## Target 3: a swing that lands exactly when the server changes the tool
- `PickaxeCarry.luau`: matching `detach` now clears every swing, lean, drop, weight, swapAbort, suspend and pose field before `restore(st)`, disconnects the died, removed and unequip watchers, writes one `HG_PickSwingReset` when the old state was swinging, clears old tool flags and sets `state = nil`. The `ChildRemoved` / `Unequipped` watchers detach only when `state == st`; a late unequip of the old tool cannot wipe the new active state; step's missing-parent branch still restores, resets once and drops state.
- `PickaxeJuiceClient.luau`: `onImpact` drops the old tool at the first parent mismatch (`state.tool = nil`, bumps `tierEpoch`, clears `impactTier` and `lastArcWall`, clears look, returns) and rechecks the tool parent again after `syncTierNow()` before any hit beat, arc or break sound. `releaseTool` and `clearLook` clear swing timing, touch and mouse memory and bump the tier epoch so no old swing arc, sound or delayed callback is left running.

## Target 4: head-to-shaft offset per tier, in hand and stowed
- `PickaxeCarry.luau`: added `gripXFromCFrame` and `tierGripXFor(st)`, which read the live per-tier grip X from `tool:GetAttribute("GripC1")`, then `st.joint.C1`, then `0.3833 * Handle.Size.X`, with a safe 0.25..1.5 clamp and fallback `CARRY_GRIP_X_FALLBACK = 1.265`. `carryBasis` overrides its stowed `passC1X` with this live tier value (keeping the old clamp line as the fallback for tests) and uses a matching `c1` for `carryInTorso`, so the stowed handle origin sits at the same per-tier grip point as the in-hand joint. In hand, `resolve` keeps the protected `GripC0` rest frame and `step` keeps `carryC1 = joint.C1`, so all eight tiers use the same 0.3833 grip fraction in hand and stowed with no float or sink. The five borrowed meshes (wood/stone starter, copper/iron steel, gold/crystal titanium, obsidian, uranium void) keep the protected `Pickaxe.luau` `GRIP_FROM_CENTRE * size.X` geometry; any tier whose native handle X is not its longest axis is a protected `Pickaxe.luau` / `Tools.luau` geometry question, reported only.

## Files changed (lane only)
- `projects/hidden-gems-beta/src/client/PickaxeCarry.luau` and byte-identical `projects/hidden-gems/Client/PickaxeCarry.luau` (hash `67db11f168ba770b`).
- `projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau` and byte-identical `projects/hidden-gems/Client/PickaxeJuiceClient.luau`.
- Carry hash pins refreshed across pass tests. Pass 102 tests `scripts/test/test_pickaxe_feel_pass102_round01.py` .. `round20.py` and `captures/pickaxe-feel-pass102/gen_tests.py`.

## Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.066s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.070s OK`.
- Focused pickaxe `test_pickaxe*.py`: `Ran 2361 tests in 5.233s FAILED (failures=195, errors=56, skipped=227)`; 2341 baseline tests + 20 pass 102 tests, same total 251 baseline failures and errors, 0 new failure names.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.260s FAILED (failures=20)`; same outside-lane PhysicalMining parity failures.
- Parser test: `Ran 3 tests in 0.002s OK (skipped=3)` (no Luau parser binary).

## Outside-lane faults (reported only)
- Target 1 mouse press repeat and mouse drag cancel: protected `MineLifeClient.luau` (`beginPress(input, false)`, held `startPatternLoop`, touch-only `TOUCH_TAP_SLOP` cancel in `finishPress`). Owner decision; not edited.
- Pattern reset listener in protected `MineLifeClient.luau` stays an owner decision; pass 101 report stands. Respawn path already calls `PickaxeClip.patternReset`.
- Target 4 protected geometry: `Pickaxe.luau` sets `GripC1.X = 0.3833 * Handle.Size.X` after fitting the longest axis to 3.3; if a tier mesh's longest axis is not X, its in-hand grip fraction is owned by protected `Pickaxe.luau` / `Tools.luau`, not the lane. No protected geometry file was edited.
- Pass 98 Part A stands: 37 BETA/map mismatch files, origin commits `cd93ddcee`, `8f0f137a2`, `439ef1ae3`, PickaxeSwing `RENDER_PRIORITY` +16 and old price/glimmer pins. Decision stays with Arslan and Boofy.
- `MineLifeClient` still does not read ride, card open or TalkOpen; `ToolOwn.equip` still drops second fast double tap as equip busy.
- Protected Pickaxe.luau, Tools.luau, PickaxeJuice.luau, MineLifeClient.luau, Save.luau, ride, movement, mine, origin files, Boofy's 13 HUD files and `SAVE-LOCK.md` untouched.


## Close-out (2026-12-19 17:50 CST (Saturday))

Fix commit `61a425065`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

### Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.066s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.070s OK`.
- Focused pickaxe: `Ran 2361 tests in 5.233s FAILED (failures=195, errors=56, skipped=227)`; 2341 baseline tests + 20 pass 102 tests, same total 251 baseline failures and errors, 0 new failure names.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.260s FAILED (failures=20)`; all 20 are outside-lane PhysicalMining parity failures.
- Parser test: `Ran 3 tests in 0.002s OK (skipped=3)` (no Luau parser binary).

### Proof (`captures/pickaxe-feel-pass102/`)
20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. TEST ONLY, 0 Studio Play frames, no save, no publish.

### Studio Play check for pass 102 (owed on TahaLaptop and the owner's phone)
1. Hold mouse on a rock and drag: no drag arc or hit juice; click once gives one clean swing look. Held mouse repeat is a protected MineLifeClient owner item.
2. Two pickaxes in Backpack swapped quickly: only equipped one carries, no second attach or ghost in hand.
3. Swing lands as server changes tool: carry ends clean, no orphan state or live swing.
4. All eight tiers in hand and stowed: head sits on shaft same way, no float or sink.
5. Ready prints: `[Carry] feel pass 102 ready:` and `[Juice] feel pass 102 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.


## Fresh origin merge

- Origin/main `28086325e` (card audit pass 64) merged into pass 102 keeping both sides at `ad1f7aa87`; merged test count `10274` (origin card pass 64 adds 25 tests; pass 102 adds 20). Merged tree: pass 102 `Ran 20 tests in 0.045s OK`; focused pickaxe `Ran 2361 tests in 2.833s FAILED (failures=195, errors=56, skipped=227)` same baseline; pass 95-98 `Ran 80 tests in 0.243s FAILED (failures=20)` same outside-lane failures; ledger clean (`TEST ONLY: 6702 rows`); `QUEUE OK`.


## Final fresh origin merge before push

- Origin/main moved again to `465331df4` (card audit pass 65 and map audit pass 59) and merged keeping both sides at `a2566e284`; final merged test count `10314`. Merged tree: pass 102 `Ran 20 tests in 0.082s OK`; focused pickaxe `Ran 2361 tests in 3.772s FAILED (failures=195, errors=56, skipped=227)` same baseline; pass 95-98 `Ran 80 tests in 0.243s FAILED (failures=20)` same outside-lane failures; ledger clean (`TEST ONLY: 6742 rows`); `QUEUE OK`.
