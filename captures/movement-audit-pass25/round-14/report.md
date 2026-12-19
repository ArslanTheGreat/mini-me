# Movement audit pass 25 round 14 (TEST ONLY)

Fix commit: 529fdddc

Round 14: GaleWind.stop now rejects or clears stale Gale attributes after stop. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Let Long Wind end, die or respawn: HG_GaleWindSeconds, HG_GaleAirJump and HG_GaleWindParts all read 0.
