# NPC pass 60 round 05

## Fault
A player changing cave area or zone could keep queued turns from the old zone.

## Fix
HG_CaveArea and HG_Zone attribute changes call facingTurnClear; PlayerAdded watches.

TEST ONLY, 0 Studio Play frames.
