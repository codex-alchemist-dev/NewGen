#!/bin/bash
export OMP_NUM_THREADS=4
PW=/tmp/cer/qesrc/qe-6.7/PW/src/pw.x
cd /tmp/cer/work
until grep -q HOST_PDOS_DONE /tmp/cer/work/queue3.log 2>/dev/null; do sleep 20; done
for n in ref_Al2O3_60 ref_FeO ref_NiO ref_TiO2_vc; do
  $PW -in $n.in > $n.out 2>&1
  echo "$n done rc=$?" >> /tmp/cer/work/queue4.log
done
echo REFS_DONE >> /tmp/cer/work/queue4.log
