# Movement audit pass 47 round 07 (TEST ONLY)

Fix commit: db38eaebb

Round 07: FootIK.plan - FootIK.plan checks restY, groundY and sole individually but not the delta after subtraction; huge opposite values overflow to infinite delta and pass the step limits. FootIK.plan now returns nil, bad numbers when the computed delta is NaN or infinite before the tolerance and step checks. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
