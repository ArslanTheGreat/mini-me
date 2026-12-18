# Pass 56 round 03: Running forward lean

TEST ONLY, 0 Studio Play frames, no save, no publish.

- Change: PickaxeCarry adds RUN_REST_LEAN 0.018 to bend so the pick head braces forward on each sprint step.
- Focused test: `scripts/test/test_pickaxe_feel_pass56_round03.py` failed first then passed.
- Mockup: `captures/pickaxe-feel-pass56/shoulder-rest-pass56.svg`.
- Scope: BETA and map copies byte-identical; protected `Pickaxe.luau`, `SAVE-LOCK.md`, Boofy's 13 read-only files untouched; R6 only, joint C0 only, never Right Shoulder.Transform, no R15; movement stays closed.
