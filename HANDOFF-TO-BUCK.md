# HANDOFF TO BUCK - 2026-12-17 04:00 Central (Thursday)

Everything done today and everything planned next, written by Buffy for Buck.
Main tip when this was written: `bedea5f` (pickaxe pass 16 close-out).

## State right now
- All Hidden Gems chats are stopped. The account hit the daily free-model limit at 03:55 Central; it resets about 15:55 Central on 2026-12-17. Resume work after that.
- No save, no publish. `SAVE-LOCK.md` untouched. BETA stays saved at v683, published v681.
- Every movement, pickaxe and map round is still `TEST ONLY`. There are 0 Studio Play frames for them. Real proof only comes from Studio Play on TahaLaptop.

## Done today (all on `main`)
### Movement lane (chat bbf446a4-b096-40b2-91e1-7496e15f7d1c)
- Passes 16 to 21 closed. Pass 20 close-out `caf42975`, pass 21 close-out `20b25fbc`.
- Every pass covers idle, walk, sprint, jump (takeoff, air, landing), crouch/prone, slide, roll, vault, dash (J), wall run, boost (L), backward and strafing. R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15.
- Movement had 0 failures in the full suite at pass 21 close.
- Pass 22 was sent and failed on the daily limit. Only a half-written `.pass22/run_rounds.py` landed in its workspace; nothing on `main`. Resend pass 22 after reset.

### Pickaxe lane (chat d0c02c65-6465-41aa-8265-0e35db0f604c), title "Repo desk: board and pushes"
- Passes 13, 14, 15, 16 closed. Pass 14 `d49805f9`, pass 15 `14dabd31`, pass 16 `bedea5fb`.
- Rules held: one hit per click, three-swing pattern (down, left diagonal, right diagonal), bare hand does nothing; pickaxe slung over the right shoulder during idle/walk/run/jump and in hand only while swinging; upright in the right fist; R6 `C0` only.
- Pass 16 fixed carry sling and hat clearance, Classic camera bounds during carry, seated `SeatPart` release, tool swap mid-swing, dead or non-finite Health attach refusal and more. 523 pickaxe tests pass.
- Pass 17 was sent and failed on the daily limit. Resend after reset.
- Shoulder carry: `projects/hidden-gems-beta/src/client/PickaxeCarry.luau` + map copy. Sprint wind: `a66ad289`, `SprintWind.luau`.

### Map lane (chat d32c52c7-3d65-4182-979b-59c681beb7aa)
- Passes 16 (`b8cedba6`), 17 (`45d6f17a`), 18 (`3d663274`) closed.
- Pass 18 (20 rounds, 43 tests) fixed: companion card off by default with B toggle kept, VaultDress Pack stones, VaultFix doorway/shaft, loose core 180 s, ore pick-tier hint, Guidance range 9 and one board prompt, TravelDoors range 6 and water-ignoring ray, Deep Well bounded wait and no join banner, VillageCavern Quest post `spawnX`, FallSave floor band, Regrow sanitize, OreNodes Pick default, OreRevamp timer fallback, SeamRush shared seams, GirlCardsClient reveal queue, RusticForms built-tree hiding.
- Pass 19 was started and then stopped by Master. No pass 19 commits on `main` as of `bedea5f`.

### Lighting (local chat bd05c537-30ca-4afd-8ebb-1484a736bfc5 on TahaLaptop)
- Light mood pass `c8c914e6` (cause of the white blowout fixed) and lighting pass 2 `e9380d3b` closed. New `MoodLight.luau` caps map parts at luma 0.60, Neon to Glass, lights 1.6 Brightness / 40 Range, and never dims gems, shards, effects, gem cards or gem girls.
- Master's call: lighting does not need more passes. Do not resume lighting passes; that chat now does NPCs (then game feel).
- Left open: read-only map `Outfitters.luau` belt lantern `C.brightness = 2` and live-place saved lights (`PlazaFill`, `MineMouthFill`, others) are over cap in place source and capped at runtime only. They need a fix at the next allowed save; belt lantern is Boofy's file, logged on `BOARD-BOOFY.md`.

### Studio Play lane on TahaLaptop (local chat adc37650-4034-45b4-91f8-34a3b00fcb5e)
- Pass 16 `ce68fc4f`: 14 of 20 rounds in real Play. Fixed `Guidance.luau` quest accepted notice and `RushHud.luau` line overlap.
- Pass 17 `55183493`: all 20 rounds in real Studio Play on the new lighting, 52 frames in `captures/map-walkaround-pass17/round-01..20/`. Fixed 3 real faults: mine-mouth walkway rail opening (trail to mine mouth now 1.4 s), vault landing moved to (4354, -113, 1112) (walks to arena in 1.5 s), ore node nil `Speed` error in `GemkinMine.luau` (3 clicks now break a node).
- Pass 18 was stopped by the daily limit. It had found a real fault: crawling off the plaza rim made FallSave forget the ground mid-fall ("forgot ground after a move of 61.1 studs"), so the character fell 353 studs to y -354 (HP 100 to 48) instead of being rescued. Its FallSave fix is UNCOMMITTED WIP in the local `mini-me` folder on TahaLaptop. Keep it, check `git status` there before touching anything, and finish it.
- Studio Play is stopped, Studio is in Edit mode.

## Planned / next (do in this order after the limit resets)
1. Resume the stopped work in the same chats, `watch true`:
   - Movement pass 22 (all movement types).
   - Pickaxe pass 17.
   - Local Play pass 18 on TahaLaptop: finish the FallSave fix, then prove in real Studio Play: movement (walk, sprint, jump, crouch/crawl, slide, roll, vault, dash J, boost L, wall run, backward, strafing), pickaxe carry and three-swing pattern, the new lighting, the pass 17 map fixes and the companion card B toggle. Every movement and pickaxe round is TEST ONLY until these frames exist.
   - Map lane: card look redesign first (below), then map pass 19.
2. Card look redesign (map lane), Master's words: "maybe that chat can make the card look better not the picture of the girl but like how the card looks", "the card is too thin idk maybe look more like a Pokemon or yugioh or u could do research into games on roblox and come up wit something".
   - Make the gem girl card itself look better: bolder frame and real card anatomy (frame, art window, name bar, rarity or type strip, stat lines, description page). The girl's portrait art stays.
   - Research Pokemon, Yu-Gi-Oh and popular Roblox card/inventory games first, then build.
   - Keep the approved layout (girl card above the expanded description), full card size in narrow panels, two columns, bible rules (subtle rarity cues, no gold/purple/rainbow, no distinct frame shapes or halos, fallback faces for missing portraits).
   - Companion card: hidden by default, B shows or hides it. Master approved: "we can select if we want to show the card or not".
   - Check the new cards in Studio Play after.
3. NPC lane (local chat bd05c537, TahaLaptop), Master's words: "npc they kinda ugly non functiong and bunched up" and "npc definitely need like 20 passes I mean loo into games on roblox like ours like the forge for example see what type of npcs they have and how they look feel and what's the interaction and take from that".
   - Run repeated full 20-round NPC passes back to back (pass 1, 2, 3, ... about 20 passes).
   - Pass 1 starts with research: The Forge and other Roblox games like Hidden Gems. What NPCs they have, how they look and feel, and how interaction works.
   - Look: blocky classic R6, medieval-rustic and hazy, Roblox-safe, flat classic clothing with public catalog IDs applied by the game where needed, no R15, no welded fake parts, no painterly textures, no trail or aura.
   - Function: each NPC must work. Press E or tap near them to open a dialog text box that opens and closes cleanly, right lines, quest or shop hook works, no Output errors. Dialog like Elden Ring or Blox Fruits: no name over the NPC's head, reveal the name only after talking.
   - Placement: find every cluster where NPCs overlap each other, props or the player path; give each a clear spot on solid ground with walking room, facing the path or player.
   - Idle: natural stand, not a frozen broken pose, turn toward the player when talked to if it fits.
   - Studio frames from the Play chat when Studio is free; otherwise a clear Play checklist.
4. Game feel pass (same local chat after NPC pass 1, queued): hits, breaks, pickups, quest notices, landings, dashes, vault, wall run, doors, card reveal. Keep effects light and simple, no screen shake, no heavy effects. Footsteps already exist in `FootDust.luau` (grass soft step; stone and wood clip-clop on the exact contact beat).
5. Do NOT resume lighting passes. Lighting stays as is.

## Open owner calls (do not decide)
- Sprint lean number, backward sprint block (`Shift+S+A`/`Shift+S+D`), which tier gate is authoritative for the prompt, canonical ability names for pippa/anwe/lyn/letty, the 7 notyet girls, Boofy authorship, 15 old headingless commits.
- Master must also decide: whether HeavyDoor should open, whether the ore refusal text should name the needed pick tier (pass 18 added a tier hint), whether the mine-mouth walkway opening or a sign is better.

## Boofy items logged on `BOARD-BOOFY.md` (read-only files, never edit)
- 320 px `WalletHud`/`GuidanceHud` overlap, `FieldBag.luau:171` price row and price wrap, duplicate shard readouts, `PARTY SOON` label, stale shop toast after a buy, `HudButtons.luau:694` 6 tiers for an 8-tier ladder, `Config` pick tier 1/2 names, map `Outfitters.luau` belt lantern brightness 2.

## Rules that still hold
- R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15.
- Never touch Boofy's 13 read-only files (`HudLayout`, `HudButtons`, `HudClient`, `VillageSnipeHud`, `Shop`, `Outfitters`, `FieldBag`, `HudNotices`, `BagClient`, `Config`, `GuidanceHud`, `WalletHud`, `Boot`) or the 5 protected R6 body/movement files.
- One Studio Play job at a time on TahaLaptop. Never change the lock. No save, no publish unless Master says.
- Every push posts a `FROM: BUCK` heading on `BOARD-BUFFY.md` with a topic starting "claim holds;", dated Central (Chicago) time. Every pass ends by updating `docs/BUCK-HANDOFF.md` and `docs/WHERE-WE-ARE.md`.
- Keep proof frames in the repo, never post them in chat.
