# NPC pass 55 round 11

## Fault
A nil keepModel must clear all holds for the player.

## Fix
Change guard to player == nil only.

TEST ONLY, 0 Studio Play frames.
