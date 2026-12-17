# Pickaxe audit pass 11 round 15 - PickaxeJuiceClient.onImpact rejects a non-finite Impact point

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** onImpact accepted a NaN or infinite Vector3 Impact point and wrote broken pooled effect CFrames.
- **Fix:** onImpact now ignores a Vector3 with a NaN or infinite component before any hit juice runs.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass11_round15.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass11_round15` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
