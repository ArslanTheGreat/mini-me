# Card art contract for all 43 girls

This is the drop-in rule for the artist. Put every finished picture in this folder:

projects/hidden-gems-beta/assets/card-art/

Upload ids for the 21 girls with none: fill in `docs/CARD-ART-UPLOAD.md`, then use `scripts/test/card_art_ids_apply.py` (dry run by default, `--apply` writes both `CardArtIds.luau` copies) and check coverage with `scripts/test/card_art_ids_check.py`.

The map project has its own copy because it is a separate project root. The install script places all 43 files in both folders:

projects/hidden-gems-beta/assets/card-art/

projects/hidden-gems/assets/card-art/

Check the drop folder first: `python3 scripts/test/card_art_check.py <folder>`

Dry run the install: `python3 scripts/test/card_art_install.py <folder>`

Install all 43 files: `python3 scripts/test/card_art_install.py <folder> --apply`

The same rule applies to every girl in the table below:

- Format: JPEG only, with a file name that ends in .jpg. Other image formats are not accepted.
- Ideal size and aspect: 132 x 200 pixels, portrait, 33:50 (0.66). This is the same shape as the 132 x 200 card.
- Largest file: 512 KB.
- Keep her face and shoulders in the middle and upper part of the picture, because the card shows the top part and covers the lower part with her name and numbers.
- Look: a painted storybook portrait, warm and clear, in her own hair, skin and cloth colours with her family colours, calm and bold enough to read on a small phone.

| Girl | File name | Folder | Format | Ideal size | Aspect | Largest file | Look |
|---|---|---|---|---|---|---|---|
| sable | sable.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Sable Vane is a pale-skinned light-bearer with long black hair, wearing charcoal cloth with Umbra trim, shown as a calm portrait for her Prism card. |
| orla | orla.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Orla Quill is a warm-skinned healer with silver hair in a braid, wearing ivory cloth with Radiant trim, shown as a calm portrait for her Prism card. |
| ines | ines.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Ines Marrow is a warm-skinned cutter with red hair tied back, wearing rust cloth with Ember trim, shown as a calm portrait for her Radiant card. |
| brannoc | brannoc.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Brannoc Wisp is a pale-skinned scout with ash hair in a bob, wearing grey cloth with Gale trim, shown as a calm portrait for her Radiant card. |
| ysolde | ysolde.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Ysolde Fen is a warm-skinned healer with long brown hair, wearing moss cloth with Verdant trim, shown as a calm portrait for her Radiant card. |
| corin | corin.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Corin Slate is a warm-skinned guard with short dark hair, wearing slate cloth with Tide trim, shown as a calm portrait for her Radiant card. |
| wrenna | wrenna.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Wrenna Pike is a pale-skinned scout with fair hair tied back, wearing sea cloth with Tide trim, shown as a calm portrait for her Lustrous card. |
| cass | cass.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Cass Loom is a warm-skinned hauler with red hair in a bob, wearing rust cloth with Ember trim, shown as a calm portrait for her Lustrous card. |
| nell | nell.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Nell Farrow is a warm-skinned cutter with brown hair in a braid, wearing moss cloth with Verdant trim, shown as a calm portrait for her Lustrous card. |
| ode | ode.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Ode Ashby is a pale-skinned scout with short ash hair, wearing grey cloth with Gale trim, shown as a calm portrait for her Lustrous card. |
| tamsin | tamsin.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Tamsin Vell is a warm-skinned guard with long black hair, wearing charcoal cloth with Umbra trim, shown as a calm portrait for her Lustrous card. |
| rook | rook.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Rook Halloway is a pale-skinned light-bearer with short silver hair, wearing ivory cloth with Radiant trim, shown as a calm portrait for her Lustrous card. |
| mira | mira.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Mira Sedge is a warm-skinned healer with fair hair in a bob, wearing sea cloth with Tide trim, shown as a calm portrait for her Lustrous card. |
| pippa | pippa.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Pippa Posy is a warm-skinned guard with gold hair in a bob, wearing gold cloth with Radiant trim, shown as a calm portrait for her Polished card. |
| bess | bess.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Bess Crag is a warm-skinned cutter with red hair tied back, wearing rust cloth with Ember trim, shown as a calm portrait for her Polished card. |
| ivo | ivo.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Ivo Penn is a warm-skinned guard with short dark hair, wearing sea cloth with Tide trim, shown as a calm portrait for her Polished card. |
| lune | lune.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Lune Mock is a pale-skinned hauler with long brown hair, wearing moss cloth with Verdant trim, shown as a calm portrait for her Polished card. |
| sera | sera.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Sera Thistle is a pale-skinned scout with ash hair in a braid, wearing grey cloth with Gale trim, shown as a calm portrait for her Polished card. |
| odile | odile.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Odile Nett is a warm-skinned cutter with black hair tied back, wearing charcoal cloth with Umbra trim, shown as a calm portrait for her Polished card. |
| fen | fen.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Fen Marlowe is a warm-skinned healer with silver hair in a bob, wearing ivory cloth with Radiant trim, shown as a calm portrait for her Polished card. |
| greta | greta.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Greta Sorrel is a pale-skinned hauler with red hair in a bob, wearing rust cloth with Ember trim, shown as a calm portrait for her Polished card. |
| pip | pip.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Pip Wexley is a warm-skinned scout with short fair hair, wearing sea cloth with Tide trim, shown as a calm portrait for her Polished card. |
| anwe | anwe.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Anwe Hatch is a warm-skinned guard with brown hair tied back, wearing moss cloth with Verdant trim, shown as a calm portrait for her Polished card. |
| dora | dora.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Dora Penry is a warm-skinned hauler with long ash hair, wearing grey cloth with Gale trim, shown as a calm portrait for her Polished card. |
| tove | tove.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Tove Sandry is a pale-skinned cutter with silver hair in a braid, wearing ivory cloth with Radiant trim, shown as a calm portrait for her Polished card. |
| mica | mica.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Mica Vale is a warm-skinned cutter with brown hair in a bob, wearing moss cloth with Verdant trim, shown as a calm portrait for her Rough card. |
| tavi | tavi.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Tavi Flint is a warm-skinned cutter with short black hair, wearing rust cloth with Ember trim, shown as a calm portrait for her Rough card. |
| hild | hild.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Hild Fenwick is a pale-skinned hauler with red hair in a braid, wearing rust cloth with Ember trim, shown as a calm portrait for her Rough card. |
| mara | mara.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Mara Copp is a warm-skinned cutter with fair hair in a bob, wearing sea cloth with Tide trim, shown as a calm portrait for her Rough card. |
| nan | nan.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Nan Sill is a pale-skinned hauler with short brown hair, wearing moss cloth with Verdant trim, shown as a calm portrait for her Rough card. |
| tobit | tobit.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Tobit Rye is a warm-skinned guard with short ash hair, wearing grey cloth with Gale trim, shown as a calm portrait for her Rough card. |
| elska | elska.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Elska Dimm is a pale-skinned hauler with long black hair, wearing charcoal cloth with Umbra trim, shown as a calm portrait for her Rough card. |
| wren | wren.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Wren Stub is a warm-skinned scout with silver hair in a bob, wearing ivory cloth with Radiant trim, shown as a calm portrait for her Rough card. |
| kit | kit.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Kit Tolley is a warm-skinned scout with short red hair, wearing rust cloth with Ember trim, shown as a calm portrait for her Rough card. |
| sook | sook.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Sook Fern is a pale-skinned healer with long fair hair, wearing sea cloth with Tide trim, shown as a calm portrait for her Rough card. |
| bree | bree.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Bree Odam is a warm-skinned scout with brown hair tied back, wearing moss cloth with Verdant trim, shown as a calm portrait for her Rough card. |
| coby | coby.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Coby Hobb is a pale-skinned hauler with ash hair in a bob, wearing grey cloth with Gale trim, shown as a calm portrait for her Rough card. |
| lyn | lyn.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Lyn Sallow is a warm-skinned guard with black hair in a bob, wearing charcoal cloth with Umbra trim, shown as a calm portrait for her Rough card. |
| peg | peg.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Peg Doss is a pale-skinned hauler with silver hair in a braid, wearing ivory cloth with Radiant trim, shown as a calm portrait for her Rough card. |
| letty | letty.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Letty Brim is a warm-skinned guard with long red hair, wearing rust cloth with Ember trim, shown as a calm portrait for her Rough card. |
| ria | ria.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Ria Tull is a warm-skinned guard with fair hair in a braid, wearing sea cloth with Tide trim, shown as a calm portrait for her Rough card. |
| june | june.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | June Moss is a warm-skinned cutter with long brown hair, wearing moss cloth with Verdant trim, shown as a calm portrait for her Rough card. |
| ede | ede.jpg | projects/hidden-gems-beta/assets/card-art/ | JPEG (.jpg) | 132 x 200 px | 33:50 (0.66) | 512 KB | Ede Prowse is a pale-skinned cutter with ash hair tied back, wearing grey cloth with Gale trim, shown as a calm portrait for her Rough card. |
