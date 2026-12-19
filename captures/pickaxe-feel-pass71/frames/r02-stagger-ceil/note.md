# R02 total break stagger is capped so the final arc stays snappy

**What to look for:** PickaxeJuice CONFIG slashBreakStaggerCeil 0.016; slash caps stagger with math.min after the breakStagger add and before local order.

**Looks right or off:** Looks right in the source mockup (see LOOK-CHECK.md); confirm in Play on TahaLaptop.

Source mockup drawn from the pass 71 code values. It is not a live Studio Play frame; confirm in Play on TahaLaptop.
