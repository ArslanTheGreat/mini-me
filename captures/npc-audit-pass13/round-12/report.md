# NPC audit pass 13 round 12 - Guidance.sweepCheck rejects non-Instance seam entries before IsA

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Guidance.sweepCheck note() called m:IsA("Model") on any truthy entry, so a non-Instance seam list entry errored the sweep check.
- **Fix:** Check typeof(m) == "Instance" before seen[m] and IsA.
- **Proof method:** `scripts/test/test_npc_pass13_round12.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `994edb35`
- **Test:** `scripts/test/test_npc_pass13_round12.py`
- **Before fix:** exit 1 (20 of 20 pass 13 tests failed on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
