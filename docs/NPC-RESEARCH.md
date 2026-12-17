# NPC research - v794 fresh start (2026-12-17, BUCK)

This research starts again from the restored v794 baseline (`cdca180f`, docs `7ee64fc4`).
The old POS / pass 1 notes were written for superseded code and are not relied on here. The goal
is the same: make Wellmouth's NPCs look like classic Roblox people in medieval-rustic games such
as The Forge, and make every one of them work.

Master's words:
> "npc they kinda ugly non functiong and bunched up" ... "look into games on roblox like ours
> like the forge for example see what type of npcs they have and how they look feel and what's
> the interaction and take from that" ... "NPCs must not bunch up and must work."

## Sources read for this pass (2026-12-17)

| Source | What it tells us |
| --- | --- |
| [The Forge Wiki - NPCs](https://forgewiki.org/wiki/NPCs) | The cast is split by job: **Merchants** (buy/sell potions, pickaxes, equipment), **Quest Givers** (quests for EXP, gold, items), **Specialists** (reforge, enchant, races, upgrades). Each one has a place and one job. |
| [TechWiser - The Forge all NPCs and locations](https://techwiser.com/the-forge-all-npcs-locations) | Each NPC stands at a landmark or camp and does one clear thing (quest, shop, service). Players walk up and press **E**. |
| [Game8 - The Forge NPC list](https://game8.co/games/The-Forge/archives/572939) | Index by location and role; many NPCs are quest givers, some are merchants/specialists, not one generic villager. |
| [Roonby - The Forge NPC guide](https://roonby.com/2026/01/05/all-the-forge-npc-guide-locations-quests-and-what-they-do) | NPCs are remembered by **where they stand** and what they offer (Sensei Moro by the forge, Marbles the merchant, Miner Fred the pickaxe seller, Maria the potion seller, Bard by the campfire). |
| [Bloxodes - All 65 NPCs in The Forge](https://bloxodes.com/wiki/the-forge/npcs) | Role categories: Shop, Quest giver, Service, NPC. Each location has its own shop/area. |
| [The Forge database - NPCs](https://www.theforge.gg/database/npcs) | A readable role list: Merchant, Quest Giver, NPC, plus island. |
| [Roblox Creator Hub - Proximity prompts](https://create.roblox.com/docs/ui/proximity-prompts) | Built-in `ProximityPrompt`: `ActionText` ("Talk"), `ObjectText` (who/what), `HoldDuration = 0`, `MaxActivationDistance`, `RequiresLineOfSight`, `KeyboardKeyCode = E`; touch tap works on phone. |
| [Roblox Creator Hub - How to build a simple dialog system](https://create.roblox.com/docs/videos/how-to-build-a-simple-dialog-system-on-roblox) | Server gathers NPCs, adds a prompt, starts dialog only if the player is not already talking; client shows one dialog box. |
| [Roblox Creator Hub - Dialog class](https://create.roblox.com/docs/reference/engine/classes/Dialog.md) | Legacy speech-bubble `Dialog`/`DialogChoice`; not the clean responsive box we want, so we keep our own `TalkBox` + `HG_Talk` remote. |
| [RoCode - Roblox NPC dialogue](https://www.rocode.app/guides/roblox-npc-dialogue) | Three parts: prompt ("press E to talk"), one dialog box with short lines/choices, server decides any reward. Close/reopen must be clean. |
| [Craftane - NPC dialogue system](https://craftane.com/rblxtutorials/how-to-make-a-dialogue-system-roblox) | A silent NPC is scenery; a role/job makes it an NPC (shopkeeper, quest giver, local). Keep the conversation data small. |
| [RTS School - How to make an NPC in Roblox Studio](https://www.rts.school/en/blog/how-to-make-an-npc-in-roblox-studio) | Classic **R6** is 6 parts and lighter on low-end devices; clothing can come from catalog `Shirt`/`Pants` or body colours. ProximityPrompt is the clean interaction. |
| [RoWatcher - Why Roblox NPC design fails at the behavior layer](https://rowatcher.com/news/why-roblox-npc-design-fails-at-the-behavior-layer-not-the-script) | Each NPC should deliver one clear piece of information and feel like part of the world; visual idle behavior should confirm its role. |

## What good Roblox NPCs do (the pattern we copy)

1. **One person, one job, readable from a distance.** The Forge separates merchants, quest
   givers and specialists, and its wiki/guides locate each one by their spot. For Wellmouth this
   means Marlow (merchant), Sedge (well keeper), Bram (smith), Ida and Nell (queue), Pip
   (sweeper), Ottilie (watcher/sitter), Toby and Rowe (walkers). Clothing colour and silhouette
   should read before any text.
2. **Stand at the place, not in a pile.** Each NPC belongs to a landmark (stall, well, forge,
   Cutting House, Deep Well portal). In The Forge, the Bard is by the campfire, Sensei Moro is
   beside the forge station, merchants are at their shop. Our seven standers need at least 10
   studs of walking room between each other, and walkers must stay clear of them.
3. **Approach and press E (or tap).** The prompt is short and generic. In The Forge you walk up
   and press E; Blox Fruits and Grow-a-Garden-style games use the same proximity interaction,
   not clicking the body. The prompt should say what to do ("Talk"), not float the NPC's name.
4. **Short lines, not a lore wall.** A journal/guide tells the long story. An NPC gives one or two
   short lines and, if it has a hook (quest, shop, service), points to it. Our `TalkBox` keeps
   at most 3 lines of 46 letters.
5. **Name reveal after talking.** The Elden Ring / Blox Fruits style is: before talking you see
   a generic prompt ("Villager"); the name appears in the dialog box only after the player
   interacts. No name board, no bubble, no health bar over the head.
6. **Natural idle and turn to the player.** NPCs should not be frozen statues. Small breathing
   shoulders, head/body turning to a nearby player, and a simple walk cycle make them feel alive.
   R6 stock has real `Motor6D` joints (`Neck`, `Left Shoulder`, `Right Shoulder`, `Left Hip`,
   `Right Hip`), driven by joint `C0` only. Never write `Right Shoulder.Transform`.
7. **Clean open/close.** Pressing E opens the one talk box; closing by X, outside tap, Escape,
   bag/shop or the second E press must close cleanly. A manual close must clear the server click
   memory so the next E press opens fresh lines instead of only closing.
8. **No invisible interaction on hidden card models.** The Deep Well card girls exist as hidden
   `Girl_` models in `DeepWellGirls`; they must get no ProximityPrompt and no chest gem weld.

## What we changed from v794 to meet that pattern

| Problem in v794 | Pass 1 fix |
| --- | --- |
| `People.luau` built **R15** with R15 animation ids and `LoadAnimation`; welded hair, hats, apron, hammer/broom/lantern, stool and a chest gem; added `NameBoard` and `BubbleBoard` and showed humanoid name/health | Stock blocky **R6** through `Players:CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R6)` with stock scale; no R15, no welded part of any kind; no head boards or label/health display; R6 face SurfaceGui on stock Head; R6 joint `C0` idle sway/head yaw/body turn and walk gait |
| Town look had no classic catalog clothing | Flat public classic `Shirt`/`Pants` ids from the verified table below, applied by `HumanoidDescription`; each person gets a colour/role-distinct flat outfit |
| Seven models bunched in one portal box; Ida/Nell 4 studs apart; Bram on the lane | De-bunched FOLK table: seven standers >= 10 studs apart, each facing path/landmark; walker loops clear of standers; `findSpot` ring still checks solid floor/clearance and now returns nil when no spot is found so a blocked person is skipped instead of stacked on another |
| `TownDresser` welded R15 sash/props and ran paint/facing loops | Clean no-op boot hook; People owns the R6 look |
| `CastRigs` built dead R15 tools (`WorkShoulder`, welded parts) | Retired R6-safe no-op: prints 0 rigs built, builds no folder/part/weld |
| `WorldMotionClient` wrote joint `.Transform` on People (including Right Shoulder) | Skips R6 People models; any remaining cast loop writes joint `C0` only |
| `NpcTalk` put the name in `ObjectText` (`Marlow`), sent raw model name `Person_shopkeeper`, gave prompts to hidden `Girl_` models, and did not clear click memory on manual close | Generic `Villager` prompt; real name (`PersonName` -> `DisplayName` -> cleaned model name) sent only to TalkBox; skips `Girl_` and `DeepWellGirls`; `"closed"` from manual close clears memory; each person uses their own TownFolk line; existing prompt normalized; wrong-class `HG_Talk` remote replaced |
| `Guidance` quest prompts named Marlow/Sedge/Bram | Generic `Villager` on all three quest-giver prompts in BETA and map copies (quest board stays "Quest board") |
| `DeepWell.buildGirl` welded a chest gem using `UpperTorso` | Girls use `People.build` R6 classic Miner/Tunic ids, no gem/UpperTorso weld; `Girl_` attributes kept for card code |
| `TalkBox` manual close hid locally only; a humanoid appearing after the box opened was frozen with no saved speed | Manual close sends `"closed"` on `HG_Talk`; late humanoid's walk speed is saved and restored on hide |

## Roblox platform facts used

- **R6 character:** `Players:CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R6)`
  creates the six-part blocky body (`Head`, `Torso`, `Left Arm`, `Right Arm`, `Left Leg`,
  `Right Leg`, `HumanoidRootPart`) with stock joints and Humanoid. Use stock scale
  (Height/Width/Depth/Head 1, BodyType/Proportion 0); no fake parts are needed.
- **Classic clothing:** `HumanoidDescription` fields `Shirt` and `Pants` take catalog asset ids
  (asset type 11 Shirt, 12 Pants). The engine applies them; do not weld clothing meshes.
- **ProximityPrompt:** one per person, parented to the person model; `ActionText = "Talk"`,
  `ObjectText = "Villager"`, `HoldDuration = 0`, `MaxActivationDistance = 10`,
  `RequiresLineOfSight = false`, `KeyboardKeyCode = Enum.KeyCode.E`, `Enabled = true`.
  Phone players tap the same prompt.
- **R6 joint rule:** idle/walk/turn are `Motor6D.C0` or `CFrame` only; never
  `Right Shoulder.Transform`, never R15, never `LoadAnimation` on the NPC.
- **Old `Dialog`:** legacy clickable speech bubble; not used. We keep `HG_Talk` remote ->
  `TalkBox` client because it fits our HUD/phone layout and closes cleanly.

## Chosen classic catalog clothing (verified 2026-12-17)

Every asset was checked live on 2026-12-17 through
`https://economy.roblox.com/v2/assets/<assetId>/details` (AssetTypeId 11 Shirt, 12 Pants).
All 13 are current public classic items priced 5-10 Robux, not off-sale and not limited. Names
are the live catalog names (the party-hat emoji on 80479989846578 is left out below).

| Asset ID | Type | Live name | Price | Used by |
| --- | --- | --- | --- | --- |
| 6728405745 | Shirt (11) | Merchant + | 5 | Marlow |
| 80479989846578 | Shirt (11) | Villager [+] | 5 | Ida |
| 15731673609 | Shirt (11) | Tunic [+] | 10 | Nell |
| 12814588593 | Shirt (11) | Tunic (+) | 5 | Sedge |
| 987696890 | Shirt (11) | Blacksmith [+] | 5 | Bram |
| 23784268 | Shirt (11) | Miner | 5 | Toby, Mica Vale (hidden Deep Well girl) |
| 6714776044 | Shirt (11) | Tunic | 5 | Rowe, Pippa Posy (hidden Deep Well girl) |
| 121992352935793 | Shirt (11) | Blacksmith's Green Apron | 5 | Pip |
| 112878033548602 | Shirt (11) | Blacksmith's Yellow Apron | 5 | Ottilie |
| 11199196921 | Pants (12) | Medieval Pants | 5 | Marlow, Nell |
| 6185594263 | Pants (12) | Rustic Pants | 5 | Ida, Bram, Mica Vale |
| 4128128295 | Pants (12) | Black Pants | 5 | Sedge, Rowe, Pippa Posy |
| 5346881935 | Pants (12) | Brown Pants | 5 | Toby, Pip, Ottilie |

Catalog search pattern for more classic pants:
`https://catalog.roblox.com/v1/search/items?category=Clothing&subcategory=ClassicPants&keyword=<name>`.

## Pass 1 design rules taken from this research

- **Look:** stock blocky R6, stock scale, flat classic shirt/pants ids, no R15, no welded hair/
  hat/prop/gem/stool, no painterly texture, no trail/aura.
- **Name:** no `NameBoard`, `BubbleBoard`, `BillboardGui`, humanoid name or health display.
  `PersonName` attribute stores the name; `NpcTalk` reveals it only through `TalkBox`.
- **Talk:** one `Talk` / `Villager` ProximityPrompt per real townsperson (E or tap), short
  lines (<= 3 lines, <= 46 letters), own TownFolk line, name only after opening, clean close
  and fresh reopen, hidden Deep Well girls skipped.
- **Placement:** one standing spot per NPC on solid ground, >= 10 studs apart, facing path or
  landmark; `floorAt` uses `RespectCanCollide`; `findSpot` needs a clear solid spot or skips;
  walkers loop clear of standers.
- **Idle:** R6 joint C0 only: light shoulder breath, head yaw and body turn to a nearby player,
  return to home facing when alone; walkers swing hips and shoulders through C0.
- **Quest/shop:** Guidance quest prompts stay generic (`Villager`) and the accept flow is
  unchanged; gear buying stays on the existing SHOP HUD/FieldBag path (read-only Boofy files not
  touched). Marlow's dialog hook can be reviewed in a later pass.
