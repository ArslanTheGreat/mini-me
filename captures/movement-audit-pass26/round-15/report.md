# Movement audit pass 26 round 15 (TEST ONLY)

Fix commit: b4a625c0

Round 15: PlayerMoves.writeStamina rejects non-finite stamina value and seconds. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint 8 s and refill 6 s: HG_Stamina and HG_StaminaSeconds read the same values; probe a NaN or infinite stamina value and both read 0.
