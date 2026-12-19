# NPC audit pass 20 round 17 - TownFolk findSpot ring reaches 15 studs for crowded areas

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** findSpot stopped at 12.5 studs, so a crowded street could fail to place a person even with clear ground nearby.
- **Fix:** The findSpot ring adds eight 15-stud offsets while keeping MIN_SPOT = 10.
- **Proof method:** `scripts/test/test_npc_pass20_round17.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass20_round17.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
