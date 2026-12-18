# Movement audit pass 29 round 06 (TEST ONLY)

Fix commit: 9cf327e7

Round 06: pose sanitizes p with tonumber and finite checks and reduces a phase above 1e6 modulo 1 before the upgradePose call. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint pose at any phase: no NaN joint angle; a huge phase wraps to one cycle. Check stride and planted feet in clips 8865 to 8868.
