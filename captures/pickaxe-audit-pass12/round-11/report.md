# Pickaxe audit pass 12 round 11 - PickaxeCarry.resolve rejects a non-finite rest fallback

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** When GripC0 was missing or invalid, resolve copied joint.C0 without a finite check and kept it as restC0 even when it had NaN or infinite components.
- **Fix:** resolve now accepts the joint.C0 fallback only when finite, clears restC0 otherwise, and returns nil when no finite rest exists.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass12_round11.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass12_round11` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
