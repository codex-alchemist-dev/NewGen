# PSM tile V2: round 4 (boot and resume charts, idle power push)

Status: round 4, every item PROPOSED. Nothing here is decided; Francis decides. V1 points are kept: dual root of trust (EGP + Pluton), CSME 2.0 on its own power domain "remaining active even during suspend, hibernate, or standby", TDT on the PSM tile, HWTD gates and power-cuts everything, and the PSM may only request throttling.
Figure key: GIVEN = V1 or a decided V2 doc. CALC = derived here (inputs stated). EST = engineering estimate, not synthesised or measured.

Charts: `round4-cold-boot.png`, `round4-resume.png`. Script: `round4_timeline.py` (matplotlib; every step time is in the script, so the charts can be redrawn when a step changes).

---

## 1. Cold boot chart

![Cold boot](round4-cold-boot.png)

Measured from power applied at the PSM rail (T0). Steps come from round 3 §3.1 (EST each).

| Milestone | Time from T0 | What it means |
|---|---|---|
| LP Island running (first instruction) | **≈10.9 ms** (CALC) | PSM chain done: regulator, reset, OTP, self-tests, entropy, key unwrap, firmware read and hash, LMS verify, HWTD start, LP Island start |
| First keypress accepted | **≈11.0 ms** (CALC) | Built-in I3C keyboard; the I/O tile and I3C bus come up in parallel (0.12 ms) and only wait for the LP Island. A USB keyboard adds its enumeration time on top. |
| First pixel | **≈11.9 ms** (CALC) | Display tile + iDP training (≤1.0 ms) after the LP Island; the NewGen panel powers on from T0 in parallel (≤5 ms), so it is ready before the link. |

The longest step is the firmware read: ~4 MB over xSPI at 400 MB/s, hashed as it streams (10.0 ms). Everything else in the PSM chain adds up to under 1 ms.

**Fast-Fetch option (PROPOSED):** an 800 MB/s octal-DDR xSPI part halves the read to 5.0 ms (CALC), so the LP Island runs at ≈5.9 ms, keypress accepted at ≈6.0 ms and first pixel at ≈6.9 ms. Cost: a faster flash part on the board; no change on the tile.

## 2. Resume chart, and what "resume ≤0.1 ms" is measured to

![Resume](round4-resume.png)

**Definition (PROPOSED for the docs):** "resume ≤0.1 ms" is measured **from the wake event reaching the I/O tile to the first instruction of the restored LPE core**. It does not include the device poll before the I/O tile (outside the budget by the IO-7 ruling), and it does not include the panel.

| Milestone | Time from the wake event at the I/O tile | Steps |
|---|---|---|
| Resumed (LPE core first instruction) | **≈71 µs** (CALC) | Wake detect 1 µs + HWTD 0.1 µs + LP regulator ramp 20 µs + LPE state restore 50 µs. The cached-measurement HMAC check (5 µs) runs during the regulator ramp, so it adds nothing. |
| Key accepted (OS input handler has it) | **≈80 µs** (CALC) | + 9 µs key-to-handler on the awake core (X3b) |
| First scan line | **≈116 µs** (CALC) | Display Deep wake 115 µs, started by the same wake pulse in parallel. Hot standby gives ≈40 µs. |

Third-party panels: a PSR-class or eDP panel without the NewGen Hot-Standby TCON takes about one frame to show the first line (Display tile V2). The 0.1 ms resume figure still holds; only the pixel time changes.

The Echo Lane (I/O round 4, X3c) can put a typed glyph on screen before the LPE core is even restored, because 2DKR draws it without a core wake.

## 3. Idle push: PSM from ~6 mW toward ≤2 mW (PROPOSED)

The hub idle ledger (PR 561) carries the PSM at ~6 mW. The target is ≤2 mW while keeping V1's always-on behaviour: CSME on its own power domain, reachable for wake-on-LAN, remote diagnostics and out-of-band channels during suspend, hibernate and standby.

### 3.1 Why not "PSM on the 0.2 V floor"
The 0.2 V retention floor belongs to 06E (Inversa, the 0.2 V assist SRAM cell). The PSM is a 14A-E tile in V1 (0.70 V nominal, Ioff 100 nA/µm target). Moving the PSM onto 06E would change V1's node for the tile, so it is **not proposed**. The push below stays on 14A-E.

### 3.2 Split the always-on part into a keeper and a parked CSME
| Block | State in standby | Power (EST, 45 °C) | Wake latency |
|---|---|---|---|
| **Keeper** (new, HVT 14A-E cells on their own tiny rail): RTC, wake comparators, tamper sensors, 4 KB key SRAM in retention | Always running | RTC ~1 µW; comparators ~10 µW; tamper sense ~20 µW; key SRAM ~0.15 µW → **≈0.03 mW** | Not applicable (always on) |
| **CSME 2.0** | Clock-stopped, SRAM in retention, power domain kept up | Retention of ~512 KB working SRAM + leakage of gated logic: **≤0.3 mW** | **≤200 µs** to first CSME instruction on a wake-on-LAN or Wi-Fi pattern match |
| **EGP + Pluton cores** | Power-cut by HWTD; keys kept in the keeper SRAM; cached measurements kept under HMAC | ~0 | Restored as part of resume (≤71 µs path above) |
| **TDT** | Off; no software runs in standby, so there is nothing to watch | 0 | Back with the OS |
| **Total PSM standby** | | **≤0.5 mW** (CALC from EST) | |

The packet match that wakes the CSME happens in the Killer S1 and 10GbE MACs, which already filter wake patterns; their cost is in the Killer ledger (Killer round 4).

### 3.3 Reading of V1 to check with Francis
V1 says CSME is "remaining active even during suspend, hibernate, or standby". This push reads "active" as **power domain up and reachable within ≤200 µs**, not a running clock. Out-of-band channels stay available; the first OOB packet sees ≤0.2 ms of added latency. If Francis reads "active" as always clocked, the CSME line goes back to its current share and the PSM total is ~2–3 mW (EST) instead of ≤0.5 mW.
