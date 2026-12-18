# Pass 55 round 11: Dust lift

TEST ONLY, 0 Studio Play frames, no save, no publish.

- Change: PickaxeJuiceClient lifts the four dust puffs 0.08 higher so they read as a puff.
- Focused test: `scripts/test/test_pickaxe_feel_pass55_round11.py` failed first then passed.
- Mockup: `captures/pickaxe-feel-pass55/impact-ring-pass55.svg`.
- Scope: BETA and map copies byte-identical; protected `Pickaxe.luau`, `SAVE-LOCK.md`, Boofy's 13 read-only files untouched; R6 only, joint C0 only, never Right Shoulder.Transform, no R15; movement stays closed.
