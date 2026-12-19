# NPC audit pass 17 round 13 - TalkBox.watch guards the layout calls inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.watch called the HudLayout helpers raw every frame, so corrupt layout data errored the watch loop.
- **Fix:** Call the layout helpers and the overlap test inside pcall and skip the attribute write when either fails.
- **Proof method:** `scripts/test/test_npc_pass17_round13.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass17_round13.py`
- **Before fix:** exit 1 (FAILED failures=1)
- **After fix:** exit 0 (Ran 1 test OK)
