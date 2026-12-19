# NPC audit pass 12 round 20 - DeepWell.spawnGirls skips a girl with no spot offset

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.spawnGirls added spots[girl.id] to the portal position without checking it, so a girl with no offset errored on nil arithmetic.
- **Fix:** read offset first and continue when it is missing before building the model.
- **Proof method:** `scripts/test/test_npc_pass12_round20.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `4d731a37`
- **Test:** `scripts/test/test_npc_pass12_round20.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
