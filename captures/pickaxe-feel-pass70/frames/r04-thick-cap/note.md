# R04 breaking thick boost is capped so stage 3 arcs never look bloated

**What to look for:** PickaxeJuice CONFIG slashBreakThickMax 0.14; slash caps breakThick with math.min after CONFIG.slashBreakThick (0.10) and before thin = thin * (1 + breakThick).

**Looks right or off:** Looks right in the source mockup (see LOOK-CHECK.md); confirm in Play on TahaLaptop.

Source mockup drawn from the pass 70 code values. It is not a live Studio Play frame; confirm in Play on TahaLaptop.
