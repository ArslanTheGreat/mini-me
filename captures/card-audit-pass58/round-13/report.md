# Pass 58 round 13

- Test: `scripts/test/test_card_pass58_round13.py`
- Fault/Fix: Pending reveals carry a finite TTL stamp. A pending reveal for a girl whose data never loads could stay at the front forever. Added PENDING_TTL = 8, pendingSince and pendingExpired; announceCard stamps pendingSince.
- TEST ONLY, 0 Studio Play frames.
