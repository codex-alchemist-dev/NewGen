# SoRT V2 round 11 (rev 3.2) runs. x1 = default scenes, x3 = about 3x the zones (rooms 28x21, museum 10x7 halls, urban 17x17 blocks).
cc -O2 -o trace5 trace5.c -lm
cc -O2 -DRXN=28 -DRZN=21 -DMX=10 -DMZ=7 -DUN=17 -o trace5x3 trace5.c -lm
# (a) echograms, 16 bounces, full traversal with inside/outside tags
for sc in 0 1 2 3 4; do fv=0; [ $sc = 4 ] && fv=1; ECHO=1 ECHOF=echo/echo_s$sc.txt NODEB=48 QB=6 ./trace5 100000 3 16 2 1 1 4 64 64 1 $sc 0.12 1 0 4 $fv; done
(cd echo && python3 ../hz_err.py echo_s0.txt echo_s1.txt echo_s2.txt echo_s3.txt echo_s4.txt) > round11_horizon_error.out
# (b) 4 MB S5 at 1x and 3x, full (f) and Neighbourhood-bounded N=15 (b)
for sc in 0 1 2; do NODEB=48 QB=6 ASTKB=4096 NL=32 ./trace5 198000 4 3 2 1 1 4 64 64 1 $sc 0.12 1 0 4 0
  NODEB=48 QB=6 ASTKB=4096 NL=32 ./trace5x3 198000 4 3 2 1 1 4 64 64 1 $sc 0.12 1 0 4 0
  HZCLIP=1 HZEND=2 NODEB=48 QB=6 ASTKB=4096 NL=32 ./trace5x3 198000 4 3 2 1 1 4 64 64 1 $sc 0.12 1 0 4 0; done
HZCLIP=1 HZEND=1 NODEB=48 QB=6 ASTKB=4096 NL=32 ./trace5x3 198000 4 3 2 1 1 4 64 64 1 2 0.12 1 0 4 0
# ---- round 12 ----
# 5 listener positions per scene (echo_pos/positions.txt: scene, name, x, z, y); probe rays = 1 in 64 listener rays (PROBE)
cat echo_pos/positions.txt | xargs -P 5 -L 1 sh -c 'fv=0; [ $0 = 4 ] && fv=1; ECHO=1 ECHOF=echo_pos/echo_s$0_$1.txt LX=$2 LZ=$3 LY=$4 NODEB=48 QB=6 ./trace5 100000 3 16 2 1 1 4 64 64 1 $0 0.12 1 0 4 $fv'
python3 hz_pos.py echo_pos > round12_positions.out
# 3x urban with the listener on a street (the round-11 default point (351,351) is inside a building at UN=17)
for hz in 0 2 1; do HZCLIP=1 HZEND=$hz LX=372 LZ=372 NODEB=48 QB=6 ASTKB=4096 NL=32 ./trace5x3 198000 4 3 2 1 1 4 64 64 1 2 0.12 1 0 4 0; done
# 5x scenes (rooms 36x27, museum 13x9, urban 22x22)
cc -O2 -DRXN=36 -DRZN=27 -DMX=13 -DMZ=9 -DUN=22 -o trace5x5 trace5.c -lm
for sc in 0 1 2; do for hz in 2 1; do HZCLIP=1 HZEND=$hz NODEB=48 QB=6 ASTKB=4096 NL=32 ./trace5x5 198000 4 3 2 1 1 4 64 64 1 $sc 0.12 1 0 4 0; done; done
# ---- round 13: A7 (probe-driven resident set) and probe averaging window ----
# PROBE=64 / 8 / 4 = 1 in 64 probe rays averaged over 2 / 16 / 32 blocks (sample-count equivalent)
for PR in 64 8 4; do mkdir -p echo_a7_$PR; cat echo_pos/positions.txt | PR=$PR xargs -P 5 -L 1 sh -c 'fv=0; [ $0 = 4 ] && fv=1; ECHO=1 A7=1 PROBE=$PR ECHOF=echo_a7_$PR/echo_s$0_$1.txt LX=$2 LZ=$3 LY=$4 NODEB=48 QB=6 ./trace5 100000 3 16 2 1 1 4 64 64 1 $0 0.12 1 0 4 $fv'; done
PROBE=4 python3 hz_tail.py echo_a7_4 > round13_a7_tails.out
# A7 traversal cost (clean cache statistics): A7COST=1
ECHO=1 A7=1 A7COST=1 PROBE=4 HZCLIP=1 HZEND=2 LX=3.0 LZ=2.5 NODEB=48 QB=6 ASTKB=4096 NL=32 ./trace5 198000 4 3 2 1 1 4 64 64 1 0 0.12 1 0 4 0
