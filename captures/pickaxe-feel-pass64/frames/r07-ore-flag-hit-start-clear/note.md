# R07 ore flag is cleared at the top of onImpact

**What to look for:** The flag is forced false before any early return or duplicate check, then set again only for ore hits. A seam hit cannot inherit a warm ore tint.

**Looks right or off:** Looks right in the source mockup. Check seam-after-ore in Play; existing pass 62/63 flag pins still pass.

Source mockup drawn from the pass 64 code values. It is not a live Studio Play frame; confirm in Play on TahaLaptop.
