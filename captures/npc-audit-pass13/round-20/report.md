# NPC audit pass 13 round 20 - DeepWell.push calls onReady only when it is a function

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.push called DeepWell.onReady without a function check, so a non-function onReady value errored the dust push.
- **Fix:** Call DeepWell.onReady only when type(DeepWell.onReady) == "function".
- **Proof method:** `scripts/test/test_npc_pass13_round20.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `994edb35`
- **Test:** `scripts/test/test_npc_pass13_round20.py`
- **Before fix:** exit 1 (20 of 20 pass 13 tests failed on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
