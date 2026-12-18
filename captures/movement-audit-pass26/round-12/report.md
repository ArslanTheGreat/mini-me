# Movement audit pass 26 round 12 (TEST ONLY)

Fix commit: 4252d95e

Round 12: Parkour.step rejects non-finite dt. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Slide, roll, dash, vault and wall run timers decay as before; probe NaN or infinite dt and no timer becomes NaN.
