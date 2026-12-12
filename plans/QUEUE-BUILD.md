# QUEUE-BUILD - the build side's list

The build side owns `src` in `projects/hidden-gems-beta`: the code that runs in BETA. It does not
edit a map by hand and does not edit the two new maps. The owner's rule, 12 Dec 2026: **never
stop** - work until he says stop, and start the first NEXT job the moment NOW finishes.

The rules that do not move are one row each in `docs/STANDING-RULES.md`: never-stop, never-idle,
two-clocks, read-before-save, one-real-proof, builders-word, both-sides, every-push-posts. Read
them there; this file does not copy them. Never publish a place version. A save needs the lock in
`SAVE-LOCK.md` and a pass through `scripts/save_gate.py`.

**A job is DONE only when it is pushed.** Every DONE line carries the commit that holds it.

## DONE

| date | job | hash |
|---|---|---|
| 2026-12-12 | Pass 139: the mine reads. `HG_HoleGrid` false floors gone (0 slabs inside the mine), one ceiling slab per tier, three named light areas with a 0.4 s fade, `GradeTag` on all 52 seams, two buried lanterns taken out. Saved BETA v356, not published | `151ec4d` |
| 2026-12-12 | The bag is built closed and the boot read fills it hidden, so no raw item name shows at start | `b5ff4ce` |
| 2026-12-12 | Pass 137: our own swing arc on the grip weld, and no strike without a pickaxe in hand | `7d09a34` |
| 2026-12-12 | Pass 132-135 written back to `src`, including the four road blockers: travel doors 8.00 clear, `Portal step` 0.30, mine mouth headroom 7.35, `Doors.start()` adopts a door that already exists | `cda8b36` |
| 2026-12-12 | The place contract locked (`docs/PLACE-CONTRACT.md`) and the bag and pickaxe rows of the UI contract green | `7f6196f`, `2681121` |
| 2026-12-12 | Pass 140: the arm swings. The `RightShoulder` AnimationConstraint carries the arc, written in `PreSimulation` (the only phase that holds: -70 deg lifts the hand from y -0.954 to +0.549 in torso space there, 0.000 from RenderStepped or Heartbeat). The `RightGrip` weld stays at rest so the tool cannot float. Ten swings: hand 0.806 before and after, drift 0.493 deg, windup 74.08 deg, contact 84.03 deg | `6ce1848` |

## NOW

**Creature behaviour on W02 and W03**: walk, call, flee, and the lantern-fungus "shut the cap"
signal. The four creature kinds are placed and nothing drives them yet. Started 12 Dec 2026, right
after pass 140. Walk is in and measured: 6 of 7 creatures moved in 3 s (beetle 5.20 studs, moths 2.48-6.37,
bats 13.68 each). The lion did not move - it is a jointed rig, and `Model:PivotTo` cannot slide it
past its joints; its flee fired but the body stayed. Next: the lion's walk, then the call and the cap.

## NEXT

1. **Fold the p140 NPC look into `src/server/TownDresser.luau`** so the look survives a restart. Data in `plans/npc-look-p140.luau`; nothing was saved, so a restart throws it away.
2. **Reconcile `Config.nodes` with the place's 23 ore nodes.** The place count and the code table
   must agree before grade letters can land, and W03 has no node in one of the two lists.
3. **Triage the 340 `luau-lsp` findings**: 62 `LocalUnused` and 9 `LocalShadow` first, the 248
   `TypeError` last. The command and the counts are in `docs/SKILLS-HUNT.md`.
4. **Rejoin persistence**: the DataStore path is written and guarded but has never run, because
   Studio refuses API access. Prove it on a published test place, or record why it cannot run.
5. **Draw calls and triangles**: the honest number is one minute of the owner's phone with the
   performance overlay. Until then part count and render memory are what we have.
## PARKED - chibis, then the mine (owner's word)

**Parked by the owner, 12 Dec 2026, and nothing here is claimed by either side.** The chibis are
parked just before the mine, and all card art waits until the owner sends the new images. The mine
is parked for very last: no seams, no cave light, no deep halls. `mine-parked` and `chibis-parked`
in `docs/STANDING-RULES.md`.

- The 21 chibis with no card art: `src/shared/CardArt.luau` names 22 of 43 girls with a picture.
  What "built from her card art" means for the other 21 waits for the new images.
- The 43 chibis and every card art change.
- Mine light work after pass 139: cave light, the deep halls, the seams inside the mine.
  Pass 139 stays as DONE above; it is a record, not work in hand.

## How to read this file

- **DONE** is a record, never re-opened without a reason in the entry.
- **NOW** holds one job. A blocked NOW goes back to NEXT with the block written beside it, and the
  next doable item becomes NOW.
- **NEXT** holds five, in order. When NOW finishes, its first item moves up in the same turn.
- Checked by `python3 scripts/queue_check.py`: a missing file, a missing list, an empty NOW beside
  a full NEXT, or a missing link to the rules fails the check.
