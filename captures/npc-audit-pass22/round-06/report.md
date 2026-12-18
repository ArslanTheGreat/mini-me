# NPC audit pass 22 round 06 - TalkBox.say guards displayName and falls back to the plain shown name inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.say called HudLayout.displayName raw, so a failing display-name lookup could error the talk box before it opened.
- **Fix:** TalkBox.say wraps displayName inside pcall and falls back to string.upper(shownName) inside pcall.
- **Proof method:** `scripts/test/test_npc_pass22_round06.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass22_round06.py` (fix commit `58557454a`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
