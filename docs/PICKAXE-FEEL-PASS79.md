# Pickaxe Feel Pass 79 (TEST ONLY)

Pickaxe feel pass 79, repo side only, on main f908df5c3 (pass 78 landed). Work is only in byte-identical BETA and map copies of
`PickaxeCarry.luau` and `PickaxeJuiceClient.luau`, plus tests, proof frames and docs. `PickaxeJuice.luau`, protected `Pickaxe.luau`,
`Tools.luau`, the 13 Boofy read-only files, movement and the mine stay untouched. R6 only, joint `C0` only, no
`Right Shoulder.Transform`, no R15. TEST ONLY, 0 Studio Play frames, no save, no publish.

Fix commit: `578b36def`. Date: 2026-12-18 22:50 CST (Friday).

## Focus: switching between tools and tiers

Earlier feel passes did not cover switching between pickaxes and tiers. This pass covers: tier swap while carried, mid-swing and
mid-air; equipping a higher or lower tier from the Backpack; a tool removed or destroyed by the server while carried; a second
non-pickaxe tool mid-swing or mid-windup; quick equip-unequip-equip within a couple of frames.

## Real faults fixed

### PickaxeCarry.luau

1. **Tier swap left the old tool's stray right grip.** `attach` switched state with plain `detach`; a late engine `RightGrip` weld on the old arm or handle could stay with the back tool. The switch branch now calls `dropStrayRightGrip(state.arm, state.handle, state.tool)` before `PickaxeCarry.detach`.
2. **Quick re-equip could keep a stale grip on the new tool.** Before the new state starts, `attach` now calls `dropStrayRightGrip(arm, handle, tool)`.
3. **Swapped-out tier in the Backpack kept `HG_PickCarry`.** `attach` now clears `HG_PickCarry` on Backpack pickaxe tools before the new state starts.
4. **Late old-tool unequip wiped the active tool and character flags.** In the `detach` mismatch branch, when the character is the active character, only the old tool is cleared (`clearAttributes(nil, tool)`), and the child loop skips `st.tool`. Before, the old unequip could clear `HG_PickCarry` on the active new pickaxe and the character.
5. **Detach, reset and removal did not drop stray grips.** `detach` now drops the stray right grip before the cancel clear and `restore`; `reset` drops it before `restore`; the `step` parent guard drops it before `restore` when a tool is removed or destroyed while carried.
6. New `FEEL_PASS_79 = 79` constant and `[Carry] feel pass 79 ready: ...` print after pass 78.

### PickaxeJuiceClient.luau

7. **A tier bind kept break flags and the old swing look.** `bindTool` now clears `impactBreaking` and `impactBreakHit` beside the ore flag, and when binding a different pickaxe tool calls `clearLook()` before `state.tool = tool`. Before, a direct bind during a swap left old arc, bar and flash running.
8. **`clearLook` did not cancel the hit frame tween.** A swap or reset cleared the bar tween but a running frame flash tween could outlive the look. `clearLook` now cancels `frameTween` before `barTween`.
9. **A second non-pickaxe tool mid-swing could leave stale pickaxe juice.** In `ChildAdded`, when a non-pickaxe tool arrives and the bound pickaxe is no longer in the character, it now releases the hit look and prints put away. Before, the handler returned early and waited for a late `ChildRemoved`.
10. **Late pickaxe removal after a tool swap did not release.** `ChildRemoved` now releases when `child == state.tool` or the bound pickaxe is no longer in the character.
11. **A pickaxe destroyed by the server while carried did not release hit juice.** Added `watchDestroy(tool)` with a weak map of `Destroying` connections: one connection per tool (an old one is disconnected on re-equip), and it releases the tool and prints `pickaxe destroyed: hit juice cleared` only when `state.tool == tool`.
12. **Initial character loop bound every tool and never released a swapped one.** It now binds only pickaxe tools, releases a different bound tool, and watches destroy.
13. New `[Juice] feel pass 79 ready: ...` print after pass 78.

## What stays out (open owner calls)

Shared CC0 tier silhouette, flat Slate contrast on obsidian and uranium, thin 0.285 stud edge, protected `Pickaxe.luau` and movement.
Pass 78 and earlier values stay unchanged: carry and juice ready lines, break flag ordering, cancel flags and restore fields, and
`PickaxeJuice.luau` (untouched, sha256 `3a55f902fdc2262a`, 39766 B).

## Tests (20 new rounds, fail first)

- `scripts/test/test_pickaxe_feel_pass79_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.044s FAILED (failures=18, errors=1)`. After fix: `Ran 20 tests in 0.021s OK`.
- Focused pickaxe: `Ran 1901 tests in 2.766s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.522s OK`.
- Count mirror 8929; proof ledger, queue and heading checks clean.

## Proof (`captures/pickaxe-feel-pass79/`)

24 source SVG mockups with `frame.svg` and `note.md` each (20 rounds plus swap-tiers, quick-swap, non-pickaxe-cancel, destroy-cleanup), `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Play check for pass 79 (owed on TahaLaptop)

1. Swap one pickaxe tier for another while carried: new pickaxe takes the shoulder carry with a clean blend; the old pickaxe in the Backpack has no leftover weld or flags when re-equipped.
2. Swap tiers mid-swing and mid-air: no old arc or flash sticks to the new pickaxe; carry starts clean; air pose holds if airborne.
3. Equip a higher or lower tier from the Backpack: carry restarts clean; the old tool goes back with no stray grip or `HG_PickCarry`.
4. Tool removed or destroyed by the server while carried: no red Output, no stuck pose, no stuck bar or flash.
5. Equip a second non-pickaxe tool mid-swing or mid-windup: cancel reads like pass 76/77; no slash, bar or flash sticks.
6. Quick equip-unequip-equip within a couple of frames: no double grip, no duplicate connections, no stuck carry weight.
7. R6 only, C0 only, no red errors; Output shows `[Carry] feel pass 79 ready:` and `[Juice] feel pass 79 ready:`.

## Merge note

Merged origin/main `4ac420981` keeping both sides (union markdown, their README and progress feed). Final merged tree count: 8969.
