# Pickaxe audit pass 12 round 13 - PickaxeCarry.step handles an invalid BLEND_SECONDS

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** step divided by PickaxeCarry.BLEND_SECONDS directly, so a zero, negative, NaN or infinite blend time produced a broken rate and weight.
- **Fix:** step now reads the blend time, falls back to 0.2 s when it is invalid, and divides by the safe value.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass12_round13.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass12_round13` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
