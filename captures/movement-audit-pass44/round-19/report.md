# Movement audit pass 44 round 19 (TEST ONLY)

Fix commit: e0c6338a5

Round 19: PlayerMoves.writeStamina - PlayerMoves.writeStamina replaces a non-table stamina state before indexing it. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
