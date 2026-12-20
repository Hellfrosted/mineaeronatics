#!/usr/bin/env python3
"""Build the two canonical mod lists from the intake ledger and the Pakku source.

Outputs (sorted by category, then parent mod, then name):
  research/mod-registry.csv  every mod ever evaluated or shipped, with in_pack mark
  research/pack-mods.csv     the current pack only (in_pack = yes subset)

Sources: candidate-decisions.md (646 rows), candidate-trials/queue.jsonl (pins),
candidate-trials.md current intake index (473 trial passes), the Pakku lock and
export pins, and Modrinth project metadata (categories/titles, cached next to this
script's gm workspace). Run from the repo root; no downloads except Modrinth
project metadata on cache miss.
"""

import csv
import json
import re
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RESEARCH = ROOT / "research"
GM = ROOT / "run/gm/2026-12-13-promote-473"
CACHE = GM / "mr_projects_cache.json"
UA = {"User-Agent": "Mineaeronatics mod registry (private dev)"}

CATEGORY_ORDER = [
    "Libraries & Core",
    "Performance",
    "World Generation",
    "Content",
    "Cosmetics & Visuals",
    "Quality of Life & Utility",
    "Server & Admin",
    "Compatibility & Patches",
]
# Modrinth category -> our group, in priority order.
MR_MAP = [
    ("library", "Libraries & Core"),
    ("optimization", "Performance"),
    ("worldgen", "World Generation"),
    ("biome", "World Generation"),
    ("dimension", "World Generation"),
    ("structures", "World Generation"),
    ("decoration", "Cosmetics & Visuals"),
    ("cosmetic", "Cosmetics & Visuals"),
    ("utility", "Quality of Life & Utility"),
    ("storage", "Quality of Life & Utility"),
    ("social", "Server & Admin"),
    ("economy", "Content"),
    ("adventure", "Content"),
    ("equipment", "Content"),
    ("food", "Content"),
    ("game-mechanics", "Content"),
    ("magic", "Content"),
    ("mobs", "Content"),
    ("player-entity", "Content"),
    ("technology", "Content"),
    ("transportation", "Content"),
]
LIBLIKE = re.compile(
    r"(library|lib|_api|-api$|api$|core|framework|architectury|cloth|kotlin|rhino|jade|entityculling)"
)

# Manual category overrides by filename (CF/GitHub/local mods without Modrinth categories).
CAT_OVERRIDE = {
    "create-easy-schematics-1.0.0.jar": "Quality of Life & Utility",
    "srtg-1.0.1+1.21.1-neoforge.jar": "World Generation",
    "planetary_expansion-1.0.5.1.jar": "World Generation",
    "planetary_expansion-1.0.5.2.jar": "World Generation",
    "cosmonautics-asteroid-config-1.2.1.jar": "Content",
    "createnuclear-2.0.2-neoforge.jar": "Content",
    "kubejstweaks-1.0.7.jar": "Libraries & Core",
    "toomanyrecipeviewers-0.9.4-mc.21.1.jar": "Quality of Life & Utility",
    "alltheleaks-1.1.16-1.21.1-neoforge.jar": "Performance",
    "generatoraccelerator2-neoforge-1.21.1-2.0.21.259.jar": "Performance",
    "createsky-0.1.2.jar": "World Generation",
    "mineaero_core-0.1.2.jar": "World Generation",
    "mineaero_core-0.1.3.jar": "World Generation",
    "ftb-library-neoforge-2101.1.41.jar": "Libraries & Core",
    "reggadium-neoforge-1.21.1-1.3-beta.jar": "Performance",
    "createlightworks-neoforge-1.21.1-1.3.0.jar": "Content",
}
# External-pin identity overrides (filename -> name, slug, project id) for
# direct adds whose filename does not yield a clean registry identity.
EXTERNAL_IDENTITY = {
    "reggadium-neoforge-1.21.1-1.3-beta.jar": ("Reggadium", "reggadium", "1772884"),
    "createlightworks-neoforge-1.21.1-1.3.0.jar": (
        "Create: Lightworks",
        "create-lightworks",
        "1785136",
    ),
    "planetary_expansion-1.0.5.2.jar": (
        "planetary_expansion-1.0.5.2.jar",
        "planetary_expansion",
        "149",
    ),
}
# Main mods that are never subcategorized under another mod: slug -> display name.
SELF_MAIN = {
    "create": "Create",
    "sable": "Sable",
    "create-aeronautics": "Create Aeronautics",
    "kubejs": "KubeJS",
    "irons-spellbooks": "Iron's Spells 'n Spellbooks",
    "farmers-delight": "Farmer's Delight",
    "cc-tweaked": "CC: Tweaked",
    "emi": "EMI",
}
# Parent priority by Modrinth project id (most specific first).
MAIN_BY_ID = [
    ("oWaK0Q19", "Create Aeronautics"),
    ("T9PomCSv", "Sable"),
    ("LNytGWDc", "Create"),
    ("umyGl7zF", "KubeJS"),
    ("s4OWxYQQ", "Iron's Spells 'n Spellbooks"),
    ("R2OftAxM", "Farmer's Delight"),
    ("gu7yAYhd", "CC: Tweaked"),
]
PARENT_OVERRIDE = {  # filename -> parent display name
    "create_engines-2.9.0-1.21.1.jar": "Create",
    "cosmonautics-asteroid-config-1.2.1.jar": "Create Aeronautics",
    "planetary_expansion-1.0.5.1.jar": "Create Aeronautics",
    "planetary_expansion-1.0.5.2.jar": "Create Aeronautics",
    "ponderjs-neoforge-1.21.1-2.4.0.jar": "KubeJS",
    "kubejstweaks-1.0.7.jar": "KubeJS",
    "create-easy-schematics-1.0.0.jar": "",
    "exposure_polaroid-neoforge-1.21.1-1.1.6.jar": "Exposure",
    "chalk-chars-1.0.1.jar": "Chalk",
}
# Files removed from the pack after promotion (filename -> reason). Status 'removed'.
REMOVED = {
    "CarryOnAeroCompat-1.21.1-1.1.1.jar": "2026-12-17 MMT start-check: dead Vec3.distanceTo target in Carry On 2.2.6.13; crashes on pickup",
    "moreculling-neoforge-1.21.1-1.0.11.jar": "2026-12-17 user directive after startup hot-path review: unconditional shape-cache pass costs 190s inclusive at launch",
    "EasyAnvils-v21.1.0-1.21.1-NeoForge.jar": "2026-12-17 user directive after startup hot-path review: ModelEvents QoL trio rides PuzzlesLib model-location rebuild",
    "EasyMagic-v21.1.4-1.21.1-NeoForge.jar": "2026-12-17 user directive after startup hot-path review: ModelEvents QoL trio rides PuzzlesLib model-location rebuild",
    "VisualWorkbench-v21.1.2-1.21.1-NeoForge.jar": "2026-12-17 user directive after startup hot-path review: ModelEvents QoL trio rides PuzzlesLib model-location rebuild",
    "diorama-0.14.0+neoforge-1.21.1.jar": "2026-12-16 client A/B: Diorama GPU tile baking causes repeated 20-87s freezes",
    "copycats-3.0.11+mc.1.21.1-neoforge.jar": "0.1.5 user directive: copycat-only",
    "copycats-plus-additions-1.5.1-neo.jar": "0.1.5 user directive: copycat-only",
    "sim_copycats-1.3.2.jar": "0.1.5 user directive: copycat-only",
    "copyfoxies-2.2.1.jar": "0.1.5 user directive: copycat-only",
    "gws_aeronautics_copycats-1.0.1.jar": "0.1.5 user directive: Weightworks copycat patch",
    "create-aeronautics-lift-patch-1.1.0.jar": "0.1.5 user directive: Lift Patch",
    "aeromodular-0.3.2.beta.jar": "0.1.5 forced: hard-requires copycats",
    "create-more-fix-0.5.19-mc1.21.1.jar": "0.1.5 forced: hard mixin ref to Copycats+",
    "vanillin-neoforge-1.21.1-1.1.3.jar": "removed: Flywheel 1.0.4 jarjar race breaks >=1.0.6 mods on client",
    "DistantHorizons-3.3.3-1.21.1-fabric-neoforge.jar": "user directive 2026-12-13: remove DH and addons",
    "Northstar-0.6.6+1.21.1.jar": "user directive: Cosmonautics is the space mod instead",
    "cnbridge-1.0.0.jar": "dependent of Northstar removal (hard-requires northstar)",
    "regions-unexplored-0.6.3-neoforge-21.1.jar": "user directive 2026-12-13",
    "natures_spirit-2.3.2-1.21.1.jar": "user directive 2026-12-13",
    "natures_delight-1.13.2-1.21.1.jar": "dependent of Nature's Spirit removal (hard-requires it)",
    "atmospheric-1.21.1-7.0.1.jar": "user directive 2026-12-13",
    "letsdo-bloomingnature-neoforge-1.1.12.jar": "user directive 2026-12-13",
    "environmental-1.21.1-5.0.1.jar": "user directive 2026-12-13",
    "noisiumed-3.0.6-neoforge-1.21.1.jar": "user accepted: keep Fast Noise instead (same methods, order-fragile)",
    "deepspace-1.4.5-RELEASE.jar": "user directive 2026-12-13",
    "flowing_fluids-1.0.8-1.21-neoforge.jar": "user directive: vanilla infinite water returns",
    "create-autonavigation-0.2.1.jar": "user directive 2026-12-13",
    "CreateAeroFreight-1.1.1.jar": "user directive 2026-12-13",
    "create-new-age-1.2.0+neoforge-mc1.21.1.jar": "user directive: remove New Age (+ Power Grid never shipped)",
    "lightspeed-1.21.1-2.0.7hotfix.jar": "0.1.4 boot: bootstrap-agent CNFE in combined set",
    "LongNBTKiller-NeoForge-1.21.3-1.0.0.jar": "0.1.4 boot: breaks LittleTiles mixin",
    "streamotes-NEOFORGE-1.2.15+1.21.jar": "0.1.4 boot: JPMS split package with KubeJS gif lib",
    "create-track-map-1.4+mc1.21.1-neoforge.jar": "0.1.4 boot: JPMS split package with TabTps typesafe-config",
    "ironssablecompat-1.0.5.jar": "0.1.4 boot: RaycastBuilderMixin 0 targets combined",
    "morewizardsmod-nf-0.1.8-1.21.1.jar": "0.1.4 boot: spell_engine 1.8 API removed in kept 1.10.9",
    "vbextras-neoforge-1.1.3.jar": "0.1.4 client boot: BabyModels static-init crash combined",
    "ponderjs-neoforge-1.21.1-2.4.0.jar": "0.1.4 client boot: Flywheel jarjar resolution picks 1.0.4",
    "createdeliveryrequired-1.0.2.jar": "dependent of PonderJS removal (hard-requires it)",
    "full_bloom-1.0.2.jar": "direct add removed: shutdown config-unload crash hangs JVM exit",
    "universalgrid-neoforge-1.21.1-0.3.3.jar": "0.1.4 boot: exact RS beta pin conflicts rows 556/607",
    "refinedstorage-neoforge-2.0.0-beta.7.jar": "0.1.4 boot: RS pin conflict (see Universal Grid)",
    "refinedstorage-quartz-arsenal-neoforge-1.0.4.jar": "dependent of Universal Grid exclusion",
    "ponderer-1.21.1-neoforge-1.12.0.jar": "0.1.4: pondererlib-nofw bytes unavailable (CF replaced file)",
    "pondererlib-1.21.1-neoforge-0.1.2-nofw.jar": "0.1.4: no longer downloadable at trialed bytes",
    "create_biotech-1.21.1-2.0.1.jar": "dependent of pondererlib-nofw unavailability",
    "dimensional_sable-1.1.0.jar": "0.1.4 boot: duplicate modid (bundled in Cosmonautics)",
    "moonlight-1.21.1-3.9.3-neoforge.jar": "0.1.4 promoted at locked 3.8.5 pin instead",
    "flywheel-neoforge-1.21.1-1.0.6.jar": "standalone JAR dropped: bundled inside Create (duplicate modid)",
    "spell_power-neoforge-1.6.0+1.21.1.jar": "dep variant dropped: keeper RFCD8Aio (row 622) promoted",
    "localweather-1.4.3+1.21.1-neoforge.jar": "user directive 2026-12-13: remove LocalizedWeather",
    "async-neoforge-0.1.8+alpha.1-1.21.1.jar": "boot 0.1.5: lithium accessor IllegalClassLoadError; 0.2.0 incompatible with Open Parties and Claims",
    "vmp-neoforge-mc1.21.1-0.2.0+beta.7-neoforge.jar": "user directive 2026-12-16: remove VMP + Sable VMP Compatibility",
    "vmp_sable_compat-1.0.0.jar": "user directive 2026-12-16: remove VMP + Sable VMP Compatibility",
    "createrailwaysnavigator-0.10.1-beta+mc1.21.1-neoforge.jar": "user directive 2026-12-16: remove Create Railways Navigator",
    "chipped-neoforge-1.21.1-4.0.2.jar": "user directive 2026-12-16: purge Chipped completely",
    "bbe-neoforge-1.3.4+mc1.21.1.jar": "user directive 2026-12-16: remove Better Block Entities (keep OBE)",
    "!!!Graphene-2.1.1-1.21-1.21.1-NeoForge.jar": "user directive 2026-12-16: remove Graphene (redundant particle/entity optimizations)",
    "particle_core-0.3.3+1.21+neoforge.jar": "user directive 2026-12-16: remove Particle Core (keep AsyncParticles)",
    "noseenotick-2.0.0.jar": "user directive 2026-12-16: remove No See, No Tick (ServerCore covers activation range)",
    "createthreadedtrains-neoforge-1.21.1-1.0.0.jar": "user directive 2026-12-16: train consolidation (thread-safety freeze risk)",
    "TrackAPI-1.21.1-neoforge-1.3.jar": "user directive 2026-12-16: train consolidation (unused library)",
    "extended-signals-common-1.9.35-beta-git-70c423f-t2026-10-24T12-12-05.127942200Z-1.21.1.jar": "user directive 2026-12-16: train consolidation (no content pack installed)",
    "moderntrainparts-0.2.5-neoforge-mc1.21.1-cr6.0.10.jar": "user directive 2026-12-16: train consolidation (pantograph role now in Create Train Parts 0.7.0)",
    "trainutilities-neoforge-3.1.0.jar": "user directive 2026-12-16: train consolidation (overlapping passenger-stock addon)",
    "create_dual_guage_track-2.0.1-neoforge-1.21.1.jar": "user directive 2026-12-16: train consolidation (narrow-gauge niche; ARR notice)",
    "create_parallel_tracks-1.0-SNAPSHOT.jar": "user directive 2026-12-16: train consolidation (snapshot jar, provenance-thin)",
    "rechiseled-1.3.0-neoforge-mc1.21.jar": "user directive 2026-12-16: perf cut for <=8 GB client heap (decor footprint)",
    "rechiseledcreate-1.1.1-neoforge-mc1.21.jar": "user directive 2026-12-16: perf cut for <=8 GB client heap (depends on Rechiseled)",
    "handcrafted-neoforge-1.21.1-4.0.3.jar": "user directive 2026-12-16: perf cut for <=8 GB client heap (decor footprint)",
    "createfood-neoforge-1.21.1-3.2.0.jar": "user directive 2026-12-16: perf cut for <=8 GB client heap (food footprint)",
    "extradelight-2.7.2.jar": "user directive 2026-12-16: perf cut for <=8 GB client heap (food footprint)",
    "backportedspellbooks-0.1.2.jar": "removed 2026-12-16: calls removed VanillaBackport ModItems class (0.1.2 API mismatch; no newer addon file)",
    "pantographsandwires-neoforge-1.21.1-beta-0.2.3-C6.jar": "user directive 2026-12-18: remove overlap with Train Parts 0.7.0 catenary",
    "worldbackup-3.0.0.jar": "user directive 2026-12-18: remove until permission-gated/scheduled backup replacement",
    "AeroIE-1.1.0.jar": "user directive 2026-12-18: remove LDLib2 dependency closure (W-33)",
    "synaxis-1.6.3.jar": "user directive 2026-12-18: remove LDLib2 dependency closure (W-33)",
    "ars_nouveau-1.21.1-5.13.5.jar": "user direction 2026-12-18: remove Ars Nouveau per AGENTS (W-76)",
    "forbidden_arcanus-2.6.1.jar": "user rejection 2026-12-07: remove Forbidden Arcanus (W-76)",
    "EnderStorage-1.21.1-2.13.0.191.jar": "user direction 2026-12-18: remove Ender Storage logistics bypass (W-76)",
    "StorageDrawers-neoforge-1.21.1-13.11.4.jar": "user direction 2026-12-18: remove Storage Drawers (redundant with Sophisticated Storage, W-76)",
}

REMOVED_EXTRA = {  # pack-only pins with no decision/queue row; keep visible after removal
    "very-many-players-neoforge": dict(
        category="Performance",
        name="Very Many Players (NeoForge)",
        slug="very-many-players-neoforge",
        project_id="Qm8qDPDy",
        source="modrinth",
        version_pin="21419Ub4",
        side="SERVER",
        in_pack="no",
        status="removed",
        detail="user directive 2026-12-16: remove VMP + Sable VMP Compatibility",
        file="vmp-neoforge-mc1.21.1-0.2.0+beta.7-neoforge.jar",
    ),
    "sable-vmp-compatibility": dict(
        category="Compatibility & Patches",
        parent_mod="Sable",
        name="Sable VMP Compatibility",
        slug="sable-vmp-compatibility",
        project_id="RuZTms4v",
        source="modrinth",
        version_pin="UD1oU2dl",
        side="BOTH",
        in_pack="no",
        status="removed",
        detail="user directive 2026-12-16: remove VMP + Sable VMP Compatibility",
        file="vmp_sable_compat-1.0.0.jar",
    ),
    "athena-ctm": dict(
        category="Cosmetics & Visuals",
        parent_mod="",
        name="Athena",
        slug="athena-ctm",
        project_id="b1ZV3DIJ",
        source="modrinth",
        version_pin="dJgL278E",
        side="BOTH",
        in_pack="no",
        status="removed",
        detail="removed 2026-12-16 (Chipped-only library; Chipped removed)",
        file="athena-neoforge-1.21.1-4.0.6.jar",
    ),
    "rechiseled": dict(
        category="Cosmetics & Visuals",
        parent_mod="",
        name="Rechiseled",
        slug="rechiseled",
        project_id="B0g2vT6l",
        source="modrinth",
        version_pin="h8HUQt7K",
        side="BOTH",
        in_pack="no",
        status="removed",
        detail="user directive 2026-12-16: perf cut for <=8 GB client heap (decor footprint)",
        file="rechiseled-1.3.0-neoforge-mc1.21.jar",
    ),
    "mineaero-shipregistry-shim": dict(
        category="Compatibility & Patches",
        parent_mod="Create Aeronautics",
        name="mineaero-shipregistry-shim-1.0.0.jar",
        slug="mineaero-shipregistry-shim",
        project_id="",
        source="local",
        version_pin="",
        side="BOTH",
        in_pack="no",
        status="removed",
        detail="2026-12-14: dropped dangling shim pin (requires removed shipregistry)",
        file="mineaero-shipregistry-shim-1.0.0.jar",
    ),
    "gla": dict(
        category="Performance",
        parent_mod="",
        name="GLA",
        slug="gla",
        project_id="I8Eiesvj",
        source="modrinth",
        version_pin="3y0lo8dU",
        side="CLIENT",
        in_pack="no",
        status="removed",
        detail="user directive 2026-12-18: remove client-only external reference (W-74 rights)",
        file="gla-1.2.0.jar",
    ),
    "slipstream": dict(
        category="Performance",
        parent_mod="",
        name="Slipstream",
        slug="slipstream",
        project_id="XDGYMuZ6",
        source="modrinth",
        version_pin="cWsuowVF",
        side="CLIENT",
        in_pack="no",
        status="removed",
        detail="user directive 2026-12-18: remove client-only external reference (W-74 rights)",
        file="slipstream-1.21.1-neoforge-0.2.0.jar",
    ),
    "ldlib": dict(
        category="Libraries & Core",
        parent_mod="",
        name="LDLib",
        slug="ldlib",
        project_id="B1CBVXHX",
        source="modrinth",
        version_pin="DrfVVKAZ",
        side="BOTH",
        in_pack="no",
        status="removed",
        detail="user directive 2026-12-18: remove LDLib2 dependency closure (W-33)",
        file="ldlib2-neoforge-1.21.1-2.2.51-all.jar",
    ),
    "photon-editor": dict(
        category="Cosmetics & Visuals",
        parent_mod="",
        name="Photon Editor",
        slug="photon-editor",
        project_id="gzevkJbM",
        source="modrinth",
        version_pin="BfedmtpL",
        side="BOTH",
        in_pack="no",
        status="removed",
        detail="user directive 2026-12-18: remove LDLib2 dependency closure (W-33)",
        file="photon-neoforge-1.21.1-2.1.4.jar",
    ),
    "sable-schematic-tool": dict(
        category="Content",
        parent_mod="Sable",
        name="Sable Photomancy",
        slug="sable-schematic-tool",
        project_id="hNGBYvQN",
        source="modrinth",
        version_pin="hwxjOCxE",
        side="BOTH",
        in_pack="no",
        status="removed",
        detail="user directive 2026-12-18: remove LDLib2 dependency closure (W-33)",
        file="sable-photomancy-1.0.1.jar",
    ),
    "codechicken-lib": dict(
        category="Libraries & Core",
        parent_mod="",
        name="CodeChicken Lib",
        slug="codechicken-lib",
        project_id="2gq0ALnz",
        source="modrinth",
        version_pin="vLDGhjNJ",
        side="BOTH",
        in_pack="no",
        status="removed",
        detail="dependent of Ender Storage removal (W-76)",
        file="CodeChickenLib-1.21.1-4.6.1.529.jar",
    ),
    "luxium": dict(
        category="Content",
        parent_mod="",
        name="Luxium: Let there be light",
        slug="luxium",
        project_id="1463807",
        source="curseforge",
        version_pin="CF 9978520",
        side="CLIENT",
        in_pack="no",
        status="removed",
        detail="removed 2026-12-20: requires Sodium [0.8.13+mc1.21.1] exactly; pack Sodium 0.8.15 is required by Reeses Sodium Options/CreateBetterFps/Sable (W-88)",
        file="luxium-neoforge-2.8.6-pre-alpha-1.21.1-fixfixfixfix.jar",
    ),
}
OVERRIDE_DATAPACKS = {
    "blooming-biosphere.zip": dict(
        category="World Generation",
        parent_mod="",
        name="Blooming Biosphere",
        slug="blooming-biosphere",
        project_id="Ds9FyUc7",
        source="modrinth",
        version_pin="7foC4pVm",
        side="BOTH",
        detail="direct add 2026-12-20 (user request, OpenLoader datapack override; W-86)",
    ),
}
DIRECT_FILES = {  # filename -> detail (user-requested adds outside the 473 index)
    "electroenergetics-1.21.1-1.1.4.jar": "direct add 2026-12-13",
    "cmpackagecouriers-neoforge-2.3.1.jar": "direct add 2026-12-13",
    "GnKinetics-1.21.1-1.0m.jar": "direct add 2026-12-13",
    "create_mixed_casing-1.21.1-1.1.1.jar": "direct add 2026-12-13",
    "upsizing-1.2.0.jar": "direct add 2026-12-13 (requires Pehkui, also added)",
    "Pehkui-3.8.3+1.21-neoforge.jar": "direct add 2026-12-13 (Upsizing dep)",
    "create_delete_and_repeat-1.3.0-neoforge-1.21.1.jar": "direct add 2026-12-13",
    "createtreadmill-1.17.jar": "direct add 2026-12-13",
    "planetary_expansion-1.0.5.1.jar": "direct add 2026-12-13 (CF beta)",
    "planetary_expansion-1.0.5.2.jar": "direct add 2026-12-13 (CF beta)",
    "cosmonautics-asteroid-config-1.2.1.jar": "direct add 2026-12-13",
    "createnuclear-2.0.2-neoforge.jar": "direct add 2026-12-13 (Planetary dep)",
    "ccgraphics-1.21.1-forge-0.2.1.jar": "direct add 2026-12-13",
    "cc_tweaked_unicode_support-1.21.1-neoforge-1.0.4.jar": "direct add 2026-12-13 (1.0.4 substituted: 1.0.2 pins CC 1.120.2 exactly)",
    "AdvancedPeripherals-1.21.1-0.8.2a.jar": "direct add 2026-12-13",
    "hudglassescc-0.1.4-beta.jar": "direct add 2026-12-13",
    "ccterminals-1.21.1-forge-0.1.1.jar": "direct add 2026-12-13",
    "kubejstweaks-1.0.7.jar": "direct add 2026-12-13",
    "srtg-1.0.1+1.21.1-neoforge.jar": "direct add 2026-12-13 (GitHub-only)",
    "create-easy-schematics-1.0.0.jar": "direct add 2026-12-13 (CLIENT-only)",
    "easy_mob_farm-neoforge-1.21.1-11.2.0.jar": "direct add 2026-12-13",
    "glow_sticks-neoforge-1.21.1-7.5.1.jar": "direct add 2026-12-13",
    "wicked_hands-neoforge-1.21.1-1.0.0.jar": "direct add 2026-12-13",
    "easy_npc-neoforge-1.21.1-7.22.2.jar": "direct add 2026-12-13 (Wicked Hands dep)",
    "easy_model_entities-neoforge-1.21.1-2.6.0.jar": "direct add 2026-12-13 (Wicked Hands dep)",
    "create_engines-2.9.0-1.21.1.jar": "direct add 2026-12-13 (GitHub-only)",
    "firstperson-neoforge-2.8.0-mc1.21.1.jar": "direct add 2026-12-13 (CLIENT-only)",
    "bathymetry-1.0.5+1.21.1+neoforge.jar": "direct add 2026-12-13 (CLIENT-only)",
    "exposure_polaroid-neoforge-1.21.1-1.1.6.jar": "direct add 2026-12-16 (user request)",
    "scholar-neoforge-1.21.1-1.2.11.jar": "direct add 2026-12-16 (user request)",
    "horseman-neoforge-1.21.1-1.5.15.jar": "direct add 2026-12-16 (user request)",
    "chalk-neoforge-1.21.1-2.0.6.jar": "direct add 2026-12-16 (user request)",
    "chalk-chars-1.0.1.jar": "direct add 2026-12-16 (user request)",
    "sootychimneys-neoforge-1.3.5.jar": "direct add 2026-12-16 (user request)",
    "thief-neoforge-1.21.1-1.2.7.jar": "direct add 2026-12-16 (user request)",
    "reggadium-neoforge-1.21.1-1.3-beta.jar": "direct add 2026-12-18 (CLIENT-only trial)",
    "smart_bounds-1.1.0.jar": "direct add 2026-12-18 (user request, CLIENT-only)",
    "moremousetweaks-neoforge-1.1.1+1.21.1.jar": "direct add 2026-12-18 (user request, CLIENT-only)",
    "lithosphere-1.9.jar": "direct add 2026-12-19 (swap for Tectonic, W-84)",
    "createlightworks-neoforge-1.21.1-1.3.0.jar": "direct add 2026-12-18 (user request)",
}
# Decisions-name -> canonical slug, for rows whose ledger name differs from the pack slug.
SLUG_ALIAS = {
    "tmrv": "toomanyrecipeviewers",
    "stackable": "stackable127",
    "delightful-creators-forge": "delightful-creators",
    "architectury": "architectury-api",
    "bookshelf": "bookshelf-lib",
    "caelus api": "caelus",
    "cloth config v15 api": "cloth-config",
    "complementary shaders": "complementary-reimagined",
    "concurrent chunk management engine": "c2me-neoforge",
    "curios api": "curios",
    "euphoria patcher": "euphoria-patches",
    "geckolib 4": "geckolib",
    "moonlight lib": "moonlight",
    "octolib": "shatterbyte-lib",
    "pricklemc": "prickle",
    "prism": "prism-lib",
    "aeronautics-camera-sync": "aero_cam_sync",
    "more culling": "moreculling",
    "visual workbench": "visual-workbench",
    "easy anvils": "easy-anvils",
    "easy magic": "easy-magic",
}
# Slug-keyed removals for rows with no queue filename (inherited rows absent from queue.jsonl).
REMOVED_SLUG = {
    "copycats": REMOVED["copycats-3.0.11+mc.1.21.1-neoforge.jar"],
    "create-railways-navigator": "user directive 2026-12-16: remove Create Railways Navigator",
    "create-cablecars": "user directive 2026-12-16: purge Create Cablecars (re-entry heap/tick stall on preliminary workstation pack)",
    "railways-untold": "user directive 2026-12-16: remove until out of beta and open source (first-entry worldgen tick stall)",
    "handcrafted": "user directive 2026-12-16: perf cut for <=8 GB client heap (decor footprint)",
    "moreculling": REMOVED["moreculling-neoforge-1.21.1-1.0.11.jar"],
    "visual-workbench": REMOVED["VisualWorkbench-v21.1.2-1.21.1-NeoForge.jar"],
    "fastasyncbackups": REMOVED["worldbackup-3.0.0.jar"],
    "ars-nouveau": REMOVED["ars_nouveau-1.21.1-5.13.5.jar"],
    "forbidden-arcanus": REMOVED["forbidden_arcanus-2.6.1.jar"],
    "ender-storage": REMOVED["EnderStorage-1.21.1-2.13.0.191.jar"],
    "storagedrawers": REMOVED["StorageDrawers-neoforge-1.21.1-13.11.4.jar"],
    "tectonic": "user directive 2026-12-19: swap Tectonic for Lithosphere (W-84)",
    "bbrb": "user directive 2026-12-19: swap Better Biome Reblend for newer Better Biome Blend 1.4.1 (W-84)",
    "iris": "user directive 2026-12-19: swap Iris + Complementary shaders for Luxium (W-84)",
    "complementary-reimagined": "user directive 2026-12-19: swap Iris + Complementary shaders for Luxium (W-84)",
    "irisbonk": "user directive 2026-12-19: swap Iris + Complementary shaders for Luxium (W-84)",
    "euphoria-patches": "user directive 2026-12-19: swap Iris + Complementary shaders for Luxium (W-84)",
    "enhanced celestials 2: shaders": "user directive 2026-12-19: swap Iris + Complementary shaders for Luxium (W-84)",
    "colorwheel": "user directive 2026-12-19: swap Iris + Complementary shaders for Luxium (W-84)",
    "project-vibrant-journeys": "user directive 2026-12-20: remove from the biosphere/atmosphere consolidation set (W-85)",
    "ambientsounds": "user directive 2026-12-20: remove from the biosphere/atmosphere consolidation set (W-85)",
    "sound-physics-remastered": "user directive 2026-12-20: remove from the biosphere/atmosphere consolidation set (W-85)",
    "terralith": "user directive 2026-12-20: swap Terralith/Geophilic/Terraphilic to Blooming Biosphere datapack (W-86)",
    "geophilic": "user directive 2026-12-20: swap Terralith/Geophilic/Terraphilic to Blooming Biosphere datapack (W-86)",
    "terraphilic": "user directive 2026-12-20: swap Terralith/Geophilic/Terraphilic to Blooming Biosphere datapack (W-86)",
}


def compact(s):
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


def fn_stem(fn):
    # Cut at the first version-looking segment: 'ftb-library-neoforge-2101...' -> 'ftb-library-neoforge'
    return re.split(r"[-+](?=[vV]?\d)", fn.lower())[0]


def fetch_projects(ids):
    cache = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    missing = [i for i in ids if i not in cache]
    for k in range(0, len(missing), 50):
        chunk = missing[k : k + 50]
        q = urllib.parse.quote(json.dumps(chunk))
        req = urllib.request.Request(f"https://api.modrinth.com/v2/projects?ids={q}", headers=UA)
        with urllib.request.urlopen(req, timeout=120) as r:
            for p in json.load(r):
                cache[p["id"]] = dict(
                    slug=p["slug"],
                    title=p["title"],
                    categories=p.get("categories") or [],
                    description=(p.get("description") or "")[:200],
                )
        CACHE.write_text(json.dumps(cache))
    return cache


def parse_decisions():
    rows = {}
    for line in (RESEARCH / "candidate-decisions.md").read_text().splitlines():
        m = re.match(r"^\| (\d+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|", line)
        if not m:
            continue
        cells = [c.strip() for c in line.split("|")]
        # cells: ['', row, candidate, decision, pin, notice, gate, perf, state, evidence, '']
        if len(cells) < 10:
            continue
        pinm = re.search(r"\[([^\]]+)\]", cells[4])
        rows[int(m.group(1))] = dict(
            slug=m.group(2).strip(),
            decision=m.group(3).strip(),
            pin=pinm.group(1) if pinm else cells[4][:40],
            state=cells[8],
        )
    return rows


def passed_rows():
    txt = (RESEARCH / "candidate-trials.md").read_text().split("### Current intake index")[1]
    return {int(r) for r in re.findall(r"^\| (\d+) \| `[^`]+` \| \d+ \| `[^`]+` \|", txt, re.M)}


def side_from_reported(s):
    if not s:
        return ""
    c, _, sv = s.partition("/")

    def ok(x):
        return x not in ("unsupported", "unknown", "")

    if ok(c) and ok(sv):
        return "BOTH"
    return "CLIENT" if ok(c) else ("SERVER" if ok(sv) else "")


def export_pin(ref):
    """Derive current source/version pin from an export-pins.json external ref URL."""
    url = ref["downloads"][0]
    parsed = urllib.parse.urlparse(url)
    host = parsed.netloc
    parts = [urllib.parse.unquote(p) for p in parsed.path.strip("/").split("/")]
    if "forgecdn.net" in host and "files" in parts:
        i = parts.index("files")
        if i + 2 < len(parts):
            return "curseforge", "CF " + parts[i + 1] + parts[i + 2].zfill(3)
    if "github.com" in host and "download" in parts:
        i = parts.index("download")
        if i + 1 < len(parts):
            return "github", "GH " + parts[i + 1]
    if "modrinth.com" in host and "versions" in parts:
        i = parts.index("versions")
        if i + 1 < len(parts):
            return "modrinth", parts[i + 1]
    if "github.com" in host:
        return "github", ""
    if "maven" in host:
        return "maven", ""
    return "curseforge", ""


def category_of(rec, mr):
    fn = rec.get("file", "")
    if fn in CAT_OVERRIDE:
        return CAT_OVERRIDE[fn]
    name_blob = (rec.get("slug", "") + " " + rec.get("name", "")).lower()
    if any(k in name_blob for k in ("compat", "patch")) and rec.get("parent_mod"):
        return "Compatibility & Patches"
    cats = (mr or {}).get("categories", [])
    for mc, ours in MR_MAP:
        if mc == "library" and not LIBLIKE.search(rec.get("slug", "") + " " + fn.lower()):
            continue
        if mc in cats:
            return ours
    if "library" in cats:
        return "Libraries & Core"
    low = (fn + " " + (mr or {}).get("description", "")).lower()
    if any(k in low for k in ("performance", "fps", "lag", "optimization")):
        return "Performance"
    if any(k in low for k in ("biome", "terrain", "worldgen", "dimension", "structure")):
        return "World Generation"
    return "Content"


def parent_of(rec, req_ids):
    fn = rec.get("file", "")
    if fn in PARENT_OVERRIDE:
        return PARENT_OVERRIDE[fn]
    slug = rec.get("slug", "")
    if slug in SELF_MAIN:
        return ""
    for pid, disp in MAIN_BY_ID:
        if pid in req_ids:
            return disp
    if slug.startswith("create-aeronautics") or slug.startswith("aeronautics-"):
        return "Create Aeronautics"
    if slug.startswith("sable"):
        return "Sable"
    if slug.startswith("create-") or slug == "create":
        return "Create"
    if slug.startswith("kubejs"):
        return "KubeJS"
    return ""


def main():
    decisions = parse_decisions()
    passed = passed_rows()
    queue = {}
    for line in (RESEARCH / "candidate-trials/queue.jsonl").read_text().splitlines():
        if line.strip():
            q = json.loads(line)
            queue[q["row"]] = q
    lock = json.loads((ROOT / "pakku/full-source/pakku-lock.json").read_text())
    exp = json.loads((ROOT / "pakku/full-source/export-pins.json").read_text())
    by_id, by_slug, by_file = {}, {}, {}

    def rec():
        return dict(
            category="",
            parent_mod="",
            name="",
            slug="",
            project_id="",
            source="",
            version_pin="",
            side="",
            in_pack="no",
            status="",
            detail="",
        )

    # seed from decisions + queue
    for row, d in decisions.items():
        q = queue.get(row, {})
        r = rec()
        slug = str(d.get("slug") or "").lower()
        r["slug"] = SLUG_ALIAS.get(slug, slug)
        r["project_id"] = q.get("project_id", "")
        r["source"] = (
            "curseforge"
            if str(d["pin"]).startswith("CF ")
            else ("modrinth" if q.get("project_id") else "")
        )
        r["version_pin"] = q.get("pin") or d["pin"]
        r["file"] = q.get("file", "")
        r["side"] = side_from_reported(q.get("reported_side", ""))
        r["name"] = q.get("name", d["slug"])
        st = d["state"].lower()
        if row in passed:
            r["status"], r["detail"] = "trial-passed", f"row {row}; receipt in candidate-trials.md"
        elif "trial failed" in st:
            r["status"], r["detail"] = "trial-failed", f"row {row}"
        elif d["decision"] == "ADD":
            r["status"], r["detail"] = "pending", f"row {row}"
        else:
            r["status"], r["detail"] = d["decision"].lower(), f"row {row}"
        if r["project_id"]:
            by_id[r["project_id"]] = r
        by_slug[compact(r["slug"])] = r
        if r["file"]:
            by_file[r["file"].lower()] = r

    # queue-only rows (defensive; decisions should be a superset)
    for row, q in queue.items():
        if row not in decisions and q.get("project_id") not in by_id:
            r = rec()
            r.update(
                slug=q.get("name", ""),
                project_id=q.get("project_id", ""),
                source="modrinth",
                version_pin=q.get("pin", ""),
                file=q.get("file", ""),
                side=side_from_reported(q.get("reported_side", "")),
                name=q.get("name", ""),
            )
            r["status"] = "pending"
            r["detail"] = f"row {row} (queue only)"
            by_id[r["project_id"]] = r
            by_slug[compact(r["slug"])] = r
            if r["file"]:
                by_file[r["file"].lower()] = r

    # Modrinth metadata for every MR project id we know
    mr_ids = {pid for pid in by_id if pid and not pid.startswith("__")}
    mr_ids |= {p["id"]["modrinth"] for p in lock["projects"]}
    mr_ids |= {d["project_id"] for d in REMOVED_EXTRA.values() if d.get("project_id")}
    mr = fetch_projects(sorted(mr_ids))

    def attach_mr(r):
        m = mr.get(r["project_id"])
        if m:
            r["name"] = m["title"] or r["name"]
            if not r["slug"]:
                r["slug"] = m["slug"]
            r["source"] = "modrinth"
        return r

    # overlay lock (in-pack Modrinth)
    for p in lock["projects"]:
        pid = p["id"]["modrinth"]
        r = by_id.get(pid) or by_slug.get(compact(p["slug"]["modrinth"]))
        if r is None:
            r = rec()
            r["slug"] = p["slug"]["modrinth"]
            r["project_id"] = pid
            r["source"] = "modrinth"
            r["status"] = "in-pack"
            r["detail"] = "pack dependency/core pin (not a candidate row)"
            by_id[pid] = r
            by_slug[compact(r["slug"])] = r
        else:
            r["slug"] = p["slug"]["modrinth"]
        if p["files"][0]["file_name"]:
            r["file"] = p["files"][0]["file_name"]
            by_file[r["file"].lower()] = r
        r["in_pack"] = "yes"
        r["side"] = p["side"]
        r["version_pin"] = p["files"][0]["id"]
        r["req"] = p["files"][0].get("required_dependencies", [])
        if r["status"] == "inherited":
            r["status"] = "in-pack"
        if r["status"] in ("trial-passed", "pending") or not r["status"]:
            r["status"] = "in-pack"
        attach_mr(r)

    def by_stem(fn):
        stem = fn_stem(fn)
        hits = {id(v): v for k, v in by_file.items() if fn_stem(k) == stem}
        return next(iter(hits.values())) if len(hits) == 1 else None

    # overlay export pins (external + embedded)
    for ref in exp["external_refs"]:
        fn = Path(ref["path"]).name
        src, pin = export_pin(ref)
        r = by_file.get(fn.lower()) or by_stem(fn)
        if r is None:
            r = rec()
            r.update(
                name=fn,
                slug=re.sub(r"-\d.*$", "", fn),
                source=src,
                project_id=ref["downloads"][0].split("/")[-2] if src == "curseforge" else "",
                side=ref["side"],
            )
            r["status"] = "in-pack"
            r["detail"] = "external pin (export-pins.json)"
            if fn in EXTERNAL_IDENTITY:
                r["name"], r["slug"], r["project_id"] = EXTERNAL_IDENTITY[fn]
            if fn in DIRECT_FILES:
                r["detail"] = DIRECT_FILES[fn] + "; external pin"
        if src:
            r["source"] = src
        r["file"] = fn
        if pin:
            r["version_pin"] = pin
        by_file[fn.lower()] = r
        r["in_pack"] = "yes"
        r["side"] = ref["side"]
        if r["status"] in ("trial-passed", "pending", "inherited", ""):
            r["status"] = "in-pack"
        if fn in DIRECT_FILES and r["status"] == "in-pack" and "direct add" not in r["detail"]:
            r["detail"] = (r["detail"] + "; " if r["detail"] else "") + DIRECT_FILES[fn]
        attach_mr(r)
    for path in exp["embedded"]:
        fn = Path(path).name
        r = by_file.get(fn.lower()) or by_stem(fn)
        if r is None and fn.startswith("alternate_current"):
            r = by_slug.get(compact("alternate-current"))
        if r is None and fn.startswith("tailcraft-"):
            r = rec()
            r.update(name="Tailcraft", slug="tailcraft", source="local", side="BOTH")
            r["status"] = "in-pack"
            r["detail"] = "embedded JAR (export-pins.json); local source build"
        elif r is None and fn.startswith("mineaero_core-"):
            r = rec()
            r.update(name="mineaero-core", slug="mineaero-core", source="local", side="BOTH")
            r["status"] = "in-pack"
            r["detail"] = "embedded JAR (export-pins.json); local source build"
        elif r is None:
            r = rec()
            r.update(name=fn, source="local", side="BOTH")
            r["status"] = "in-pack"
            r["detail"] = "embedded JAR (export-pins.json)"
        r["file"] = fn
        by_file[fn.lower()] = r
        r["in_pack"] = "yes"
        if r["status"] in ("trial-passed", "pending", ""):
            r["status"] = "in-pack"
        attach_mr(r)

    # direct adds already in lock but not in decisions: mark detail
    for fn, why in DIRECT_FILES.items():
        r = by_file.get(fn.lower())
        if r is not None and "direct add" not in r["detail"]:
            r["detail"] = (r["detail"] + "; " if r["detail"] else "") + why

    # Global OpenLoader datapack overrides (not lock/export pins)
    for fn, data in OVERRIDE_DATAPACKS.items():
        r = rec()
        r.update(data)
        r["file"] = fn
        r["in_pack"] = "yes"
        r["status"] = "in-pack"
        by_file[fn.lower()] = r

    # pack-only removed pins absent from decision/lock inputs
    for slug, data in REMOVED_EXTRA.items():
        if compact(slug) not in by_slug:
            r = rec()
            r.update(data)
            by_slug[compact(slug)] = r
            if r["project_id"]:
                by_id[r["project_id"]] = r
            by_file[r["file"].lower()] = r

    # removed overrides
    for fn, why in REMOVED.items():
        r = by_file.get(fn.lower()) or by_stem(fn)
        if r is not None and r["in_pack"] != "yes":
            r["status"] = "removed"
            r["detail"] = why
    for slug, why in REMOVED_SLUG.items():
        r = by_slug.get(compact(slug))
        if r is not None and r["in_pack"] != "yes":
            r["status"] = "removed"
            r["detail"] = why

    rows = {}
    for r in list(by_id.values()) + list(by_slug.values()) + list(by_file.values()):
        key = r["project_id"] or r["slug"] or r.get("file", "")
        rows[key] = r
    out = []
    for r in rows.values():
        attach_mr(r)
        if SELF_MAIN.get(r["slug"]):
            r["parent_mod"] = ""
        else:
            r["parent_mod"] = parent_of(r, set(r.get("req", [])))
        r["category"] = category_of(r, mr.get(r["project_id"]))
        out.append(
            {
                k: r.get(k, "")
                for k in (
                    "category",
                    "parent_mod",
                    "name",
                    "slug",
                    "project_id",
                    "source",
                    "version_pin",
                    "side",
                    "in_pack",
                    "status",
                    "detail",
                )
            }
        )
    order = {c: i for i, c in enumerate(CATEGORY_ORDER)}
    out.sort(
        key=lambda r: (order.get(r["category"], 99), r["parent_mod"].lower(), r["name"].lower())
    )
    fields = [
        "category",
        "parent_mod",
        "name",
        "slug",
        "project_id",
        "source",
        "version_pin",
        "side",
        "in_pack",
        "status",
        "detail",
    ]
    pack = [r for r in out if r["in_pack"] == "yes"]
    pack_files = {p["files"][0]["file_name"].lower() for p in lock["projects"]}
    pack_files |= {Path(r["path"]).name.lower() for r in exp["external_refs"]}
    pack_files |= {Path(p).name.lower() for p in exp["embedded"]}
    pack_files |= {fn.lower() for fn in OVERRIDE_DATAPACKS}
    have_files = {(r.get("file") or "").lower() for r in rows.values() if r["in_pack"] == "yes"}
    missing = sorted(pack_files - have_files)
    extra = sorted(have_files - pack_files)
    print("pack files not represented:", missing)
    print("pack rows not in pack files:", extra)
    expected = (
        len(lock["projects"])
        + len(exp["external_refs"])
        + len(exp["embedded"])
        + len(OVERRIDE_DATAPACKS)
    )
    print(f"registry rows: {len(out)}  pack rows: {len(pack)}  expected pack: {expected}")
    from collections import Counter

    print("categories:", Counter(r["category"] for r in out))
    print("pack categories:", Counter(r["category"] for r in pack))
    print("statuses:", Counter(r["status"] for r in out))
    assert not missing, f"pack files not represented: {missing}"
    assert not extra, f"pack rows not in pack files: {extra}"
    assert len(pack) == expected, f"pack count mismatch {len(pack)} != {expected}"
    with open(RESEARCH / "mod-registry.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fields)
        w.writeheader()
        w.writerows(out)
    with open(RESEARCH / "pack-mods.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fields)
        w.writeheader()
        w.writerows(pack)


if __name__ == "__main__":
    main()
