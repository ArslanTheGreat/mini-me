# Movement audit pass 44 round 01 (TEST ONLY)

Fix commit: ae55dba56

Round 01: MovePose.step - MovePose.step accepts a numeric-string stored state.yaw instead of resetting it to 0. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
