"""Generate the v59 Hidden Gems whole-world asset catalog.

This is the single source for the authored asset process: every named visual asset
gets a Hero / Turnaround / Exploded triplet, the seven-point numerical contract, a
runtime owner and a mesh block. The script emits the pure Luau table, one Markdown
sheet per asset, a machine-readable catalog and a compact manifest.

Run from lead-agent-system:
  python3 scripts/world_forge/build_catalog.py
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROJECT = ROOT / "projects" / "hidden-gems"
SHARED = PROJECT / "src" / "shared"
FORGE_DIR = PROJECT / "assets" / "forge"
SPECS = PROJECT / "assets" / "specs" / "forge"

FAMILY_ORDER = (
    "gem",
    "card",
    "muse",
    "creature",
    "boss",
    "character",
    "machine",
    "tool",
    "place",
    "structure",
)

REQUIRED_FIELDS = (
    "hero",
    "turnaround",
    "exploded",
    "overview",
    "proportions",
    "parts",
    "palette",
    "glow",
    "motion",
    "conflict",
    "collision",
    "lod",
    "pivot",
)

ASSETS: list[dict] = []

FAMILY_RULES = {
    "gem": {
        "source": "Mining / Abyss",
        "runtime": "Boot.make_deposit",
        "proportions": "base 22%, central crystal 52%, secondary shards 20%, glow 6%",
        "parts": 9,
        "glow": "one PointLight at the core, 10-18 studs; one sparkle emitter; no client reward part",
        "motion": "static; the light may pulse locally, but the server owns the vein HP",
        "collision": "base and central crystal collide; decorative shards do not",
        "lod": "full cluster under 90 studs; core plus base beyond that",
        "pivot": "ground contact under the central crystal",
        "mesh_kind": "crystal",
        "meshable": True,
    },
    "card": {
        "source": "Cards",
        "runtime": "CardDeck.luau",
        "proportions": "frame 18%, portrait 68%, type band 9%, rank trim 5%",
        "parts": 6,
        "glow": "local ViewportFrame rim and rarity colour; never a world light",
        "motion": "local 12-degree orbit only while the inspect card is open",
        "collision": "none; UI only",
        "lod": "one card mesh at all distances; no world LOD",
        "pivot": "card centre",
        "mesh_kind": "card",
        "meshable": False,
    },
    "muse": {
        "source": "Muses",
        "runtime": "MuseCompanion.luau",
        "proportions": "core 35%, four orbit shards 35%, halo 20%, trail 10%",
        "parts": 8,
        "glow": "local core light and rank halo; cosmetic only",
        "motion": "local orbit at 1.2 studs radius with a 0.12-stud bob",
        "collision": "none; local-only companion",
        "lod": "one simplified core at 45+ studs",
        "pivot": "core centre",
        "mesh_kind": "spirit",
        "meshable": True,
    },
    "creature": {
        "source": "Wildlife / Mythicals",
        "runtime": "Wildlife.luau / LivingWorld.luau",
        "proportions": "body 46%, head 16%, limbs or fins 24%, accent detail 14%",
        "parts": 9,
        "glow": "accent Neon only; no reward-bearing emitter",
        "motion": "server-owned deterministic orbit; local bob or flap only",
        "collision": "none; cosmetic fauna",
        "lod": "full body at 80 studs; body plus accent at distance",
        "pivot": "body centre",
        "mesh_kind": "creature",
        "meshable": True,
    },
    "boss": {
        "source": "CinderCore",
        "runtime": "CinderCore.build_warden",
        "proportions": "torso 48%, head 16%, arms 22%, legs 12%, chest 2%",
        "parts": 9,
        "glow": "chest PointLight 22 studs; two Neon eyes",
        "motion": "none until the server fires the entrance state",
        "collision": "anchored landmark; no client damage path",
        "lod": "full statue under 120 studs; torso and eyes beyond",
        "pivot": "arena ground contact",
        "mesh_kind": "boss",
        "meshable": True,
    },
    "character": {
        "source": "Characters / Wayfarers / RegionNPCs",
        "runtime": "Characters.luau / LivingWorld.luau / RegionNPCs.luau",
        "proportions": "torso 34%, head 16%, limbs 25%, coat and props 25%",
        "parts": 18,
        "glow": "one accent light for a prop or visor; nameplate is local UI",
        "motion": "idle bob, look-at and short patrol; feet stay on the authored shelf",
        "collision": "non-collidable character parts; server-anchored root",
        "lod": "full body under 75 studs; torso and accent beyond",
        "pivot": "ground contact between the feet",
        "mesh_kind": "character",
        "meshable": True,
    },
    "machine": {
        "source": "Vehicles",
        "runtime": "VehicleBay.luau",
        "proportions": "chassis 52%, wheels or thrusters 24%, cage/cargo 18%, seats/trim 6%",
        "parts": 12,
        "glow": "one accent bar and one tail light; no headlight reward",
        "motion": "server physics; wheel or thruster assemblies obey the authored limits",
        "collision": "chassis collides; decoration is welded and non-colliding",
        "lod": "full machine under 80 studs; chassis, seat and wheels beyond",
        "pivot": "chassis centre",
        "mesh_kind": "vehicle",
        "meshable": True,
    },
    "tool": {
        "source": "ToolCatalog",
        "runtime": "ToolFactory.luau / Pickaxe.luau",
        "proportions": "handle 58%, working head 32%, collar/core 8%, wrap 2%",
        "parts": 9,
        "glow": "core or scanner accent only; server owns every mining effect",
        "motion": "local grip and swing; server owns range and cooldown",
        "collision": "none; Tool handle is non-colliding",
        "lod": "one tool silhouette at all distances",
        "pivot": "grip centre",
        "mesh_kind": "tool",
        "meshable": True,
    },
    "place": {
        "source": "Atlas / ArchipelagoLayout / Abyss / Deepworks",
        "runtime": "Archipelago.luau / AbyssWorld.luau / CinderCore.luau / WorldMap.luau",
        "proportions": "terrain 62%, landmark 20%, paths 10%, light and atmosphere 8%",
        "parts": 1,
        "glow": "zone-owned landmark light only; no global Lighting ownership",
        "motion": "static world composition with authored player routes",
        "collision": "walkable floors, walls and cliffs collide; scatter does not",
        "lod": "world composition; prop-level LOD is owned by the prop sheet",
        "pivot": "world origin of the authored composition",
        "mesh_kind": "composition",
        "meshable": False,
    },
    "structure": {
        "source": "Abyss",
        "runtime": "AbyssWorld.luau",
        "proportions": "footprint 48%, shell 28%, roof/silhouette 16%, terminal 8%",
        "parts": 14,
        "glow": "one landmark light and one terminal prompt; no free reward",
        "motion": "static; doors or lifts are server-owned states",
        "collision": "floors, walls and railings collide; signage does not",
        "lod": "full structure under 120 studs; shell and beacon beyond",
        "pivot": "ground contact at the centre of the footprint",
        "mesh_kind": "structure",
        "meshable": True,
    },
}


def rgb(value: tuple[int, int, int]) -> list[int]:
    return [int(value[0]), int(value[1]), int(value[2])]


def hex_colour(value: list[int]) -> str:
    return "#%02X%02X%02X" % tuple(value)


def snake(value: str) -> str:
    out = []
    for char in value.lower():
        out.append(char if char.isalnum() else "_")
    text = "".join(out)
    while "__" in text:
        text = text.replace("__", "_")
    return text.strip("_")


def asset(
    *,
    id: str,
    family: str,
    name: str,
    role: str,
    source: str,
    runtime: str,
    width: float,
    height: float,
    depth: float,
    primary: tuple[int, int, int],
    accent: tuple[int, int, int],
    features: list[str] | None = None,
    meshable: bool | None = None,
    parts: int | None = None,
    tags: list[str] | None = None,
    hero: str | None = None,
    turnaround: str | None = None,
    exploded: str | None = None,
    proportions: str | None = None,
    glow: str | None = None,
    motion: str | None = None,
    collision: str | None = None,
    lod: str | None = None,
    pivot: str | None = None,
) -> dict:
    rule = FAMILY_RULES[family]
    colours = rgb(primary)
    accent_colours = rgb(accent)
    feature_list = features or []
    meshable_value = rule["meshable"] if meshable is None else meshable
    part_count = rule["parts"] if parts is None else parts
    width = round(float(width), 3)
    height = round(float(height), 3)
    depth = round(float(depth), 3)
    view = f"three-quarter front-right of {name}"
    return {
        "id": id,
        "family": family,
        "source": source,
        "name": name,
        "runtime": runtime,
        "role": role,
        "tags": tags or [],
        "hero": hero or (
            f"{view}. The silhouette reads at 28 studs and at 720p on a phone; "
            f"{role.lower()} is readable before any detail. The Hero view is ground truth."
        ),
        "turnaround": turnaround or (
            f"Orthographic front (+Z), side (+X) and top (+Y) inside the "
            f"{width:.2f} x {height:.2f} x {depth:.2f} stud box. Every view keeps the "
            f"same pivot ({rule['pivot']}) and the same primary silhouette."
        ),
        "exploded": exploded or (
            f"Separate the {name} into its authored shell, accent, interaction socket and "
            f"detail pieces in that order. Exploded offsets are illustrative and may not "
            f"move the pivot, collision body or interaction socket."
        ),
        "overview": f"{width:.2f} wide x {height:.2f} high x {depth:.2f} deep studs; "
        f"{part_count} authored parts; source {source}; runtime {runtime}.",
        "proportions": proportions or rule["proportions"],
        "parts": part_count,
        "palette": (
            f"primary {hex_colour(colours)} RGB {tuple(colours)}; "
            f"accent {hex_colour(accent_colours)} RGB {tuple(accent_colours)}; "
            f"material follows the runtime owner and must keep contrast at mobile size."
        ),
        "glow": glow or rule["glow"],
        "motion": motion or rule["motion"],
        "conflict": (
            "The Hero view is absolute ground truth. A Turnaround, Exploded or numeric "
            "value that moves the pivot, changes the interaction socket or breaks the "
            "authored silhouette loses to the Hero view."
        ),
        "collision": collision or rule["collision"],
        "lod": lod or rule["lod"],
        "pivot": pivot or rule["pivot"],
        "mesh": {
            "kind": rule["mesh_kind"],
            "width": width,
            "height": height,
            "depth": depth,
            "colors": [colours, accent_colours],
            "features": feature_list,
            "meshable": meshable_value,
        },
    }


# Every gem has an authored crystal habit. These are not colour swaps: the width,
# height, part count, silhouette and Hero/Turnaround/Exploded text all differ, so the
# generated sheet and the Blender mesh have real individual landmarks to hit.
GEM_OVERRIDES = {
    "mica": dict(
        width=2.4, height=4.2, depth=2.4, parts=8,
        features=["six-sided mint column", "three stepped satellites", "slate plinth", "pale core"],
        proportions="plinth 26%, central column 55%, stepped satellites 13%, glow 6%",
        glow="one mint core PointLight, 10 studs, brightness 0.9; sparse 5-rate sparkle",
        hero="Three-quarter front-right of the Mica seam. One hexagonal mint column rises from a low slate plinth, with three stepped satellite columns and a clear pale core. The compact, orderly columns read as a Common seam before the player is in range.",
        turnaround="Front shows the 0.9-stud column face and two satellite steps; side shows the 4-degree lean into the host; top shows a three-point triangle around the centre and a 2.4-stud base. No point leaves the 4.8-stud footprint.",
        exploded="Slate plinth, six-sided column, three stepped satellites, base collar, pale core, sparkle emitter and server HP billboard. The light and billboard are outside the mesh silhouette.",
        collision="plinth and central column collide; the three stepped satellites are non-colliding",
        lod="full columnar cluster under 80 studs; column and plinth at distance",
        pivot="ground contact under the hexagonal column",
    ),
    "sable": dict(
        width=3.4, height=5.2, depth=2.0, parts=10,
        features=["twin crossed blades", "black spar", "two needle shards", "violet pedestal"],
        proportions="crossed blades 58%, pedestal 24%, needle shards 12%, glow 6%",
        glow="one violet core PointLight, 13 studs, brightness 1.0; 6-rate sparkle",
        hero="Three-quarter front-right of the Sable seam. Two dark violet blades cross above a narrow black spar, and two needle shards frame the intersection. The crossed negative space is the read from the trail; it must stay open, never filled into one lump.",
        turnaround="Front shows the X of the twin blades; side shows the 2.0-stud depth and the spar behind the front blade; top shows a 38-degree crossing angle inside a 3.4 x 2.0-stud base. Both needles sit inside the footprint.",
        exploded="Violet pedestal, black spar, front blade, rear blade, left needle, right needle, crossing collar, core, sparkle emitter and HP billboard.",
        collision="pedestal and spar collide; the crossed blades and needles are non-colliding",
        lod="full crossed silhouette under 90 studs; front blade and pedestal at distance",
        pivot="ground contact below the crossing collar",
    ),
    "cinder": dict(
        width=3.0, height=5.6, depth=3.0, parts=11,
        features=["flame spire", "three rising tongues", "charred crown", "ember vent", "basalt plinth"],
        proportions="flame spire 42%, rising tongues 26%, crown 14%, plinth 12%, glow 6%",
        glow="one orange PointLight, 15 studs, brightness 1.4; ember sparkle rate 9",
        hero="Three-quarter front-right of the Cinder seam. A single orange flame spire climbs out of a basalt plinth while three shorter tongues lean up its left side. The charred crown tips forward, so the silhouette reads as fire caught in stone, not a generic spike.",
        turnaround="Front shows the asymmetric three-tongue step; side shows the crown overhang and the 6-degree forward lean; top shows a 3.0-stud triangular base with the vent open on the approach side.",
        exploded="Basalt plinth, flame spire, three rising tongues, charred crown, ember vent, core, sparkle emitter and HP billboard. The vent is a surface recess, not a second light.",
        collision="plinth and flame spire collide; tongues and crown are non-colliding",
        lod="full flame cluster under 90 studs; spire, crown and plinth at distance",
        pivot="ground contact below the flame spire",
    ),
    "halcyon": dict(
        width=4.4, height=4.0, depth=4.4, parts=13,
        features=["six-point gold crown", "four crown bands", "broad ceremonial plinth", "sun core"],
        proportions="crown points 40%, crown bands 22%, plinth 28%, glow 10%",
        glow="one gold PointLight, 18 studs, brightness 1.3; slow 4-rate sparkle",
        hero="Three-quarter front-right of the Halcyon seam. Six gold points form a low crown on a broad ceremonial plinth, with four bands joining them into one ring. The wide crown is readable from above and cannot be mistaken for a vertical spike.",
        turnaround="Front shows the six-point crown edge; side shows the same low ring without a tall centre; top shows the complete 4.4-stud crown and open middle around the core.",
        exploded="Broad plinth, six crown points, four crown bands, central sun core, ring light, sparkle emitter and HP billboard. The plinth stays wider than the crown.",
        collision="plinth and crown ring collide; the six points are non-colliding",
        lod="full crown under 100 studs; plinth and crown ring at distance",
        pivot="ground contact at the plinth centre",
    ),
    "lumen": dict(
        width=2.8, height=3.8, depth=2.8, parts=9,
        features=["pale lantern crystal", "four hanging points", "open calcite cage", "low lamp base"],
        proportions="lantern body 44%, hanging points 24%, cage 20%, lamp base 8%, glow 4%",
        glow="one pale cyan PointLight, 12 studs, brightness 1.1; lantern sparkle rate 4",
        hero="Three-quarter front-right of the Lumen seam. A pale calcite lantern hangs inside an open four-post cage above a low lamp base; four small points catch the rim. The open gaps keep it a lantern, not a solid pillar.",
        turnaround="Front shows the open cage and hanging points; side shows the lantern depth and the 0.3-stud rim clearance; top shows four posts around the bright core and a 2.8-stud base.",
        exploded="Lamp base, four cage posts, lantern crystal, four hanging points, rim collar, pale core, sparkle emitter and HP billboard.",
        collision="lamp base and lantern body collide; cage posts and hanging points are non-colliding",
        lod="full lantern under 70 studs; lantern and base at distance",
        pivot="ground contact below the lamp base",
    ),
    "vesper": dict(
        width=4.8, height=4.4, depth=2.0, parts=12,
        features=["five-shard veil fan", "thin fluorite membrane", "split base", "veiled core"],
        proportions="fan shards 48%, veil membrane 28%, split base 18%, glow 6%",
        glow="one violet PointLight, 13 studs, brightness 0.9; 5-rate sparkle",
        hero="Three-quarter front-right of the Vesper seam. Five slanted fluorite shards open like a hand fan, joined by a thin violet membrane. The fan is broad but shallow, and the veiled core sits behind the middle shard rather than on top.",
        turnaround="Front shows all five fan tips at different heights; side shows only the 2.0-stud membrane depth; top shows a 74-degree fan opening from a split 4.8-stud base.",
        exploded="Split base, five fan shards, membrane, core housing, veiled core, sparkle emitter and HP billboard. The membrane is additive and does not add collision.",
        collision="split base and centre shard collide; the four outer shards and membrane do not",
        lod="full fan under 90 studs; centre shard, base and membrane at distance",
        pivot="ground contact at the fan hinge",
    ),
    "amara": dict(
        width=4.6, height=4.8, depth=4.6, parts=14,
        features=["six petal shards", "central amethyst spire", "radial ring base", "blossom core"],
        proportions="petal shards 40%, central spire 28%, ring base 24%, glow 8%",
        glow="one amethyst PointLight, 16 studs, brightness 1.2; blossom sparkle rate 7",
        hero="Three-quarter front-right of the Amara seam. Six amethyst petal shards open around a central spire on a radial ring base. The flower reads from the trail through its even six-fold rhythm, and the centre stays the tallest point.",
        turnaround="Front shows three petal tips and the centre spire; side repeats three tips at a different angle; top shows all six petals and the open ring base inside a 4.6-stud footprint.",
        exploded="Radial ring base, six petal shards, central spire, blossom collar, core, sparkle emitter and HP billboard. Petals hinge at the ring and never cover the interaction face.",
        collision="ring base and central spire collide; the six petals are non-colliding",
        lod="full blossom under 100 studs; central spire and ring base at distance",
        pivot="ground contact at the blossom centre",
    ),
    "selene": dict(
        width=5.0, height=4.2, depth=5.0, parts=12,
        features=["open silver wreath", "eight floating points", "still central shard", "mirror plinth"],
        proportions="wreath arc 36%, floating points 26%, central shard 24%, plinth 8%, glow 6%",
        glow="one white PointLight, 17 studs, brightness 0.9; still 3-rate sparkle",
        hero="Three-quarter front-right of the Selene seam. An open silver wreath circles a short still shard above a mirror plinth; eight points float in the gap without closing the ring. The centre must remain visibly lower than the wreath's top arc.",
        turnaround="Front shows the full open ring and the low centre shard; side shows eight points at two depths; top shows the 5.0-stud wreath with the mirror plinth visible through it.",
        exploded="Mirror plinth, wreath arc, eight floating points, central still shard, ring collar, core, sparkle emitter and HP billboard. Floating points are decorative and have no collision.",
        collision="plinth and central shard collide; the wreath and eight points do not",
        lod="full wreath under 90 studs; central shard, plinth and upper arc at distance",
        pivot="ground contact at the mirror plinth centre",
    ),
    "petra": dict(
        width=3.2, height=3.6, depth=2.4, parts=10,
        features=["helmet ridge", "two cheek shards", "chin spar", "garnet plinth"],
        proportions="helmet ridge 38%, cheek shards 26%, chin spar 18%, plinth 12%, glow 6%",
        glow="one garnet PointLight, 11 studs, brightness 0.8; 5-rate sparkle",
        hero="Three-quarter front-right of the Petra seam. A broad helmet ridge sits over two cheek shards and a short chin spar, all on a garnet plinth. The face-like negative space is the read; the ridge is wider than it is tall.",
        turnaround="Front shows the ridge, two cheeks and chin gap; side shows the 2.4-stud helmet depth; top shows a rounded ridge inside a 3.2 x 2.4-stud base.",
        exploded="Garnet plinth, helmet ridge, left cheek, right cheek, chin spar, brow collar, core, sparkle emitter and HP billboard. The chin gap stays open.",
        collision="plinth and helmet ridge collide; cheek shards and chin spar do not",
        lod="full helm under 80 studs; ridge, chin and plinth at distance",
        pivot="ground contact below the chin spar",
    ),
    "juno": dict(
        width=2.2, height=4.4, depth=1.8, parts=8,
        features=["single jade chisel", "green flank shard", "cut stone base", "chisel core"],
        proportions="chisel blade 58%, flank shard 20%, cut base 17%, glow 5%",
        glow="one jade PointLight, 10 studs, brightness 0.9; 4-rate sparkle",
        hero="Three-quarter front-right of the Juno seam. One narrow jade chisel leans forward from a cut-stone base, with a single green flank shard on its left. The flat chisel edge, not a point, is the top read.",
        turnaround="Front shows the flat chisel edge and thin profile; side shows the 12-degree working lean; top shows a 2.2 x 1.8-stud base with the flank shard outside the blade but inside the footprint.",
        exploded="Cut base, jade chisel, flank shard, chisel collar, cutting edge, core, sparkle emitter and HP billboard. The edge is a bevel, not a second mesh.",
        collision="cut base and chisel blade collide; the flank shard does not",
        lod="full chisel under 80 studs; blade and base at distance",
        pivot="ground contact below the cut base",
    ),
    "auric": dict(
        width=2.4, height=6.0, depth=2.4, parts=11,
        features=["tall sun shaft", "six radiant fins", "gold plinth", "sun core"],
        proportions="sun shaft 58%, radiant fins 24%, plinth 12%, glow 6%",
        glow="one gold PointLight, 19 studs, brightness 1.4; radiant 8-rate sparkle",
        hero="Three-quarter front-right of the Auric seam. The tallest cluster in the Atlas is one narrow gold sun shaft with six short radiant fins near its crown. The fins stop well short of the tip so the shaft keeps a clean vertical read.",
        turnaround="Front shows the shaft and three fins per side; side shows the 2.4-stud depth and the crown fins; top shows six fins around a 2.4-stud plinth, none beyond the 3.6-stud fin span.",
        exploded="Gold plinth, sun shaft, six radiant fins, crown collar, sun core, sparkle emitter and HP billboard. The fins are surface plates, not floating parts.",
        collision="plinth and sun shaft collide; the six fins are non-colliding",
        lod="full shaft under 110 studs; shaft, crown fins and plinth at distance",
        pivot="ground contact below the sun shaft",
    ),
    "aster": dict(
        width=3.6, height=5.0, depth=3.6, parts=12,
        features=["split prism core", "four spectral blades", "floating prism ring", "relic base"],
        proportions="prism core 38%, spectral blades 30%, floating ring 18%, relic base 8%, glow 6%",
        glow="four colour points inside the prism, 14 studs total, brightness 1.3",
        hero="Three-quarter front-right of the Aster seam. A split prism core holds four spectral blades at different angles while a thin ring floats around its waist. The split seam and ring are the read; it must not resolve into one solid crystal.",
        turnaround="Front shows the split and four blade tips; side shows the ring passing behind the core; top shows a four-blade pinwheel inside a 3.6-stud base, with the ring at 4.2 studs.",
        exploded="Relic base, split prism core, four spectral blades, floating prism ring, core seams, sparkle emitter and HP billboard. The ring floats 0.5 studs off the core and has no collision.",
        collision="relic base and prism core collide; blades and floating ring do not",
        lod="full prism under 100 studs; core, ring and base at distance",
        pivot="ground contact below the relic base",
    ),
    "reef_pearl": dict(
        width=3.0, height=3.0, depth=3.0, parts=9,
        features=["pearl orb", "open shell cradle", "three nacre fins", "limestone base"],
        proportions="pearl orb 42%, shell cradle 30%, nacre fins 18%, base 6%, glow 4%",
        glow="one warm white PointLight, 12 studs, brightness 0.8; pearl 4-rate sparkle",
        hero="Three-quarter front-right of the Sunlit Reef Pearl seam. A round pearl sits in an open shell cradle with three nacre fins, all on a low limestone base. It is the only orb-first gem in the roster and must not gain a tall central spike.",
        turnaround="Front shows the pearl above the shell lip; side shows the three nacre fins at different heights; top shows a 3.0-stud shell with the pearl centred and all fins inside the rim.",
        exploded="Limestone base, pearl orb, open shell cradle, three nacre fins, shell hinge, core, sparkle emitter and HP billboard.",
        collision="limestone base and pearl orb collide; shell fins do not",
        lod="full pearl cradle under 80 studs; pearl and base at distance",
        pivot="ground contact below the shell centre",
    ),
    "kelp_amber": dict(
        width=3.8, height=5.0, depth=2.2, parts=10,
        features=["twisted amber ribbon", "two kelp tassels", "driftwood base", "amber core"],
        proportions="amber ribbon 52%, kelp tassels 22%, driftwood base 20%, glow 6%",
        glow="one amber PointLight, 13 studs, brightness 1.0; 6-rate sparkle",
        hero="Three-quarter front-right of the Kelp Amber seam. One amber ribbon twists upward in a loose S, with two dark kelp tassels hanging from a driftwood base. The ribbon's open curve is the read at 50 studs.",
        turnaround="Front shows the full S curve and both tassels; side shows the 2.2-stud ribbon depth; top shows a narrow 3.8 x 2.2-stud driftwood base with the ribbon centred.",
        exploded="Driftwood base, amber ribbon, two kelp tassels, ribbon collar, amber core, sparkle emitter and HP billboard. Tassels are soft decoration and do not collide.",
        collision="driftwood base and amber ribbon collide; the two tassels do not",
        lod="full ribbon under 90 studs; ribbon, base and one tassel at distance",
        pivot="ground contact below the driftwood base",
    ),
    "twilight_aquamarine": dict(
        width=4.6, height=4.0, depth=2.2, parts=9,
        features=["tall dorsal fin", "two swept side fins", "cliff ledge base", "indigo core"],
        proportions="dorsal fin 48%, side fins 28%, ledge base 18%, glow 6%",
        glow="one indigo PointLight, 14 studs, brightness 1.0; fin sparkle rate 5",
        hero="Three-quarter front-right of the Twilight Aquamarine seam. A tall blue dorsal fin rises from a cliff ledge with two swept side fins trailing behind. The whole cluster leans like a fish turning; the fin edge, not a crystal point, draws the eye.",
        turnaround="Front shows the dorsal fin and both swept tips; side shows the 2.2-stud depth and the fins' backward rake; top shows a 4.6-stud span above a narrow 3.0-stud ledge.",
        exploded="Cliff ledge base, dorsal fin, two swept side fins, fin roots, indigo core, sparkle emitter and HP billboard. The side fins are surface wings with no collision.",
        collision="ledge and dorsal fin collide; the two side fins do not",
        lod="full fin cluster under 90 studs; dorsal fin, ledge and one side fin at distance",
        pivot="ground contact below the dorsal fin root",
    ),
    "ruin_garnet": dict(
        width=4.8, height=4.4, depth=2.6, parts=13,
        features=["broken arch", "keystone garnet", "four rubble teeth", "fallen lintel base"],
        proportions="arch legs 38%, keystone 22%, rubble teeth 22%, lintel base 12%, glow 6%",
        glow="one garnet PointLight, 12 studs, brightness 0.9; 4-rate sparkle",
        hero="Three-quarter front-right of the Ruin Garnet seam. Two red arch legs hold a broken lintel and a keystone garnet, with four rubble teeth at the fallen base. The open arch is the silhouette; the keystone is the brightest point.",
        turnaround="Front shows the full arch opening and four teeth; side shows the 2.6-stud fallen lintel depth; top shows the keystone centred over a 4.8 x 2.6-stud footprint.",
        exploded="Fallen lintel base, two arch legs, broken lintel, keystone garnet, four rubble teeth, core, sparkle emitter and HP billboard. The arch opening is never blocked.",
        collision="lintel base and two arch legs collide; keystone and rubble teeth do not",
        lod="full arch under 90 studs; arch legs, keystone and base at distance",
        pivot="ground contact at the fallen lintel centre",
    ),
    "trench_sapphire": dict(
        width=1.8, height=6.2, depth=1.8, parts=8,
        features=["black-water spear", "two barb shards", "narrow plinth", "sapphire core"],
        proportions="spear shaft 64%, barbs 18%, plinth 12%, glow 6%",
        glow="one deep blue PointLight, 11 studs, brightness 1.2; 3-rate sparkle",
        hero="Three-quarter front-right of the Trench Sapphire seam. A single narrow blue spear climbs from a small plinth, with two barbs near the lower third. It is the thinnest and tallest marine cluster; the barbs keep it from reading as a plain needle.",
        turnaround="Front shows the spear and both barbs; side shows the 1.8-stud square profile; top shows a 1.8-stud plinth with the spear tip centred and both barbs inside the 3.2-stud lower span.",
        exploded="Narrow plinth, sapphire spear, two barb shards, barb collar, spear core, sparkle emitter and HP billboard. The tip is a single bevel, not a second point.",
        collision="narrow plinth and sapphire spear collide; the two barbs do not",
        lod="full spear under 100 studs; spear and plinth at distance",
        pivot="ground contact below the narrow plinth",
    ),
    "abyssal_opal": dict(
        width=5.2, height=4.6, depth=2.4, parts=14,
        features=["seven opal fan blades", "vent-mouth base", "opal membrane", "abyssal core"],
        proportions="fan blades 46%, vent base 26%, membrane 18%, glow 10%",
        glow="one opal PointLight, 16 studs, brightness 1.2; seven 9-rate sparkles",
        hero="Three-quarter front-right of the Abyssal Opal seam. Seven opal blades open from a dark vent mouth like a deep-sea fan, joined by a thin pearly membrane. The fan is wider than tall and must keep its vent mouth visible below.",
        turnaround="Front shows all seven blades at graded heights; side shows the 2.4-stud membrane bow; top shows a 104-degree fan over a 5.2-stud vent mouth, with every tip inside the 6.0-stud span.",
        exploded="Vent-mouth base, seven opal fan blades, membrane, hinge collar, abyssal core, sparkle emitters and HP billboard. The membrane is non-colliding and the vent stays open.",
        collision="vent base and centre blade collide; the six outer blades and membrane do not",
        lod="full fan under 110 studs; centre blade, vent base and membrane at distance",
        pivot="ground contact at the vent-mouth centre",
    ),
    "ignis_ruby": dict(
        width=3.4, height=6.0, depth=3.4, parts=12,
        features=["caldera flame", "three lava tongues", "basalt throat", "ruby crown"],
        proportions="caldera flame 46%, lava tongues 24%, basalt throat 18%, crown 6%, glow 6%",
        glow="one ruby PointLight, 17 studs, brightness 1.5; lava 10-rate sparkle",
        hero="Three-quarter front-right of the Ignis Ruby seam. A tall ruby flame grows from a basalt throat with three lava tongues wrapped around its lower half. The crown is one bright split tip, not a second crystal, and the forge light must catch the throat.",
        turnaround="Front shows the three tongues at different heights; side shows the 3.4-stud throat and the crown split; top shows three tongues around a 3.4-stud throat with the ruby tip centred.",
        exploded="Basalt throat, caldera flame, three lava tongues, ruby crown, throat collar, core, sparkle emitters and HP billboard. The tongues are surface ridges with no collision.",
        collision="basalt throat and caldera flame collide; the three tongues and crown do not",
        lod="full flame under 110 studs; flame, throat and crown at distance",
        pivot="ground contact at the basalt throat",
    ),
    "magma_heart_diamond": dict(
        width=4.0, height=3.8, depth=4.0, parts=15,
        features=["split geode shell", "inner diamond heart", "four shell teeth", "rock cradle"],
        proportions="geode shell 42%, diamond heart 28%, shell teeth 20%, cradle 10%",
        glow="one magma PointLight inside the heart, 18 studs, brightness 1.6; 7-rate sparkle",
        hero="Three-quarter front-right of the Magma Heart Diamond seam. A split geode shell opens around a faceted diamond heart, with four shell teeth and a rock cradle. The opening faces the trail and the heart must be visible without a top-down view.",
        turnaround="Front shows the open geode mouth and the full heart; side shows the 4.0-stud shell depth and four teeth; top shows the split shell as a rough circle around a 2.0-stud heart.",
        exploded="Rock cradle, split geode shell, four shell teeth, diamond heart, inner light, sparkle emitter and HP billboard. The shell opening is 120 degrees and never closes around the heart.",
        collision="rock cradle and geode shell collide; the diamond heart is inside the shell and non-colliding",
        lod="full geode under 100 studs; shell, heart and cradle at distance",
        pivot="ground contact at the rock cradle centre",
    ),
    "obsidian_shard": dict(
        width=2.8, height=4.8, depth=2.8, parts=10,
        features=["split black shard", "violet inner plane", "two floating fragments", "basalt foot"],
        proportions="split shard 54%, inner plane 10%, floating fragments 18%, basalt foot 12%, glow 6%",
        glow="one violet PointLight in the split, 14 studs, brightness 1.0; 5-rate sparkle",
        hero="Three-quarter front-right of the Obsidian Shard seam. A black-glass shard is split down its front face, exposing a violet inner plane; two small fragments hover just off the shoulders. The split line is the read and must not be covered by the floating pieces.",
        turnaround="Front shows the full split and both fragments; side shows the 2.8-stud shard profile and the 0.4-stud fragment gap; top shows a narrow split foot and the two fragments at different angles.",
        exploded="Basalt foot, split black shard, violet inner plane, two floating fragments, base collar, core, sparkle emitter and HP billboard. Fragments float 0.4 studs out and have no collision.",
        collision="basalt foot and split shard collide; the two floating fragments do not",
        lod="full split shard under 90 studs; shard, inner plane and foot at distance",
        pivot="ground contact below the basalt foot",
    ),
}


def gem_family(entries: list[tuple], source: str, named_runtime: str) -> None:
    for key, name, role, primary, accent in entries:
        authored = GEM_OVERRIDES[key]
        ASSETS.append(
            asset(
                id=f"gem_{key}",
                family="gem",
                name=name,
                role=role,
                source=source,
                runtime=named_runtime,
                width=authored["width"],
                height=authored["height"],
                depth=authored["depth"],
                primary=primary,
                accent=accent,
                features=authored["features"],
                parts=authored["parts"],
                tags=["collectible", "mining", "crystal"],
                hero=authored["hero"],
                turnaround=authored["turnaround"],
                exploded=authored["exploded"],
                proportions=authored["proportions"],
                glow=authored["glow"],
                motion="static cluster; local light pulse only, never a moving collision body",
                collision=authored["collision"],
                lod=authored["lod"],
                pivot=authored["pivot"],
            )
        )


# ------------------------------------------------------------------------- living gems
ATLAS_GEMS = (
    ("mica", "Mica", "steady mint shard", "Common", (122, 220, 190), (236, 255, 244)),
    ("sable", "Sable", "violet dark-reader", "Rare", (170, 128, 255), (236, 224, 255)),
    ("cinder", "Cinder", "hot orange seam-runner", "Epic", (255, 138, 92), (255, 226, 176)),
    ("halcyon", "Halcyon", "golden calm light", "Legendary", (255, 214, 110), (255, 248, 202)),
    ("lumen", "Lumen", "pale calcite lamp", "Common", (150, 236, 214), (232, 255, 248)),
    ("vesper", "Vesper", "fluorite veil", "Rare", (166, 132, 255), (224, 214, 255)),
    ("amara", "Amara", "amethyst bloom", "Epic", (210, 128, 255), (242, 218, 255)),
    ("selene", "Selene", "silver still-pool wreath", "Legendary", (226, 235, 245), (255, 255, 255)),
    ("petra", "Petra", "garnet ruin helm", "Common", (198, 92, 104), (255, 206, 200)),
    ("juno", "Juno", "jade chisel", "Rare", (96, 220, 170), (210, 255, 228)),
    ("auric", "Auric", "golden sun shaft", "Epic", (255, 205, 96), (255, 244, 184)),
    ("aster", "Aster", "prismatic relic", "Legendary", (186, 206, 255), (230, 236, 255)),
)
# Cards and muses share a rarity economy but not one layout. Rarity changes the card
# portrait composition, trim count and part count, and the muse orbit/halo assembly.
RARITY_STYLE = {
    "Common": dict(
        card_parts=5,
        card_features=["plain rarity frame", "centred bust portrait", "single level tab", "calm rank trim"],
        card_pose="a centred bust in a plain inner field, with one corner notch and one level tab",
        card_proportions="frame 20%, centred portrait 66%, level tab 9%, rank trim 5%",
        card_glow="soft local rim only; no animated aura",
        muse_parts=7,
        muse_shards=4,
        muse_features=["faceted core", "four calm orbit shards", "soft ring halo", "short trail"],
        muse_halo="a soft unbroken ring",
        muse_proportions="core 38%, four orbit shards 32%, soft halo 20%, trail 10%",
        muse_glow="one low local core light; soft ring halo, cosmetic only",
        muse_motion="local 1.1-stud orbit with a 0.10-stud bob; pauses at rank thresholds",
    ),
    "Rare": dict(
        card_parts=6,
        card_features=["split rarity frame", "split portrait panel", "twin level tabs", "double rank trim"],
        card_pose="a split portrait with the gem half turned away, two small level tabs and double trim",
        card_proportions="frame 19%, split portrait 67%, twin tabs 8%, rank trim 6%",
        card_glow="two local rim accents at the split; no world light",
        muse_parts=8,
        muse_shards=5,
        muse_features=["faceted core", "five orbit shards", "twin ring halo", "split trail"],
        muse_halo="two offset rings",
        muse_proportions="core 34%, five orbit shards 36%, twin halo 20%, trail 10%",
        muse_glow="one core light and two thin halo rings; cosmetic only",
        muse_motion="local 1.2-stud orbit with a 0.12-stud bob; the two rings counter-rotate",
    ),
    "Epic": dict(
        card_parts=7,
        card_features=["winged rarity frame", "diagonal portrait", "level wing", "three-star rank trim"],
        card_pose="a diagonal three-quarter portrait that breaks the frame at two corners, with a level wing and three rank stars",
        card_proportions="frame 18%, diagonal portrait 66%, level wing 10%, rank stars 6%",
        card_glow="local portrait bloom and two edge glints; no world light",
        muse_parts=9,
        muse_shards=6,
        muse_features=["faceted core", "six orbit shards", "crown halo", "flickering trail"],
        muse_halo="a six-point crown halo",
        muse_proportions="core 32%, six orbit shards 38%, crown halo 20%, trail 10%",
        muse_glow="one strong core light and six crown tips; cosmetic only",
        muse_motion="local 1.35-stud orbit with a 0.16-stud bob; crown tips pulse in sequence",
    ),
    "Legendary": dict(
        card_parts=8,
        card_features=["four-corner filigree frame", "layered portrait", "crown level plaque", "four-star rank trim", "aura ring"],
        card_pose="a layered portrait behind a thin aura ring, with four corner filigree and a crown level plaque",
        card_proportions="filigree 17%, layered portrait 64%, crown plaque 12%, aura and stars 7%",
        card_glow="local aura ring and four corner glints; no world light",
        muse_parts=11,
        muse_shards=8,
        muse_features=["faceted core", "eight orbit shards", "full wreath halo", "long ribbon trail"],
        muse_halo="a full eight-segment wreath",
        muse_proportions="core 28%, eight orbit shards 40%, wreath halo 22%, ribbon trail 10%",
        muse_glow="one strong core light and a complete wreath ring; cosmetic only",
        muse_motion="local 1.5-stud orbit with a 0.18-stud bob; the wreath opens as the spirit turns",
    ),
}

for key, name, role, rarity, primary, accent in ATLAS_GEMS:
    gem_family([(key, name, f"{rarity} {role}", primary, accent)], "Mining ROSTERS", "Boot.make_deposit")
    style = RARITY_STYLE[rarity]
    ASSETS.append(
        asset(
            id=f"card_{key}",
            family="card",
            name=f"{name} Inspect Card",
            role=f"{rarity} living-gem card",
            source="Cards",
            runtime="CardDeck.luau",
            width=2.8,
            height=4.2,
            depth=0.28,
            primary=primary,
            accent=accent,
            meshable=False,
            parts=style["card_parts"],
            features=style["card_features"],
            tags=["card", "ui", "collectible", rarity.lower()],
            hero=(
                f"Front-on {name} inspect card, tilted 12 degrees in the local ViewportFrame. "
                f"The {rarity} layout uses {style['card_pose']}. The portrait is the first read; "
                f"the level surface and rank trim stay legible at 320px card width. This is UI "
                f"art, not a world mesh."
            ),
            turnaround="Card front, 12-degree orbit and back. The rarity trim stays inside the local frame in every view.",
            exploded="Frame, portrait layers, inner glow, type band, level surface, rank trim, aura and leader badge.",
            proportions=style["card_proportions"],
            glow=style["card_glow"],
            motion="local 12-degree orbit while inspected; no world motion",
            collision="none; UI only",
            lod="one card at all sizes; responsive reflow owns layout",
            pivot="card centre",
        )
    )
    ASSETS.append(
        asset(
            id=f"muse_{key}",
            family="muse",
            name=f"{name} Muse Spirit",
            role=f"{rarity} gem-spirit companion",
            source="Muses",
            runtime="MuseCompanion.luau",
            width=3.0 + style["muse_shards"] * 0.05,
            height=3.4 + style["muse_shards"] * 0.03,
            depth=3.0 + style["muse_shards"] * 0.05,
            primary=primary,
            accent=accent,
            parts=style["muse_parts"],
            features=style["muse_features"],
            tags=["muse", "companion", "cosmetic", rarity.lower()],
            hero=(
                f"Three-quarter local view of the {name} Muse spirit. A small faceted core "
                f"floats inside {style['muse_shards']} orbit shards; {style['muse_halo']} is a "
                f"separate additive assembly. The {rarity} spirit must never look like a "
                f"mining vein or a reward object."
            ),
            turnaround=f"Core, {style['muse_shards']} shards, {style['muse_halo']} and trail from front, side and top; no shard touches the player.",
            exploded=f"Core, shard 1-{style['muse_shards']}, {style['muse_halo']}, inner sparkle and local trail.",
            proportions=style["muse_proportions"],
            glow=style["muse_glow"],
            motion=style["muse_motion"],
            collision="none; local-only companion",
            lod="full spirit under 45 studs; core plus halo beyond",
            pivot="core centre",
        )
    )

MARINE_GEMS = (
    ("reef_pearl", "Sunlit Reef Pearl", "warm limestone pearl", (255, 229, 190), (255, 250, 226)),
    ("kelp_amber", "Kelp Amber", "ribbon-forest amber", (243, 186, 94), (255, 228, 154)),
    ("twilight_aquamarine", "Twilight Aquamarine", "indigo cliff crystal", (108, 207, 255), (218, 248, 255)),
    ("ruin_garnet", "Ruin Garnet", "drowned archive garnet", (225, 92, 104), (255, 198, 196)),
    ("trench_sapphire", "Trench Sapphire", "black-water sapphire", (58, 120, 255), (194, 220, 255)),
    ("abyssal_opal", "Abyssal Opal", "vent-cathedral opal", (255, 154, 218), (255, 226, 244)),
)
gem_family(MARINE_GEMS, "Abyss ZONES", "AbyssWorld.build_seam")

IGNIS_GEMS = (
    ("ignis_ruby", "Ignis Ruby", "caldera ruby", (255, 116, 58), (255, 224, 160)),
    ("magma_heart_diamond", "Magma Heart Diamond", "magma heart diamond", (255, 92, 64), (255, 214, 170)),
    ("obsidian_shard", "Obsidian Shard", "black-glass shard", (100, 82, 140), (192, 168, 255)),
)
gem_family(IGNIS_GEMS, "Abyss.ignis_veins", "AbyssWorld.build_seam")

# ------------------------------------------------------------------------- creatures
WILDLIFE = (
    ("meadow_hopper", "Meadow Hopper", "Gateway Meadow", "walker", (224, 205, 166), (255, 244, 214), 1.7, "four-leg"),
    ("pine_stag", "Pine Stag", "Whispering Pines", "walker", (113, 79, 57), (198, 158, 106), 3.1, "antler"),
    ("lake_glimmer", "Lake Glimmerfish", "Sunken Lake", "swimmer", (110, 232, 224), (210, 255, 244), 1.0, "fin"),
    ("reef_ray", "Reef Ray", "Glasswater Deeps", "swimmer", (164, 126, 244), (244, 214, 255), 2.4, "wing-fin"),
    ("sky_ray", "Sky Ray", "Skyreach", "flyer", (246, 205, 108), (255, 242, 188), 3.8, "wing"),
    ("emberling", "Emberling", "Ashen Reach", "walker", (236, 110, 65), (255, 210, 122), 1.5, "ember-core"),
)
for key, name, biome, kind, primary, accent, size, feature in WILDLIFE:
    ASSETS.append(
        asset(
            id=f"creature_{key}",
            family="creature",
            name=name,
            role=f"{biome} {kind}",
            source="Wildlife",
            runtime="Wildlife.luau",
            width=size * 1.4,
            height=size * 1.0,
            depth=size * 1.8,
            primary=primary,
            accent=accent,
            features=[kind, feature, "accent silhouette", "species cue"],
            tags=["wildlife", "ambient", biome],
            parts=9 if kind == "walker" else 7,
            hero=(
                f"Three-quarter side view of the {name} on its authored orbit. The {kind} "
                f"body and the {feature} are the read at 50 studs; the accent stays brighter "
                f"than the body without becoming a reward beacon."
            ),
            turnaround=f"Front, side and top of the {name}; the {feature} stays inside the {size:.1f}-scale silhouette.",
            exploded=f"Body, head, eyes, {feature}, contact limbs or fins, tail and cue node.",
            proportions="body 46%, head 16%, limbs or fins 24%, accent detail 14%",
            glow="accent Neon on the species detail only; no reward emitter",
            motion="server-owned deterministic orbit with local bob or flap",
            collision="none; cosmetic fauna",
            lod="full body under 80 studs; body plus accent beyond",
            pivot="body centre",
        )
    )

MYTHICALS = (
    ("aurora", "Aurora, the Frost Stag", "Frost Ridge", "stag", (88, 164, 224), (174, 244, 255), 9.0),
    ("tidecrown", "The Tidecrown", "Glasswater Deeps", "serpent", (38, 138, 174), (116, 255, 238), 23.0),
    ("aetherwing", "The Aetherwing", "Skyreach", "skywhale", (224, 186, 118), (255, 244, 198), 22.0),
)
for key, name, biome, kind, primary, accent, size in MYTHICALS:
    ASSETS.append(
        asset(
            id=f"mythical_{key}",
            family="creature",
            name=name,
            role=f"{biome} mythical {kind}",
            source="Mythicals",
            runtime="LivingWorld.luau",
            width=size * (2.8 if kind == "stag" else 1.6),
            height=size * (0.35 if kind == "serpent" else 0.55),
            depth=size,
            primary=primary,
            accent=accent,
            features=[kind, "mythical crown", "trail", "sighting aura"],
            tags=["mythical", "rare", biome],
            parts=25 if kind == "stag" else 30 if kind == "serpent" else 21,
            hero=(
                f"Wide three-quarter sighting of {name}. The {kind} silhouette is readable "
                f"against its biome at the authored sight radius; the crown and trail are "
                f"the second read. This is a rare world creature, not a reward node."
            ),
            turnaround=f"Front, side and top of the {name}; the crown, wing/fin span and tail stay inside the authored orbit.",
            exploded="Body, head, crown, eyes, limbs or nine segments, tail, trail and sight marker.",
            proportions="body 44%, head/crown 20%, limbs or segments 26%, trail and aura 10%",
            glow="accent Neon crown and trail; 20-stud local light",
            motion="deterministic orbit, bob and bank as authored in Mythicals",
            collision="none; rare cosmetic creature",
            lod="full silhouette under 120 studs; body and crown beyond",
            pivot="body centre",
        )
    )

ASSETS.append(
    asset(
        id="boss_abyssal_warden",
        family="boss",
        name="Abyssal Warden",
        role="Molten Abyssal Core dormant boss landmark",
        source="CinderCore",
        runtime="CinderCore.build_warden",
        width=24,
        height=34,
        depth=10,
        primary=(48, 44, 48),
        accent=(255, 88, 46),
        features=["broad torso", "magma chest crystal", "two eyes", "hanging arms", "arena ground"],
        tags=["boss", "cinder", "landmark"],
        parts=9,
        hero=(
            "Three-quarter front-left from the arena approach. A broad basalt torso, a magma "
            "chest crystal and two bright eyes dominate; the head juts one stud forward so "
            "the eyes catch the chest light."
        ),
        turnaround="Front 24 x 34, side 10 x 34, top 24 x 10; shoulders wider than hips.",
        exploded="Torso, chest crystal, head, eye left/right, arm left/right, leg left/right, chest light.",
        proportions="torso 48%, head 16%, arms 22%, legs 12%, chest/eyes 2%",
        glow="chest PointLight range 22, brightness 1.6; both eyes Neon",
        motion="none until the server entrance; all nine parts anchored",
        collision="anchored landmark; no client damage path",
        lod="full statue under 120 studs; torso and eyes beyond",
        pivot="arena ground contact",
    )
)

# ------------------------------------------------------------------------- characters
CREW = (
    ("mica_miner", "Mica", "SEAM RUNNER", (27, 55, 57), (122, 220, 190), "mint visor and pick"),
    ("bram_foreman", "Bram", "SHIFT FOREMAN", (112, 83, 55), (255, 190, 92), "amber lantern and gate coat"),
    ("nell_prospector", "Nell", "PROSPECTOR", (47, 85, 91), (116, 244, 224), "cyan market coat and pick"),
)
WAYFARERS = (
    ("orin", "Orin", "Cartographer of the Cairn", "Gateway Meadow", (64, 82, 74), (255, 214, 110), "hooded cartographer and staff"),
    ("nia", "Nia", "Tidekeeper of Glasswater", "Glasswater Deeps", (28, 66, 76), (100, 238, 218), "tidekeeper cloak and lantern"),
    ("vael", "Vael", "Skykeeper of the High Ledger", "Skyreach", (54, 54, 76), (246, 205, 108), "skykeeper coat and ledger"),
)
ABYSS_NPCS = (
    ("marlow", "Marlow the Sounder", "Dive master", "harbor", (210, 126, 52), (255, 214, 130), "brass dive helmet, sonar pack"),
    ("ione", "Ione the Kelpwarden", "Kelp scout", "kelp", (36, 82, 66), (154, 224, 160), "long green coat, hooked pole"),
    ("tethys", "Tethys the Domekeeper", "Dome keeper", "dome", (198, 212, 220), (116, 238, 224), "white/cyan pressure suit"),
    ("orra", "Orra the Archivist", "Marine archivist", "research", (58, 70, 82), (126, 190, 255), "slate coat and archive console"),
    ("vale", "Vale the Bell Diver", "Ruin guide", "ruins", (34, 42, 58), (112, 144, 255), "patched suit and bell helmet"),
    ("nix", "Nix the Trench Scout", "Trench scout", "trench", (20, 28, 38), (88, 128, 255), "slim black drysuit and blue visor"),
    ("ignis", "Ignis the Forgekeeper", "Forge master", "forge", (54, 40, 34), (255, 132, 72), "basalt apron and ember mask"),
    ("cato", "Cato the Ash Guide", "Ash guide", "volcano", (44, 40, 38), (255, 174, 92), "black sand cloak and obsidian staff"),
)
for key, name, role, coat, accent, detail in CREW:
    ASSETS.append(
        asset(
            id=f"character_{key}",
            family="character",
            name=name,
            role=role,
            source="Characters",
            runtime="Characters.luau",
            width=4.8,
            height=6.2,
            depth=2.8,
            primary=coat,
            accent=accent,
            features=["R6 body", detail, "nameplate", "idle animation"],
            tags=["crew", "quarry", "npc"],
            parts=18,
            hero=(
                f"Three-quarter front of {name}, the quarry {role.lower()}. The {detail} is "
                f"the silhouette at 28 studs; the face and accent stay readable without a "
                f"texture and the held prop never blocks the interaction prompt."
            ),
            turnaround="Front, side and top of the R6 rig; the coat and prop remain inside a 5.2-stud shoulder box.",
            exploded="Root, torso, head, arms, legs, accent prop, nameplate and idle animation node.",
            proportions="torso 34%, head 16%, limbs 25%, coat and props 25%",
            glow="one accent prop light only; nameplate is local UI",
            motion="server patrol or idle with default R6 animation",
            collision="non-collidable character parts; anchored root",
            lod="full body under 75 studs; torso and accent beyond",
            pivot="ground contact between the feet",
        )
    )
for key, name, role, biome, coat, accent, detail in WAYFARERS:
    ASSETS.append(
        asset(
            id=f"wayfarer_{key}",
            family="character",
            name=name,
            role=role,
            source="Wayfarers",
            runtime="LivingWorld.luau",
            width=5.8,
            height=8.6,
            depth=5.8,
            primary=coat,
            accent=accent,
            features=["hooded robe", detail, "halo", "staff orb", "dialogue prompt"],
            tags=["wayfarer", "quest", biome],
            parts=23,
            hero=(
                f"Three-quarter front of {name}, {role}. A hooded 8.6-stud silhouette with "
                f"a {detail}, a staff orb and a small halo; the face and accent are readable "
                f"at 100 studs and the base never traps the player."
            ),
            turnaround="Front 5.8, side 5.8, top 5.8; the staff and satchel stay outside the robe but inside the base footprint.",
            exploded="Base, robe, torso, sash, collar, head, hood, eyes, arms, hands, rune, satchel, staff, orb, halo and prompt.",
            proportions="robe 43%, torso 28%, head/hood 22%, staff 7%",
            glow="staff PointLight 16 studs at 1.6; eyes and rune Neon",
            motion="idle bob and sway; server-owned dialogue state",
            collision="non-collidable character; anchored root",
            lod="full body under 75 studs; hood and staff orb beyond",
            pivot="base ground contact",
        )
    )
for key, name, role, region, coat, accent, detail in ABYSS_NPCS:
    ASSETS.append(
        asset(
            id=f"abyss_npc_{key}",
            family="character",
            name=name,
            role=role,
            source="Abyss NPCS",
            runtime="RegionNPCs.luau",
            width=4.6,
            height=7.0,
            depth=3.0,
            primary=coat,
            accent=accent,
            features=[detail, "head look-at", "speech bubble", "comms cue"],
            tags=["abyss", "npc", region],
            parts=12,
            hero=(
                f"Three-quarter front of {name}, {role}. The {detail} is the archetype read; "
                f"the head and chest accent carry the look-at animation. The model stands on "
                f"the authored shelf and is never a floating block."
            ),
            turnaround="Front, side and top of the pressure rig; the helmet and prop stay inside a 5.4-stud silhouette.",
            exploded="Root, torso, head, helmet, arms, legs, prop, role light, speech bubble and comms cue.",
            proportions="torso 34%, head 16%, limbs 25%, suit and props 25%",
            glow="accent role light and sonar cue; no reward light",
            motion="server idle, head look-at, leg motion and small patrol",
            collision="non-collidable NPC parts; anchored root and shelf",
            lod="full body under 70 studs; helmet and accent beyond",
            pivot="shelf ground contact",
        )
    )

# ------------------------------------------------------------------------- machines
VEHICLES = (
    ("buggy", "Dune Buggy", "Surface scout", (255, 190, 92), 8.2, 4.4, 12.0, ["four sprung wheels", "roll cage", "cargo rack"]),
    ("skiff", "Glass Skiff", "Cavern transport", (96, 238, 224), 8.2, 2.2, 12.0, ["four thrusters", "low hull", "glass canopy"]),
    ("rig", "Core Rig", "Heavy breaker", (255, 112, 78), 8.2, 7.2, 12.0, ["six wheels", "drill mast", "counterweight"]),
    ("sub", "Glasswing Sub", "Reef runner", (116, 244, 224), 8.2, 3.6, 12.0, ["glass canopy", "side fins", "depth hold"]),
    ("ferry", "Tideferry", "Island crossing", (92, 220, 255), 8.4, 11.0, 15.8, ["pontoon hull", "four seats", "sail rig"]),
    ("bathysphere", "Abyssal Bathysphere", "Deep pressure sphere", (218, 188, 118), 7.0, 5.0, 7.0, ["brass sphere", "search lamp", "depth hold"]),
    ("sky", "Sky Manta", "Sky ferry", (255, 214, 120), 18.0, 3.2, 12.0, ["wide wings", "dorsal fin", "altitude hold"]),
)
for key, name, role, accent, width, height, depth, features in VEHICLES:
    ASSETS.append(
        asset(
            id=f"vehicle_{key}",
            family="machine",
            name=name,
            role=role,
            source="Vehicles",
            runtime="VehicleBay.luau",
            width=width,
            height=height,
            depth=depth,
            primary=(44, 56, 66),
            accent=accent,
            features=features,
            tags=["vehicle", "garage", role.lower()],
            parts=12,
            hero=(
                f"Three-quarter front-left of the {name}. A low, wide {role.lower()} body "
                f"with the {features[0]} visible under the chassis and the {features[-1]} "
                f"holding the silhouette. The accent bar catches the garage beacon and the "
                f"driver seat is always visible above the body line."
            ),
            turnaround=f"Front {width:.1f} wide, side {depth:.1f} long, top {width:.1f} x {depth:.1f}; every wheel or thruster touches the authored contact plane.",
            exploded="Chassis, accent bar, cage or canopy, cargo/seat modules, wheels or thrusters, tail light and engine cue.",
            proportions="chassis 52%, wheels or thrusters 24%, cage/cargo 18%, seats/trim 6%",
            glow="one accent bar and one tail light; no reward light",
            motion="server physics; wheel or thruster assemblies obey the authored limits",
            collision="chassis collides; decoration welded and non-colliding",
            lod="full machine under 80 studs; chassis, seat and wheels beyond",
            pivot="chassis centre",
        )
    )

# ------------------------------------------------------------------------- tools
UTILITY_TOOLS = (
    ("drill", "Seismic Drill", "Drill", (255, 174, 92), (110, 118, 126), ["boring bit", "heat vents", "body grip"]),
    ("scanner", "Resonance Scanner", "Scanner", (116, 238, 224), (58, 72, 82), ["dish", "resonance ring", "screen"]),
    ("charge", "Blasting Charge", "Charge", (255, 102, 72), (44, 42, 38), ["fuse", "charge drum", "warning band"]),
    ("grapple", "Spelunker's Grapple", "Grapple", (255, 206, 112), (62, 72, 80), ["hook", "spool", "latch"]),
    ("lantern", "Candela Lantern", "Lantern", (255, 214, 150), (92, 70, 48), ["glass mantle", "brass cage", "warm light"]),
    ("flare", "Flare Launcher", "Flare", (255, 136, 84), (48, 54, 58), ["barrel", "flare capsule", "sight"]),
)
for key, name, kind, accent, primary, features in UTILITY_TOOLS:
    ASSETS.append(
        asset(
            id=f"tool_{key}",
            family="tool",
            name=name,
            role=f"{kind} utility tool",
            source="ToolCatalog",
            runtime="ToolFactory.luau",
            width=1.6,
            height=3.2,
            depth=0.8,
            primary=primary,
            accent=accent,
            features=features,
            tags=["tool", kind.lower(), "utility"],
            parts=9,
            hero=(
                f"Three-quarter front-right of the {name}. The {features[0]} is the read, "
                f"the grip stays clear of the character's hand and the {features[-1]} carries "
                f"the accent. It is a tool silhouette, not a second pickaxe."
            ),
            turnaround="Front, side and top of the tool; the working end stays inside the 3.2-stud length and 1.6-stud width.",
            exploded="Grip, body, working head or dish, accent core, latch and effect node.",
            proportions="handle 58%, working head 32%, collar/core 8%, wrap 2%",
            glow="accent core or scanner ring only; server owns range and cooldown",
            motion="local grip and swing; no moving collision part",
            collision="none; Tool handle is non-colliding",
            lod="one tool silhouette at all distances",
            pivot="grip centre",
        )
    )

PICKAXES = (
    ("starter", "Starter Forged Pickaxe", "starter crescent", (140, 150, 158), (242, 179, 92)),
    ("steel", "Hardened Steel Pickaxe", "industrial narrow head", (170, 184, 198), (141, 231, 255)),
    ("titanium", "Titanium Pickaxe", "swept precision head", (200, 216, 228), (80, 226, 245)),
    ("obsidian", "Obsidian Pickaxe", "ceremonial broad head", (59, 46, 87), (183, 140, 255)),
    ("void", "Void-Forged Pickaxe", "split floating core", (19, 26, 42), (168, 255, 249)),
)
for key, name, role, primary, accent in PICKAXES:
    ASSETS.append(
        asset(
            id=f"pickaxe_{key}",
            family="tool",
            name=name,
            role=f"Pickaxe tier — {role}",
            source="ToolCatalog PICKAXE_TIERS",
            runtime="Pickaxe.luau",
            width=2.1,
            height=3.9,
            depth=0.95,
            primary=primary,
            accent=accent,
            features=["handle", role, "collar core", "counterweight"],
            tags=["pickaxe", "tool", "tier"],
            parts=9,
            hero=(
                f"Three-quarter front-right of the {name}. The {role} is readable from the "
                f"first-person and third-person grip; the core sits above the fist and the "
                f"blade face points +Z. The Hero silhouette is absolute."
            ),
            turnaround="Orthographic front, side and top inside 2.10 x 3.90 x 0.95 studs.",
            exploded="Handle, grip bands, collar, blade, counterweight, core and VFX socket.",
            proportions="handle 58%, head 32%, collar/core 8%, wrap 2%",
            glow="core PointLight 4 + level x 0.35; one sparkle emitter",
            motion="client swing and trail; server owns damage and cooldown",
            collision="none; Tool handle non-colliding",
            lod="one mesh at all distances; fallback only on load failure",
            pivot="grip centre",
        )
    )

# ------------------------------------------------------------------------- places
ISLANDS = (
    ("meadow", "Gateway Meadow", (124, 212, 128), 860, "gate, cairn, camp, flowers"),
    ("pines", "Whispering Pines", (92, 214, 164), 860, "shrine, pines, rocks"),
    ("lake", "Sunken Lake", (108, 224, 244), 860, "lake, dock, islet"),
    ("canyon", "Redstone Canyon", (255, 154, 96), 860, "mesas, arch, posts"),
    ("frost", "Frost Ridge", (218, 231, 238), 860, "pond, obelisk, ice spires"),
    ("ashen", "Ashen Reach", (255, 120, 74), 860, "pillars, fissures, crystals"),
    ("mossback", "Mossback Highlands", (118, 196, 126), 860, "colonnade, stones, pines"),
)
for key, name, accent, radius, content in ISLANDS:
    ASSETS.append(
        asset(
            id=f"island_{key}",
            family="place",
            name=name,
            role="full-size archipelago island",
            source="ArchipelagoLayout",
            runtime="Archipelago.luau",
            width=radius,
            height=40,
            depth=radius,
            primary=(100, 156, 92),
            accent=accent,
            features=["terrain shell", "landmark", content, "shore", "docks"],
            tags=["island", "biome", key],
            parts=1,
            meshable=False,
            hero=(
                f"Harbor eye-level hero of {name}: its landmark ({content}) sits on the "
                f"centre line, the 860-stud shell reads as one island and the shore never "
                f"merges with a neighbour. The Hero view is the world composition, not one mesh."
            ),
            turnaround="Four 90-degree harbor views plus a top view; the dock and landmark stay inside the 430-stud radius.",
            exploded="Terrain shell, shore ring, landmark, paths, scatter layers, dock and local atmosphere.",
            proportions="terrain 62%, landmark 20%, paths 10%, light and atmosphere 8%",
            glow="zone landmark and shore lights only; no global Lighting ownership",
            motion="static; wildlife and vehicles move on their own sheets",
            collision="terrain, cliffs and landmark floors collide; scatter does not",
            lod="composition; each prop owns its own LOD",
            pivot="island centre at water level",
        )
    )

ASSETS.append(
    asset(
        id="place_glasswater_ocean",
        family="place",
        name="Glasswater Deeps",
        role="3,980 x 3,980 open ocean",
        source="ArchipelagoLayout WATER",
        runtime="Archipelago.build_ocean / AbyssWorld.build_seabed",
        width=3980,
        height=1080,
        depth=3980,
        primary=(34, 132, 160),
        accent=(116, 244, 224),
        features=["Terrain water", "tide lanes", "reef shelf", "buoys", "deep drop"],
        tags=["ocean", "place", "water"],
        parts=1,
        meshable=False,
        hero="Harbor hero looking south: the water is one open plane to the horizon, the ferry float and buoy line frame the route, and the distant volcano is the only hard silhouette. No seam between the old shallow slab and the deep column is visible.",
        turnaround="Four harbor quadrants plus a top view; every channel is at least 120 studs wide.",
        exploded="Water volume, seabed tiers, shore foam, buoys, reef props, docks and the deep shelf stack.",
        proportions="water volume 70%, seabed 18%, reef and docks 8%, light and weather 4%",
        glow="cyan reef lights and buoys; no global Lighting ownership",
        motion="waves, current and the ferry or sub on their own sheets",
        collision="Terrain water is swimmable; docks and seabed collide",
        lod="composition; prop-level LOD is owned by the prop sheet",
        pivot="ocean centre at the authored surface",
    )
)

ASSETS.append(
    asset(
        id="place_skyreach",
        family="place",
        name="Skyreach",
        role="floating sky island at Y 330",
        source="ArchipelagoLayout SKY",
        runtime="Archipelago.luau",
        width=860,
        height=130,
        depth=860,
        primary=(118, 196, 126),
        accent=(255, 214, 120),
        features=["floating shell", "observatory", "gold high tor", "waterfall", "sky dock"],
        tags=["island", "sky", "place"],
        parts=1,
        meshable=False,
        hero="Harbor eye-level hero looking up: the Skyreach underside is a distinct floating silhouette, the observatory dome catches the gold high tor and the waterfall falls 340 studs without hitting the meadow.",
        turnaround="Four aerial quadrants plus a top view; the sky dock, high tor and waterfall stay inside the 430-stud radius.",
        exploded="Floating shell, grass cap, observatory, high tor, pool, waterfall, shards, clouds and dock.",
        proportions="floating shell 50%, grass and landmark 30%, waterfall 12%, clouds 8%",
        glow="gold high-tor light and cyan pool; no global Lighting ownership",
        motion="static island; clouds and waterfall are authored local motion",
        collision="grass and building floors collide; clouds and waterfall do not",
        lod="composition; prop-level LOD is owned by the prop sheet",
        pivot="island centre at Y 330",
    )
)

ABYSS_ZONES = (
    ("reef", "Sunlit Reef", (116, 238, 218)),
    ("kelp", "Giant Kelp Forest", (126, 214, 134)),
    ("twilight", "Twilight Cliff", (122, 138, 255)),
    ("ruins", "Sunken Ruins", (214, 154, 112)),
    ("trench", "Trench Wall", (92, 128, 255)),
    ("vent", "Hydrothermal Vent", (255, 132, 84)),
)
for key, name, accent in ABYSS_ZONES:
    ASSETS.append(
        asset(
            id=f"zone_{key}",
            family="place",
            name=name,
            role="abyssal depth band",
            source="Abyss ZONES",
            runtime="AbyssWorld.luau",
            width=460,
            height=300,
            depth=460,
            primary=(36, 42, 48),
            accent=accent,
            features=["rock shelf", "landmark", "two seams", "local fog"],
            tags=["abyss", "zone", key],
            parts=1,
            meshable=False,
            hero=(
                f"Three-quarter descent view of {name}. The landmark and two seam lights "
                f"read against the {name.lower()} shelf; the band has a floor, a ceiling of "
                f"water and a clear route from the one above. It is a place, not a prop."
            ),
            turnaround="Front, side and top of the 460 x 460 shelf; both seams sit above the shelf and inside the band.",
            exploded="Shelf, landmark marker, seam host ledges, local fog, sound bed and route markers.",
            proportions="rock shelf 55%, landmark 20%, seams 15%, fog and route 10%",
            glow="two seam colours and one landmark light",
            motion="static zone; local fog drifts and light pulses",
            collision="shelf and host rocks collide; marker and rays do not",
            lod="composition; seam and prop LOD is owned by their sheets",
            pivot="zone landmark ground contact",
        )
    )

CINDER_TIERS = (
    ("ember", "Ember Shelf", -40, (255, 174, 92)),
    ("grotto", "Glasswater Grotto", -300, (100, 238, 218)),
    ("core", "Molten Abyssal Core", -800, (255, 102, 72)),
)
for key, name, y, accent in CINDER_TIERS:
    ASSETS.append(
        asset(
            id=f"cinder_{key}",
            family="place",
            name=name,
            role=f"Cinder Descent tier at Y {y}",
            source="Deepworks",
            runtime="CinderCore.luau",
            width=144,
            height=40,
            depth=144,
            primary=(48, 42, 40),
            accent=accent,
            features=["chamber shell", "six seams", "two anchors", "lift pad"],
            tags=["cinder", "tier", "place"],
            parts=1,
            meshable=False,
            hero=f"Lift-arrival hero of {name}: six seam lights form a readable ring, two grapple anchors bracket the route and the chamber reads as one room at Y {y}.",
            turnaround="Front, side and top of the chamber; all six seams and both anchors stay inside the authored radius.",
            exploded="Shell, floor, six seams, two anchors, lift pad, landmark and local atmosphere.",
            proportions="shell 55%, seams 22%, anchors and lift 15%, light 8%",
            glow="six seam colours plus the tier landmark",
            motion="lifts are server-owned; the shell is static",
            collision="floor, walls and lift pad collide; seams and anchors own their own collision",
            lod="composition; props own their LOD",
            pivot="lift pad ground contact",
        )
    )

ABYSS_STRUCTURES = (
    ("diveboard", "Harbor Dive Board", "gear tutorial and first dive"),
    ("reeddome", "Reef Air-Dome", "oxygen refill and safe stop"),
    ("research", "Tidewreck Research Station", "marine codex and lore"),
    ("subdock", "Glasswing Sub Dock", "submersible summon"),
    ("elevator", "Ruin Elevator", "vertical ruins-to-trench transit"),
    ("ventcathedral", "Vent Cathedral", "abyssal landmark and opal seam"),
    ("forgedock", "Forge Dock", "volcano arrival and forge route"),
    ("volcanicforge", "Volcanic Forge", "Ignis terminal and forgekeeper"),
)
# Structures are landmarks, not one 52-stud box with eight signs. Each has its own
# access geometry, silhouette, dimensions, palette and interaction surface so the dive
# route can be navigated by shape alone.
STRUCTURE_OVERRIDES = {
    "diveboard": dict(
        width=28, height=16, depth=18, parts=10, primary=(48, 58, 64), accent=(255, 190, 92),
        features=["timber pier deck", "dive gantry", "warning rail", "brass bell", "depth plaque"],
        proportions="pier deck 46%, dive gantry 30%, warning rail 14%, bell and light 10%",
        hero="Harbour-side three-quarter front of the Harbor Dive Board. A low timber pier runs out over the water, a single dive gantry leans from its end and a brass bell hangs on the warning rail. The depth plaque faces the boardwalk and the gantry is the tallest read.",
        turnaround="Front shows the pier's 28-stud width and the gantry above the far end; side shows the 18-stud deck depth and the 16-stud gantry height; top shows the pier, bell post and plaque without a second deck.",
        exploded="Pile caps, pier deck, warning rail, dive gantry, bell post, brass bell, depth plaque, ladder, dock cleat and gantry light. No free-reward prompt is part of the mesh.",
        glow="one brass bell light at 8 studs and a small gantry lamp; no underwater light",
        collision="pier deck, pile caps, rail and gantry collide; bell and plaque do not",
        lod="full board under 70 studs; pier deck, gantry and bell at distance",
        pivot="ground contact at the landward pile cap",
    ),
    "reeddome": dict(
        width=46, height=30, depth=46, parts=18, primary=(198, 212, 220), accent=(116, 238, 224),
        features=["geodesic air-dome", "two airlock collars", "oxygen terminal", "reef scaffold", "roof beacon"],
        proportions="dome shell 48%, airlock collars 18%, reef scaffold 16%, terminal 10%, beacon 8%",
        hero="Three-quarter front-right of the Reef Air-Dome. A pale geodesic dome sits inside a dark reef scaffold, with two airlock collars on the approach side and one cyan roof beacon. The curved shell must read instantly as a safe air pocket, not a solid rock.",
        turnaround="Front shows the two airlock collars and the dome arc; side repeats the arc with the scaffold legs; top shows a 46-stud circular dome, two collars and one offset beacon inside the rim.",
        exploded="Scaffold legs, lower ring, dome shell, two airlock collars, oxygen terminal, roof beacon, interior light, sign and ladder. The interior is a real air space with no collision fill.",
        glow="one cyan roof beacon and a warm terminal lamp; interior light stays inside the dome",
        collision="scaffold, floor ring, dome shell and collars collide; beacon and sign do not",
        lod="full dome under 130 studs; shell, collars and beacon at distance",
        pivot="ground contact at the dome floor-ring centre",
    ),
    "research": dict(
        width=38, height=24, depth=52, parts=20, primary=(54, 66, 82), accent=(126, 190, 255),
        features=["long lab hull", "observation window", "archive console", "antenna mast", "mooring clamp"],
        proportions="lab hull 44%, observation window 16%, archive console 14%, antenna mast 14%, mooring clamp 12%",
        hero="Three-quarter front-left of the Tidewreck Research Station. A long slate lab hull rests in a mooring clamp, a wide blue observation window faces the reef and a thin antenna mast rises off the stern. The window and mast make it read as a working station, not a bunker.",
        turnaround="Front shows the 38-stud lab width and full observation window; side shows the 52-stud hull and stern mast; top shows the clamp at the bow, console hatch and antenna footprint.",
        exploded="Mooring clamp, lab hull, observation window, archive console, antenna mast, roof vent, entry hatch, rail, cable runs and station lamp.",
        glow="one cool observation-window glow and a red antenna tip; archive screen is local",
        collision="mooring clamp, lab hull and observation frame collide; antenna and rails do not",
        lod="full station under 130 studs; hull, window and mast at distance",
        pivot="ground contact at the mooring clamp",
    ),
    "subdock": dict(
        width=44, height=20, depth=30, parts=16, primary=(44, 58, 72), accent=(96, 238, 224),
        features=["twin cradle rails", "sub crane", "canopy", "fuel line", "docking light"],
        proportions="cradle rails 40%, sub crane 24%, canopy 18%, fuel line 10%, docking light 8%",
        hero="Three-quarter front-right of the Glasswing Sub Dock. Two open cradle rails run under a shallow canopy, with a compact crane at the head and a cyan docking light at the mouth. The empty water slot between the rails is the interaction read.",
        turnaround="Front shows the open centre slot and both rails; side shows the 30-stud rail run and crane arm; top shows the canopy over two parallel rails and the fuel line along the outer edge.",
        exploded="Cradle rails, base pads, sub crane, canopy, fuel line, docking light, steps, mooring clamps and control pedestal. The sub itself is a separate asset.",
        glow="one cyan docking light and a small control pedestal screen; no light inside the empty slot",
        collision="rails, base pads, canopy posts and control pedestal collide; water slot stays open",
        lod="full dock under 100 studs; rails, canopy and docking light at distance",
        pivot="ground contact at the cradle centreline",
    ),
    "elevator": dict(
        width=24, height=58, depth=24, parts=15, primary=(62, 58, 52), accent=(214, 154, 112),
        features=["stone tower", "counterweight rails", "cage platform", "two anchor arms", "signal lantern"],
        proportions="stone tower 50%, counterweight rails 18%, cage platform 14%, anchor arms 10%, lantern 8%",
        hero="Low three-quarter view of the Ruin Elevator. A narrow stone tower rises 58 studs with two exposed counterweight rails and a small cage platform at the base. The signal lantern is the only warm point; the tower must read vertically from the ruin floor.",
        turnaround="Front shows the cage opening and both rails; side shows the 24-stud square tower and the anchor arms; top shows the cage platform centred inside a 24-stud footprint with the lantern offset on the approach corner.",
        exploded="Stone tower, two counterweight rails, cage platform, cage gate, two anchor arms, signal lantern, lift call plate, roof cap and cable drum. The lift travel is a server state.",
        glow="one warm signal lantern at 10 studs; no moving light on the cage",
        collision="tower, rails and cage platform collide; lantern and anchor arms do not",
        lod="full tower under 150 studs; tower, cage and lantern at distance",
        pivot="ground contact at the tower base centre",
    ),
    "ventcathedral": dict(
        width=52, height=48, depth=52, parts=24, primary=(48, 40, 42), accent=(255, 132, 84),
        features=["rib buttresses", "vent spire", "rose vent window", "altar ring", "two side chapels"],
        proportions="rib buttresses 30%, vent spire 26%, rose window 14%, side chapels 16%, altar ring 8%, glow 6%",
        hero="Three-quarter front of the Vent Cathedral. Four rib buttresses frame a tall vent spire, a rose-shaped vent window glows above the altar ring and two low side chapels widen the base. It is the largest marine structure and must read as a place of worship built around a live vent.",
        turnaround="Front shows the rose window, altar ring and both chapels; side shows the buttress depth and the 48-stud spire; top shows the cross-shaped plan inside a 52-stud footprint with the vent mouth open at the centre.",
        exploded="Vent mouth, altar ring, four rib buttresses, central spire, rose vent window, two side chapels, roof ribs, processional steps and vent light. The vent mouth stays an open shaft.",
        glow="one orange vent light up the spire and a rose-window glow; two chapel lamps stay local",
        collision="altar, buttresses, chapels, steps and spire collide; rose window and lamps do not",
        lod="full cathedral under 180 studs; spire, rose window and altar at distance",
        pivot="ground contact at the altar-ring centre",
    ),
    "forgedock": dict(
        width=36, height=18, depth=46, parts=14, primary=(48, 42, 38), accent=(255, 174, 92),
        features=["basalt quay", "ore crane", "lava channel", "mooring bollards", "forge sign"],
        proportions="basalt quay 42%, ore crane 26%, lava channel 16%, bollards 8%, sign 8%",
        hero="Three-quarter front-left of the Forge Dock. A basalt quay runs along a narrow lava channel, an ore crane reaches over the water and three bollards hold the approach edge. The channel bisects the deck and must stay visibly open between the quay and forge steps.",
        turnaround="Front shows the 36-stud quay and three bollards; side shows the 46-stud length and the crane overhang; top shows the channel cutting the deck and the forge sign at the inland end.",
        exploded="Basalt quay, edge steps, ore crane, crane bucket, lava channel, three mooring bollards, forge sign, quench trough and dock lamp.",
        glow="one forge-sign ember glow and a low lava-channel light; no free reward light",
        collision="quay, steps, crane base, bollards and trough collide; lava channel is a hazard surface",
        lod="full dock under 100 studs; quay, crane and sign at distance",
        pivot="ground contact at the quay centre",
    ),
    "volcanicforge": dict(
        width=46, height=34, depth=40, parts=20, primary=(44, 40, 38), accent=(255, 132, 72),
        features=["caldera mouth", "anvil terrace", "chimney stack", "Ignis terminal", "quench trough"],
        proportions="caldera mouth 34%, anvil terrace 22%, chimney stack 18%, terminal 12%, quench trough 8%, glow 6%",
        hero="Three-quarter front-right of the Volcanic Forge. A wide caldera mouth opens behind an anvil terrace, a stone chimney stack carries heat upward and the Ignis terminal faces the dock. The anvil and terminal sit in front of the glow so the working surface is never silhouetted.",
        turnaround="Front shows the anvil terrace, terminal and quench trough; side shows the 40-stud caldera depth and chimney height; top shows the open caldera mouth, anvil and terminal around a 46 x 40-stud footprint.",
        exploded="Caldera mouth, anvil terrace, anvil, chimney stack, Ignis terminal, quench trough, heat baffles, tool rack, forge sign and two work lights. The terminal is one server-owned prompt surface.",
        glow="one broad caldera ember light, two work lights and a terminal screen; no free reward",
        collision="caldera rim, terrace, anvil, chimney and terminal collide; heat glow and tool rack do not",
        lod="full forge under 150 studs; caldera rim, anvil and terminal at distance",
        pivot="ground contact at the anvil-terrace centre",
    ),
}

for key, name, role in ABYSS_STRUCTURES:
    authored = STRUCTURE_OVERRIDES[key]
    ASSETS.append(
        asset(
            id=f"structure_{key}",
            family="structure",
            name=name,
            role=role,
            source="Abyss STRUCTURES",
            runtime="AbyssWorld.luau",
            width=authored["width"],
            height=authored["height"],
            depth=authored["depth"],
            primary=authored["primary"],
            accent=authored["accent"],
            features=authored["features"],
            tags=["abyss", "structure", key],
            parts=authored["parts"],
            hero=authored["hero"],
            turnaround=authored["turnaround"],
            exploded=authored["exploded"],
            proportions=authored["proportions"],
            glow=authored["glow"],
            motion="static landmark; doors, lifts and cranes are server-owned states",
            collision=authored["collision"],
            lod=authored["lod"],
            pivot=authored["pivot"],
        )
    )

EXPEDITIONS = (
    ("quarry", "Verdant Reach", "Amberdeep quarry arrival"),
    ("hollow", "Hollow Lanterns", "bioluminescent cavern"),
    ("meridian", "Lost Meridian", "ruined gate and deep shaft"),
)
for key, name, role in EXPEDITIONS:
    ASSETS.append(
        asset(
            id=f"expedition_{key}",
            family="place",
            name=name,
            role=role,
            source="Atlas TERRITORIES",
            runtime="WorldMap.luau / HollowLanterns.luau / LostMeridian.luau",
            width=960,
            height=320,
            depth=720,
            primary=(64, 82, 74),
            accent=(255, 214, 110),
            features=["territory shell", "landmark gate", "mineable seams", "return route"],
            tags=["expedition", "territory", key],
            parts=1,
            meshable=False,
            hero=f"Gate-arrival hero of {name}: the landmark gate frames the first seam, the return route stays visible and the territory reads as one authored expedition, not a collection of props.",
            turnaround="Four cardinal views plus top; the gate, seams and return route stay inside the authored shell.",
            exploded="Shell, gate, seams, lights, path and return marker.",
            proportions="shell 58%, gate 24%, seams 10%, light and route 8%",
            glow="gate and seam accents; no global Lighting ownership",
            motion="static; lift or gate state is server-owned",
            collision="floors, walls, gates and vein hosts collide; decoration does not",
            lod="composition; props own their LOD",
            pivot="arrival gate ground contact",
        )
    )

# sort by family order then id for a deterministic catalog
FAMILY_RANK = {name: index for index, name in enumerate(FAMILY_ORDER)}
ASSETS.sort(key=lambda item: (FAMILY_RANK.get(item["family"], 99), item["id"]))

# sanity: every required field is present and nonempty, unique ids
seen = set()
for entry in ASSETS:
    if entry["id"] in seen:
        raise RuntimeError(f"duplicate asset id {entry['id']}")
    seen.add(entry["id"])
    for field in ("id", "family", "source", "name", "runtime", "role", *REQUIRED_FIELDS):
        value = entry.get(field)
        if value is None or (isinstance(value, str) and not value.strip()):
            raise RuntimeError(f"{entry['id']} has empty field {field}")

# Individual design is a contract, not a reporting nicety. Gems and structures must not
# regress to one repeated feature/dimension template. Cards and muses may share a
# rarity layout by design, so they are checked at the rarity-layout level instead.
for family in ("gem", "structure"):
    family_entries = [entry for entry in ASSETS if entry["family"] == family]
    signatures = {
        (
            entry["mesh"]["width"],
            entry["mesh"]["height"],
            entry["mesh"]["depth"],
            tuple(entry["mesh"]["features"]),
        )
        for entry in family_entries
    }
    if len(signatures) != len(family_entries):
        raise RuntimeError(
            f"{family} has {len(signatures)} distinct signatures for {len(family_entries)} entries"
        )

families = {family: sum(1 for item in ASSETS if item["family"] == family) for family in FAMILY_ORDER}
coverage = {
    "gems": families.get("gem", 0),
    "creatures": families.get("creature", 0) + families.get("boss", 0),
    "characters": families.get("character", 0),
    "machines": families.get("machine", 0),
    "tools": families.get("tool", 0),
    "places": families.get("place", 0),
    "structures": families.get("structure", 0),
    "cards": families.get("card", 0),
    "muses": families.get("muse", 0),
}


def luau_value(value) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        return str(value)
    if isinstance(value, float):
        return str(value)
    if isinstance(value, str):
        escaped = value.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")
        return '"' + escaped + '"'
    if isinstance(value, (list, tuple)):
        return "{ " + ", ".join(luau_value(item) for item in value) + " }"
    if isinstance(value, dict):
        bits = []
        for key, item in value.items():
            bits.append(f"{key} = {luau_value(item)}")
        return "{ " + ", ".join(bits) + " }"
    raise TypeError(type(value))


def emit_luau() -> None:
    header = [
        "--!strict",
        "-- GENERATED by scripts/world_forge/build_catalog.py. Do not edit by hand.",
        "-- v59 whole-world asset catalog: every named visual asset has a triplet and",
        "-- the seven-point numerical contract. Hero view is always absolute ground truth.",
    ]
    entries = ["\t" + luau_value(entry) + "," for entry in ASSETS]
    # Studio limits one ModuleScript Source to 200,000 characters. Split the table
    # into three parts and keep a small aggregator under the original name, so
    # AssetForge still requires one array.
    parts = ("A", "B", "C")
    chunk_size = (len(entries) + len(parts) - 1) // len(parts)
    SHARED.mkdir(parents=True, exist_ok=True)
    for index, suffix in enumerate(parts):
        chunk = entries[index * chunk_size : (index + 1) * chunk_size]
        if not chunk:
            continue
        lines = header + [f"-- Part {index + 1} of {len(parts)}.", "return {"] + chunk + ["}"]
        (SHARED / f"AssetForgeData{suffix}.luau").write_text("\n".join(lines) + "\n", encoding="utf-8")
    aggregator = [
        "--!strict",
        "-- GENERATED by scripts/world_forge/build_catalog.py. Do not edit by hand.",
        "-- v59 whole-world asset catalog aggregator. The table is split across",
        "-- AssetForgeDataA/B/C so each Source stays under Studio's 200,000-character",
        "-- limit; this module keeps the single-array API for AssetForge.",
        "local Data: { any } = {}",
        "for _, part in {",
        '\trequire("./AssetForgeDataA") :: { any },',
        '\trequire("./AssetForgeDataB") :: { any },',
        '\trequire("./AssetForgeDataC") :: { any },',
        "} do",
        "\tfor _, entry in part do",
        "\t\ttable.insert(Data, entry)",
        "\tend",
        "end",
        "return Data",
    ]
    (SHARED / "AssetForgeData.luau").write_text("\n".join(aggregator) + "\n", encoding="utf-8")


def emit_sheet(entry: dict) -> str:
    mesh = entry["mesh"]
    features = ", ".join(mesh["features"]) or "single silhouette"
    colours = "; ".join(hex_colour(colour) for colour in mesh["colors"])
    return f"""# {entry['name']}

**Family:** `{entry['family']}`  \
**Source roster:** `{entry['source']}`  \
**Runtime owner:** `{entry['runtime']}`  \
**Role:** {entry['role']}  \
**Meshable:** `{'yes' if mesh['meshable'] else 'no — composition or UI'}`

## Hero view

{entry['hero']}

## Turnaround view

{entry['turnaround']}

## Exploded structural view

{entry['exploded']}

## Seven-point numerical build

1. **Overview and bounding box.** {entry['overview']}
2. **Proportions.** {entry['proportions']}
3. **Complete parts count.** {entry['parts']} authored parts. Features: {features}.
4. **Palette and material.** {entry['palette']}
5. **Glow, emissive and particle nodes.** {entry['glow']}
6. **Moving and articulated assemblies.** {entry['motion']}
7. **Conflict resolution.** {entry['conflict']}

## Mesh block

- Kind: `{mesh['kind']}`
- Size: **{mesh['width']:.2f} × {mesh['height']:.2f} × {mesh['depth']:.2f} studs**
- Colours: {colours}
- Features: {features}
- Meshable: `{str(mesh['meshable']).lower()}`

## Collision and LOD

- Collision: {entry['collision']}
- LOD: {entry['lod']}
- Pivot: {entry['pivot']}

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
"""


def emit_docs() -> None:
    SPECS.mkdir(parents=True, exist_ok=True)
    for family in FAMILY_ORDER:
        (SPECS / family).mkdir(parents=True, exist_ok=True)
    for entry in ASSETS:
        path = SPECS / entry["family"] / f"{entry['id']}.md"
        path.write_text(emit_sheet(entry), encoding="utf-8")

    lines = [
        "# v59 Whole-World Asset Forge",
        "",
        "Generated from `assets/forge/catalog.json`. Every named visual asset has a",
        "three-view triplet, the seven-point numerical contract, a runtime owner and a",
        "mesh block. The Hero view is absolute ground truth.",
        "",
        f"**{len(ASSETS)} assets** across **{len(families)} families**.",
        "",
        "| Family | Count | Sheets |",
        "| --- | ---: | --- |",
    ]
    for family in FAMILY_ORDER:
        lines.append(f"| `{family}` | {families[family]} | [`{family}/`]({family}/) |")
    lines += [
        "",
        "## Coverage",
        "",
    ]
    for key, value in coverage.items():
        lines.append(f"- {key}: **{value}**")
    lines += [
        "",
        "## Process",
        "",
        "1. Author the Hero view before geometry.",
        "2. Check the orthographic Turnaround inside the bounding box.",
        "3. Explode the parts without moving the pivot or interaction socket.",
        "4. Fill all seven numeric points, including conflict resolution.",
        "5. Build primitives from the same sheet; a future mesh must hit the same landmarks.",
        "6. Verify visuals, collision, LOD and runtime owner with a headless contract.",
        "",
        "## Individual sheets",
        "",
    ]
    for family in FAMILY_ORDER:
        lines.append(f"### {family.title()}")
        lines.append("")
        for entry in ASSETS:
            if entry["family"] == family:
                lines.append(f"- [{entry['name']}]({family}/{entry['id']}.md) — `{entry['id']}`")
        lines.append("")
    (SPECS / "INDEX.md").write_text("\n".join(lines), encoding="utf-8")


def emit_json() -> None:
    ASSETS_DIR = FORGE_DIR
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    catalog = {
        "version": "v59",
        "generated_by": "scripts/world_forge/build_catalog.py",
        "asset_count": len(ASSETS),
        "families": families,
        "coverage": coverage,
        "entries": ASSETS,
    }
    (ASSETS_DIR / "catalog.json").write_text(
        json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    manifest = {
        "version": "v59",
        "generated_by": "scripts/world_forge/build_catalog.py",
        "asset_count": len(ASSETS),
        "families": families,
        "coverage": coverage,
        "entries": [
            {
                "id": entry["id"],
                "family": entry["family"],
                "name": entry["name"],
                "runtime": entry["runtime"],
                "sheet": f"assets/specs/forge/{entry['family']}/{entry['id']}.md",
                "meshable": entry["mesh"]["meshable"],
            }
            for entry in ASSETS
        ],
    }
    (ASSETS_DIR / "manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )


def main() -> None:
    emit_luau()
    emit_docs()
    emit_json()
    digest = hashlib.sha256(
        (FORGE_DIR / "catalog.json").read_bytes()
    ).hexdigest()
    print(f"AssetForge: {len(ASSETS)} assets")
    print("Families:", json.dumps(families, sort_keys=True))
    print("Coverage:", json.dumps(coverage, sort_keys=True))
    print("Catalog SHA-256:", digest)
    print("Luau:", SHARED / "AssetForgeData.luau")
    print("Sheets:", SPECS / "INDEX.md")


if __name__ == "__main__":
    main()
