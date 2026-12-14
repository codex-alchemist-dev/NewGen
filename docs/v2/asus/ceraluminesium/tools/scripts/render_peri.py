import sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
def frames(fn):
    L=open(fn).read().split("ITEM: TIMESTEP\n")[1:]
    for b in L:
        ls=b.splitlines(); step=int(ls[0]); n=int(ls[2]); a=np.array([l.split() for l in ls[8:8+n]],float); yield step,a
fr=list(frames(sys.argv[1])); s,a=fr[-1]
x,y,z,d=a[:,1]*1e3,a[:,2]*1e3,a[:,3]*1e3,a[:,4]
fig=plt.figure(figsize=(11,5),dpi=110)
ax=fig.add_subplot(121,projection="3d"); o=np.argsort(d)
p=ax.scatter(x[o],y[o],z[o],c=d[o],s=2,cmap="inferno",vmin=0,vmax=1); ax.set_title(f"damage at t={s*1e-2:.0f} us"); ax.set_xlabel("mm");ax.set_ylabel("mm");ax.set_zlabel("mm")
fig.colorbar(p,ax=ax,shrink=.6,label="bond damage")
ax2=fig.add_subplot(122); m=d>0.05
ax2.scatter(x,y,s=1,c="#ccc"); ax2.scatter(x[m],y[m],s=4,c=d[m],cmap="inferno",vmin=0,vmax=1); ax2.set_aspect("equal"); ax2.set_title(f"top view, {int((d>0.4).sum())} particles >40% bonds broken")
fig.suptitle(sys.argv[3] if len(sys.argv)>3 else "peridynamic plate drop"); fig.tight_layout(); fig.savefig(sys.argv[2])
