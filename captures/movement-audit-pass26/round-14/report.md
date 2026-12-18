# Movement audit pass 26 round 14 (TEST ONLY)

Fix commit: 4252d95e

Round 14: Parkour.clear tolerates a missing or non-table cooldown table. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Die or respawn after a move: every cooldown reads 0 as before; probe a nil or non-table cooldown and clear rebuilds it without error.
