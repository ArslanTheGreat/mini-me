# NPC pass 52 round 13

## Fault
OnServerEvent compared action to closed without checking it was a string.

## Fix
The handler ignores nil players and non-string actions before the closed branch.

TEST ONLY, 0 Studio Play frames.
