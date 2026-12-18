#!/bin/sh
# One trace4 run (rev 3 Atom study). Args: HZEND(1 = N=4, 2 = N=15) store_KB scene(0-4). Prints one line of hz_sweep.out.
# Build first: cc -O2 -o trace4 ../locality/trace4.c -lm   (run from this folder)
# Sweep used: for hz in 1 2; for st in 512 1024 2048 4096; for sc in 0..4 -> run_hz.sh hz st sc
fv=0; [ "$3" = 4 ] && fv=1
r=$(HZCLIP=1 HZEND=$1 NODEB=48 QB=6 ASTKB=$2 NL=32 ./trace4 198000 4 3 2 1 1 4 64 64 1 $3 0.12 1 0 4 $fv 2>/dev/null)
echo "scene=$3 folv=$fv $r"
