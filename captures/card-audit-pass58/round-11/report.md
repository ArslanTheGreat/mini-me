# Pass 58 round 11

- Test: `scripts/test/test_card_pass58_round11.py`
- Fault/Fix: Family filter chips read Roster.familyCounts when present. makeFilter keeps its scan fallback and now prefers the validated Roster.familyCounts total for the chip label.
- TEST ONLY, 0 Studio Play frames.
