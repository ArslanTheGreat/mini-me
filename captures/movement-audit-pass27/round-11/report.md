# Movement audit pass 27 round 11 (TEST ONLY)

Fix commit: ea137f79

Round 11: FootIK.start refuses infinite Health. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Stairs and flat ground still plant the feet; probe infinite Health on a Humanoid and FootIK.start returns nil, dead without creating controls.
