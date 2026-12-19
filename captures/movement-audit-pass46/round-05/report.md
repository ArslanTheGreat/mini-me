# Movement audit pass 46 round 05 (TEST ONLY)

Fix commit: 3f81dbfd9

Round 05: Landing.effect - Landing.effect indexes effect tables with a non-string tier; it now normalizes a non-string tier to none before the effect lookup. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
