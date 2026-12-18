# NPC audit pass 9 round 14 - NpcTalk.start removes orphan talk prompts

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start only dressed current people, so a model that stopped being a person kept its HG_TalkPrompt and HG_TalkDressed flag as an orphan prompt.
- **Fix:** after dressing people, collect HG_TalkPrompt prompts on non-person Models, clear their HG_TalkDressed flag and destroy the orphan prompts before publishing the count.
- **Proof method:** `scripts/test/test_npc_pass9_round14.py` failed on the pre-fix tree and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Fix commit:** `a8cb6510`
- **Test:** `scripts/test/test_npc_pass9_round14.py`
