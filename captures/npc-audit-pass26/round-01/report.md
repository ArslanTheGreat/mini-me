# NPC audit pass 26 round 01 - TalkBox startup guards the HG_Talk remote WaitForChild inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox startup called ReplicatedStorage WaitForChild for HG_Talk raw, so a failed wait could error startup before bindRemote ran.
- **Fix:** TalkBox startup wraps the HG_Talk WaitForChild remote wait inside pcall and clears remote on failure.
- **Proof method:** `scripts/test/test_npc_pass26_round01.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass26_round01.py` (fix commit `927954c60`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
