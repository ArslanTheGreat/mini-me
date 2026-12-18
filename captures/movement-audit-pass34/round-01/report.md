# Movement audit pass 34 round 01 (TEST ONLY)

Fix commit: 58c86248

Round 01: MovePose.step - MovePose.step clamps a finite negative stored state.speed to 0. Fault: A finite negative stored state.speed stayed negative and the pose eased up from a backwards speed. Fix: step clamps a negative stored state.speed to 0 before the ease. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint, jump, crouch and prone with a bad probe; the movement pose, clip phase, stamina bar and stance hip stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
