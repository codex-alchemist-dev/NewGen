import re,subprocess,html,glob
def norm(s): return re.sub(r'\s+',' ',s.replace('’',"'")).strip()
files=subprocess.run(['git','ls-tree','-r','--name-only','origin/main'],capture_output=True,text=True).stdout.split()
src=[f for f in files if (f.startswith('Intel/Eventide/') and f.endswith('.html')) or f in('index.html','data/cards.json','data/quotes.json','data/divisions.json','scripts/eventide-glossary.js')]
corpus=[]
for f in src:
    t=subprocess.run(['git','show','origin/main:'+f],capture_output=True,text=True).stdout
    if f.endswith('.html'):
        t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S); t=re.sub(r'<[^>]+>',' ',t)
    corpus.append(norm(html.unescape(t)))
big='\n'.join(corpus)
doc=open('docs/v2/intel/eventide/technology/thread-director/V1-AUDIT.md').read()
doc=doc.split("## 3.")[0]
qs=[q for q in re.findall(r"\"([^\"\n]+)\"",doc) if len(q)>=12]
bad=[q for q in qs if norm(q).replace('…','') not in big and not all(p.strip() in big for p in norm(q).split('…') if p.strip())]
print(len(qs),'quotes;',len(bad),'not found')
for b in bad: print(' X',b[:160])
