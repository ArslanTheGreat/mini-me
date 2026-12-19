# World audit pass 12 round 06 (TEST ONLY)

Fix commit: 34dbf0ae

Round 06: DayCycle.apply requires boolean true for HG_DarkZone. apply() stopped the surface clock on any truthy HG_DarkZone attribute, so a saved string or number attribute froze the surface light. The fix is: require the attribute to be boolean true, in BETA and the map copy. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 12 check in Studio Play on TahaLaptop.
