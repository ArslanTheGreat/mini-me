# NPC pass 68 round 08

## Fault
EdgeMenu and HG_RevealCardOpen use safeConnect; missing method safe and quiet. could fail without the pass 68 safe connection fix.

## Fix
safeConnect prevents nil method Connect on playerGui attributes.

TEST ONLY, 0 Studio Play frames.
