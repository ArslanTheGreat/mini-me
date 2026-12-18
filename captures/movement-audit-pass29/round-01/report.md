# Movement audit pass 29 round 01 (TEST ONLY)

Fix commit: eb5fcc77

Round 01: shortest sanitizes from and to with tonumber and finite checks, then computes delta and returns 0 when delta is non-finite before the wrap. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Turn left and right at walk and sprint: yaw eases through the short way and never jumps; a bad endpoint probe returns a finite yaw. Check lean into turn in clips 8865 to 8868.
