# NPC audit pass 22 round 01 - TalkBox shortName falls back to Villager for punctuation-only long names

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.shortName turned a long punctuation-only speaker name into three dots instead of the Villager fallback.
- **Fix:** TalkBox.shortName falls back to an empty name when the clipped name is only punctuation, so TalkBox.say uses Villager.
- **Proof method:** `scripts/test/test_npc_pass22_round01.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass22_round01.py` (fix commit `58557454a`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
