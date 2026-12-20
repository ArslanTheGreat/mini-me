# r06-carry-focus

Target 2: Carry WindowFocusReleased connects focusLostClean behind pcall; handler drops stray RightGrip, clears all swing and pose fields, restores arm and grip, clears attributes and writes one HG_PickSwingReset when a swing was active.

- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).
- Fix commit: 973a58492.
