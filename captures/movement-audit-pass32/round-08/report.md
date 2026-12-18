# Movement audit pass 32 round 08 (TEST ONLY)

Fix commit: a8c6af24

Round 08: SprintStamina.spend - SprintStamina.spend resets a non-boolean exhausted flag to false. Fault: A string or number exhausted lock stayed in place while a held action drained the bar. Fix: spend resets a non-boolean state.exhausted to false before the drain branch. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Crouch and climb with a bad exhausted probe; the bar drains without a stuck lock. Check stance and knee lift in clips 8865 to 8868.
