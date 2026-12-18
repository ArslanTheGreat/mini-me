# Movement audit pass 26 round 01 (TEST ONLY)

Fix commit: 36f18e6a

Round 01: MovePose.easeLift now rejects or clears a non-finite current lift or target before the rise/fall choice. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Step onto a 0.15 to 0.6 stud rise: the 0.18 stud lift still eases in over 0.08 s and out over 0.12 s; pass NaN or inf as the lift target via probe and the lift holds a finite value instead of NaN.
