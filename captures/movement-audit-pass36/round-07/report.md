# Movement audit pass 36 round 07 (TEST ONLY)

Fix commit: d45d4f6a

Round 07: PlayerMoves.probeClimbWall - PlayerMoves.probeClimbWall refuses non-Instance hum, root or character before the finite vector and raycast reads. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint, jump, crouch and prone with a bad probe; the movement pose, clip phase, stamina bar, stride and foot IK stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
