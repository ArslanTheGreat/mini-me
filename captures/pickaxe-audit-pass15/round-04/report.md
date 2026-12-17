# Pickaxe audit pass 15 round 4 - PickaxeCarry.step clears the carrying flag on invalid arm, torso or C1 CFrames

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** The invalid arm/torso CFrame and joint C1 CFrame branches restored grip and attributes but left st.carrying true from the earlier blend step.
- **Fix:** Both fallback branches now set st.carrying = false before restoring the rest C0 and returning.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass15_round04.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass15_round04` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
