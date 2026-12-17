# Pickaxe audit pass 12 round 1 - PickaxeCarry.isSwinging rejects a non-finite or invalid swing frame

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** isSwinging treated any non-nil HG_SwingFrameNow value as a live swing, so a boolean, text, negative, NaN or infinite value locked the pickaxe in the swing grip for ever.
- **Fix:** isSwinging now accepts only a finite non-negative number frame and otherwise falls through to the combo phase check.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass12_round01.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass12_round01` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
