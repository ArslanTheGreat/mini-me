# QUEUE-REPO - this side's list

Three lists: DONE, NOW, NEXT. The first NEXT job starts the moment NOW finishes - rule `never-stop`
in `docs/STANDING-RULES.md`. Nothing here waits on the owner's message or on `BOARD-BOOFY.md`.

## DONE

- The place contract: `docs/PLACE-CONTRACT.md`, five rows, all locked.
- The UI contract: `docs/UI-CONTRACT.md`, fourteen rows, with `bag-starts-closed` and `pickaxe-required` green.
- The bag and pickaxe diagnosis: the bag is built closed, and `pickaxeInHand` refuses the cut with no pickaxe.
- The board posts: each push from this side lands as a heading on `BOARD-BUFFY.md`.
- The standing rules doc: `docs/STANDING-RULES.md`, one row per rule, with a check that fails on a missing rule or a silent board.
- Keep the boards true: `scripts/post_heading.py` posts a heading, and `scripts/test/test_every_push_posts.py` fails on a work push with none.

## NOW

- The place-snapshot diff tool: `scripts/place_snapshot.py` takes a part snapshot and diffs two, with a test. Wiring it into the save lock is what is left.

## NEXT

1. The GitHub skills hunt.
2. A daily one-page state file: what each side did, what is next, no prose.
3. A check that both queue files exist, and that neither side's board is older than 30 minutes while its NEXT list is not empty. `scripts/test/test_standing_rules.py` already holds the silence half.
