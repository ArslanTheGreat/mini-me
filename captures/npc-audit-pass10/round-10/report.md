# NPC audit pass 10 round 10 - NpcTalk handlers skip a destroyed previous speaker

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** PlayerRemoving, the closed handler and speaker switching touched a previous speaker model without checking Parent, so a destroyed speaker could error.
- **Fix:** require previous.who.Parent before finding HG_LastLine or setting HG_TalkHold.
- **Proof method:** `scripts/test/test_npc_pass10_round10.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `a8190d2e`
- **Test:** `scripts/test/test_npc_pass10_round10.py`
- **Before fix:** exit 1 (source assertions failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
