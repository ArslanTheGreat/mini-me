# Pickaxe audit pass 12 round 18 - PickaxeCarry clears the carry when the Humanoid dies

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** A dead body kept its slung carry until respawn or unequip, because nothing detached the state on Humanoid.Died.
- **Fix:** attach now connects Humanoid.Died to detach the tool, and detach and reset disconnect and clear that handler.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass12_round18.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass12_round18` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
