# World audit pass 14 round 02 (TEST ONLY)

Fix commit: 2304e10e

Round 02: WalletLogic.spend rejects non-finite stored balance. spend() compared and subtracted the raw wallet[kind], so a string stored value errored and a NaN stored value passed the overdraw check. spend() now rejects a non-number, NaN, infinite or negative stored balance before the cost check, in BETA and the map copy; both copies byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 14 check in Studio Play on TahaLaptop.
