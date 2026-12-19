# World audit pass 13 round 03 (TEST ONLY)

Fix commit: e5839569

Round 03: SprintBar.update reads character root in pcall. update() read character:FindFirstChild("HumanoidRootPart") unprotected, so a missing or non-Instance character errored the HUD loop. update() reads the root inside pcall and clears root on error before the BasePart check, in BETA and the map copy; both copies byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 13 check in Studio Play on TahaLaptop.
