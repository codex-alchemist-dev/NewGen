import re,sys
t=open(sys.argv[1]).read()
nod=re.search(r"\*Node\s*\n(.*?)\n\*",t,re.S|re.I).group(1).splitlines()
N=[(int(l.split(",")[0]),float(l.split(",")[3])) for l in nod if l.strip()]
bot=[i for i,z in N if z<1e-6]; top=[i for i,z in N if z>0.25-1e-6]
el=re.search(r"\*Element[^\n]*\n(.*?)\n\*",t,re.S|re.I).group(1).splitlines()
ids=[l.split(",")[0].strip() for l in el if l.strip()]
f=lambda name,L,k:"*%s, %s=%s\n"%(k,"nset" if k=="Nset" else "elset",name)+"\n".join(",".join(map(str,L[i:i+12])) for i in range(0,len(L),12))+"\n"
open("job.inp","w").write("*INCLUDE, INPUT=bricks.inp\n"+f("BOT",bot,"Nset")+f("TOP",top,"Nset")+f("EALL",ids,"Elset")+
"""*MATERIAL, NAME=CER
*ELASTIC
400000., 0.23
*SOLID SECTION, ELSET=EALL, MATERIAL=CER
*STEP
*STATIC
*BOUNDARY
BOT,1,3,0.
TOP,3,3,-0.0005
*NODE FILE
U
*EL FILE
S
*NODE PRINT, NSET=TOP, TOTALS=ONLY
RF
*END STEP
""")
print(len(N),len(ids),len(bot),len(top))
