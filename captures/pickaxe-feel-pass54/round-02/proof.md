# Pass 54 round 02: Walk shoulder rest counter-sway

TEST ONLY, 0 Studio Play frames, no save, no publish.

- Change: PickaxeCarry walk counter-sway 0.014 keeps the pick head on the shoulder each step.
- Focused test: `scripts/test/test_pickaxe_feel_pass54_round02.py` failed first then passed.
- Mockup: `captures/pickaxe-feel-pass54/shoulder-rest-frames.svg`.
- Scope: BETA and map copies byte-identical; protected `Pickaxe.luau`, `SAVE-LOCK.md`, Boofy's 13 read-only files untouched; R6 only, joint C0 only, never Right Shoulder.Transform, no R15.
