# NPC pass 61 round 08

## Fault
A ride guard must not write unchanged ride values.

## Fix
Restore compares each ride attribute before writing; pass 56 ride guards stay.

TEST ONLY, 0 Studio Play frames.
