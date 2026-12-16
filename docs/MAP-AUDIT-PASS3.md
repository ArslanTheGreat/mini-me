# MAP-AUDIT-20 pass 3 (2026-12-16)

Third whole-map pass after pass 2 and the upright R6 pickaxe grip. Areas: the first two
minutes for a brand new player (spawn view, first rock, first reward, guide prompts); the
shops and the bag on a 320 px phone width; the travel doors and the other two maps'
entrances; and the mine seams and regrow timing. Every round has a real fault, a real fix,
a test and a push. No round touches Boofy's 13 read-only files (`HudLayout`, `HudButtons`,
`HudClient`, `VillageSnipeHud`, `Shop`, `Outfitters`, `FieldBag`, `HudNotices`, `BagClient`,
`Config`, `GuidanceHud`, `WalletHud`, `Boot`). The R6 body, upright grip and swing stay
intact; no trail, aura, fake body block, R15 path or limb C0 write on the player rig.

| round | findings | fixes | checks | new problems |
| --- | --- | --- | --- | --- |
| 1 | Guidance.seamBroke incremented s.breaks for the starter rock and every seam, and haveOf used s.breaks for the five_seams step. A new player started BREAK FIVE SEAMS at 1 of 5 and finished after four real seams. The line also said 'Break one real seam with it.' while the title and goal said five. | Guidance now keeps stepBreaks, resets it to 0 when the chain enters five_seams, increments it only while five_seams is the current step, and haveOf reads stepBreaks for that step. The line reads 'Break five real seams with it.' The first rock and first reward 250 Shards + 20 Glimmer are unchanged. No Boofy read-only file touched. | test_map_pass3_round1 3 pass; test_first_minute_guide 5 pass; test_first_two_minutes_audit 7 pass; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here. | Shops and the bag on a 320 px phone width; round 2 inspects ShopClient/FieldBag/BagClient layout and read-only HUD constraints. |
| 2 | GearPanel drew its GIRL GEAR header 220 px wide from x 14, while the shared 100 px CLOSE button sits 6 px inside the right edge (x 190 at a 296 px panel on a 320 px phone), so the header ran 44 px under the button. screenWidth fell back to 1280 when CurrentCamera was nil and the panel captured the camera once, so a late or replaced camera left the panel at 352 px on a 320 px screen. | screenWidth now falls back to 320 so the panel is 296 px on a 320 px phone; bindCamera tracks the bound camera, disconnects the old ViewportSize connection, connects the new one and runs layout at load and on CurrentCamera changes; header width is max(80, w - 126), leaving a 6 px gap before CLOSE. Tabs, rows, FIT buttons and bottom buttons checked to fit inside 296 px. No Boofy read-only file touched. | test_map_pass3_round2 3 pass; test_round3_audit passes; test_all_luau_parse 140 files 0 syntax errors; beta rojo build passes; baseline.py verify passes. No Studio or Play proof here. | Travel doors and the other two maps' entrances; round 3 inspects TravelDoors and the W02/W03 door and entrance setup. |
