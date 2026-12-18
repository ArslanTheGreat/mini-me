# World audit pass 15 round 07 (TEST ONLY)

Fix commit: ca44a866

Round 07: SeamRush.start PAY print values. The ready print read SeamRush.PAY.timber, dark and vault raw and passed them to %d, so a rushPay table missing a key or holding a non-number errored the end of start. Start now reads each pay value through a finite-number helper with the 30 fallback before the print. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 15 check in Studio Play on TahaLaptop.
