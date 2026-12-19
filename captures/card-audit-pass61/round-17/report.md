# Pass 61 round 17

- Test: `scripts/test/test_card_pass61_round17.py`
- Fault/Fix: openPage closes the talk prompt after bag close and before EdgeMenu and page draw. openPage calls closeTalkPrompt after bag close and before EdgeMenu and page.Visible.
- TEST ONLY, 0 Studio Play frames.
