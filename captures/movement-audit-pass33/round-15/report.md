# Movement audit pass 33 round 15 (TEST ONLY)

Fix commit: 72afa170

Round 15: GaleWind.play guards payload.seconds type and falls back to Gale.SECONDS. Fault: galeWind.play guards payload.seconds type and falls back to Gale.SECONDS. Fix: galeWind.play guards payload.seconds type and falls back to Gale.SECONDS. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Trigger Gale long wind; the wind lasts the default seconds with the few side air lines. Check in clips 8865 to 8868.
