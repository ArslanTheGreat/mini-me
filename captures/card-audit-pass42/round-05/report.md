# Card audit pass 42 - round 05

- **Topic:** detail metrics at both widths
- **Test:** `scripts/test/test_card_audit_pass42_round05.py`
- **Result:** OK (after fix; fail-first saved in `captures/card-audit-pass42/fail-first.log`)
- **Fix:** detailMetrics clamps the card to maxCardW and exposes maxScroll; 320 x 480 -> card 166 x 252, contentH 564, maxScroll 144; 1920 x 1080 -> card 243 x 368, contentH 733, maxScroll 69.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass42/round-05/checks.log`
