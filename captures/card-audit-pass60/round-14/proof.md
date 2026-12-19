# Card audit pass 60 round 14 (TEST ONLY)

- Test: `scripts/test/test_card_pass60_round14.py`
- Fault: B during a reveal does not replay or end the reveal.
- Fix: The B handler never calls playReveal, RevealEv, endReveal or writes HG_RevealCardOpen.
- Fail-first: `captures/card-audit-pass60/fail-first.log` on clean base `67be96798`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix and after origin merge `e0b598874`: `captures/card-audit-pass60/focused-merged.log`: `Ran 20 tests OK`.
- Commit: `a69c6c710`; origin merge `e0b598874` keeping both sides of `5561ecbd3`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
