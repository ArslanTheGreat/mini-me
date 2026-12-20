# NPC pass 65 round 11

## Fault
GuidanceHud only checked EdgeMenu and missed the card reveal overlay.

## Fix
Added cardPageOpen checking EdgeMenu and HG_RevealCardOpen, plus hintsBlockedNow.

TEST ONLY, 0 Studio Play frames.
