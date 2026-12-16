# Round 51: my items sized together with their tile-tech pairs

Research only, not V2. Everything is **proposed**; Francis decides. Script: `pairs.py` / `.out`. The tile-tech numbers are read from `research-overnight/tile-tech` (read-only): INDEX, dossiers 02, 04, 06 and 13-14, and the C15, C58 and C60 checks.

## 1. C1 (KV eviction + placement in Kache) with tile-tech K2 Kache Lanes and K6 compressed residency
- **Who owns what.** C1 decides which KV stays (keeps 20 %) and where it lives. K2 gives the KV lane its quota. K6 compresses everything else in Kache.
- **Quota.** C1 keeps 0.84 GB of 8B @128k KV in Kache (round 18):
  - On Core i500, Core Ultra and X9 (12 GB IGZO room), that is 7 %, or two of K2's ~3-6 % quota steps. Easy.
  - On top Core 500 (9 GB), it is 9 %, or three steps.
  - **On low Core 500 (1.5 GB), it is 56 %.** That is too much of the pool for one client. There, C1 should keep less (10 % keep is 0.42 GB, 28 %) or leave the KV in ZAM.
- **Double-counting trap.** K6's 1.5-2.8× must not be applied to C1's KV. FP4-quantised KV is close to incompressible (A: 1.0-1.1×). K6 helps C1 only indirectly: other clients' data shrinks, so the KV lane costs them less room.
- **Net.** C1's round 18 figures (2.05×, 84 → 42 mJ/token) stand as they are. No compression bonus is added.

## 2. D1 refresh governor with tile-tech A1' Jank Ledger and E3 frame-deadline DVFS
- **Who owns what.** D1 picks the panel refresh target from 2DKR's velocity hint. The Jank Ledger measures missed deadlines and input-to-photon latency. E3 sets GPU clocks from the ledger's slack.
- **One rule joins them (A).** D1 may lower refresh only while the ledger's input-latency budget holds. A touch or scroll that pushes latency over budget vetoes the drop at once.
- **No double counting.** Round 24's D1 savings (phone 0.31, 594H 1.12, X9 1.21 Wh/day) are panel watts only. When rendering tracks the lower refresh, D1 also removes frames, which round 24 never counted. E3 then trims energy per remaining frame. The two multiply rather than add: 50 % fewer frames combined with E3's 36-64 % gives **−68 to −82 % GPU render energy** on slow content. That is an upper bound, since E3's own figure is one (C60).
- **Net.** D1's value rises a little, because the render-side saving is new. That figure is an upper bound and is not yet put into Wh.

## 3. A9 camera privacy engine with tile-tech I3 sensor-side AI webcam
- **Who owns what.** I3 runs framing, segmentation and presence on an IMX500-class stacked sensor inside the internal webcam, and has a "no frames leave the sensor" mode. A9 (0.08 mm², IPU/PSM) is the gate in the IPU plus a PSM-attested camera indicator, for every camera.
- **They need each other.** I3 covers only the internal webcam. Phone rear cameras, CAM1 ports and USB/TB cameras need A9. And I3's "no frames leave" promise is only as strong as the gate that stops a driver from reconfiguring the sensor, which is A9's job.
- **Net.** No overlap, and both stay. A9's value case now includes being the enforcement half of I3.

## Net effect
- No status changes.
- One family limit: C1 on low Core 500 should keep less KV.
- Two rules to carry: never apply K6 compression to FP4 KV, and D1 drops refresh only while the Jank Ledger's latency budget holds.
