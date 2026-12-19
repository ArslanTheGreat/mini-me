# World audit pass 13 round 01 (TEST ONLY)

Fix commit: e5839569

Round 01: WalletLogic.balance sanitizes raw stored value. balance() returned wallet[kind] or 0, so a string, table or NaN stored value passed straight through the typed number to HUD callers. balance() now returns 0 unless wallet[kind] is a finite number, in BETA and the map copy; both copies byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 13 check in Studio Play on TahaLaptop.
