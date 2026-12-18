# Pass 54 round 09: Impact star burst

TEST ONLY, 0 Studio Play frames, no save, no publish.

- Change: PickaxeJuiceClient draws a pooled short impact star (impactStarSeconds 0.14, impactStarSize 0.9) at contact.
- Focused test: `scripts/test/test_pickaxe_feel_pass54_round09.py` failed first then passed.
- Mockup: `captures/pickaxe-feel-pass54/impact-frames.svg`.
- Scope: BETA and map copies byte-identical; protected `Pickaxe.luau`, `SAVE-LOCK.md`, Boofy's 13 read-only files untouched; R6 only, joint C0 only, never Right Shoulder.Transform, no R15.
