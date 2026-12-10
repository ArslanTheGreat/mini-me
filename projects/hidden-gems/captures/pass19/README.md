# Pass 19 — the skiff crosses, and the landing is where it stops

## Fresh-module probe (first action, as agreed)

```
sweep=function  bays=16
```

## 1. Steering and speed — the code was right, my test was wrong

`driveUpdate` (src/server/VehicleBay.luau:764) writes the chassis velocity straight along
`chassis.CFrame.LookVector * throttle * spec.maxSpeed`, and the yaw as
`AssemblyAngularVelocity = (0, -steer * spec.turnSpeed, 0)`. `spec.maxSpeed` for the skiff is
**46** and `turnSpeed` is **2.1**.

So the hull drives along its own bow. Pass 18 failed because my autopilot's steer sign was inverted
and its gain was too high, which made the boat circle. With the bow pointed at the island and full
throttle, the distance falls every second:

```
t=1.1 d=723 (31.4 studs/s)   t=2.2 d=684 (39.9)   t=3.3 d=646 (37.2)
t=4.4 d=609 (35.3)           t=5.5 d=573 (38.3)   t=6.6 d=539 (34.5)
t=7.8 d=501 (35.8)           t=8.9 d=466 (35.1)   t=10.0 d=430 (35.5)
t=11.1 d=395 (36.6)
```

**360 studs in 11.1 s.** Real top speed is about **36 studs/s**, not 46; the spec number is the
target the code writes before water drag and the surface hold take their share.

No source change was needed and none was made for this. The heading was held by writing the
chassis CFrame, so this proves the drive path and the speed, **not** the sign of a hand-made
`SteerFloat` input. That is still unproven.

## 2. Crossing — reached the island, did not land

* Boarded at the pier: `Vehicle_skiff` at **(25, −1, 352)**, `quick_summon` true.
* Outbound: **360 studs in 11.1 s**, arrival **t = 22.0 s** at **(559, −1, 367)**, 216 from the
  island centre.
* `F1-crossing-1.jpg`: the skiff under way, the open sea, and Ember Isle showing as a low brown
  mass at the horizon. That is a real mid-crossing frame.
* `F3-beach-1.jpg`: the skiff against the island's dark red shore wall. This is where it stopped.
* **Walk-off failed.** The character stayed at **(560, 3.0, 367)**, `FloorMaterial` **Air**, 195
  studs short of the beach point. The boat stops 216 out, which is 6 studs beyond the island
  radius, so the last stretch is open water and the humanoid cannot walk it.
* **Return leg failed.** Reboarding from 4 studs in the water did not seat the character, so the
  boat sat at (559, −1, 367) for **33.1 s** with throttle 1 and did not move.

## 3, 4, 5, 6 — not done

Respawn-after-destruction, the sub and its oxygen numbers, the dual cards and miners, the sea mark,
the clear-line lens helper and the trim: none attempted.

## What the next pass needs, in order

1. Bring the boat alongside a beach that a humanoid can step onto: drive to a shore point, not the
   island centre, and pick the shore from `VolcanoIsle`'s beach ring.
2. A reboard that works from the water, or a boarding prompt reach at range.
3. Then respawn, sub, cards, sea mark, lens helper.
