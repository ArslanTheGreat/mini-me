# NPC audit pass 25 round 04 - TalkBox.panelOpen guards the panel child Visible read inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.panelOpen read panel child.Visible raw inside the descendant scan, so one failed visibility read could error the panel check.
- **Fix:** TalkBox.panelOpen wraps the panel child Visible read inside pcall.
- **Proof method:** `scripts/test/test_npc_pass25_round04.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass25_round04.py` (fix commit `fdc348701`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
