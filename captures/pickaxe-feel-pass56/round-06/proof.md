# Pass 56 round 06: Slash leading tip grow

TEST ONLY, 0 Studio Play frames, no save, no publish.

- Change: PickaxeJuice adds slashTipGrow 0.16; the client stretches the leading slash segment so the tip reads longer.
- Focused test: `scripts/test/test_pickaxe_feel_pass56_round06.py` failed first then passed.
- Mockup: `captures/pickaxe-feel-pass56/slash-pass56.svg`.
- Scope: BETA and map copies byte-identical; protected `Pickaxe.luau`, `SAVE-LOCK.md`, Boofy's 13 read-only files untouched; R6 only, joint C0 only, never Right Shoulder.Transform, no R15; movement stays closed.
