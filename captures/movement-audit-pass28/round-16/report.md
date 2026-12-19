# Movement audit pass 28 round 16 (TEST ONLY)

Fix commit: e79cf260

Round 16: the purge loop cap rises from 6 to 32. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Switch between walk, sprint, crouch and jump quickly: only the wanted animation track remains; a probe with eight stray tracks cleans all eight. Check stride and reversal in MP4 clips 8865 to 8868.
