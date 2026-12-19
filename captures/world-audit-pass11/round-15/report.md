# World audit pass 11 round 15 (TEST ONLY)

Fix commit: 8c0dbb14

Round 15: MoodLight capLight sends negative infinity to zero. Changed the Brightness and Range NaN checks to also catch -math.huge and send it to 0, keeping the ~= b and ~= r pinned clauses and the positive infinity cap. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 11 check in Studio Play on TahaLaptop.
