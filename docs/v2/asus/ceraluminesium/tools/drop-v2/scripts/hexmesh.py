"""Tiny structured-hex mesh writer for CalculiX (units: mm, N, s, tonne)."""
import numpy as np
FACE_ID={'kmin':1,'kmax':2,'jmin':3,'imax':4,'jmax':5,'imin':6}
class Mesh:
    def __init__(s): s.X=[]; s.E=[]; s.nn=0; s.ne=0; s.elsets={}; s.nsets={}; s.surfs={}; s.blocks={}
    def add_block(s,name,G):
        """G: (ni,nj,nk,3) node coords; right-handed i,j,k. Returns (node id grid, elem id grid)."""
        ni,nj,nk,_=G.shape; ids=np.arange(s.nn+1,s.nn+1+ni*nj*nk).reshape(ni,nj,nk); s.nn+=ni*nj*nk
        s.X.append((ids.ravel(),G.reshape(-1,3)))
        I,J,K=np.meshgrid(np.arange(ni-1),np.arange(nj-1),np.arange(nk-1),indexing='ij')
        c=np.stack([ids[I,J,K],ids[I+1,J,K],ids[I+1,J+1,K],ids[I,J+1,K],ids[I,J,K+1],ids[I+1,J,K+1],ids[I+1,J+1,K+1],ids[I,J+1,K+1]],-1)
        eid=np.arange(s.ne+1,s.ne+1+c[...,0].size).reshape(c.shape[:3]); s.ne+=eid.size
        s.E.append((eid.ravel(),c.reshape(-1,8))); s.blocks[name]=(ids,eid); return ids,eid
    def coords(s):
        n=np.concatenate([a for a,_ in s.X]); x=np.concatenate([b for _,b in s.X]); out=np.zeros((s.nn+1,3)); out[n]=x; return out
    def conn(s):
        e=np.concatenate([a for a,_ in s.E]); c=np.concatenate([b for _,b in s.E]); out=np.zeros((s.ne+1,8),int); out[e]=c; return out
    def face_surface(s,sname,eids,face):
        s.surfs.setdefault(sname,[]).append((np.asarray(eids).ravel(),FACE_ID[face]))
    def write(s,fn,etype='C3D8R',merge_tol=None):
        X=s.coords(); C=s.conn()
        with open(fn,'w') as f:
            f.write('*NODE\n'); 
            for i in range(1,s.nn+1): f.write(f'{i},{X[i,0]:.7g},{X[i,1]:.7g},{X[i,2]:.7g}\n')
            f.write(f'*ELEMENT,TYPE={etype},ELSET=EALL\n')
            for e in range(1,s.ne+1): f.write(f'{e},'+','.join(map(str,C[e]))+'\n')
            for k,v in s.elsets.items(): f.write(f'*ELSET,ELSET={k}\n'+wrap(np.asarray(v).ravel()))
            for k,v in s.nsets.items(): f.write(f'*NSET,NSET={k}\n'+wrap(np.unique(np.asarray(v).ravel())))
            for k,lst in s.surfs.items():
                f.write(f'*SURFACE,NAME={k},TYPE=ELEMENT\n')
                for e,fid in lst:
                    for x in e: f.write(f'{x},S{fid}\n')
def wrap(a,n=12): return ''.join(','.join(map(str,a[i:i+n]))+'\n' for i in range(0,len(a),n))
def grid_box(xs,ys,zs):
    X,Y,Z=np.meshgrid(xs,ys,zs,indexing='ij'); return np.stack([X,Y,Z],-1)
