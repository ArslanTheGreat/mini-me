# Movement audit pass 27 round 14 (TEST ONLY)

Fix commit: 2647ef5f

Round 14: GaleWind.play refuses infinite Health. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Long Wind on a live body still schedules the 6.0 s wind window; probe infinite Health and Gale.play returns false without touching attributes.
