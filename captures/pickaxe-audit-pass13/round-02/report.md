# Pickaxe audit pass 13 round 2 - PickaxeCarry requires the Handle to stay inside its pickaxe Tool

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** targetFor, attach and resolve accepted a Handle child reparented outside the pickaxe Tool, so the carry followed a detached part.
- **Fix:** targetFor, attach and resolve now require handle.Parent == tool before the pickaxe can carry or bind its grip.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass13_round02.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass13_round02` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
