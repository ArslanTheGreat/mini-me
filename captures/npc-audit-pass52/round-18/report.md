# NPC pass 52 round 18

## Fault
PlayerAdded and PlayerRemoving ran record, publish and setPrompts with no pcall, so one error could skip clearing leaving state.

## Fix
Join work is wrapped in pcall; leave clears state, loaded and retry tables in pcall, then calls pcall(setPrompts).

TEST ONLY, 0 Studio Play frames.
