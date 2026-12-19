# NPC audit pass 9 round 18 - Guidance reused QuestPrompt keeps Priority 10

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Guidance.attach set Priority 10 only on a newly created QuestPrompt, so a reused existing QuestPrompt kept the default priority and could lose the E key to NpcTalk's Talk prompt.
- **Fix:** set prompt.Priority = 10 in the reuse branch too, keeping the new-prompt branch unchanged.
- **Proof method:** `scripts/test/test_npc_pass9_round18.py` failed on the pre-fix tree and passed after the fix. DeepWell copies are byte-identical; Guidance edits keep the existing map-specific branches. This is code/test proof, not Play proof.
- **Fix commit:** `2b79117e`
- **Test:** `scripts/test/test_npc_pass9_round18.py`
