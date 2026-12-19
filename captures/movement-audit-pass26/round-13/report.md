# Movement audit pass 26 round 13 (TEST ONLY)

Fix commit: 4252d95e

Round 13: Parkour.step rejects non-finite input speed. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint, slide and dash plan speeds are unchanged; probe NaN or infinite input speed and the plan speed stays at the base or clamp.
