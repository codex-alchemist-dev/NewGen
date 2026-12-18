# Scratch parser kept for the record: reads per-SKU text dumps from /tmp/sku/ (made with extract_v1.py) and writes the result committed as v1-sku-fields.json.
import glob,os,json,re,sys
F=["Product Collection","Vertical Segment","Recommended Customer Price","Launch Date","Total Tiles on Package","Total Physical Cores","Total Logical Threads","Compute Tiles","Total UHP Cores (Solar Eclipse)","Total DP Cores (Sunset Cove)","Total SPE Cores (Venusmont)","Total UHE Cores (Lunar Eclipse)","Total LPE Cores (Darkmont)","UHE Base / Max Turbo","LPE Base / Max Turbo","UHP Base / Max Turbo","UHP V8 HyperBOOST (peak)","Processor Base Power","Maximum Turbo Power","Integrated LP iGPU","Integrated Media Engine","Integrated NPU","NPU AI TOPS","L3 (LP Island, shared)","L3 (Compute Tile, shared)","L3 Total (all tiles)","Kache Kore™ L4 / bLLC","Kache Kore™ Round-Trip Latency","Primary Memory Type","Max ZAM Capacity","ZAM Bandwidth","ZAM Controllers","Max LPDDR6X Capacity","Max DDR6 Capacity","Max Total Memory","DDR6 / LPDDR6X Support","LPDDR6X Speed","DDR6 Speed","ECC Memory Support","WiFi Chips","Cellular","Max Displays Supported","Thunderbolt Ports","Minimum Assured Power (Supersaver)","Intel® vPro® Eligibility","Intel® Wake on Wi-Fi (SONAR)","Intel® Wake on Voice","Intel® Gaussian & Neural Accelerator (GNA)","Intel® Gaussian & Neural Accelerator","Elementalist GPU","Max Camera Input","IPU Version","QuickSync BionzXR Cores","DirectX Support","T Junction Max","Package Size","Thermal Solution Specification","Use Conditions","Microsoft Pluton 2.1","Max Operating Temperature","Total Cache","HNPU (High-Performance NPU)","HNPU","LPNPU (Always-On NPU)","MFX QuickSync (Low-Power)","Cooling Requirement"]
out={}
for f in sorted(glob.glob('/tmp/sku/*.txt')):
    s=os.path.basename(f)[:-4]; L=open(f).read().split('\n'); d={}
    for i,l in enumerate(L):
        if l in F and l not in d:
            j=i+1
            if j<len(L) and L[j]=='?': j+=2
            v=L[j] if j<len(L) else ''
            if j+1<len(L) and L[j+1].startswith('·'): v+=' '+L[j+1]
            d[l]=v
    out[s]=d
json.dump(out,open('/tmp/audit/skus.json','w'),ensure_ascii=False,indent=1)
