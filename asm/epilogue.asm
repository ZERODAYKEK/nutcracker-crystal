; The Nutcracker -- back to the Ruins of Alph.
; Loaded by the Monitor after the curtain falls. Re-initialises the hardware with the game's own routines,
; keeps the running save (name, trainer number, clock, play time), puts Clara in the Research Center and
; starts a script of ours that lives in RAM. Built against the symbols of the pokecrystal disassembly.

INCLUDE "includes.asm"
INCLUDE "game.inc"

MACRO far                             ; call label \1 in its own ROM bank
    ld a, BK_\1
    ld hl, \1
    rst $08
ENDM
DEF TEXT_AT EQU wOverworldMapBlocks + 128   ; the room is tiny: the rest of the map buffer is free
DEF MIN EQU MINUTES
DEF OBJ1 EQU 2                        ; the three scientists, in the order of the map's own list
DEF OBJ2 EQU 3
DEF OBJ3 EQU 4

SECTION "epi", ROM0[$0000]
LOAD "epilogue code", WRAMX[$d26b], BANK[1]
Epi::
    di
    ld sp, wStackTop
    xor a
    ldh [rNR52], a                    ; the orchestra stops
.vb ldh a, [rLY]
    cp 145
    jr nz, .vb
    xor a
    ldh [rLCDC], a
    ldh [rIF], a
    ldh [rIE], a
    ldh [rSCX], a
    ldh [rSCY], a
    ld hl, $c000                      ; work RAM bank 0 held the player
    ld bc, $1000
.w  xor a
    ld [hli], a
    dec bc
    ld a, b
    or c
    jr nz, .w
    ld hl, $ff80
    ld bc, $007f
    call ByteFill
    ld hl, $d000                      ; menu, script and battle scratch; the saved game itself is left alone
    ld bc, Epi - $d000
    call ByteFill
    ld hl, wOTPartyDataEnd
    ld bc, wPlayerID - 9 - wOTPartyDataEnd
    call ByteFill
    inc a
    ldh [hCGB], a
    ldh [hSystemBooted], a
    call ClearVRAM
    call ClearSprites
    ld a, BK_WriteOAMDMACodeToHRAM
    rst $10
    call WriteOAMDMACodeToHRAM
    xor a
    ldh [rP1], a
    ld a, STAT_MODE_0
    ldh [rSTAT], a
    ld a, SCREEN_HEIGHT_PX
    ldh [hWY], a
    ldh [rWY], a
    ld a, 7
    ldh [hWX], a
    ldh [rWX], a
    ld a, %11100011
    ldh [rLCDC], a
    ld a, $ff
    ldh [hSerialConnectionStatus], a
    far InitCGBPals
    ld a, HIGH($9c00)
    ldh [hBGMapAddress + 1], a
    far StartClock
    call NormalSpeed
    xor a
    ldh [rIF], a
    ld a, IE_DEFAULT
    ldh [rIE], a
    ei
    call DelayFrame
    call InitSound
    ld a, TEXT_DELAY_MED
    ld [wOptions], a
    ld a, 1 << FAST_TEXT_DELAY_F
    ld [wTextboxFlags], a
    ; the way in had filled bag and party with nonsense
    xor a
    ld hl, wPartyCount
    ld [hli], a
    ld [hl], $ff
    ld hl, wNumItems
    ld [hli], a
    ld [hl], $ff
    ld [wRuinsOfAlphResearchCenterSceneID], a
    ld [wPrevLandmark], a
    ld hl, wEventFlags + (EVENT_RUINS_OF_ALPH_RESEARCH_CENTER_SCIENTIST >> 3)
    res EVENT_RUINS_OF_ALPH_RESEARCH_CENTER_SCIENTIST & 7, [hl]
    ld a, $ff
    ld [wDefaultSpawnpoint], a
    ld hl, wMapGroup                  ; group, number, y, x
    ld a, GROUP_RUINS_OF_ALPH_RESEARCH_CENTER
    ld [hli], a
    ld a, MAP_RUINS_OF_ALPH_RESEARCH_CENTER
    ld [hli], a
    ld a, START_Y
    ld [hli], a
    ld [hl], START_X
    ld hl, wGameTimerPaused
    set 0, [hl]
    ld a, MAPSETUP_WARP
    ldh [hMapEntryMethod], a
    far StartMap                      ; loads the room, fades it in
    ; now that the map buffer has settled, the words can move in beside it
    ld hl, $d000                      ; (they waited in bank 3)
    ld de, TEXT_AT
    ld bc, TextEnd - TextStart
    ld a, 3
    call FarCopyWRAM
    ld hl, wMap1Object + MAPOBJECT_SCRIPT_POINTER   ; what they say if she talks to them afterwards
    ld de, Talk1
    call .ptr
    ld hl, wMap2Object + MAPOBJECT_SCRIPT_POINTER
    ld de, Talk2
    call .ptr
    ld hl, wMap3Object + MAPOBJECT_SCRIPT_POINTER
    ld de, Talk3
    call .ptr
    ld hl, wMapReentryScriptQueueFlag
    ld a, 1
    ld [hli], a
    ld [hli], a                       ; bank 1: any will do, the script is in RAM
    ld a, LOW(Scene)
    ld [hli], a
    ld [hl], HIGH(Scene)
    ld a, BK_OverworldLoop
    ld hl, OverworldLoop + 4          ; past the "start map" reset
    rst $08
    jp $0100
.ptr
    ld a, e
    ld [hli], a
    ld [hl], d
    ret
EpiEnd::
ENDL

SECTION "txt", ROM0[$0400]
LOAD "epilogue words", WRAM0[TEXT_AT]
TextStart::
Scene:
    pause 24
    showemote EMOTE_SLEEP, PLAYER, 70
    applymovement PLAYER, Pirouette   ; still dancing in her sleep
    showemote EMOTE_SHOCK, OBJ1, 24
    turnobject OBJ1, DOWN
    pause 8
    turnobject PLAYER, UP
    opentext
    writetext T1
    waitbutton
    closetext
    turnobject OBJ3, RIGHT
    applymovement OBJ2, Walk2
    opentext
    writetext T2
    waitbutton
    closetext
    playmusic MUSIC_RUINS_OF_ALPH_RADIO
    pause 80
    opentext
    writetext T3
    waitbutton
    closetext
    special RestartMapMusic
    turnobject OBJ3, UP
    playsound SFX_BOOT_PC
    waitsfx
    pause 10
    showemote EMOTE_SHOCK, OBJ3, 20
    turnobject OBJ3, RIGHT
    opentext
    writetext T4
    waitbutton
    closetext
    opentext
    writetext T5
    yesorno
    iffalse .no
    writetext T6
    sjump .on
.no writetext T7
.on waitbutton
    closetext
    pause 16
    opentext
    writetext T8
    waitbutton
    closetext
    pause 40
    showemote EMOTE_QUESTION, OBJ2, 30
    opentext
    writetext T9
    waitbutton
    closetext
    end
Talk1:
    jumptextfaceplayer T10
Talk2:
    jumptextfaceplayer T9
Talk3:
    jumptextfaceplayer T11
Walk2:
    slow_step DOWN
    slow_step DOWN
    step_end
Pirouette:
    REPT 3
    turn_head LEFT
    step_sleep 5
    turn_head UP
    step_sleep 5
    turn_head RIGHT
    step_sleep 5
    turn_head DOWN
    step_sleep 5
    ENDR
    step_sleep 16
    step_end
T1: text "CLARA! You're"
    line "awake!"
    para "You did not blink"
    line "for {d:MIN} minutes!"
    done
T2: text "The signal from"
    line "the RUINS stopped"
    cont "just now. Listen…"
    done
T3: text "All night long,"
    line "every UNOWN on the"
    cont "walls was dancing!"
    done
T4: text "I read the walls"
    line "again. They don't"
    cont "say ESCAPE."
    para "It's a score! For"
    line "a full orchestra!"
    para "THE NUTCRACKER,"
    line "by one P.I."
    cont "TCHAIKOVSKY."
    para "Written in A, B,"
    line "START and SELECT!"
    done
T5: text "<PLAYER>, did you"
    line "dream of snow and"
    cont "sugar plums?"
    done
T6: text "So did every last"
    line "UNOWN down there."
    done
T7: text "Then why are there"
    line "petals on you?"
    done
T8: text "We had it wrong."
    para "The UNOWN do not"
    line "want to be read."
    para "They want to be"
    line "heard."
    done
T9: text "Is TCHAIKOVSKY a"
    line "GYM LEADER?"
    done
T10: text "411,463 buttons a"
    line "second… No one has"
    cont "fingers like that."
    done
T11: text "Same time next"
    line "DECEMBER?"
    done
TextEnd::
ENDL
