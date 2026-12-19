# Movement audit pass 38 round 12 (TEST ONLY)

Fix commit: b8813f54

Round 12: PlayerMoves.writeParkour stanceHeight. writeParkour guards plan.stanceHeight type before tonumber. Fault: A table or boolean plan.stanceHeight errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Crouch, crawl and slide; parkour write reads bad stance height as zero and never errors. Check in clips 8865 to 8868.
