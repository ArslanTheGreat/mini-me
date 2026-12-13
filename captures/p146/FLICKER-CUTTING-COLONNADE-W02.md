# The last flicker pairs, the cutting-house walk, the colonnade, W02 in Play

Pass 146, 13 Dec 2026. One save: **BETA version 378**, `SAVE ACK`, 527 sample parts, 0 added,
0 removed, 0 moved, 0 resized. W03 and W02 changed nothing this pass, so they were not saved (v35
and v29 stand). Nothing published. Cards and the bag were not touched.

## 1. The 3 flicker pairs: fixed, test now finds 0

The three were the ones pass 145 left. All three were `Terrace coping` under `EastMarketStairs`,
all three with both tops at **12.070**, so the lift in pass 145 had put each part level with a third
one. I measured both tops of each pair, then moved the part pass 145 had lifted, not its neighbour.

| pair | part A (x, z) size | top before | moved | top after | part B top |
| --- | --- | ---: | ---: | ---: | ---: |
| 1 | `Terrace coping` (4455.32, 722.27) 25.00x0.6x5.04 | 12.070 | **−0.015** | **12.055** | **12.070** (4458.04, 726.50) 26.00x0.6x5.04 |
| 2 | `Terrace coping` (4425.41, 670.17) 19.00x0.6x5.04 | 12.070 | **−0.020** | **12.050** | **12.070** (4422.69, 665.94) 18.00x0.6x5.04 |
| 3 | `Terrace coping` (4425.41, 670.17) 19.00x0.6x5.04 | 12.070 | **−0.020** | **12.050** | **12.070** (4427.68, 674.63) 19.00x0.6x5.04 |

So each pair now reads **one part clearly 0.015–0.020 higher than the other**, not equal: a 4–6 mm
step, under one screen pixel at eye height. Re-run of the same stated test after the moves:
**3 pairs → 0 pairs.**

Why −0.015 on pair 1 and not −0.020: a 0.020 drop lands that coping at 12.050, which is exactly
0.010 from the 12.040 copings two steps away — inside the test's 0.01 tolerance, so it would have
made a new pair. 0.015 keeps 0.015 from both 12.070 and 12.040.

## 2. The four cutting-house offsets: the walk could not be made

One Play session, one attempt, the real player character. Result: **the player cannot walk in BETA
in this session**, and I did not paper over it.

| measurement | value |
| --- | --- |
| spawn | (3994.4, 3.60, 818.6) |
| `Humanoid.WalkSpeed` at spawn | **0.0**, `JumpPower` 0.0 |
| `HumanoidRootPart.Anchored` | **true** |
| state | **FallingDown** |
| after I released it (anchor off, WalkSpeed 16) | root fell 3.59 → 1.80 at (3996, 818) and stayed; never moved horizontally |
| `character_navigation` to the bench (4148, 13.5, 761) | **"Can not find a route to the destination"** |

I also stopped and restarted Play once: the new session spawned in the same state, at the same
spot. So it is not left over from my earlier poking.

The deck numbers, measured in that same Play session, say why a route is missing:

| part | top | note |
| --- | ---: | --- |
| `Find ground tavi` (8 x 1.4 x 8) | 12.60 | one of 5 `Find ground <npc>` patches under the NPCs and the house |
| `Find step` (2.6 x 0.4 x 2.6) | 12.90 and 12.10 | 25 of them, in two layers |
| `Cutting plinth` bottom | 12.60 | the house is seated on the patches, gap 0.00 |
| `StreetFloor` | 0.03 | what is under all of it |
| deck south edge | z = 766 | 0.6 studs from the bench's south face at z = 765.4 |

So the house and five NPCs stand on a carpet of 1.4-thick patches that are **12.57 studs above
`StreetFloor`**, with a 12.87-stud edge 0.6 studs from the bench and no stair, ramp or wall on it.
A player at the street cannot reach the bench, and pathfinding agrees.

**Verdict: the four 0.02 seam shifts are still Edit-numbered only.** They remain 0.43 / 0.33 / 0.73 /
0.18 gaps, and no foot has crossed the deck edge.

## 3. W03 colonnade: nothing floats; the pass-145 table was a ray fault

Pass 145 reported ten architraves "26.6 to 42.0 studs above any support". That was wrong, and I can
show how it happened: the down-ray started at **bottom − 0.02**, which is *inside* the column whose
top is 12.018–12.019, and a ray does not hit the part it starts inside. It fell straight through the
column and landed on the paving at −29.96.

Measured this pass with a box query 0.02 under each beam (so contact is found, not missed):

| architrave | bottom | support directly under it | column top − beam bottom |
| --- | ---: | --- | ---: |
| `Architrave_W_1` | 11.93 | `Column_A_W` | +0.092 |
| `Architrave_W_2` | 12.00 | `Column_A_W` | +0.019 |
| `Architrave_W_3` | 12.00 | `Column_A_W` | +0.019 |
| `Architrave_W_4` | 11.91 | `Column_A_W` and `Column_B_W` | +0.104 |
| `Architrave_W_5` | 11.94 | `Column_B_W` | +0.083 |
| `Architrave_W_6` | 12.00 | `Column_B_W` | +0.018 |
| `Architrave_W_7` | 12.00 | `Column_B_W` | +0.018 |
| `Architrave_E_1` | 11.94 | `Column_B_E` | +0.076 |
| `Architrave_E_2` | 12.00 | `Column_B_E` | +0.019 |
| `Architrave_E_3` | 12.00 | `Column_B_E` | +0.019 |

**Parts added: 0.** Every one of the ten is already borne by a 42-stud column that reaches it
(columns run from −29.98 to 12.02). Nothing floats, so there was nothing to hang and nothing to
stand on the floor; adding posts would have been a guess against a colonnade that is already whole.

**Clearance under the lowest point:** the lowest point of the assembly is the beam soffit at
**11.91**; the paving under it is `AvenueBase` at **−30.00** (`Crack` at −29.94 at the centre).
Clearance = **41.91 studs** (41.85 over `Crack`), far above the 7.3 floor.

**What is still wrong here, and why a nudge cannot fix it:** `Architrave_W_7` and `Architrave_E_3`
run through `RoofSlab` (top 13.50) and `RoofPortal` (top 13.80) — the beams overlap the slabs by
**1.34 and 1.48 studs**. A 0.02 move cannot touch that; the beams are at the column tops and the
slabs are 1.5 above their soffit. Named, not moved. The up-first rule would also give a
**32.37-stud chain** from `RoofRock` (bottom 48.53) to each of the ten — a rebuild, not a fix.

## 4. W02 Hollow Lanterns: one Play walk

One walk from the arrival point, straight down the main avenue, with the real character:

| measurement | value |
| --- | --- |
| parts in the place | **1,841** |
| route | (0.0, 5.00, 12.0) → (0.1, −3.01, −152.2), 166.1 studs, 74 samples at 0.2 s |
| floor fall along the route | 5.00 → −3.01 (8.01 studs down), biggest one-step rise +1.69, biggest drop −3.80 |
| stalls (no horizontal move while Running) | **13 samples**: 2 at the start (settling), **4 at (0.0, −97.8) y −0.5** = one real stop of about 0.8 s, 7 at the end (arrived) |
| lowest headroom | **no part within 40 studs above the head** on the whole route — headroom ≥ 40, nothing near the 7.3 floor |

So W02's numbers are no longer Edit only: one real pass, one real stop, no low ceiling.

## Saves and what broke

- **BETA v378**: SAVE ACK, lock held by BUFFY from 01:21 to 01:55, before snapshot at 01:22,
  after at 01:23, 527 parts either side, 0 added / 0 removed. The place answered version **378**,
  not 374 — versions 374 to 377 were not mine.
- **W03 v35 and W02 v29 stand**: no part was changed in either, so neither was saved.
- **Broke:** nothing in the place. What broke is the BETA Play session: the character spawns
  ragdolled and anchored with WalkSpeed 0, so no foot crossed the cutting-house deck.

## Play showed / Edit only

**Play (BETA):** the flicker list, the deck and the spawn state, the cutting house's seat and the
no-route answer. No walk.
**Play (W02):** the 166-stud walk, the one stop at z −97.8, no ceiling within 40 studs.
**Edit only:** the two coping moves and the re-run that took the count to 0, and the ten-column
contact table for W03.

## Needs from the owner

1. The BETA spawn: the player is anchored, ragdolled and at WalkSpeed 0 at (3994, 3.6, 818). This is
   `src` work, not place work, and it blocks every BETA Play proof.
2. The cutting-house deck: a floor at 12.6 over `StreetFloor` with a 12.87 drop 0.6 studs from the
   bench. Should the house come down to the street, or should the deck get a floor and a stair?
