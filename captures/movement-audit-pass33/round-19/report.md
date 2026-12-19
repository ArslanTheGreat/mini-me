# Movement audit pass 33 round 19 (TEST ONLY)

Fix commit: b23f7509

Round 19: Parkour.step guards input.speed type before tonumber and keeps the base speed fallback. Fault: parkour.step guards input.speed type before tonumber and keeps the base speed fallback. Fix: parkour.step guards input.speed type before tonumber and keeps the base speed fallback. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint and slide; parkour speed follows the right base speed and never errors. Check in clips 8865 to 8868.
