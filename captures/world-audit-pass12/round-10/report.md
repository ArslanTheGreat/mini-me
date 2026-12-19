# World audit pass 12 round 10 (TEST ONLY)

Fix commit: 2607c865

Round 10: TalkBox short and shortName clip by UTF-8 characters. short() and shortName() measured and cut with # and string.sub, so a line with multi-byte letters could split a glyph and exceed the letter limit. The fix is: add tooLong and clipChars using utf8.len and utf8.offset with a byte fallback, in BETA and the map copy. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 12 check in Studio Play on TahaLaptop.
