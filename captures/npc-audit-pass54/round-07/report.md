# NPC pass 54 round 07

## Fault
suppressNextHide from More paging can swallow the walk-away close.

## Fix
Add forceHide so hide ignores suppressNextHide when the walk-away forces a close.

TEST ONLY, 0 Studio Play frames.
