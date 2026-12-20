# Studio Play Pack - Pass 112 (TEST ONLY)

One Studio Play walk instead of twenty checklists. A Studio Play run is the only thing that can close these items. This pack records the walk only: TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. R6 only, C0 only, no Right Shoulder.Transform, no R15. Boofy HUD files untouched, and no player source, protected file, card art, Gemkin data or ladder changed.

**How to use this pack:** do the steps in order. Tick the box when the expected line is true. If a step fails, report only the step number and what you saw, for example `step 14: reveal played twice` or `step 24: two wait lines showed`. Tags: **[Laptop]** = laptop only, **[Phone]** = phone only, **[Both]** = either device (do it on the laptop unless you want to repeat it on the phone).

**Device key:** 60 steps. 44 on laptop or either device, 16 phone only. All 16 phone-only steps are gathered at the end in one sitting, and they keep the same step numbers.

## 1. Spawn and street (steps 1-8)

- [ ] **Step 1 [Laptop]** Cold boot on the laptop into a fresh save. **Expected:** spawn normal, HUD readable, no red Output from TalkBox, GuidanceHud or HudLayout.
- [ ] **Step 2 [Phone]** Cold boot on the phone into a fresh save. **Expected:** spawn normal, HUD fits the narrow screen, text and panels do not overlap. *(Phone only)*
- [ ] **Step 3 [Laptop]** Walk the street, let a Guidance hint finish or clear, then open a talk box. **Expected:** the talk box does not dodge the old banner rect and sits clear only while the banner is visible.
- [ ] **Step 4 [Laptop]** Trigger two hints close together from two sources. **Expected:** one banner shows, the next queues, and the live rect matches the visible banner with no jump.
- [ ] **Step 5 [Both]** Talk to a girl and read her lines. **Expected:** `Ready?`, `Get ready` and `Get ready: now` show in full; no feel pass tag or ready token appears in any HUD, card or prompt.
- [ ] **Step 6 [Both]** Hide the guide with the edge menu while a hint is up, then restore it. **Expected:** the banner turns off, no old rect is avoided, and restoring shows the live banner again.
- [ ] **Step 7 [Phone]** On the phone with the two-row bottom bar, show a hint and a talk box together. **Expected:** the talk box stays clear of the live banner, the guide panel and the bottom bar. *(Phone only)*
- [ ] **Step 8 [Both]** Hold the lantern and swing once. **Expected:** no arc, no pickaxe sound and no pickaxe head movement; the lantern still works; the pickaxe returns clean.

## 2. Plaza (steps 9-16)

- [ ] **Step 9 [Both]** Walk between anwe and coby (5.00 studs apart) and stand still at the midpoint. **Expected:** one prompt settles on one girl and does not flicker between them.
- [ ] **Step 10 [Both]** Tap the anwe prompt, then tap the coby prompt. **Expected:** anwe is met once, the coby prompt appears on the same tap without walking away, and coby is met once.
- [ ] **Step 11 [Laptop]** Take a find by hand, then meet an already-met girl again. **Expected:** the first find pays 25 Shards and 3 EXP once; the repeat pays zero; the reveal plays once.
- [ ] **Step 12 [Phone]** Open the card page over the world party cards, close it, then press B. **Expected:** no world card pokes through the page; closing returns the cards clean; B hides and shows the party cards. *(Phone only)*
- [ ] **Step 13 [Phone]** Open the collection, switch family and rank filters, open a long-name detail card and scroll it. **Expected:** counts still sum to 43, long names wrap in full, and the detail scrolls and closes clean. *(Phone only)*
- [ ] **Step 14 [Phone]** Take a find and watch the reveal cinema on the phone. **Expected:** the reveal shows once; a queued second find promotes once at the end; the page closes clean. *(Phone only)*
- [ ] **Step 15 [Phone]** Set a full party of three, swap one member, press B, leave and rejoin the same save. **Expected:** the party of three stays, one card per slot, hide and show stay clean, and the save restores the party. *(Phone only)*
- [ ] **Step 16 [Both]** Stand with the lead card near a stall wall and at the cliff edge. **Expected:** the card stops before the wall or prop, stays above the ground, and pulls back over ground at the cliff edge.

## 3. Cutting House bench (steps 17-20)

- [ ] **Step 17 [Both]** Walk to the Cutting House bench and stand on it. **Expected:** the bench sits on solid ground, not decor, and no NPC hovers or sinks at the bench.
- [ ] **Step 18 [Both]** Talk to Bram, then cut a core at the bench. **Expected:** Bram's lines show in full, the cut completes with pay and no error.
- [ ] **Step 19 [Phone]** Stand with the lead card beside the Cutting House wall. **Expected:** the card stops before the wall and does not clip through it. *(Phone only)*
- [ ] **Step 20 [Phone]** Open a locked card with the hint `Cutting House bench` or `bottom of the mine` at 320 px width. **Expected:** the hint is readable in full and matches the face card and detail card. *(Phone only)*

## 4. Travel door both ways (steps 21-28)

- [ ] **Step 21 [Both]** Walk into a travel door and press once. **Expected:** one wait line counts from `Wait 8` down to `Wait 1`, with no second line.
- [ ] **Step 22 [Phone]** Watch the wait line on the phone at 280 px width. **Expected:** `Wait 8 more seconds...` and `Wait 1 more seconds...` fit with no wrap and no clipping. *(Phone only)*
- [ ] **Step 23 [Both]** Keep the card page open from `Wait 8` through cooldown end, then close the page. **Expected:** the wait line is hidden while the page is open, clears at the end with no stale `Wait 1`, and the closed page leaves no line.
- [ ] **Step 24 [Both]** Press door A, then door B, then door A again inside one cooldown. **Expected:** one wait line only, it names the last door A, the countdown continues, and no tasks stack.
- [ ] **Step 25 [Both]** Start a wait line, then press a failed route. **Expected:** `This route is not open yet.` wins once, the wait line is gone, both texts never show together, and the next good pass clears it.
- [ ] **Step 26 [Both]** While the wait line runs, listen to the street sound. **Expected:** the street bed stays muted for the whole wait and restores once when the wait ends.
- [ ] **Step 27 [Both]** Travel through a door to the other place and come back through a door. **Expected:** arrival holds normal, no fall, the line clears on success, and the return trip is the same.
- [ ] **Step 28 [Both]** Leave the door zone during a wait, then start another wait and teleport away. **Expected:** the wait cancels, the line clears, no stale `Wait N` remains and no task is left running.

## 5. Great Tree route with a full party (steps 29-32)

- [ ] **Step 29 [Phone]** With a full party of three on the phone, walk the Great Tree route over its stairs and deck. **Expected:** three cards stay spaced on the route, no card falls through, sticks or stays behind. *(Phone only)*
- [ ] **Step 30 [Both]** Take the full party through a travel door to another zone. **Expected:** all three cards arrive at the same slots and none is left behind.
- [ ] **Step 31 [Both]** On the route, stand still for 1.2 s, then walk and jump on a stair. **Expected:** cards settle without jitter and do not snap back; stair clamp keeps them off the floor without floating.
- [ ] **Step 32 [Phone]** Open the card page with the full party on the route, then close it. **Expected:** the page hides all world cards and closing returns all three clean. *(Phone only)*

## 6. Cave (steps 33-35)

- [ ] **Step 33 [Both]** Take the full party into the cave at the mine mouth. **Expected:** the zone changes, cards follow, and no card clips into the cave wall.
- [ ] **Step 34 [Both]** Walk to a cave find spot (for example corin or rook). **Expected:** the prompt appears within 14 studs and not at 15, the meet pays once, and the card hint says `mine mouth`.
- [ ] **Step 35 [Both]** In the cave, show a hint and open a talk box. **Expected:** the box stays clear of the banner and there is no red Output.

## 7. Deep zone (steps 36-38)

- [ ] **Step 36 [Both]** Take the full party down the deep tunnel to the bottom of the mine. **Expected:** cards stay on the floor, do not fall into walls, and the zone hint says `bottom of the mine`.
- [ ] **Step 37 [Both]** Meet a deep find spot (for example sable, tamsin, ines or odile). **Expected:** the prompt appears at 14 studs, the meet pays once, and the card unlocks with the right hint.
- [ ] **Step 38 [Both]** Stand with the lead card at a deep zone wall and beside a deep walker. **Expected:** the card stops before the wall, no NPC hovers or sinks, and no card clips.

## 8. Death and respawn (steps 39-41)

- [ ] **Step 39 [Both]** Die in the cave or deep zone and respawn in another zone. **Expected:** the full party arrives at the respawn spot once each in the same slots and does not walk back from the death zone.
- [ ] **Step 40 [Both]** Die during a pickaxe swing, then respawn. **Expected:** the pickaxe sits normal, no stuck pose, and the first click is one swing starting straight down.
- [ ] **Step 41 [Both]** Die while riding or with the card page open, then respawn. **Expected:** the ride and card page clear, cards follow clean, and nothing stays stuck on screen.

## 9. Card page and a find (steps 42-46)

- [ ] **Step 42 [Both]** Start a travel wait line, open the card page, then close it. **Expected:** the line hides under the page and returns with the current note, or clears if the wait ended, with no overlap.
- [ ] **Step 43 [Phone]** At a find spot for a locked girl, read the face veil and open her detail. **Expected:** the hint is readable, the veil drops on meet, and face and detail show the same hint. *(Phone only)*
- [ ] **Step 44 [Phone]** Take a find by hand and read the reward text. **Expected:** the first find shows 25 Shards and 3 EXP once, a repeat pays zero, and no marker text appears. *(Phone only)*
- [ ] **Step 45 [Phone]** Close the page after a reveal and return to the world. **Expected:** the party stays in place, cards redraw clean and no page overlay remains. *(Phone only)*
- [ ] **Step 46 [Phone]** Reopen the collection at 280 px and read the longest hints: `Wellmouth street`, `Wellmouth plaza`, `Cutting House bench`, `bottom of the mine`, `Great Tree route`. **Expected:** each hint fits and is readable in full. *(Phone only)*

## 10. Pickaxe basics (steps 47-60)

- [ ] **Step 47 [Both]** Equip the wood pickaxe and stand idle. **Expected:** the pickaxe rests on the shoulder normal and the HUD stays clean.
- [ ] **Step 48 [Both]** Click three times at a normal pace at a seam. **Expected:** the swings go straight down, left diagonal, right diagonal; one click makes one arc and one hit.
- [ ] **Step 49 [Both]** Hold the mouse button down at a seam. **Expected:** record whether it repeats swings; one click should make one hit (known decision MINE-HIT).
- [ ] **Step 50 [Both]** Swap wood to uranium and click at once; rejoin and click at once. **Expected:** the first click uses the new tier gap (0.703 s uranium) and no beat is skipped.
- [ ] **Step 51 [Both]** Swing wood, then uranium, then each neighbour tier. **Expected:** wood has the higher pitch and smaller arc; uranium has the lower pitch and bigger arc; every neighbour pair differs.
- [ ] **Step 52 [Both]** Stand 13.0 studs and 13.2 studs from a seam, with wood and with uranium. **Expected:** 13.0 hits and 13.2 never hits, even though the uranium slash looks 20% bigger.
- [ ] **Step 53 [Both]** Hold each of the eight tiers in hand, then stow it. **Expected:** record the crosswise in-hand hold (known GRIP); the stowed head sits on the shaft end.
- [ ] **Step 54 [Both]** Swap through all eight tiers with a missing MeshPart template. **Expected:** visible part fallback, no invisible pickaxe, one missing-tier report per missing tier, no error.
- [ ] **Step 55 [Both]** Swap tiers 30 times in 10 seconds, then equip and unequip all eight tiers ten times each. **Expected:** the last tier wins, no error or spam, no stacked swing or arc or sound, and the next swing is normal.
- [ ] **Step 56 [Both]** Switch to the lantern, then bare hand, then back to the pickaxe. **Expected:** no carry, arc, pickaxe sound or head movement on the lantern or bare hand; the lantern works; the pickaxe returns clean at stage 1.
- [ ] **Step 57 [Both]** Start a swing and leave the game at once; rejoin the same save. **Expected:** pickaxe normal, no stuck pose, ready lines once per session, first click one swing.
- [ ] **Step 58 [Both]** Swing in a fight, then cause a tagged fault twice in one second. **Expected:** per-hit Juice diagnostics stay silent; protected `[Mining]` and `[Swing]` lines may stay (known PRINTS); ready lines once; both faults print after ready.
- [ ] **Step 59 [Both]** Check Output and all visible text after the fight. **Expected:** no marker, feel pass tag or ready token in HUD, card or prompt, and no red errors.
- [ ] **Step 60 [Phone]** On the phone, carry and swing all eight tiers and check the phone layout. **Expected:** hit numbers, arcs and bars fit the phone, play no error, and the pickaxe stays normal. *(Phone only)*

## Phone-only sitting (do these 16 steps together)

Do these steps in one sitting on the phone. They are the same numbers as above, so report a failure by the same number.

- [ ] **Step 2** Cold boot on phone into a fresh save. **Expected:** spawn normal, HUD fits, no overlap.
- [ ] **Step 7** Narrow two-row hint and talk together. **Expected:** talk box clear of banner, guide panel and bar.
- [ ] **Step 12** Card page over world party cards, close, press B. **Expected:** no card pokes through; cards return clean.
- [ ] **Step 13** Collection filters, long-name detail and scroll. **Expected:** counts sum to 43, text wraps in full, scroll clean.
- [ ] **Step 14** Reveal cinema and queued second find. **Expected:** reveal once, second promotes once.
- [ ] **Step 15** Full party swap, B hide, rejoin same save. **Expected:** party of three restored, one card per slot.
- [ ] **Step 19** Lead card beside Cutting House wall. **Expected:** no clip through the wall.
- [ ] **Step 20** Locked hint `Cutting House bench` or `bottom of the mine` at 320 px. **Expected:** readable in full, matches face and detail.
- [ ] **Step 22** Phone wait line at 280 px. **Expected:** `Wait 8...` and `Wait 1...` fit with no wrap or clip.
- [ ] **Step 29** Full party on Great Tree route, stairs and deck. **Expected:** spaced cards, no fall-through or stuck card.
- [ ] **Step 32** Full party card page on route, then close. **Expected:** hides all world cards, returns all three clean.
- [ ] **Step 43** Locked find veil and detail at a find spot. **Expected:** hint readable, veil drops, face and detail match.
- [ ] **Step 44** Take a find and read reward text. **Expected:** 25 Shards and 3 EXP once, repeat zero, no marker text.
- [ ] **Step 45** Close page after reveal. **Expected:** party stays, cards redraw clean, no overlay remains.
- [ ] **Step 46** Collection at 280 px, longest hints. **Expected:** all five hints fit and are readable in full.
- [ ] **Step 60** Carry and swing all eight tiers on phone. **Expected:** layout fits, no error, pickaxe normal.

## Where these steps come from

- Pickaxe lane: `docs/PICKAXE-FEEL-PASS104.md` to `docs/PICKAXE-FEEL-PASS110.md` (grip, fallback, curve gaps, pitch and arc, reach, two-player seam, lantern, rapid equip, leave mid-swing, faults, visible text, pickaxe basics).
- Card lane: `docs/CARD-AUDIT-PASS63.md`, `docs/CARD-AUDIT-PASS64.md`, `docs/CARD-AUDIT-PASS66.md`, `docs/CARD-AUDIT-PASS70.md`, `docs/CARD-AUDIT-PASS71.md`, `docs/CARD-AUDIT-PASS72.md`, `docs/CARD-AUDIT-PASS73.md` (finds, close pair, card page, filters, reveal, party, travel, death, reward, long names).
- NPC lane: `docs/NPC-AUDIT-PASS63.md`, `docs/NPC-AUDIT-PASS64.md` (hint banner, talk box, live rect, narrow phone bar, red Output).
- Map lane: `docs/MAP-AUDIT-PASS64.md` to `docs/MAP-AUDIT-PASS67.md` (Cutting House bench, travel doors, wait line, card open over line, failed route, sound mute, two doors, leaving zone), plus the bench and clue checks from `docs/MAP-AUDIT-PASS17.md` and `docs/MAP-AUDIT-PASS20.md`.

## Close-out (2026-12-19 20:16 CST (Saturday))

Close-out commit `183ac9c51`. Pass 112 is TEST ONLY: docs, tests and close-out only. Docs task only. TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. No player source, protected file, card art, Gemkin data or ladder changed. Boofy HUD files untouched.

### Checks
- Fail-first before links and board heading existed: `Ran 20 tests in 0.010s FAILED (failures=20)`.
- After links and heading: `Ran 20 tests in 0.464s OK`.
- Proof logs: `captures/pickaxe-feel-pass112/logs/fail-first.txt`, `tests.txt`.
- 20 `pickaxe feel pass 112` TEST ONLY ledger rows.
- Count mirror: `11078` tests after merging fresh origin main (10935 before the origin NPC audit pass 65 merge).
- `python3 scripts/proof_ledger.py --check`: clean.
- `python3 scripts/queue_check.py`: `QUEUE OK`.

### After the Play run

Fill the tick boxes by step number only. A failed step closes when a later pass fixes it and the same step passes. The pack itself records no Play frames; only a real Studio Play run can close these owed items.


## Merge note

Merged fresh origin main `9632a7172` (NPC audit pass 65) into pickaxe feel pass 112 keeping both sides: board headings, handoff, current state and where-we-are are the union, progress checks deduped, README refreshed by `maintain.py --write --tests 11078`, 20 tests pass, 20 ledger rows present. Count mirror after merge is 11078 (10935 before merge).
