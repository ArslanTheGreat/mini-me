# World audit pass 15 round 06 (TEST ONLY)

Fix commit: ca44a866

Round 06: GuidePanel.draw row.girls table. Draw looped ipairs(row.girls) for every guide row, so a malformed girls field errored the whole page instead of drawing an empty row. Draw now normalizes row.girls to a table before the girls loop. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 15 check in Studio Play on TahaLaptop.
