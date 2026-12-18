# Killer S1 Wi-Fi hop latency, ns-3.44 (pip ns3 3.44.post0), 802.11be.
# Round 5: Killer-side tricks on Wi-Fi 7.
# Usage: hop5.py ncont nlinks simtime run dup(0|1) cw(std|agg) dl_ampdu_bytes all_ampdu_bytes
#   dup: send each game packet twice, TID 6 mapped to link 0 and TID 7 to link 1; keep the first copy.
#   cw agg: VO EDCA CWmin 0 / CWmax 1 / AIFSN 2, advertised by the AP (all VO users get it; only the laptop sends VO).
#   dl_ampdu_bytes: AP BE A-MPDU cap (= the laptop advertising a small Maximum A-MPDU Length; 0 keeps 65535).
#   all_ampdu_bytes: BE A-MPDU cap on every contender too (not Killer-controllable; reference only; 0 keeps 65535).
import sys, json
from ns import ns
import cppyy
cppyy.cppdef(r"""
#include "ns3/core-module.h"
#include "ns3/network-module.h"
#include "ns3/applications-module.h"
namespace rec {
  std::map<uint32_t,double> d[2];
  void cb(int k, ns3::Ptr<const ns3::Packet> p, const ns3::Address&, const ns3::Address&) {
    ns3::Ptr<ns3::Packet> c=p->Copy(); ns3::SeqTsHeader h; c->RemoveHeader(h);
    double v=(ns3::Simulator::Now()-h.GetTs()).GetSeconds();
    auto it=d[k].find(h.GetSeq()); if(it==d[k].end()) d[k][h.GetSeq()]=v;
  }
  void connect(ns3::Ptr<ns3::Application> a, int k){ a->TraceConnectWithoutContext("RxWithAddresses", ns3::MakeBoundCallback(&cb,k)); }
  size_t n(int k){return d[k].size();}
  bool has(int k,uint32_t s){return d[k].count(s)>0;}
  double get(int k,uint32_t s){return d[k][s];}
}
""")
ncont=int(sys.argv[1]); nlinks=int(sys.argv[2]); T=float(sys.argv[3]); run=int(sys.argv[4])
dup=int(sys.argv[5]); cw=sys.argv[6]; dlA=int(sys.argv[7]); allA=int(sys.argv[8]); gac="vo"
ns.RngSeedManager.SetSeed(7); ns.RngSeedManager.SetRun(run)
ap=ns.NodeContainer(); ap.Create(1)
sta=ns.NodeContainer(); sta.Create(1+ncont)
wifi=ns.WifiHelper(); wifi.SetStandard(ns.WIFI_STANDARD_80211be)
for l in range(nlinks):
    wifi.SetRemoteStationManager(l,"ns3::ConstantRateWifiManager","DataMode",ns.StringValue("EhtMcs9"),"ControlMode",ns.StringValue("OfdmRate24Mbps"))
phy=ns.SpectrumWifiPhyHelper(nlinks)
ch5=ns.CreateObject[ns.MultiModelSpectrumChannel](); ch5.AddPropagationLossModel(ns.CreateObject[ns.LogDistancePropagationLossModel]())
phy.AddChannel(ch5, ns.WIFI_SPECTRUM_5_GHZ)
phy.Set(0,"ChannelSettings",ns.StringValue("{42, 80, BAND_5GHZ, 0}"))
if nlinks>1:
    ch6=ns.CreateObject[ns.MultiModelSpectrumChannel](); ch6.AddPropagationLossModel(ns.CreateObject[ns.LogDistancePropagationLossModel]())
    phy.AddChannel(ch6, ns.WIFI_SPECTRUM_6_GHZ)
    phy.Set(1,"ChannelSettings",ns.StringValue("{39, 80, BAND_6GHZ, 0}"))
if nlinks>2:
    ch24=ns.CreateObject[ns.MultiModelSpectrumChannel](); ch24.AddPropagationLossModel(ns.CreateObject[ns.LogDistancePropagationLossModel]())
    phy.AddChannel(ch24, ns.WIFI_SPECTRUM_2_4_GHZ)
    phy.Set(2,"ChannelSettings",ns.StringValue("{1, 20, BAND_2_4GHZ, 0}"))
phy.Set("Antennas",ns.UintegerValue(2)); phy.Set("MaxSupportedTxSpatialStreams",ns.UintegerValue(2)); phy.Set("MaxSupportedRxSpatialStreams",ns.UintegerValue(2))
mac=ns.WifiMacHelper(); ssid=ns.Ssid("killer")
mac.SetType("ns3::StaWifiMac","Ssid",ns.SsidValue(ssid))
if allA>0: mac.SetType("ns3::StaWifiMac","Ssid",ns.SsidValue(ssid),"BE_MaxAmpduSize",ns.UintegerValue(allA))
sdev=wifi.Install(phy,mac,sta)
if dup:
    ns.Config.Set("/NodeList/1/DeviceList/0/$ns3::WifiNetDevice/EhtConfiguration/TidToLinkMappingUl",ns.StringValue("6 0; 7 1,2" if nlinks>2 else "6 0; 7 1"))
mac.SetType("ns3::ApWifiMac","Ssid",ns.SsidValue(ssid))
if cw=="agg":
    L=",".join(["0"]*nlinks); M=",".join(["1"]*nlinks); A=",".join(["2"]*nlinks)
    mac.SetEdca(ns.AC_VO,"MinCws",ns.StringValue(L),"MaxCws",ns.StringValue(M),"Aifsns",ns.StringValue(A))
if dlA>0: mac.SetType("ns3::ApWifiMac","Ssid",ns.SsidValue(ssid),"BE_MaxAmpduSize",ns.UintegerValue(dlA))
adev=wifi.Install(phy,mac,ap)
mob=ns.MobilityHelper(); pos=ns.CreateObject[ns.ListPositionAllocator]()
pos.Add(ns.Vector(0,0,0))
import math
for i in range(1+ncont):
    a=2*math.pi*i/(1+ncont); pos.Add(ns.Vector(5*math.cos(a),5*math.sin(a),0))
mob.SetPositionAllocator(pos); mob.SetMobilityModel("ns3::ConstantPositionMobilityModel")
mob.Install(ap); mob.Install(sta)
st=ns.InternetStackHelper(); st.Install(ap); st.Install(sta)
addr=ns.Ipv4AddressHelper(); addr.SetBase(ns.Ipv4Address("10.1.0.0"),ns.Ipv4Mask("255.255.0.0"))
aif=addr.Assign(adev); sif=addr.Assign(sdev)
apA=aif.GetAddress(0)
def udp(src,dst,port,size,interval,tos):
    sink=ns.UdpServerHelper(port); sink.Install(dst.Get(0) if hasattr(dst,'Get') else dst).Start(ns.Seconds(0.5))
def flow(srcnode,dstaddr,dstnode,port,size,interval,tos,start=None):
    srv=ns.UdpServerHelper(port); s=srv.Install(dstnode); s.Start(ns.Seconds(0.5)); s.Stop(ns.Seconds(T+2))
    c=ns.UdpClientHelper(ns.InetSocketAddress(dstaddr,port).ConvertTo())
    c.SetAttribute("MaxPackets",ns.UintegerValue(4294967295)); c.SetAttribute("Interval",ns.TimeValue(ns.Seconds(interval)))
    c.SetAttribute("PacketSize",ns.UintegerValue(size)); c.SetAttribute("Tos",ns.UintegerValue(tos))
    a=c.Install(srcnode); st0=start if start else 1.0+0.0001*(port-9001); a.Start(ns.Seconds(st0)); a.Stop(ns.Seconds(st0+T-1e-6 if start else T+1.5))
    return s.Get(0)
GAME_TOS=0xc0 if gac=="vo" else 0x00
# game uplink STA0 -> AP, 128 B at 128 Hz
g0=flow(sta.Get(0),apA,ap.Get(0),9000,128,1/128.0,0xc0,start=1.2); cppyy.gbl.rec.connect(g0,0)
if dup:
    g1=flow(sta.Get(0),apA,ap.Get(0),9002,128,1/128.0,0xe0,start=1.2); cppyy.gbl.rec.connect(g1,1)
# heavy download AP -> STA0 (BE), offered 1.2 Gb/s
flow(ap.Get(0),sif.GetAddress(0),sta.Get(0),9001,1472,1472*8/1.2e9,0x00)
# contenders: each saturating uplink BE, offered 400 Mb/s
for i in range(ncont):
    flow(sta.Get(1+i),apA,ap.Get(0),9100+i,1472,1472*8/4e8,0x00)
fmh=ns.FlowMonitorHelper(); mon=fmh.InstallAll(); mon.SetAttribute("DelayBinWidth",ns.DoubleValue(1e-5))
ns.Simulator.Stop(ns.Seconds(T+2.5)); ns.Simulator.Run()
mon.CheckForLostPackets()
cls=ns.DynamicCast[ns.Ipv4FlowClassifier](fmh.GetClassifier())
out={}
for it in mon.GetFlowStats():
    fid=it.first; s=it.second; t=cls.FindFlow(fid)
    if t.destinationPort not in (9000,9001): continue
    h=s.delayHistogram; bins=[(h.GetBinStart(i)+h.GetBinWidth(i)/2, h.GetBinCount(i)) for i in range(h.GetNBins()) if h.GetBinCount(i)>0]
    dur=max(1e-9,(s.timeLastRxPacket-s.timeFirstRxPacket).GetSeconds())
    out[int(t.destinationPort)]=dict(rx=int(s.rxPackets),tx=int(s.txPackets),lost=int(s.lostPackets),thr_mbps=s.rxBytes*8/dur/1e6,bins=bins)
ns.Simulator.Destroy()
R=cppyy.gbl.rec
ntx=int(T*128)
d=[]; lost=0; late=[]
for q in range(ntx):
    v=[R.get(k,q) for k in range(1+dup) if R.has(k,q)]
    if v:
        d.append(min(v))
        if min(v)>3e-3: late.append([q,round(min(v)*1e3,2)])
    else: lost+=1
d.sort()
P=lambda q: d[min(len(d)-1,int(q*len(d)))]*1e3
res=dict(ncont=ncont,links=nlinks,T=T,run=run,dup=dup,cw=cw,dlA=dlA,allA=allA,game_tx=ntx,game_rx=len(d),game_lost=lost,
  p50=P(.5),p95=P(.95),p99=P(.99),p999=P(.999),pmax=d[-1]*1e3,dl_mbps=out.get(9001,{}).get("thr_mbps"),
  late=late,copies=[int(R.n(k)) for k in range(1+dup)],delays_ms=[round(x*1e3,4) for x in d])
print(json.dumps(res))
