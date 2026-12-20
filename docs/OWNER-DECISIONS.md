# Owner decisions - Pass 111 + Card Audit Pass 80 + Pickaxe Feel Pass 115 + Pickaxe Feel Pass 116 + NPC Audit Pass 70 + Card Roster Pass 83 (TEST ONLY)

**Studio Play pack:** `docs/STUDIO-PLAY-PACK.md` - two short Studio Play sittings, 25 steps in all: laptop sitting 1 in world order (steps 1-18) and phone sitting 2 (steps 19-25), each step with a number, tick box, one action and one expected result; report a fault by step number. A Play run is the only thing that can close the owed Play items. Pickaxe Feel Pass 112 (TEST ONLY, docs only).

One decision pack for Arslan. Every open item from the pass docs across the lanes is here. Answer with the short label and the letter or word you pick. Example: `CURVE B, GRIP yes, PRINTS quiet, ART yes`.

**Contents:** [CURVE](#CURVE), [GRIP](#GRIP), [PRINTS](#PRINTS), [BUILD](#BUILD), [MINE-HIT](#MINE-HIT), [MINE-DRAG](#MINE-DRAG), [MINE-RESET](#MINE-RESET), [SYNC](#SYNC), [ART](#ART), [SPACING](#SPACING), [TOAST](#TOAST), [GEMKIN](#GEMKIN), [SAVE](#SAVE), [TALK](#TALK), [AWARD](#AWARD), [SHAPE](#SHAPE), [TEXT-CASE](#TEXT-CASE), [TEXT-ROLE](#TEXT-ROLE), [TEXT-BOND](#TEXT-BOND), [TEXT-HINT](#TEXT-HINT), [TEXT-DASH](#TEXT-DASH), [TEXT-PLACE](#TEXT-PLACE), [TEXT-HERIT](#TEXT-HERIT), [PARSE-MOVE](#PARSE-MOVE), [MOVE-LAYER](#MOVE-LAYER), [LIVE-PARTY](#LIVE-PARTY), [GEMKIN-MAP](#GEMKIN-MAP), [MINING-DUP](#MINING-DUP), [UNUSED-SET](#UNUSED-SET), [TEXT-NPC-1](#TEXT-NPC-1), [TEXT-NPC-2](#TEXT-NPC-2), [TEXT-NPC-3](#TEXT-NPC-3), [TEXT-NPC-4](#TEXT-NPC-4), [ROSTER-1](#ROSTER-1), [ROSTER-2](#ROSTER-2), [ROSTER-3](#ROSTER-3), [ROSTER-4](#ROSTER-4).

## One screen summary

- Total decisions: **37** (16 old + 7 card text + 5 pass 115 + 1 pass 116 + 4 NPC pass 70 + 4 card roster pass 83; 34 need an answer, 3 marked no decision needed, fixed).
- Plain fault fixes: **16** (12 old open + PARSE-MOVE open + 3 card text marked no decision needed, fixed: TEXT-ROLE, TEXT-DASH, TEXT-PLACE).
- Needs your call: **5** (MOVE-LAYER, LIVE-PARTY, GEMKIN-MAP, MINING-DUP, UNUSED-SET).
- Taste choices: **16** (CURVE, SPACING, AWARD, SHAPE, TEXT-CASE, TEXT-BOND, TEXT-HINT, TEXT-HERIT, TEXT-NPC-1, TEXT-NPC-2, TEXT-NPC-3, TEXT-NPC-4, ROSTER-1, ROSTER-2, ROSTER-3, ROSTER-4).
- Open decisions needing an answer: **34**.
- **Block work now (14):** CURVE, GRIP, PRINTS, BUILD, MINE-HIT, MINE-DRAG, MINE-RESET, SYNC, TOAST, SAVE, TALK, GEMKIN, PARSE-MOVE, MINING-DUP.
- **Can wait (20):** ART, SPACING, AWARD, SHAPE, TEXT-CASE, TEXT-BOND, TEXT-HINT, TEXT-HERIT, MOVE-LAYER, LIVE-PARTY, GEMKIN-MAP, UNUSED-SET, TEXT-NPC-1, TEXT-NPC-2, TEXT-NPC-3, TEXT-NPC-4, ROSTER-1, ROSTER-2, ROSTER-3, ROSTER-4.
- **No decision needed, fixed (3):** TEXT-ROLE, TEXT-DASH, TEXT-PLACE.
- Plain fault fix with no taste (1 of 5): PARSE-MOVE.
- Needs your call (5 of 5): MOVE-LAYER, LIVE-PARTY, GEMKIN-MAP, MINING-DUP, UNUSED-SET.
- NPC Audit Pass 70 adds decisions 30 to 33 from `docs/NPC-TEXT-AUDIT.md` after Pass 116 decision 29 UNUSED-SET: four taste calls, no plain faults left open. Docs and lane fixes only: no read-only HUD file, protected pickaxe/tool file, movement file or mine file changed. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. Boofy HUD files untouched.
- Card Roster Pass 83 adds decisions 34 to 37 from `docs/CARD-ROSTER-AUDIT.md`: four first-ability name differences between the card table (`Roster.luau`) and the live mining table (`GemkinMining.luau`) for pippa, anwe, lyn and letty. They are real design differences, not typos; the card values stay unchanged and each has one recommendation. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. No art, palette, font or art contract changed; protected files and Boofy HUD files untouched.
- Pass 115 adds decisions 24 to 28 from `docs/PARSE-AUDIT.md` and `docs/MODULE-AUDIT.md`. It changes no player source, no movement file, no mine file, no protected file, no card art and no Gemkin data. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. Boofy HUD files untouched.
- Pass 116 adds decision 29 UNUSED-SET from `docs/UNUSED-MODULES.md`: 225 unused modules sorted into 125 direct Studio scripts, 59 test-only, 4 runtime name strings and 37 truly unreferenced; safest later group is 12. It changes no player source, no movement file, no mine file, no protected file, no card art and no Gemkin data. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. Boofy HUD files untouched.
- Fast path if you agree with every recommendation:
  - `CURVE B, GRIP fix, PRINTS quiet, BUILD once, MINE-HIT one, MINE-DRAG fix, MINE-RESET listener, SYNC yes, ART yes, SPACING wait, TOAST 14, GEMKIN clean, SAVE fix, TALK writer, AWARD keep, SHAPE A, TEXT-CASE A, TEXT-BOND A, TEXT-HINT A, TEXT-HERIT A, TEXT-ROLE fixed, TEXT-DASH fixed, TEXT-PLACE fixed, PARSE-MOVE fix, MOVE-LAYER keep hook, LIVE-PARTY keep hook, GEMKIN-MAP keep probe, MINING-DUP separate, UNUSED-SET later, TEXT-NPC-1 keep, TEXT-NPC-2 update, TEXT-NPC-3 keep, TEXT-NPC-4 keep, ROSTER-1 keep both, ROSTER-2 keep both, ROSTER-3 keep both, ROSTER-4 keep both`.
- This pass changes no player source, no protected file, no ladder, no card art and no Gemkin data. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. Boofy HUD files untouched.

<a id="CURVE"></a>
## 1. CURVE - Pickaxe tier curve (Taste, block now)

- **Question:** Should tier prices and swing speed stay as they are, or should the curve be made fair now?
- **Options:** A = speed only, raise swing speed to match price. B = price only, cut the top two tier prices to match current speed. C = both at the protected floor, top two gaps to 0.700 s and top two prices cut to match.
- **Real numbers:** Gaps now run 0.900 s wood to 0.703 s uranium. Top seam: 16 hits, 3 swings with uranium, breaking hit at 1.406 s, next slot at 2.109 s. A needs gaps 0.33615 s down to 0.00455 s and a top break at 0.00910 s, below the 0.70 s floor and 0.6667 s clip. B cuts obsidian 21000 to 9372 (-55.37%) and uranium 48000 to 9679 (-79.84%), top break stays 1.406 s. C sets obsidian and uranium gaps to 0.700 s and both prices to 9720, top break 1.400 s (only 0.006 s faster).
- **If we do nothing:** Prices keep rising 2.29x-2.60x per step while break speed rises only 1.03x-1.04x. The top two tiers stay expensive for a very small speed gain. Nothing breaks. No ladder value is changed in this pass.
- **Recommendation:** **B**. It fixes the price-to-speed mismatch with no ladder floor, clip or animation change. A is not legal under the current protected floor and clip. C buys only 0.006 s for a large price cut.

<a id="GRIP"></a>
## 2. GRIP - In-hand grip in protected Pickaxe.luau (Plain fault fix, block now)

- **Question:** Should the in-hand pickaxe grip use the 3.3-stud handle axis instead of the short side of the mesh?
- **Options:** Fix protected Pickaxe.luau to use the longest axis Y. Or leave it and keep the pickaxe turning crosswise in the hand.
- **Real numbers:** All five owned meshes are Y-long at 3.30000 studs. Protected grip uses size.X and gives C1.X 0.09630 to 0.09928 studs for all eight tiers. Correct longest-axis C1 is 1.26489 studs (0.3833 of the handle, 0.38511 studs from the butt, 11.67%). Error is 1.16561 to 1.16859 studs; the hand sits 0.02932 to 0.03023 studs inside the shaft side face.
- **If we do nothing:** The pickaxe turns crosswise in the hand on every tier. Stowed carry already uses the correct longest axis, so hand and shoulder do not match.
- **Recommendation:** **Fix it** in protected Pickaxe.luau: use C1 (0, 1.26489, 0) on the Y axis for Y-long meshes. This is a plain fault, not taste.

<a id="PRINTS"></a>
## 3. PRINTS - [Mining] and [Swing] fight prints in Output (Plain fault fix, block now)

- **Question:** Should protected per-swing Output prints stay during a fight?
- **Options:** Keep them. Remove them. Or put them behind a debug switch that is off by default.
- **Real numbers:** Protected PhysicalMining prints `[Mining] ... swing ...` and `[Mining] hit point ...` on every landed swing. Protected MineLifeClient prints `[Swing] ...` lines, including `[Swing] click ignored` during cooldown. Lane Juice is already quiet except ready lines and genuine faults.
- **If we do nothing:** Output fills with per-swing lines in every fight. Players and testers cannot read real faults easily. Performance is not affected.
- **Recommendation:** **Quiet by default** in protected PhysicalMining and MineLifeClient. Keep genuine warning and error lines. Put developer traces behind an off-by-default debug switch.

<a id="BUILD"></a>
## 4. BUILD - Pickaxe.build missing-mesh print (Plain fault fix, block now)

- **Question:** Should the protected missing-mesh line print on every build or once per tier per session?
- **Options:** Keep per-build print. Dedupe to once per tier per session. Remove it.
- **Real numbers:** Protected Pickaxe.build falls back to two visible Parts (shaft 3.30 x 0.18 x 0.18, head 2.20) and prints `[Pick] <tier>: no mesh in ReplicatedStorage.ToolMeshes.<template>, part fallback stands in ...` on every build. Lane Carry already reports missing tier once per tier per session, 8 lines total for all five meshes missing.
- **If we do nothing:** A rebuild or swap to a missing tier repeats the protected line. It is noise only; the visible fallback works and there is no error.
- **Recommendation:** **Dedupe to once per tier per session** in protected Pickaxe.build, matching the lane report. Keep the line because it names the missing folder.

<a id="MINE-HIT"></a>
## 5. MINE-HIT - One hit per click in protected MineLifeClient (Plain fault fix, block now)

- **Question:** Should one mouse click make exactly one swing and one hit?
- **Options:** Keep held-press repeat. Make one click one swing and stop the loop after one. Keep hold-to-repeat only as a separate deliberate option.
- **Real numbers:** In protected MineLifeClient, mouse Begin calls `beginPress(input, false)`, which starts `held` and `startPatternLoop()`. A held mouse press keeps the pattern loop running after recovery and server confirmation. The lane rule and handoff already say one hit per click. Touch and keyboard are not the problem; mouse hold is.
- **If we do nothing:** Holding the mouse button gives repeated swings (machine-gun), against the one hit per click rule.
- **Recommendation:** **One click, one swing.** Stop the mouse pattern loop after one swing and send one hit. Keep waiting for cooldown only if you later ask for a separate hold mode.

<a id="MINE-DRAG"></a>
## 6. MINE-DRAG - Mouse drag cancel in protected MineLifeClient (Plain fault fix, block now)

- **Question:** Should a mouse drag cancel a swing the same way a touch drag does?
- **Options:** Fix `finishPress` so the drag slop applies to mouse too. Or leave mouse drag uncancelled.
- **Real numbers:** `finishPress` applies the `TOUCH_TAP_SLOP` (18 px) drag cancel only when `press.touch` is true. A mouse drag never cancels the press in protected MineLifeClient. Lane Juice already stops drag arcs and drag hit juice.
- **If we do nothing:** A player who drags the mouse to look around can still fire a swing on release.
- **Recommendation:** **Fix it** in protected MineLifeClient: apply the same 18 px straight-line slop to mouse press and touch. One rule for both inputs.

<a id="MINE-RESET"></a>
## 7. MINE-RESET - Pattern reset listener in protected MineLifeClient (Plain fault fix, block now)

- **Question:** Should an in-place tier swap reset the three-swing pattern to stage 1?
- **Options:** Add a `HG_PickSwingReset` listener in protected MineLifeClient that calls `patternReset` and publishes idle stage 0. Or leave it and rely on Equipped and respawn resets only.
- **Real numbers:** The three-swing pattern down, left, right lives in protected MineLifeClient. It resets on Tool.Equipped, Tool.Unequipped, CharacterAdded, death and a 1.0 s pause. It has no listener on `HG_PickSwingReset`. An in-place tier swap that does not re-equip can leave `pattern.nextStage` at left or right.
- **If we do nothing:** After a tier swap the next click can start at stage 2 or 3 instead of straight down, until a pause, re-equip, death or respawn.
- **Recommendation:** **Add the listener** in protected MineLifeClient: `HG_PickSwingReset` calls `PickaxeClip.patternReset(pattern)` and `publishPattern(0, "idle", false)`.

<a id="SYNC"></a>
## 8. SYNC - Pass 98 Part A map sync of 37 differing copies (Plain fault fix, block now)

- **Question:** Should the 37 differing BETA and map copies be synced, and old test pins refreshed?
- **Options:** Sync map copies from BETA in one dedicated map-sync pass and refresh old pins. Or leave the map behind and keep report-only.
- **Real numbers:** Pass 98 Part A lists 37 files whose BETA and map copies differ. 17 were introduced by origin commits `cd93ddcee`, `8f0f137a2` and `439ef1ae3`; 20 already differed before that range. A working example is PickaxeSwing RENDER_PRIORITY moved from Character +10 to +16; PickaxeLadder and PickaxeTiers changed the second currency key from `glimmer` to `exp`; Config values such as qualityShardRate and corePay changed. Parity tests fail on the affected pairs, and old price/glimmer and movement pins fail.
- **If we do nothing:** The map keeps running older code than BETA for 37 files. Parity and old-pin tests stay red, so a real regression can hide in the noise.
- **Recommendation:** **Sync** all 37 map copies from BETA in one dedicated pass, then refresh only the old pins broken by those origin commits. Keep the 3 protected Pickaxe mismatches from pass 110 inside the same sync approval. Do not hand-edit values.

<a id="ART"></a>
## 9. ART - 43 missing card art files (Plain fault fix, can wait)

- **Question:** Should the artist deliver the 43 missing girl portraits?
- **Options:** Artist delivers 43 JPEGs using `docs/CARD-ART-CONTRACT.md` and the checker. Or keep the drawn fallback portraits only.
- **Real numbers:** All 43 `assets/card-art/<id>.jpg` files are missing; the folder holds only its README. Contract: JPEG `.jpg`, exact 132 x 200 px, 33:50 (0.66), 512 KB max, one file per girl id, face and shoulders in the top half. Check a drop folder with `python3 scripts/test/card_art_check.py <folder>`; it prints OK or the exact fault and ends `CARD ART CHECK: OK - 43/43 files ready`. The drawn fallback already works on every card with no blank window and no error.
- **If we do nothing:** Every card shows the drawn fallback. The game works, but no girl has painted art.
- **Recommendation:** **Yes, artist delivers 43 files** with the contract and checker. No code change is needed. This can wait because the fallback holds today.

<a id="SPACING"></a>
## 10. SPACING - Find spacing at 28 studs (Taste, can wait)

- **Question:** Should the find spots be spread out to a minimum of 28 studs?
- **Options:** Keep current placement. Move the 59 overlapping pairs under 14 studs. Move all 94 pairs under 28 studs. 
- **Real numbers:** There are 29 non-mine find spots. 59 pairs sit under 14 studs (the meet radius) and overlap; 35 more pairs sit between 14 and 28 studs. Moving to a 28-stud minimum (twice the 14-stud meet radius) needs 94 pair moves. Closest pair is anwe and coby at 5.00 studs. Pass 66 already fixes prompt refresh on the same tap and stops prompt flicker with a 1.5-stud switch margin.
- **If we do nothing:** Two girls can stand in one prompt zone, but only one prompt shows at a time and the second appears on the same tap. The player can still meet both.
- **Recommendation:** **Wait.** Keep current placement while the prompt logic handles close pairs. If a placement pass opens, move all 94 pairs to at least 28 studs in one map pass, not only the 59 overlaps.

<a id="TOAST"></a>
## 11. TOAST - HUD find toast 16 against server meet radius 14 (Plain fault fix, block now)

- **Question:** Should the HUD find toast say 14 studs to match the server, or should the server change to 16?
- **Options:** Keep server 14 as authoritative and align the read-only HUD toast to 14. Or raise the server meet radius to 16.
- **Real numbers:** Server `MEET_RADIUS` and `FIND_RADIUS` are 14 studs. The read-only HUD find toast currently says 16 studs, a 2-stud mismatch. Every card pass from 58 to 75 records that server 14 is right. Boofy HUD files are untouched.
- **If we do nothing:** The HUD promises 16 studs but a girl only meets at 14. A player can stand at 15 studs, see the toast range, and get no prompt.
- **Recommendation:** **Keep server 14 and change the HUD toast to 14.** This is a small HUD edit and needs Boofy/owner approval because HUD files are read-only in the card lane.

<a id="GEMKIN"></a>
## 12. GEMKIN - Eight girls and Gemkin ore rows (Plain fault fix, block now)

- **Question:** Should all 43 girls also appear in the open ore pool rows, and should the extra ore ids be cleaned up?
- **Options:** Leave find-only and keep the mismatched ore rows. Add one pool row per missing girl and clean the extra ore ids. Add the 8 pool rows only.
- **Real numbers:** 8 roster girls have no open GemkinPools row: brannoc, corin, ines, odile, orla, rook, sable, tamsin. All 8 are obtainable today from built find spots: brannoc and orla on the Great Tree route, corin and rook at the mine mouth cave, ines, odile, sable and tamsin in the deep mine zone. GemkinMining has 7 extra ids not in Roster: halo, isolde, nellmoon, oren, roselle, sakura, vireo. GemkinPools has 3 extra map girls not in Roster: nessagill, orieltallow, tamwick.
- **If we do nothing:** All 43 girls can still be met at their find spots, but the 8 cannot drop from open ore pools. The 10 extra ore ids stay unused and can confuse future data work.
- **Recommendation:** **Clean it in one Gemkin data pass:** add one pool row `girls` entry per missing girl (for example sable on a floor 2 Deep row), and remove or align the 7 + 3 extra ids. Gemkin data stays untouched in this pass.

<a id="SAVE"></a>
## 13. SAVE - Save.hydrate non-table cards (Plain fault fix, block now)

- **Question:** Should Save.hydrate accept a bad non-table `cards` value and let the card save migration repair it?
- **Options:** Make Save.hydrate treat a non-table `cards` value as an empty table and run the GirlCards migration. Or leave the hard reject.
- **Real numbers:** Save.hydrate rejects a non-table `cards` value before `GirlCards.saved` can migrate it. This is a protected Save.luau fault reported since card pass 59. A player with a corrupted or old-shaped `cards` field loses the card migration path.
- **If we do nothing:** A malformed `cards` value blocks the female card save repair and may lose met girls or party state on load.
- **Recommendation:** **Fix Save.hydrate** to use an empty table for non-table `cards` and let the existing migration run. Plain fault fix in protected Save.luau.

<a id="TALK"></a>
## 14. TALK - HG_TalkOpen has no writer (Plain fault fix, block now)

- **Question:** Should something write `HG_TalkOpen` when a talk box opens and closes?
- **Options:** Add the writer in the talk box/server path. Or remove the unused read from GirlCompanions.
- **Real numbers:** GirlCompanions reads `HG_TalkOpen`, but no writer exists in the repo. Reported since card pass 59. The read is meant to hide or hold companion cards while a talk box is open; with no writer it never becomes true.
- **If we do nothing:** Companion cards do not know a talk box is open, so they can overlap the talk UI. No crash.
- **Recommendation:** **Add the writer** in the protected owner/NPC path: set `HG_TalkOpen` true on talk open and false on talk close, and clear it on player leave. Keep GirlCompanions read unchanged.

<a id="AWARD"></a>
## 15. AWARD - First-find award 25 Shards + 3 second currency (Taste, can wait)

- **Question:** Are 25 Shards plus 3 of the second currency right for a first find, paid once, and zero on repeat?
- **Options:** Keep 25 Shards + 3 once and 0 on repeat. Change the amounts or pay a repeat amount.
- **Real numbers:** Pass 59 awards 25 Shards and 3 of the second currency on the first meet only; repeat meet returns early and pays zero. The second currency was written as Glimmer in pass 59 and was renamed to EXP in pass 98 (old Glimmer migrates once to EXP). Awards are per girl, once per save.
- **If we do nothing:** The live rule stays 25 Shards + 3 EXP once per girl, zero on repeat. It works and is tested.
- **Recommendation:** **Keep 25 Shards + 3 EXP once, zero on repeat**, and treat the old "Glimmer" word in pass 59 notes as EXP now. Confirm the amounts as taste.

<a id="SHAPE"></a>
## 16. SHAPE - Eight tier pickaxe meshes share one silhouette (Taste, can wait)

- **Question:** Should all eight tiers keep the same borrowed starter mesh shape, or get their own blade shapes later?
- **Options:** A = clone `starter` four times in Studio Edit as `steel`, `titanium`, `obsidian`, `void` (all eight then build as mesh; no repo code change). B = point every `borrow` to `starter` in PickaxeLadder (code edit, no visual gain). C = upload five new single-material tier meshes for real per-tier silhouettes.
- **Real numbers:** All eight tiers currently borrow one of five owned meshes, and all five are copies or versions of the same CC0 starter silhouette. Tier look already differs through tint, trim, flat Slate on obsidian/uranium, glow, pitch and arc. Option A copies the exact mesh id `rbxassetid://135832411190704` with size 0.857 x 0.074 x 0.578. Option C needs new uploads and waits on art.
- **If we do nothing:** Tiers stay visually distinct by colour, glow and arc, but share the same outline. No error and no gameplay effect.
- **Recommendation:** **A now** if you want the full set of mesh templates in Edit, and **C only if per-tier shapes are wanted**. Keep shape work separate from the feel lane.

<a id="TEXT-CASE"></a>
## 17. TEXT-CASE - Rarity case on card face and page (Taste, can wait)

- **Question:** Should rarity words keep upper case on the card face and title case on the page, or use one case in both places?
- **Options:** A = keep upper case on the card face and title case on the page. B = title case in both places. C = upper case in both places.
- **Real numbers:** Card face rarity uses upper case: `PRISM`, `LUSTROUS`. Page facts line uses title case: `Prism`, `Lustrous`, for example `Umbra  -  light-bearer  -  Prism`. 5 rarity words and 43 girls; every face rarity fits one line at 320 px.
- **If we do nothing:** The split stays: the face reads as an upper-case label and the page reads as a title. No wrong word and no clip, but a reader may see two styles for one rarity.
- **Recommendation:** **A**: keep upper case on the card face as a label and title case on the page prose. If you want one rule, choose **B** title case in both places.

<a id="TEXT-ROLE"></a>
## 18. TEXT-ROLE - Role case in page facts line (Plain fault fix, no decision needed, fixed)

- **Question:** Should the role word match the title case of family and rarity in the same facts line?
- **Options:** A = title-case the role words. B = lower-case family, rarity and role all three.
- **Real numbers:** Facts line shows family and rarity title case and role lower case: `Umbra  -  light-bearer  -  Prism`. 6 role words: cutter, guard, hauler, healer, scout, light-bearer. Worst facts line fits 219.8 px at 320 px.
- **If we do nothing:** The same line keeps two styles; a role reads as a plain word beside two names. No clip and no wrong word.
- **Recommendation:** **No decision needed, fixed:** this is a plain consistency fault, not taste. Fixed the mixed style rule in this page: role words settle to title case (`Cutter`, `Guard`, `Hauler`, `Healer`, `Scout`, `Light-bearer`) to match family and rarity in the same line. This pass is docs only, so no Luau string is edited here; the fixed rule is recorded for the next card lane code pass.

<a id="TEXT-BOND"></a>
## 19. TEXT-BOND - BOND word on compact card face stat (Taste, can wait)

- **Question:** Should the card face keep the word BOND on the level and bond stat, or keep the short form without BOND?
- **Options:** A = keep BOND on the card face for levels 1 to 99 where the full line fits 108 px, and use the compact line only for 3-digit levels. B = keep compact `LV 3 - 50%` on the face at all levels. C = drop BOND on the page too.
- **Real numbers:** Card face can show `LV 3 - 50%` and drops the word BOND, while the page shows `LV 3 - BOND 50%`. Locked face shows `LV ? - BOND ?%` and locked page shows `LOCKED`. The full face line fits 108 px for two-digit levels at 320 px.
- **If we do nothing:** The face and page name the same stat differently; a player reads `50%` on the face and `BOND 50%` on the page.
- **Recommendation:** **A**: keep `BOND` on the card face for levels 1 to 99 where `LV n - BOND p%` fits 108 px; keep the compact line only for 3-digit levels.

<a id="TEXT-HINT"></a>
## 20. TEXT-HINT - Hint sentence case against upper-case buttons (Taste, can wait)

- **Question:** Should hints stay in sentence case while buttons and titles stay in upper case?
- **Options:** A = keep sentence case for hints and upper case for buttons and titles. B = upper case every hint. C = sentence case for buttons and titles too.
- **Real numbers:** Hints: `tap a card to flip`, `her card is yours  -  tap to skip`. Buttons and titles: `YOUR CARDS`, `CARD`, `CARD - NOT MET`, `CLOSE`, `Party`, `New card`. All fit one line at 320 px.
- **If we do nothing:** Hints and buttons keep different case rules; no string is wrong, but no written rule tells a new writer which case to use.
- **Recommendation:** **A**: keep sentence case for hints and upper case for buttons and titles, and write that rule in the UI spec.

<a id="TEXT-DASH"></a>
## 21. TEXT-DASH - Dash spacing in find prompt (Plain fault fix, no decision needed, fixed)

- **Question:** Should the find prompt use the same two-space dash as the rest of the card lane?
- **Options:** A = use the two-space dash `  -  ` in the find prompt. B = use the single-space dash ` - ` everywhere.
- **Real numbers:** Find prompt `Take Name - S Prism` uses a single-space dash; reveal, cinema, facts and world labels use `  -  `, for example `New card: Name  -  tap` and `Umbra  -  light-bearer  -  Prism`. Worst find prompt fits 240 px at 320 px.
- **If we do nothing:** The find prompt stays the one card lane line with a single-space dash; no clip and no wrong word, but spacing looks different.
- **Recommendation:** **No decision needed, fixed:** plain consistency fault. Fixed the separator rule in this page: every card lane line uses one two-space dash `  -  `, and the find prompt is the only single-space outlier. Docs-only pass records the fixed rule and queues the find prompt string edit for the next card lane code pass; no Luau source edited here.

<a id="TEXT-PLACE"></a>
## 22. TEXT-PLACE - Locked marks against missing-data words (Plain fault fix, no decision needed, fixed)

- **Question:** Should locked cards keep short marks and missing data keep words?
- **Options:** A = keep short marks for locked cards and words for missing data. B = use words for locked cards too. C = use marks for missing data too.
- **Real numbers:** Locked cards use `? ? ?`, `?`, `LOCKED`, `HIDDEN`, `LV ? - BOND ?%`, `CARD - NOT MET`. Missing data uses `Unknown girl`, `No ability recorded.`, `Ability`. Pass 79 fixed blank or nil ability on the card face and page pill to `Ability` and missing rarity to `?`.
- **If we do nothing:** The two fallback styles stay in code; pass 79 already closed the blank fault, so no empty string reaches the screen.
- **Recommendation:** **No decision needed, fixed:** plain consistency rule: marks for locked cards (`? ? ?`, `?`, `LOCKED`, `HIDDEN`) and words for missing data (`Unknown girl`, `No ability recorded.`, `Ability`). Pass 79 fixed the blank or nil ability face and page pill to `Ability` and missing rarity to `?`; no further decision needed.

<a id="TEXT-HERIT"></a>
## 23. TEXT-HERIT - Heritage wording (Taste, can wait)

- **Question:** Should heritage labels stay as they are now, or should similar labels be worded the same way?
- **Options:** A = keep current labels as they are. B = keep `White, pale` and `Mixed, Black and White` but rewrite `White, Irish pale` to one pattern. C = replace all heritage labels with shorter colour words.
- **Real numbers:** `White, Irish pale` sits beside `White, pale` and `Mixed, Black and White`; pass 79 fixed Black and White capitals in five rows. 43 heritage labels cover the 43 girls.
- **If we do nothing:** Labels stay readable and matched to Roster; similar White labels use two word orders, which may read as inconsistent.
- **Recommendation:** **A**: keep current wording; it matches real Roster data and no label is misspelled. Revisit wording only if you want to rename these labels by hand.

<a id="PARSE-MOVE"></a>
## 24. PARSE-MOVE - Five movement parse faults (Plain fault fix, block now)

- **Question:** Should the five movement parse faults be fixed now, or left untouched?
- **Options:** Fix the parse typos in the five files and keep the movement logic the same. Or leave the files as they are and keep the faults open.
- **Real files and lines:** The five movement faults are three typo-level slips: an extra end in two files and a broken if, and each one stops that file loading. Beta and map copies: `projects/hidden-gems-beta/src/client/FootIK.luau:226` and `projects/hidden-gems/Client/FootIK.luau:226` each have an extra `end` (`Expected <eof>, got 'end'`). Beta and map copies: `projects/hidden-gems-beta/src/client/Locomotion.luau:50` and `projects/hidden-gems/Client/Locomotion.luau:50` each have a broken `if` (`Expected 'then' when parsing if then else expression, got ')'`). Beta only: `projects/hidden-gems-beta/src/client/PlayerMoves.luau:611` has an extra `end` (`Expected <eof>, got 'end'`). Map PlayerMoves.luau is clean. Source log: `captures/pickaxe-feel-pass113/luau-parse-audit.log`.
- **If we do nothing:** Each fault stops that file loading in Studio, so the foot planting, locomotion and player move code in those files stays off.
- **Recommendation:** **Fix the parse typos** in all five movement files only; do not change movement logic. Plain fault fix, no taste; movement files stay untouched until you approve.

<a id="MOVE-LAYER"></a>
## 25. MOVE-LAYER - Map R6 movement layer guarded hook (Needs your call, can wait)

- **Question:** Should the map keep the guarded `MoveR6Layer` hook, or should the map get its own copy of the beta movement file?
- **Options:** Keep the guarded hook as it is (recommended). Or copy `MoveR6Layer.luau` from beta into the map client folder so the hook resolves.
- **Real files and lines:** `projects/hidden-gems/Client/BetaClientLink.luau:125` requires `script.Parent:WaitForChild("MoveR6Layer", 20)` inside a guarded `pcall`. The map-flat tree has no `Client/MoveR6Layer.luau`. Beta has `projects/hidden-gems-beta/src/client/MoveR6Layer.luau`. The hook waits 20 seconds, sets `HG_MoveR6Err`, and prints a failed line when the file is absent. Source log: `captures/pickaxe-feel-pass114/module-audit.log`.
- **If we do nothing:** The map client still loads. The guarded hook times out after 20 seconds, sets the error attribute and prints `move R6 layer failed`; no R6 movement layer runs on the map.
- **Recommendation:** **Keep the guarded hook** and do not copy a movement file in this pass. Needs your call because copying the file changes map movement behaviour.

<a id="LIVE-PARTY"></a>
## 26. LIVE-PARTY - Map Boot live-only Party hook (Needs your call, can wait)

- **Question:** Should the map Boot keep the guarded `Party` hook, or should the repo invent a `Party` module?
- **Options:** Keep the guarded hook for the live-only script (recommended). Or add a repo `Party.luau` module and start it from map Boot.
- **Real files and lines:** `projects/hidden-gems/Server/Boot.luau:122` requires `script.Parent.Party` inside a guarded `pcall`. `Party` is named as a live-only script in `docs/GEMKINS.md`, and no `Party.luau` file exists in the repo. Source log: `captures/pickaxe-feel-pass114/module-audit.log`.
- **If we do nothing:** Map Boot still loads and marks `party failed` on the optional party step. The live place keeps its own `Party` script when present. No repo module is invented.
- **Recommendation:** **Keep the guarded hook** and do not invent a live module. Needs your call because adding a module creates repo behaviour that does not exist today.

<a id="GEMKIN-MAP"></a>
## 27. GEMKIN-MAP - Optional GemkinMining probe in map (Needs your call, can wait)

- **Question:** Should map keep the optional `Shared.GemkinMining` probe, or should map get its own copy of the beta GemkinMining module?
- **Options:** Keep the optional probe and use the Roster mining data already in map (recommended). Or copy beta `GemkinMining.luau` into map `Shared`.
- **Real files and lines:** `projects/hidden-gems/Server/Top/GemkinMine.luau:17` calls `pcall(require, gemkinMiningModule)` where `gemkinMiningModule = Shared:FindFirstChild("GemkinMining")`. `projects/hidden-gems/Shared/GemkinPools.luau:21` calls `pcall(require, miningModule)` where `miningModule = script.Parent:FindFirstChild("GemkinMining")`. Both target `ReplicatedStorage.Shared.GemkinMining`. Map-flat has no `Shared/GemkinMining.luau`; beta has `projects/hidden-gems-beta/src/shared/GemkinMining.luau`. The GemkinPools comment says the map tree has no such module and `Roster` carries `girl.mining`. Source log: `captures/pickaxe-feel-pass114/module-audit.log`.
- **If we do nothing:** Both guarded probes stay off. GemkinPools starts with an empty table and uses Roster mining data. There is no crash and no error print from these probes.
- **Recommendation:** **Keep the optional probe** as-is and do not touch Gemkin data. Needs your call because adding the module changes the map mining data source.

<a id="MINING-DUP"></a>
## 28. MINING-DUP - Duplicate map Mining module name (Needs your call, block now)

- **Question:** Should the two map layouts keep two different `Mining.luau` files under one virtual name, or should one name map to one file?
- **Options:** Separate the map layouts or rename one module so two different files cannot resolve to one name (recommended). Or leave both files under `ReplicatedStorage.Shared.Mining` and accept the duplicate.
- **Real files and lines:** `projects/hidden-gems/Shared/Mining.luau` (map-flat, 6096 bytes, sha256 starts `9bca8a4b`) and `projects/hidden-gems/src/shared/Mining.luau` (map-src, 11829 bytes, sha256 starts `4b488938`) are different files with different contents, and both resolve to `ReplicatedStorage.Shared.Mining`. Lines: n/a for both files. Source log: `captures/pickaxe-feel-pass114/module-audit.log`.
- **If we do nothing:** The module audit keeps one duplicate-name fault open. Any tool or sync that walks both map layouts can pick the wrong `Mining.luau`. Each layout can still run separately today.
- **Recommendation:** **Separate MINING-DUP** so two different files cannot resolve to one name; do not delete or merge either source without a map decision. Needs your call because it changes map layout source.

<a id="UNUSED-SET"></a>
## 29. UNUSED-SET - Remove the safest unreferenced modules later? (Needs your call, can wait)

- **Question:** Do you want a later pass to remove the safest group of modules that nothing requires now?
- **Options:** A = yes, a later pass removes only the safest 12 files in `docs/UNUSED-MODULES.md` after a fresh check. B = no, keep all 225 unused files as they are. C = wait, mark the 12 for review but remove nothing yet.
- **Real files and lines:** `docs/UNUSED-MODULES.md` has all 225 `UNUSED` files from `captures/pickaxe-feel-pass114/module-audit.log`: 125 loaded directly by Studio as scripts with a known place, 59 used only by tests, 4 reached by a name string at runtime, and 37 truly unreferenced. The 37 split into 7 old copies of live files, 18 parked helpers and the safest 12 leftover experiments: `Shared/HGDebug.luau`, `Shared/HG_WriteProbe.luau` (0 bytes each), `Shared/MapOre.luau`, `assets/original/pickaxe-swing/rbxmx-to-rbxm.luau`, `Server/DebugProbe.luau`, `beta/src/server/DebugProbe.luau`, `Server/FindTruth.luau`, `beta/src/server/FindTruth.luau`, `Server/FloorPatch.luau`, `beta/src/server/FloorPatch.luau`, `Server/RouteScan.luau`, `beta/src/server/RouteScan.luau`.
- **If we do nothing:** Nothing breaks and no file is deleted. The repo keeps 225 modules nothing requires, and the new warning line in `scripts/luau_audits.py` shows `UNUSED WARNING: 225 modules nothing requires` on every run. The 12 safe files stay as small leftover clutter.
- **Recommendation:** **A**. A later pass removes only the safest 12 leftover experiments after a fresh audit check. Keep the 206 must-stay files (125 Studio scripts, 59 test assets, 4 runtime name strings and 18 parked), and keep the 7 old copies for now.

<a id="TEXT-NPC-1"></a>
## 30. TEXT-NPC-1 - Bram bench flavour line (Taste, can wait)

- **Question:** Keep Bram's line `Cut your cores at the bench. I take the rest.`, or rewrite it?
- **Options:** Keep it as town flavour (recommended). Or rewrite it to `Cut your cores at the bench. It pays fair.` so it matches the live Cutting House payout.
- **Real numbers:** `TownFolk.luau` Bram line 1, 45 characters, fits the talk box at 320 px. The Cutting House pays the player for cut cores, so the joke reads as Bram taking a share.
- **If we do nothing:** No fault; the line stays as written.
- **Recommendation:** **Keep** as town flavour. If you want it plain, use the rewrite.

<a id="TEXT-NPC-2"></a>
## 31. TEXT-NPC-2 - Read-only GuidanceHud old control words (Taste, can wait)

- **Question:** Should the read-only `GuidanceHud` GUIDE_LINES and default card line be updated to the live prompts?
- **Options:** Update them through Boofy or with your approval (recommended). Or leave them as they are.
- **Real numbers:** Read-only `GuidanceHud.luau` GUIDE_LINES still say `Swing at a seam three times`, `E cuts it`, `Q takes it whole` and `Walk up and swing`; the default card says `BREAK YOUR FIRST SEAM` and `A seam glows close to the spawn. Walk up and swing.` Live prompts are Mine, Take core, Cut core and Summon. No read-only HUD file was edited in this pass.
- **If we do nothing:** The server hints match live prompts, but the read-only HUD guide still teaches older control words.
- **Recommendation:** **Update** those read-only strings through Boofy or with your approval after this pass.

<a id="TEXT-NPC-3"></a>
## 32. TEXT-NPC-3 - Lowercase click hints against uppercase buttons (Taste, can wait)

- **Question:** Keep lowercase `click to skip` / `click to close` against uppercase Deep Well buttons?
- **Options:** Keep lowercase hint text (recommended). Or change it to upper case to match the buttons.
- **Real numbers:** `DeepWellClient.luau` labels `click to skip` and `click to close` beside buttons such as `SUMMON` and `GEAR`. Both fit at 320 px.
- **If we do nothing:** No fault; mixed case stays as a small style choice.
- **Recommendation:** **Keep** lowercase hints; they read as helper text and fit.

<a id="TEXT-NPC-4"></a>
## 33. TEXT-NPC-4 - Bulk pull button omits currency (Taste, can wait)

- **Question:** Should `PULL x10   450` in the Deep Well name Shards, or stay short?
- **Options:** Keep as is (recommended). Or change it to `PULL x10   450 Shards`.
- **Real numbers:** `DeepWellClient.luau` bulk button; `COST 50 PER PULL` and the Shards balance sit above it on the same screen.
- **If we do nothing:** No fault; the currency is clear from the screen context.
- **Recommendation:** **Keep** as is.

<a id="ROSTER-1"></a>
## 34. ROSTER-1 - Pippa Posy first ability name: card Brave Stand vs live Spark Chorus (Taste, can wait)

- **Question:** Which first ability name is canonical for Pippa Posy: the card table name `Brave Stand` or the live mining-table name `Spark Chorus`?
- **Options:** A = rename the card row to `Spark Chorus` (needs a new card sentence, card text re-check and old card test updates). B = rename the live mining row to `Brave Stand` (needs a Studio save under the lock, not this pass). C = keep both lane names as they are.
- **Real numbers:** `Roster.luau` row `pippa` line 90: `Brave Stand: fights give more bond.` (card face and page show `Brave Stand`). `GemkinMining.luau` row `pippa` abilities: `Spark Chorus` (+35% crew progress on paired cuts, quality 16, conditional) and `Good Cheer`. `docs/GIRLS-ABILITY-NAME-DIFFS.md` records both.
- **If we do nothing:** The card face and the mining panel use different first-ability names for Pippa. No code breaks; both names stay readable and the roster checker marks this row as a recorded design decision.
- **Recommendation:** **C**. Keep both lane names. Card art, fallback text and card tests already use `Brave Stand`; changing it would need a card text pass and a live save. Revisit only if one panel must show both tables in one line.

<a id="ROSTER-2"></a>
## 35. ROSTER-2 - Anwe Hatch first ability name: card Bark Skin vs live Bark Wrap (Taste, can wait)

- **Question:** Which first ability name is canonical for Anwe Hatch: the card table name `Bark Skin` or the live mining-table name `Bark Wrap`?
- **Options:** A = rename the card row to `Bark Wrap` (needs a new card sentence, card text re-check and old card test updates). B = rename the live mining row to `Bark Skin` (needs a Studio save under the lock, not this pass). C = keep both lane names as they are.
- **Real numbers:** `Roster.luau` row `anwe`: `Bark Skin: thorns do not bite.` `GemkinMining.luau` row `anwe` abilities: `Bark Wrap` (+10% full efficiency time in tangled roots, quality 10, conditional) and `Green Rest`.
- **If we do nothing:** The card face and the mining panel use different first-ability names for Anwe. No code breaks; both names stay readable and the roster checker marks this row as a recorded design decision.
- **Recommendation:** **C**. Keep both lane names. Card art, fallback text and card tests already use `Bark Skin`; changing it would need a card text pass and a live save.

<a id="ROSTER-3"></a>
## 36. ROSTER-3 - Lyn Sallow first ability name: card Low Guard vs live Low Cradle (Taste, can wait)

- **Question:** Which first ability name is canonical for Lyn Sallow: the card table name `Low Guard` or the live mining-table name `Low Cradle`?
- **Options:** A = rename the card row to `Low Cradle` (needs a new card sentence, card text re-check and old card test updates). B = rename the live mining row to `Low Guard` (needs a Studio save under the lock, not this pass). C = keep both lane names as they are.
- **Real numbers:** `Roster.luau` row `lyn`: `Low Guard: takes a bump.` `GemkinMining.luau` row `lyn` abilities: `Low Cradle` (+18% intact yield from low seams, quality 11, conditional) and `Violet Pad`.
- **If we do nothing:** The card face and the mining panel use different first-ability names for Lyn. No code breaks; both names stay readable and the roster checker marks this row as a recorded design decision.
- **Recommendation:** **C**. Keep both lane names. Card art, fallback text and card tests already use `Low Guard`; changing it would need a card text pass and a live save.

<a id="ROSTER-4"></a>
## 37. ROSTER-4 - Letty Brim first ability name: card Hearth Guard vs live Hearth Bloom (Taste, can wait)

- **Question:** Which first ability name is canonical for Letty Brim: the card table name `Hearth Guard` or the live mining-table name `Hearth Bloom`?
- **Options:** A = rename the card row to `Hearth Bloom` (needs a new card sentence, card text re-check and old card test updates). B = rename the live mining row to `Hearth Guard` (needs a Studio save under the lock, not this pass). C = keep both lane names as they are.
- **Real numbers:** `Roster.luau` row `letty`: `Hearth Guard: stands near the fire.` `GemkinMining.luau` row `letty` abilities: `Hearth Bloom` (+36% dust conversion yield near heat, quality 17, conditional) and `Kiln Sweep`.
- **If we do nothing:** The card face and the mining panel use different first-ability names for Letty. No code breaks; both names stay readable and the roster checker marks this row as a recorded design decision.
- **Recommendation:** **C**. Keep both lane names. Card art, fallback text and card tests already use `Hearth Guard`; changing it would need a card text pass and a live save.

## Where these came from

- Pickaxe curve and shape: `docs/PICKAXE-FEEL-PASS106.md`, `docs/PICKAXE-SHAPE.md`.
- Grip and build print: `docs/PICKAXE-FEEL-PASS104.md`, pass 105 and 106 notes.
- Fight prints and MineLifeClient calls: `docs/PICKAXE-FEEL-PASS100.md`, pass 101, pass 102 and pass 107 notes.
- Pass 98 Part A sync: `docs/PICKAXE-FEEL-PASS98.md` Part A.
- Card art, Gemkin rows, find spacing, HUD toast, Save and Talk: `docs/CARD-AUDIT-PASS63.md`, pass 64, pass 66, pass 75 and `docs/CARD-ART-CONTRACT.md`.
- Award: `docs/CARD-AUDIT-PASS59.md` owner note.
- Pass 115 decisions 24 to 28: `docs/PARSE-AUDIT.md`, `docs/MODULE-AUDIT.md`, `captures/pickaxe-feel-pass113/luau-parse-audit.log` and `captures/pickaxe-feel-pass114/module-audit.log`.
- Card text taste calls: `docs/CARD-TEXT-AUDIT.md` and `docs/CARD-AUDIT-PASS79.md`; moved here by Card Audit Pass 80 (TEST ONLY, docs only).
- NPC pass 70 decisions 30 to 33: `docs/NPC-TEXT-AUDIT.md`.
- Card Roster Pass 83 decisions 34 to 37: `docs/CARD-ROSTER-AUDIT.md`, `docs/GIRLS-ABILITY-NAME-DIFFS.md`, `projects/hidden-gems-beta/src/shared/Roster.luau` and `projects/hidden-gems-beta/src/shared/GemkinMining.luau`.

## Close-out (2026-12-19 20:08 CST (Saturday))

Close-out commit `e71cf510b`. Docs task only. TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. No player source, protected file, ladder, card art or Gemkin data changed. Boofy HUD files untouched.

### Checks
- Fail-first before links and board heading existed: `Ran 20 tests in 0.237s FAILED (failures=20)`.
- After links and heading: `Ran 20 tests in 0.210s OK`.
- Proof logs: `captures/pickaxe-feel-pass111/logs/fail-first.txt`, `tests.txt`.
- 20 `pickaxe feel pass 111` TEST ONLY ledger rows.
- Count mirror: `10915` tests (10895 at base `8070a91c3` + 20 pass 111).
- `python3 scripts/proof_ledger.py --check`: clean.
- `python3 scripts/queue_check.py`: `QUEUE OK`.

### Fresh origin merge

Merged fresh origin main `72c25dbbf` (9 commits: map audit pass 67 and related closes) keeping both sides. No decision content changed. Conflicts resolved as union in board, handoff, where-we-are, current-state and progress feed; README and count mirror regenerated to 10915 tests. Pass 111 tests 20 OK after merge; ledger and queue checks clean.

## Close-out (Card Audit Pass 80)

Card Audit Pass 80 added rows 17 to 23 for the seven card text calls from `docs/CARD-TEXT-AUDIT.md`, kept rows 1 to 16 unchanged, added a contents line and anchors for all 23 labels, and updated the one-screen summary. TEXT-ROLE, TEXT-DASH and TEXT-PLACE are plain consistency faults marked no decision needed, fixed; TEXT-CASE, TEXT-BOND, TEXT-HINT and TEXT-HERIT stay open taste choices for Arslan. Docs only: no player source, no layout, size, colour or font change, no art. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, card art and Gemkin data untouched.


## Pass 115 close-out (2026-12-19 22:38 CST (Saturday))

Pass 115 adds decisions 24 to 28 for Arslan on this one page; Card Audit Pass 80 rows 17 to 23 stay in place. Docs only: no player source, no movement file, no mine file, no protected file, no card art and no Gemkin data changed. TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. Boofy HUD files untouched.

- Decision count is now 28: 16 plain fault fixes (3 fixed card text), 4 needs-your-call items and 8 taste choices; 3 marked no decision needed, fixed. Block work now is 14; can wait is 11.
- Count mirror: `11443` tests.
- 20 `pickaxe feel pass 115` TEST ONLY ledger rows.
- `python3 scripts/proof_ledger.py --check`: clean.
- `python3 scripts/queue_check.py`: `QUEUE OK`.
- Proof logs: `captures/pickaxe-feel-pass115/logs/fail-first.txt` and `captures/pickaxe-feel-pass115/logs/tests.txt`.
- Fresh origin merge: merged `1620d9e78` (Card Audit Pass 80 landing) at merge commit `88e5ecc7a`, keeping card 80 rows 17 to 23 and pass 115 rows 24 to 28. Count mirror after that merge was `11318` tests; after Pass 116 and fresh origin `cc533e6b7` (NPC audit pass 69) merged keeping both sides, final count mirror is `11443` tests after Card Audit Pass 81, NPC Audit Pass 70, Card Audit Pass 82 and Card Audit Pass 83 merged keeping both sides.

## Pass 70 close-out (2026-12-20 CST)

NPC Audit Pass 70 adds decisions 30 to 33 for Arslan; Pass 116 row 29 UNUSED-SET and rows 1 to 28 stay in place. Summary is 33 total decisions: 16 plain fault fixes, 5 needs your call, 12 taste choices; 30 open need an answer; block work 14; can wait 16; 3 marked no decision needed, fixed. All 185 NPC lane lines audited, 0 open faults after 10 plain fixes in byte-identical BETA/map Guidance, TownFolk, DeepWell and DeepWellClient; no read-only HUD, protected pickaxe/tool, movement or mine file changed.

- Count mirror: `11398` tests.
- 20 `npc pass 70` TEST ONLY ledger rows.
- `python3 scripts/proof_ledger.py --check`: clean.
- `python3 scripts/queue_check.py`: `QUEUE OK`.
- Proof logs: `captures/npc-audit-pass70/fail-first.log`, `tests.log`, `all-npc.log`.
- Fresh origin merge: merged `a08610299` (Card Audit Pass 81, Pickaxe Feel Pass 116 and Map Audit Pass 70) keeping both sides; final count mirror `11398` tests. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. Boofy HUD files untouched.
