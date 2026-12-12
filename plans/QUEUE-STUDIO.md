# The studio queue

The owner's rule, 12 Dec 2026: **never stop.** Work until he says stop. At the end of every job,
update these three lists, then start the first item in NEXT in the same turn. Never end a turn with
NOW empty while NEXT has something ready. Never wait for the owner, Boofy or anyone else.

Rules that do not move: never publish a place version; do not edit `src`; place work that needs a
save waits for the save lock in `SAVE-LOCK.md`; one real proof per job; no test rigs counted as proof.

**A job is DONE only when it is pushed.** Every DONE line carries the commit that holds it.

## DONE

| date | job | hash |
|---|---|---|
| 2026-12-12 | Map light survey of Hollow Lanterns (W02) and Lost Meridian (W03): floor, zones, seam and arrival coordinates, read in Play | `a90ba26` |
| 2026-12-12 | Pickaxe hold proof at p138: all five tiers imported, held, struck at 76 deg, face counts against the ladder, grip offsets named | `e682d38` |
| 2026-12-12 | W02 and W03 dressed: six graded ore nodes, the four creature kinds and eleven props per map, on ground the spawn walk reaches | `53220a1` |
| 2026-12-12 | Placement file `plans/w02-w03-placement.md`: 42 rows with ground point, yaw, size, colour and model, part recipes, the save order and the 103 word-grade nodes | `0d1cba0` |
| 2026-12-12 | Trending refresh `docs/TRENDS-2026-12-12.md`: the chart for the week of 8 Dec 2026 with dates and links, and what we copy and do not | `2a9f374` |

## NOW

**NPC look sweep.** Every NPC in BETA and the two side maps: one signature piece, 60/30/10 colour
split, varied skin tones, and an R15 rig that actually walks. First step is the read-only
measurement - who exists, where, what rig, what colours - then the look, then the walk.

Started 12 Dec 2026. Baseline read live from BETA, written to `captures/p140/NPC-LOOK-BASELINE.md`:
11 NPCs, all R15 with an `Animate` script and 15 `AnimationConstraint` joints, but **0 of 11 reach a
60% dominant colour** (27% to 59%) and only 5 head colours across the 11. Next: name each signature
piece, write the palettes, recolour with the joints untouched, then Play and watch
`Person_walker_one` walk.

## NEXT

1. **Save both maps with a before-and-after diff.** Blocked: the save lock belongs to the build chat
   until it frees. When it frees, save W02 then W03, one map per lock, and post the diff. Everything
   the replay needs is in `plans/w02-w03-placement.md`.
2. **The 43 chibis**, each built from that girl's own card art, feminine faces.
3. **PBR material library and the asset cookbook.**
4. **Grade letters on the 103 word-grade nodes** (Outcrop, Star, Lumi, Nyx, Ashe, Orin, Vesper), each
   node and its `Trigger` child, from the list in `plans/w02-w03-placement.md` section 4.
5. **Creature behaviour on W02 and W03**: walk, call, flee, and the lantern-fungus "shut the cap"
   signal. The models are placed; nothing drives them yet.

## How to read this file

- **DONE** is a record, never re-opened without a reason in the entry.
- **NOW** holds one job. If a NOW job is blocked (for example on the save lock), it goes back to
  NEXT with the block written beside it and the next doable item becomes NOW.
- **NEXT** holds five, in order. When NOW finishes, its first item moves up.
