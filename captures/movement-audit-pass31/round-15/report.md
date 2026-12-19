# Movement audit pass 31 round 15 (TEST ONLY)

Fix commit: 8f3e235f

Round 15: PlayerMoves.writeParkour sanitizes plan numbers. Fault: A NaN plan value passed every compare and reached the published attributes. Fix: writeParkour adds finite checks to height, speed, staminaScale, top, vaultHeight and vaultSpeed before the last-value compares. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Crouch, climb and vault; a corrupt plan probe publishes zero. Check knee lift and reversal in clips 8865 to 8868.
