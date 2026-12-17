# Pickaxe audit pass 12 round 14 - PickaxeCarry.step caps the blend step on a long frame

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** A frame with dt at or above BLEND_SECONDS moved the carry weight from 0 to 1 in one step, so a lag spike snapped the pickaxe between carry and grip.
- **Fix:** step now caps the blend step at one third of BLEND_SECONDS, so a long frame still blends over at least three frames while 30 and 60 fps stay about 0.2 s.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass12_round14.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass12_round14` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
