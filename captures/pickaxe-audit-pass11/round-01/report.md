# Pickaxe audit pass 11 round 1 - PickaxeJuice.isRare rejects an infinite grade

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** isRare accepted an infinite Grade as rare because infinity is at or above rareGrade.
- **Fix:** isRare now rejects NaN and both infinities before the rareGrade comparison.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass11_round01.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass11_round01` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
