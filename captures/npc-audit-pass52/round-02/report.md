# NPC pass 52 round 02

## Fault
Each join connected CharacterAdded outside pcall and never dropped the connection when the player left.

## Fix
One hook per player is stored in characterHooks, connected in pcall and disconnected on PlayerRemoving.

TEST ONLY, 0 Studio Play frames.
