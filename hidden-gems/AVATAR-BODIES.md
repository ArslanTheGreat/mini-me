# Hidden Gems — one body for every player

Research note, read 2026-12-13. Question from the owner: how do Roblox games that do **not** use the player's avatar give every player the same blocky body, and which way should Hidden Gems do it?

Rules for this file: every claim has the game, doc page or thread next to it, with a link. A claim I could not confirm is marked **[guess]**. No game code was changed for this note.

How the numbers were read: the public games API returns one field that says which rig an experience forces — `https://games.roblox.com/v1/games?universeIds=<id>`. All the values in this file are copied from that endpoint on 2026-12-13, and the playing counts are the same read.

---

## 0. The game he means: The Forge

**Identified.** The Forge, universe 7671049560, root place 76558904092080, made by the group *The Forge Community* (lead: FireAtacck). Created 10 May 2025, beta released 26 November 2025. Its own description: "an RPG and simulation game about Mining, Forging, and Fighting" — so it is the forge-and-fight game he named.
- https://www.roblox.com/games/76558904092080/The-Forge
- https://bloxinformer.com/wikis/the-forge (release date, team)
- https://beebom.com/the-forge-wiki (team names, genre, platforms)
- Playing at read time: 16,147. Visits 1,034,822,014. Source: the games API line above.

**What its character actually is.** Not a fixed custom rig, and not R15. The game forces **R6** for everyone. The API returns `"universeAvatarType":"MorphToR6"` for that universe (read 2026-12-13). `MorphToR6` means the platform morphs every player's body into the old 6-part rig — two arms, two legs, one torso, one head, no elbows or knees — whatever the player chose on the website. The field's values are listed as `MorphToR6 = 1`, `PlayerChoice = 2`, `MorphToR15 = 3`:
- https://skmtc.dev/roblox/apis/roblox-api/docs/v2/universes/:universeId/configuration/patch
- https://create.roblox.com/docs/reference/engine/enums/GameAvatarType (the Studio-side enum, same idea)

On top of that body, the **race** is the look. Every player starts as Human and rolls a race (Human, Elf, Goblin, Minotaur, Fairy and more). The race changes the appearance and, for many races, the size: Elf "+5% Height", Minotaur "+10% Height … +20% Width & Depth", Fairy "−50% Size, +15% Movement Speed". So a race is not only a skin — it moves the body and the speed numbers.
- https://forge-roblox.fandom.com/wiki/Races
- https://gameranx.com/features/id/559844/article/roblox-the-forge-races ("along with physically changing your appearance")

The player's own clothing is not what you see: a writer describes their own avatar being replaced by the rolled race ("my Guts avatar turned into a wretched little goblin").
- https://www.rockpapershotgun.com/how-to-reroll-race-in-the-forge-roblox

The race art on the wiki shows a classic blocky character with a square head, a decal face and hair — the look the owner described. Whether a hat from the player's own avatar still shows is not stated anywhere I found; players ask and get no answer. **[guess]** R6 morph keeps body colours and classic clothes, and the race then replaces the parts.

**So the thing he liked is one line in the game's Avatar Settings, not a hand-built model.** The Forge did not build a character; it told the platform "everyone is R6 here", then drew a race on top. That is the cheapest version of "one body", and it is worth copying the idea of it, not the R6 rig itself — R6 has no elbows or knees, which matters for a pickaxe and a cutting table.

---

## 1. A fixed character model from the game itself

**How it is built.** Two ways.

**a) `StarterCharacter`.** A `Model` named exactly `StarterCharacter` inside `StarterPlayer` is used as the body for every player, "in place of the default character that is sent from the website".
- https://create.roblox.com/docs/reference/engine/classes/StarterPlayer
- https://devforum.roblox.com/t/startercharacter-startercharacterscripts-starterhumanoid/23761 (original announcement)

**b) `CreateHumanoidModelFromDescription` / `CreateHumanoidModelFromDescriptionAsync`.** You pass a `HumanoidDescription` and a `HumanoidRigType` and get a fresh model back, which you can parent to the workspace or give to a player. The non-async name is now marked **Deprecated** in the reference; the `…Async` version is the current one.
- https://create.roblox.com/docs/reference/engine/classes/Players

**Who does this.** Arsenal is the clean example: you do not play your avatar, you play a preset skin ("Delinquent" and the rest); the old "Appearance" skin that kept your Roblox avatar is gone from use. **The Forge is close to this for non-Human races** — the race body replaces what you look like.
- https://arsenal.miraheze.org/wiki/Skins
- https://forge-roblox.fandom.com/wiki/Races

**What breaks.**
- **`HumanoidDescription` is ignored.** "If you are using a custom character, the humanoiddescription is ignored when the character is spawned as it's assumed that you want your character to look like the starter character." Good for us: no hat or bundle can leak in. https://devforum.roblox.com/t/humanoiddescriptions-dont-apply-on-custom-characters/2210714
- **Accessories.** A plain starter rig has none, so the player's hats are gone by design. Anyone expecting their bought items to appear will complain. https://devforum.roblox.com/t/force-player-to-wear-rig/1828510 ("That would remove all accessories…")
- **Animations.** The default animations bind by **part name and hierarchy**, not by joint name: "make sure all the joints have the same names and follow the same hierarchy, the body parts should also have the same names as default R15." Miss one and the rig "does a little dance" when it walks. https://devforum.roblox.com/t/default-animation-for-custom-character-not-working/1020074 · https://devforum.roblox.com/t/animating-a-custom-character/528703
- **The `Animate` script.** You cannot ship it inside `StarterCharacter` — the default one overwrites it; put your copy in `StarterCharacterScripts`. https://devforum.roblox.com/t/creating-startercharacters-using-a-1-part-rig/3106110
- **Scaling.** A custom model does not scale to the player; one size for all. Change it and you change the collision, the reach and the camera. https://create.roblox.com/docs/reference/engine/classes/Humanoid/HipHeight

---

## 2. The player's avatar forced into one shape

**How it is built.** Keep the platform's character, then rewrite its `HumanoidDescription` and apply it: zero the body-part asset IDs (0 = the default Roblox blocky part), set `BodyTypeScale = 0`, clear the accessory slots, set the scales. Do it **after** appearance loads, or the platform overwrites you.
- Canonical remove-packages script: https://devforum.roblox.com/t/removing-existing-body-bundles/276631
- Blocky body part ID = 0: https://devforum.roblox.com/t/forcing-player-avatar-into-blocky-parts/4346953
- Applying after load: https://devforum.roblox.com/t/why-does-this-script-only-work-with-r15/402057

**What it can control.**
- Height, width, depth, head size, body type and proportion, each clamped 0–1. https://create.roblox.com/docs/reference/engine/classes/HumanoidDescription
- Accessory slots: the properties are lists of asset IDs "that determine what accessories should be **added** when the description is applied"; an empty string clears them. https://devforum.roblox.com/t/what-do-i-use-to-change-character-apperances/3316202

**What it cannot control.**
- **`BodyTypeScale = 0` does not make a body blocky.** It only blends the shape from classic to Rthro, and the docs say "when the value of this property is 0, the ProportionScale property has no effect." The blocky look comes from which mesh each body part uses. https://create.roblox.com/docs/reference/engine/classes/HumanoidDescription/BodyTypeScale · https://devforum.roblox.com/t/force-certain-players-have-the-blocky-r15-package/2788815 ("The only reason why some avatars are R15 blocky, Rthro, or one of the classic styles is their meshpart ids inside of each part.")
- **R6.** The scales "doesn't affect R6 body types". https://create.roblox.com/docs/characters/appearance
- **Layered clothing** is not a hat. It arrives through the clothing slots and needs clearing separately. https://create.roblox.com/docs/studio/avatar-settings

**Does a package still leak through? Yes, until you zero the six body-part IDs.** An Rthro package sets its own mesh IDs; scaling only re-proportions whatever mesh is worn. https://devforum.roblox.com/t/how-to-change-r15-package/317883

**The no-code version of this route** is Studio → Avatar Settings → Body → Build → *Custom Build* ("limits the user's avatar body type, height, width, head size, and proportions"), Appearance → *Custom Parts* ("override a user's default body part to a custom ID"), Accessories → *Custom Accessories* (tick the box, leave the ID blank, and "it will remove all player accessories of that category"). Same result as the script, no runtime fight.
- https://create.roblox.com/docs/studio/avatar-settings

**Who does this.** RIVALS is the blocky fixed-shape example: every player keeps their own avatar but the body is normalised, and the game forces R15 (`MorphToR15`). That is community-sourced, not a statement from Nosniy Games. **[guess]** they use Avatar Settings rather than a script, because the change is uniform and never undone on respawn.
- https://www.reddit.com/r/RivalsRoblox/comments/1h4dnuy/avatar_customisations
- https://games.roblox.com/v1/games?universeIds=6035872082 (raw `MorphToR15`)

---

## 3. Blocky specifically

**Square limbs are a mesh choice, not a scale choice.** Three parts to it:

1. **The rig.** R6 is blocky by nature: 6 parts, fixed 1×1×2 style limbs. R15 is 15 parts; it is only blocky if each part is a block mesh. https://create.roblox.com/docs/reference/engine/classes/Humanoid/RigType
2. **The mesh.** Body-part asset IDs of `0` give the default blocky parts. Any bundle swaps those for its own meshes. https://devforum.roblox.com/t/forcing-player-avatar-into-blocky-parts/4346953
3. **The scale.** "Classic" is one of the three official body standards, and Studio notes "classic style avatars are around 5 studs tall" against 6–6.5 for humanoid proportions. https://create.roblox.com/docs/avatar/character-bodies/specifications · https://create.roblox.com/docs/studio/avatar-settings

**Does the blocky look survive Rthro or a bundle?** No. At `BodyTypeScale = 0` an Rthro body is squashed to classic *proportions* but keeps its Rthro *meshes*. Only zeroing the six part IDs (or a custom rig, or Avatar Settings Custom Parts) gives real cubes. https://devforum.roblox.com/t/how-to-build-for-rthro/268705

**A custom mesh is not needed for square limbs.** A custom mesh (one skinned MeshPart, Mixamo style) is a different thing and it costs you the default animations and the tool weld — see §5.

**On R15 vs R6 for Hidden Gems:** the owner's clips read as blocky R15. R15 blocky keeps elbows and knees, so a pickaxe swing and a two-hand cut can bend. R6 cannot bend. The Forge is R6, but The Forge is a combat game that does not need the bend. Hidden Gems does.

---

## 4. What the big ones do

All rig values copied from `games.roblox.com/v1/games` on 2026-12-13. "Playing" is that same read.

| Game | Playing | Forced rig | How the body is made |
|---|---|---|---|
| RIVALS (2024) | 206,427 | `MorphToR15` | Player's avatar kept, body normalised to one R15 shape. Community-sourced. https://www.reddit.com/r/RivalsRoblox/comments/1h4dnuy/avatar_customisations |
| Arsenal (2015) | 3,224 | `MorphToR6` | Fixed preset skins, not your avatar; the "Appearance" avatar skin is out of use. https://arsenal.miraheze.org/wiki/Skins |
| Jailbreak (2017) | 4,580 | `MorphToR15` | Your avatar plus team attire (jumpsuit, police, SWAT). https://jailbreak.fandom.com/wiki/Attire |
| Deepwoken (2019) | 2,492 | `MorphToR15` | Game-built character: body type Lean/Regular/Large, face, hair, markings. R15 rig animated in R6 style. https://deepwoken.fandom.com/wiki/Character_Creation |
| Bee Swarm Simulator (2018) | 83,807 | `MorphToR15` | Your avatar, plus in-game accessories and bees. https://bee-swarm-simulator.fandom.com/wiki/Category:Accessories |
| Evade (2022) | 55,242 | `MorphToR6` | Your avatar morphed to R6, or a "Character" skin that replaces it. https://bloxodes.com/wiki/evade |
| **The Forge (2025)** | 16,147 | `MorphToR6` | Your avatar morphed to R6, race appearance drawn over it; size set by race. https://forge-roblox.fandom.com/wiki/Races |

One clean lesson: **the most played game on the list (RIVALS) does not build a body — it forces R15 and squeezes the shape.** The two that replace the body (Arsenal, Deepwoken's character creator) do it because the look is content they sell. Hidden Gems does not sell bodies; it needs the town to read as a place, so it needs the same guarantee RIVALS gets with the least work.

---

## 5. The cost

| Route | Your own animations | Avatar editor / shop | Tools and the pickaxe grip | Performance |
|---|---|---|---|---|
| **Fixed `StarterCharacter` rig** | Keep working **if** part names and the joint tree match default R15; `Animate` must sit in `StarterCharacterScripts`. https://devforum.roblox.com/t/default-animation-for-custom-character-not-working/1020074 | Off. The player's items never show. https://devforum.roblox.com/t/humanoiddescriptions-dont-apply-on-custom-characters/2210714 | Works **if** there is a real `RightHand` part with a `RightGripAttachment`; else the tool spawns unwelded and drops. https://devforum.roblox.com/t/where-is-the-humanod-structure-documented/3362466 | Cheap: one shared model, one set of mesh IDs, no marketplace loading. https://create.roblox.com/docs/performance-optimization/improve |
| **Forced `HumanoidDescription`** | Fine, but a scale change makes the default run animation out of step with `WalkSpeed` (slidey feet). https://devforum.roblox.com/t/default-animation-script-doesnt-work-on-custom-characters/2703844 | Still works — that is the risk. Items fight your description every respawn. https://devforum.roblox.com/t/why-does-this-script-only-work-with-r15/402057 | The real `RightHand` stays, so the grip is safe. | Costlier: per-player asset loading, and a reported freeze on `ApplyDescription`. https://devforum.roblox.com/t/lag-spike-when-calling-humanoid-applydescription-on-client-any-way-to-make-it-smoother/4589537 |
| **Avatar Settings (Custom Build / Custom Parts)** | Standard R15 clips can be pinned in the same tab. https://create.roblox.com/docs/studio/avatar-settings | Still works for what you allow; accessories can be cut by category. | The real hand stays. | Cheapest. No runtime work, one code path for everyone. |

**Collision and the movement numbers.** `WalkSpeed` is a target in studs per second, so walk 18 and sprint 26 stay 18 and 26 whatever the body looks like. https://create.roblox.com/docs/reference/engine/classes/Humanoid What changes is where the body sits and what it hits: standing height is `(0.5 × RootPart.Size.Y) + HipHeight`, and collision comes from the parts themselves (or one box in SingleCollider mode), so a taller or wider rig floats, clips or catches on things that the default R15 cleared. https://create.roblox.com/docs/reference/engine/classes/Humanoid/HipHeight

---

## The answer: the recommended route

**Use one fixed blocky R15 model as `StarterCharacter`, owned by the server, with the player's appearance switched off.** It is the only route that makes the body, the collision box and the animation set identical for every player, and it cannot be undone by a plan change, a bundle or a respawn — where the description route loses that fight on every respawn. Pair it with Avatar Settings (R15 only, no accessories, no custom build) so a player cannot squeeze through either.

The rig is a Studio object (`StarterPlayer` → `StarterCharacter`), not code. The code is only the guard:

```lua
-- ServerScriptService/Body.server.lua
local Players = game:GetService("Players")
game:GetService("StarterPlayer").LoadCharacterAppearance = false -- no hats or bundles on top
Players.PlayerAdded:Connect(function(player)
	player.CharacterAdded:Connect(function(char)
		local humanoid = char:WaitForChild("Humanoid")
		humanoid.HipHeight = Config.BodyHipHeight -- feet on the same ground plane
		humanoid.WalkSpeed = Config.WalkSpeed -- 18; sprint 26 stays in the sprint code
	end)
end)
```

`LoadCharacterAppearance = false` is documented as "no clothes (including hats), body colors, body packages or anything else related to the appearance of the player's avatar" — a second lock behind the rig. https://create.roblox.com/docs/reference/engine/classes/StarterPlayer

### The two things this breaks that we must fix elsewhere

1. **The pickaxe and every tool.** Tools weld to a part named `RightHand`; if the rig has no such part the tool spawns unwelded and falls, and if the part sits away from the visible hand the pickaxe floats. Keep `RightHand` and its `RightGripAttachment` in the rig, then re-set `Tool.Grip` once against our hand — a grip value authored on the default hand will sit wrong on ours. https://devforum.roblox.com/t/where-is-the-humanod-structure-documented/3362466
2. **The avatar editor and the shop.** What a player buys on Roblox stops showing, so any cosmetic idea must become an in-game item worn on our rig. Say this plainly in the game's own shop, or players will think their items are broken. https://devforum.roblox.com/t/humanoiddescriptions-dont-apply-on-custom-characters/2210714

---

## Known failure modes to watch

- **Hats and packages still appearing.** If the body comes from the platform, a bundle re-applies on every spawn and an accessory can survive `ApplyDescription`. Fix: the fixed rig, plus Avatar Settings → Accessories → Custom Accessories with a blank ID. https://devforum.roblox.com/t/applydescription-not-removing-some-accessories-when-called/694163 · https://create.roblox.com/docs/studio/avatar-settings
- **`HumanoidDescription` ignored on respawn.** Two causes: applied before appearance loads, or a custom character, where the engine "assumes you want your character to look like the starter character". Fix: `CharacterAppearanceLoaded`, or no description at all. https://devforum.roblox.com/t/humanoiddescriptions-dont-apply-on-custom-characters/2210714 · https://devforum.roblox.com/t/why-does-this-script-only-work-with-r15/402057
- **Animations retargeting wrong.** Bindings follow part names and the joint tree, not joint names; one renamed or missing part and the walk breaks. Fix: copy the default R15 part names exactly, then check the walk and the swing in Studio. https://devforum.roblox.com/t/where-is-the-humanod-structure-documented/3362466
- **Collision size changing the movement numbers.** Walk 18 and sprint 26 stay the same studs per second, but a different hip height or a wider torso changes where the feet land and what the body catches on — the character can float, clip a step, or feel slower on a taller rig. Fix: put `HipHeight` in `Config` and test the rig on the town steps and the pit rim before the art is final. https://create.roblox.com/docs/reference/engine/classes/Humanoid/HipHeight

---

## Sources read

- Roblox docs: StarterPlayer, HumanoidDescription, Humanoid.RigType, Humanoid.HipHeight, Players, GameAvatarType, Avatar Settings, character bodies specifications, character appearance, performance optimisation.
- Dev forum threads: StarterCharacter announcement, custom characters guide, default animation on custom characters, removing body bundles, forcing blocky parts, descriptions ignored on custom characters, apply-description failures, tool grip attachment, description apply freeze.
- Games: The Forge (7671049560), RIVALS (6035872082), Arsenal (111958650), Jailbreak (245662005), Deepwoken (1359573625), Bee Swarm Simulator (601130232), Evade (3647333358) — all read from the public games API on 2026-12-13.
- Guides and wikis: BloxInformer, Beebom, Gameranx, Rock Paper Shotgun, IGN, the Forge Fandom wiki, Arsenal Miraheze, Jailbreak and Deepwoken and Evade wikis.

Nothing here was tested in Studio. **The rig, the grip and the hip height must be tried in a live place before the art is locked.**
