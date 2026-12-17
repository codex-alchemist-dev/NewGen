"""Round 13: speculative keystroke echo, correctness measured with HarfBuzz.
For each typed character, 2DKR echoes a glyph at the caret before the app commits. We compare the echo with what
the app would actually draw (full shaping of the line so far + the new character).
Echo A (naive): glyph = cmap(char), pen = previous pen + previous advance (no kerning, no ligatures).
Echo B (pair-aware): 2DKR also holds the font's pair adjustments for (previous char, new char), taken from shaping that pair.
Mismatch if: the new glyph id differs, its x position differs by >= 1/4 device px (one subpixel phase at 28 px),
or any earlier glyph on the line changes (ligature/contextual alternate that the echo cannot undo)."""
import uharfbuzz as hb, glob, random, re
random.seed(1)
PX=28.0
def font(path):
    f=hb.Font(hb.Face(hb.Blob.from_file_path(path))); return f, f.face.upem
def shape(f,txt,feat):
    b=hb.Buffer(); b.add_str(txt); b.guess_segment_properties(); hb.shape(f,b,feat)
    out=[]; x=0
    for gi,gp in zip(b.glyph_infos or [], b.glyph_positions or []):
        out.append((gi.codepoint, x+gp.x_offset)); x+=gp.x_advance
    return out
def run(fpath, lines, feat, n=4000):
    f,upem=font(fpath); s=PX/upem
    pairs={}
    A=B=tot=0
    samples=[(l,i) for l in lines for i in range(1,len(l)) if not l[i].isspace()]
    random.shuffle(samples)
    for l,i in samples[:n]:
        prev=shape(f,l[:i],feat); full=shape(f,l[:i+1],feat)
        if not prev: continue
        tot+=1
        earlier_changed = full[:len(prev)-1]!=prev[:-1] or len(full)!=len(prev)+1
        # naive echo
        cm=shape(f,l[i],{"kern":False,"liga":False,"calt":False})
        if not cm: A+=1; B+=1; continue
        lastg,lastx=prev[-1]
        adv=shape(f,l[i-1],{"kern":False,"liga":False,"calt":False})
        # previous glyph advance: from prefix shaping (difference of total widths)
        b=hb.Buffer(); b.add_str(l[:i]); b.guess_segment_properties(); hb.shape(f,b,feat)
        endx=sum(p.x_advance for p in b.glyph_positions)
        echo_x=endx; echo_g=cm[0][0]
        if earlier_changed or full[-1][0]!=echo_g or abs(full[-1][1]-echo_x)*s>=0.25: A+=1
        # pair-aware echo: shape (prev char, new char) and apply its relative adjustment
        key=l[i-1:i+1]
        if key not in pairs: pairs[key]=shape(f,key,feat)
        pr=pairs[key]
        if len(pr)!=2: pa_bad=True
        else:
            single=shape(f,l[i-1],feat)
            w0=sum(0 for _ in single)
            b2=hb.Buffer(); b2.add_str(l[i-1]); b2.guess_segment_properties(); hb.shape(f,b2,feat)
            adv0=b2.glyph_positions[0].x_advance
            kern=pr[1][1]-adv0
            pa_bad = earlier_changed or full[-1][0]!=pr[1][0] or abs(full[-1][1]-(endx+kern))*s>=0.25
        if pa_bad: B+=1
    return tot,A/tot,B/tot,len(pairs)
md=[]
for p in glob.glob('/home/user/newgen/docs/v2/intel/eventide/*.md')+glob.glob('/home/user/newgen/docs/v2/intel/eventide/gpu/architecture/2d-kanvas/round-1*.md'):
    for l in open(p,errors='ignore'):
        l=re.sub(r'[|*#`>\[\]_]','',l).strip()
        if len(l)>20 and sum(c.isalpha() for c in l)>0.6*len(l): md.append(l[:90])
code=[]
for p in ['/home/user/newgen/scripts/generate-eventide-skus.js','/home/user/newgen/scripts/eventide-sku-model.js']:
    code+=[l.rstrip()[:100] for l in open(p,errors='ignore') if l.strip()]
on={"kern":True,"liga":True,"calt":True}
print(f"{'corpus / font':44}{'keys':>6}{'naive miss':>11}{'pair-aware miss':>16}{'pairs':>7}")
for name,fp,lines in [("English prose / Inter (kern, liga, calt)","/usr/share/fonts/opentype/inter/Inter-Regular.otf",md),
                      ("English prose / DejaVu Sans (kern)","/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",md),
                      ("Code / JetBrains Mono (calt ligatures)","/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Regular.ttf",code)]:
    t,a,b,np_=run(fp,lines,on)
    print(f"{name:44}{t:>6}{a:>11.1%}{b:>16.1%}{np_:>7}")
