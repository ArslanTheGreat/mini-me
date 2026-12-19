# NPC pass 52 round 07

## Fault
Calling start twice recreated remotes and added duplicate PlayerAdded, PlayerRemoving and save loops.

## Fix
A started flag makes a second start return the live module.

TEST ONLY, 0 Studio Play frames.
