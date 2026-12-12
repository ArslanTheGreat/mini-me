# The mines in BETA - what is wrong, area by area

Read 12 Dec 2026 in **Play**, through the hub bridge, player `Mundane_Lion`, viewport 2554 x 1192.
Nothing was edited, nothing was saved, nothing published. The mine is rebuilt by Boot on every
Play, so every number here is from the run in which it was measured.

Method, the same in every area:

- **Parts** are `BasePart` descendants of the area's models.
- **Floating** = no other part within 4 studs under the part (a ray down 4.2 studs, plus a box
  test for parts that hold each other up).
- **Gaps** = a 3.5-stud ray grid over the area; a column with no standable floor at the area's main
  floor level, with 6 of its 8 neighbours on that level. Headroom must be 5.5 studs.
- **Clipping** = two parts from different models whose boxes overlap by more than 0.6 studs.
- **Buried lamp** = the lamp part is inside solid geometry on 4 of its 6 sides within 2.5 studs.
  **Dark lamp** = `Enabled` false or `Brightness` below 0.5.
- **Seam reachable** = a standable floor point within 6 studs of the seam at its own base level.
- **Sunk** = how much of the seam is below the floor the player stands on (floor height minus the
  seam's lowest point). A seam 7.5 studs tall with 6.9 sunk shows a 0.6-stud nub.

---

## A1. The sunlit ledge (`HG_Town_G0.F_SunlitLedge` + the 9 ledges seams)

**78 parts** (26 in the ledge shell, 52 in the seams). Bounds x 3935..4255, y -143..-77,
z 296..635. Floor at y -120 (`LedgeFloor`), bedrock at -123.

- **Floating: 1.** A seam part in `Tier1_6` at **3946.4, -100.0, 434.7**.
- **Gaps: 120 cells, 8 clusters.** All along the south wall foot at z 303: (4012,303), (3987.5,303),
  (4211.5,303), (4180,303), (4099.5,303), (4043.5,303), (4124,303), (4236,303) - 3 cells each.
  The floor there is 5.4 studs higher at -114.6, so these are the foot of the ledge wall, not a
  hole a player falls through.
- **Clipping: 170 pairs.** Worst real one: `LedgeFloor` through a `Part` at **3949.5, -120.6, 463.3**
  (4.5 studs deep).
- **Lamps: 18.** One is dead and buried: `LanternPost` at **3980.5, -105.5, 613.8** - light
  `Enabled=false`, no floor under it, rock on 4 sides.
- **Seams: 9** (`Seam_10`, `Seam_11`, `Seam_12`, `Tier1_2..7`, `Tier2_8..9`). All 9 have standable
  floor within 2.5 studs. One lamp within 6 studs, total brightness 1.2.
  - **Seam_10** at **3947, -120, 533**: 3.7 of its 8.3 studs are under the floor. The first
    standable point has no clear line to the face - the `LedgeFloor` blocks it.
  - **Seam_11** at **3947, -120, 560**: 3.8 studs sunk.
  - **Seam_12** at **3974, -120, 308**: 2.0 studs sunk.

## A2. The mine mouth and the shaft (`VillageCavern.MineMouth` + `CavernShaft`)

**125 parts.** Bounds x 4338..4385, y -120..18, z 870..1106. The mouth is a timber portal at the
surface; the shaft drops 120 studs to the tiers.

- **Floating: 0.**
- **Gaps: 1 cell.** No cluster (fewer than 2 cells at any one spot).
- **Clipping: 0 pairs.**
- **Lamps: 53** in the mouth and shaft, none buried and none off.
- Seams in this area: none.

## A3. The timber tier (`VillageCavern.Tier_timber` + 13 seams + `HG_SeamFloor`)

**178 parts.** Bounds x 4320..4377, y -36..-16, z 895..963. Walk floor `Timber floor` at -30; the
seam bases are at -33, on the lower `Floor` at -34.

- **Floating: 6.** `Fill` at **4360.0, -20.2, 930.0** (a 0.4 x 0.4 x 0.4 cube, ten studs above the
  floor), and five `Lantern` parts at y -21.4: **4373.4, -21.4, 910.0 / 922.0 / 934.0 / 946.0** and
  **4346.6, -21.4, 946.0**. None touches a post or the ceiling.
- **Gaps: 0.**
- **Clipping: 84 pairs.** Worst: `Seam lip` into `East wall` by **2.9 studs** at
  **4345.3, -32.8, 922.4**. The wall/ceiling/floor joints (2.4 studs) are the rest and are normal.
- **Lamps: 5** (plus 13 seam-core lights at 0.45 brightness inside the ore models).
- **Seams: 13.** All reachable (nearest floor 2.5). One lamp within 6 studs, brightness 0.4.
  - **Sunk 2.2 to 3.3 studs** on the east row (`Seam_timber_2, 4, 6, 8`) and 2.3 to 2.9 on the
    west row (`Seam_timber_101..105`). About 4 to 5 of 7.5 studs show.
  - **No sightline from the floor** for `Seam_timber_2, 4, 6, 8` and `102, 103, 104` - the ray
    from the first standable point hits the `Timber floor`.

## A4. The dark tier (`VillageCavern.Tier_dark` + 16 seams)

**153 parts.** Bounds x 4320..4377, y -78..-56, z 1000..1063. `Tier floor` at -62 and -68.2;
the seam bases are at -75.

- **Floating: 0.**
- **Gaps: 0.**
- **Clipping: 40 pairs**, all wall/ceiling joints of 2.4 studs. `Pocket jamb` into `Wall` by 1.6 at
  **4344.6, -69.5, 1038.0**.
- **Lamps: 6** for 16 seams. All seam cores are lit at 0.45.
- **Seams: 16.** All reachable. One lamp within 6 studs at 0.4 brightness.
  - **The east row is buried: `Seam_dark_8` 6.9 studs sunk (4372, -68, 1041), `_6` 6.4 (1032),
    `_4` 6.1 (1023), `_2` 5.7 (1014), `_10` 5.6 (1050).** The tier floor at -68.2 cuts the 7.5-stud
    seam down to a 0.7-stud nub.
  - The west row (`_101..106`) is sunk 4.3 to 5.1, and the room is lit by 3 to 5 dim cores.
  - `Seam_dark_8, _6, _4, _2, _10` are also the five seams whose face is cut by the tier floor.

## A5. The vault tier (`VillageCavern.Tier_vault` + 20 seams)

**212 parts.** Bounds x 4317..4380, y -120..-90, z 1100..1182. `Tier floor` at -113, `Arena rim`
at -117.3.

- **Floating: 13.** Ten `Lantern` parts at y -95.4: **4343.6** at z 1110, 1122, 1134, 1146, 1158,
  1170 and **4376.4** at the same z values. No posts, no ceiling contact.
- **Gaps: 0.**
- **Clipping: 152 pairs.** Worst: `Buttress` into `Core` by **2.7 studs** at
  **4375.0, -105.0, 1116.0**; shards of `Seam_vault_101..108` overlap each other by 1.4 to 2.6,
  so the second seam row fuses into the first.
- **Lamps: 50.** None buried or off.
- **Seams: 20.** All reachable. 1 to 5 lights within 6 studs, brightness 0.9 to 8.6.
  - **Sunk 2.8 to 4.7 studs:** `Seam_vault_2` 3.4, `_4` 4.1, `_6` 2.8, `_8` 3.1, `_10` 4.7,
    `_12` 3.9, `_104` 4.0, `_102` 2.0.
  - **No sightline** for `Seam_vault_2` and `_12` (Tier floor), `_106` (its own `Shard1`),
    `_107` (`Pack stone`), `_108` (`Shard4`).

## A6. The deep trail (`HG_DeepTrail` + mouth, town end, portal)

**864 parts.** Bounds x 4174..5061, y -1..49, z 795..1611. A long timber and stone trail from the
town out to the far ore seams.

- **Floating: 8.** `HG_DeepTrail_LampPost` at **4413.3, 21.3, 1033.5**, **4815.4, 9.8, 1358.2**,
  **4434.7, 35.9, 1036.1**, **4867.2, 7.8, 1407.6**; `HG_DeepTrail_StairLampPost` at
  **4426.5, 28.2, 1048.5**; `HG_DeepTrail_BridgePost` at **4458.8, 16.8, 1070.5**;
  `HG_DeepTrail_Kerb` at **4283.3, 9.4, 915.0**; `Portal beam` at **4240.0, 40.0, 800.0**.
- **Gaps: 36 cells in 4 clusters** - missing deck pieces at **4387.6, 1040.1** (3 cells),
  **4571.3, 802.1**, **4552.1, 828.3** and **4557.3, 812.6** (2 cells each). The floor beside them
  is 5 studs higher (15.3 and 20.0), so these are holes in the walkway.
- **Clipping: 0 pairs.**
- **Lamps: 133.** None buried or off.
- Seams: 7 `HG_Ore_Seam_*` models sit along the far end (x 5150..5340, z 940..1330), 5 of them with
  23 parts. They stand on Terrain and are not sunk (0 to 0.5 studs).

## A7. The deep hall (`HG_DeepCavern`)

**0 parts.** Five empty folders: `Shell`, `Gallery`, `Landmark_Pillar`, `Lights`, `Stair`. The deep
hall has no geometry at all in this build.

---

# The ten worst spots

1. **`Seam_dark_8` - 4372, -68, 1041.** 6.9 of its 7.5 studs are under the tier floor; only a nub
   shows. (geometry)
2. **`Seam_dark_6`, `_4`, `_2`, `_10` - 4372, -68, z 1032 / 1023 / 1014 / 1050.** The same cut,
   6.4 down to 5.6 studs sunk. (geometry)
3. **`Seam_vault_10` - 4375, -112, 1159.** 4.7 of 7.7 studs under the `Tier floor`; the face is a
   sliver. `_4` (1126.4) and `_12` (1170.0) are the same. (geometry)
4. **`Seam_10` - 3947, -120, 533.** 3.7 of 8.3 studs under `LedgeFloor`, and the only standable
   point has the floor between the player and the face. (geometry)
5. **Ten floating lanterns in the vault - 4343.6 and 4376.4, y -95.4, z 1110 to 1170.** Nothing
   holds them; they hang in the air above the floor. (geometry)
6. **Floating `Fill` - 4360.0, -20.2, 930.0.** A 0.4-stud cube ten studs above the timber floor.
   (geometry)
7. **Eight floating trail parts - 4413.3, 21.3, 1033.5 and 4815.4, 9.8, 1358.2 worst.** Five lamp
   posts, a stair lamp post, a bridge post, a kerb and the portal beam float free. (geometry)
8. **Dead buried lantern - 3980.5, -105.5, 613.8.** Light off, no floor under it, rock on four
   sides, at the sunlit ledge edge. (lighting)
9. **The dark tier - 4320..4377, -78..-56, z 1000..1063.** Six lamps for 16 seams, and the seams
   are lit only by their own 0.45-brightness cores; the room is near black. (lighting)
10. **The deep hall - `HG_DeepCavern`.** Zero parts: the hall, its gallery, pillar and stair are
    empty folders. (geometry, missing)

Runners-up, not in the ten: the timber tier (`Seam lip` into `East wall` 2.9 studs at
4345.3, -32.8, 922.4), the deep trail deck gaps (4387.6, 1040.1 and three more), the bright lantern
slab that shows through the timber wall at 4373.4, -21.4, 910, and the sunlit ledge floor cutting
4.5 studs into a frame at 3949.5, -120.6, 463.3.
