# NPC audit pass 30 round 02 - TalkBox.build guards the speaker rule creation, sizing and attachment inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.build built and attached the speaker rule raw, so a failed rule build could error the talk box before the line rows.
- **Fix:** TalkBox.build wraps the speaker rule creation, sizing and attachment inside pcall.
- **Proof method:** `scripts/test/test_npc_pass30_round02.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass30_round02.py` (fix commit `ec4db2531`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=172)`)
