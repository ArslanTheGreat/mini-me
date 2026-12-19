# World audit pass 12 round 11 (TEST ONLY)

Fix commit: 8763bcf4

Round 11: GearPanel.applyState removes stale girl tabs. applyState added tabs for new girls but never removed a tab whose girl left the state, so an old tab could select a missing girl. The fix is: build a keep set, destroy stale tabs, clear their tab entries and reset activeGirl to the first girl when missing, in BETA and the map copy. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 12 check in Studio Play on TahaLaptop.
