# NPC audit pass 25 round 05 - NpcTalk.isPerson guards the PersonName attribute reads inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.isPerson read PersonName attributes raw, so a failed attribute read could error the person scan instead of skipping the model.
- **Fix:** NpcTalk.isPerson wraps the PersonName attribute reads inside pcall and fails closed on a failed read.
- **Proof method:** `scripts/test/test_npc_pass25_round05.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass25_round05.py` (fix commit `fdc348701`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
