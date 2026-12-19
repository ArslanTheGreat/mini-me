# NPC audit pass 26 round 03 - TalkBox.build guards the screen and box Parent attachments inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.build assigned screen.Parent and box.Parent raw, so a failed parent attach could error the build and leave the talk box unusable.
- **Fix:** TalkBox.build wraps the screen and box Parent attachments inside pcall.
- **Proof method:** `scripts/test/test_npc_pass26_round03.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass26_round03.py` (fix commit `927954c60`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
