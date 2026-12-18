# NPC audit pass 28 round 13 - TownFolk.start guards the blocked-loop fallback findSpot call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.start called findSpot raw for a blocked walker fallback, so a failed fallback spot search could error the whole town build.
- **Fix:** TownFolk.start wraps the blocked-loop fallback findSpot call inside pcall.
- **Proof method:** `scripts/test/test_npc_pass28_round13.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass28_round13.py` (fix commit `ec4db2531`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=172)`)
