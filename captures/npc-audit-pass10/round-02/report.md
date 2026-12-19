# NPC audit pass 10 round 02 - People.place refuses a home value without a finite position

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.place read floorCF.Position directly, so a number or boolean home errored.
- **Fix:** read the home position inside pcall and return when it is missing or unreadable.
- **Proof method:** `scripts/test/test_npc_pass10_round02.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `d4cd4d4f`
- **Test:** `scripts/test/test_npc_pass10_round02.py`
- **Before fix:** exit 1 (source assertions failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
