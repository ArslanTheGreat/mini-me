# R05 break spark heat is capped so the shower never turns orange

**What to look for:** PickaxeJuice CONFIG breakSparkHotMax 0.12; sparks caps breakSparkHot with math.min after CONFIG.breakSparkHot (0.10) before the hot colour lerp.

**Looks right or off:** Looks right in the source mockup (see LOOK-CHECK.md); confirm in Play on TahaLaptop.

Source mockup drawn from the pass 71 code values. It is not a live Studio Play frame; confirm in Play on TahaLaptop.
