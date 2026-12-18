# World audit pass 12 round 12 (TEST ONLY)

Fix commit: c55456a4

Round 12: BagClient requires SnipeHud to be a GuiObject. BagClient only checked that SnipeHud existed, then read AbsoluteSize and parented frames to it; a non-GUI named SnipeHud errored the bag setup. The fix is: require snipe:IsA("GuiObject") before using it, in BETA and the map copy. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 12 check in Studio Play on TahaLaptop.
