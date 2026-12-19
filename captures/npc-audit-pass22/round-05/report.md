# NPC audit pass 22 round 05 - TalkBox.place guards the layout rect read and box write inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.place read HudLayout.talkBox and wrote the box rect raw, so a bad layout rect could error TalkBox.say.
- **Fix:** TalkBox.place wraps HudLayout.talkBox and the box rect writes inside pcall and returns without moving on failure.
- **Proof method:** `scripts/test/test_npc_pass22_round05.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass22_round05.py` (fix commit `58557454a`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
