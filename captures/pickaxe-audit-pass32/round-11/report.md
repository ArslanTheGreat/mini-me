# Pickaxe audit pass 32 round 11 - PickaxeJuiceClient.impactFrameFlash max rate type

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PickaxeJuiceClient.impactFrameFlash passed a table or boolean CONFIG.impactFrameMaxPerSecond to tonumber, which errored.
- **Fix:** impactFrameFlash clears a non-number, non-string CONFIG.impactFrameMaxPerSecond to nil before tonumber so the 3 fallback applies.
- **New vs earlier passes:** Pass 19 round 10 guarded a corrupted rate after tonumber; the raw type was not guarded.
- **Proof method:** the new test was run first on the pre-fix tree and failed (exit 1), then the fix was applied and the same test plus the focused pass 32 tests passed (exit 0). This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass32_round11.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pass 32 tests 20 of 20 pass
- **Map copy:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `4cd5d37d` (round fix commit).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
