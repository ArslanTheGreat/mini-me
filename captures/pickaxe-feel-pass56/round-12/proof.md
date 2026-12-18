# Pass 56 round 12: Slash tail hold

TEST ONLY, 0 Studio Play frames, no save, no publish.

- Change: PickaxeJuice adds slashTailDelay 0.020; trailing slash segments wait a touch longer before fading while the arc still lasts 1.0 s and draws once per swing.
- Focused test: `scripts/test/test_pickaxe_feel_pass56_round12.py` failed first then passed.
- Mockup: `captures/pickaxe-feel-pass56/slash-pass56.svg`.
- Scope: BETA and map copies byte-identical; protected `Pickaxe.luau`, `SAVE-LOCK.md`, Boofy's 13 read-only files untouched; R6 only, joint C0 only, never Right Shoulder.Transform, no R15; movement stays closed.
