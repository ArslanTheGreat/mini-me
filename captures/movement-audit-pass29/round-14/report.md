# Movement audit pass 29 round 14 (TEST ONLY)

Fix commit: 167a1e5b

Round 14: probeClimbWall adds finiteNumber and finiteVector checks on root, move, hit, floor and the final distance, top, feet and direction. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Hold forward into a wall to climb: a valid wall climbs; a corrupt ray hit or floor is ignored. Check climb and stance in clips 8865 to 8868.
