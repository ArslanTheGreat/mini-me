# Pass 56 round 07: Slash clearance

TEST ONLY, 0 Studio Play frames, no save, no publish.

- Change: PickaxeJuice adds slashClearance 0.08; the client pushes the arc toward the camera so it clears the seam face.
- Focused test: `scripts/test/test_pickaxe_feel_pass56_round07.py` failed first then passed.
- Mockup: `captures/pickaxe-feel-pass56/slash-pass56.svg`.
- Scope: BETA and map copies byte-identical; protected `Pickaxe.luau`, `SAVE-LOCK.md`, Boofy's 13 read-only files untouched; R6 only, joint C0 only, never Right Shoulder.Transform, no R15; movement stays closed.
