# Movement audit pass 45 - round 01 (TEST ONLY)

- Owner area: FootDust.footAt
- Round: 01
- New in pass 45: FootDust.footAt refuses a non-Instance root before the fallback root:IsA. Pass 36 guarded the character Instance and pass 24 guarded finite root positions, not the root type itself.
- Test: scripts/test/test_movement_pass45_round01.py failed first on old source, then passed after the fix.
- Fix commit: b3478909d
- Map copy: projects/hidden-gems-beta/src/client/FootDust.luau and projects/hidden-gems/Client/FootDust.luau byte-identical.
- Checks: focused test Ran 2 tests OK; baseline.py verify BASELINE OK.
- Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868 (TahaLaptop owed).
- Studio Play frames: 0. TEST ONLY.
