# Lunar Eclipse V2: CACTI 7 sizing of proposed items P3 to P5

Tool: CACTI 7 (HP Labs), built from the Software Heritage copy of HewlettPackard/cacti, `scripts/cacti_sweep.py` template. Node: 22 nm, CACTI 7's smallest built-in node.

## Limits found

- CACTI 7 accepts 16-way RAM configs down to about 128 KB at 22 nm. The 4 KB and 8 KB configs return "nan" at 16-way.
- Direct-mapped runs (associativity 1) do run down to 4 KB, but they disagree with the 16-way reference (64 KB: 0.454 mm² at 16-way vs 0.922 mm² direct-mapped). Treat direct-mapped results as unreliable and do not size from them.
- CACTI has no 04A or 06E node. The 04A/06E figures cannot go in directly. Any scaling is an extrapolation the coordinator must choose.

## Reference points (22 nm, 16-way RAM, CACTI 7)

| Size | Area mm² | Access ns | Cycle ns | Read nJ | Leak mW |
|---|---|---|---|---|---|
| 64 KB | 0.454 | 1.44 | 1.35 | 0.185 | 20.7 |
| 128 KB | 0.499 | 1.48 | 1.38 | 0.189 | 39.1 |
| 1 MB | 1.177 | 1.72 | 0.61 | 0.260 | 307 |
| 3 MB | 3.155 | 2.17 | 1.56 | 0.289 | 888 |

Source: `demos/cacti/sweep_22nm.txt` and the sweep run above. The 1 MB row is from the existing toolbox sweep. The 3 MB row was run with 8 banks.

## P3 (416-entry ROB) and P4 (BTB)

- ROB 416 entries at about 100 bits per entry is about 5 KB. The 4 KB and 8 KB direct-mapped runs give 0.18 to 0.23 mm². That is the best available bound, not a size. Untrusted: direct-mapped.
- L1 BTB (1024 × 8 B, 8 KB): same bound, 0.23 mm² direct-mapped. Untrusted.
- L2 BTB (8K × 8 B, 64 KB): 0.454 mm² at 16-way, 1.44 ns. This is the trustworthy figure.
- Conclusion: the L2 BTB area is a real number. The ROB and L1 BTB areas are not sized by CACTI at 22 nm. A flop-array or custom estimate is needed.

## P5 (L2 prefetch tables)

- Stride and stream tables of about 4 KB. Same limit as the ROB: only a direct-mapped bound (0.18 mm²). Not sized.

## P6 (new): 128 B/cycle L2 to L1 fill path

- Precedent: Skymont's L2 is 4 MB shared by four cores, with 128 B/cycle bandwidth per cluster (Chips and Cheese).
- Cost: wider fill bus and fill buffers, not a SRAM change. Not sized by CACTI.
- Gain: fills keep up with prefetch, so streaming loads do not stall on the fill path.
- L2 stays 3 MB per V1 and the kept decision "L2 unchanged". Only the fill width is new.

## Status

- P3 to P5 sized only at the 64 KB+ L2 BTB reference. Others are bounded, not sized.
- The 04A/06E scaling needs a coordinator choice before any figure goes in a node.
