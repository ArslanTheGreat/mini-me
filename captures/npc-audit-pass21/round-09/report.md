# NPC audit pass 21 round 09 - NpcTalk.nameFor guards the PersonName attribute read

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.nameFor let a PersonName attribute read error stop the talk trigger.
- **Fix:** NpcTalk.nameFor reads PersonName inside pcall and falls back to humanoid or model label on error.
- **Proof method:** `scripts/test/test_npc_pass21_round09.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass21_round09.py` (fix commit `eab0cb463`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
