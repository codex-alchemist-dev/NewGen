#!/bin/bash
export OMP_NUM_THREADS=4
PW=/tmp/cer/qesrc/qe-6.7/PW/src/pw.x
cd /tmp/cer/work
for n in sc_TiFe_pair sc_NiTi_pair sc_Fe3_site sc_Cr_site; do
  $PW -in $n.in > $n.out 2>&1
  echo "$n done rc=$?" >> /tmp/cer/work/queue3.log
done
$PW -in host_nscf.in > host_nscf.out 2>&1
/tmp/cer/qesrc/qe-6.7/PP/src/projwfc.x -in projwfc_host.in > projwfc_host.out 2>&1
echo HOST_PDOS_DONE >> /tmp/cer/work/queue3.log
