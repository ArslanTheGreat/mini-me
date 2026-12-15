# Pass 144 - lanterns, seams and flicker

Compiled 2026-12-15 from commit `7eccaf7` (pass 144 commit message and `plans/QUEUE-STUDIO.md`) and
its follow-up `533763f`. The original pass note was never pushed, and no stills were saved with this
record.

Pass 144 saved W02 **v29**, W03 **v34** and BETA **v371**. Nothing was published.

## What changed

- The float rule now casts up first, so a hanging lantern is not read against the ground.
  `LanternHang_*` chains grow to their ceiling: W03 has 3 chains, all at gap 0.00
  (ceiling heights -174.00, -64.00, -64.00).
- Standing lanterns 3 studs or less above the floor were set down: W03 22, W02 7.
- Flicker has a stated geometric test. In Play 124 pairs were measured; 128 parts were lifted 0.02
  in the saved place; 9 pairs were left because the rule could not close them.
- `Shift House` went from 8 seams to 10 on an unmeasured pass, was restored to 6, and every further
  move was refused with the measurement.
- `HG_CuttingHouse` kept its 4 seams.

## Follow-up in pass 145 (`533763f`)

- The 9 flicker pairs were named and lifted 0.02; the test then found 3 left.
- The `Shift House` shopfront plane never moved - the parts did - and they went back to their
  pre-144 faces: seams 6 to 4, with gaps 0.215 and 0.225 over two windows.
- The 10 W03 architraves were measured 26.6 to 42.0 studs above any support in pass 145. Pass 146
  later showed that was a ray fault: all 10 sit on columns with 0.018 to 0.104 contact.
