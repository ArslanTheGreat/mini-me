# NPC audit pass 10 round 11 - NpcTalk orphan cleanup covers non-Model parents

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Orphan prompt cleanup only checked Model parents, so an HG_TalkPrompt under a Folder or other non-person parent survived and kept HG_TalkDressed.
- **Fix:** clean any prompt whose parent is not a person, not only Model parents.
- **Proof method:** `scripts/test/test_npc_pass10_round11.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `a8190d2e`
- **Test:** `scripts/test/test_npc_pass10_round11.py`
- **Before fix:** exit 1 (source assertions failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
