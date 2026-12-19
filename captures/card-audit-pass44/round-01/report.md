# Card audit pass 44 - round 01

- **Topic:** Face row finite-number guard
- **Test:** `scripts/test/test_card_pass44_round01.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass44/fail-first.log`)
- **Fix:** faceRowsFit checks finiteNumber on all row fields before bounds.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass44/round-01/checks.log`
