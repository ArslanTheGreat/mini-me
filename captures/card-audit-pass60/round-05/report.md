# Pass 60 round 05

- Test: `scripts/test/test_card_pass60_round05.py`
- Fault/Fix: A second find cannot count or award the same girl twice on the server. The duplicate find guard returns before awardFirstFind, push and persist; the client still promotes the queue.
- TEST ONLY, 0 Studio Play frames.
