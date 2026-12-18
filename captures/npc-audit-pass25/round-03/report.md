# NPC audit pass 25 round 03 - TalkBox.panelOpen guards the snipe frame Visible read inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.panelOpen read snipe frame.Visible raw, so a failed visibility read could error the watch loop panel check.
- **Fix:** TalkBox.panelOpen wraps the snipe frame Visible read inside pcall.
- **Proof method:** `scripts/test/test_npc_pass25_round03.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass25_round03.py` (fix commit `fdc348701`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
