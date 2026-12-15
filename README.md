<div align="center">

# 🎃 Sneaky Kryptid's Spooky Claw 🦇

### Beat **Lil Redcap** across six worlds, starting with Christmas at the North Pole and a Thanksgiving harvest. A Game Boy Color game for the ModRetro Chromatic.

[![Play now](https://img.shields.io/badge/▶_PLAY_IN_BROWSER-ff8a1f?style=for-the-badge)](https://ant-degeorge.github.io/sneaky-kryptids-spooky-claw/)
[![Download ROM](https://img.shields.io/badge/⬇_DOWNLOAD_.GBC-9b5cff?style=for-the-badge)](docs/spooky_claw3.gbc)

![Gameplay](docs/media/preview.gif)

</div>

## The game
Slide the claw, drop it on the glowing prize, and fill your 5 pockets before Redcap fills his 5 caps. Built for a 5-year-old and a 4-year-old player. The holiday updates open with the **North Pole** (Christmas) and **Harvest** (Thanksgiving), two worlds that throw every trick at once, then the four haunted worlds get sneakier as they go.

| World | New trick |
|---|---|
| 🎄 **1 · North Pole** | Christmas: wrapped presents to unwrap, a reindeer flyby, icy wind that slides the claw, and an elf Redcap who sneaks and re-wraps prizes. Snowmen, candy canes and gingerbread prizes, plus Jingle Bells. |
| 🌽 **2 · Harvest** | Thanksgiving: corn stalks to crunch, a turkey flyby, and a scarecrow Redcap who plants prizes back (and grows corn over them in W2-2). Food prizes and its own barn-dance music. |
| 🎃 **3 · Pumpkin Patch** | Redcap scoots prizes out of reach |
| 🪦 **4 · Graveyard** | Tombstones: crack the stone, then grab the prize. Redcap sneaks. |
| 🦇 **5 · Haunted Forest** | Bats knock the claw sideways. Wait for them to pass. |
| 🚀 **6 · Outer Space** | Low gravity, floaty claw, Space Redcap with a jetpack |

![Worlds](docs/media/worlds.png)

- ⭐ **5-star ranks** after every level: 5 − caps Redcap filled + sneaks you bonked (60 stars total)
- 🟡 **Golden claw** turns: easy grab, steals one back, or takes two
- 😈 **Bonk the sneak**: tap A fast when Redcap creeps toward your pockets
- 🎉 **Custom ending**: a parade for each of two players, then YOU WON
- 💾 **Saves progress** after every star screen when the cartridge has save memory (saves from before the holiday updates keep their stars and continue at the North Pole)

## Play it
- **Browser:** https://ant-degeorge.github.io/sneaky-kryptids-spooky-claw/ (keyboard or on-screen buttons, works on phones)
- **Emulator:** any Game Boy Color emulator, load `docs/spooky_claw3.gbc`
- **Real hardware:** see below

### Controls
| Button | Action |
|---|---|
| D-pad ◀ ▶ | Move the claw |
| A or B | Drop the claw / shoo Redcap |
| START | Start / continue |
| B + A on the title | New game |
| SELECT | Music on/off |

## Put it on a cartridge (ModRetro Chromatic)
1. Handheld: **SYSTEM → C. MAGICIAN = ON**.
2. In ChroMagician, **back up the Tetris cart first**. Writing homebrew replaces it.
3. **Write Homebrew** → `spooky_claw3.gbc` → wait for write and verify.
4. **C. MAGICIAN = OFF**, power-cycle.
5. If it will not boot, write `spooky_claw3_nosave.gbc` instead.

## Build it
Needs [GBDK-2020](https://github.com/gbdk-2020/gbdk-2020) 4.5.0. Python 3 with Pillow is only needed if you change art or music.

```sh
make GBDK_HOME=/path/to/gbdk     # Linux / macOS / WSL
build.bat                        # Windows, GBDK at C:\gbdk
```

Outputs `build/spooky_claw3.gbc` (MBC5 + battery, header `0x1B`) and `build/spooky_claw3_nosave.gbc` (plain MBC5, `0x19`). 128 KB (the 64 KB game plus the studio card), CGB-only.

| Path | What |
|---|---|
| `src/main.c` | The whole game (ROM bank 1). Difficulty tables at the top. |
| `src/main0.c`, `src/loader.c` | ROM0 entry (plays the studio card, then the game) and bank-safe loaders |
| `src/studio_card/` | Rejected By The Machines studio card (5.5 s, A/START skips). Needs its own STAT vector, so the game uses no `add_LCD` or `stdio`. Assets exported from `tools/studio_card/` (`node tools/studio_card/export.js src/studio_card`). |
| `src/sound.c`, `src/sound_data.c` | Two-channel music engine plus SFX |
| `tools/art.py`, `tools/gen_assets.py` | ASCII pixel art to tiles, maps, palettes |
| `tools/gen_sound.py` | Songs as note strings (Mountain King theme, Harvest barn dance, Jingle Bells) |
| `tools/kidbot3.py`, `tools/scen3.py` | PyBoy balance bot and screenshot scenarios |

## Balance (bot-measured, "average kid")
| Level | Win rate | Avg stars |
|---|---|---|
| W1-1 / W1-2 (North Pole) | 82% / 81% | 4.3 / 4.1 |
| W2-1 / W2-2 (Harvest) | 78% / 76% | 4.2 / 4.1 |
| W3-1 / W3-2 | 100% / 100% | 4.6 / 4.8 |
| W4-1 / W4-2 | 100% / 100% | 4.3 / 4.8 |
| W5-1 / W5-2 | 69% / 67% | 3.6 / 3.4 |
| W6-1 / W6-2 | 83% / 100% | 4.2 / 3.7 |

The two holiday worlds stack every trick at once (obstacles, a flyer, Redcap planting and sneaking, and on the North Pole icy wind), so they open the game as party levels for players who already know the claw. World 5 is the hump on purpose: waiting for the bat to pass is the skill it teaches.

Bot runs: `python3 tools/kidbot3.py build/sym/sym.gbc build/sym/sym.map LEVEL 150000 SEED 8 0.6 25 70 1` (levels 0-11; North Pole is 0-1, Harvest 2-3).

## Credits
A game by **Anthony DeGeorge** · Part of the *Kryptids in Space* universe.
Studio card by **Rejected By The Machines**.
Browser player uses [WasmBoy](https://github.com/torch2424/wasmBoy) (GPL-3.0), vendored in `docs/vendor/`.
Built with GBDK-2020.
