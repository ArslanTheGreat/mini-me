# Pass 54 round 03: Run shoulder rest bounce

TEST ONLY, 0 Studio Play frames, no save, no publish.

- Change: PickaxeCarry run stride bounce 0.020 moves the pick with the sprint stride.
- Focused test: `scripts/test/test_pickaxe_feel_pass54_round03.py` failed first then passed.
- Mockup: `captures/pickaxe-feel-pass54/shoulder-rest-frames.svg`.
- Scope: BETA and map copies byte-identical; protected `Pickaxe.luau`, `SAVE-LOCK.md`, Boofy's 13 read-only files untouched; R6 only, joint C0 only, never Right Shoulder.Transform, no R15.
