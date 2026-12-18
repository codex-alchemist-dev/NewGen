import json, collections, re
H = open('v1-hub-visible.txt').read().split('\n')
def q(*rngs):
    out=[]
    for r in rngs:
        a,b = (r,r) if isinstance(r,int) else r
        for n in range(a,b+1):
            s=H[n-1]
            if s.strip(): out.append(f"> L{n}: {s}")
    return '\n'.join(out)+'\n'
sec = [
("Identity and banner", [2,4,(5,8),(9,16)]),
("Process nodes (Silicon Foundation)", [(47,54),56,58,60,62,64,66,68,70,72,74,76,78,(79,81),83,85,87,89,91,93,95,97,99,101,103,(104,106),108,110,112,114,116,122]),
("FOveros 2.0 (Intel × Lightmatter)", [(123,127),129,131,133,135,137,139,141,(155,165),(193,195)]),
("Core architecture: five core types", [(197,201),(204,209),211,213,215,217,219,223,225,227,229,(242,247),249,251,253,257,259,261,263,265,269,(280,285),287,289,291,295,297,299,303,305,307,309,(319,326),328,330,332,334,338,340,346,(355,361),363,365,367,369,373,375,379,381]),
("Platform technologies strip", [(389,400),401]),
("Kache Kore", [(477,487),(498,499),505,(507,513),(515,522)]),
("Thread Director and AFFINITY link", [(526,546),(550,563),(580,592)]),
("Graphics: Elementalist, Druid, 2D Kanvas", [(670,672),(674,687),(698,702),704,706,708,710,715,717,719,(721,726),728,730,732,734,736,739,741]),
("XeSS 5.0 suite", [(747,750),757,761,763,(769,773),781,783,785,787,(793,799)]),
("Arc 1000 Series and GPU lineup", [(807,820),(828,829),(831,835),837,839,841,853,855,857,861,(871,875),877,879,881,883,885,887,889,891,893,(904,905),907,911,923,(927,928),930,934,946,(950,951),953,957,969,(973,974),976,980,992,(996,997),999,1003,1015,(1019,1020),1022,1026,1038,(1042,1043),1045,1049,1061,(1066,1067),1069,1073,1077,(1081,1082),1084,1088,1092]),
("Tile mosaic", [(1108,1115),(1479,1481)]),
("HNPU and LPNPU", [(1119,1124),1126,1128,1130,1132,1134,(1143,1147),1149,1151,1153,1155,1157,1159]),
("Media: BionzXR (Intel × Sony), MFX", [(1161,1175),1179,1181,1183,1185,1187,(1191,1197),1199,1201,1203,1205]),
("IPU 8.2 (Intel × Sony)", [(1207,1214),1216,1218,1220,1222,1224]),
("Audio: Klangkerne (Intel × B&O), GNA 5.0", [(1228,1242),1244,1248,1250,1252,1254,(1259,1266),1268,1270,1272,1274]),
("Display Engine", [(1276,1290),1292,1294,1296,1298,1300,1302,1304,1306,1308,1310,1312]),
("Memory: ZAM controller (Intel × Lightmatter)", [(1322,1333),1335,1337,1339,1341,1343,1345,1347,1349,1351]),
("Killer SignalBoost S1 (Intel × OPPO/BBK)", [(1365,1378),1380,1382,1384,1386,1388,1390,1392]),
("I/O controller", [(1403,1413),1415,1417,1419,1421,1423,1425,1427,1429]),
("PSM tile", [(1438,1452),1454,1456,1458,1460,1462,1464,1466,1468,1470,1472]),
("Unified platform fabric", [(1474,1478)]),
("Product family (hub cards)", [(1482,1549)]),
("Phone family (hub cards)", [(1550,1609)]),
("AFFINITY System", [(1610,1716)]),
("Footer (partner credits)", [(1785,1789)]),
]
print("## 2. V1 hub, verbatim (`Intel/Eventide/index.html`)\n")
print("Line numbers are lines of [v1-audit/v1-hub-visible.txt](v1-audit/v1-hub-visible.txt), the page's visible text (scripts and styles removed), made by `v1-audit/extract_v1.py`. Lines that hold only chart axis ticks or decorative hex dumps are left out; nothing else is reworded.\n")
for t, r in sec:
    print(f"### Hub: {t}\n"); print(q(*r))
print("## 3. V1 family pages, verbatim (`Intel/Eventide/Family/*/index.html`)\n")
for f,name in [("Atom500","Atom 500"),("AtomUltra500","Atom Ultra 500"),("Core500","Core 500"),("CoreI500","Core i500"),("CoreUltra500","Core Ultra 500"),("CoreXeon500","Core Xeon 500")]:
    L=[l for l in open(f'v1-family-{f}.txt').read().split('\n') if l.strip()]
    print(f"### {name} (`Intel/Eventide/Family/{f}/`)\n")
    print('\n'.join(f"> F{i+1}: {l}" for i,l in enumerate(L) if l!='→'))
    print()
d=json.load(open('v1-sku-fields.json'))
fam={'A':'Atom 500','P':'Atom Ultra 500','C':'Core 500','I':'Core i500','U':'Core Ultra 500','X':'Core Xeon 500'}
skip={'NPU AI TOPS','Total Cache','HNPU (High-Performance NPU)','LPNPU (Always-On NPU)','Cooling Requirement','HNPU','Elementalist GPU'}
print("## 4. V1 SKU pages, verbatim field values (`Intel/Eventide/SKU/*/index.html`, 107 pages)\n")
print("Francis (Dec 18): the SKU pages were generated and partly miss the intent; where they differ from the family pages, the family pages win. They are quoted here so every V1 statement is on record. Each value is the page's own text; `[n]` is how many SKU pages in the family carry it. Per-SKU values: [v1-audit/v1-sku-fields.json](v1-audit/v1-sku-fields.json).\n")
for k,name in fam.items():
    S=[s for s in d if s[0]==k]
    print(f"### {name}: {len(S)} SKU pages ({', '.join(S)})\n")
    keys=collections.OrderedDict()
    for s in S:
        for a,v in d[s].items():
            if a in skip: continue
            keys.setdefault(a,collections.Counter())[v]+=1
    print("| Field | V1 values (verbatim) |\n|---|---|")
    for a,c in keys.items():
        vals=' · '.join(f"{v} [{n}]" for v,n in c.items()) if len(c)<=6 else f"{len(c)} distinct values, from “{min(c)}” to “{max(c)}”"
        print(f"| {a} | {vals.replace('|','/')} |")
    print()
