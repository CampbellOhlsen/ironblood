# IRONBLOOD — art credits

The characters in IRONBLOOD use free pixel-art sprite packs from these sources.
All packs are CC0 or CC BY 4.0 (commercial use allowed). Arena backdrops,
hazards, particles, UI and the old code-drawn fighters and attack shapes
(kept as a fallback) are drawn by this project. Boss attack effects use the
CC0 pixel-art pack by Foozle listed below.

| In-game character | Art used | Author | Source | Licence |
|---|---|---|---|---|
| Bjorn (player look) | Medieval Warrior Pack 2 (`Idle`, `Run`, `Attack1-3`, `Take Hit`, `Death`) | LuizMelo | https://luizmelo.itch.io/medieval-warrior-pack-2 | CC0 1.0 |
| Astrið (player look) | Huntress (`Idle`, `Run`, `Attack1-3`, `Take hit`, `Death`) | LuizMelo | https://luizmelo.itch.io/huntress | CC0 1.0 |
| Halvar (player look) | Medieval Warrior Pack 3 (`Idle`, `Run`, `Attack1-3`, `Get Hit`, `Death`) | LuizMelo | https://luizmelo.itch.io/medieval-warrior-pack-3 | CC0 1.0 |
| Sigrún (player look) | Hero Knight 2 (`Idle`, `Run`, `Attack`, `Take Hit`, `Death`) | LuizMelo | https://luizmelo.itch.io/hero-knight-2 | CC0 1.0 |
| Skarn the Bonecrusher | Hell Beast (`hell-beast-idle`, `hell-beast-breath`, `hell-beast-burn`) from *Gothicvania Patreon's Collection* | ansimuz | https://opengameart.org/content/gothicvania-patreons-collection | CC0 1.0 |
| Syldr the Ash-Priestess | Evil Wizard 3 (`Idle`, `Run`, `Attack`, `Get hit`, `Death`) | LuizMelo | https://luizmelo.itch.io/evil-wizard-3 | CC0 1.0 |
| Vargr the Winter-Fang | Canine White (`Idle`, `Run`, `Attack`, `Hit`, `Death`) from *Enemy Galore I* | Admurin | https://opengameart.org/content/enemy-galore-i | CC BY 4.0 |
| Fáfnir the Gravewyrm | Grotto-escape-2 boss dragon (`idle`, `breath`, `tail`) from *Sideview Fantasy Patreon Collection* | ansimuz | https://opengameart.org/content/sideview-fantasy-patreon-collection | CC0 1.0 |
| Mordred the Drowned King | Medieval King Pack 2 (`Idle`, `Run`, `Attack1-3`, `Take Hit`, `Death`) | LuizMelo | https://luizmelo.itch.io/medieval-king-pack-2 | CC0 1.0 |
| Rán the Tide-Weaver | Elementals: Water Priestess, free set (`01_idle`, `02_walk`, `07_1_atk`, `13_take_hit`, `14_death`) | chierit | https://chierit.itch.io/elementals-water-priestess | CC BY 4.0 |
| Eirvíg the Crimson Valkyrie | Angel (`idle`, `angel-attack`) from *GothicVania Church Pack* | ansimuz | https://opengameart.org/content/gothicvania-church-pack | CC0 1.0 |
| The Ironblood | Demon (`demon-idle`, `demon-attack-no-breath`) from *Gothicvania Patreon's Collection* | ansimuz | https://opengameart.org/content/gothicvania-patreons-collection | CC0 1.0 |

## Boss attack effects

| In-game use | Art used | Author | Source | Licence |
|---|---|---|---|---|
| Boss projectiles, ground bursts, waves, meteors, portals and slash hits | *Pixel Magic Effects* (`Fire_Ball`, `Water`, `Molten_Spear`, `Rocks`, `Explosion`, `Earth_Spike`, `Water_Geyser`, `Tornado`, `Wind`, `Portal`) | Foozle (art commissioned from lordfitoi) | https://foozlecc.itch.io/pixel-magic-sprite-effects | CC0 1.0 |

- The 64x64 frames are packed into `assets/fx/*.png` strips by
  `tools/build_fx.py` and drawn by `js/fxart.js`.
- At runtime each strip is recoloured by luminance to match the boss attack
  colour (fire, ice, acid, water, blood). Hitboxes, damage and timings are
  unchanged.
- If an FX strip fails to load, the game falls back to the original vector
  attack shapes in `js/art.js`.

## Attribution required (CC BY 4.0)

- **Admurin** — *Enemy Galore I* (wolf sprite for Vargr), https://opengameart.org/content/enemy-galore-i — CC BY 4.0.
- **chierit** — *Elementals: Water Priestess* (Rán), https://chierit.itch.io/elementals-water-priestess — CC BY 4.0. Credit "chierit" and link the itch page.

CC0 packs need no credit; the authors are listed above as thanks.

## How the packs were changed

- Frames were cropped into one uniform cell per character, anchored on the
  ground contact point, and repacked as `assets/sprites/<id>.png`.
  `tools/build_sprites.py` rebuilds them from the unpacked source packs.
- Runtime scale is chosen so each sprite matches the size of the fighter it
  replaces. Hitboxes, reach, speeds and attack timings are unchanged.
- Some sheets were colour-graded in the build script to fit the character and
  arena palette: Skarn (warmer molten red), Mordred (cold blue-green "drowned"
  grade), Eirvíg (crimson grade) and The Ironblood (lifted out of pure black so
  the armour reads on the dark Doomspire).
- Skarn uses the `without-stroke` files of the Hell Beast set (the fuller body).
- Mordred's attack uses frames 1, 2 and 4 of `Attack1-3` (the baked oversized
  slash frame is skipped; the game draws its own slash and tell).
- Animations are chosen at runtime from the existing game state: idle, run,
  attack (per attack type on players, per cast on bosses), hit and death.
- No generative AI was used to make the sprites in this project. The source
  pages for the used packs state hand-made pixel art (the chierit pack page
  carries itch.io's "No generative AI was used" tag).

## Licences of the packs

- CC0 1.0 Universal: https://creativecommons.org/publicdomain/zero/1.0/
- CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
