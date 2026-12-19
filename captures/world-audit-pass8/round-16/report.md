# World audit pass 8 round 16 (TEST ONLY)

Fix commit: 406390c4

Round 16: SeamRush.publish passed left straight into math.floor and the Rush_Left attribute, so a NaN or infinite timer wrote a broken value for every player. Added a finite shownLeft fallback of 0 before the player loop. BETA and map copy byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Run a seam rush and watch the HUD timer count down; no missing or NaN Rush_Left value appears in Output.
