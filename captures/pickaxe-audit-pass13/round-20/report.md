# Pickaxe audit pass 13 round 20 - PickaxeCarry rebinds the death listener when the Humanoid changes

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** attach connected Died only to the Humanoid present at attach, and step never rechecked it, so a Humanoid added later or replaced left the carry without a death cleanup connection.
- **Fix:** step now calls rebindDied(st), which disconnects the old Died connection and connects the current Humanoid whenever st.hum changes.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass13_round20.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass13_round20` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
