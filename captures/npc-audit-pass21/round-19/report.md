# NPC audit pass 21 round 19 - TalkBox re-places an open box when the viewport changes

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.watch never called place() for an open box, so a viewport change left the box at its old position.
- **Fix:** TalkBox.watch calls place() before reading the viewport so an open box moves on a viewport change; test mock follows viewport height.
- **Proof method:** `scripts/test/test_npc_pass21_round19.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass21_round19.py` (fix commit `eab0cb463`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
