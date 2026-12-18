# Pass 54 round 12: Layered hit sound

TEST ONLY, 0 Studio Play frames, no save, no publish.

- Change: PickaxeJuiceClient hitSound layers a second pooled tick at +35 ms (volume x0.55, pitch x1.35).
- Focused test: `scripts/test/test_pickaxe_feel_pass54_round12.py` failed first then passed.
- Mockup: `captures/pickaxe-feel-pass54/impact-frames.svg`.
- Scope: BETA and map copies byte-identical; protected `Pickaxe.luau`, `SAVE-LOCK.md`, Boofy's 13 read-only files untouched; R6 only, joint C0 only, never Right Shoulder.Transform, no R15.
