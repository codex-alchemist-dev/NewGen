set P /opt/mamba/envs/eda/share/pdk/sky130A/libs.ref/sky130_fd_sc_hd
read_lef $P/techlef/sky130_fd_sc_hd__nom.tlef
read_lef $P/lef/sky130_fd_sc_hd.lef
read_liberty $P/lib/sky130_fd_sc_hd__tt_025C_1v80.lib
read_verilog mac4_netlist.v
link_design mac4
create_clock -name clk -period 10 [get_ports clk]
initialize_floorplan -utilization 45 -aspect_ratio 1 -core_space 5 -site unithd
make_tracks
place_pins -hor_layers met3 -ver_layers met2
global_placement -density 0.6
detailed_placement
check_placement
report_design_area
report_checks -path_delay max -format end > timing.rpt
global_route
write_def mac4_placed.def
set_thread_count 3
detailed_route -output_drc route_drc.rpt
write_def mac4_routed.def
