# NPC audit pass 24 round 01 - TalkBox.hide guards the open-state box.Visible read inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.hide read box.Visible raw to tell whether the box was open, so a failed visibility read could error hide before walk speed returned.
- **Fix:** TalkBox.hide wraps the open-state box.Visible read inside pcall and treats a failed read as closed.
- **Proof method:** `scripts/test/test_npc_pass24_round01.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass24_round01.py` (fix commit `146f662eb`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
