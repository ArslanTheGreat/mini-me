# Pickaxe Feel Pass 78 (TEST ONLY)

Pickaxe feel pass 78, repo side only, on main 7724a3efa (pass 77 landed). Work is only in byte-identical BETA and map copies of
`PickaxeCarry.luau` and `PickaxeJuiceClient.luau`, plus tests, proof frames and docs. `PickaxeJuice.luau`, protected `Pickaxe.luau`,
`Tools.luau`, the 13 Boofy read-only files, movement and the mine stay untouched. R6 only, joint `C0` only, no
`Right Shoulder.Transform`, no R15. TEST ONLY, 0 Studio Play frames, no save, no publish.

Fix commit: `46180166d`. Date: 2026-12-18 22:38 CST (Friday).

## Review of own lane notes (pass 73 through 77)

Read: `docs/PICKAXE-FEEL-PASS75.md`, `PASS76.md`, `PASS77.md`, `docs/PICKAXE-FEEL.md`, every `LOOK-CHECK.md` and `NOTES.md` under
`captures/pickaxe-feel-pass73..77/`, and the pickaxe items in `plans/QUEUE-REPO.md`. Pass 73 and 74 have no separate pass doc; their
values live in `docs/PICKAXE-FEEL.md`.

Concerns left in those notes that are real code faults and fixed here:

1. **Break cues were dead code (ordering slip across passes).** `onImpact` set `state.impactBreaking = breaking == true` for the crack, ring, break dust and break shade, then cleared it to false before calling `slash` and `impactFrameFlash`. Every break boost in `slash` from passes 69 to 73 and the pass 77 `breakImpactFrameHold` therefore never ran. The pass 77 doc says the break flash holds 1.15 longer; in the source it did not. Fixed: a local `breakingHit` raises the flag again around the slash, lowers it after, raises it around the impact frame and lowers it after. The existing pass 57/62/63 flag lines stay where they were.
2. **Second and later rapid clicks lost the swing-start slash.** `state.swingSlashDone` was cleared only when `HG_ComboPhase` left "active". Under click spam the phase can stay active, so `swingSlash()` ran only once. Fixed: a new `HG_SwingFrameNow` watcher clears `swingSlashDone` when the frame is 0 or lower than the last frame. `lastSwingFrame` is reset in `clearLook` and `releaseTool`.
3. **Tool-left-character impact left the hit look running.** When `onImpact` found the tool no longer in the character it set `state.tool = nil` and returned without clearing the slash, bar or flash. Fixed: call `clearLook()` there.
4. **Putting the tool away kept break flags.** `releaseTool` cleared `impactOreHit` but not `impactBreaking` or `impactBreakHit`. Fixed: both cleared before `table.clear(impactTimes)`.
5. **Character removal and player leaving did not clean hit juice.** `watchCharacter` had no `AncestryChanged` path and `PlayerRemoving` closed only remotes. Fixed: removed character releases the tool, clears the look and disconnects; a leaving player releases the tool, clears the character and look, then closes remotes.
6. **Teleport read as a jump and landing.** `motionNow` skipped speed and rise over `TELEPORT_DIST` 60 but kept air, fallSpeed, land, landHold, landBoost and shoulderWake, so a teleport could arrive with an air pose or slam burst. Fixed: the teleport branch clears all of them.
7. **Seated mid-air read as a landing.** Sitting down from freefall left `wasAir` true and `fallSpeed` hot. Fixed: a Seated Humanoid state clears airborne, wasAir and fallSpeed.
8. **Disabled tool kept the carry running (tool activation timing).** A tool set `Enabled = false` while held left `step` driving the shoulder and handle until the parent changed. Fixed: a disabled tool drops the stray right grip, restores, clears attributes, drops the died link and clears state.
9. **Restore paths did not clear cancel fields.** `restore(st)` now clears `wasSwinging`, `shoulderWake` and `returnHold`, so `detach`, `reset` and bad-joint exits all leave clean state.
10. **`reset()` did not clear an unequipped pickaxe in the Backpack.** Fixed: reset also clears `HG_PickCarry` on pickaxe tools in `player.Backpack`.

Concerns that stay open owner calls and are kept out of this pass: shared CC0 tier silhouette, flat Slate contrast on obsidian and uranium,
thin 0.285 stud edge, protected `Pickaxe.luau`, movement, and live Studio Play look on TahaLaptop. Pass 75/76 notes also list a
"13 read-only files" scope line; that is kept. No doc value mismatch between pass 73-77 docs and source was found besides item 1
(break frame hold documented but not reached at run time).

## What changed

### PickaxeCarry.luau (BETA + map, byte-identical)

- New constant `FEEL_PASS_78 = 78`; new print `[Carry] feel pass 78 ready: ...` after pass 77.
- `motionNow`: teleport branch clears `fallSpeed`, `air`, `wasAir`, `land`, `landHold`, `landBoost` (1) and `shoulderWake`; Seated state clears `airborne`, `wasAir` and `fallSpeed` after the rise check.
- `step`: a `tool.Enabled == false` guard after the parent guard runs `dropStrayRightGrip`, `restore`, `clearAttributes`, `dropDiedConn`, `state = nil`.
- `restore(st)`: clears `wasSwinging`, `shoulderWake`, `returnHold` before joint and shoulder restore.
- `reset()`: also clears `HG_PickCarry` on pickaxe tools in the Backpack.

### PickaxeJuiceClient.luau (BETA + map, byte-identical)

- `onImpact`: `breakingHit` re-raises `state.impactBreaking` around the slash and around the impact frame, lowering it after each, so break slash cues and break frame hold run.
- `onImpact`: tool-left branch calls `clearLook()`.
- `watchCharacter`: new `HG_SwingFrameNow` watcher with `lastSwingFrame`; new `AncestryChanged` cleanup for a removed character.
- `clearLook` and `releaseTool`: clear `lastSwingFrame`; `releaseTool` clears `impactBreaking` and `impactBreakHit`.
- `PlayerRemoving`: calls `releaseTool()`, clears `state.character`, calls `clearLook()` before closing remotes.
- New print `[Juice] feel pass 78 ready: ...`.

### Tests (20 new rounds, fail first)

- `scripts/test/test_pickaxe_feel_pass78_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.019s FAILED (failures=14, errors=4)`. After fix: `Ran 20 tests in 0.019s OK`.
- Focused pickaxe: `Ran 1881 tests in 1.019s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.246s OK`.
- Count mirror 8909; proof ledger, queue and heading checks clean.

## Proof (`captures/pickaxe-feel-pass78/`)

24 source SVG mockups with `frame.svg` and `note.md` each (20 rounds plus break-cues-live, swing-frames, teleport-seat, removal-cleanup), `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Play check for pass 78 (owed on TahaLaptop)

1. Break a seam: final breaking hit reads clearly stronger than a plain hit (wider, thicker, brighter arc and longer flash). Plain hits stay calm.
2. Hit ore: bar holds a touch longer than a seam hit and fades fully.
3. Click fast five or six times: each swing shows its swing-start slash; one arc per swing.
4. Teleport or sit in a seat: no carry slam or hop on arrival.
5. Unequip a disabled tool or reset while the pickaxe is in the Backpack: no stale pose on re-equip.
6. Respawn or leave: hit look clears at once.
7. R6 only, C0 only, no red errors; Output shows the pass 78 ready lines.
