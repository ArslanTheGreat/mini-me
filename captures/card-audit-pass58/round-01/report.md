# Pass 58 round 01

- Test: `scripts/test/test_card_pass58_round01.py`
- Fault/Fix: The collection page builds from the canonical 43-girl roster. drawPageNow counted and displayed state.girls directly, so a partial or missing state list had the wrong total. It now overlays state by id on Roster.all into a canonical 43-row list.
- TEST ONLY, 0 Studio Play frames.
