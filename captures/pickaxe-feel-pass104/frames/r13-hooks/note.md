# r13-hooks

Target 4: attach, noteTierChange and step all call reportMissingTier in safe order; noteTierChange reports before the same-tier return and swing reset still writes once.

- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).
- Fix commit: 5ffee2340.
