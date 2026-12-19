# Movement audit pass 47 round 02 (TEST ONLY)

Fix commit: 04f0bf703

Round 02: FootDust.seq - FootDust.seq builds keypoints from min and max; non-number, NaN or infinite values reach NumberSequenceKeypoint.new and the midpoint. FootDust.seq now sanitizes min and max through numeric-string conversion and finite fallbacks and orders the range before the keypoints. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
