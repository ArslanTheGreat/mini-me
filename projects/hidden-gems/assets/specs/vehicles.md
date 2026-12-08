# Wilds Garage vehicles

Runtime: `src/server/VehicleBay.luau` with numbers from `src/shared/Vehicles.luau`. The garage
is at **X −46, Z 74**, on its own anchored apron clear of the Cinder gate at **X 28, Z 72**.
Vehicles are server-spawned, server-driven and owner-scoped; the garage does not hand out a
free machine from a client signal.

## Shared contract

- Chassis pivot: centre of the **Chassis** part, `clearance + 0.4` studs above the apron.
  The build lifts the whole machine by the **0.55-stud** apron surface first, so wheels start
  on the pad instead of inside it.
- Chassis collides; seat is welded; wheels are hinged to the chassis; no client network owner
  writes the chassis velocity. A wheel is a Roblox cylinder with its local **X** axle across
  the chassis. Springs use `MinLength 0.2`, `FreeLength = clearance − 0.8`, and
  `MaxLength = FreeLength + 0.4` so the rest length matches the real axle gap.
- Driver control is read from `VehicleSeat.ThrottleFloat` and `SteerFloat` through the
  per-vehicle deadzone in `Vehicles.drive_command`.
- Idle cleanup: 180 s after the last occupant leaves; never while seated.
- Three views are front (+Z), side (+X), top (+Y).

## Buggy — Dune Buggy (Lv 1)

- Chassis **7.5 × 2.2 × 12.0**; body centre `(0, 3.0, 0)`.
- Wheels **2.4 × 1.1 × 2.4** at `(±4, 1.2, ±4)`; hinge motor torque **90,000**; spring
  free length **0.6**, stiffness **110**, damping **14**, max force **50,000**.
- Two seats: drive `(0, 4.4, +2.0)`, passenger `(0, 4.4, −1.5)`.
- Seven points: front bumper `(0, 3.0, +6.0)`, rear bumper `(0, 3.0, −6.0)`, left/right wheel
  contact `(±4, 0, 0)`, seat centre `(0, 4.4, +2.0)`, roof line `(0, 5.3, 0)`, exhaust
  `(0, 2.8, −6.2)`.
- Accent **#FFB45C**; cargo rack welded to the rear. Max speed from `Vehicles`; reverse
  and turn speed are separate, so braking is readable.

## Hover Skiff — Glass Skiff (Lv 4)

- Chassis **7.5 × 1.2 × 12.0**; no wheels; four thrusters **1.6 × 0.5 × 1.6** at
  `(±3, 2.2, ±3)`; two seats at `(0, 3.5, +2.0)` and `(0, 3.5, −1.5)`.
- Seven points: nose `(0, 3.0, +6.0)`, tail `(0, 3.0, −6.0)`, four thruster lights, seat
  centre `(0, 4.3, +2.0)`, underside clearance `(0, 1.5, 0)`.
- Hover spring is a server raycast: target floor **+5 studs**, vertical correction clamped
  **±6**, no wheel hinges. Accent **#64EED6**.
- It skims terrain, so the model must not have a lower collision lip; keep the lowest
  collidable point at the chassis bottom.

## Drill Rig — Core Rig (Lv 7)

- Chassis **7.5 × 2.2 × 12.0**; six wheels at `(±4, 1.2 above the apron top, +4/0/−4)`;
  all six use the same 2.4 diameter, a **240,000** hinge torque and a 2.4-stud spring rest
  length. Spring stiffness **180**; one drive seat.
- Seven points: front bumper, rear bumper, six wheel contacts, drill mast `(0, 5.2, +4.8)`,
  seat, exhaust stack, counterweight `(0, 2.8, −6.2)`.
- Accent **#FF6A4A**. The rig is deliberately slower and heavier; it is the only vehicle
  that can tow a full cargo rack without the hover correction.
- No separate drill behavior is wired to the rig; the tool ladder owns mining. The rig is a
  traversal machine, not a free second reward path.

## Hero view

Three-quarter front-left, wheels or thrusters visible under the chassis and the accent
bar catching the garage beacon. The Hero read is a low, wide chassis with a bright
accent stripe; the driver seat must be visible above the body line.

## Turnaround view

| View | Buggy | Skiff | Rig |
| --- | --- | --- | --- |
| Front (+Z) | 8.2 wide, 2.2 body | 8.2 wide, 1.2 body | 8.2 wide, 2.2 body |
| Side (+X) | 12.0 long, 2.4 wheels | 12.0 long, 1.6 clearance | 12.0 long, 2.4 × 6 wheels |
| Top (+Y) | 8.2 × 12.0, two seats | 8.2 × 12.0, four thrusters | 8.2 × 12.0, six wheel mounts |

## Exploded structural view

The chassis is the single root. Accent bar, cargo rack, roll cage, tail light, seats and
wheels/thrusters are direct children or welded decorations. The six rig wheels are three
mirrored axle pairs; the buggy and skiff each get four.

## Seven-point numerical build

1. **Overview** — `Vehicle_Buggy` **8.2 × 4.4 × 12.0**, `Vehicle_Skiff`
   **8.2 × 2.2 × 12.0**, `Vehicle_Rig` **8.2 × 7.2 × 12.0** studs. Chassis pivot sits
   `clearance + 0.4` studs above the apron.
2. **Proportions** — chassis **52%**, roll cage/cargo **18%**, wheels/thrusters **24%**,
   seats and trim **6%** of the silhouette.
3. **Parts** — buggy **11 BaseParts** (chassis, accent, rack, cage, tail, 2 seats, 4
   wheels); skiff **11** (chassis, accent, rack, cage, tail, 2 seats, 4 thrusters); rig
   **12** (same frame, 1 seat, 6 wheels).
4. **Palette** — structure `#2C3842` Metal; trim `#48525A` DiamondPlate; tyre
   `#191C20` Rubber; accents buggy `#FFBE5C`, skiff `#60EEE0`, rig `#FF704E` Neon.
5. **Emissive** — one accent bar, one tail light and one PointLight per buggy/skiff;
   four skiff thruster lights at range 9, brightness 1.2.
6. **Articulation** — one `HingeConstraint` per wheel, motor torque 90,000 (240,000 on
   the rig); non-hover vehicles add one `SpringConstraint` per corner at stiffness
   110/180, damping 14, travel from 0.2 studs to `rest + 0.4` (2.2 buggy, 2.8 rig).
   Seats and cage are welded.
7. **Conflict rule** — the Hero view fixes the accent line and seat height; a turnaround
   wheel count or exploded offset that disagrees is overridden.

## Collision and LOD

- All decorative parts are welded to the chassis and `CanCollide = false`.
- Wheel parts collide with terrain only; they do not collide with the chassis.
- LOD: full model inside 80 studs; chassis + seat + wheels outside. Do not despawn the seat.
- A vehicle never persists across a server restart; the garage is a session machine.
