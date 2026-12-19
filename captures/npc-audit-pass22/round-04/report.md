# NPC audit pass 22 round 04 - TalkBox.panelOpen guards the panel descendant scan inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.panelOpen called gui:GetDescendants raw, so a failed panel scan could error the watch loop.
- **Fix:** TalkBox.panelOpen wraps the panel GetDescendants loop inside pcall and returns open only on a valid true.
- **Proof method:** `scripts/test/test_npc_pass22_round04.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass22_round04.py` (fix commit `58557454a`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
