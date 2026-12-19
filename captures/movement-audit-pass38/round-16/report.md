# Movement audit pass 38 round 16 (TEST ONLY)

Fix commit: b8813f54

Round 16: PlayerMoves.writeParkour vaultHeight. writeParkour guards plan.vaultHeight type before tonumber. Fault: A table or boolean plan.vaultHeight errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Vault; parkour write reads a bad vault height as zero and never errors. Check in clips 8865 to 8868.
