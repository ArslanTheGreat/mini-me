# NPC look sweep - baseline, 12 Dec 2026

Read live from BETA, place `ad08a4a4-b86f-4ad8-9203-de108bdc0a36`, in **Play mode, server data
model** (the Edit data model was busy, so this is a read of the running game). Nothing was changed.
Player characters were excluded by `Players:GetPlayerFromCharacter`.

**11 NPCs exist. All 11 are R15 with a Humanoid, an `Animate` script and 15
`AnimationConstraint` joints**, so the rig is there. What is not there is the look.

| NPC | folder | pivot x, y, z | parts | colour split (by part volume) |
|---|---|---|---|---|
| `Girl_miner` | DeepWellGirls | 4231.0, 2.9, 807.0 | 23 | #D6C9B0 59% / #604630 18% / #84827C 14% |
| `Girl_fighter` | DeepWellGirls | 4249.0, 3.2, 807.0 | 21 | #7E5E40 55% / #9E8C74 24% / #D6C9B0 12% |
| `Person_shopkeeper` | TownFolk | 4232.0, 6.1, 791.0 | 25 | #604630 42% / #96745C 30% / #A3A2A5 18% |
| `Person_queue_one` | TownFolk | 4222.0, 5.8, 796.0 | 22 | #B28E70 31% / #604630 24% / #7E5E40 17% |
| `Person_queue_two` | TownFolk | 4222.0, 6.2, 800.0 | 24 | #705240 30% / #604630 24% / #9E8C74 18% |
| `Person_well_keeper` | TownFolk | 4190.5, 12.4, 776.0 | 24 | #604630 41% / #96745C 28% / #A3A2A5 17% |
| `Person_smith` | TownFolk | 4180.0, 6.3, 800.0 | 27 | #705240 29% / #604630 25% / #262228 18% |
| `Person_walker_one` | TownFolk | 4099.2, 2.9, 788.3 | 24 | #96745C 30% / #604630 24% / #7E5E40 18% |
| `Person_walker_two` | TownFolk | 4060.9, 3.1, 785.6 | 24 | #B28E70 31% / #604630 24% / #84827C 18% |
| `Person_sweeper` | TownFolk | 4214.5, 5.7, 803.5 | 25 | #604630 42% / #96745C 32% / #A3A2A5 18% |
| `Person_sitter` | TownFolk | 4210.0, 4.7, 795.0 | 24 | #705240 27% / #604630 21% / #D6C9B0 15% |

## The gap against the brief

| the brief | now | gap |
|---|---|---|
| **60/30/10 colour split** | dominant share runs **27% to 59%**. **0 of 11** reach 60% | every NPC needs a base colour that owns about 60% of its volume, one support colour near 30%, one accent near 10% |
| **varied skin** | 5 head colours across 11 people: #84827C, #D6C9B0, #96745C, #B28E70, #705240 | all five sit in one warm beige-to-brown band. Needs a wider spread and a deliberate pairing of skin to clothing |
| **one signature piece each** | not measured yet - the sweep measures accessories next | every NPC needs one part you can name from 20 studs: a lamp, a pick, a bell, a broom |
| **R15 rig that walks** | R15 on all 11, `Animate` present, 15 `AnimationConstraint` joints, `WalkSpeed` 4.5-5 | the rig is sound; what is unproven is that the walk clip plays on each one. `Person_walker_one` and `Person_walker_two` are the two placed to walk, and they are the test case |

Two rig notes from the read: the two `DeepWellGirls` carry **0 Motor6D** and 15
`AnimationConstraint`, the nine `TownFolk` carry 1 Motor6D plus 15 `AnimationConstraint`. A recolor
must not add or remove joints, or the walk breaks.

## Order of work for the rest of this job

1. Read each NPC's non-body parts (hats, tools, props) so the signature piece is named, not guessed.
2. Pick the signature piece per NPC and the 60/30/10 palette per NPC, written down before any edit.
3. Recolour in BETA with the joints untouched, then Play and watch `Person_walker_one` walk the
   route. One real proof: a screen capture of that walk, not a test rig.
4. Write the result back here and into the queue.

**Blocked by nothing at the moment.** The map save in NEXT item 1 still waits for the save lock.
