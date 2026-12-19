# Pickaxe Feel Pass 99 notes (TEST ONLY)

Closed 2026-12-19 17:08 CST (Saturday). Fix commit `d19f96a8b`. TEST ONLY, 0 Studio Play frames, no save, no publish.

Focus: target 1 line 5521 check, target 2 mid-swing unequip, target 3 missing or unknown tier fallback to wood, target 4 rejoin while a swing was in flight. Pass 98 Part A parity report stands and no origin file or map copy outside the lane was touched.

## Target 1
Not a real fault. On base `362f7a349`, `git show HEAD:projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau | sed -n '5521p'` printed `end`; the only `unbound` is line 5753 in the valid `if hitSoundRoot ~= nil then "bound" else "unbound"` expression. BETA and map copies matched byte for byte (`BASE_MAP_MATCH`). `python3 -m unittest scripts.test.test_all_luau_parse -v` ran but skipped with `no Luau parser (luau-analyze or luau-lsp) installed; run bash scripts/setup_tools.sh luau`.

## Fixes in lane
1. Carry mid-swing tool-left and disabled exits call `writeMidSwingReset` once, restore, clear attributes and drop state. Juice `hitSound` requires the tool in hand; delayed layer, tail and break callbacks check the tool parent; release and clearLook still stop pooled sounds and bump epochs.
2. Carry `tierKeyFor` and Juice `tierKeyOf` map missing/non-string and unknown tier keys to wood for a pickaxe Tool; bare hand and non-pickaxe stay nil. Carry `noteTierChange` reports the fallback key once.
3. Carry join/rejoin load calls `PickaxeCarry.reset()` before attach. Juice load calls `releaseTool`, `clearLook`, `disconnectAll`, `clearTouchMemory` and clears arc timing, tier key, tier epoch and impact tier before watching the character.
4. Carry hash pins refreshed to `03be29e8fa93e8dc`.

## Outside-lane findings (reported only)
- Pass 98 Part A stands: 37 BETA/map mismatch files, origin commits `cd93ddcee`, `8f0f137a2`, `439ef1ae3`, PickaxeSwing `RENDER_PRIORITY` +16 and old price/glimmer pins. No origin file edited.
- Broad movement set `test_move*.py` has 80 failures from base pins including PickaxeSwing +16; no movement file touched.
- `MineLifeClient` still does not read ride, card open or TalkOpen; `ToolOwn.equip` still drops second fast double tap as equip busy.
- Protected Pickaxe.luau, Tools.luau, PickaxeJuice.luau, MineLifeClient.luau, Save.luau, ride, movement, mine, origin files, Boofy's 13 HUD files and `SAVE-LOCK.md` untouched.

## Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.052s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.094s OK`.
- Focused pickaxe: `Ran 2301 tests in 3.364s FAILED (failures=196, errors=55, skipped=227)`; same 196 failures and 55 errors as pass 98 baseline, 0 new.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.407s FAILED (failures=20)`; all 20 are pass 95 outside-lane PhysicalMining parity failures.
- Movement broad set: `Ran 1395 tests in 56.536s FAILED (failures=80, skipped=148)` (outside-lane base pins).
- Parser test skipped; no Luau parser binary installed.


## Final origin merge

Merged fresh origin `17fee2765` (map audit pass 57 close record) keeping both sides in `71089b5c8`. Final merged test count mirror is 10129 (origin 10109 + pass 99 20); pass 99 20 tests OK, focused pickaxe 2301 tests 196 failures 55 errors skipped 227; proof ledger and queue checks clean. TEST ONLY, 0 Studio Play frames, no save, no publish.
