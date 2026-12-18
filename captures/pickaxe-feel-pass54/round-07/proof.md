# Pass 54 round 07: Slash leading-edge glint

TEST ONLY, 0 Studio Play frames, no save, no publish.

- Change: PickaxeJuiceClient slash glints the first arc segment (slashLeadGlow 0.18) as the swing leads.
- Focused test: `scripts/test/test_pickaxe_feel_pass54_round07.py` failed first then passed.
- Mockup: `captures/pickaxe-feel-pass54/slash-linger-frames.svg`.
- Scope: BETA and map copies byte-identical; protected `Pickaxe.luau`, `SAVE-LOCK.md`, Boofy's 13 read-only files untouched; R6 only, joint C0 only, never Right Shoulder.Transform, no R15.
