# QUEUE-REPO - this side's list

Three lists: DONE, NOW, NEXT. The first NEXT job starts the moment NOW finishes. Nothing here
waits on the owner's message or on `BOARD-BOOFY.md`.

The rules are one row each in `docs/STANDING-RULES.md`: never-stop, never-idle, two-clocks,
read-before-save, one-real-proof, builders-word, both-sides, every-push-posts. Read them there;
this file does not copy them. This side does not edit `src`: the build side owns the fix.

**Place facts from Boofy (2026-12-15 21:34 UTC) and SAVE-LOCK (21:38 UTC):** BETA saved **v683** at 21:01 UTC, confirmed 21:38 UTC (four `HG_Cast` townsfolk restored); published stays **v681**. The two travel doors are not saved objects: `Workspace.HG_TravelDoors` builds them at runtime at `(4022, 0.6, 802)` -> `107283362385679` and `(4022, 0.6, 816)` -> `86033568702773`, each with a `TravelPrompt`. Do not ask again. `FieldBag.luau:171` price and buy gate is Boofy's fix; our `Config` `pick_up` row (Stone Pickaxe, 250 Shards, 20 Glimmer) is agreed.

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
- The card build sheet: `docs/CARD-UI-SPEC.md`, every font and pixel the build side needs, the
  rarity cue in five rows, the bottom bar and the bag, and the seven-line done test.
- The card and bag reference study: `docs/CARD-UI-RULES.md`, nine Roblox screens and two non-Roblox
  ones, the numbers we can defend, the type scale (16 px name, 12 px label, BuilderSansBold), a
  rarity cue that is not gold, the bottom-bar layout and every place our cards break it.
- The claim-aware heading check: `scripts/test/test_claim_heading.py` fails while a claim is open and
  the newest heading does not name it in its first line.
- The asset register: `docs/ASSET-REGISTER.md`, 17 rows of things we build or need, each with two
  real Creator Store candidates checked against the toolbox API on 12 Dec 2026, free or paid, and a
  judgement. 15 of 17 rows have a usable free asset. Rule row `asset-first`.
- The daily one-page state file: `docs/day/2026-12-12.md`, one page, tables only - what each side
  did, what is running, the numbers, and what is not done.
- The claim on Boofy's half: `plans/BOOFY-CLAIM.md` takes the promenade riser, the floating parts and
  the rock skirt while his board is silent, posts it on `BOARD-BUFFY.md` before any edit, and names
  what not to touch and when it goes back. Rule row `take-his-half` with a check behind it.
- The report to Boofy: one heading above his 14:55 entry on `BOARD-BOOFY.md`, with our three saves
  (v365, v366, v367), the swing proof, the creature walks, his item 5 left open and our two
  questions repeated. Pushed `1e52668`; 18 headings, 0 older headings lost.
- The weekly roll-up: `docs/WEEK-2026-12-07.md`, one page, the week's eleven place versions and the
  commit that holds each, what changed for a player, what is still open, and the eight honest gaps.
- The save gate's missing half: `place_snapshot.py take` reads `<dir>/parts.json` when no `--parts`
  is given, and refuses with nothing stored when that export is absent; `gate` names a missing before
  or after snapshot, so no save can be called passed without a part list either side of it. The hole
  that lost the v369 proof is closed. `a4053b9`
- The proof contract: `docs/PROOF-CONTRACT.md`, four rows - the arm swing, the creature walk, the
  lion and the lantern-up-first rule - each with its reading, its commit and what it does not prove.
  `scripts/test/test_proof_contract.py` fails on a commit that is not in this repo, on a row with no
  number, and on an empty gap. `b7dc2eb`
- The CC0 pickaxe: `docs/ASSET-REGISTER.md` now records the grab3d file - CC0 1.0, 5,640 triangles,
  514 KB GLB, direct link - so nobody places it unrecorded. It is a source, not a landed job, and it
  waits for the grip and a Play reading. `b7dc2eb`
- One test count: README and the feed both said 781 while the suite ran 851; both now read the number
  the suite ran, and `maintain.py --ack-source --tests 851` recorded the build side's source and prose
  at `843add16e184`. No test was loosened. `960ecc2`
- The daily page for 13 Dec: `docs/day/2026-12-13.md`, the six versions saved today with their
  commits, what a player gets, the open list and the honest gaps - draw calls and triangles still
  unreadable, v369 with no ACK, and two capture folders the queues name but the repo does not hold.
- The freed lock: `scripts/lock_check.py` read the two times before the holder, so a released lock
  (`HOLDER: nobody`, a dash for each time) exited 2 on its normal end state. It now reads `nobody`
  first and prints `LOCK FREE`, with a check behind it.
- Pass 146 and pass 142 on the board: one heading with BETA v378, `bcf758d` and `b5cb28b`, the
  flicker list at 0, and one honest line each on what Play showed and what was Edit only.
- The pickaxe in the register: licence CC0 1.0, sha256, Model 90558398660798, MeshPart
  135832411190704, and BUFFY as the one who placed it at `b5cb28b` - recorded first at `b7dc2eb`.
- The daily page: `docs/day/2026-12-13.md` now carries BETA v378 and pass 142, and is updated every
  pass. Draw calls and triangles are marked as not available yet, with the reason, and no number.
- The count tool narrowed: `maintain.py --write` rewrites only the one mirror line it owns, and
  `test_maintain.py` proves an old feature line and an older check line keep their number.
- The lock cannot be taken twice: `lock_check.py take --holder NAME` refuses another name and
  refuses a second take by the same one; a stale lock is taken over with a line that says so.
- Pass 143 on the board: BETA v380 with all four hashes, and the `CreatureLife` spawn bug written in
  one line so it can be found again. A heading also went to `BOARD-BOOFY.md`, so no board is silent.
- The owner's bag rule in the page and the test: the bag is `min(340, screenWidth - 24)` (296 at
  320) and every close button, on every panel, is 100 x 26. Two rows are red on the build side
  with their real numbers: a fixed 340 with no clamp, and a 44 x 44 HUD close.
- The failure sort: 5 light tests, 1 HUD light row and 8 missing headings are not this side's; the
  two bookkeeping failures (claim naming, silent board) are fixed.
- The state page for 13 Dec with passes 141 to 147, nine place versions and the hash for each - and
  the finding that `captures/p145/FLICKER-ARCHITRAVES-SHOPFRONT.md` is not on `main` at `2eac75b`.
- Pass 148 on the board: BETA v381 and W02 v31 with both hashes, and the plain line that W03 was
  not saved, so the editor rebuild must never be read as the place.
- The W03 wall in the contract: four measured bands, two far slabs rebuilt, and the one number that
  is a copy - a depth of 10 from `WallN_E`, against the owner's 18 with a measured replace.
- The six light tests rewritten to the player's own screen, each new name saying what it proves,
  with no assertion loosened and no test silenced.
- The state page for 13 Dec with v381, v31, W03 at v35 and its uncertainty, pass 145's numbers from
  the board, and 3 red tests each named with whose they are.
- The heading check, honest about history: it starts at 13 Dec 03:06, and the eight 12 Dec misses sit
  in a closed, dated list that a test holds true.
- The UI contract with a `state` column, all 16 rows `locked` and green once the build side's shared
  `CloseButton` and screen-clamped bag landed.
- A five-line `docs/START-HERE.md`, so a new reader knows `src` is ours, the place is Boofy's and the
  day page is the one link to what is true.
- Pass 149 on the board and in the page: W03 v39 and W02 v32, and the two far wall slabs' depth as
  the one number the owner's word and the place disagree on - 18 against the measured 10.
- The place-file reader pinned and proved: `scripts/setup_tools.sh` (commit `76f20ef`) installs
  `rhr` 1.0.0rc1 beside `luau-lsp` 1.70.1, and `rhr layout` on the snapshot export
  `captures/snapshots/beta-v394.rbxl` read 54 roots, 26,836 instances, 0 unreadable, 0 unmapped,
  0 name collisions, 0 class mismatches (beta-v393 the same), with the built
  `Hidden Gems.rbxlx` at 6 roots and 192 instances; exit code 2 is only "no UI to draw";
  `scripts/test/test_place_reader_pin.py` guards the pin and the snapshot record.

## NOW

**The lint work list.** The 340 `luau-lsp` findings as a named list for the build side: the 62
`LocalUnused` and 9 `LocalShadow` first, the 248 `TypeError` last, each with file, line and rule.
Started 13 Dec 2026. Blocked on nothing; the tool and the definitions file are in `.tools/`.

**The parked-item check.** `scripts/test/test_parked_items.py` fails when a mine item or a chibi
appears in DONE, NOW, NEXT or Later of any queue instead of the `PARKED` section, so the owner's
park holds by machine. Started 12 Dec 2026. Next: the weekly roll-up in NEXT 5. `scripts/lock_check.py` reads `SAVE-LOCK.md` and prints FREE, HELD or
STALE; STALE exits 1, so a name left past `EXPIRES` is a fault and not a quiet block on both
sides. Started 12 Dec 2026 at 23:24. Its first run read `LOCK STALE - held by BUFFY since 22:25,
expired at 22:45`; the build side renewed the lock for a save window, so the run now reads `LOCK
HELD - held by BUFFY until 23:50`. Next: have the check run in the daily page, and never free a
lock another side is inside. The first pass is `docs/SKILLS-HUNT.md`: three tools taken
(`luau-lsp` 1.70.1, `gltf-transform` 4.5.1, `gltfpack` 1.3) and one open gap - no place-file reader
passed, because every usable one was MPL, archived or too old. This pass re-checks the gap with the
bar held: CC0, MIT or Apache only; nothing paid; no account or key; last push inside two years; a
real CLI; run on a real repo file before it is taken. Started 12 Dec 2026.

`rhr` (roblox-headless-renderer 1.0.0rc1, Apache-2.0, no account) is taken for reading place files:
`rhr layout "projects/hidden-gems/build/Hidden Gems.rbxlx"` read 6 roots and 192 instances, 0
unreadable, 0 class mismatches, with no Studio. Pictures are not taken: the headless browser exits
127 on this VM (no `libegl1`/`libgl1`). The version is recorded in `scripts/setup_tools.sh` and the reader is proved on the snapshots; the hunt is closed in DONE.

Two results are in `docs/SKILLS-HUNT.md`. `anaminus/rbxmk` has no commit since **2023-02-14**, so it
stays rejected on staleness. `chteau/rbx-native` (MIT, commit that day) has the right CLIs,
`rbxdump` and `rbxlua`, but the v0.3.5 Linux release holds only the `rbxnative` editor - no dump
binary - and building it needs Rust, which this VM does not have. `rhr` is now pinned and proved for place-file reading on the snapshots; the hunt is closed in DONE.

## NEXT

1. **Post the lint work list**: the 340 `luau-lsp` findings as a named list on `BOARD-BUFFY.md` for
   the build side, so the triage in `plans/QUEUE-BUILD.md` has a work list, not a count.
2. **The claim-aware heading check**: while `plans/BOOFY-CLAIM.md` is open, fail on a heading whose
   first line does not name the claim.
3. **A parked-item check**: fail when a queue or a script names a mine part or a chibi outside its
   PARKED section, so the park holds by machine and not by memory.
4. **The save-commit gap**: five place versions (300, 308, 332, 365, 366) have no commit, and two
   capture folders named in the queues (`captures/p143`, `captures/p144`) are not in the repo. Give
   each save a commit or a capture file, so a version on the board can always be opened.

## PARKED - chibis, then the mine (owner's word)

**Parked by the owner, 12 Dec 2026, and nothing here is claimed by either side.** The chibis are
parked just before the mine, and all card art waits until the owner sends the new images. The mine
is parked for very last: no riser, no floating parts, no rock skirt, no seams, no cave light, no
deep halls. `mine-parked` and `chibis-parked` in `docs/STANDING-RULES.md`.

Nothing on this list is parked. This section is here so all four queue files read the same way, and
so a parked item can never be picked up here by mistake: no check, doc or script on this side names
a mine part or a chibi until the owner unparkes them.

## How to read this file

- **DONE** is a record, never re-opened without a reason in the entry.
- **NOW** holds one job. A blocked NOW goes back to NEXT with the block written beside it, and the
  next doable item becomes NOW.
- **NEXT** holds five, in order. When NOW finishes, its first item moves up in the same turn.
- Checked by `python3 scripts/queue_check.py`.
