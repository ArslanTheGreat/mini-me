# Movement audit pass 39 round 01 (TEST ONLY)

Fix commit: ed7597ed7

Round 01: MovePose.easeLift - MovePose.easeLift accepts numeric-string current and target operands like ease does instead of zeroing them. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
