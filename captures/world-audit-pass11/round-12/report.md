# World audit pass 11 round 12 (TEST ONLY)

Fix commit: 538bf361

Round 12: Claim.restorePlots guards saved owner and last types. Added non-number and non-string type guards that set saved.owner and saved.last to "0" before the pinned tonumber lines, so invalid owner becomes 0 and skipped and invalid last falls back to os.time. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 11 check in Studio Play on TahaLaptop.
