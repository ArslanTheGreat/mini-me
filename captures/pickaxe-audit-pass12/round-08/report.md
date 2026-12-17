# Pickaxe audit pass 12 round 8 - PickaxeCarry rejects a non-finite GripC0 attribute

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** attach and resolve accepted any CFrame GripC0 value, including NaN or infinite components, so the rest grip poisoned the Lerp and joint C0.
- **Fix:** a finiteCFrame helper now checks all CFrame components, and attach and resolve accept GripC0 only when it is finite.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass12_round08.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass12_round08` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
