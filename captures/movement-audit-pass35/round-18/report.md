# Movement audit pass 35 round 18 (TEST ONLY)

Fix commit: 410f95de

Round 18: Parkour.step guards stored state.energy type before tonumber. Fault: A table or boolean stored state.energy errored inside tonumber. Fix: step guards stored state.energy type before tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint boost; energy reads safely and never errors. Check in clips 8865 to 8868.
