#!/bin/bash
# usage: build_epi.sh [minutes] [x] [y]
set -e; cd "$(dirname "$0")"; export PATH="${RGBDS:-/usr/local/bin}:$PATH"; PC=${POKECRYSTAL:-../ext/pokecrystal}
rgbasm -I $PC/ -I . -DMINUTES=${1:-27} -DSTART_X=${2:-4} -DSTART_Y=${3:-6} -o ../build/epi.o epilogue.asm
rgblink -o ../build/epi.gb -n ../build/epi.sym ../build/epi.o
python3 - <<'PY'
import re
b=open('../build/epi.gb','rb').read(); s={}
for l in open('../build/epi.sym'):
    m=re.match(r'([0-9a-f]+):([0-9a-f]+) (\S+)',l)
    if m: s[m[3]]=int(m[2],16)
c=b[0:s['EpiEnd']-0xd26b]; t=b[0x400:0x400+s['TextEnd']-s['TextStart']]; open('../build/epi_code.bin','wb').write(c); open('../build/epi_text.bin','wb').write(t)
print('code',len(c),'of',0xd42c-0xd26b,'| words',len(t),'of',0xcd14-s['TextStart'])
PY
