"""N consecutive drops in ONE explicit step (no step changes during contact).
A time-amplitude force on the rigid reference node re-launches the phone after each rebound:
away for T1, then toward for T2 (ending DELTA before predicted contact, then free coast)."""
import numpy as np, re, sys, json
def make(deck_in,deck_out,meta_path,ndrops,t_imp,v_r,t_sep,a=5e4,delta=10e-6):
    meta=json.load(open(meta_path)); n=np.array(meta['n']); ref=meta['ref']; m=meta['mref']
    t=open(deck_in).read()
    F=m*a*1e3; v=9.9
    D0=max(t_imp-t_sep,0)*v_r
    # need v_ret at x=-delta (delta before contact): v^2 = v_r^2+4 a v_r T1+2a^2T1^2+2a(D0-delta)
    T1=(-4*v_r+np.sqrt(16*v_r**2-8*(v_r**2+2*a*(D0-delta)-v**2)))/(4*a)
    v1=v_r+a*T1; D1=D0+v_r*T1+0.5*a*T1**2
    T2=(v1+v)/a; coast=delta/v
    cyc=T1+T2+coast+t_imp
    pts=[(0,0),(t_imp,0)]; tt=t_imp
    for k in range(ndrops-1):
        pts+= [(tt+1e-9,-1),(tt+T1,-1),(tt+T1+1e-9,1),(tt+T1+T2,1),(tt+T1+T2+1e-9,0)]
        tt+=T1+T2+coast+t_imp; pts.append((tt,0))
    amp="*AMPLITUDE,NAME=PULL,TIME=TOTAL TIME\n"+''.join(f"{a_:.9e},{b_}\n" for a_,b_ in pts)
    t=re.sub(r'(\*DYNAMIC,EXPLICIT\n1.e-9,)([0-9.eE+-]+)',lambda mm: mm.group(1)+f"{tt:.6e}",t)
    cl="*CLOAD,AMPLITUDE=PULL\n"+''.join(f"{ref},{i+1},{F*n[i]:.6g}\n" for i in range(3) if abs(n[i])>1e-12)
    t=t.replace("*STEP",amp+"*STEP",1).replace("*NODE PRINT",cl+"*NODE PRINT",1)
    open(deck_out,'w').write(t)
    starts=[t_imp*0]+[t_imp+k*cyc+T1+T2+coast for k in range(ndrops-1)]
    info=dict(T1=T1,T2=T2,coast=coast,cycle=cyc,F_N=F,a=a,v_r_assumed=v_r,impact_starts_us=[s*1e6 for s in starts],t_total=tt)
    json.dump(info,open(deck_out+'.multi.json','w'),indent=1); return info
if __name__=='__main__':
    print(make(sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6]),float(sys.argv[7])))
