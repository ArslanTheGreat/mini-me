# R06 breaking extra trail is capped so the final arc never feels slow

**What to look for:** PickaxeJuice CONFIG slashBreakStaggerMax 0.005; slash caps breakStagger with math.min after CONFIG.slashBreakStagger (0.004, clamp 0.02) and before stagger add.

**Looks right or off:** Looks right in the source mockup (see LOOK-CHECK.md); confirm in Play on TahaLaptop.

Source mockup drawn from the pass 70 code values. It is not a live Studio Play frame; confirm in Play on TahaLaptop.
