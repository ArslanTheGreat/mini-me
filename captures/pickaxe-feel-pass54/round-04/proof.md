# Pass 54 round 04: Jump shoulder rest tuck roll

TEST ONLY, 0 Studio Play frames, no save, no publish.

- Change: PickaxeCarry air tuck roll 0.018 keeps the pick head clear of the shoulder in the air.
- Focused test: `scripts/test/test_pickaxe_feel_pass54_round04.py` failed first then passed.
- Mockup: `captures/pickaxe-feel-pass54/shoulder-rest-frames.svg`.
- Scope: BETA and map copies byte-identical; protected `Pickaxe.luau`, `SAVE-LOCK.md`, Boofy's 13 read-only files untouched; R6 only, joint C0 only, never Right Shoulder.Transform, no R15.
