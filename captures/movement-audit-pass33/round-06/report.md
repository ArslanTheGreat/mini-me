# Movement audit pass 33 round 06 (TEST ONLY)

Fix commit: 897647f6

Round 06: FootDust.step requires the root to be a BasePart. Fault: footDust.step requires the root to be a BasePart. Fix: footDust.step requires the root to be a BasePart. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint normally; foot dust emits from the stock R6 feet with no error on a bad root. Check in clips 8865 to 8868.
