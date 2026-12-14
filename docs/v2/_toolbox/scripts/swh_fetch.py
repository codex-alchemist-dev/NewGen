"""Download the latest archived snapshot of a (GitHub) repo from Software Heritage as a tarball.
Usage: python3 swh_fetch.py https://github.com/OWNER/REPO out.tar.gz   (tarball has one top folder; untar with --strip-components=1)"""
import json,sys,urllib.request,time
B="https://archive.softwareheritage.org/api/1/"
def get(u,method="GET"):
    r=urllib.request.Request(u,method=method); return json.load(urllib.request.urlopen(r,timeout=60))
origin=sys.argv[1]
v=[x for x in get(B+f"origin/{origin}/visits/?per_page=10") if x["snapshot"]][0]
snap=get(B+f"snapshot/{v['snapshot']}/")
br=snap['branches']
head=br.get('HEAD')
if head and head['target_type']=='alias': head=br[head['target']]
rev=get(B+f"revision/{head['target']}/")
d=rev['directory']; print(origin, v['date'], rev['date'], 'dir',d)
c=get(B+f"vault/flat/swh:1:dir:{d}/","POST"); print(c['status'])
while c['status'] not in('done','failed'):
    time.sleep(10); c=get(B+f"vault/flat/swh:1:dir:{d}/")
print(c['status'], c.get('fetch_url'))
if c['status']=='done':
    out=sys.argv[2]; urllib.request.urlretrieve(c['fetch_url'],out); print('saved',out)
