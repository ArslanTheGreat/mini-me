# Pickaxe audit pass 12 round 10 - PickaxeCarry.step guards a non-finite joint C1

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** A NaN or infinite HGGrip C1 propagated into the carry C0 and broke the slung pickaxe CFrame.
- **Fix:** step now checks joint.C1 is finite before it builds the carry C0 and falls back to the rest grip with clear attributes if not.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass12_round10.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass12_round10` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
