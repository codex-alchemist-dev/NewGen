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
