# The studio queue

The owner's rule, 12 Dec 2026: **never stop.** Work until he says stop. At the end of every job,
update these three lists, then start the first item in NEXT in the same turn. Never end a turn with
NOW empty while NEXT has something ready. Never wait for the owner, Boofy or anyone else.

Rules that do not move: never publish a place version; do not edit `src`; place work that needs a
save waits for the save lock in `SAVE-LOCK.md` and passes `scripts/save_gate.py`; one real proof per
job; no test rigs counted as proof. The owner's standing rules are one row each in
`docs/STANDING-RULES.md` - read them there, this file does not copy them.

**A job is DONE only when it is pushed.** Every DONE line carries the commit that holds it.

## DONE

| date | job | hash |
|---|---|---|
| 2026-12-12 | Map light survey of Hollow Lanterns (W02) and Lost Meridian (W03): floor, zones, seam and arrival coordinates, read in Play | `a90ba26` |
| 2026-12-12 | Pickaxe hold proof at p138: all five tiers imported, held, struck at 76 deg, face counts against the ladder, grip offsets named | `e682d38` |
| 2026-12-12 | W02 and W03 dressed: six graded ore nodes, the four creature kinds and eleven props per map, on ground the spawn walk reaches | `53220a1` |
| 2026-12-12 | Placement file `plans/w02-w03-placement.md`: 42 rows with ground point, yaw, size, colour and model, part recipes, the save order and the 103 word-grade nodes | `0d1cba0` |
| 2026-12-12 | Trending refresh `docs/TRENDS-2026-12-12.md`: the chart for the week of 8 Dec 2026 with dates and links, and what we copy and do not | `2a9f374` |
| 2026-12-12 | NPC look sweep: the 11 people of BETA in six family palettes at 60/30/10, 11 skin tones, one signature piece each. **11 of 11 at 60%+**, 11 head colours, joints and walk untouched, `Person_walker_one` moves 10.11 studs in 2.5 s. Stills and the dresser data are in the repo | `captures/p140/NPC-LOOK.md`, `plans/npc-look-p140.luau` |

## NOW

**The 43 chibis**, each built from that girl's own card art, with a feminine face.

Started 12 Dec 2026. First step done, the art audit: `src/shared/CardArt.luau` names all 43 girls
and `CardArtIds` fills **22 of 43 with a painted picture**; the other 21 cards are drawn from the
roster row. `src/shared/Chibi.luau` (pass 105) builds every chibi from the roster row alone, so a
chibi is not yet tied to her picture. Next: list the 22 with art and the 21 without, then read
`Chibi.luau` and decide what "from her card art" means for each group.

## Carried forward from the NPC look sweep

The look is proven in Play but **not in the place**: the 11 people are built at runtime, so the
colours vanish on stop and nothing was saved (no save, by the rules). `plans/npc-look-p140.luau`
holds the palettes, skins and signature pieces in the shape of the `TownDresser.luau` `DRESS` table.
Whoever owns `src` folds it in; it is NEXT item 2.

## NEXT

1. **Save both maps with a before-and-after diff.** Blocked: the save lock belongs to the build chat
   until it frees. When it frees, save W02 then W03, one map per lock, and post the diff. Everything
   the replay needs is in `plans/w02-w03-placement.md`.
2. **Fold the p140 NPC look into `src/server/TownDresser.luau`**, so it survives a restart. Data and
   numbers are ready in `plans/npc-look-p140.luau` and `captures/p140/NPC-LOOK.md`. Needs the chat
   that owns `src`.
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
