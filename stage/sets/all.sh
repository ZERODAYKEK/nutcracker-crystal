#!/bin/sh
cd "$(dirname "$0")"
for x in "$@"; do set -- $(echo $x | tr ':' ' '); python3 $1.py $2 2>&1 | grep -E "mean|Error|error|line|Trace"; done
