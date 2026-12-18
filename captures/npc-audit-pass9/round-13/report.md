# NPC audit pass 9 round 13 - NpcTalk re-start keeps the total talk prompt count

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start set workspace HG_TalkPrompts to the newly created prompt count, so a re-start on existing prompts reported 0 prompts while the people still had prompts.
- **Fix:** count totalPrompts for every dressed person and publish that total while the print still reports newly made prompts.
- **Proof method:** `scripts/test/test_npc_pass9_round13.py` failed on the pre-fix tree and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Fix commit:** `fff80065`
- **Test:** `scripts/test/test_npc_pass9_round13.py`
