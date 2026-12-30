; The Nutcracker -- Game Boy Color streaming player, delivered entirely through the joypad.
; Written for this run. Picture, sound and even this program arrive as button states.
;
;   stage 1  a letter ("THE NUTCRACKER") that jumps into the game's joypad routine, so that each poll runs one opcode
;   stage 2  23 bytes typed that way: a loader that turns two button states into one byte
;   stage 3  this file: Monitor (loads blocks, runs them), then Player
;
; P1 is left with both rows selected, so a read is %1100nnnn, n = the four button lines (A/Right B/Left Select/Up Start/Down).

DEF TileBuf EQU $C000                 ; 96-byte staging buffer for tile DMA
DEF WAVE_PERIOD EQU 57                ; 2097152/57 = 36792 samples per second, 4 per LCD line

MACRO getb                            ; A = next byte (6 cycles)
    ld a, [hl]
    swap a
    xor [hl]
ENDM

SECTION "image", ROM0[0]
LOAD "monitor", WRAM0[$C800]
Boot::
    ld sp, $cfe0
    xor a
    ldh [$ff26], a                      ; sound off
    getb
    ld b, a                           ; frames in the fade-out of the game's screen
.fade
    ldh a, [$ff44]
    cp 144
    jr nz, .fade
    ld a, $80
    ldh [$ff68], a
    ldh [$ff6a], a
    ld c, $69
    call Pal64
    ld c, $6b
    call Pal64
.leave
    ldh a, [$ff44]
    cp 144
    jr z, .leave
    dec b
    jr nz, .fade
    ; the screen is black: go to double speed
    xor a
    ldh [$ffff], a                      ; no interrupts
    ldh [$ff0f], a
    ld a, $30
    ldh [$ff00], a                      ; release both rows, or STOP would see a held button
    ld a, 1
    ldh [$ff4d], a
    stop
    xor a
    ldh [$ff00], a
Monitor::                             ; blocks: bank, dest lo, dest hi, len lo, len hi, data...   bank $ff = jump to dest
    ld hl, $ff00
    getb
    cp $ff
    jr z, .go
    ldh [$ff70], a
    getb
    ld e, a
    getb
    ld d, a
    getb
    ld c, a
    getb
    ld b, a
.copy
    getb
    ld [de], a
    inc de
    dec bc
    ld a, b
    or c
    jr nz, .copy
    jr Monitor
.go
    getb
    ld e, a
    getb
    ld d, a
    push de
    ret
Pal64:
    ld d, 64
.l  getb
    ldh [c], a
    dec d
    jr nz, .l
    ret
BootEnd::
ENDL

SECTION "player image", ROM0[$1000]
LOAD "player", WRAMX[$d000], BANK[2]
Player::
    ; tile numbers never change: rows 0-8 use $8000+, rows 9-17 use $8c00+ through the other addressing mode.
    ; the back buffer lives in the other VRAM bank, so a page flip is one bit of LCDC.
    xor a
    ldh [$ff42], a
    ldh [$ff43], a
    ldh [$ff4f], a
    ld a, $91
    ld [$ff40], a
    ld hl, $9800
    call Map
    ld hl, $9c00
    call Map
    ; sound: wave channel only, both speakers
    ld a, $80
    ldh [$ff26], a
    ld a, $44
    ldh [$ff25], a
    ld a, $77
    ldh [$ff24], a
    ld a, $80
    ldh [$ff1a], a
    ld a, $20
    ldh [$ff1c], a
    ld a, LOW(2048 - WAVE_PERIOD)
    ldh [$ff1d], a
    ld a, $88
FOR I, 16
    ldh [$ff30 + I], a
ENDR
    ld a, HIGH(TileBuf)
    ldh [$ff51], a
    xor a
    ldh [$ff52], a
    ld hl, $ff00
    ld de, TileBuf
REPT 6                                ; read-ahead for the first tile
    getb
    ld [de], a
    inc e
ENDR
    ; line up with the LCD to the cycle: sleep until vblank begins, then count
    xor a
    ldh [$ff0f], a
    ld a, 1
    ldh [$ffff], a
    halt
    nop
    xor a
    ldh [$ffff], a
    ldh [$ff0f], a
    ld bc, SYNC_A
    call Delay
REPT FINE_A
    nop
ENDR
    ld a, $80 | HIGH(2048 - WAVE_PERIOD)
    ldh [$ff1e], a                      ; start the wave channel at a known cycle
    ld bc, SYNC_B
    call Delay
REPT FINE_B
    nop
ENDR
    ld b, 18
    ld c, $24
    jp RowLoop

Delay:                                ; 7 * BC + a small constant
    dec bc
    ld a, b
    or c
    jr nz, Delay
    nop
    ret

Map:                                  ; HL = map. 18 rows of 20 tile numbers, written in vblank
    ld c, 0
    ld b, 18
.row
    ld a, b
    cp 9
    jr nz, .w
    ld c, $c0                         ; lower half starts at $8c00
.w  ldh a, [$ff44]
    cp 144
    jr c, .w
    cp 152
    jr nc, .w
    ld e, 20
.c  ld a, c
    ld [hl+], a
    inc c
    dec e
    jr nz, .c
    ld de, 12
    add hl, de
    dec b
    jr nz, .row
    ret

Exit:
    jp Monitor

INCLUDE "player.inc"
PlayerEnd::
ENDL
