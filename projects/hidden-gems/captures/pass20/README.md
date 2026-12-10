# Pass 20 — pier and swim-board shipped, the docking run broke on the test rig

## What shipped (repo, build gate ok)

1. **A timber pier on Ember Isle.** `BeachPier`, 30 studs long and 12 wide, `WoodPlanks`, at
   offset 258 from the centre on the harbour bearing, six rope posts at offsets 240, 252, 264, and a
   sand `BeachRamp` from the ledge down to the beach at offset 222. The isle also publishes
   `PierEnd` as an attribute so a driver or a test can aim at it.
2. **A swimmer can board.** In `driveUpdate`, an empty water or sub seat now seats any live player
   whose root is within 14 studs, so standing in water beside the hull gets you in. That was the
   failure that stranded the character in pass 19.

## What the live session showed

* Both modules took the new source: `VolcanoIsle 29289`, `VehicleBay 45567`.
* **The pier is in the built world.** `beachPier=true` and
  `PierEnd = (529.0, 0.6, 254.6)`. So the committed builder ran.
* `Bay.sweep_bays()` reports **0** bays from the startup sweep, and every summon in this session
  therefore needed an explicit `sweep_bays()` first. The startup sweep that worked through a
  fresh module in pass 18 does not run in time here. That is a real defect, not a test artefact.
* The drive test then failed twice on the test rig:
  * `HumanoidRootPart is not a valid member of Model "Mundane_Lion"` — the character handle
    resolved to a wildlife model.
  * After fixing the player lookup, `seat:Sit(hum)` reported **did not seat**, so the boat never
    moved.

**Nothing was driven. No docking, no step-off, no walk ashore, no return leg, no frames kept.**

## 3 to 6 — not done

Respawn-after-destruction, the sub and its oxygen numbers, the dual cards and miners, the sea mark,
the clear-line lens helper and the trim: none attempted.

## Next pass, first three actions

1. Find why the player's `Character` can resolve to `Mundane_Lion`, and make the harness hold the
   real humanoid before any boat work.
2. Fix the startup bay sweep so it runs after the world is built and `sweep_bays()` is not needed
   by hand.
3. Then dock, step off, walk ashore, reboard, come home, with frames.
