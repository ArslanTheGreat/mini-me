# Movement audit pass 25 round 06 (TEST ONLY)

Fix commit: 529fdddc

Round 06: MoveFeel.armFrame now rejects or clears Health type before dead compare. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint with arms active, then probe a string or NaN Health: the arm writer forgets the character and throws no error.
