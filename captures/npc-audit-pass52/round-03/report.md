# NPC pass 52 round 03

## Fault
RaycastParams creation and field writes outside pcall could stop placement at boot.

## Fix
place wraps params creation and fields in pcall and returns nil quietly on failure.

TEST ONLY, 0 Studio Play frames.
