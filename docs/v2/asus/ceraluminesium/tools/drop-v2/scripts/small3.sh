#!/bin/bash
R=/opt/sim/dv2/lib/run.sh
$R eA_R1 edge A 400 100e-6 1
$R eB_R1 edge B 400 100e-6 1
$R eA_R2 edge A 145 100e-6 1
$R eA_R1g edge A 400 110e-6 1 True
for c in A B; do $R f${c}_R1 flat $c 400 120e-6 1; done
$R fA_R2 flat A 145 120e-6 1
$R fA_R1g flat A 400 120e-6 1 True
