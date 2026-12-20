# NPC pass 59 round 17

## Fault
Every player must have death cleanup and no stale links.

## Fix
PlayerAdded and existing-player loops call watchPlayerLife; PlayerRemoving disconnects and clears links.

TEST ONLY, 0 Studio Play frames.
