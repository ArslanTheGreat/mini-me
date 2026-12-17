# Pickaxe audit pass 11 round 12 - MineLifeClient.drawHealth treats NaN health as full

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** drawHealth accepted a NaN Mine_Health as a number and left the old bar frozen.
- **Fix:** drawHealth now maps a NaN health value to 100 before the clamp and change check.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass11_round12.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass11_round12` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
