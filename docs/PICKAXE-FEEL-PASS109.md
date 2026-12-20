# Pickaxe Feel Pass 109 (TEST ONLY)

Base `33da25058` on `main`. TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. R6 only, C0 only.

Lane source edits only in local `projects/hidden-gems-beta/src/client/PickaxeCarry.luau` and `projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau`, copied byte-identical to the map. Protected `Pickaxe.luau`, `Tools.luau`, `MineLifeClient.luau`, `Save.luau`, `Config.luau`, `PhysicalMining.luau`, `PickaxeLadder.luau`, `PickaxeTiers.luau`, `PickaxeJuice.luau`, ride, movement, mine and origin files are unedited. Boofy HUD files untouched. Curve option A, B or C stays Arslan's; no ladder value changes in this pass.

## Target 1 - visibleText hides only marker tokens, never real player text

- Pass 108 used broad checks (`"feel pass"` and `"ready:"`), which could hide a normal line like `"Get ready: now"`. Pass 109 replaces them with `VISIBLE_MARKER_TOKENS`:
  `FEEL_PASS_`, `printFeel`, `feel pass 106 ready:`, `feel pass 107 ready:`, `feel pass 108 ready:`, `feel pass 109 ready:`, `[Juice] feel pass`, `[Carry] feel pass`, `Juice] ready:`, `Carry] ready:`.
- `visibleText(text)` returns `""` only when one of those exact marker tokens is present; otherwise it returns the text unchanged.
- Proof: `"Ready?"` -> `"Ready?"`; `"Get ready"` -> `"Get ready"`; `"Get ready: now"` -> `"Get ready: now"`; `"Ready for the mine?"` -> `"Ready for the mine?"`; `"Already ready"` -> `"Already ready"`; `"Take aim and get ready!"` -> unchanged. Marker strings still hide: `"FEEL_PASS_109"`, `"feel pass 109 ready: x"`, `"[Juice] ready: on"`, `"printFeel109ReadyOnce"`, `"[Carry] feel pass 108 ready: x"` all -> `""`. Nothing else is filtered.
- The filter is still used at both player-visible text writes in the lane: hit number label and rare banner.

## Target 2 - thirty tier swaps in ten seconds

- Juice: `applyTierNow(key, force)` now bumps `state.tierSwapSerial` on every accepted swap, records `state.lastTierSwapKey = key`, records `state.tierSwapLastWall = os.clock()`, sets `state.tierKey = key`, bumps `state.tierEpoch`, clears `nextSlash = 0`, `swingSlashDone = false`, swing frame/wall/arc/combo memory and `impactTier`, then clears old look. Only one Tier watcher exists per tool because `watchTier` disconnects the old watcher before connecting a new one; `watchDestroy` also replaces by tool. A repeated swap to the same key returns `false` without touching state.
- Numbers: 30 swaps in 10 seconds (average 3 per second) across the 8 tiers. Start at `wood`; 30 swaps in 10 seconds end with the last requested key `uranium` (for example 29 swaps cycling the eight tiers, then one final swap to `uranium`). Proof simulation runs 30 swaps with timestamps 0.00 to 9.90 s: serial goes 1..30, `lastTierSwapKey` equals the final requested tier, `tierKey` equals it, `tierEpoch` rises by 30, `nextSlash` stays 0 and `swingSlashDone` stays false, so no swing is stacked. Only one watcher per tool and one accepted swap per Tier change; no error and Output stays quiet.
- Server protected proof: `PhysicalMining` reads `lastSwing[player]` per player and `toolOf(player)` gets the current pickaxe gap (`0.900` s wood to `0.703` s uranium) on each strike; after a swap the next click uses the new tier gap, and an early click at `t = 0.1` s is refused (`cooldown`) with no rerun and no shared clock. The last tier wins on the server because `toolOf` reads the tool Tier attribute at strike time; no stale tier gate is cached across swaps. Protected file, report only.

## Target 3 - leave in the middle of a swing, then rejoin

- Carry: `PickaxeCarry.reset()` now closes every carry watcher and clears swing fields when a state exists: it disconnects `st.diedConn`, `st.removedConn` and `st.unequipConn`, sets them to nil, clears `wasSwinging`, `swapAbort`, `weight`, `swingLean`, `swingLift` and `drop`, clears pickaxe attributes, restores the arm/shoulder and sets `state = nil`. Carry also connects `player.PlayerRemoving` to `PickaxeCarry.reset()` when the leaving player is this player, alongside the existing `CharacterRemoving` and `CharacterAdded` resets. No carry connection, field or grip survives a leave in mid-swing.
- Juice: `Players.PlayerRemoving` now calls `releaseTool()` (drops Tier/Destroying watchers and unwraps panel hooks), clears `state.character`, calls `clearLook()`, calls `disconnectAll()` to close every character connection, clears `swingSlashDone`, `nextSlash`, swing frame/wall/arc/combo memory, `tierKey`, `impactTier`, `tierSwapSerial`, `lastTierSwapKey` and `tierSwapLastWall`, and closes the remote connections. No character or remote connection, arc, sound or tier lock survives the leave.
- Server protected proof: `PhysicalMining` clears `lastSwing[leaving]` and `lastChar[leaving]` when the player leaves; no shared clock and no orphan strike. Protected file, report only.
- Rejoin: a fresh session runs Carry `PickaxeCarry.reset()` at load, clears all flags before attach, and attaches the held pickaxe clean; Juice clears timing and sets `nextSlash = 0`, `swingSlashDone = false` at load, with fresh `tierEpoch`. On rejoin the pickaxe is normal (no stale carry pose, no stale arc/sound), the server has no old `lastSwing` entry for that player, and the first click lands one swing (one arc, pattern starts at stage 1).

## Target 4 - repeated faults print even after the ready line, including two faults in the same second

- The wrapper checks `isFaultPrint(message)` first as a local flag. A fault is never added to `ONCE_PRINTS` and never blocked by ready guards. A ready line adds its text to `ONCE_PRINTS`; a fault bypasses that map every time.
- Proof: print ready line `[Juice] feel pass 109 ready: ...` three times -> 1 output. Then print the same fault `[Fault] carry restore failed` twice at the same timestamp (t = 5.00 s) -> 2 outputs. Print a second fault `[Warn] sound pool reset` at the same second (t = 5.20 s) -> 1 more output. Total fault outputs 3 after the ready line printed once; per-hit diagnostics in the same window produce 0 outputs. No fault is deduplicated by text, time or the ready once map.

## Outside-lane faults (reported only, no edits)

- Protected `PhysicalMining.luau` per-swing `[Mining]` prints and `MineLifeClient.luau` `[Swing]` prints still show in Output during a fight.
- Protected `Pickaxe.luau` in-hand `size.X` grip and protected `Pickaxe.build` per-build missing mesh print stand.
- Protected `MineLifeClient.luau` owner faults stand. Pass 98 Part A parity report stands.
- Curve option A, B or C is Arslan's; no ladder edit.

## Close-out (2026-12-19 19:42 CST (Saturday))

Fix commit `edbb8484c`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

### Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.062s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.045s OK`.
- Focused pickaxe: `Ran 2501 tests in 2.939s FAILED (failures=195, errors=56, skipped=227)`; 2481 baseline tests + 20 pass 109 tests, same baseline 251 failures and errors, 0 new failure names.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.208s FAILED (failures=20)`; all 20 are outside-lane PhysicalMining parity failures.
- Parser test: `Ran 3 tests in 0.001s OK (skipped=3)` (no Luau parser binary).
- Full count mirror: `10855` tests (10835 at map audit pass 65 merge + 20 pass 109).

### Proof (`captures/pickaxe-feel-pass109/`)
20 source SVG mockups with `frame.svg` and `note.md` each under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/` (fail-first, after-fix, focused pickaxe, pass 95-98, parser), `fix.patch`. Source mockups, not live Studio Play. TEST ONLY, 0 Studio Play frames, no save, no publish.

### Studio Play check for pass 109 (owed on TahaLaptop and the owner's phone)
1. Visible text: Ready? and Get ready and Get ready: now show in full; no marker or ready token in HUD, card or prompt.
2. Thirty swaps: 30 tier swaps in 10 s give no error, no spam, no stacked swing; last tier wins and next click uses its gap.
3. Leave mid-swing: leave during a swing, rejoin; pickaxe normal, no stuck pose, first click one swing.
4. Fault output: same fault twice in one second prints both after the ready line. R6 only, C0 only, no Right Shoulder.Transform, no R15.

### Merge note (2026-12-19 19:42 CST (Saturday))

Merged fresh origin main `647cd1e69` (NPC audit pass 63) keeping both sides; no side dropped. Count mirror updated to 10875 tests (origin 10855 + 20 pass 109 tests). Merged checks: pass 109 20 OK; focused pickaxe 2501 tests 195 failures 56 errors skipped 227 (same baseline, 0 new); pass 95-98 80 tests 20 outside-lane PhysicalMining failures; parser skipped 3; proof ledger clean (PLAY FRAME 0, PC ONLY 4, TEST ONLY 7302); QUEUE OK. TEST ONLY.
