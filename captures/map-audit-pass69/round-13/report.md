# Map Audit Pass 69 - round 13

- **Check:** Checker fails against deliberately broken /tmp copy.
- **Result:** PASS. Replacing cinder wind volumes 0.14/0.11/0.08/0.05 with 0.99/0.11/0.08/0.05 in /tmp makes the checker exit non-zero with WORLD MAP CHECK FAILED.
- **Commit:** `397829d02`.
- **Test:** `scripts/test/test_map_pass69_round13.py`.
- **Rules:** TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. Docs and tests only; no game value changed.
