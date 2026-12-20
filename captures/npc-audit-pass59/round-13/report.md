# NPC pass 59 round 13

## Fault
Zone changes must reach the hint queue for every player.

## Fix
PlayerAdded and existing-player setup call watchHintZone.

TEST ONLY, 0 Studio Play frames.
