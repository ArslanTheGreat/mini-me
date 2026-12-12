# QUEUE-REPO - this side's list

Three lists: DONE, NOW, NEXT. The first NEXT job starts the moment NOW finishes. Nothing here
waits on the owner's message or on `BOARD-BOOFY.md`.

The rules are one row each in `docs/STANDING-RULES.md`: never-stop, never-idle, two-clocks,
read-before-save, one-real-proof, builders-word, both-sides, every-push-posts. Read them there;
this file does not copy them. This side does not edit `src`: the build side owns the fix.

## DONE

- The place contract: `docs/PLACE-CONTRACT.md`, five rows, all locked.
- The UI contract: `docs/UI-CONTRACT.md`, fourteen rows, with `bag-starts-closed` and
  `pickaxe-required` green.
- The bag and pickaxe diagnosis: the bag is built closed, and `pickaxeInHand` refuses the cut with
  no pickaxe.
- The board posts: each push from this side lands as a heading on `BOARD-BUFFY.md`.
- The standing rules doc: `docs/STANDING-RULES.md`, one row per rule, with a check that fails on a
  missing rule or a silent board.
- Keep the boards true: `scripts/post_heading.py` posts a heading, and
  `scripts/test/test_every_push_posts.py` fails on a work push with none.
- The place-snapshot diff tool: `scripts/place_snapshot.py` takes a part snapshot and diffs two, so
  a wipe is seen before a save. `SAFE` and `WATCH` pass, `WIPE` exits 1.
- The four queue files: `plans/QUEUE-BUILD.md`, `QUEUE-STUDIO.md`, `QUEUE-REPO.md` and
  `QUEUE-BOOFY.md`, each with DONE, NOW and NEXT, each linking the standing rules.
- The queue check: `scripts/queue_check.py` fails on a missing queue file, a missing list, or an
  empty NOW beside work in NEXT. `scripts/test/test_queue_check.py` proves it can fail.
- The save gate: `scripts/place_snapshot.py gate` reads `SAVE-LOCK.md`, and acknowledges a save only
  when a snapshot was taken under that lock, an after snapshot exists, and the diff is not a wipe.

## NOW

**The GitHub skills hunt, second pass.** The first pass is `docs/SKILLS-HUNT.md`: three tools taken
(`luau-lsp` 1.70.1, `gltf-transform` 4.5.1, `gltfpack` 1.3) and one open gap - no place-file reader
passed, because every usable one was MPL, archived or too old. This pass re-checks the gap with the
bar held: CC0, MIT or Apache only; nothing paid; no account or key; last push inside two years; a
real CLI; run on a real repo file before it is taken. Started 12 Dec 2026.

First result, from the GitHub API on 12 Dec 2026: `anaminus/rbxmk` has no commit since
**2023-02-14**, so it stays rejected on staleness and does not come back. `chteau/rbx-native` (MIT,
commit 2026-12-12) ships `rbxdump` and `rbxlua`, and `TabooHarmony/roblox-headless-renderer`
(Apache-2.0, 2026-09-29) ships `rhr`. Next: read both READMEs, take the one with a real CLI, and run
it on `Hidden Gems.rbxlx`.

## NEXT

1. **A daily one-page state file**: what each side did, what is next, no prose. One page per day
   under `state/`, written by this side from the boards and the queue files.
2. **A stale-lock check**: fail while `SAVE-LOCK.md` holds a name past its `EXPIRES`, so a forgotten
   lock cannot block both sides for a day.
3. **The place-file reader**: finish the hunt result above and record the version, the command and
   the output in `docs/SKILLS-HUNT.md`.
4. **Post the lint work list**: the 340 `luau-lsp` findings as a named list on `BOARD-BUFFY.md` for
   the build side, so the triage in `plans/QUEUE-BUILD.md` has a work list, not a count.
5. **A heading check for `plans/`**: `test_every_push_posts.py` already covers `src/`, `plans/`,
   `docs/` and `scripts/`. Extend the daily one-pager to name any push that missed a heading.

## How to read this file

- **DONE** is a record, never re-opened without a reason in the entry.
- **NOW** holds one job. A blocked NOW goes back to NEXT with the block written beside it, and the
  next doable item becomes NOW.
- **NEXT** holds five, in order. When NOW finishes, its first item moves up in the same turn.
- Checked by `python3 scripts/queue_check.py`.
