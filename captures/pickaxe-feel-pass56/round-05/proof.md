# Pass 56 round 05: Landing rebound roll

TEST ONLY, 0 Studio Play frames, no save, no publish.

- Change: PickaxeCarry adds LAND_REST_REBOUND 0.010 to bend so the head rolls through the landing settle.
- Focused test: `scripts/test/test_pickaxe_feel_pass56_round05.py` failed first then passed.
- Mockup: `captures/pickaxe-feel-pass56/shoulder-rest-pass56.svg`.
- Scope: BETA and map copies byte-identical; protected `Pickaxe.luau`, `SAVE-LOCK.md`, Boofy's 13 read-only files untouched; R6 only, joint C0 only, never Right Shoulder.Transform, no R15; movement stays closed.
