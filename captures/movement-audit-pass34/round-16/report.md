# Movement audit pass 34 round 16 (TEST ONLY)

Fix commit: 4f7b2c7f

Round 16: PlayerMoves.stepSprint - PlayerMoves.stepSprint treats an infinite Humanoid Health as dead. Fault: An infinite Health bypassed the > 0 dead check and kept sprint running. Fix: stepSprint clears sprint, burst and jump state for infinite Health. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint, jump, crouch and prone with a bad probe; the foot IK, arm proof rounding, parkour plan, jump bind and sprint wind stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
