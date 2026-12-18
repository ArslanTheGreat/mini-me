# NPC audit pass 17 round 12 - TalkBox.stopWalk reads the Humanoid WalkSpeed inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.stopWalk read and wrote hum.WalkSpeed raw, so a malformed Humanoid errored the walk stop.
- **Fix:** Read hum.WalkSpeed inside pcall for the saved speed and write the zero inside pcall.
- **Proof method:** `scripts/test/test_npc_pass17_round12.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass17_round12.py`
- **Before fix:** exit 1 (FAILED failures=1)
- **After fix:** exit 0 (Ran 1 test OK)
