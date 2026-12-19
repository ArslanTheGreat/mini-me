# Movement audit pass 33 round 11 (TEST ONLY)

Fix commit: 72afa170

Round 11: Landing.damage accepts a numeric string speed down and rejects table, boolean, NaN or infinite values safely. Fault: landing.damage accepts a numeric string speed down and rejects table, boolean, NaN or infinite values safely. Fix: landing.damage accepts a numeric string speed down and rejects table, boolean, NaN or infinite values safely. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Land from small and heavy heights; heavy landings apply light damage only above the heavy line. Check in clips 8865 to 8868.
