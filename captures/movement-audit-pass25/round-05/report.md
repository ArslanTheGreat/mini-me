# Movement audit pass 25 round 05 (TEST ONLY)

Fix commit: 529fdddc

Round 05: MoveClip.phaseStep now rejects or clears non-finite phase and dt. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk stride cycles at the same cadence; probe NaN phase or NaN/negative dt does not poison the phase.
