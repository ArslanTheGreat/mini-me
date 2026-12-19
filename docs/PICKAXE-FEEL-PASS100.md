# Pickaxe Feel Pass 100 (TEST ONLY) - milestone

Four targets on the hundredth pickaxe feel pass. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. R6 only, C0 only, no `Right Shoulder.Transform`. Pass 98 Part A parity report stands; no origin file edited and no map copy synced outside the lane.

## Target 1: next swing starts down after tier swap and rejoin
- Lane side: Carry keeps writing `HG_PickSwingReset` once on tier change and reset, and attach writes it once on every fresh equip. Rejoin load clears carry state and writes the reset.
- Outside-lane fault (reported only): the three-swing pattern `down, left, right` lives in protected `MineLifeClient.luau` as local `pattern` (`PickaxeClip.patternReset` / `patternTap`). It resets on Tool.Equipped, Tool.Unequipped, CharacterAdded, death and a 1.0 s pause, but it has no listener for `HG_PickSwingReset`; an in-place tier swap that does not re-equip the Tool leaves `pattern.nextStage` at left or right. `PickaxeCarry.luau` and `PickaxeJuiceClient.luau` cannot change that private pattern without editing `MineLifeClient.luau`, which is protected. A fix needs a `MineLifeClient` listener on `HG_PickSwingReset` calling `PickaxeClip.patternReset(pattern)` and `publishPattern(0, "idle", false)`.

## Target 2: tier swap during the third beat (right)
- `PickaxeCarry.luau`: new `thirdBeatActive(character)` checks `HG_ComboStage` or `HG_SwingStage` equals 3 while `HG_ComboPhase` is active or a swing frame is live. `noteTierChange` sets `st.swapAbort` and `restore(st)` on a third-beat swap. `step` keeps `swapAbort` until the old beat ends, then clears it; while set, it forces the rest target, stage one and `swingingNow = false`, so no stage 3 lean, drop, lift or stale head pose stays. `noteTierChange` also clears every blended head, lift, side, dip and bend field.
- `PickaxeJuiceClient.luau`: `applyTierNow` already clears the arc clock, swing timing, impact tier, sound epoch and look; pass 100 keeps that path and head point sync. No arc or delayed old-tier sound survives the swap.

## Target 3: drop and pick up the pickaxe inside the same swing
- `PickaxeCarry.luau`: `attach` now connects `character.ChildRemoved` (`st.removedConn`) and `tool.Unequipped` (`st.unequipConn`). A drop names the current state and calls `PickaxeCarry.detach` at once, before the next render step, so a pickup inside the same swing cannot find an old live state. Both connections close in `dropDiedConn`, `detach` and `reset`.
- A fresh pickup still runs `detach` on any old state, clears old flags and grips, writes one `HG_PickSwingReset` and starts one fresh carry state. No second carry state or ghost swing lives in lane. Any duplicate Tool created by server `ToolOwn` stays outside lane and is reported only.

## Target 4: pick head position on rapid higher and back swaps inside one second, twice
- `PickaxeCarry.luau`: `noteTierChange` calls `resolve(st)` immediately after the new tier key, so the grip joint, handle, shoulder and `restC0` refresh from the current `GripC0` and handle fit on every swap, not from a cached old spot. It also zeroes every blended pose field (`poseLift`, `poseBack`, `poseSide`, `poseDip`, `posePull`, `poseHeadLift`, `poseHeadBack`, `poseBend`) so the head does not lag or snap back to the old tier spot.
- `PickaxeJuiceClient.luau`: `pickaxeHeadPoint` calls `syncTierNow()` before reading the character or handle, so arc start and hit head point use the held tier at once on each swap.

## Files changed (lane only)
- `projects/hidden-gems-beta/src/client/PickaxeCarry.luau` and byte-identical `projects/hidden-gems/Client/PickaxeCarry.luau` (hash `f82d25204d05df23`).
- `projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau` and byte-identical `projects/hidden-gems/Client/PickaxeJuiceClient.luau`.
- Carry hash pins refreshed in pass 85 to 91 and pass 99 round 20. Pass 100 tests `scripts/test/test_pickaxe_feel_pass100_round01.py` .. `round20.py` and `captures/pickaxe-feel-pass100/gen_tests.py`.

## Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.063s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.059s OK`.
- Focused pickaxe `test_pickaxe*.py`: `Ran 2321 tests in 5.367s FAILED (failures=195, errors=56, skipped=227)`; same total 251 baseline failures and errors as pass 99, 0 new failure names.

## Outside-lane faults (reported only)
- Target 1: `MineLifeClient.luau` owns the three-stage pattern and does not listen to `HG_PickSwingReset`; an in-place tier swap can leave the next click on left or right. Protected file, not edited.
- Target 3: server `ToolOwn.luau` owns duplicate tool retirement; any duplicate Tool copy in hand is outside lane, not edited.
- Pass 98 Part A stands: 37 BETA/map mismatch files, origin commits `cd93ddcee`, `8f0f137a2`, `439ef1ae3`, PickaxeSwing `RENDER_PRIORITY` +16 and old price/glimmer pins. Decision stays with Arslan and Boofy.
- `MineLifeClient` still does not read ride, card open or TalkOpen; `ToolOwn.equip` still drops second fast double tap as equip busy.
- Protected Pickaxe.luau, Tools.luau, PickaxeJuice.luau, MineLifeClient.luau, Save.luau, ride, movement, mine, origin files, Boofy's 13 HUD files and `SAVE-LOCK.md` untouched.

## Close-out (2026-12-19 17:20 CST (Saturday))

Fix commit `d01c23a00`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

### Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.063s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.059s OK`.
- Focused pickaxe: `Ran 2321 tests in 5.367s FAILED (failures=195, errors=56, skipped=227)`; same total 251 baseline failures and errors as pass 99, 0 new failure names.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.315s FAILED (failures=20)`; all 20 are pass 95 outside-lane PhysicalMining parity failures.
- Parser test: `Ran 3 tests in 0.002s OK (skipped=3)` (no Luau parser binary).

### Proof (`captures/pickaxe-feel-pass100/`)
20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. TEST ONLY, 0 Studio Play frames, no save, no publish.

### Studio Play check for pass 100 (owed on TahaLaptop and the owner's phone)
1. Third-beat tier swap: clean abort or finish, no stuck lean, leftover arc or stale head.
2. Drop and pickup in one swing: one tool, one carry state, no ghost swing.
3. Higher and back tier swap inside one second, twice: head follows the held tier with no lag or snap.
4. Tier swap and rejoin: next swing starts down (target 1 needs protected `MineLifeClient` fix to fully pass).
5. Ready prints: `[Carry] feel pass 100 ready:` and `[Juice] feel pass 100 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.

### Fresh origin merge
- Origin/main `c79fee319` (card audit pass 59 and 62) merged into pass 100 keeping both sides at `53b0923a8`; final merged test count `10169`.
- Merged tree: pass 100 rounds `Ran 20 tests in 0.083s OK`; focused pickaxe `Ran 2321 tests in 4.468s FAILED (failures=196, errors=56, skipped=227)` (1 new failure was an old board heading style pin, fixed by using the expected semicolon heading; all other failures match baseline).
- Proof ledger `TEST ONLY: 6602 rows`; `QUEUE OK`; merged count mirror 10169.

## Pass 100 summary

Passes 75 to 99 fixed the feel and look of the carried and swinging pickaxe in lane:
- Pass 75-78: one head-up over-shoulder carry blend across idle, walk, run, jump and land; guarded blend at extremes; tighter swing arcs, impact holds, equip cycle, cancels, teleport and removal cleanup.
- Pass 79-84: clean tool and tier swaps; exact tier keys for all eight tiers; swing timing and one arc per swing; phone touch drag, layout and shared phone flag; accurate hit numbers, spread, cleanup and stronger hit feedback.
- Pass 85-91: safe panel wrappers, phone screen bounds, HG_Juice layers and pool lifetime, one click one hit look, seam stage cues and two-face state, slot recycling, stage family separation and clean-up.
- Pass 92-96: pooled hit sounds with epoch guards, suspended carry on seat, ride, climb and swim, HG_Ride bridge, mid-swing prompt and swap interruptions, respawn, rejoin and teleport survival.
- Pass 97-99: clean equip entry, tier swap sound and hit beat use the held tier, mid-swing unequip cleanup, wood fallback for bad or older saves, and rejoin load cleanup.

Still open for the owner:
- Real Studio Play check on TahaLaptop and the owner's phone for the carry, swing, swap, drop, rejoin and phone items in the pass docs; all 75-100 proofs are source-only TEST ONLY frames.
- Target 1 pattern reset needs the protected `MineLifeClient.luau` listener on `HG_PickSwingReset`; target 3 duplicate Tool retirement stays with server `ToolOwn.luau`.
- Pass 98 Part A parity sync of 37 BETA/map files and old test pins is an Arslan and Boofy decision.
- Content calls still open: shared CC0 tier silhouette, flat Slate contrast and thin 0.285 stud edge; ad spend and publish stay off until playthrough sign-off.
