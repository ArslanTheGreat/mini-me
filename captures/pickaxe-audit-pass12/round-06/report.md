# Pickaxe audit pass 12 round 6 - PickaxeCarry.resolve requires Right Arm and Torso BaseParts

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** resolve accepted any child named Right Arm or Torso, so a folder or model there let step read a missing CFrame and break the carry render loop.
- **Fix:** resolve now rejects Right Arm or Torso unless both are BaseParts with finite CFrame access.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass12_round06.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass12_round06` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
