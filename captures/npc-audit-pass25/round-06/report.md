# NPC audit pass 25 round 06 - NpcTalk.start guards the existing HG_TalkPrompt lookup inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start called model FindFirstChild for HG_TalkPrompt raw, so one failed prompt lookup could error the whole person scan.
- **Fix:** NpcTalk.start wraps the existing HG_TalkPrompt FindFirstChild lookup inside pcall.
- **Proof method:** `scripts/test/test_npc_pass25_round06.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass25_round06.py` (fix commit `fdc348701`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
