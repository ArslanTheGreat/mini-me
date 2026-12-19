# Pass 57 round 08

- Test: `scripts/test/test_card_pass57_round08.py`
- Fault/Fix: playReveal refuses to replace an open cinema. playReveal could reset cinemaToken and clear a live reveal if called while cinema is open. It now returns false when cinema.Visible and returns true on a real start.
- TEST ONLY, 0 Studio Play frames.
