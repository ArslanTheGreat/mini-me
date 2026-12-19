# NPC audit pass 10 round 17 - Guidance.blankState sanitizes start Shards

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** blankState copied player DUST attribute or 0 without a type or finite check, so a string or NaN starting value could break tick comparisons.
- **Fix:** sanitize the start Shards value to a finite number before building the state.
- **Proof method:** `scripts/test/test_npc_pass10_round17.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `92b7ad88`
- **Test:** `scripts/test/test_npc_pass10_round17.py`
- **Before fix:** exit 1 (source assertions failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
