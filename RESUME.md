# RESUME — where the work stands

## PARKED: the boats (passes 16–24)

* `VehicleBay` now owns pads properly: every `GaragePad_<vehicle>` part carries its own
  `ProximityPrompt` and spawns onto itself, and `quick_summon` scans the workspace at call time.
  That part is proven live.
* `launch_point(pad)` steps seaward 2 studs at a time to 60 and launches a hull only where the
  downward ray finds sea, else the pad refuses. That is proven: with no water in reach the summon
  returns false and nothing spawns.
* **The open defect:** `GaragePad_skiff` sits at **(−120, 0, 98)**, which is **more than 60 studs
  from water**. The pads must move to the harbour water edge. That is the next boat commit.
* After the pad move: launch proof (water under the hull, three consecutive seconds at 30+ studs/s),
  then the crossing, the landing on `BeachPier`, the reboard, the return leg, and the **owed frame**
  of the player standing on the Ember Isle pier with the volcano behind.
* Still owed after that: respawn-after-destruction, sub oxygen numbers, dual 3D cards and live
  miners, the pier sea mark, the clear-line lens helper, hut and market trim.

## ACTIVE: the BETA merge (pass 24 onward)

The place on the bridge is `hiddengems_m0` (103313615111046): the full Hidden Gems script tree plus a
hand-placed mine hub. The capture lives in `projects/hidden-gems-beta/extracted/`, the plan in
`projects/hidden-gems-beta/REPORT.md`. Next step is world data first: turn the capture into a
versioned builder.

## Pass 25 update

* **Done and proven:** `HubMap.luau` rebuilds the BETA hub exactly (69 parts, sample distance 0.0000)
  and `Boot` places it at **(0, 0.5, 240)** on the coast.
* **Open:** `quick_summon` returns false at the harbour pads too, so no hull spawns and the launch
  proof is still owed. Probe the seaward ray at steps 4/20/40/60 from `GaragePad_skiff` at
  (22, −1, 314) first.
* **Not started:** cavern tiers 1–3, hub material pass, mining-loop wiring.

## Pass 26 update — cavern

* **Built:** `Cavern.luau` — shaft, three tiers, one pocket per tier, 900 s reset. Proven live:
  floors −33/−75/−117, seams 13/16/20, one pocket wall each, rock families and light levels per row.
* **Working:** `open_pocket` opens a pocket wall, lights 5 seams to brightness 6 / range 40;
  `reset` restored 51 states.
* **Broken:** walking into it. The descent beam does not meet the tier floors, so a humanoid stays on
  the hub floor. Fix: real stairs or a flush ramp, and the shaft must sit inside the hub floor slab.
* **Not done:** material pass, mining-loop wiring, 30-second proof, boat water probe.
