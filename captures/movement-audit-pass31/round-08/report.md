# Movement audit pass 31 round 08 (TEST ONLY)

Fix commit: eaffcced

Round 08: Parkour.step sanitizes energy. Fault: A string energy errored on the boost compare and a NaN energy poisoned drain and refill. Fix: step normalizes state.energy with tonumber and finite and negative guards, then clamps 0..1. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Hold boost to empty and refill; a corrupt energy probe recovers to full. Check sprint lean and stride in clips 8865 to 8868.
