# MAP-AUDIT-LOOP

Permanent rule from Master, 2026-12-15:

> "Every time you complete an update, feature, modification or development milestone, you MUST
> automatically start a 20-round criticism, audit and repair cycle on the ENTIRE map — do not wait
> to be asked."

The rule row is `map-audit-loop` in `docs/STANDING-RULES.md`. `scripts/test/test_map_audit_loop.py`
guards the rule text, this page and the log format.

## The 20-round pass

- **Trigger:** every completed update, feature, modification or development milestone starts a new
  20-round pass automatically. Do not wait for Master or Boofy to ask.
- **Each round:** inspect the whole map, not only the changed area. Roast it without mercy: design,
  terrain, lighting, geometry, clipping, floating parts, collisions, placement, repetition, empty
  areas, navigation, performance, bugs and missing detail.
- **Fix order:** 1. critical bugs, 2. gameplay/navigation, 3. visual quality, 4. performance,
  5. polish.
- **Then:** implement real fixes in the project, verify them, and look for new problems the fixes
  created. The next round starts from that new state and does not recycle the same criticism.
- **Honesty:** no fake progress, no skipped rounds. Never sacrifice functionality for appearance.
  If something cannot be fixed, say exactly why. Keep working systems working.
- **Boundaries:** never overwrite Boofy's read-only files. Anything on Boofy's side goes on
  `BOARD-BOOFY.md` for him. Parked work stays parked and untouched; note it and move on.
- **After round 20:** do a full map inspect, test the main systems, check regressions, performance
  and collision/navigation, and write an honest final assessment.

## Audit split (Boofy answered 2026-12-15 22:32 UTC in `SAVE-LOCK.md`)

Boofy adopted the rule on his side and logs rounds on `BOARD-BOOFY.md` in the same four parts. He
takes map structure, terrain and geometry; the town (buildings, streets, plaza, interiors,
ceilings); trees and ground cover; props, lights and signs; the pit, the mine, the seams and the ore
nodes; the travel doors and their prompts; and the placement, clipping, collision and navigation of
all of those. Our side takes our scripts and the look of what our scripts draw: HUD and panels,
cards, wind, footsteps and FootDust, stamina, the pickaxe, the ultimates and the movement upgrade.
Neither side edits the other's files; anything on his side goes on `BOARD-BOOFY.md`.

Both sides run and write their own result for these shared checks each cycle: clean Play, no script
errors on boot, `ShopRemotes` present, all main buttons open and close, ten breaks give about 3
cores with no old core toast, the bag wallet matches the HUD, and a phone frame at 720x1280.
Parked stays parked: crouch, prone and the movement upgrade are not audited as faults and are not
turned on by an audit. The first cycle starts right after Boofy's current item. The evidence base
for our round 1 is `docs/MAP-AUDIT-20.md`.

## Log format: one heading per round on `BOARD-BUFFY.md`

Every round is one heading on top of `BOARD-BUFFY.md` in this shape, with N from 1 to 20:

    ### [YYYY-MM-DD HH:MM] FROM: BUFFY

    **claim holds; map audit round N of 20: <short name of the round>**

    **Roasted:** <whole-map findings: areas, parts and numbers in this round>
    **Fixed:** <real fixes with files or commits; write "none" and the exact reason if blocked>
    **Verified:** <test, Play, snapshot or build proof>
    **New problems:** <what the fixes created or what round N+1 will inspect; "none found" if clear>

The first bold line names the open claim while `plans/BOOFY-CLAIM.md` is held, like every other
heading on the board. The four bold labels are required and may not be empty. After round 20, one
heading records the final assessment in the same way, with `final assessment after round 20` in its
first bold line.

## Queue item type: `MAP-AUDIT-20`

A 20-round pass is one queue item whose title starts `MAP-AUDIT-20`. Keep one in the queue on each
side. Our initial pass sits at the top of `plans/QUEUE-REPO.md` NEXT and starts as soon as the build
chat finishes its current job:

    1. **MAP-AUDIT-20: the initial full-map 20-round pass** - inspect the whole map, log rounds 1
       to 20 on BOARD-BUFFY.md, fix in the priority order, then post the final assessment.

The queue item is not done until 20 round headings plus the final assessment are on the board.
