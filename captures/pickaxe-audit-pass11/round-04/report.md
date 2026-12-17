# Pickaxe audit pass 11 round 4 - PickaxeClip.patternStep rejects infinite dt

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** patternStep accepted an infinite dt and finished the swing or tripped the pause reset immediately.
- **Fix:** patternStep now sets an infinite dt to zero beside its NaN and negative dt guard.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass11_round04.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass11_round04` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
