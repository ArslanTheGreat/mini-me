# Pass 55 round 03: Run shoulder rest sway

TEST ONLY, 0 Studio Play frames, no save, no publish.

- Change: PickaxeCarry adds RUN_REST_SWAY 0.022 counter-sway to side with the sprint stride.
- Focused test: `scripts/test/test_pickaxe_feel_pass55_round03.py` failed first then passed.
- Mockup: `captures/pickaxe-feel-pass55/shoulder-rest-pass55.svg`.
- Scope: BETA and map copies byte-identical; protected `Pickaxe.luau`, `SAVE-LOCK.md`, Boofy's 13 read-only files untouched; R6 only, joint C0 only, never Right Shoulder.Transform, no R15; movement stays closed.
