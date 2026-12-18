# Movement audit pass 29 round 15 (TEST ONLY)

Fix commit: 167a1e5b

Round 15: the JumpRequest galeUntil read clears non-finite values to 0 before the lastGaleUntil compare and the extra jump check. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Use Gale and jump in the air: one extra air jump only inside the real Gale window; a bad timestamp gives none. Check reversal and jump in clips 8865 to 8868.
