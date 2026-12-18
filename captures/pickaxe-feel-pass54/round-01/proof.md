# Pass 54 round 01: Idle shoulder rest roll

TEST ONLY, 0 Studio Play frames, no save, no publish.

- Change: PickaxeCarry feelsPose idle rest roll 0.010 at 0.9 Hz keeps the pick head alive on the shoulder.
- Focused test: `scripts/test/test_pickaxe_feel_pass54_round01.py` failed first then passed.
- Mockup: `captures/pickaxe-feel-pass54/shoulder-rest-frames.svg`.
- Scope: BETA and map copies byte-identical; protected `Pickaxe.luau`, `SAVE-LOCK.md`, Boofy's 13 read-only files untouched; R6 only, joint C0 only, never Right Shoulder.Transform, no R15.
