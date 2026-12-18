# NPC audit pass 35 round 04 - TalkBox.build guards the more button creation, config and attachment inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.build created, configured and attached the more button raw, so a failed more button build could error the talk box.
- **Fix:** TalkBox.build wraps the more button creation, config and attachment inside pcall.
- **Proof method:** `scripts/test/test_npc_pass35_round04.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass35_round04.py` (fix commit `ec4db2531`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=172)`)
