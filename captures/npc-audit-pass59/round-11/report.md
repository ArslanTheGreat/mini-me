# NPC pass 59 round 11

## Fault
A zone change wasn't checked for whether hints still make sense.

## Fix
Added HINT_ZONE_ATTRIBUTES, hintZoneAllowed reading HG_CaveArea and HG_Zone.

TEST ONLY, 0 Studio Play frames.
