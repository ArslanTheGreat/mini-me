# R01 span floor applies only from stage 2 so low-stage arcs keep their width

**What to look for:** PickaxeJuice CONFIG slashSpanFloorStage 2; slash sets spanFloor 0 when stage < 2 after the slashSpanFloor 0.94 line and before the span max.

**Looks right or off:** Looks right in the source mockup (see LOOK-CHECK.md); confirm in Play on TahaLaptop.

Source mockup drawn from the pass 71 code values. It is not a live Studio Play frame; confirm in Play on TahaLaptop.
