# NPC pass 60 round 10

## Fault
The cooldown end path must drop out-of-range intent instead of firing late.

## Fix
Clear path precedes hold path; pending drop check present.

TEST ONLY, 0 Studio Play frames.
