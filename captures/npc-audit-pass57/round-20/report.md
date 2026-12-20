# NPC pass 57 round 20

## Fault
TownFolk inherits People turn and BETA/map copies must match.

## Fix
TownFolk uses People.walkLoop; TownFolk, TalkBox, People, Guidance and GuidanceHud pairs are byte-identical.

TEST ONLY, 0 Studio Play frames.
