# Pickaxe audit pass 22 round 14 - PickaxeJuiceClient.slash validates the fallback root look vector

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Fault: PickaxeJuiceClient.slash fell back to root.CFrame.LookVector without validating it, so a NaN, infinite or zero fallback look reached the slash CFrame. Fix: slash validates the fallback look with the same check and falls back to (0, 0, -1). Fix: slash validates the fallback look with the same check and falls back to (0, 0, -1).
- **New vs earlier passes:** Pass 19 round 13 guarded slash shape config; the camera-to-root fallback look vector was unvalidated.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test (plus the focused pickaxe suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass22_round14.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass22_round14` plus the focused pickaxe unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pickaxe suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `03cabf16` - fix, test, ledger row and board heading.
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
