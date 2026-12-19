# Movement audit pass 25 round 09 (TEST ONLY)

Fix commit: 529fdddc

Round 09: FootIK.plan now rejects or clears non-finite rest, ground and sole. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint and climb stairs: foot planting keeps the same plan; probe NaN restY or groundY returns no delta and no NaN target.
