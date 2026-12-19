# Movement audit pass 27 round 16 (TEST ONLY)

Fix commit: 8b9f4a6a

Round 16: PlayerMoves.probeVault scales huge finite move and look vectors before Unit. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Jump at a 2.0 to 4.0 stud flat-top obstacle: the vault still starts at the same reach and height; feed a huge finite move or look vector and the direction is a finite unit vector.
