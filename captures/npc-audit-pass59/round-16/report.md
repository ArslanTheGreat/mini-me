# NPC pass 59 round 16

## Fault
Death could leave a talk hold until CharacterRemoving or hold timeout.

## Fix
Added player life links, watchPlayerLife and watchCharacter connecting Died and CharacterAdded to resetPlayerTalk.

TEST ONLY, 0 Studio Play frames.
