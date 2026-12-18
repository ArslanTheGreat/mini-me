# Movement audit pass 35 round 13 (TEST ONLY)

Fix commit: 410f95de

Round 13: Parkour.step guards dt type before tonumber. Fault: A table or boolean dt errored inside tonumber. Fix: step guards dt type before tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint and jump; timers stay unchanged on a bad dt and never error. Check in clips 8865 to 8868.
