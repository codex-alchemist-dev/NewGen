"""Turn a single-drop deck into N consecutive drops in one explicit analysis.
After each rebound a constant force on the rigid reference node first pushes the phone away (T1),
then pulls it back (T2) so it re-strikes at ~9.9 m/s. Shell inertial load from this force is ~kPa."""
import numpy as np, re, sys, json
def make(deck_in,deck_out,meta_path,ndrops,t_imp,v_r,t_sep,a=5e5,frq=500):
    meta=json.load(open(meta_path)); n=np.array(meta['n']); ref=meta['ref']; m=meta['mref']
    t=open(deck_in).read(); head,step=t.split('*STEP',1)
    outputs=step.split('\n',3)[3].rsplit('*END STEP',1)[0]          # output requests
    F=m*a*1e3   # tonne*mm/s^2 = N ; a in m/s^2 -> mm/s^2
    v=9.9; T1=(-4*v_r+np.sqrt(8*v_r**2+4*v**2*2))/(4*a)            # s  (v_ret^2 = v_r^2+4 a v_r T1+2 a^2 T1^2 = 98)
    D0=max(t_imp-t_sep,0)*v_r
    T1=(-4*v_r+np.sqrt(16*v_r**2-8*(v_r**2+2*a*D0-v**2)))/(4*a)
    v1=v_r+a*T1; T2=(v1+v)/a
    def stp(dur,force):
        s=f"*STEP,INC=100000000\n*DYNAMIC,EXPLICIT\n1.e-9,{dur:.5g}\n"
        s+="*CLOAD,OP=NEW\n"+(''.join(f"{ref},{i+1},{force*n[i]:.6g}\n" for i in range(3) if abs(n[i])>1e-12) if force else "")
        return s+outputs+"*END STEP\n"
    out=head+"*STEP"+step.split('\n',1)[0][0:0]+step.replace(re.search(r'\*DYNAMIC,EXPLICIT\n1.e-9,([0-9.eE+-]+)',step).group(0),f"*DYNAMIC,EXPLICIT\n1.e-9,{t_imp:.5g}")
    for k in range(ndrops-1):
        out+=stp(T1,-F)+stp(T2,+F)+stp(t_imp,0)
    open(deck_out,'w').write(out)
    return dict(T1=T1,T2=T2,F=F,a=a,v_r_assumed=v_r,D0_m=D0)
if __name__=='__main__':
    print(make(sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6]),float(sys.argv[7])))
