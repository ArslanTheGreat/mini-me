# Movement audit pass 31 round 02 (TEST ONLY)

Fix commit: bb9dd9da

Round 02: MovePose.roundProof sanitizes scale. Fault: A zero, NaN or string scale divided by zero or wrote NaN into every published pose attribute. Fix: roundProof normalizes scale with tonumber and a finite positive check before the factor. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint poses; a bad scale probe leaves finite attributes. Check stride and planted feet in clips 8865 to 8868.
