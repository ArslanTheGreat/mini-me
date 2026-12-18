# Movement audit pass 29 round 09 (TEST ONLY)

Fix commit: 9cf327e7

Round 09: spend normalizes dt and scale with tonumber and finite checks and returns false when the multiplier is cleared to 0. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Climb, crouch and prone drain the bar; a bad dt or multiplier frame is a safe no-op. Check stance and climb in clips 8865 to 8868.
