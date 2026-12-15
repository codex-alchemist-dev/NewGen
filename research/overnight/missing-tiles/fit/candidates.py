"""All 26 missing-tile candidates as fp.py-style parts, sized with the SAME node table and SRAM rule as the
locked X9 floorplan model (tiles_x9.json, read-only copy). Logic anchors are my estimates (labelled), not measured."""
import json, sys, os
sys.path.insert(0, '/tmp/fp'); import fp
cfg = json.load(open('/tmp/fp/tiles_x9.json'))
# host: 'new' = own tile; else folded into an existing tile id. power W: (176 W profile, 2 kW profile). lat = latency budget.
C = {
 'A4': dict(name='Integrated power delivery (vertical VR layer)', node='14A-E', host='base layer', parts=[], w=(9,106),
           lat='load-step response <1 µs (pre-charged by HWTD schedule); DVFS setpoint change ~1 µs', note='not a tile: 600-2,400 mm2 under tiles; watts = conversion loss at 95%'),
 'B1': dict(name='Hardware memory tagging', node='04A', host='compute (+all cores)', parts=[dict(what='tag check in LSUs, ~1.5% core logic', logic_mm2=0.6, anchor='04A')], w=(1,4),
           lat='0 added cycles async; tag fetch hidden (tags ride with the line, AmpereOne)', note='tags in ECC bits: 0 capacity'),
 'C1': dict(name='LLM context engine (KV manager)', node='06E', host='kachekore', parts=[dict(what='allocator, quantisers, evictors (est.)', logic_mm2=3, anchor='N3B'), dict(what='page tables / score SRAM', sram_MB=4)], w=(0.5,2),
           lat='page lookup + quantise per token <1 µs vs 1-10 ms token time', note='locked B6c puts Kache on 06E'),
 'C2': dict(name='Post-quantum crypto engine', node='14A-E', host='psm', parts=[dict(what='NTT + Keccak core (est.)', logic_mm2=0.5, anchor='N4P'), dict(what='key/sig buffers', sram_MB=0.25)], w=(0.05,0.1),
           lat='ML-DSA-87 verify tens of µs at ~1 GHz; boot chain ~ms total', note=''),
 'A2': dict(name='Integrated sensor hub + micro-NPU', node='06E', host='lpisland', parts=[dict(what='sensor MCU + 2 micro-NPUs (est., Qualcomm-like)', logic_mm2=1.5, anchor='N4P'), dict(what='hub SRAM', sram_MB=4)], w=(0.0003,0.0003),
           lat='sample-to-event <1 ms; IMU batching 1-4 kHz', note='0.1-0.5 mW'),
 'A1': dict(name='Home tile: QAT+DSA+IAA+DLB complex', node='14A-E', host='new', parts=[dict(what='copy/compress/crypto/queue engines (est.)', logic_mm2=12, anchor='N4P'), dict(what='buffers', sram_MB=4)], w=(3,10),
           lat='ENQCMD submit <1 µs; copy at ~200 GB/s per complex', note='x2 on X9'),
 'A3': dict(name='Silicon lifecycle monitor (controller)', node='14A-E', host='psm', parts=[dict(what='scan/health controller (est.)', logic_mm2=1, anchor='N4P'), dict(what='health log', sram_MB=0.5)], w=(0.05,0.1),
           lat='margin agents read every ~1 ms; in-field scan ~10-100 ms per idle core', note='+~0.3% area in every tile for agents'),
 'C3': dict(name='Photonic external I/O chiplet (L200-class)', node='14A-E', host='new', parts=[dict(what='optical edge chiplet (est. 60 mm2)', fixed_mm2=60)], w=(2,128),
           lat='~ns SerDes + 5 ns/m fibre; UPI-class coherence', note='128 W = 64 Tbps at 2 pJ/bit, dock only'),
 'A7': dict(name='Vision & XR processing unit', node='06E', host='new', parts=[dict(what='CV engines + flow + vector DSP (est.)', logic_mm2=8, anchor='N4P'), dict(what='line buffers', sram_MB=8)], w=(1.5,2),
           lat='IMU→pose <0.5 ms at 1-4 kHz; camera→VIO <5 ms', note=''),
 'C5': dict(name='ZAM logic-layer PIM', node='DRAM', host='zam', parts=[], w=(0,40),
           lat='GEMV in-stack; no fabric hop', note='+~5 W per stack in decode (est.), duty-limited'),
 'C6': dict(name='GNSS triple-band + NB-NTN', node='14A-E', host='killers1', parts=[dict(what='GNSS + NTN baseband (est.)', logic_mm2=1.5, anchor='N4P'), dict(what='correlator SRAM', sram_MB=1)], w=(0.02,0.02),
           lat='TTFF hot <1 s; NTN text seconds', note=''),
 'B3': dict(name='Integrated NAND controller + per-file keys', node='14A-E', host='io', parts=[dict(what='flash ctrl + LDPC + AES-XTS (est.)', logic_mm2=6, anchor='N4P'), dict(what='FTL cache', sram_MB=4)], w=(1,2),
           lat='NAND read ~50 µs dominated by flash; controller <5 µs', note=''),
 'C7': dict(name='MRAM state retention (per tile)', node='14A-E', host='all tiles', parts=[dict(what='~20 tiles x 1 MB MRAM (cell ~0.5x SRAM area)', sram_MB=20, sram_cell=0.5)], w=(0,0),
           lat='save/restore ~10-100 µs per tile at power-cut', note='0 W retention'),
 'B4': dict(name='UWB + Thread + NFC radios', node='14A-E', host='killers1', parts=[dict(what='UWB/15.4/NFC basebands (est.)', logic_mm2=3, anchor='N4P')], w=(0.05,0.05),
           lat='UWB ranging ~ms per exchange', note=''),
 'C8': dict(name='CGRA fabric tile', node='06E', host='new', parts=[dict(what='PE array (est.)', fixed_mm2=25)], w=(5,15),
           lat='reconfigure ~µs-ms; streaming per-cycle', note='top SKUs only'),
 'C9': dict(name='Wi-Fi 8 readiness', node='14A-E', host='killers1', parts=[dict(what='+10% baseband (est.)', logic_mm2=2, anchor='N4P')], w=(0.2,0.2), lat='same as Wi-Fi 7 MLO', note=''),
 'C10': dict(name='Neuromorphic event-vision core', node='06E', host='new', parts=[dict(what='~1/8 Loihi 2 (31 mm2 Intel 4 for 1M neurons) (est.)', logic_mm2=4, anchor='N4P')], w=(0.01,0.01),
           lat='event→decision <1 ms', note=''),
 'A8': dict(name='High-speed Ethernet / RDMA NIC', node='14A-E', host='io', parts=[dict(what='NIC + RDMA engines (est.)', logic_mm2=15, anchor='N4P'), dict(what='queues', sram_MB=8)], w=(2,8),
           lat='RDMA ~1-2 µs', note='PHYs proposed in 14A-E roster P8'),
 'A5': dict(name='DLB inside HWTD', node='06E', host='threaddirector', parts=[dict(what='queue manager (est.)', logic_mm2=1.5, anchor='N4P'), dict(what='queue SRAM', sram_MB=2)], w=(0.2,0.5),
           lat='enqueue/dequeue ~100 ns', note='locked B6c puts TD on 06E'),
 'C4': dict(name='CXL home agent', node='14A-E', host='memctrl', parts=[dict(what='CXL.mem agent (est.)', logic_mm2=2, anchor='N4P')], w=(0.5,2), lat='CXL load ~200-300 ns', note=''),
 'A9': dict(name='Camera privacy engine', node='06E', host='ipu', parts=[dict(what='secure camera path (est.)', logic_mm2=0.5, anchor='N4P')], w=(0.01,0.01), lat='per-frame gate', note=''),
 'B5': dict(name='iSIM', node='14A-E', host='psm', parts=[dict(what='SIM applet core (est.)', logic_mm2=0.3, anchor='N4P')], w=(0.001,0.001), lat='auth ms', note=''),
 'B6': dict(name='Haptic waveform engine', node='14A-E', host='klangkerne', parts=[dict(what='haptic DSP mode (est.)', logic_mm2=0.3, anchor='N4P')], w=(0.02,0.02), lat='<1 ms touch→click', note=''),
 'B9': dict(name='AMT over 5G', node='-', host='psm+killers1', parts=[], w=(0,0), lat='-', note='wiring/firmware only'),
 'C11': dict(name='Contactless health sensing', node='-', host='lpnpu', parts=[], w=(0,0), lat='breath/HR update ~1 s', note='models only'),
 'C13': dict(name='Photonic compute (moonshot)', node='-', host='foveros', parts=[], w=(0,0), lat='-', note='not sized'),
}
def area(c):
    if not c['parts'] or c['node'] in ('-', 'DRAM'): return 0.0
    t = dict(node=c['node'], parts=c['parts'], overhead=1.1)
    a, _ = fp.tile_area(t, {**cfg, 'min_tile_mm2': 0}); return a
if __name__ == '__main__':
    rows = []
    for k, c in C.items():
        a = area(c); rows.append((k, c, a))
        print(f"{k:4s} {c['name'][:44]:44s} {c['node']:6s} host={c['host'][:18]:18s} {a:7.2f} mm2  {c['w'][0]:>6g}/{c['w'][1]:<6g} W")
    json.dump({k: dict(name=c['name'], node=c['node'], host=c['host'], mm2=round(a, 2), w176=c['w'][0], w2k=c['w'][1], lat=c['lat'], note=c['note']) for k, c, a in rows},
              open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'candidates_sized.json'), 'w'), indent=1)
