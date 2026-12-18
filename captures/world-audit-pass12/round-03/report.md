# World audit pass 12 round 03 (TEST ONLY)

Fix commit: 85030c26

Round 03: UltimateBar guards payload seconds type. the HG_Ultimate handler called tonumber(payload.seconds) directly, so a table or boolean seconds errored before Cinema.play could use its default. The fix is: clear rawSeconds to nil unless it is a number or string before tonumber, in BETA and the map copy. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 12 check in Studio Play on TahaLaptop.
