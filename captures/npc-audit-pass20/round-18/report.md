# NPC audit pass 20 round 18 - TalkBox exposes and clears the raw speaker name

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox exposed only the uppercase TalkWho attribute, losing the raw case of the revealed name, and hide cleared only TalkWho.
- **Fix:** say sets TalkSpeaker to shownName and hide clears TalkSpeaker to an empty string.
- **Proof method:** `scripts/test/test_npc_pass20_round18.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass20_round18.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
