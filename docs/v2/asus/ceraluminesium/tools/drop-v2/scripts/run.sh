#!/bin/bash
# usage: run.sh dir mode case tsf tend threads [gp]
D=/opt/sim/dv2/runs/$1; mkdir -p $D; cd $D
/opt/mamba/envs/fem/bin/python -c "
import sys; sys.path.insert(0,'/opt/sim/dv2/lib'); import model
model.build('$2','$3',$4,${7:-False},$5,'job')" > build.log 2>&1
S=$(date +%s); OMP_NUM_THREADS=$6 /opt/mamba/envs/ccx/bin/ccx job > ccx.log 2>&1; echo "rc=$? wall=$(( $(date +%s)-S ))" > DONE
