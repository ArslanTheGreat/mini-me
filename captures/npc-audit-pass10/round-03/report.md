# NPC audit pass 10 round 03 - People heartbeat skips an entry with no finite anchor

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** The heartbeat anchor was nil when HumanoidRootPart was not a BasePart or had no finite Position, so player distance arithmetic errored.
- **Fix:** accept only a live BasePart root with finite Position or a finite model pivot, and skip the entry when neither exists.
- **Proof method:** `scripts/test/test_npc_pass10_round03.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `d4cd4d4f`
- **Test:** `scripts/test/test_npc_pass10_round03.py`
- **Before fix:** exit 1 (source assertions failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
