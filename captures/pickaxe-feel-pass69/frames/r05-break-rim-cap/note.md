# R05 breaking rim glow is capped so the edge stays clean, not flashy

**What to look for:** PickaxeJuice CONFIG slashBreakRimMax 0.18; slash caps rimGlow with math.min after CONFIG.slashBreakRim is added (0.14 + 0.03) and before rim alpha.

**Looks right or off:** Looks right in the source mockup (see LOOK-CHECK.md); confirm in Play on TahaLaptop.

Source mockup drawn from the pass 69 code values. It is not a live Studio Play frame; confirm in Play on TahaLaptop.
