# Pickaxe audit pass 12 round 7 - PickaxeCarry.resolve requires HGGrip Part0 to be Right Arm

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** resolve checked only that HGGrip Part1 was the Handle, so a stray Motor6D with another Part0 received the carry C0.
- **Fix:** resolve now requires joint.Part0 to equal the Right Arm before it accepts the grip joint.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass12_round07.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass12_round07` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
