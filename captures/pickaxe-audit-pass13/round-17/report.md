# Pickaxe audit pass 13 round 17 - PickaxeClient clears equippedChar when the pickaxe leaves the character

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** When the pickaxe was removed from the character, the watcher detached swing and carry but kept equippedChar[tool] pointing at the old character, so a later Unequipped could detach against a stale body.
- **Fix:** The character ChildRemoved watcher now clears equippedChar[child] before it detaches swing and carry.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass13_round17.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass13_round17` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
