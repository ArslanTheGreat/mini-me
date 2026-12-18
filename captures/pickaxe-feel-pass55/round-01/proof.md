# Pass 55 round 01: Idle shoulder rest nod

TEST ONLY, 0 Studio Play frames, no save, no publish.

- Change: PickaxeCarry adds IDLE_REST_NOD 0.008 at 1.3 Hz to headLift so the shoulder rest breathes.
- Focused test: `scripts/test/test_pickaxe_feel_pass55_round01.py` failed first then passed.
- Mockup: `captures/pickaxe-feel-pass55/shoulder-rest-pass55.svg`.
- Scope: BETA and map copies byte-identical; protected `Pickaxe.luau`, `SAVE-LOCK.md`, Boofy's 13 read-only files untouched; R6 only, joint C0 only, never Right Shoulder.Transform, no R15; movement stays closed.
