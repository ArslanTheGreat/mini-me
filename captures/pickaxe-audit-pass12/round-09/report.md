# Pickaxe audit pass 12 round 9 - PickaxeCarry.step guards non-finite arm and torso CFrames

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** A NaN or infinite Right Arm or Torso CFrame produced a NaN carry C0 and wrote it to the grip joint every frame.
- **Fix:** step now checks both body CFrames are finite before it builds the carry C0 and falls back to the rest grip with clear attributes if not.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass12_round09.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass12_round09` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
