# Movement audit pass 28 round 06 (TEST ONLY)

Fix commit: c9fcfc93

Round 06: armFrame forgets the character and returns when math.abs(humanoid.Health) == math.huge, before the dead check. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint arm swing and death: the right arm lean stops when Health is infinite. Check reversal and arm lead in MP4 clips 8865 to 8868.
