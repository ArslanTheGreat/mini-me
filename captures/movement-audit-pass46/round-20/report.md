# Movement audit pass 46 round 20 (TEST ONLY)

Fix commit: 70cc25629

Round 20: SprintWind.setGaleRate - SprintWind.setGaleRate accepts a truthy non-boolean on flag; it now resets non-boolean on to false before emitter Rate writes. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
