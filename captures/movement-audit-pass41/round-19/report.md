# Movement audit pass 41 round 19 (TEST ONLY)

Fix commit: 8ce7b55a

Round 19: PlayerMoves.writeStamina non-table stamina. writeStamina replaces non-table stamina with a safe default table before reading fields. Fault: A non-table stamina errored when writeStamina read its fields. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint and Gale boost; stamina write replaces bad stamina with safe defaults and never errors. Check in clips 8865 to 8868.
