# Pass 55 round 10: Ring stagger and ore scale

TEST ONLY, 0 Studio Play frames, no save, no publish.

- Change: PickaxeJuiceClient delays the ring 0.03 s and scales/warms it 1.15x on ore nodes.
- Focused test: `scripts/test/test_pickaxe_feel_pass55_round10.py` failed first then passed.
- Mockup: `captures/pickaxe-feel-pass55/ore-vs-seam-ring-pass55.svg`.
- Scope: BETA and map copies byte-identical; protected `Pickaxe.luau`, `SAVE-LOCK.md`, Boofy's 13 read-only files untouched; R6 only, joint C0 only, never Right Shoulder.Transform, no R15; movement stays closed.
