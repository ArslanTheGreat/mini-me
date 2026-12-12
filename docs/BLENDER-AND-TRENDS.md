# Blender to Roblox, and what the short-form feed is doing

Research only. No Play, no place work, no accounts, no paid tools. Read on **12 Dec 2026**.
Every date below is the date on the page, not the date I read it. Where I did not open the page
myself, the row says "search result only".

Our own standard (`docs/blender-standard.md`) already fixes the asset side: triangle budget first,
blockout, bevels, baked maps, one GLB, Y-up. This file is about the other half: the rig, the clips,
and what the audience is watching.

---

# 1. Blender to Roblox: the technique hunt

## 1.1 Making a Blender rig match R15 so a clip plays without retargeting

**What it is.** Roblox publishes the R15 hierarchy and the joint names, and the community answer is
to stop hand-building the armature: export the rig out of Studio so the bone heads and tails come
from the real `C0`/`C1`, then animate that armature in Blender.

- **Character body specifications** - https://create.roblox.com/docs/avatar/character-bodies/specifications
  (living doc, no publish date). The hierarchy `Root -> HumanoidRootNode -> LowerTorso -> UpperTorso
  -> {Head, LeftUpperArm -> LeftLowerArm -> LeftHand, RightUpperArm -> ..., LeftUpperLeg ->
  LeftLowerLeg -> LeftFoot, RightUpperLeg -> ...}`, plus: `LowerTorso` and `Root` sit at 0,0,0, the
  character faces **+Z** and stands in **+Y**, and the export pose is I/A/T.
- **R6 to R15 joint table** - https://create.roblox.com/docs/characters/r6-only-to-r15-only
  (living doc). The `Motor6D` names and their parent parts: `Root`, `Waist`, `Neck`,
  `LeftShoulder`/`RightShoulder`, `LeftElbow`/`RightElbow`, `LeftWrist`/`RightWrist`,
  `LeftHip`/`RightHip`, `LeftKnee`/`RightKnee`, `LeftAnkle`/`RightAnkle`.
- **Motor6D reference** - https://create.roblox.com/docs/reference/engine/classes/Motor6D
  (living doc). `C0`/`C1`/`Transform` semantics. Note for 2025+: an R15 player character can spawn
  with `AnimationConstraint` instead of `Motor6D` when `AvatarJointUpgrade` is on, which is the
  default for new experiences.
- **Full Roblox <-> Blender rig animation pipeline** -
  https://devforum.roblox.com/t/full-roblox-%E2%86%94-blender-rig-animation-pipeline-motor6d-bone-compatible-ikfk-ikfk-switching/4042154
  (2 Nov 2025). Screenshots of the same rig in Blender and in Studio, a section on aligning bones,
  and the warning that a rig with plain bones will not export - only the `Motor6D` hierarchy does.

**How we would use it here.** Our miner is R15 and our pickaxe swing and carry poses are driven by
joint names. So: export the rig from Studio once, keep that armature as the only animation rig, and
never rename a bone. Then a clip authored in Blender lands on the character with no retarget step.
Two traps to write into the builder: the joint is `RightShoulder`, not `Right Shoulder`; and any
script that does `FindFirstChildOfClass("Motor6D")` on a player will miss an upgraded character.

**What I could not find.** Roblox documents the model orientation (+Z forward, +Y up) but not a
numeric bone-roll or axis convention for the R15 armature. The de-facto convention is whatever the
Studio export produces from `C0`/`C1`. Copy that armature; do not invent an axis.

## 1.2 Exporting the animation: FBX/glTF or the Blender plugin

**What it is.** Two routes, and the evidence points one way.

- **RBXMonkey - Roblox Importer/Exporter** (Cautioned's "Blender Animations" addon) -
  https://extensions.blender.org/approval-queue/roblox-animations-importer-exporter/
  Published 26 Oct 2025, current **v3.1.3 on 6 Nov 2026**, Blender 4.2 LTS and newer, free,
  GPL-3.0, 60,229 downloads. I opened this page. The author writes, in the comments: "I actually
  added support for regular deform bones without any sort of conversion ... Exporting the rig from
  studio isn't necessary for custom deform rigs." The 3.1.3 changelog lists "Fixes export of most
  custom rigs (export animations from rigs that were created on blender rather than on studio)".
- **Source and versions** - https://github.com/Cautioned/Blender-Animations-Plugin/releases
  (v3.1.3, 6 Nov 2026). The Studio side is free:
  https://create.roblox.com/store/asset/16708835782/Blender-Animations-ultimate-edition
- **"The animation is destroyed after being imported into Roblox from Blender"** -
  https://devforum.roblox.com/t/the-animation-is-destroyed-after-being-imported-into-roblox-from-blender/4151840
  (14 Dec 2025). The answer given: do not use FBX animations, use the Blender Animations plugin.
- **FBX settings, if we ever use FBX** - https://create.roblox.com/docs/art/modeling/export-requirements
  and https://create.roblox.com/docs/avatar/character-bodies/export (living docs): Path Mode Copy,
  Apply Scalings **FBX Unit Scale**, **Add Leaf Bones off**, Bake Animation only for keyframes.
  Leaf bones are the usual cause of "extra bones" and a frozen clip.
- **roblox-animation-transfer** (Den_S) - https://create.roblox.com/store/asset/716953901, created
  30 Mar 2017, last updated 17 Feb 2022, and its own thread says skinned meshes and bones are not
  supported. Legacy; do not start here.

**How we would use it here.** Take the plugin route and pin the version on both sides, because the
addon and the Studio plugin must match or the sync breaks. A rig with custom joints is exactly the
case the plugin now handles and FBX does not: our pickaxe hand, ore sack and lamp are extra joints
on the miner.

**Videos with a visible result.**
- *Roblox Blender Animation Tutorial 2025* - https://www.youtube.com/watch?v=k8hanW7FFuA
  (16 Feb 2025). Full Studio -> Blender -> Studio loop with the plugin; chapters at 2:27 export rig,
  8:24 Blender, 16:36 export animation. Search result only.
- *Roblox Animation in Blender: Full Beginner Guide [2026]* - https://www.youtube.com/watch?v=eg6COxaPCyo
  (18 Nov 2025). Search result only.

## 1.3 A walk cycle that reads at 15 m

**What it is.** The official R15 walk tutorial, with the frame numbers already chosen, plus the two
details that make it read from a distance.

- **Create character animations** -
  https://create.roblox.com/docs/tutorials/use-case-tutorials/animation/create-an-animation
  (living doc). I opened this page. Poses are Contact, Low, Passing, High. Left step on frames
  **1, 3, 6, 9**; right step on **12, 15, 18, 21**. Arms swing opposite their own leg ("because the
  left foot is in front, their left arm is behind"). The body height is keyed on `LowerTorso` so the
  planted foot stays on the ground: down at Contact and Low, up at Passing and High.
- **Animation Editor** - https://create.roblox.com/docs/animation/editor (living doc). "By default
  animations run at 30 frames per second", and the timeline reads `seconds:frames`.
- **The COMPLETE Guide to Walk Cycle Animation**, owenferny -
  https://www.youtube.com/watch?v=tpZfDPEz68M (29 Apr 2024). 45 minutes, finished cycle on screen at
  37:55, chapters for contacts at 0:35 and ups/downs/passing at 3:09. Search result only.
- **Walk cycle: contact, down, passing, up**, Bouncing Ball -
  https://www.bouncingball.fr/en/blog/walk-cycle-animation (8 Oct 2026). Diagram-led, with the
  pelvis path: down is lowest, up is highest. Search result only.
- **Step-by-step walk cycle**, Rakiz - https://rakiz.com/step-by-step-walk-cycle-tutorial
  (31 Jul 2025). The planted-foot fix: remove rotation on the planted foot control (Alt+R) on Down
  and Up so the foot stays flat and does not slide. Search result only.

**How we would use it here.** Author on the official grid, not on a 24-frame grid: keys on whole
30ths so nothing is resampled off-grid. A 24-frame cycle at 30 fps drifts, and the drift shows as a
hitch every step. For a miner at 15 m the silhouette is the contact pose and the pelvis height; the
detail is the planted foot. Our mine floor is uneven, so the planted-foot rule matters more here
than on a flat town deck.

## 1.4 An idle breath you cannot spot in two seconds

**What it is.** A short breath loop is easy; hiding its period is the work. The method is a base
breath plus macro variation over several loops, with the motion travelling up the spine.

- **Breathing life into idle animations**, AnimSchool -
  https://blog.animschool.edu/2024/06/14/breathing-life-into-idle-animations (14 Jun 2024). Build a
  base loop, then add macro variations over three to six loops, layer overlap so the hips drive and
  the motion travels up the spine, and vary timing so the loop hides. Search result only.
- **Idle animation in Blender**, TURNA - https://geturna.com/en/guides/idle-animation-blender
  (29 Oct 2026, updated 8 Dec 2026). The Blender mechanics: key the extremes, make the first and
  last key identical, then Graph Editor -> Channel -> Extrapolation Mode -> Make Cyclic; example
  loop frames 1 to 61. Search result only.
- **Gameplay animation essentials: idles**, AnimotionX -
  https://www.animotionx.com/en/post/gameplay-animation-essentials-%C3%A9pisode-2-5-idles
  (20 Aug 2025). Game constraints: perfect loop, feet near the other clips' foot positions so
  blending does not pop, interruptible at any moment, readable from all angles, fixed root motion.
  Search result only.
- **Video:** *fastest way to make smooth idle animations in 5 minutes*, distovi -
  https://www.youtube.com/watch?v=a4rmu494v7c (23 Jul 2024). Roblox-specific, shows the finished
  idle. Search result only.

**How we would use it here.** A 61-frame breath at 30 fps is 2.03 s, which is exactly the loop the
eye catches. So: keep that as the base, then add two or three slower macro keys across 15 to 20 s
(a weight shift, a look toward the seam, a shoulder settle) so the period is not 2 s. The idle also
has to blend into the pickaxe swing without a foot pop, so keep the feet in the same place as the
swing's first frame.

## 1.5 Several clips from one base

**What it is.** Mirroring and in-place authoring, both free.

- **Blender manual, Copy/Paste Pose** -
  https://docs.blender.org/manual/en/latest/animation/armatures/posing/editing/copy_paste.html
  (9 Dec 2026). `Shift+Ctrl+V` pastes a pose flipped across X and matches bones **by name**, which
  is why R15's `Left*`/`Right*` naming makes mirroring free. Search result only.
- **Rakiz walk cycle** (31 Jul 2025, above). Copy frame 1, paste on 25, paste flipped on 13, so the
  second step is a perfect mirror and the loop closes.
- **Export avatar animations from Maya** -
  https://create.roblox.com/docs/art/characters/export-avatar-animations-from-maya (living doc).
  The in-place rule: Roblox avatar animations cannot move a character, so mute the rig's translation
  channel for locomotion clips.
- **"Animation positioning not working correctly"** -
  https://devforum.roblox.com/t/animation-positioning-not-working-correctly/3642838 (8 May 2025).
  The editor shows root motion, but the Humanoid Animator applies joint rotations only; translation
  keyed on the HumanoidRootPart is stripped.
- **RootMotion module** -
  https://devforum.roblox.com/t/rootmotion-module-animate-the-humanoidrootpart-with-ease-simple-no-conversion-needed/3843087
  (26 Jul 2025). Free module that turns torso animation into HumanoidRootPart movement, with
  before/after clips.
- **Blender actions for games** - https://playermotion.games/lessons/blender-animation/organize-blender-actions
  (undated). The copy routine: duplicate a base action, rename `Idle` / `Walk` / `Run` / `Jump`,
  protect it.

**How we would use it here.** One base action, then duplicates: `Idle`, `Walk`, `CarryWalk`,
`MineSwing`, `MineSwingLeft`, `Emote`. The left-hand swing is a flipped paste, not new animation.
Everything locomotion stays in place; if a lunge must move the miner, script the root, do not bake it
into the clip.

## The three to take first

1. **Export the rig from Studio and animate that armature, then export clips with RBXMonkey.**
   https://extensions.blender.org/approval-queue/roblox-animations-importer-exporter/ (v3.1.3,
   6 Nov 2026) and https://www.youtube.com/watch?v=k8hanW7FFuA (16 Feb 2025). It is the route that
   survives our extra joints, and the FBX route is the one people report losing the clip on.
2. **Author the walk on the official frame grid 1/3/6/9 and 12/15/18/21, with the height keyed on
   LowerTorso and the planted foot flat.**
   https://create.roblox.com/docs/tutorials/use-case-tutorials/animation/create-an-animation and
   https://rakiz.com/step-by-step-walk-cycle-tutorial (31 Jul 2025). This is the difference between
   a walk that reads at 15 m and one that slides.
3. **Mirror instead of re-animating.** https://docs.blender.org/manual/en/latest/animation/armatures/posing/editing/copy_paste.html
   (9 Dec 2026). Paste Pose Flipped halves the walk and gives the left-hand swing for free.

---

# 2. TikTok and YouTube: what is trending in this genre

Ten videos from the mining, digging, gem and collection niche, 2024 to 2026. Hooks for YouTube
Shorts are literal transcript lines with timestamps. TikTok does not give a transcript without a
login, so those hooks are the caption or the on-screen text, and the numbers are likes, not views.
None of these were opened by me; they come from search results, so treat the counts as reported.

| # | Link | Date | Hook, first 2 s | Format | Mechanic it features |
|---|------|------|-----------------|--------|----------------------|
| 1 | https://www.tiktok.com/@yezxfxz/video/7529392855798795534 | 21 Jul 2025 | "New Game called Prospecting on Roblox! it just came out and has 30k active. dig and fisch combined" (4.6K likes) | Voice over gameplay | Digging plus panning loop |
| 2 | https://www.youtube.com/shorts/y2Vg6xYTvn4 | 24 Jul 2025 (115K views) | "This new Roblox game with over 50,000 players got hacked." | Voice over gameplay, news | Luck and dig multiplier codes (2x luck, 2x dig) |
| 3 | https://www.youtube.com/shorts/N63BgfdTASQ | 5 Jul 2026 (126K views) | "Today I will use an agony bomb on Mount Everest." | Voice over gameplay, then reveal | Explosive mining on a mythic mountain, then a loot percentage reveal ("anything above 54%?") |
| 4 | https://www.youtube.com/shorts/EaO-bO-ApKs | 6 Jul 2026 (92K views) | "Easiest way to get agony bomb in mine mountain." | Text on screen tutorial | Shop stock and a rare item that costs 600M |
| 5 | https://www.youtube.com/shorts/dovFgeSRKzU | 4 Jul 2026 (88K views) | "This is probably the easiest way to earn billions." | Voice over gameplay, exploit route | Money loop: wind bombs on a wind vane |
| 6 | https://www.youtube.com/shorts/ZEc0a37CrfU | 10 Aug 2026 (60K views) | "Every working code in Dig and Clean so the game first updated yesterday..." | Text on screen list | Luck codes, 2x and 10x |
| 7 | https://www.youtube.com/shorts/kPABsoV8Zos | 23 Aug 2025 (27K views) | No hook: starts mid-conversation, "Oh yeah, this P's really good..." | Raw POV, unedited | Exotic ore reveal (Voidstone) |
| 8 | https://www.tiktok.com/@cheveux.noirs5/video/7664318244106308885 | 19 Jul 2026 (122.9K likes) | "How to find Runes" | Text on screen, POV | Secret spot and rune hunting |
| 9 | https://www.tiktok.com/@venpresss/video/7531919678470376717 | ~24 Jul 2025 (281.1K likes) | "Top 3 best Enchants in Prospecting" | Text on screen listicle | Enchant and upgrade build |
| 10 | https://www.tiktok.com/@twocalories/video/7533349661369781560 | ~24 Jul 2025 (148.6K likes) | "npc quests r the best for meteor shards or exp" | Voice over gameplay | NPC quest turns into currency |

## What the popular ones do that Hidden Gems does not

**1. They put a visible luck or rarity multiplier on screen as the thing to chase.**
The most repeated subject in the set is a number that multiplies your odds: "2x luck", "10x luck",
"top 3 enchants". Video 6 (https://www.youtube.com/shorts/ZEc0a37CrfU) is nothing but codes that
grant 2x and 10x luck, and it did 60K views; video 9
(https://www.tiktok.com/@venpresss/video/7531919678470376717) is a "top 3 enchants" listicle with
281.1K likes. We have ore seams and grades, but no player-facing luck stat that a creator can show,
compare or hand out as a code. There is nothing to screenshot.

**2. They have one named, absurdly rare drop with a percentage and a reveal beat.**
Video 3 (https://www.youtube.com/shorts/N63BgfdTASQ) opens by naming the item, spends the middle on
the swing, and ends on "here's what I got... anything above 54%?". The whole short is built around
one reveal. Video 7 (https://www.youtube.com/shorts/kPABsoV8Zos) is a long grind cut down to the
moment an Exotic Voidstone drops. Our seams and creature spots are systemic, not named: there is no
single chase item with a rarity percentage and a reveal to build 20 seconds around.

**3. They frame the sell and upgrade loop as absurd money per hour.**
Video 5 (https://www.youtube.com/shorts/dovFgeSRKzU) hooks on "the easiest way to earn billions";
video 4 (https://www.youtube.com/shorts/EaO-bO-ApKs) on an item that costs 600 million. The economy
is the content. We have two new worlds and a mine, but no visible income counter, sell screen or
per-hour figure, so there is nothing to make a "this setup makes X per hour" short about.

## What this research cannot say

- No TikTok or YouTube view leaderboard is public, so "top ten" means high engagement inside the
  mining and digging niche as the search surfaced it, not a global chart.
- TikTok gives likes, shares and comments, not views, and no transcript without a login. Rows 1, 8,
  9 and 10 use the caption as the hook.
- Rows 9 and 10 show month and day only; the year comes from the video id, so treat it as about
  July 2025.
- Nothing here is a retention measurement. A video doing well does not prove the mechanic keeps
  players; it proves the mechanic is easy to show in 20 seconds.
