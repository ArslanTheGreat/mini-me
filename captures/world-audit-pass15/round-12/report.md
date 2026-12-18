# World audit pass 15 round 12 (TEST ONLY)

Fix commit: ca44a866

Round 12: WalletLogic.spend invalid amount returned balance. The invalid amount branch of spend returned wallet[kind] raw, so a string stored value came back from a typed number return. Spend now sanitizes the stored balance to a finite non-negative number and floors it before returning it. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 15 check in Studio Play on TahaLaptop.
