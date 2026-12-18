# Movement audit pass 25 round 15 (TEST ONLY)

Fix commit: 529fdddc

Round 15: SprintWind CharacterRemoving now rejects or clears stale wind attributes after remove. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Respawn or leave during a sprint burst or gale: HG_SprintWindActive is false and HG_SprintWindParts is 0 immediately.
