# Killer S1 Wi-Fi hop latency, ns-3.44 (pip ns3 3.44.post0), 802.11be.
# Usage: hop.py ncont game_ac(vo|be) nlinks simtime run
import sys, json
from ns import ns
ncont=int(sys.argv[1]); gac=sys.argv[2]; nlinks=int(sys.argv[3]); T=float(sys.argv[4]); run=int(sys.argv[5])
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
phy.Set("Antennas",ns.UintegerValue(2)); phy.Set("MaxSupportedTxSpatialStreams",ns.UintegerValue(2)); phy.Set("MaxSupportedRxSpatialStreams",ns.UintegerValue(2))
mac=ns.WifiMacHelper(); ssid=ns.Ssid("killer")
mac.SetType("ns3::StaWifiMac","Ssid",ns.SsidValue(ssid))
sdev=wifi.Install(phy,mac,sta)
mac.SetType("ns3::ApWifiMac","Ssid",ns.SsidValue(ssid))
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
def flow(srcnode,dstaddr,dstnode,port,size,interval,tos):
    srv=ns.UdpServerHelper(port); s=srv.Install(dstnode); s.Start(ns.Seconds(0.5)); s.Stop(ns.Seconds(T+1))
    c=ns.UdpClientHelper(ns.InetSocketAddress(dstaddr,port).ConvertTo())
    c.SetAttribute("MaxPackets",ns.UintegerValue(4294967295)); c.SetAttribute("Interval",ns.TimeValue(ns.Seconds(interval)))
    c.SetAttribute("PacketSize",ns.UintegerValue(size)); c.SetAttribute("Tos",ns.UintegerValue(tos))
    a=c.Install(srcnode); a.Start(ns.Seconds(1.0+0.001*port%7)); a.Stop(ns.Seconds(T+1))
GAME_TOS=0xc0 if gac=="vo" else 0x00
# game uplink STA0 -> AP, 128 B at 128 Hz
flow(sta.Get(0),apA,ap.Get(0),9000,128,1/128.0,GAME_TOS)
# heavy download AP -> STA0 (BE), offered 1.2 Gb/s
flow(ap.Get(0),sif.GetAddress(0),sta.Get(0),9001,1472,1472*8/1.2e9,0x00)
# contenders: each saturating uplink BE, offered 400 Mb/s
for i in range(ncont):
    flow(sta.Get(1+i),apA,ap.Get(0),9100+i,1472,1472*8/4e8,0x00)
fmh=ns.FlowMonitorHelper(); mon=fmh.InstallAll(); mon.SetAttribute("DelayBinWidth",ns.DoubleValue(1e-5))
ns.Simulator.Stop(ns.Seconds(T+1.5)); ns.Simulator.Run()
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
def pct(bins,q):
    n=sum(c for _,c in bins); acc=0
    for v,c in bins:
        acc+=c
        if acc>=q*n: return v*1e3
g=out.get(9000,{}); b=g.get('bins',[])
res=dict(ncont=ncont,ac=gac,links=nlinks,T=T,run=run,game_rx=g.get('rx'),game_tx=g.get('tx'),game_lost=g.get('lost'),
  p50=pct(b,.5),p95=pct(b,.95),p99=pct(b,.99),p999=pct(b,.999),pmax=(max(v for v,_ in b)*1e3 if b else None),
  dl_mbps=out.get(9001,{}).get("thr_mbps"),bins=b)
print(json.dumps(res))
