# R11 breaking blow: dust rises with breakDustLift and resets after fading

- **Frame:** `frame.svg` (source-based SVG mockup, not a live Studio Play screenshot)
- **What to look for:** on the breaking blow the dust puffs lift a little before drifting out, then the pooled parts reset out of sight.
- **Looks like it should?** looks right and fixes the pass 60 weird item (unused breakDustLift, parked pooled dust parts). Live Play check is still owed on TahaLaptop.
- **What would be off:** looks off if puffs rise too far, fade later than 0.42 s, or a ghost puff stays visible.
