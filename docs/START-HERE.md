# How to read this repo

1. **`src` is ours.** `projects/hidden-gems-beta/src` is the game code, and only the build side edits it. This side writes docs, checks and the board.
2. **The place is Boofy's.** Saves, versions and geometry belong to that side, and this side never publishes a place version.
3. **`BOARD-BUFFY.md` is append-only.** Put a new heading on top and never edit, reorder or delete an older line; `BOARD-BOOFY.md` is the other side's.
4. **`docs/day/<date>.md` is the one link to what is true today.** One page, every version and hash, what is blocked, and what waits on the owner.
5. **The contracts hold the numbers.** `docs/PLACE-CONTRACT.md` and `docs/UI-CONTRACT.md` say what the place and the UI must read, and a red test is the work list, not noise.
