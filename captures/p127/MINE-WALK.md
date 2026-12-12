# p127 - can a player actually mine? A walk check

Walked with a real character in **Play** on BETA `102583151469622`, 12 Dec 2026, through the hub
bridge, player `Mundane_Lion`. Read-only: no part edited, nothing saved, nothing published.

How the walk was done: the character was driven with `Humanoid:MoveTo` to a list of waypoints, at
its normal WalkSpeed 16 and JumpPower 50. It walked, climbed, fell and collided like a player. When
it stopped moving for 1.5 s the walker jumped, then stepped sideways, up to four times. No teleport
was used. Where it stopped, the ground within 4 studs was measured with rays to see if a step
exists. The character was respawned by dying (Health 0), which is what a player does.

Spawn: **4001.5, 4.0, 814.8** (village square).

## The walk, area by area

| # | Area | Result | Time | What stopped it |
|---|------|--------|------|-----------------|
| 1 | Sunlit ledge seams | **not reached by walking** | - | The ledge is an open pit. 62 of 72 probe columns over it have the ledge floor at -120 and **nothing above it**: from the rim at y 4 the drop is 124 studs. There is no stair and no ramp. |
| 2 | Timber tier row | **not reached** | 33.0 s to the mouth | The mouth is reached by walking (348 studs, 5 waypoints, no stop). Below it there is no walkable way down: the surface floor is solid at y 8.2 over the tiers, and the only opening is the shaft reveal at y 10.5. Its steps are at 0.4, -8.9, -17.9, -19.4 and then the timber floor at -30: each step is 8.5 to 9 studs, so it is a drop, not a walk. |
| 3 | Dark tier row (east and west) | **not reached** | - | Same shaft. The dark floor at -62 and -76 sits under a solid ceiling at -56. |
| 4 | Vault tier rows | **not reached** | - | Same shaft. The vault floor at -113 sits under a ceiling at -90. |
| 5 | Deep trail seams | **reached by walking to the trail head, then stuck** | 33 s to the head | The head at 4236.7, 18.1, 799.7 is reached on foot. Past it the walk stops at **4313.4, 7.9, 929.3**: the best step up within 4 studs is 4.1 studs, and a 22 s run-and-jump did not move the character (highest Y 7.9). |
| 6 | Deep hall | **not reached** | - | `HG_DeepCavern` has 0 parts: `Shell`, `Gallery`, `Landmark_Pillar`, `Lights` and `Stair` are empty folders. There is nothing to walk to. |

Two more stops found on the way, both pockets with no exit:

- **4354.2, 2.9, 870.2** - the foot of the mine mouth, 5.3 studs under the Spur top. The best step
  up within 4 studs is **11.8 studs**. The character could not leave this pocket.
- **4367.5, 15.3, 950.5** - a terrace by the bank. The best step up is **10.7 studs** and the
  character circled a 20-stud box for 60 s. It had to die to get out.

## The way back, from the deepest point of each area

| Area | Deepest point reached | Way out |
|------|----------------------|---------|
| Sunlit ledge | floor at 4190, -120, 505 (by dropping) | **No.** The wall is 124 studs. Stuck at **4190, -120, 505**. |
| Timber tier | shaft foot at 4360, -18, 888 (by dropping) | **No.** The next step up is 8.5 to 9 studs; jump height is 6.4. Stuck at **4360, -18, 888**. |
| Dark tier | 4348, -62, 1030 (by dropping) | **No.** Ceiling at -56 over the floor; the only opening is the shaft. Stuck at **4360, -62, 888**. |
| Vault tier | 4348, -113, 1140 (by dropping) | **No.** Ceiling at -90. Stuck at **4360, -113, 888**. |
| Deep trail | 4313.4, 7.9, 929.3 | **No.** Stuck at **4313.4, 7.9, 929.3**; the step back down is 4.1 studs and the jump does not clear it. |
| Deep hall | nothing | Nothing to leave. |

The mine has no walkable entrance and no walkable exit. Every level is a drop of 8.5 studs or more,
and a player who drops in cannot climb back to the surface.

## How many seam faces can a player see from one spot?

Measured with rays from one standing point to every seam node, 2 studs short of the face.

| Standing point | Seam faces visible | Hidden |
|----------------|--------------------|--------|
| Ledge rim, 4190, 8, 505 | **6 of 64** | 58 |
| Ledge floor, 4190, -114, 505 | 0 of 64 | 64 (the eye sits inside rock at this point) |

The six visible from the rim are `Tutorial_1`, `Tier1_4`, `Tier1_6`, `Tier1_7`, `Tier2_8` and
`Seam_12`. From the floor, none: the seams are behind the ledge wall or under the floor.

**The tier rows have no seams at all in this session.** `VillageCavern.Tier_timber`, `Tier_dark` and
`Tier_vault` hold walls, floors, ceilings, lanterns, posts and rails, but **0 nodes named Seam**.
The 64 nodes that carry the `SeamTier`/`Hits` attributes are all under `BETA_Nodes` (the ledge).
p126 measured 49 tier seams in an earlier session, so the seam build is not reliable between runs.

## The two stills

- `walk-01.jpg` - the character standing on the step at the mine mouth, the town behind it and the
  timber frame at the right. This is where the walk ends: the step up to the Spur top is 11.8 studs.
- `walk-02.jpg` - the same spot from above: the character at the lip of the mouth, the timber portal
  and the bank sign. The shaft below it is a drop, not a stair.

Both are third person, HUD off, taken in Play. The camera was held by a client loop because
`execute_luau` resets `CameraType` when a call ends.

## What this check could not do

- The walk to the ledge rim was not made on foot; the pit was measured with rays instead. The walk
  to the mine mouth and the trail head was made on foot, twice, with the same result.
- The walker is a straight-line driver. A human player may find a way around a 4.1-stud step that
  the walker could not jump. The 8.5 to 9-stud steps and the 124-stud pit wall are not passable by
  any jump.
- The world is rebuilt on every Play. The seam count and the part count differ between sessions;
  every number here is from this session.
