# Movement audit pass 32 round 17 (TEST ONLY)

Fix commit: 7ae3ac3a

Round 17: PlayerMoves.probeClimbWall - PlayerMoves.probeClimbWall scales huge finite move and look vectors with flatUnit. Fault: Huge finite components made flat.Unit overflow and the climb ray missed. Fix: probeClimbWall uses flatUnit for the move and look directions and refuses a nil direction. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Hold forward into a wall at normal speed; a huge finite move probe returns unit forward. Check climb and knee lift in clips 8865 to 8868.
