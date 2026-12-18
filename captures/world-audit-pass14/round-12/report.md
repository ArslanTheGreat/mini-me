# World audit pass 14 round 12 (TEST ONLY)

Fix commit: 0529926a

Round 12: PhotoModeClient.show skips non-table hidden records. show read record.kind on every hidden entry, so a malformed record errored the restore pass. show now skips non-table records before reading Parent or kind, in BETA and the map copy; both copies byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 14 check in Studio Play on TahaLaptop.
