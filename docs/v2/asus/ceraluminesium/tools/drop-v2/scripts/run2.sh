#!/bin/bash
# usage: run2.sh dir mode case tsf tend threads gp
D=/opt/sim/dv2/runs/$1; rm -rf $D; mkdir -p $D; cd $D
/opt/mamba/envs/fem/bin/python -c "
import sys; sys.path.insert(0,'/opt/sim/dv2/lib'); import model
model.build('$2','$3',$4,$7,$5,'job',layer_ms={'SKIN':4.0,'L4':2.5,'L3':1.5})" > build.log 2>&1
S=$(date +%s); OMP_NUM_THREADS=$6 /opt/mamba/envs/ccx/bin/ccx job > ccx.log 2>&1; echo "rc=$? wall=$(( $(date +%s)-S ))" > DONE
