# Movement audit pass 32 round 18 (TEST ONLY)

Fix commit: 5cf438bf

Round 18: FootDust.showCrater - FootDust.showCrater rejects a non-vector position or normal. Fault: A number or string position reached position.X and errored before the component check. Fix: showCrater requires a userdata or table position and normal before reading X, Y and Z. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Land from a high drop; a bad position or normal probe makes no crater. Check landing and reversal in clips 8865 to 8868.
