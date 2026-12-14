import json,os,sys
R='/opt/sim/dv2/runs'
runs=[('cA_R1','Corner','23 °C, NiTi Af −40 (superelastic loading curve)','−1104 (T_SF 400 °C)','elastic'),
('cB_R1','Corner','−30 °C, NiTi Af −40','−1183','elastic'),
('cC_R1','Corner','−30 °C, standard NiTi Af +10 (martensite)','−1166','elastic'),
('cA_R2','Corner','23 °C, NiTi Af −40','−500 (T_SF 145 °C)','elastic'),
('cA_R1g','Corner','23 °C, NiTi Af −40','−1104','crushable 200 MPa'),
('eA_R1','Edge','23 °C, NiTi Af −40 (loading-curve surrogate)','−1104','elastic'),
('eB_R1','Edge','−30 °C, NiTi Af −40 (loading-curve surrogate)','−1183','elastic'),
('eC_R1','Edge','−30 °C, standard NiTi','−1166','elastic'),
('eA_R2','Edge','23 °C, NiTi Af −40','−500','elastic'),
('eA_R1g','Edge','23 °C, NiTi Af −40','−1104','crushable 200 MPa'),
('fA_R1','Flat','23 °C, NiTi Af −40','−1104','elastic'),
('fB_R1','Flat','−30 °C, NiTi Af −40','−1183','elastic'),
('fC_R1','Flat','−30 °C, standard NiTi','−1166','elastic'),
('fA_R2','Flat','23 °C, NiTi Af −40','−500','elastic'),
('fA_R1g','Flat','23 °C, NiTi Af −40','−1104','crushable 200 MPa')]
hdr='| Run | Drop | NiTi / temperature | Skin residual (MPa) | Granite | Peak force, whole phone (kN) | Peak contact pressure (MPa) | Skin max principal, outer / inner surface (MPa) | ×0.7 GPa / ×3 GPa | L4 max principal (MPa) | L3 max principal (MPa) | NiTi max equiv. strain | Max PEEQ end: NiTi / L2 / Al / Mg | Dent proxy (mm) | Rebound (m/s) | Contact time simulated (µs) |\n|'+'---|'*16+'\n'
out=hdr
for d,mode,niti,res,gr in runs:
    p=f'{R}/{d}/results.json'
    if not os.path.exists(p): out+=f'| {d} | {mode} | {niti} | {res} | {gr} | not run |'+' |'*10+'\n'; continue
    j=json.load(open(p)); s=j['skin']
    F=j.get('peak_force_N_full_phone_equiv') or (j['peak_force_N_model']*(2*140/0.1) if mode=='Edge' else j['peak_force_N_model']*9088/0.01)
    pe=' / '.join(f"{j.get(k,0):.3g}" for k in ('NITI_PEEQ_max_end','L2_PEEQ_max_end','AL_PEEQ_max_end','MG_PEEQ_max_end'))
    mx=max(s['outer_surface_max_principal_MPa'],s['inner_surface_max_principal_MPa'])
    out+=f"| {d} | {mode} | {niti} | {res} | {gr} | {F/1e3:.1f} | {j.get('peak_contact_pressure_MPa (granite surface elements, sigma_nn)',0):.0f} | {s['outer_surface_max_principal_MPa']:.0f} / {s['inner_surface_max_principal_MPa']:.0f} | {mx/700:.2f} / {mx/3000:.2f} | {j['L4']['max_principal_MPa_centroid']:.0f} | {j['L3']['max_principal_MPa_centroid']:.0f} | {j.get('NiTi_max_equiv_strain',0):.3f} | {pe} | {j.get('dent_proxy_mm_at_end (surface vs rigid body, incl. elastic ringing)',0):.3f} | {-j['rebound_v_mps']:.2f} | {j['time_us'][-1]:.0f} |\n"
print(out)
