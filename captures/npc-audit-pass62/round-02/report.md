# NPC pass 62 round 02

## Fault
A talk prompt triggered under a held key could fire again.

## Fix
Held talk trigger records heldForRelease and disables prompt; refresh keeps it off.

TEST ONLY, 0 Studio Play frames.
