# Movement audit pass 25 round 11 (TEST ONLY)

Fix commit: 529fdddc

Round 11: FootIK.start now rejects or clears non-number or NaN Health. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Foot planting starts normally on a live R6 body; probe a string or NaN Health and start returns nil, dead with no target made.
