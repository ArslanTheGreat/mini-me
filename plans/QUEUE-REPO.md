# QUEUE-REPO - this side's list

Three lists: DONE, NOW, NEXT. The first NEXT job starts the moment NOW finishes - rule `never-stop`
in `docs/STANDING-RULES.md`. Nothing here waits on the owner's message or on `BOARD-BOOFY.md`.

## DONE

- The place contract: `docs/PLACE-CONTRACT.md`, five rows, all locked.
- The UI contract: `docs/UI-CONTRACT.md`, fourteen rows, with `bag-starts-closed` and `pickaxe-required` green.
- The bag and pickaxe diagnosis: the bag is built closed, and `pickaxeInHand` refuses the cut with no pickaxe.
- The board posts: each push from this side lands as a heading on `BOARD-BUFFY.md`.
- The standing rules doc: `docs/STANDING-RULES.md`, one row per rule, with a check that fails on a missing rule or a silent board.

## NOW

- The Boofy rule post, the both-sides row in `docs/STANDING-RULES.md`, and this queue file. This turn.

## NEXT

1. Keep the boards true: every push from either side lands as a heading, and older headings are never removed.
2. A place-snapshot diff tool: before and after, so a wipe is caught before it is allowed.
3. The GitHub skills hunt.
4. A daily one-page state file: what each side did, what is next, no prose.
5. A check that both queue files exist, and that neither side's board is older than 30 minutes while its NEXT list is not empty.
