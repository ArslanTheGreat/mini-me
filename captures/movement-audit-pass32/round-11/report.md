# Movement audit pass 32 round 11 (TEST ONLY)

Fix commit: b66be9c7

Round 11: Parkour.step - Parkour.step sanitizes every cooldown value before the decrement loop. Fault: A string cooldown errored on the subtraction and a NaN stayed non-finite. Fix: step normalizes each cooldown value with tonumber and a finite non-negative guard before decrementing. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Dash, slide and vault in turn; a corrupted cooldown probe cools to 0. Check knee lift and reversal in clips 8865 to 8868.
