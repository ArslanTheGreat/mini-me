# Movement audit pass 1 round 20 - FootDust stops old step sound on body change or loss

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Reference:** `plans/MOVEMENT-CLOSE-READ.md`, `docs/R6-ACCEPTANCE.md` and `docs/MOVE-POSE.md` read as
  repo truth. Sprint lean conflict recorded: handoff second close read says 18-20 degrees; repo truth is
  30-35 degrees (31.6 mean / 32 peak) and is followed here.
- **Fault found:** FootDust.step reset clock, phase and spawnedAt when the humanoid changed but did not stop a still-playing old-body step sound or clear protectUntil, and the missing-character branch also left sound running.
- **Fix:** Both the missing-body branch and the humanoid-change branch now call stopStepSounds(); the humanoid-change branch also clears protectUntil.
- **Proof method:** the new focused test was run on the pre-fix tree and failed, then the fix was applied
  and the same test plus focused movement tests and the locked baseline check passed. This is a code/test
  proof, not Play proof.
- **Test:** `scripts/test/test_movement_pass1_round20.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_movement_pass1_round20` plus focused movement tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
- **PC Play still owed:** real Play frames for movement pass 1 rounds 16 to 20 and the open focus faults
  recorded in the handoff; this cloud chat cannot reach Studio.
