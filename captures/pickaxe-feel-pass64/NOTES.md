# Pickaxe feel pass 64 proof frames

Source-based SVG mockups drawn from the pass 64 code values. Not live Studio Play screenshots.

- `r01-weak-spot-tier-calm`: The 6% warm off-white calm tempers the ~14% tier mix, so obsidian and uranium hints stay subtle and the spot still reads near white. - Looks right in the source mockup. Check obsidian purple and uranium white in Play to confirm the calm is enough.
- `r02-break-shade-tier-calm`: The dark neutral calm pulls the shade back toward a dark grey-brown shadow after the tier boost. Ore gold warmth still applies after. - Looks right in the source mockup. Confirm in Play the shade is still visible as shadow on obsidian and uranium.
- `r03-break-dust-tier-calm`: The 4% base-dust calm keeps break dust neutral while leaving a small held-tier hint from pass 63. - Looks right in the source mockup. Check dust colour on obsidian and uranium in Play.
- `r04-break-shade-hold-cap`: The cap keeps a short read beat while shrinking shade hold from 0.03 s to 0.004 s, so it clears fast swings cleanly. - Looks right in the source mockup. Confirm in Play that the short 0.004 s beat still reads.
- `r05-break-dust-hold-cap`: The cap cuts the hold from 0.034 s to 0.021 s and total life with cleanup pad to about 0.491 s, safely under the fastest 0.703 s swing gap. - Looks right in the source mockup. Check in Play that the shorter hold still reads as a burst.
- `r06-weak-spot-hold-cap`: The cap trims weak spot hold from 0.099 s to 0.083 s. Whites, tier hint and grow are unchanged. - Looks right in the source mockup. Confirm the shorter hold still reads on hit 2 in Play.
- `r07-ore-flag-hit-start-clear`: The flag is forced false before any early return or duplicate check, then set again only for ore hits. A seam hit cannot inherit a warm ore tint. - Looks right in the source mockup. Check seam-after-ore in Play; existing pass 62/63 flag pins still pass.
- `r08-ore-flag-tool-swap-clear`: Both the equip and unequip paths clear the flag; clearLook and onImpact top/end clears still hold. - Looks right in the source mockup. Check a tool swap right after an ore break in Play.
- `r09-seam-break-dust-calm`: The seam branch pulls break dust back toward base grey-brown when the ore flag is not set, keeping seam and ore breaks distinct. Ore breaks use the ore branch instead. - Looks right in the source mockup. Check a seam break straight after an ore break in Play.
- `r10-impact-dust-calm`: A 3% return to base dust keeps the plain impact puffs neutral after the white and ore/gold lifts. - Looks right in the source mockup. Confirm in Play that ore dust still keeps its warm cue.
- `r11-ore-break-dust-calm`: The 3% warm dust calm takes the edge off saturated gold on ore break while keeping the warm ore cue clear against neutral seam dust. - Looks right in the source mockup. Check ore break dust beside seam break dust in Play.
- `r12-weak-spot-life-cap`: The life cap limits hold delay so the spot clears before the fastest 0.703 s swing gap even when config asks for a longer life. - Looks right in the source mockup. Check fast uranium swings in Play to confirm the spot clears before the next hit.
