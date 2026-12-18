# NPC audit pass 11 round 11 - NpcTalk.start prunes destroyed prompts from wiredPrompts

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk kept every prompt key in wiredPrompts forever, so orphan prompts destroyed in start stayed in the table as dead memory.
- **Fix:** iterate wiredPrompts after orphan cleanup and clear entries whose Parent is nil.
- **Proof method:** `scripts/test/test_npc_pass11_round11.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy. This is code/test proof, not Play proof.
- **Fix commit:** `850c5bf3`
- **Test:** `scripts/test/test_npc_pass11_round11.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
