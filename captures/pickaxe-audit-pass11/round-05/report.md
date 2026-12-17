# Pickaxe audit pass 11 round 5 - Pickaxe.fit rejects non-finite handle size

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** fit accepted a NaN or infinite Handle size because the zero-size guard only checked longest <= 0.
- **Fix:** fit now returns nil for a NaN or infinite longest side before it computes a scale or writes attributes.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass11_round05.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass11_round05` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
