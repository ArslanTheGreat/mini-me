# Concept art provenance

These files were made for the Hidden Gems project on **2026-12-07** with Freebuff's image
generation tool. They are original AI-assisted concept illustrations, not human-painted
production assets and **not screenshots of the Roblox place**. The in-game HUD portraits are
separate procedural vector cards in `Main.client.luau`.

Prompts used (summarized; the shared direction was "original stylized key art for an original
fantasy mining game, painterly semi-realistic character illustration, waist-up centered bust
portrait, dark navy background with crystal facets, clean silhouette, cinematic rim light, no
text, no logos, no watermark, no existing franchise characters"):

| File | Prompt focus |
| --- | --- |
| `mica-portrait.jpg` | Mica: mint-teal bob, freckles, teal eyes, brass headlamp on a teal headband, mint utility jacket, crystal brooch, pickaxe over shoulder, friendly determined expression, mint rim light. |
| `sable-portrait.jpg` | Sable: deep-violet hood, pale skin, one glowing amethyst eye, silver-white braid, dark leather cloak, purple gem clasp, guarded expression, violet rim light. |
| `cinder-portrait.jpg` | Cinder: coral-magenta spiky hair, warm brown skin, amber eyes, ember cheek scar, dark forge jacket with high collar and one battered iron shoulder guard, orange-magenta crystals and sparks, bold grin. |
| `halcyon-portrait.jpg` | Halcyon: long pale-gold hair, golden-brown skin, serene expression, floating golden halo, white-and-gold mantle with sunstone, regal bearing, gold rim light. |
| `mica-mining-key-art.jpg` | Mica in a teal jacket and headlamp swinging a pickaxe into a mint crystal vein in a stylized low-poly cavern, rails and mine supports, mint/violet/coral/gold shards, sparks, wide cinematic composition. |

The Mica key art was edited from an earlier draft to replace an orange hard hat and blonde hair
with Mica's teal bob and brass headlamp. Cinder was edited to replace black armor and bare
shoulders with a high-collared dark forge jacket and an iron shoulder guard, matching the
character description; the jacket has an open collar, not a sealed neckline.

## Teaser recipe

`make_teaser.py` builds `hidden-gems-concept-teaser.gif` from the five stills with Pillow, and refreshes the poster and four portrait thumbnails:

- 480×270, 42 displayed frames, 110 ms per frame, 2.5 MB.
- A slow zoom on each scene, a short dip through near-black between scenes, and a lower-third
  name/rarity caption. Every frame includes `CONCEPT ART · NOT GAMEPLAY`.
- `concept-teaser-poster.jpg` is frame 1 of that GIF, used as the lightweight README link.

Run it from this directory (Pillow is optional and not a game dependency):

```bash
python -m pip install pillow
python make_teaser.py
```
