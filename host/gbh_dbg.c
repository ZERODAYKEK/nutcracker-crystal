// read-only look at emulator internals, used to calibrate the player's timing (never by a run)
#include "Core/gb.h"
uint32_t dbg_state(GB_gameboy_t *gb) {
    return gb->vram_write_blocked | gb->cgb_palettes_blocked << 1 | (gb->io_registers[GB_IO_STAT] & 3) << 2 | gb->io_registers[GB_IO_LY] << 4
         | (gb->apu.wave_channel.current_sample_index & 31) << 12 | (uint32_t)(gb->apu.wave_channel.sample_countdown & 0x7FF) << 17 | (uint32_t)gb->apu.is_active[GB_WAVE] << 28;
}
