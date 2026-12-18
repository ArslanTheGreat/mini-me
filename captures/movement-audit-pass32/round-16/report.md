# Movement audit pass 32 round 16 (TEST ONLY)

Fix commit: 7ae3ac3a

Round 16: PlayerMoves.writeParkour - PlayerMoves.writeParkour sanitizes plan.stance to a known stance. Fault: A number or table plan.stance was published raw as HG_Stance. Fix: writeParkour keeps only stand, crouch or prone and defaults to stand. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Crouch and prone; a bad stance plan reads stand. Check crouch and knee lift in clips 8865 to 8868.
