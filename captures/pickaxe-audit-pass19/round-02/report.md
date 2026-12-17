# Pickaxe audit pass 19 round 2 - PickaxeCarry finds the HGGrip joint on Right Arm as well as Handle

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PickaxeCarry.resolve and attach looked for HGGrip only under the Handle, but Pickaxe.grip parents HGGrip to Right Arm, so the shoulder carry and death listener never attached in Play.
- **Fix:** resolve now looks on the Handle or Right Arm, and attach falls back to the Right Arm HGGrip and requires joint.Part1 == handle.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass19_round02.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass19_round02` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
