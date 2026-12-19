# Pass 56 round 10: Crack grow and ore read

TEST ONLY, 0 Studio Play frames, no save, no publish.

- Change: The crack starts after 0.02 s, grows from 35% to full size, and ore nodes scale it 1.15x and mix it 0.30 toward gold.
- Focused test: `scripts/test/test_pickaxe_feel_pass56_round10.py` failed first then passed.
- Mockup: `captures/pickaxe-feel-pass56/ore-vs-seam-crack-pass56.svg`.
- Scope: BETA and map copies byte-identical; protected `Pickaxe.luau`, `SAVE-LOCK.md`, Boofy's 13 read-only files untouched; R6 only, joint C0 only, never Right Shoulder.Transform, no R15; movement stays closed.
