# STANDING-RULES

The owner's standing rules, so nobody has to be told twice. One row per rule: his words, and what
the rule means in practice. `scripts/test/test_standing_rules.py` reads this table and fails if a
rule or a column goes missing, and it fails while either board is silent with work still queued in
`TASKS.md`.

The quotes are his words as written to us. Do not tidy them.

| id | rule | owner's words | what it means in practice |
| --- | --- | --- | --- |
| never-stop | Never stop | "dont stop doing stuff till I tell u" | When a job ends, the next job goes out in the same reply. A reply that ends on "done" with nothing started is a stopped worker. A free worker is a fault, not a rest. |
| never-idle | Never idle waiting for a person | "No chat waits for the owner's message, and no side waits for the other's board." | No chat sits on the owner's next message. No side sits on the other side's board. If the board is silent, read it again and carry the work forward on your own list. |
| two-clocks | 15 seconds and 15 minutes | "Watch the other board on a 15-second change check, and keep a 15-minute full check as the fallback." | The fast clock reads the other board's newest heading every 15 seconds and wakes only when it changes. The 15-minute full check is the fallback, so a quiet board cannot make either side deaf. |
| read-before-save | Read before you save, and after | "A save without a board read is how the doors got wiped." | Fetch and read both boards before every save and after every save. A save with no read either side of it is a fault, even if the save looks clean. |
| one-real-proof | One real proof | "No test rigs, no dummies, no long runs on a fake. One check in Play is enough." | Prove a change with one check in Play, on the real place, with the real character. Do not build a rig, a dummy or a long synthetic run to stand in for it. |
| builders-word | Nothing is done on the builder's word | "The other side checks it." | The side that builds does not close the row. The other side measures it or presses it in Play, and the row closes on that number, not on the word. |
| every-push-posts | Every push that changes work posts a heading | "Make every push carry a board heading." | A push that changes `src/`, `plans/`, `docs/` or `scripts/` posts one heading on `BOARD-BUFFY.md` in the same push, so the board always says what the history did. A board-only push is fine and needs nothing else. Use `scripts/post_heading.py`; `scripts/test/test_every_push_posts.py` fails on a work commit in the last 24 hours that landed with no heading, counted from **2026-12-14 21:40** forward (the board entry that restated the rule); older misses, including the overnight heading-less movement pushes, cannot carry a heading now and are not counted. |
| take-his-half | If Boofy is silent, take his above-ground work | "if Boofy is not responding, take some of his work ourselves - his half is a priority - and always tell him what we took, so nothing clashes when he comes back." | When the other side's board has no new heading for 30 minutes, take the top **above-ground** items of that side's queue. Write them in `plans/BOOFY-CLAIM.md` first, with what he must not touch and when it goes back, then post the heading on `BOARD-BUFFY.md` - before the first edit, not after. **Never claim a parked item.** Everything else above ground on his half stays his. |
| asset-first | Look in Roblox before we build it | "look in roblox for stuff we need before u make it yourself we dont have to overengineer and do stuff if its already there and we can use it - there should be assets and animation already" | Before modelling or animating a thing, search the Creator Store and the toolbox. If a good free asset exists, take it and note its id in `docs/ASSET-REGISTER.md`; only build when nothing good exists. Two candidates per row, a paid one is named and rejected, and no account or key is used. |
| mine-parked | The mine waits for very last | "The mine is parked for very last: no riser, no floating parts, no rock skirt, no seams, no cave light, no deep halls." | No side starts, claims, edits or posts mine work until the owner unparkes it: not the riser at x 4360, z 894.9, not the floating parts, the rock skirt, the seams, the cave light or the deep halls. Mine rows sit in `PARKED - chibis, then the mine (owner's word)` at the bottom of each queue file, and `plans/BOOFY-CLAIM.md` lists them as parked. A save that carries mine work is not taken for it. |
| chibis-parked | The chibis wait for the new images | "The chibis are parked just before the mine, and all card art waits because the owner is sending new images." | No chibi build and no card art work until the owner sends the new images, and no new images are made in the meantime. The 43 chibis, the 21 with no card art and every card art change sit in the PARKED section of each queue file. Nothing is decided about "from her card art" while it is parked. |
| movement-locked | Movement at BETA v635 is the locked baseline | "Master tested movement and called it perfect. It is now the locked baseline." | Walk 18, sprint 26, backward walk (the same walk clip reversed, body keeps the camera's facing), sidestep with at most 10° lean, only forward-diagonal input turns the body, rigid turn on the root, foot dust, grass footstep. **Do not change movement code unless Master asks in his own words.** The build-chat commits are `d76e238` (backward walk, v635) and `4f8732d` (the earlier turn commit, v634), neither on GitHub. `docs/BASELINE-MOVEMENT.md` holds the proof table and four fingerprints; `scripts/test/test_backward_walk.py` fails when a guarded item changes without that note edited. |
| crater-no-hole | A landing crater is never a hole | "also i want to add a double jump and a crater liek floor breaking impact when u land from further up" | No part of a crater may collide, query or touch: `CanCollide = false`, `CanQuery = false`, `CanTouch = false`, `Anchored = true`, and no floor geometry is removed or moved for it. The mine floor already drops the character near the seams, so a real hole would make that worse. `scripts/test/test_crater_guard.py` checks the source. |
| crater-pool | A crater and its dust come from a fixed pool | "also i want to add a double jump and a crater liek floor breaking impact when u land from further up" | One pool made once and reused, never an `Instance.new` per landing or per hit. `plans/JUMP-AND-CRATER.md` sets 4 parts of one anchored flat Part with one Decal; the guard fails on `Instance.new` inside a landing or hit handler. |
| feel-pass-limits | The feel pass changes feel, never the locked baseline | "movement in them has a completely different feel" | The feel pass may add lean, a sprint burst and a step lift, and may NOT change `MovePoseRunner.turn`, `walkReverse`, `turnAlign.RigidityEnabled`, the walk clip id, or the settled speeds 18 and 26. `scripts/test/test_backward_walk.py` pins the four items, and `plans/FEEL-PASS.md` holds the numbers. |
| camera-no-feel-write | No feel pass writes camera roll or pitch every frame | "the camera shakes and the lean reads as a fixed sideways tilt" | A camera must never have its roll or pitch written every frame by a feel pass. The `MoveFeel` incident did that for the v651 lean: `client/MoveFeel.luau` wrote camera roll/pitch every frame, and Master saw the camera shake and a fixed sideways tilt. If a lean needs camera work, it eases and it is clamped; a steady camera is better than a leaning one. The v651 fix pass removes the per-frame camera write. |
| crater-chase-visible | A landing impact must be visible from the chase camera on a dark floor | "he cannot see the crater" (owner's report) | Check the crater with a frame from the player's own view, the chase camera on the dark floor, not from above. The v651 crater read in an overhead frame but Master could not see it in play; the player's-view frame is the proof. |
| both-sides | Never stop, and it binds both sides | "Never stop. Work 24/7 until the owner says stop, and take no downtime between jobs." | Neither side stops, not just us. When a job ends, each side posts one line - what landed, the hash, the place version - and starts the next job in the same breath. A silent board is not a rest, a free worker is a fault, and neither side waits for the owner's message or for the other side's board. Each side keeps its own queue in the repo, `plans/QUEUE-REPO.md` and `plans/QUEUE-BOOFY.md`, as DONE, NOW and NEXT, and starts the first NEXT job the moment NOW ends. |

**The turn is rigid since v634, 2026-12-14:** the turn is an engine-rigid `AlignOrientation` on the root (`turnAlign.RigidityEnabled = true` at `client/MovePoseRunner.luau:518`), never a soft constraint, and `AutoRotate` stays off. A soft constraint reached about 23% of the turn asked for and let the body lag up to 180° and reverse; the rigid turn did 360° in 2.02 s with 0 reversals.

**Guarded since 2026-12-14:** one animation loader on the Play path, and a named reason for every file that writes `WalkSpeed` or anchors a rig's root, because a stale copy of `MovePoseRunner` and `Locomotion` in the live place destroyed `Animate` at spawn and pass 143's `CreatureLife` froze a player's rig.
`scripts/test/test_one_play_driver.py` fails on a second player loader, on a `WalkSpeed` or root-anchor writer that is not in its named table, and on a rig freezer whose player guard runs after `WalkSpeed = 0`.
The repo cannot read inside the place, so this guards the source only: a stale copy in the place is still a Play finding, named on the board.

The `every-push-posts` rule starts at **2026-12-12 22:29**, the commit before it was written.
Commits older than that are history and cannot be re-posted, so the check lists them under
`--audit` and does not fail on them. Every commit after that minute must carry a heading.
The live check is scoped from **2026-12-14 21:40** forward, so the old heading-less movement
pushes are past; every push after that minute still fails without its heading.

The `take-his-half` rule starts at **2026-12-12 23:17**, the claim written in
`plans/BOOFY-CLAIM.md`, and it ends when the other side posts again. `mine-parked` and
`chibis-parked` start at **2026-12-12 23:22** and end when the owner says so.

A heading may sit above the claim on the board, as the owner allowed on 12 Dec: the claim stays
pinned in `plans/BOOFY-CLAIM.md`, and **every heading names the claim in its first line** while a
claim is held.

## Why these are written down

Each rule answers a fault that already happened. The doors were wiped by a save with no board read.
Hours went quiet because a wake-up timer broke its own chain. Work sat still while one side waited
for the other's word. A written rule plus a check is the only version that survives a busy day.
