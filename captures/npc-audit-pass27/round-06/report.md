# NPC audit pass 27 round 06 - NpcTalk.start guards creating, naming and attaching the new remote inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start created, named and attached the new HG_Talk RemoteEvent raw, so a failed remote build could error talk setup before prompts were wired.
- **Fix:** NpcTalk.start wraps creating, naming and attaching the new remote inside pcall.
- **Proof method:** `scripts/test/test_npc_pass27_round06.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass27_round06.py` (fix commit `9df0e76be`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
