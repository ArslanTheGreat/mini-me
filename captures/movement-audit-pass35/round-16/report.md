# Movement audit pass 35 round 16 (TEST ONLY)

Fix commit: 410f95de

Round 16: Parkour.step guards stored state.t type before tonumber. Fault: A table or boolean stored state.t errored inside tonumber. Fix: step guards stored state.t type before tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Slide, roll, vault, dash, wall run and climb; timers stay finite and never error. Check in clips 8865 to 8868.
