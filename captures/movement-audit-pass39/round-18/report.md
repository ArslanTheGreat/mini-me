# Movement audit pass 39 round 18 (TEST ONLY)

Fix commit: 13e1aee51

Round 18: PlayerMoves.writeAttributes - PlayerMoves.writeAttributes sanitizes a non-finite speed before publishing and writing WalkSpeed. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
