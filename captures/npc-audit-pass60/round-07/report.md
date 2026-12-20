# NPC pass 60 round 07

## Fault
Nil holes after removals could break table.insert length semantics.

## Fix
Compact copies non-nil entries; finish compacts after reset; admit inserts once.

TEST ONLY, 0 Studio Play frames.
