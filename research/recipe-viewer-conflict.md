# EMI and TMRV compatibility — 2026-11-17

Keep EMI and TMRV Updated; no standalone JEI. A 118-JAR top-level metadata scan found no remaining hard JEI dependency after removing JEI and standalone MezzConfig; nested mods were not fully audited. Original TMRV 0.9.0 advertised synthetic JEI 19.27.0.343, below optional dependency minima in Sophisticated Core (19.32.0.359) and Polymorph (19.52.0.421). [#84](https://github.com/Nolij/TooManyRecipeViewers/issues/84) and duplicate [#88](https://github.com/Nolij/TooManyRecipeViewers/issues/88) are about this mismatch, not recipe extraction. Don't spoof the stub or install both TMRV variants.

- Fork 0.9.2 advertised JEI 19.57.0.450 and passed [menu startup](../server-baseline/evidence/tmrv-updated-client-menu.log); 0.9.4 advertises 19.70.0.469 and passed full-override [world and plugin startup](../server-baseline/evidence/tmrv-0.9.4-full-client-excerpt.log) without real JEI. These were offline, llvmpipe tests.
- The private pack references official [CurseForge file 9600357](https://www.curseforge.com/minecraft/mc-mods/tmrv-updated/files/9600357) on the client only. The maintainer release matches its bytes; the [rights note](tmrv-094-distribution-rights.md) records exact hashes, tag and the unresolved source/license and Modrinth host checks. The original manual replacement was a diagnostic, not the normal install path.

## Live EMI lookup on the isolated client

EMI 1.1.24, TMRV Updated 0.9.4 and Iron's Spells 3.16.3: EMI loaded 26,973 recipes, but `TypedRecipeManagerPluginAdapter` extracted zero from `AlchemistCauldronAdvancedHandler`. That matches the [documented extraction limit](https://github.com/Nolij/TooManyRecipeViewers); Iron's [#1281](https://github.com/iron431/Irons-Spells-n-Spellbooks/issues/1281) concerns the anvil and does not fix it.

The Alchemist Cauldron category opened at page 1 of 162; Icy Fang usages showed 250 mB Ice Venom from one fang and 250 mB water, matching `brew_ice_venom.json` in the pinned JAR. Logs/screenshots: `run/w1-cauldron-live/`. One recipe lookup passed, not full lookup coverage or brewing; no config fix warranted.
