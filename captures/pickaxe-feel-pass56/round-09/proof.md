# Pass 56 round 09: Fresh-crack glint pool

TEST ONLY, 0 Studio Play frames, no save, no publish.

- Change: PickaxeJuice adds impactCrack true, 0.18 s, 0.7 length, 0.06 width, warm-white colour; the client pools two HG_HitCrack bars, includes them in pool integrity and reset, and calls impact crack between dust and ring.
- Focused test: `scripts/test/test_pickaxe_feel_pass56_round09.py` failed first then passed.
- Mockup: `captures/pickaxe-feel-pass56/impact-crack-pass56.svg`.
- Scope: BETA and map copies byte-identical; protected `Pickaxe.luau`, `SAVE-LOCK.md`, Boofy's 13 read-only files untouched; R6 only, joint C0 only, never Right Shoulder.Transform, no R15; movement stays closed.
