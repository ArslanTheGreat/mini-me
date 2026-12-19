# Pickaxe Feel Pass 97 notes (TEST ONLY)

Closed 2026-12-19 16:36 CST (Saturday). Fix commit `d15e8dc5d`. TEST ONLY, 0 Studio Play frames, no save, no publish.

Focus: how the pickaxe gets into the hand on phone and desktop: auto-equip on join and fresh respawn, phone tool button while riding or card/talk prompt open, backpack pickup after a drop, death that drops tools, and fast double tap on the tool button. Only `PickaxeCarry.luau` and `PickaxeJuiceClient.luau` and their map copies changed in lane.

## Faults fixed in lane
1. Fresh equip could reuse stale swing look or timing from an old life or tool. Carry attach now writes `HG_PickSwingReset` once on every fresh attach (join, respawn, backpack pickup, death respawn, double tap) after stage one and before the new state table.
2. Same-tool double equip did not refresh suspension. Carry attach now reads riding or prompt open on the same-tool early return, sets suspended and writes suspended attrs at once, and starts no swing.
3. Juice bindTool now clears `swingSlashDone` and `lastArcWall` on every fresh bind, so a fresh equip from any path starts with a clean look and arc clock and cannot start itself.
4. Pass 96 attach, suspend and teleport guarantees stay intact; no Juice SetAttribute; carry hash pins refreshed.

## Outside-lane findings (reported, not edited)
- `ToolOwn.equip` uses one `equipBusy` flag and returns "equip busy" for the second call of a fast double tap; the second tap is dropped, not queued. That keeps one equip and is reported, not edited.
- `HudButtons.drawTools` calls `ToolRemotes.Equip:InvokeServer(id)` only; phone tool button never calls PickaxeSwing. Reported read only.
- `MineLifeClient` still does not read ride, card open or TalkOpen (pass 95 finding). It resets the pattern and publishes idle on Tool.Equipped; reported read only.
- Origin merge `3cf6e494d` (BETA v900 sync and mining rebalance) left many old pickaxe pins failing: BETA/map `PhysicalMining.luau` copies differ (origin changed BETA but not map), `PickaxeSwing.RENDER_PRIORITY` moved from +10 to +16 breaking pass75 base movement pin, and `PickaxeLadder` caps break old price tests. Out of lane, reported only. Focused pickaxe on merged tree: 2261 tests, 196 failures and 55 errors, all from these origin pins and parity; pass 97 focused 20 OK.
- `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, `PickaxeSwing.luau`, `MineLifeClient.luau`, `PickaxeClient.luau`, `ToolOwn.luau`, `HudButtons.luau`, server, ride, map, movement, mine, Boofy's 13 read-only files and `SAVE-LOCK.md` were only read.

## Forge pattern kept
One hit per click, statutory pickaxe gate, pick head visual only, bare hand does nothing, no Juice SetAttribute. R6 only, C0 only, no Right Shoulder.Transform, no R15.

## Checks
- Failing first on pre-fix source: `Ran 20 tests in 0.061s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.084s OK`.
- Focused pickaxe on merged tree: `Ran 2261 tests in 3.578s FAILED (failures=196, errors=55, skipped=227)` from origin pin/parity faults outside lane; pass 97 20 OK.
- Movement check set: `Ran 65 tests in 0.395s FAILED (failures=1, skipped=11)` from origin PickaxeSwing priority pin outside lane.
- Count mirror 9969 on final merged tree (origin pass 59 kept both sides; origin 9929 + pass 97 20 + pass 59 20).
