# NPC pass 52 round 04

## Fault
WaitForChild('People', 5) timed out to nil and require(nil) threw red at boot.

## Fix
TownFolk stores PeopleModule, requires only when present and start returns nil quietly when People is missing.

TEST ONLY, 0 Studio Play frames.
