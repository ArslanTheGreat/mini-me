# Movement audit pass 27 round 12 (TEST ONLY)

Fix commit: eea9a9a7

Round 12: FootIK.planted sanitizes a non-finite weight. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Standing on stairs: a planted foot still stays down while the body settles; pass NaN or an infinite weight and planted returns false instead of holding.
