"""Round 8: chip-side input-to-photon latency, typing / scroll / drag.
Paths: Druid composition (V1 SKU fallback, DWM-style), V1 2DKR, V2 2DKR (K7 + inline compose + V1 Refresh On Demand).
Chip-side = from the HID report reaching the chip to the changed row lighting. Keyboard/mouse internals excluded.
All times ms. Averages over a uniformly random input time and a mid-screen target row."""

POLL     = 0.5     # 1 kHz USB HID poll, average wait (same for every path)
OS_IN    = 0.3     # OS input stack to the app (assumption; same where the OS is in the loop)
APP_TYPE = 1.0     # text app handles a keystroke and issues the glyph run (assumption, same for all paths)
APP_MOVE = 1.0     # app/OS handles a scroll or drag step when it is in the loop
DIRECT   = 0.1     # direct input path budget; V1 I/O tile: display tunnels "guaranteed latency <100 us" (bound reused, part of K7)
LEAD     = 0.031   # V2 inline-compose lead, worst K6 case (7-31 us, round 2)
V1_COMP  = 0.3     # V1 hero stat "<0.3ms Frame Latency - Desktop composition"
DRUID_C  = 0.5     # Druid compose of 4 layers at 4K (assumption; fits inside a frame at every rate below)

def paths(hz):
    T = 1000.0/hz
    r = {}
    # Druid, compositor model: wait for next compositor tick (T/2), compose, present at the following vblank (+T), scan to mid row (T/2)
    druid_tail = T/2 + T + T/2
    r['Druid composition'] = dict(
        typing = POLL+OS_IN+APP_TYPE+druid_tail,
        scroll = POLL+OS_IN+APP_MOVE+druid_tail,
        drag   = POLL+OS_IN+APP_MOVE+druid_tail)
    # V1 2DKR: compose within 0.3 ms of submit, present at next vblank (avg T/2), scan to mid row (T/2)
    v1_tail = V1_COMP + T/2 + T/2
    r['V1 2DKR'] = dict(
        typing = POLL+OS_IN+APP_TYPE+v1_tail,
        scroll = POLL+OS_IN+APP_MOVE+v1_tail,
        drag   = POLL+OS_IN+APP_MOVE+v1_tail)
    # V2 2DKR: typing still goes through the app; glyph lands via the cache (<10 us) and is composed one lead ahead.
    # Panel idle at 0 Hz (V1 Refresh On Demand) -> a scan starts on demand, mid row at T/2.
    # Scroll / drag: K7 reads the delta over the direct input path, moves the layer offset; tear-free latch at the next scan start.
    #   idle panel: scan starts now -> T/2 to mid row.  panel already scanning (continuous scroll): + avg T/2 to next start.
    r['V2 2DKR'] = dict(
        typing = POLL+OS_IN+APP_TYPE+0.01+LEAD+T/2,
        scroll = POLL+DIRECT+LEAD+T/2+T/2,
        drag   = POLL+DIRECT+LEAD+T/2+T/2)
    return r

rates = [60,120,240,1000]
print("Chip-side input-to-photon, ms (1 kHz HID poll)")
for task in ['typing','scroll','drag']:
    print(f"\n{task}")
    print("path".ljust(20)+"".join(f"{h:>8} Hz" for h in rates))
    for p in ['Druid composition','V1 2DKR','V2 2DKR']:
        print(p.ljust(20)+"".join(f"{paths(h)[p][task]:>11.2f}" for h in rates))
# cursor plane: direct + lead + scan to cursor row; idle panel, region update
for h in rates:
    T=1000/h
    print(f"cursor plane {h} Hz: {POLL+DIRECT+LEAD+T/2:.2f} ms (scan to mid row), {POLL+DIRECT+LEAD:.2f} ms floor before scan")
# 8 kHz poll variant
print("\n8 kHz poll lowers every row by", 0.5-0.0625, "ms")
