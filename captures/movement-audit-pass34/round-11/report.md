# Movement audit pass 34 round 11 (TEST ONLY)

Fix commit: cbb88707

Round 11: FootIK.plan - FootIK.plan clamps a finite negative sole thickness to FootIK.SOLE. Fault: A negative finite sole produced a below-ground delta. Fix: plan clamps a negative sole to FootIK.SOLE before the delta. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint, jump, crouch and prone with a bad probe; the foot IK, arm proof rounding, parkour plan, jump bind and sprint wind stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
