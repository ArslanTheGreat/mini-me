# NPC audit pass 29 round 03 - TalkBox.build guards the shared close button build and z-order write inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.build called CloseButton.make and wrote the close button z-order raw, so a failed shared close button build could error the talk box.
- **Fix:** TalkBox.build wraps the shared close button build and z-order write inside pcall.
- **Proof method:** `scripts/test/test_npc_pass29_round03.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass29_round03.py` (fix commit `ec4db2531`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=172)`)
