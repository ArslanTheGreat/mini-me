# Movement audit pass 46 round 09 (TEST ONLY)

Fix commit: 3f81dbfd9

Round 09: MoveStride.writeLeg - MoveStride.writeLeg passes raw offset and lifted into anchor arithmetic and MovePose.legDirection; it now normalizes numeric-string/non-number/non-finite offset and lifted to 0 before the call. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
