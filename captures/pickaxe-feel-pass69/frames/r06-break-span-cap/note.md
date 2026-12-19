# R06 breaking span boost is capped so the arc never over-widens into a clump

**What to look for:** PickaxeJuice CONFIG slashBreakSpanMax 0.10; slash caps breakSpan with math.min after CONFIG.slashBreakSpan (0.08, clamp 0.25) before the span scale.

**Looks right or off:** Looks right in the source mockup (see LOOK-CHECK.md); confirm in Play on TahaLaptop.

Source mockup drawn from the pass 69 code values. It is not a live Studio Play frame; confirm in Play on TahaLaptop.
