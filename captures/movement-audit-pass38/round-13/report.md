# Movement audit pass 38 round 13 (TEST ONLY)

Fix commit: b8813f54

Round 13: PlayerMoves.writeParkour speed. writeParkour guards plan.speed type before tonumber. Fault: A table or boolean plan.speed errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint and dash; parkour write reads bad plan speed as zero and never errors. Check in clips 8865 to 8868.
