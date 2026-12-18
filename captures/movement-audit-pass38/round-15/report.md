# Movement audit pass 38 round 15 (TEST ONLY)

Fix commit: b8813f54

Round 15: PlayerMoves.writeParkour climbTop. writeParkour guards plan.climbTop type before tonumber. Fault: A table or boolean plan.climbTop errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Climb and mantle; parkour write reads bad climb top as zero and never errors. Check in clips 8865 to 8868.
