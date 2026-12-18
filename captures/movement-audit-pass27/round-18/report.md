# Movement audit pass 27 round 18 (TEST ONLY)

Fix commit: 8b67e6f9

Round 18: Parkour.step clears stale climb fields when a climb ends. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Climb a wall, hold forward through the mantle, then walk on flat ground: no stale wall top or normal steers the next move; cancel a climb with jump and the fields are nil too.
