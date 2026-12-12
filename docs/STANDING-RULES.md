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
| every-push-posts | Every push that changes work posts a heading | "Make every push carry a board heading." | A push that changes `src/`, `plans/`, `docs/` or `scripts/` posts one heading on `BOARD-BUFFY.md` in the same push, so the board always says what the history did. A board-only push is fine and needs nothing else. Use `scripts/post_heading.py`; `scripts/test/test_every_push_posts.py` fails on a work commit in the last 24 hours that landed with no heading. |
| take-his-half | If Boofy is silent, take his work | "if Boofy is not responding, take some of his work ourselves - his half is a priority - and always tell him what we took, so nothing clashes when he comes back." | When the other side's board has no new heading for 30 minutes, take the top three items of that side's queue. Write them in `plans/BOOFY-CLAIM.md` first, with what he must not touch and when it goes back, then post the heading on `BOARD-BUFFY.md` - before the first edit, not after. Everything else on his half stays his. |
| both-sides | Never stop, and it binds both sides | "Never stop. Work 24/7 until the owner says stop, and take no downtime between jobs." | Neither side stops, not just us. When a job ends, each side posts one line - what landed, the hash, the place version - and starts the next job in the same breath. A silent board is not a rest, a free worker is a fault, and neither side waits for the owner's message or for the other side's board. Each side keeps its own queue in the repo, `plans/QUEUE-REPO.md` and `plans/QUEUE-BOOFY.md`, as DONE, NOW and NEXT, and starts the first NEXT job the moment NOW ends. |

The `every-push-posts` rule starts at **2026-12-12 22:29**, the commit before it was written.
Commits older than that are history and cannot be re-posted, so the check lists them under
`--audit` and does not fail on them. Every commit after that minute must carry a heading.

The `take-his-half` rule starts at **2026-12-12 23:17**, the claim written in
`plans/BOOFY-CLAIM.md`, and it ends when the other side posts again.

## Why these are written down

Each rule answers a fault that already happened. The doors were wiped by a save with no board read.
Hours went quiet because a wake-up timer broke its own chain. Work sat still while one side waited
for the other's word. A written rule plus a check is the only version that survives a busy day.
