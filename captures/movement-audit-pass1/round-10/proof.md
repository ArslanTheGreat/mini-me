# Movement audit pass 1 round 10 - Stride and ground-lock phase from upgraded hips

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Reference:** `plans/MOVEMENT-CLOSE-READ.md`, `docs/R6-ACCEPTANCE.md` and `docs/MOVE-POSE.md` read as
  repo truth. Sprint lean conflict recorded: handoff second close read says 18-20 degrees; repo truth is
  30-35 degrees (31.6 mean / 32 peak) and is followed here.
- **Fault found:** MoveClip.STRIDE still held 3.96 walk and 5.02 run from the old hip angles while UPGRADE_CFG uses hip 30 and 44, and there was no stride helper to advance phase at the ground speed.
- **Fix:** Added LEG_LENGTH 2, strideFor(name) using the active hip angle (two steps of 2 * leg * sin hip), phaseStep for ground-locked phase advance, and updated STRIDE to 4.00 walk and 5.56 run.
- **Proof method:** the new focused test was run on the pre-fix tree and failed, then the fix was applied
  and the same test plus focused movement tests and the locked baseline check passed. This is a code/test
  proof, not Play proof.
- **Test:** `scripts/test/test_movement_pass1_round10.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_movement_pass1_round10` plus focused movement tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
- **PC Play still owed:** real Play frames for movement pass 1 rounds 16 to 20 and the open focus faults
  recorded in the handoff; this cloud chat cannot reach Studio.
