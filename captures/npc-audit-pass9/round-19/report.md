# NPC audit pass 9 round 19 - DeepWell.spawnGirls clears stale girl references

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.spawnGirls replaced the DeepWellGirls folder but did not clear DeepWell.girls first, so a girl that failed to build on respawn left a destroyed model in the lookup table.
- **Fix:** reset DeepWell.girls = {} before destroying the old folder and rebuilding the girls.
- **Proof method:** `scripts/test/test_npc_pass9_round19.py` failed on the pre-fix tree and passed after the fix. DeepWell copies are byte-identical; Guidance edits keep the existing map-specific branches. This is code/test proof, not Play proof.
- **Fix commit:** `2b79117e`
- **Test:** `scripts/test/test_npc_pass9_round19.py`
