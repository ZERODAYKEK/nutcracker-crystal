#!/bin/bash
# usage: build.sh  -> ../build/monitor.bin, ../build/player.bin, ../build/player.sym
set -e; cd "$(dirname "$0")"; export PATH="${RGBDS:-/usr/local/bin}:$PATH"
python3 gen_player.py > ../build/sched.txt
rgbasm -DSYNC_A=${SYNC_A:-114} -DFINE_A=${FINE_A:-9} -DSYNC_B=${SYNC_B:-188} -DFINE_B=${FINE_B:-3} -o ../build/player.o player.asm
rgblink -o ../build/player.gb -n ../build/player.sym ../build/player.o
python3 - <<'PY'
import re
b=open('../build/player.gb','rb').read(); s={}
for l in open('../build/player.sym'):
    m=re.match(r'([0-9a-f]+):([0-9a-f]+) (\S+)',l)
    if m: s[m[3]]=int(m[2],16)
open('../build/monitor.bin','wb').write(b[0:s['BootEnd']-0xc800]); open('../build/player.bin','wb').write(b[0x1000:0x1000+s['PlayerEnd']-0xd000])
print('monitor',s['BootEnd']-0xc800,'player',s['PlayerEnd']-0xd000)
PY
