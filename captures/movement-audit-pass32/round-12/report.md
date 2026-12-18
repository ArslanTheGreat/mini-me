# Movement audit pass 32 round 12 (TEST ONLY)

Fix commit: b66be9c7

Round 12: Parkour.step - Parkour.step sanitizes input.fallSpeed before the landing roll gate. Fault: The landing roll gate compared input.fallSpeed straight to CFG.roll.minFall; a string errored. Fix: step normalizes input.fallSpeed with tonumber and finite guards before the roll gate. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Land from a high drop and roll; a string fall speed probe does not roll. Check landing and reversal in clips 8865 to 8868.
