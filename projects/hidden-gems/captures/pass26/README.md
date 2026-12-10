# Pass 26 — the cavern exists and is data-driven; walking into it does not work yet

## Place guard (first action, every session now)

```
GUARD: PlaceId=103313615111046 Name=hiddengems_m0
```

The guard is in the session script and stops on any other id.

## 1. The cavern — built, not walkable

`projects/hidden-gems/src/server/Cavern.luau`, wired from `Boot` at the hub anchor. One row per
tier in `Cavern.TIERS` carries depth, length, width, height, rock colour, rock material, light
level, lantern flag, seam count, pocket seams, off-tier chance and ore table. Adding a tier is a
row.

Live in Play:

```
tiers=3  resetSeconds=900  shaftTop=(0, 1, 252)
timber floor=-33 seams=13 pocketWall=1 light=1     rock=Limestone
dark   floor=-75 seams=16 pocketWall=1 light=0.12  rock=Basalt
vault  floor=-117 seams=20 pocketWall=1 light=0.55 rock=Basalt
```

Seam counts include each tier's pocket: 8 + 5, 10 + 6, 12 + 8. Each tier has timber framing every
12 studs, rails with sleepers and a mine cart, lanterns on tier 1 only, glowing seams as the only
light on tier 2, and one wide black-rock chamber on tier 3.

**The walk-in failed.** From the shaft top the character stayed at y≈3 on `Plastic`:

```
t1 (19, 3.0, 252) floor=Plastic
t2 (29, 3.0, 252) floor=Plastic
t3 (29, 3.0, 252) floor=Plastic
```

The descent is a single sloped beam from the collar to the tier floor, and it does not meet the
tunnel floor, so a humanoid cannot follow it. That is the one thing to fix next: build real stairs
or a ramp that lands flush on each tier's floor, and put the shaft inside the hub's floor slab.

**The pocket works.** `Cavern.open_pocket(cav, "timber")` returned **true**, `PocketClosed` went
**false**, and **5** pocket seams lit up to brightness 6 with range 40. `Cavern.reset(cav)` restored
**51** seam and wall states and pushed `ResetAt` 900 s out.

## 2, 3 — not done

No material pass on the hub or cavern (the seam core is faceted and the timing, framing and rails
exist, but nothing is a stone course or tie plate yet), and no mining-loop wiring, so no 4-hit seam,
no card, no 30-second proof.

## 4 — not done

The boat water probe was not run.

## What this proves and what it does not

Proven: three tiers exist under the hub with their own rock family, light level, ore table, seam
count and pocket; the pocket opens and lights up; the reset restores the cavern.

Not proven: walking into the cavern, mining any seam, the material pass, the 30-second promise.
