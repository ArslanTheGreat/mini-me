# NPC audit pass 20 round 11 - blocked walkers stand on a clear spot instead of vanishing

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** A walker whose loop had no solid ground or was blocked was skipped with continue, so Wellmouth could lose Toby or Rowe.
- **Fix:** TownFolk.start clears loopPath on a missing or blocked loop, finds a clear spot with findSpot, builds the walker as a stander and occupies only that spot.
- **Proof method:** `scripts/test/test_npc_pass20_round11.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass20_round11.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
