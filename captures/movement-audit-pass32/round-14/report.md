# Movement audit pass 32 round 14 (TEST ONLY)

Fix commit: 7ae3ac3a

Round 14: FootIK.step - FootIK.step clamps a stored per-leg Weight to 0..1. Fault: A finite weight above 1 or below 0 reached control.Weight and the fade compare. Fix: step clamps weightNow to 0..1 and stores the clamped value before FootIK.planted. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk on a stair; a stored weight of 5 or -3 fades from 1 or 0. Check planted feet in clips 8865 to 8868.
