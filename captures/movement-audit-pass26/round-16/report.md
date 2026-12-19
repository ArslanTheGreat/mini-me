# Movement audit pass 26 round 16 (TEST ONLY)

Fix commit: eff85430

Round 16: FootDust.showCrater rejects non-finite position and normal. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Land from 8 studs or more: the crater size and chunks are unchanged; probe a NaN or infinite position or normal and no crater is placed.
