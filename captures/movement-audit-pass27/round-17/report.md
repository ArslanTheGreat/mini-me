# Movement audit pass 27 round 17 (TEST ONLY)

Fix commit: c75502e4

Round 17: PlayerMoves.probeVault rejects non-finite ray-hit values. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Vault a normal flat-top 2.0 to 4.0 stud obstacle: the probe still returns distance, height, clear and flat top; a NaN or infinite ray hit returns nil and the normal jump happens.
