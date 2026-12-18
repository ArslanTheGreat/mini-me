# Movement audit pass 38 round 14 (TEST ONLY)

Fix commit: b8813f54

Round 14: PlayerMoves.writeParkour stamina. writeParkour guards plan.stamina type before tonumber. Fault: A table or boolean plan.stamina errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint, roll and dash; parkour write reads bad plan stamina as zero and never errors. Check in clips 8865 to 8868.
