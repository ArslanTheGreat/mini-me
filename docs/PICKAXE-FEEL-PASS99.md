# Pickaxe Feel Pass 99 (TEST ONLY)

Target 1 line check, mid-swing unequip, missing or unknown tier fallback and rejoin load cleanup.
TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. R6 only, C0 only, no `Right Shoulder.Transform`.

## Part A parity report
Pass 98 Part A in `docs/PICKAXE-FEEL-PASS98.md` stands. No origin file was edited and no map copy was synced outside the pass 99 lane files below.

## Target 1: `PickaxeJuiceClient.luau` line 5521
Not a real fault. On base `362f7a349`, `git show HEAD:projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau | sed -n '5521p'` printed `end` (inside `watchCharacter`). The only `unbound` in the file is on line 5753 inside the valid Luau if-expression `if hitSoundRoot ~= nil then "bound" else "unbound"` in the pass 92 ready print. BETA and map copies were byte-identical (`cmp -s`, `BASE_MAP_MATCH`). The parser check `python3 -m unittest scripts.test.test_all_luau_parse -v` ran but skipped with `no Luau parser (luau-analyze or luau-lsp) installed; run bash scripts/setup_tools.sh luau`. Pass 99 round 01 guards that no `else "unbound" end` statement exists and keeps the valid expression.

## Target 2: tool unequipped mid swing
- `PickaxeCarry.luau`: the step tool-left and disabled-tool exits compute the mid-swing flag, restore the joint, call `writeMidSwingReset(character, wasSwing)` once to set `HG_PickSwingReset`, clear attributes and drop carry state. `detach` keeps its one reset on mid-swing unequip.
- `PickaxeJuiceClient.luau`: `hitSound` refuses to start when the pickaxe is not in hand; delayed layer, tail and break callbacks also verify `state.tool.Parent` is still the character before playing. `releaseTool`/`clearLook` still stop pooled sounds and bump `soundEpoch` and `tierEpoch`. No arc or delayed sound survives once the tool is gone.

## Target 3: missing or unknown tier on a bad or older save
- `PickaxeCarry.luau`: `tierKeyFor` maps a missing or non-string `Tier` and any unknown string key to `"wood"` for a parented pickaxe Tool. `noteTierChange` compares the held tier key first, so the fallback key reports once and does not reset or report every frame.
- `PickaxeJuiceClient.luau`: `tierKeyOf` maps missing/non-string and unknown keys to `"wood"`; non-pickaxe tools and a bare hand stay `nil`, so `profileNow` and `pickNow` safely use the wood profile with no error.

## Target 4: rejoin while a swing was in flight
- `PickaxeCarry.luau`: a join/rejoin load calls `PickaxeCarry.reset()` before attach, clearing leftover carry lean, carry flags and swing state, then writes one reset.
- `PickaxeJuiceClient.luau`: the load path runs `releaseTool()`, `clearLook()`, `disconnectAll()` and `clearTouchMemory()`, then clears swing timing, arc clock, tier key, tier epoch and impact tier before `watchCharacter`. Pooled sounds stop and delayed callbacks are invalidated. `CharacterAdded` still releases, clears and guards the 0.6 s watch.

## Files changed (lane only)
- `projects/hidden-gems-beta/src/client/PickaxeCarry.luau` and byte-identical `projects/hidden-gems/Client/PickaxeCarry.luau` (hash `03be29e8fa93e8dc`).
- `projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau` and byte-identical `projects/hidden-gems/Client/PickaxeJuiceClient.luau`.
- Carry hash pins refreshed in pass 85 to 91 tests. Pass 99 tests `scripts/test/test_pickaxe_feel_pass99_round01.py` .. `round20.py` and `captures/pickaxe-feel-pass99/gen_tests.py`.

## Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.052s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.094s OK`.
- Focused pickaxe `test_pickaxe*.py`: `Ran 2301 tests in 3.364s FAILED (failures=196, errors=55, skipped=227)`; same 196 failures and 55 errors as pass 98 baseline, 0 new failures.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.407s FAILED (failures=20)`; all 20 are the pass 95 outside-lane PhysicalMining parity failures.
- Movement broad set `test_move*.py`: `Ran 1395 tests in 56.536s FAILED (failures=80, skipped=148)` (outside-lane PickaxeSwing RENDER_PRIORITY +16 pin and related base pins; no movement files touched).
- Parser test skipped (no Luau parser binary installed).

## Outside-lane faults (reported only)
- Pass 98 Part A parity report stands: 37 BETA/map mismatch files, including PhysicalMining, PickaxeSwing `RENDER_PRIORITY` +16 and old price/glimmer pins. No origin file edited.
- `MineLifeClient` still does not read ride, card open or TalkOpen (pass 95 finding).
- `ToolOwn.equip` still drops second fast double tap as equip busy (pass 97 finding).
- Protected Pickaxe.luau, Tools.luau, PickaxeJuice.luau, MineLifeClient.luau, Save.luau, ride, movement, mine, origin files, Boofy's 13 HUD files and `SAVE-LOCK.md` untouched.


## Close-out (2026-12-19 17:08 CST (Saturday))

Fix commit `d19f96a8b`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

### Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.052s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.094s OK`.
- Focused pickaxe: `Ran 2301 tests in 3.364s FAILED (failures=196, errors=55, skipped=227)`; same 196 failures and 55 errors as pass 98 baseline, 0 new failures.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.407s FAILED (failures=20)`; all 20 are pass 95 outside-lane PhysicalMining parity failures.
- Movement broad set: `Ran 1395 tests in 56.536s FAILED (failures=80, skipped=148)` (outside-lane base pins).
- Parser test skipped: no Luau parser binary installed.

### Proof (`captures/pickaxe-feel-pass99/`)
20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. TEST ONLY, 0 Studio Play frames, no save, no publish.

### Studio Play check for pass 99 (owed on TahaLaptop and the owner's phone)
1. Unequip pickaxe mid-swing: no arc hangs, no lean stays, no delayed sound plays after the tool is gone.
2. Bad or older save with missing or unknown Tier: pickaxe uses wood look and sound with no error; carry reports wood once.
3. Rejoin with a swing in flight: no leftover arc, no leftover lean, no delayed sound from the old session.
4. Ready prints: `[Carry] feel pass 99 ready:` and `[Juice] feel pass 99 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.


## Final origin merge

Merged fresh origin `17fee2765` (map audit pass 57 close record) keeping both sides in `71089b5c8`. Final merged test count mirror is 10129 (origin 10109 + pass 99 20); pass 99 20 tests OK, focused pickaxe 2301 tests 196 failures 55 errors skipped 227; proof ledger and queue checks clean. TEST ONLY, 0 Studio Play frames, no save, no publish.
