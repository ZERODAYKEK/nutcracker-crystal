#!/bin/sh
cd "$(dirname "$0")" && gcc -O3 -march=native -ffast-math -fno-finite-math-only -shared -fPIC -o build/librast.so rast.c -lm
gcc -O3 -march=native -ffast-math -shared -fPIC -o build/libpic.so pic.c -lm
