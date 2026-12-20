# NPC pass 64 round 01

## Fault
HintBannerX/Y/W/H stayed published when no banner was on screen.

## Fix
Added clearHintBanner setting HintBannerActive false and X/Y/W/H to 0; called at init, clear, timer hide and hidden states.

TEST ONLY, 0 Studio Play frames.
