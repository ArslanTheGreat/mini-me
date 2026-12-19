# Movement audit pass 39 round 03 (TEST ONLY)

Fix commit: ed7597ed7

Round 03: MoveClip.directionFor - MoveClip.directionFor accepts a numeric-string angle before the nearest heading instead of reading forward. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
