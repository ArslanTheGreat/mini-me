# Movement audit pass 34 round 13 (TEST ONLY)

Fix commit: cbb88707

Round 13: MoveFeel.publishArms - MoveFeel.publishArms round1 rounds negative half-way ties away from zero. Fault: -1.25 rounded to -1.2 instead of -1.3. Fix: round1 uses symmetric negative rounding for half-way ties. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint, jump, crouch and prone with a bad probe; the foot IK, arm proof rounding, parkour plan, jump bind and sprint wind stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
