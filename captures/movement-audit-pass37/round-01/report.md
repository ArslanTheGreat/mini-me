# Movement audit pass 37 round 01 (TEST ONLY)

Fix commit: 99741a39

Round 01: MovePose.easeLift - accepts numeric-string current and target operands like ease does instead of zeroing them. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Run and check the step lift; a numeric-string lift reads the real height. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
