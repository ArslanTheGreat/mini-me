# Pickaxe Feel Pass 98 notes (TEST ONLY)

Closed 2026-12-19 16:50 CST (Saturday). Fix commit `ccf43efdb`. TEST ONLY, 0 Studio Play frames, no save, no publish.

Focus: tier swap sound and hit beat in lane, plus origin 3cf6e494d parity report (Part A, reported only).

## Part A report
`docs/PICKAXE-FEEL-PASS98.md` Part A lists every current BETA/map mismatch (37 files), whether it was pre-existing before 1c84d455c (20) or introduced by the 3cf6e494d origin range (17: cd93ddcee, 8f0f137a2, 439ef1ae3), and changed constants before/after including PickaxeSwing.RENDER_PRIORITY +10 to +16, PickaxeLadder and PickaxeTiers glimmer to exp, Config rebalance values, PhysicalMining payload changes, Save EXP migration, WalletLogic and Levels. No origin file or old pin was edited.

## Part B fixes in lane
1. Carry tracks the held tier key. A same-tool tier change calls noteTierChange once: writes HG_PickCarryTier, writes HG_PickSwingReset once, clears old swing lean, lift, drop, return and wake fields. Step checks before pose; same-tool attach also checks.
2. Juice tracks live tierKey, applies tier changes once in applyTierNow (clears old arcs and timing, bumps tierEpoch, clears impact tier), watches the held tool Tier attribute, syncs on swingSlash and onImpact before hit beat, ignores old-tier server hitColour when an exact tier is in hand, and locks hit/layer/tail/break sound to captured tier key and epoch with tier pitch.
3. Higher tier, lower tier, swing on swap frame and two quick swings across swap all keep old arc and old delayed sound out.
4. Pass 97 and earlier lane pins kept green; carry hash pins refreshed to 9173b53b32f6cf67.

## Outside-lane findings (reported only)
- Origin 3cf6e494d left 37 BETA/map mismatches and old test pins red: BETA/map PhysicalMining differ (cd93ddcee and 8f0f137a2), PickaxeSwing RENDER_PRIORITY +16 broke pass75 base +10 pin, PickaxeLadder/PickaxeTiers glimmer to exp broke old price tests. See Part A table.
- `MineLifeClient` still does not read ride, card open or TalkOpen (pass 95 finding).
- `ToolOwn.equip` still drops second fast double tap as equip busy (pass 97 finding).
- Protected Pickaxe.luau, Tools.luau, PickaxeJuice.luau, MineLifeClient.luau, Save.luau, ride, movement, mine, Server/Shared origin files, Boofy's 13 HUD files and SAVE-LOCK.md untouched.

## Checks
- Fail-first: `Ran 20 tests in 0.069s FAILED (failures=20)` on pre-fix lane source.
- After fix: `Ran 20 tests in 0.038s OK`.
- Pass 95/96/97 set: 60 tests, 20 failures, all pass95 parity on outside-lane PhysicalMining.
- Focused pickaxe: `Ran 2281 tests in 2.322s FAILED (failures=196, errors=55, skipped=227)`, same baseline failures as pass 97 with 0 new failures.
- Movement set: `Ran 65 tests in 0.255s FAILED (failures=1, skipped=11)` from origin PickaxeSwing +16 pin.
- Count mirror 10069 after merging fresh origin main (map audit pass 56, NPC audit pass 55, card audit pass 60 kept both sides; origin 10049 + pass 98 20).
