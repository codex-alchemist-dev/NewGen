# Round 62: do B1's 16 tag bits per 64 B line fit inside Kache's own ECC?
# Assumptions (A): Kache ECC today = SECDED per 64-bit word (8 x 8 = 64 check bits/line),
# the common LLC layout; V1 gives no Kache ECC layout. K6 ratios from tile-tech C15.
import math
data=512; tag=16
secded_word=8*8
def bch_bits(n_data,t):           # binary BCH check bits ~ t*ceil(log2(n)) (+1 for extra detect)
    m=math.ceil(math.log2(n_data+t*10)); return t*m+1
dected=bch_bits(data+tag,2); tecqed=bch_bits(data+tag,3)
print(f"today (A): per-word SECDED = {secded_word} check bits/line ({secded_word/data*100:.1f} %)")
print(f"route A widen: +{tag} bits/line = +{tag/(data+secded_word)*100:.1f} % array area/energy, 0 latency")
for name,c in (("line DEC-TED",dected),("line TEC-QED",tecqed)):
    free=secded_word-c-tag
    print(f"route B repack, {name}: {c} check + {tag} tag = {c+tag} <= {secded_word}? {'yes' if free>=0 else 'no'}, spare {free} bits")
print("  coverage change: per-word SECDED fixes up to 8 single-bit errors if each is in a different word; line DEC-TED fixes any 2, TEC-QED any 3")
print("  decode latency (A): +1 cycle for the wider codeword")
# route C strip/re-attach
print("route C strip at fill: no tag at a Kache hit, so B1 checks miss on every Kache hit unless a separate tag store exists (= route A bits elsewhere);")
print("  ZAM codeword covers data+tag, so every dirty eviction needs a ZAM tag read first (read-modify-write)")
for dirty in (0.2,0.3,0.5):
    print(f"  dirty-eviction share {dirty:.0%}: extra ZAM reads ~{dirty*100:.0f} % of eviction traffic")
# K6 compression
for name,r in (("hot",1.5),("cold",2.8)):
    used=64/r; print(f"K6 {name} x{r}: line uses {used:.1f} B of 64, room for the 2 B tag: yes ({64-used-2:.1f} B spare)")
print("incompressible lines (incl. FP4 KV, which K6 must never touch) still need route A or B")
print("page-level untagged mode (A): GPU/NPU/KV pages carry tag 0 = match-all, so only CPU-tagged lines need bits")
