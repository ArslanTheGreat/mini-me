# Pickaxe audit pass 13 round 10 - PickaxeClient.pickaxeIn requires a BasePart Handle

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** pickaxeIn accepted any Tool with ToolId pickaxe, even a handle-less tool, so PickaxeClient treated an unusable pickaxe as in hand and kept the no-pickaxe notice hidden.
- **Fix:** pickaxeIn now requires a BasePart Handle child before it returns the pickaxe Tool.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass13_round10.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass13_round10` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
