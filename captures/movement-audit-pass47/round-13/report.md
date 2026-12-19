# Movement audit pass 47 round 13 (TEST ONLY)

Fix commit: 1ab8a19f4

Round 13: PlayerMoves.probeClimbWall - PlayerMoves.probeClimbWall guards the three Instances and reads root.Position; a Folder root errors on Position instead of returning no wall. PlayerMoves.probeClimbWall now returns nil when root is not a BasePart before reading root.Position. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
