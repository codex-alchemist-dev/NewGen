"""Round 14: which echo pairs are context-sensitive? Offline, per font (done once at font install):
for every pair (a,b) of printable ASCII and every one-character left context c, compare full shaping of c+a+b
with the pair-aware echo (shape(a+b) placed after shape(c+a)). Flag the pair if any context disagrees.
Echo is used only for unflagged pairs; flagged keys wait for the app. Then re-measure the miss rate on the round-13 corpus."""
import uharfbuzz as hb, itertools, json, random, re, glob
ASCII=[chr(i) for i in range(33,127)]+[' ']
PX=28.0
def mk(path):
    f=hb.Font(hb.Face(hb.Blob.from_file_path(path))); return f,f.face.upem
def shp(f,t,feat={"kern":True,"liga":True,"calt":True}):
    b=hb.Buffer(); b.add_str(t); b.guess_segment_properties(); hb.shape(f,b,feat)
    return [(g.codepoint,p.x_advance,p.x_offset) for g,p in zip(b.glyph_infos or [],b.glyph_positions or [])]
def flags(path):
    f,upem=mk(path); s=PX/upem; bad=set()
    for a,b in itertools.product(ASCII,ASCII):
        if b==' ': continue
        pr=shp(f,a+b)
        if len(pr)!=2: bad.add(a+b); continue
        for c in ASCII:
            full=shp(f,c+a+b); ca=shp(f,c+a)
            if len(full)!=len(ca)+1 or full[:-1]!=ca: bad.add(a+b); break
            x_full=sum(g[1] for g in full[:-1])+full[-1][2]; x_echo=sum(g[1] for g in ca)+(pr[1][2])+(pr[0][1]-shp(f,a)[0][1])
            if full[-1][0]!=pr[1][0] or abs(x_full-x_echo)*s>=0.25: bad.add(a+b); break
    return bad
out={}
for name,path in [("Inter","/usr/share/fonts/opentype/inter/Inter-Regular.otf"),("DejaVuSans","/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),("JetBrainsMono","/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Regular.ttf")]:
    bad=flags(path); out[name]=sorted(bad)
    print(f"{name:14} flagged pairs {len(bad):5} of {95*94} ({len(bad)/(95*94):.1%})")
json.dump(out,open('/tmp/r10/flags.json','w'))

# ---- Re-measure on the round-13 corpus: flagged pairs wait for the app (no echo), unflagged pairs echo pair-aware.
# Context longer than one character can still differ, so the residual miss is measured, not assumed zero.
random.seed(1)
def shape_pos(f,t,feat):
    b=hb.Buffer(); b.add_str(t); b.guess_segment_properties(); hb.shape(f,b,feat); out=[]; x=0
    for g,p in zip(b.glyph_infos or [],b.glyph_positions or []): out.append((g.codepoint,x+p.x_offset)); x+=p.x_advance
    return out,x
md=[]
for p in glob.glob('/home/user/newgen/docs/v2/intel/eventide/*.md')+glob.glob('/home/user/newgen/docs/v2/intel/eventide/gpu/architecture/2d-kanvas/round-1[0-3]*.md'):
    for l in open(p,errors='ignore'):
        l=re.sub(r'[|*#`>\[\]_]','',l).strip()
        if len(l)>20 and sum(c.isalpha() for c in l)>0.6*len(l): md.append(l[:90])
code=[]
for p in ['/home/user/newgen/scripts/generate-eventide-skus.js','/home/user/newgen/scripts/eventide-sku-model.js']:
    code+=[l.rstrip()[:100] for l in open(p,errors='ignore') if l.strip()]
on={"kern":True,"liga":True,"calt":True}
print(f"\n{'corpus / font':40}{'keys':>6}{'echoed':>8}{'miss among echoed':>19}{'miss per key':>14}")
for name,path,lines in [("Prose / Inter","/usr/share/fonts/opentype/inter/Inter-Regular.otf",md),
                        ("Prose / DejaVu Sans","/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",md),
                        ("Code / JetBrains Mono","/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Regular.ttf",code)]:
    f,upem=mk(path); s=PX/upem; bad=set(out[name.split(' / ')[1].replace(' ','')])
    samples=[(l,i) for l in lines for i in range(1,len(l)) if not l[i].isspace() and l[i].isascii() and l[i-1].isascii()]
    random.shuffle(samples); tot=ech=miss=0
    for l,i in samples[:4000]:
        prev,endx=shape_pos(f,l[:i],on); full,_=shape_pos(f,l[:i+1],on)
        if not prev: continue
        tot+=1
        if l[i-1:i+1] in bad: continue
        ech+=1
        pr=shp(f,l[i-1:i+1]); a0=shp(f,l[i-1])[0][1]
        ex=endx+pr[1][2]+(pr[0][1]-a0)
        if full[:len(prev)]!=prev or len(full)!=len(prev)+1 or full[-1][0]!=pr[1][0] or abs(full[-1][1]-ex)*s>=0.25: miss+=1
    print(f"{name:40}{tot:>6}{ech/tot:>8.1%}{miss/max(ech,1):>19.2%}{miss/tot:>14.2%}")
