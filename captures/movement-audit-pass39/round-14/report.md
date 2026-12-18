# Movement audit pass 39 round 14 (TEST ONLY)

Fix commit: 761efb719

Round 14: MoveStride.stanceAllows - MoveStride.stanceAllows accepts a nil or non-Instance character instead of calling character:GetAttribute. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
