"""Round 9: tear-free beam racing per tile (K1 tiles, 64 px).
A damage group (one app commit: glyph + caret, or a cursor move) joins the CURRENT scan if its top row is still
more than one inline-compose lead below the beam; otherwise it waits for the next scan. Analytic + Monte Carlo."""
import random
POLL, OS_IN, APP, GLYPH = 0.5, 0.3, 1.0, 0.01   # ms, same assumptions as round 8
LEAD_US = 31.0                                   # worst K6 lead (round 2)
TILE = 64                                        # K1 output tile height, lines

def analytic(hz):
    T = 1000/hz; l = (LEAD_US/1000)/T            # lead as a fraction of a frame
    # d = (tile_top - beam) mod 1 is uniform: wait d*T if d > l, else (d+1)*T  ->  E = T*(1/2 + l)
    race = T*(0.5 + l)
    latch = T/2 + T/2 + LEAD_US/1000             # round 8 rule on a panel already scanning: wait for next scan start, then scan to row
    miss = l                                     # probability the group falls in the lead window and slips one frame
    return T, race, latch, miss

def mc(hz, n=200000, lines=2160):
    T = 1000/hz; leadl = (LEAD_US/1000)/T*lines; s = 0.0
    for _ in range(n):
        b = random.random()*lines; y = random.random()*(lines-TILE)
        d = (y - b) % lines
        s += (d if d > leadl else d + lines)/lines*T
    return s/n

print("Typing on a panel that is already scanning (4K, 2160 lines)")
print(f"{'Hz':>6}{'frame ms':>10}{'latch at scan start':>22}{'per-tile race':>16}{'MC check':>10}{'miss %':>8}{'typing total':>14}{'was':>8}")
for hz in [60,120,240,1000]:
    T, race, latch, miss = analytic(hz)
    pre = POLL+OS_IN+APP+GLYPH
    print(f"{hz:>6}{T:>10.2f}{latch:>22.2f}{race:>16.2f}{mc(hz):>10.2f}{miss*100:>8.2f}{pre+race:>14.2f}{pre+latch:>8.2f}")
# idle panel (0 Hz, Refresh On Demand): round 8 already started a scan on demand -> T/2 + lead, unchanged by racing.
