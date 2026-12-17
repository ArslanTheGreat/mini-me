# Pickaxe audit pass 15 round 1 - PickaxeCarry.carryHandleCFrame keeps the sling offset inside a shoulder envelope

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** carryHandleCFrame accepted any offset whose magnitude was 3 or less, so a far-side, behind or buried offset could clip the camera and the shoulder.
- **Fix:** carryHandleCFrame now checks per-axis bounds after safeOffset and falls back to the designed (0.35, 0.75, 0.65) shoulder offset when an axis leaves the envelope.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass15_round01.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass15_round01` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
