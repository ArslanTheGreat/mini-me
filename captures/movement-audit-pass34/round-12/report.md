# Movement audit pass 34 round 12 (TEST ONLY)

Fix commit: cbb88707

Round 12: FootIK.step - FootIK.step clears a corrupted non-Instance state.humanoid. Fault: A string or number state.humanoid errored on GetState in the airborne read. Fix: step clears a non-Instance state.humanoid to nil before the airborne read. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint, jump, crouch and prone with a bad probe; the foot IK, arm proof rounding, parkour plan, jump bind and sprint wind stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
