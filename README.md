# The Nutcracker, performed by Pokémon Crystal

![Eleven scenes from the show and one from the Ruins of Alph, all captured from the run](docs/scenes.png)

Pokémon Crystal boots. A girl named Clara cuts the power in the middle of a save, breaks her PACK and writes a letter, and the game starts to dance.
For 27 minutes it shows a ballet with an orchestra. Every picture, every note and all of the code come in through the buttons. Then the game comes back, in the Ruins of Alph, and the researchers have something to say about it.

**Status: emulator only.** It runs on SameBoy (Game Boy Color, CGB-E) from power-on. It has not been tried on a console.

| | |
|---|---|
| Game | Pokémon Crystal 1.0 (USA, Europe), unmodified |
| Setup | 181.5 seconds, 3,550 button presses, plus 63 inside the last two frames that type the loader |
| Show | 27 min 15 s, 97,671 frames |
| Button states in the show | 672,855,519 |
| Rate | 6,889 states a frame, 411,463 a second |
| New pictures | 75,760. 73% of them come one frame after the last, which is 60 a second |
| Sound | 36,792 samples a second, stereo |
| After the show | 86 seconds back in the game, 35 presses |
| Power-on to the last frame | 31:43 |

## How it works

1. **The way in.** The game saves once, and the power goes off in the middle of the second save. `CONTINUE` accepts the broken file. One step down leaves the map, and the `PACK` now lists the game's own memory as items. Tossing and swapping "items" puts three things in place: an item that hands out a Pokémon, a letter for it to hold, and `TM33`.
2. **The letter.** Line 1 says `THE NUTCRACKER`. Line 2 is machine code. Using `TM33` with A and Down held makes the game run straight through its own memory: past the clock (23:30), into Clara's trainer number (`D5C0`, which happens to mean "go to the letter"), and through both lines. The letter jumps into the game's button-reading routine, and from then on each button state runs as one instruction. 67 of them write and start a 23-byte loader.
3. **The player.** The loader pulls in a player of 2,868 bytes that is timed to the exact cycle. In every frame it reads 6,889 button states and turns them into up to 111 picture tiles, new colours for every row, and 616 sound samples. Two pictures are kept in video memory, so a change never shows half done.
4. **The way out.** The last block of the stream starts the game's hardware up again with the game's own routines, keeps Clara's name, number and clock, and puts her in the Research Center with a new scene and new lines in memory.

## Running order

| In the show | In the full film | Piece |
|---|---|---|
| 0:01 | 3:13 | Tuning |
| 0:12 | 3:24 | Miniature Overture |
| 2:50 | 6:02 | March |
| 5:16 | 8:29 | Midnight (new link) |
| 5:40 | 8:52 | Pas de Deux, in the snow |
| 10:48 | 14:00 | The Kingdom of Sweets (new link) |
| 11:14 | 14:27 | Coffee (Arabian Dance) |
| 14:08 | 17:21 | Tea (Chinese Dance) |
| 15:17 | 18:29 | Candy Canes (Trepak) |
| 16:17 | 19:29 | Marzipan (Dance of the Reed Flutes) |
| 18:30 | 21:43 | Waltz of the Flowers |
| 24:41 | 27:53 | Dance of the Sugar Plum Fairy |
| 26:38 | 29:50 | Curtain call |
| 27:15 | 30:27 | Back at the Ruins of Alph |

## What is new here

The sets, dancers, costumes, choreography, orchestration, player, encoder and dialogue were made for this. The dancers are drawn by a small renderer in `stage/`. The sets are modelled and lit in Blender. The show uses no pictures or sounds from the game.

The music is Tchaikovsky's: all eight pieces of the Suite, Op. 71a, plus the Pas de Deux. The two short links are new.

## Checks

| Check | Result |
|---|---|
| Same presses on 3 different power-on memory states | the same 113,698 pictures every time (CRC-32 `da732a7e`) |
| Screen rebuilt from the button stream alone, compared with the emulator, every 37th frame | 2,639 of 2,639 identical |
| Emulator sound against the mastered score, below 9 kHz | 17.5 to 24.6 dB signal to noise, constant delay of 1.28 ms |
| Tested on a console | not yet |

The film uses the emulator's own picture, enlarged seven times. Its sound was made louder, gently limited, and cut off above 15.5 kHz, where the player hides its noise.

## Folders

| Folder | What is in it |
|---|---|
| `tas/` | the scripts that found the button presses, and a replayer |
| `asm/` | the player and the return to the game, in RGBDS assembly |
| `host/` | a deterministic SameBoy wrapper |
| `score/`, `audio/` | the scores, the orchestra, the mastering and the sound encoder |
| `stage/` | sets, dancers, steps, choreography, picture encoder |
| `show/` | running order, stream builder, full performance, audit |
| `video/` | the film layout |
| `evidence/` | the recorded presses and the results of the checks |
| `docs/` | the picture at the top |

## Build it

You need your own copy of the ROM (SHA-1 `f4cd194bdee0d04ca4eac29e09b8e4e9d818c133`). It is not included. Neither is the finished button stream, which is 336 MB.

Put these in `ext/`: `SameBoy` 1.0.5 (built once, for its boot ROM), `pokecrystal` (built once, for its symbols; the ROM goes there as `pokecrystal.gbc`), and `midi/MidiSheetMusic-Android`. Also needed: RGBDS (`RGBDS=/folder/with/rgbasm`), Python 3 with numpy, scipy, Pillow, mido, OpenEXR and `bpy` 5, FluidSynth with MuseScore General, EB Garamond, Fira Sans and ffmpeg.

```
sh build.sh; bash asm/build.sh; bash asm/build_epi.sh 27 4 6          # tools, player, way back
python3 score/pieces.py; python3 audio/master.py                 # orchestra
sh stage/sets/all.sh house:theatre house:street house:workshop house:parlor house:night house:grow
sh stage/sets/all.sh sweets:palace sweets:coffee sweets:tea sweets:candy sweets:marzipan sweets:garden sweets:plum
sh stage/sets/all.sh snow:a snow:b snow:c
python3 show/program.py sound; python3 show/program.py pictures a b c d e
python3 show/perform.py                                          # power-on to the last line
python3 show/audit.py final
python3 video/sound.py final                                    # the films
python3 video/build.py full all; python3 video/build.py full join
python3 video/build.py short; python3 video/build.py short join
```

Tested from a clean copy of this folder: the tools, player and way back build to the same bytes, the March comes out the same to the last sample, and the presses reach the show and the Ruins of Alph. A full rebuild from scratch has not been run.

## Credits

- **Lazy Chill Zone** ([hoodbroskillson](https://github.com/hoodbroskillson)): *Super Mario Bros. performs Hamlet* and *do-the-mario-ace*. This project follows the same plan: presses, code execution, a resident player, the controller port as the film reel, a checked capture, and a return to the game. Those are for the NES, so none of their code is used here.
- **CasualPokePlayer**, **gifvex** and **MrWint**: the Crystal save glitch, PACK and mail techniques, and streaming through the buttons on the Game Boy Color.
- **pret**: the `pokecrystal` disassembly. **SameBoy** by Lior Halphon. **RGBDS**.
- Notes read from the 1922 Schirmer piano edition (public domain in the US), from note data in **MidiSheetMusic**, and from **Cindy Bui**'s Pas de Deux score (MIT, in `score/pdd/`). Played with **MuseScore General** by S. Christian Collins, Frank Wen and others.
- Lettering: **EB Garamond** by Georg Duffner (OFL).

Pokémon Crystal belongs to Nintendo, Creatures and GAME FREAK. This is a fan project and has no connection with them.

The new code and art have no licence yet. `score/pdd/` keeps its own MIT licence.
