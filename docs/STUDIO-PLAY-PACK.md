# Studio Play Pack - Pass 112 (TEST ONLY)

Two short Studio Play sittings, 25 steps in all. Sitting 1 is on the laptop and takes about 15 minutes. Sitting 2 is on the phone and takes about 5 minutes.

A Studio Play run is the only thing that can close these owed items. This pack records the walk only: TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. Boofy HUD files untouched, and no player source, protected file, card art, Gemkin data or ladder changed.

**How to report a fault:** tick the box when the expected line is true. If a step fails, report the step number and what you saw, for example `step 12: card jittered on the deck` or `step 20: one tap opened two cards`.

## Sitting 1 - Laptop, world order (steps 1-18)

### Spawn and street sound (steps 1-3)

- [ ] **Step 1** Cold boot on the laptop into a fresh save and walk the street. **Expected:** spawn is normal, the street sound plays, the HUD is readable, and Output has no red errors.
- [ ] **Step 2** Let a guidance hint show and clear, then open a talk box. **Expected:** the talk box sits clear of the live hint banner and does not jump.
- [ ] **Step 3** Hold the lantern and swing once. **Expected:** no pickaxe arc, sound or head movement; the lantern still works; the pickaxe returns clean.

### Plaza (steps 4-6)

- [ ] **Step 4** Stand still midway between anwe and coby at the plaza. **Expected:** one prompt settles on one girl and does not flicker.
- [ ] **Step 5** Answer the prompt, then answer the other girl. **Expected:** both girls are met once and no prompt needs a step away.
- [ ] **Step 6** Take a find, then meet an already-met girl again. **Expected:** the first find pays 25 Shards and 3 EXP once, the repeat pays zero, and the reveal plays once.

### Cutting House bench and indoor bed (steps 7-8)

- [ ] **Step 7** Walk to the Cutting House bench and stand on it. **Expected:** the bench is solid ground and the indoor sound bed fades in; no NPC hovers or sinks.
- [ ] **Step 8** Talk to Bram, cut a core at the bench, then walk away. **Expected:** Bram's lines show in full, the cut pays with no error, and the indoor sound bed fades out when you leave.

### One travel door out and back (steps 9-10)

- [ ] **Step 9** Use one travel door to another zone. **Expected:** one wait line counts down from `Wait 8` to `Wait 1`, the street sound stays muted through the wait, and an arrival cue plays in the new zone.
- [ ] **Step 10** Use the same door to come back. **Expected:** one wait line counts down, the arrival cue plays, and the party and cards are intact.

### Great Tree route with a full party (steps 11-12)

- [ ] **Step 11** Set a full party of three and take the Great Tree route. **Expected:** all three arrive and no companion falls off the route or deck.
- [ ] **Step 12** Walk the Great Tree stairs and deck, then stand still for 1.2 s. **Expected:** every card settles without jitter and none clips or sticks on a stair or railing.

### Cave and deep zone (steps 13-14)

- [ ] **Step 13** Enter the cave at the mine mouth and go to the cave find spot. **Expected:** the zone changes, the find prompt shows at 14 studs and not at 15, and the mine mouth hint and talk box are clear.
- [ ] **Step 14** Enter the deep zone and walk to its find spot. **Expected:** the zone changes, the deep find prompt shows, and the deep floor and wall are solid with no floating NPC.

### One death and respawn (step 15)

- [ ] **Step 15** Die in the cave or deep zone, then wait for the respawn. **Expected:** one respawn at the bed with one clean fade and sound, party slots intact, one respawn only, and no walk back to the death spot.

### Pickaxe check (steps 16-18)

- [ ] **Step 16** Click once on a rock with the wood pickaxe. **Expected:** one click makes one arc and one hit, with one hit sound.
- [ ] **Step 17** Click three times slowly and watch the swing order. **Expected:** the three swings go straight down, then left, then right.
- [ ] **Step 18** Equip the pickaxe and look at the hand. **Expected:** the pickaxe sits in the hand at the grip, with no gap, float or snap to another spot.

## Sitting 2 - Phone (steps 19-25)

- [ ] **Step 19** On the phone, open the card page and switch the family and rank filters. **Expected:** the page opens over the world cards with none poking through, the filters work, and counts sum to 43.
- [ ] **Step 20** Tap one card once with one finger. **Expected:** exactly one card opens on one tap.
- [ ] **Step 21** Drag a finger across a card and let go. **Expected:** no card opens and nothing is tapped by the drag.
- [ ] **Step 22** Take a find on the phone and watch the reveal. **Expected:** 25 Shards and 3 EXP pay once, the reveal plays once, the page closes clean, and no marker text shows.
- [ ] **Step 23** While riding, trigger a talk prompt. **Expected:** the talk prompt and box are readable and clear of the HUD and bottom bar.
- [ ] **Step 24** Use a travel door wait line on the narrow phone screen. **Expected:** one wait line fits from `Wait 8` to `Wait 1` with no wrap or clip.
- [ ] **Step 25** Press B once, then press B again. **Expected:** the first B hides the world cards and the second B shows them again, with nothing left overlapping.

## Where these steps come from

- Pickaxe lane: `docs/PICKAXE-FEEL-PASS104.md` to `docs/PICKAXE-FEEL-PASS110.md` (grip, fallback, curve gaps, pitch and arc, reach, lantern, rapid equip, leave mid-swing, faults, visible text, pickaxe basics).
- Card lane: `docs/CARD-AUDIT-PASS63.md`, `docs/CARD-AUDIT-PASS64.md`, `docs/CARD-AUDIT-PASS66.md`, `docs/CARD-AUDIT-PASS70.md`, `docs/CARD-AUDIT-PASS71.md`, `docs/CARD-AUDIT-PASS72.md`, `docs/CARD-AUDIT-PASS73.md` (finds, close pair, card page, filters, reveal, party, travel, death, reward, long names).
- NPC lane: `docs/NPC-AUDIT-PASS63.md`, `docs/NPC-AUDIT-PASS64.md` (hint banner, talk box, live rect, narrow phone bar, red Output).
- Map lane: `docs/MAP-AUDIT-PASS64.md` to `docs/MAP-AUDIT-PASS67.md` (Cutting House bench, travel doors, wait line, failed route, sound mute, two doors, leaving zone), plus the bench and clue checks from `docs/MAP-AUDIT-PASS17.md` and `docs/MAP-AUDIT-PASS20.md`.

## Close-out

Close-out commit `8e47ef5bf`. Pass 112 is TEST ONLY: docs, tests and close-out only. TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. No player source, protected file, card art, Gemkin data or ladder changed. Boofy HUD files untouched.

- 20 pass 112 tests pass: `Ran 20 tests in 0.520s OK`. Proof in `captures/pickaxe-feel-pass112/logs/tests.txt`.
- 20 `pickaxe feel pass 112` TEST ONLY ledger rows.
- Count mirror is 11098 after merging fresh origin main (Map audit pass 68).
- `proof_ledger.py --check` and `queue_check.py` pass.

### After the Play run

Fill the tick boxes by step number only. A failed step closes when a later pass fixes it and the same step passes. Only a real Studio Play run can close these owed items.


## Merge note

Merged fresh origin main (Map audit pass 68) into pickaxe feel pass 112 keeping both sides: board headings, progress checks deduped, README refreshed by `maintain.py --write --tests 11098`, 20 tests pass, 20 ledger rows present. Count mirror after merge is 11098.
