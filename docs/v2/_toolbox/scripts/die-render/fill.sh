#!/bin/bash
# fill.sh TOP : add decap/filler cells to the routed DEF (real dies have every row filled)
TOP=$1; P=/opt/mamba/envs/eda/share/pdk/sky130A/libs.ref/sky130_fd_sc_hd
cd /tmp/die/$TOP && cat > fill.tcl <<EOS
read_lef $P/techlef/sky130_fd_sc_hd__nom.tlef
read_lef $P/lef/sky130_fd_sc_hd.lef
read_def ${TOP}_routed.def
filler_placement {sky130_fd_sc_hd__decap_12 sky130_fd_sc_hd__decap_8 sky130_fd_sc_hd__decap_6 sky130_fd_sc_hd__decap_4 sky130_fd_sc_hd__decap_3 sky130_fd_sc_hd__fill_2 sky130_fd_sc_hd__fill_1}
write_def ${TOP}_filled.def
EOS
/opt/mamba/envs/eda/bin/openroad -no_init -exit fill.tcl > fill.log 2>&1; echo "fill $TOP rc $?"
