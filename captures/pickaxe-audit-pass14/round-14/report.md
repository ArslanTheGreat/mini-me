# Pickaxe audit pass 14 round 14 - PickaxeSwing.playR6 retries a failed render bind

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** playR6 called BindToRenderStep directly and set writerBound first, so a bind error escaped the click and left the writer marked bound forever.
- **Fix:** playR6 now wraps BindToRenderStep in pcall and resets writerBound to false when the bind fails.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass14_round14.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass14_round14` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
