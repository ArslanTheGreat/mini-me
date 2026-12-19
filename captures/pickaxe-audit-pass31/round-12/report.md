# Pickaxe audit pass 31 round 12 - PickaxeJuice.windowFrames

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PickaxeJuice.windowFrames passed a table or boolean PickaxeClip.FOLLOW_FRAME to tonumber, which errored.
- **Fix:** windowFrames clears PickaxeClip.FOLLOW_FRAME to nil when it is not a number or string before tonumber, so the existing fallback applies.
- **New vs earlier passes:** Pass 20 round 9 guarded nil, NaN, infinite and negative FOLLOW_FRAME after tonumber and pass 30 round 16 guarded trailWindow FPS; the raw FOLLOW_FRAME type was not guarded.
- **Proof method:** the new test was run first on the pre-fix tree and failed (exit 1), then the fix was applied and the same test plus the focused pass 31 tests passed (exit 0). This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass31_round12.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pass 31 tests 20 of 20 pass
- **Map copy:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `efaff930` (round fix commit).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
