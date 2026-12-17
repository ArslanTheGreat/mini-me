# Pickaxe audit pass 16 round 9 - PickaxeCarry.carryHandleCFrame shifts the sling clear of a hat or hair accessory

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** The carry offset always used the bare-head sling offset, so a hat or hair accessory on the head could intersect the pickaxe head and lens side of the sling.
- **Fix:** carryHandleCFrame now detects a Hat or Hair Accessory on the live character and shifts the sling 0.05 up and 0.12 back inside the shoulder envelope.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass16_round09.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass16_round09` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
