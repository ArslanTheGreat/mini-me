# NPC audit pass 26 round 04 - TalkBox.hide guards the close-message eligibility check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.hide read remote.FireServer raw to decide whether to send the closed message, so a failed check could error hide before walk speed returned.
- **Fix:** TalkBox.hide wraps the close-message eligibility check inside pcall.
- **Proof method:** `scripts/test/test_npc_pass26_round04.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass26_round04.py` (fix commit `927954c60`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
