# NPC audit pass 18 round 04 - People.place guards the foot IsA check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.place called foot:IsA raw when choosing the floor offset, so a malformed foot errored placement.
- **Fix:** Call foot:IsA inside pcall and read the foot size and position only for a validated BasePart.
- **Proof method:** `scripts/test/test_npc_pass18_round04.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass18_round04.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
