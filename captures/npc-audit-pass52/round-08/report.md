# NPC pass 52 round 08

## Fault
PlayerRemoving called saveProfile unguarded, so a save error could skip clearing profile and cooldown tables.

## Fix
PlayerRemoving wraps saveProfile in pcall and clears every per-player table inside pcall.

TEST ONLY, 0 Studio Play frames.
