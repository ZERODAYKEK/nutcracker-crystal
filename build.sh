#!/bin/sh
# builds the deterministic host from a SameBoy checkout (SAMEBOY=/path/to/SameBoy)
set -e
HERE=$(cd "$(dirname "$0")" && pwd); SB=${SAMEBOY:-$HERE/ext/SameBoy}; mkdir -p "$HERE/build/obj"; cd "$SB"
FL="-O3 -march=native -ffast-math -DNDEBUG -fPIC -std=gnu11 -D_GNU_SOURCE -DGB_VERSION=\"1.0.5\" -DGB_COPYRIGHT_YEAR=\"2026\" -DGB_DISABLE_REWIND -DGB_DISABLE_DEBUGGER -DGB_DISABLE_CHEATS -DGB_DISABLE_CHEAT_SEARCH -I. -D_USE_MATH_DEFINES -w"
for f in Core/*.c; do b=$(basename $f .c); case $b in rewind|debugger|sm83_disassembler|symbol_hash|cheat_search|cheats) continue;; esac
  [ -f "$HERE/build/obj/$b.o" ] || gcc $FL -DGB_INTERNAL -c $f -o "$HERE/build/obj/$b.o"; done
gcc $FL -c "$HERE/host/gbh.c" -o "$HERE/build/obj/gbh.o"
gcc $FL -DGB_INTERNAL -c "$HERE/host/gbh_dbg.c" -o "$HERE/build/obj/gbh_dbg.o"
gcc -shared -o "$HERE/build/libgbh.so" "$HERE"/build/obj/*.o -lm
# the sound encoder, the stage renderer and the picture encoder
gcc -O3 -march=native -ffast-math -shared -fPIC -o "$HERE/build/libenc.so" "$HERE/audio/enc.c" -lm
mkdir -p "$HERE/stage/build"; sh "$HERE/stage/build.sh"
