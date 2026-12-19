# Pass 57 round 07

- Test: `scripts/test/test_card_pass57_round07.py`
- Fault/Fix: Pending chip hides under page and returns on close. Chip could sit over the collection page at Z39. syncRevealChip runs after page.Visible true/false in openPage and closePage so the chip waits under the page.
- TEST ONLY, 0 Studio Play frames.
