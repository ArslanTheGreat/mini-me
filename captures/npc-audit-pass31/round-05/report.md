# NPC audit pass 31 round 05 - NpcTalk.lastLineFor guards the fallback last-line creation, name and value inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.lastLineFor created the fallback HG_LastLine StringValue raw after a failed guarded attach, so a failed fallback could error talk setup.
- **Fix:** NpcTalk.lastLineFor wraps the fallback last-line creation, name and value inside pcall.
- **Proof method:** `scripts/test/test_npc_pass31_round05.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass31_round05.py` (fix commit `ec4db2531`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=172)`)
