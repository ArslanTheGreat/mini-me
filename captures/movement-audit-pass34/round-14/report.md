# Movement audit pass 34 round 14 (TEST ONLY)

Fix commit: cbb88707

Round 14: PlayerMoves.writeParkour - PlayerMoves.writeParkour returns for a non-table plan. Fault: A non-table plan errored on plan.stance. Fix: writeParkour returns early when plan is not a table. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint, jump, crouch and prone with a bad probe; the foot IK, arm proof rounding, parkour plan, jump bind and sprint wind stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
