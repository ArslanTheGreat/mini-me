# Pickaxe audit pass 35 round 16 - MineLife.hitCreature raw HG_RootUntil guard

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** MineLife.hitCreature raw HG_RootUntil guard fault on the pickaxe path.
- **Fix:** hitCreature reads rawRootUntil and resets a non-number, non-string HG_RootUntil attribute to 0 before tonumber.
- **New vs earlier passes:** Pass 6 round 12, pass 18 round 14 and pass 23 round 13 guarded the root timer after tonumber; the raw attribute type was not guarded.
- **Proof method:** the new test was run first on the pre-fix tree and failed (exit 1), then the fix was applied and the same test plus the focused pass 35 tests passed (exit 0). This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass35_round16.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pass 35 tests 20 of 20 pass
- **Map copy:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `2900016b` (round fix commit).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
