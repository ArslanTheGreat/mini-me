# Movement audit pass 25 round 13 (TEST ONLY)

Fix commit: 529fdddc

Round 13: GaleWind.play now rejects or clears non-number or NaN Health. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Cast Long Wind on a live body: 6.0 s window as before; probe a string or NaN Health and play returns false with no attributes set.
