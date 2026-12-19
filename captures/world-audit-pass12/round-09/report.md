# World audit pass 12 round 09 (TEST ONLY)

Fix commit: 27f738f7

Round 09: HudClient panel drops non-string line entries. panel() accepted a table of lines but table.concat errored when one entry was a boolean or table, so a bad line broke the whole panel. The fix is: copy only string and number entries into safeLines before table.concat, in BETA and the map copy. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 12 check in Studio Play on TahaLaptop.
