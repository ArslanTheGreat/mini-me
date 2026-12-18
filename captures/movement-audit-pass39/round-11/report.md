# Movement audit pass 39 round 11 (TEST ONLY)

Fix commit: 761efb719

Round 11: FootDust.step - FootDust.step sanitizes a non-finite live root.Position.Y in the air branch before tracking airPeak. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
