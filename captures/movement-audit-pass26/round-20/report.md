# Movement audit pass 26 round 20 (TEST ONLY)

Fix commit: 7f7349db

Round 20: PlayerMoves.sprintAllowed rejects non-finite camera look and move. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Hold Shift while moving forward, sidestep and backward: forward and side sprint and backward walks 18; probe NaN camera look or move and sprint is allowed.
