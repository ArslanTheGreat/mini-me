# NPC audit pass 20 round 13 - TalkBox draws a gold rule under the revealed name

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** The revealed speaker name sat directly above the first dialog row with nothing between them.
- **Fix:** TalkBox adds WhoRule, a 1 px gold rule (186,146,84) 3 px under the name and 3 px above the first dialog row.
- **Proof method:** `scripts/test/test_npc_pass20_round13.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass20_round13.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
