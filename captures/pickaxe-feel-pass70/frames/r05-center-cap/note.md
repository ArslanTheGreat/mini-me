# R05 breaking centre fill is capped so the arc never smears wide

**What to look for:** PickaxeJuice CONFIG slashBreakCenterMax 0.10; slash caps breakCenter with math.min after CONFIG.slashBreakCenterWidth (0.08, clamp 0.2) and before the centre Size line.

**Looks right or off:** Looks right in the source mockup (see LOOK-CHECK.md); confirm in Play on TahaLaptop.

Source mockup drawn from the pass 70 code values. It is not a live Studio Play frame; confirm in Play on TahaLaptop.
