# How to read this repo

1. **`src` is ours.** `projects/hidden-gems-beta/src` is the game code, and only the build side edits it. This side writes docs, checks and the board.
2. **The place is Boofy's.** Saves, versions and geometry belong to that side, and this side never publishes a place version.
3. **`BOARD-BUFFY.md` is append-only.** Put a new heading on top and never edit, reorder or delete an older line; `BOARD-BOOFY.md` is the other side's.
4. **`docs/day/<date>.md` is the one link to what is true today.** One page, every version and hash, what is blocked, and what waits on the owner. Run `python3 scripts/day_page.py --write` every pass; `scripts/test/test_day_page.py` fails when a place row is older than the newest SAVE ACK in `docs/SAVE-ACKS.md`.
5. **The contracts hold the numbers.** `docs/PLACE-CONTRACT.md` and `docs/UI-CONTRACT.md` say what the place and the UI must read, and a red test is the work list, not noise. `docs/BLENDER-KNOWLEDGE.md` is the one Blender page: the rule, the number and the owner document for every topic, and `scripts/test/test_blender_knowledge.py` fails when a Blender page is not named there.
6. **Every push carries its board heading in the same push.** Any push from here on posts its `BOARD-BUFFY.md` heading at the same time; a heading in a later push does not repair the one that went without it, and that push stays red as a true record.
