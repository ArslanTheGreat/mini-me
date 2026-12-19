# Pickaxe audit pass 32 round 8 - PickaxeJuiceClient.slash slashSeconds type

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PickaxeJuiceClient.slash passed a table or boolean CONFIG.slashSeconds to tonumber, which errored.
- **Fix:** slash clears a non-number, non-string CONFIG.slashSeconds to nil before tonumber so the 1.0 fallback applies.
- **New vs earlier passes:** Pass 19 round 13 guarded slash shape config and pass 27 round 12 guarded clearLook; the raw slashSeconds type was not guarded.
- **Proof method:** the new test was run first on the pre-fix tree and failed (exit 1), then the fix was applied and the same test plus the focused pass 32 tests passed (exit 0). This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass32_round08.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pass 32 tests 20 of 20 pass
- **Map copy:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `4cd5d37d` (round fix commit).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
