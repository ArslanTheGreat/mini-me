# Movement audit pass 47 round 05 (TEST ONLY)

Fix commit: 04f0bf703

Round 05: FootDust.landingSurface - FootDust.landingSurface returns the raycast hit position and normal without checking them; a corrupted hit poisons the crater and chunk geometry. FootDust.landingSurface now returns nil, nil, nil when the hit position or normal is not finite before returning the hit. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
