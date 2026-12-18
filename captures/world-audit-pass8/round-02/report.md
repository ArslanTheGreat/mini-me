# World audit pass 8 round 02 (TEST ONLY)

Fix commit: f1c7c6da

Round 02: UltimateBar's Press button called fire() directly and bypassed the V key's Cinema.playing guard. Added the Cinema.playing guard at the top of fire() before the remote lookup, keeping the V key guard. BETA and map copy byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Run an ultimate, tap the bar while the cinematic plays and confirm no second request fires.
