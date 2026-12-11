# Chibi companion: why it reads ugly, and the rebuild rules

Research 2026-12-11. Sources: ugccraft.com 2026 shoulder-accessory silhouette guide; clip-studio chibi proportion article; Roblox avatar scaling + marketplace policy docs.

## The diagnosis
A shoulder chibi is not a small character. It is a silhouette read at 1-2 studs across, seen from behind a third-person camera, while the player moves. Five failures make it look ugly:
1. Too much face detail. Eyes, brows, blush and mouth all fighting in a space that is barely visible, so at distance they smear into a dark blob.
2. Too many props. Lantern + tool + scarf + gem all on one tiny shape.
3. Weak outer silhouette. Mushy outline, so the shape only makes sense up close.
4. Bad attachment posture. It floats beside the shoulder instead of sitting on it.
5. Outfit bullying. It shouts louder than the player's own avatar.

## The rules for the rebuild
- Head-to-torso ratio about 1:0.8 (head slightly bigger than the torso). Head is about 40% of total height. Legs short and plump, upper and lower body about 1:1.
- Face: two eyes only, each a dark almond with one white highlight. A dot or short curve for the mouth. No brows, no nose, no lashes. Blush optional and very faint.
- Two colours plus one accent. Cloth in muted slate blue and warm cream, accent amber gem. Hair one colour with one bold silhouette lock, chunky faceted low-poly planes, not strands.
- Shape first: the silhouette must read at 8 studs away as "small person with a big head and a lantern". Test by shrinking the render to 64 px and checking it still reads.
- One prop only. The lantern, because it also carries the light the world needs.
- Sit it on the shoulder: feet on the collar, one hand resting on the player's head, slight lean. Not hovering.
- It must sit behind the player's own colour scheme: no saturated colours, no glow stronger than the seam gems.
- Animate: 3 loops only (breath, look-around, lantern sway). No face animation at this scale.

## Roblox safety
Modest clothing, no skin beyond head, hands and lower legs, no suggestive shapes. Marketplace rule: eyes and mouth must be visually distinct from the head, so use a different colour, not shading.

## Reference
research/chibi-concept.jpg - generated concept sheet, three angles plus the shoulder version.

## Animation: it must live, not loop
Three loops is too thin. The chibi needs a small behaviour brain, weight 0 in gameplay terms (never blocks your view, never steals a click):
- STATES: Sit (default, feet on collar, lantern on the knee), Stand (gets up, balances with arms out, sways when you run), Patrol (walks a half circle on the shoulder, 4-8 steps, turns to face where the camera looks), Lean (rests a hand on your helmet/hair and looks down at you), Wave (one arm up when you look at it for a second), Cheer (arms up and hops when a seam breaks, a girl reveals, or a rare core pops).
- REACTIONS: a seam break = Cheer for 1.2 s. A reveal = Cheer then Wave. Low health = Sit, huddled, lantern dims. Standing still 8 s = Patrol, then Lean.
- PHYSICS: it is welded to a shoulder socket but the body parts animate, so running bob and lean read. Never ragdolls, never falls off.
- MOBILE of the shoulder: it can also hop down onto a bench or a plinth beside you when you stop there and hop back up when you move. Simple, 2-leg hop, 0.6 s.
- Readability: every state must read in one 64 px frame with no face change, using limbs and the lantern only.
- Prove: one picture per state, plus a 6 s clip of Patrol to Cheer when a seam breaks.

## Identity: it is HER, small
The shoulder chibi is the same girl as the card, shrunk. Her face and hair must be the recognisable part, so build every chibi from her own roster row, never from one shared body:
- HAIR: the girl's own hair colour, her own silhouette shape (long/braided/bun/twin tails/cropped), and her one signature lock or strand. The silhouette of the hair is what tells you which girl it is at 8 studs, so the hair must be the boldest shape on the whole chibi.
- FACE: her own eye colour and eye shape (round, sharp, sleepy), her own one mark - a freckle cluster, a small scar, a mole under one eye, a strand across the face - and her own expression default. Same eyes as the card art, painted in the same colour, so card and chibi match.
- CLOTH: her own gem colour as the accent. Everything else (slate, cream) stays shared so 43 girls still look like one world.
- Per girl that means: hair colour and shape, eye colour and shape, one face mark, gem accent, and her default expression. These come from Roster.luau, never from code branches per girl.
- Prove: a contact sheet of every girl's chibi head beside her card art, side by side, so any mismatch is visible in one picture. At least 6 girls shown, including Mica, Pippa and Tavi.

## Anime, not generic
The chibi is an anime girl's chibi: eyes large but simple (one dark shape, one highlight), hair in two tones with the fringe and one ahoge, cel shadow band under the fringe and on the neck, blush band. Everything above about modesty and full clothing applies to the chibi too: tunic, gloves, no bare shoulders, no chest shape.

## 11 Dec 13:35 - Master: rebuild every chibi from her card art, and they must be cute
His words: "also do or redo the chibis after u make all the girls based of thier u know picture on the card make sure the chibis are cute and not ugly u can reseaech assets and or research and then do modeling to get this done".
Order: (1) every girl's card art first, (2) then her chibi, built from her card, not from a generic doll.

### Research: what makes a chibi cute, not ugly
Sources: clip studio tips chibi proportion articles (4829, 4897, 10547, 10582), graphixly chibi guide, Roblox character body specifications.
- HEADS TALL: 1.5 to 2.5 heads for the cute read. 3 heads looks like a small adult, 4 or more stops being a chibi at all. Our chibi sits on a shoulder at about 2 studs tall, so build to 2 heads exactly: head 0.95 studs, body 0.95 studs.
- HEAD SHAPE: round, and as wide as it is tall or wider. No long chin, no cheekbones. A perfect curve for the jaw.
- EYES: the biggest single cue. One third to one half of the face height, set low on the face, with a gap of about 0.8 eye widths between them and 0.1 to 0.2 eye widths to the hair line. One clean dark upper lash shape, one big highlight and one small.
- NOSE AND MOUTH: a dot or nothing. Never a modelled nose. Mouth is a short line, or a small open smile.
- BLUSH: one soft band on each cheek. This alone does most of the "cute" work on a simple model.
- BODY: plush, not anatomy. Short plump arms, mitten hands, short legs, no knees, no elbows, no fingers. Round the torso into one shape.
- OUTFIT: simplify her card outfit to two or three big shapes and one colour. Keep the one thing that names her: the trade prop (pickaxe, sack, lantern, spyglass, shield, bandage).
- HAIR: the silhouette carries her identity. Keep her card hair colour and style (bob, braid, long, tied, short) as three or four simple shapes plus one lock that breaks the outline.
- MISTAKES THAT MAKE IT UGLY: realistic face on a big head (uncanny), eyes too small, long chin, thin stick limbs, a body that is too tall, too many parts, dark muddy colours, and a flat unlit look.
- ROBLOX LIMIT: keep the pet as parts, not a Humanoid, so it cannot get stuck or killed; weld to the shoulder and drive it with a bob and a lean, no animation asset needed.

### How each chibi is made from her card
One function, one row per girl from Roster: hair colour, hair style, eye colour, cloth colour, family colour for the trim, and her trade prop. Nothing is copied per girl; a 44th girl is still one line.
Card art: research/cards/full/<id>.jpg for all 43, made to one recipe - anime, waist-up, three-quarter turn, warm brass key light upper left, cool fill lower right, soft vignette, modest high-collar miner clothing, one trade prop, no text.
