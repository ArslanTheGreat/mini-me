# Pickaxe audit pass 15 round 11 - PickaxeSwing.release refuses non-finite live WalkSpeed or JumpPower

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** release re-read live WalkSpeed and JumpPower to keep stance changes, but a NaN or infinite live value poisoned the restored field instead of using the swing-start snapshot.
- **Fix:** release snapshots the start WalkSpeed and JumpPower before re-reading live values and falls back to the finite snapshot when a live field is non-number or non-finite.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass15_round11.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass15_round11` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
