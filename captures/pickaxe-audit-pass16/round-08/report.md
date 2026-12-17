# Pickaxe audit pass 16 round 8 - PickaxeCarry, PickaxeSwing and MineLifeClient treat Humanoid.SeatPart as seated even when Sit lags

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Seated checks looked only at Sit and PlatformStand, so a body welded to a SeatPart while Sit was still false kept carrying, started a swing or sent the contact blow.
- **Fix:** Carry targetFor, Swing playR6/faceAim/PreSimulation and MineLifeClient startStrike/swing/contact now also refuse or release when Humanoid.SeatPart is not nil.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass16_round08.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass16_round08` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
