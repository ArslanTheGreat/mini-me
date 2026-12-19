# Movement audit pass 35 round 17 (TEST ONLY)

Fix commit: 410f95de

Round 17: Parkour.step guards stored state.uses type before tonumber. Fault: A table or boolean stored state.uses errored inside tonumber. Fix: step guards stored state.uses type before tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Dash twice and land; dash uses read safely and never error. Check in clips 8865 to 8868.
