# NPC pass 56 round 20

## Fault
TownFolk loops run through People.walkLoop and need the guard in both copies.

## Fix
Keep TownFolk copies identical and confirm People.walkLoop carries playerAtPoint skip.

TEST ONLY, 0 Studio Play frames.
