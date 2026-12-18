# Movement audit pass 34 round 17 (TEST ONLY)

Fix commit: 0dfc4e1c

Round 17: PlayerMoves.bindJump - PlayerMoves.bindJump refuses a non-Instance character. Fault: A number or string character errored on FindFirstChildOfClass. Fix: bindJump returns when typeof(character) is not Instance. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint, jump, crouch and prone with a bad probe; the foot IK, arm proof rounding, parkour plan, jump bind and sprint wind stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
