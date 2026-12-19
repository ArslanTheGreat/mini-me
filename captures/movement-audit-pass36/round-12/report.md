# Movement audit pass 36 round 12 (TEST ONLY)

Fix commit: 4c64f2a5

Round 12: FootIK.step - FootIK.step refuses a non-Instance root, foot or torso before indexing .Parent. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint, jump, crouch and prone with a bad probe; the movement pose, clip phase, stamina bar, stride and foot IK stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
