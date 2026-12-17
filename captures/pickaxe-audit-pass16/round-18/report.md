# Pickaxe audit pass 16 round 18 - MineLifeClient contact blow wraps FireServer in pcall

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** The contact callback called ev:FireServer(aim) unprotected, so a destroyed or failing Swing remote threw out of the impact callback instead of logging and ending cleanly.
- **Fix:** The contact blow now calls ev:FireServer(aim) inside pcall and prints the error when the send fails, still after sent = true for one hit per click.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass16_round18.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass16_round18` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
