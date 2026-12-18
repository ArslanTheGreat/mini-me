# Pass 55 round 07: Swing-start slash lift

TEST ONLY, 0 Studio Play frames, no save, no publish.

- Change: PickaxeJuiceClient moves the swing-start slash up 0.10 studs (swingSlashLift).
- Focused test: `scripts/test/test_pickaxe_feel_pass55_round07.py` failed first then passed.
- Mockup: `captures/pickaxe-feel-pass55/slash-pass55.svg`.
- Scope: BETA and map copies byte-identical; protected `Pickaxe.luau`, `SAVE-LOCK.md`, Boofy's 13 read-only files untouched; R6 only, joint C0 only, never Right Shoulder.Transform, no R15; movement stays closed.
