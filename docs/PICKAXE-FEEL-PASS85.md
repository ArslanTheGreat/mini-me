# Pickaxe Feel Pass 85: panel wrapper safety, number cleanup, spread zones and stat-rule match (TEST ONLY)

Pass 85 changes only `PickaxeJuiceClient.luau` (BETA and map copies), tests, proof and docs. `PickaxeJuice.luau`, `PickaxeCarry.luau`, protected `Pickaxe.luau`, `Tools.luau`, Boofy read-only files, `MineLifeClient.luau`, movement and mine stay untouched. TEST ONLY, 0 Studio Play frames, no save, no publish.

Fix commit: `157a7775b`. Date: 2026-12-19 00:09 CST (Saturday).

## Real faults fixed
1. **Wrapper ran clear before the panel opened and could break Boofy hooks.** `watchPanelOpen` now calls the original first inside `pcall`, clears only after success, passes every argument through, returns every value with `table.unpack(result, 2, result.n)`, and re-raises the original error with no clear.
2. **Repeated wrappers could stack and stay installed while idle.** `panelHookRecords` keeps one wrapper per hook; `watchPanelOpen` skips an already wrapped hook and wraps only while a pickaxe tool is held; `bindTool` calls it and `releaseTool` calls `unwrapPanelOpen()` to restore the original `_G` hook. Idle wrapper guard returns the original directly and clears nothing. No close hook or attribute listener is wrapped.
3. **clearNumberPool could hide a newer same-frame number and only bumped the token after cancel.** Each number is stamped with its serial; `clearNumberPool(beforeSerial)` skips slots with a newer serial, bumps the token before cancelling both tweens, clears label text and parks the host. `clearLook()` still calls it with no argument and clears all.
4. **Six spread offsets could collapse near the screen centre and sit in the bar band or hotbar.** Added `NUMBER_PIXEL_SPREAD` (six screen pixel offsets) before clamping, top clearance 52, centre bar band clearance 26 and hotbar clearance 96 on phone; every number stays inside the 320 px screen and out of the bar band.
5. **Ore hits could show a stale seam `LastHitPoints`.** `onImpact` forces ore hit points to 1. `hitNumberPoints` still matches the real `PhysicalMining` progression for picks 1-8 and hit counts, including a seam that breaks on the hit (points are computed before the needed clamp).
6. New ready print `[Juice] feel pass 85 ready:`.

## Tests (20 new rounds, fail first)
- `scripts/test/test_pickaxe_feel_pass85_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.028s FAILED (failures=13, errors=7)` (all 20 failed or errored). After fix: `Ran 20 tests in 0.030s OK`.
- Focused pickaxe: `Ran 2021 tests in 1.652s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.356s OK`.
- Count mirror 9289 before merge; 9289 final on the merged tree (origin NPC audit pass 49 and pass 49 docs kept both sides).
- Stale pass 84 tests refreshed: `round08`, `round19` and the pass 84 generator.

## Proof (`captures/pickaxe-feel-pass85/`)
24 source SVG mockups (20 rounds plus panel-wrapper, number-keep, phone-zones, stat-rule), `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Phone and Studio Play check for pass 85 (owed on TahaLaptop and the owner's phone)
1. Open and close every HUD panel with the pickaxe in hand: same behavior as before, no error, numbers clear once after open.
2. Equip, unequip, respawn, tier swap and rejoin several times: panel open works once, no stacked wrappers, idle leaves hooks untouched.
3. Rapid hits on seam and ore: numbers stay apart, inside 320 px, clear of centre bar and hotbar; a newer same-frame number survives a panel open.
4. Pick tiers 1-8 and all three swings: number matches stat hit; break hit keeps points; ore shows 1; no stale number after cancel, teleport, unequip or panel close.
5. Output shows `[Juice] feel pass 85 ready:`; R6 only, C0 only, no red errors.
