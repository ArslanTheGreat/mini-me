# R04 breaking warm lift is capped so it never reads as a flash

**What to look for:** PickaxeJuice CONFIG slashBreakWhiteMax 0.035; slash caps breakWhite with math.min after CONFIG.slashBreakWhite (0.03, clamp 0.15) before the colour mix.

**Looks right or off:** Looks right in the source mockup (see LOOK-CHECK.md); confirm in Play on TahaLaptop.

Source mockup drawn from the pass 69 code values. It is not a live Studio Play frame; confirm in Play on TahaLaptop.
