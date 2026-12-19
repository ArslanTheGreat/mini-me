# World audit pass 8 round 06 (TEST ONLY)

Fix commit: fc6b5805

Round 06: GuidePanel connected its ViewportSize listener only to the camera present at load, so a later camera or camera swap stopped the panel and GUIDE button from re-fitting. Added bindCamera with old-listener disconnect and CurrentCamera follow. BETA and map copy byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Resize or rotate the phone screen with the camera present and swap from the menu camera; the GUIDE button stays clear of the bottom row and the panel fits the screen.
