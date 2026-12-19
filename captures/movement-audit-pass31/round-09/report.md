# Movement audit pass 31 round 09 (TEST ONLY)

Fix commit: eaffcced

Round 09: Parkour.step sanitizes timer. Fault: A string timer errored in math.max and a NaN timer stayed NaN on every countdown read. Fix: step normalizes state.t with tonumber and finite and negative guards before the decrement. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Slide, roll and vault timers run down; a corrupt timer probe starts at 0. Check reversal and dashes in clips 8865 to 8868.
