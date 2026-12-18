# Pass 54 round 11: Ore node warm star

TEST ONLY, 0 Studio Play frames, no save, no publish.

- Change: Ore-node impacts use a warmer, larger star (oreImpactStarScale 1.2, oreImpactStarWarm 0.35).
- Focused test: `scripts/test/test_pickaxe_feel_pass54_round11.py` failed first then passed.
- Mockup: `captures/pickaxe-feel-pass54/ore-vs-seam-impact.svg`.
- Scope: BETA and map copies byte-identical; protected `Pickaxe.luau`, `SAVE-LOCK.md`, Boofy's 13 read-only files untouched; R6 only, joint C0 only, never Right Shoulder.Transform, no R15.
