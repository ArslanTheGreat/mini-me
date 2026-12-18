# Pass 56 round 01: Idle shoulder rest twist

TEST ONLY, 0 Studio Play frames, no save, no publish.

- Change: PickaxeCarry adds IDLE_REST_TWIST 0.006 at 0.55 Hz to bend so the shoulder rest drifts, not just rolls.
- Focused test: `scripts/test/test_pickaxe_feel_pass56_round01.py` failed first then passed.
- Mockup: `captures/pickaxe-feel-pass56/shoulder-rest-pass56.svg`.
- Scope: BETA and map copies byte-identical; protected `Pickaxe.luau`, `SAVE-LOCK.md`, Boofy's 13 read-only files untouched; R6 only, joint C0 only, never Right Shoulder.Transform, no R15; movement stays closed.
