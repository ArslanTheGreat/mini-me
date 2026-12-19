# NPC audit pass 27 round 03 - TalkBox.build guards the corner and stroke decoration creation and attachment inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.build created and attached the corner and stroke decorations raw, so a failed decoration build could error the whole talk box build.
- **Fix:** TalkBox.build wraps the corner and stroke decoration creation and attachment inside pcall.
- **Proof method:** `scripts/test/test_npc_pass27_round03.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass27_round03.py` (fix commit `9df0e76be`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
