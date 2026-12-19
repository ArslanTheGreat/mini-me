# NPC audit pass 18 round 20 - TalkBox.watch guards the WalkSpeed reads and write inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.watch read and wrote hum.WalkSpeed raw every frame, so a malformed Humanoid errored the watch loop.
- **Fix:** Read hum.WalkSpeed inside pcall for the late-humanoid save and write the zero inside pcall.
- **Proof method:** `scripts/test/test_npc_pass18_round20.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass18_round20.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
