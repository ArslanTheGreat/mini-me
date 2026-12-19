# R04 break spark white is capped so the core never blows out

**What to look for:** PickaxeJuice CONFIG breakSparkWhiteMax 0.12; sparks caps breakSparkWhite with math.min after CONFIG.breakSparkWhite (0.08) before the white lerp.

**Looks right or off:** Looks right in the source mockup (see LOOK-CHECK.md); confirm in Play on TahaLaptop.

Source mockup drawn from the pass 71 code values. It is not a live Studio Play frame; confirm in Play on TahaLaptop.
