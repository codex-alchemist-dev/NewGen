import uharfbuzz as hb, json, time, gzip
d=json.load(gzip.open('glyphs.json.gz'))
text=''.join(c for g in d.values() for _,c,_,_ in g)  # visible non-space chars from 13 real pages
# rebuild word-ish runs of 40 chars with spaces to mimic real runs
runs=[text[i:i+40] for i in range(0,len(text),40)]
for path in ['/usr/share/fonts/opentype/inter/Inter-Regular.otf','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']:
    try: blob=hb.Blob.from_file_path(path)
    except Exception as e: print(e); continue
    font=hb.Font(hb.Face(blob))
    n=0; t=time.perf_counter()
    for r in runs:
        buf=hb.Buffer(); buf.add_str(r); buf.guess_segment_properties(); hb.shape(font,buf,{}); n+=len(buf.glyph_infos)
    dt=time.perf_counter()-t
    print(path.split('/')[-1], n,'glyphs', f'{dt*1e3:.1f} ms', f'{n/dt/1e6:.2f} M glyphs/s (incl. Python overhead, 1 core 2.3 GHz Xeon)')
