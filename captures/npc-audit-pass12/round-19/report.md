# NPC audit pass 12 round 19 - DeepWell.rollOnce sanitizes a corrupt owned collection count

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.rollOnce used p.collection[girl.id] raw, so a string or NaN owned count errored the duplicate test or increment.
- **Fix:** read rawOwned and store a finite positive whole count or 0 before incrementing.
- **Proof method:** `scripts/test/test_npc_pass12_round19.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `4d731a37`
- **Test:** `scripts/test/test_npc_pass12_round19.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
