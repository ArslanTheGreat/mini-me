# World audit pass 8 round 09 (TEST ONLY)

Fix commit: 2b1e6ace

Round 09: PhotoModeClient only connected its PlayerGui ChildAdded watcher inside the first-hide workspace block. If hidden started before PlayerGui existed, new ScreenGuis were never hidden. Added a separate guiConn bound when gui exists and disconnected and cleared it in show. BETA and map copy byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Press P twice near a villager; billboards, prompts and HUD come back and a ScreenGui spawned while photo mode is on is hidden.
