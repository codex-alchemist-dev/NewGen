#!/bin/bash
# usage: flow.sh TOP VERILOG UTIL CLKPORT
set -e
TOP=$1; V=$2; UTIL=${3:-40}; CLK=${4:-clk}
P=/opt/mamba/envs/eda/share/pdk/sky130A/libs.ref/sky130_fd_sc_hd
LIB=$P/lib/sky130_fd_sc_hd__tt_025C_1v80.lib
mkdir -p $TOP && cd $TOP
cat > synth.ys <<EOS
read_verilog $V
synth -top $TOP -flatten
dfflibmap -liberty $LIB
abc -liberty $LIB
setundef -zero
splitnets
opt_clean -purge
hilomap -hicell sky130_fd_sc_hd__conb_1 HI -locell sky130_fd_sc_hd__conb_1 LO
insbuf -buf sky130_fd_sc_hd__buf_2 A X
stat -liberty $LIB
write_verilog -noattr ${TOP}_netlist.v
EOS
/opt/mamba/envs/eda/bin/yosys -q -l yosys.log synth.ys
cat > pnr.tcl <<EOS
read_lef $P/techlef/sky130_fd_sc_hd__nom.tlef
read_lef $P/lef/sky130_fd_sc_hd.lef
read_liberty $LIB
read_verilog ${TOP}_netlist.v
link_design $TOP
create_clock -name clk -period 20 [get_ports $CLK]
initialize_floorplan -utilization $UTIL -aspect_ratio 1 -core_space 12 -site unithd
make_tracks
tapcell -distance 14 -tapcell_master sky130_fd_sc_hd__tapvpwrvgnd_1
add_global_connection -net VDD -pin_pattern {^VPWR$} -power
add_global_connection -net VDD -pin_pattern {^VPB$} -power
add_global_connection -net VSS -pin_pattern {^VGND$} -ground
add_global_connection -net VSS -pin_pattern {^VNB$} -ground
set_voltage_domain -name CORE -power VDD -ground VSS
define_pdn_grid -name core
add_pdn_stripe -grid core -layer met1 -width 0.48 -followpins
add_pdn_stripe -grid core -layer met4 -width 1.6 -pitch 27.14 -offset 13.57
add_pdn_stripe -grid core -layer met5 -width 1.6 -pitch 27.2 -offset 13.6
add_pdn_connect -grid core -layers {met1 met4}
add_pdn_connect -grid core -layers {met4 met5}
pdngen
place_pins -hor_layers met3 -ver_layers met2
global_placement -density [expr $UTIL/100.0 + 0.1]
detailed_placement
check_placement
report_design_area
write_def ${TOP}_placed.def
set_routing_layers -signal met1-met5
global_route
set_thread_count 2
detailed_route -output_drc route_drc.rpt
write_def ${TOP}_routed.def
EOS
timeout 5400 /opt/mamba/envs/eda/bin/openroad -no_init -exit pnr.tcl > openroad.log 2>&1
echo "FLOW DONE $TOP"
