# World audit pass 13 round 18 (TEST ONLY)

Fix commit: cb7d0a4a

Round 18: DayCycle.preset guards hour type. preset() passed any hour value to tonumber, so a table or boolean hour produced nil arithmetic. preset() accepts only number or string hour before tonumber, else sets hour to 0, in BETA and the map copy; both copies byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 13 check in Studio Play on TahaLaptop.
