# NPC audit pass 24 round 04 - TalkBox.panelOpen guards the SnipeHud and panel FindFirstChild lookups inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.panelOpen called playerGui FindFirstChild raw for SnipeHud and for each panel, so a failed GUI lookup could error the watch loop.
- **Fix:** TalkBox.panelOpen wraps the SnipeHud and panel FindFirstChild lookups inside pcall.
- **Proof method:** `scripts/test/test_npc_pass24_round04.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass24_round04.py` (fix commit `146f662eb`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
