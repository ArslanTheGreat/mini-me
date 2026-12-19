# Movement audit pass 28 round 20 (TEST ONLY)

Fix commit: 8e2fe398

Round 20: targetFor sanitizes the three foot components and delta, then adds the safe delta to Y. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and land on stairs and flat ground: planted feet keep the animation place and only height changes; a bad target probe stays finite. Check planted feet in MP4 clips 8865 to 8868.
