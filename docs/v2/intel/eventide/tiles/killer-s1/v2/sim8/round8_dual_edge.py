# Killer S1 V2 round 8: dual-S1 on two separate routers, and the one-bar edge of coverage. ns-3.44 (pip ns3==3.44.post0).
# Each S1 tile is its own Wi-Fi MLD with its own links; with routers=2 tile 1 joins router A and tile 2 joins router B,
# each router with its own 8 busy neighbours sending full 5.484 ms PPDUs. The game sends every tick on both tiles
# (same sequence number); the server keeps the first copy.
#   routers=1|2  links=2|4 (per tile)  shared=0|1 (router B on router A's channels: one contention domain)
#   dist=5       laptop-to-router distance in m (45 m ~ -80 dBm, one bar); the laptop link then uses IdealWifiManager
#   txboost=0    extra laptop/router transmit power in dB (decided T1 Doherty + DPD)
# Per packet: hop (tick to first copy at either router), Freshest-Slot input age, Lane Sense input age (as round 7).
import sys, json, math, bisect
from ns import ns
import cppyy
cppyy.cppdef(r"""
#include "ns3/core-module.h"
#include "ns3/network-module.h"
#include "ns3/applications-module.h"
#include "ns3/wifi-module.h"
#include "ns3/internet-module.h"
#include "ns3/llc-snap-header.h"
namespace r8 {
  using namespace ns3;
  std::map<uint32_t,double> age[2]; std::map<uint32_t,std::vector<double>> txTimes[2]; std::map<int,int> drops;
  uint64_t conBytes=0;
  void drop(WifiMacDropReason r, Ptr<const WifiMpdu> m){ if(m->GetHeader().IsQosData() && m->GetHeader().GetQosTid()>=6) drops[(int)r]++; }
  void ltx(int k, WifiConstPsduMap psdus, WifiTxVector txv, double w){
    for(auto& kv: psdus){ for(auto& m : *kv.second){ const WifiMacHeader& hd=m->GetHeader();
      if(!hd.IsQosData() || hd.GetQosTid()<6) continue;
      Ptr<Packet> c=m->GetPacket()->Copy(); LlcSnapHeader l; Ipv4Header ip; UdpHeader u; SeqTsHeader st;
      c->RemoveHeader(l); c->RemoveHeader(ip); c->RemoveHeader(u); c->RemoveHeader(st);
      txTimes[k][st.GetSeq()].push_back(Simulator::Now().GetSeconds()); } } }
  void watchTile(Ptr<WifiNetDevice> d, int k){ d->GetMac()->TraceConnectWithoutContext("DroppedMpdu", MakeCallback(&drop));
    for(uint8_t l=0;l<d->GetNPhys();l++) d->GetPhy(l)->TraceConnectWithoutContext("PhyTxPsduBegin", MakeBoundCallback(&ltx,k)); }
  void rx(int k, Ptr<const Packet> p, const Address&, const Address&){ Ptr<Packet> c=p->Copy(); SeqTsHeader h; c->RemoveHeader(h);
    if(!age[k].count(h.GetSeq())) age[k][h.GetSeq()]=(Simulator::Now()-h.GetTs()).GetSeconds(); }
  void connectRx(Ptr<Application> a, int k){ a->TraceConnectWithoutContext("RxWithAddresses", MakeBoundCallback(&rx,k)); }
  void conRx(Ptr<const Packet> p, const Address&, const Address&){ if(Simulator::Now().GetSeconds()>1.2) conBytes+=p->GetSize(); }
  void connectConRx(Ptr<Application> a){ a->TraceConnectWithoutContext("RxWithAddresses", MakeCallback(&conRx)); }
  struct Lane { Ptr<WifiMac> mac; double lead=30e-6, step=10e-6, end; std::vector<double> latch;
    void Poll(){ double now=Simulator::Now().GetSeconds(); if(now>end) return;
      Ptr<QosTxop> vo=mac->GetQosTxop(AC_VO);
      if(vo->GetWifiMacQueue()->GetNPackets()>0){ double best=1e9;
        for(auto id: mac->GetLinkIds()){ if(vo->GetAccessStatus(id)!=Txop::REQUESTED) continue;
          best=std::min(best, mac->GetChannelAccessManager(id)->GetBackoffEndFor(vo).GetSeconds()); }
        if(best-now<=lead) latch.push_back(now); }
      Simulator::Schedule(Seconds(step), &Lane::Poll, this); } };
  Lane lane[2];
  void laneStart(Ptr<WifiNetDevice> d, int k, double end){ lane[k].mac=d->GetMac(); lane[k].end=end; Simulator::Schedule(Seconds(1.1), &Lane::Poll, &lane[k]); }
  struct Game : public Object { std::vector<Ptr<Socket>> s; uint32_t seq=0; double tick=1.0/128, t0=1.2, T=10; uint32_t sent=0;
    void Tick(){ if(Simulator::Now().GetSeconds()>t0+T) return;
      for(auto& so: s){ Ptr<Packet> p=Create<Packet>(128-12); SeqTsHeader h; h.SetSeq(seq); p->AddHeader(h); so->Send(p); }
      seq++; sent++; Simulator::Schedule(Seconds(tick), &Game::Tick, this); } };
  Ptr<Game> mk(double t0, double T){ Ptr<Game> g=CreateObject<Game>(); g->t0=t0; g->T=T; Simulator::Schedule(Seconds(t0), &Game::Tick, g); return g; }
  void addSock(Ptr<Game> g, Ptr<Node> n, Ipv4Address src, Ipv4Address dst, uint16_t port){
    Ptr<Socket> s=Socket::CreateSocket(n, UdpSocketFactory::GetTypeId()); s->SetIpTos(0xc0);
    s->Bind(InetSocketAddress(src,0)); s->Connect(InetSocketAddress(dst,port)); g->s.push_back(s); }
}
""")
A=dict(ncont=8,links=2,T=10,run=1,routers=2,shared=0,dist=5.0,txboost=0.0,lead=30)
for kv in sys.argv[1:]:
    k,v=kv.split("="); A[k]=type(A[k])(v) if not isinstance(A[k],str) else v
nl,T,run,NR=A["links"],float(A["T"]),A["run"],A["routers"]
ns.RngSeedManager.SetSeed(7); ns.RngSeedManager.SetRun(run)
BIG=15523200; edge=A["dist"]>10
CH={0:["{42, 80, BAND_5GHZ, 0}","{39, 80, BAND_6GHZ, 0}","{155, 80, BAND_5GHZ, 0}","{1, 20, BAND_2_4GHZ, 0}"],
    1:["{106, 80, BAND_5GHZ, 0}","{71, 80, BAND_6GHZ, 0}","{138, 80, BAND_5GHZ, 0}","{11, 20, BAND_2_4GHZ, 0}"]}
if A["shared"]: CH[1]=CH[0]
chans={}
for b in (ns.WIFI_SPECTRUM_5_GHZ, ns.WIFI_SPECTRUM_6_GHZ, ns.WIFI_SPECTRUM_2_4_GHZ):
    c=ns.CreateObject[ns.MultiModelSpectrumChannel](); c.AddPropagationLossModel(ns.CreateObject[ns.LogDistancePropagationLossModel]()); chans[b]=c
def mkphy(r, boost=0.0):
    p=ns.SpectrumWifiPhyHelper(nl)
    for b,c in chans.items(): p.AddChannel(c,b)
    for l in range(nl): p.Set(l,"ChannelSettings",ns.StringValue(CH[r][l]))
    p.Set("Antennas",ns.UintegerValue(2)); p.Set("MaxSupportedTxSpatialStreams",ns.UintegerValue(2)); p.Set("MaxSupportedRxSpatialStreams",ns.UintegerValue(2))
    if boost: p.Set("TxPowerStart",ns.DoubleValue(16.0206+boost)); p.Set("TxPowerEnd",ns.DoubleValue(16.0206+boost))
    return p
def mkwifi(ideal):
    w=ns.WifiHelper(); w.SetStandard(ns.WIFI_STANDARD_80211be)
    for l in range(nl):
        ctl="ErpOfdmRate24Mbps" if l==3 else "OfdmRate24Mbps"
        if ideal: w.SetRemoteStationManager(l,"ns3::IdealWifiManager","RtsCtsThreshold",ns.UintegerValue(4692))
        else: w.SetRemoteStationManager(l,"ns3::ConstantRateWifiManager","DataMode",ns.StringValue("EhtMcs9"),"ControlMode",ns.StringValue(ctl),"RtsCtsThreshold",ns.UintegerValue(4692))
    return w
mac=ns.WifiMacHelper()
def settype(t,ssid,**kw):
    args=[t,"Ssid",ns.SsidValue(ns.Ssid(ssid))]
    for k,v in kw.items(): args+=[k,v]
    mac.SetType(*args)
big=dict(BE_MaxAmpduSize=ns.UintegerValue(BIG),MpduBufferSize=ns.UintegerValue(1024))
lap=ns.NodeContainer(); lap.Create(1)
st=ns.InternetStackHelper(); st.Install(lap)
mob=ns.MobilityHelper(); mob.SetMobilityModel("ns3::ConstantPositionMobilityModel")
R=cppyy.gbl.r8; D=lambda c,i: ns.DynamicCast[ns.WifiNetDevice](c.Get(i))
t0=1.2; tick=1/128
g=R.mk(t0,T)
def flow(src,dstaddr,dstnode,port,size,interval,tos,start):
    srv=ns.UdpServerHelper(port); s=srv.Install(dstnode); s.Start(ns.Seconds(0.5))
    c=ns.UdpClientHelper(ns.InetSocketAddress(dstaddr,port).ConvertTo())
    c.SetAttribute("MaxPackets",ns.UintegerValue(4294967295)); c.SetAttribute("Interval",ns.TimeValue(ns.Seconds(interval)))
    c.SetAttribute("PacketSize",ns.UintegerValue(size)); c.SetAttribute("Tos",ns.UintegerValue(tos))
    a=c.Install(src); a.Start(ns.Seconds(start)); a.Stop(ns.Seconds(T+1.5)); return s.Get(0)
pos=ns.CreateObject[ns.ListPositionAllocator]()
pos.Add(ns.Vector(A["dist"],0.3,0))                       # laptop
tiles=[]
for r in range(NR):
    ssid=f"router{r}"; cx=2.0*r                            # routers 2 m apart; neighbours on a 5 m circle around each
    ap=ns.NodeContainer(); ap.Create(1); con=ns.NodeContainer(); con.Create(A["ncont"])
    pos.Add(ns.Vector(cx,0,0))
    for i in range(A["ncont"]):
        a=2*math.pi*(i+1)/(A["ncont"]+1)+0.3*r; pos.Add(ns.Vector(cx+5*math.cos(a),5*math.sin(a),0))
    settype("ns3::StaWifiMac",ssid,**big); cdev=mkwifi(False).Install(mkphy(r),mac,con)
    settype("ns3::StaWifiMac",ssid,MpduBufferSize=ns.UintegerValue(1024)); ldev=mkwifi(edge).Install(mkphy(r,A["txboost"]),mac,lap)
    settype("ns3::ApWifiMac",ssid,**big); adev=mkwifi(edge).Install(mkphy(r,A["txboost"]),mac,ap)
    st.Install(ap); st.Install(con)
    ad=ns.Ipv4AddressHelper(); ad.SetBase(ns.Ipv4Address(f"10.{r+1}.0.0"),ns.Ipv4Mask("255.255.0.0"))
    aif=ad.Assign(adev); lif=ad.Assign(ldev); ad.Assign(cdev)
    tiles.append((ap,con,adev,ldev,cdev,aif,lif))
mob.SetPositionAllocator(pos); mob.Install(lap)
for ap,con,*_ in tiles: mob.Install(ap); mob.Install(con)
if True:
    for k,(ap,con,adev,ldev,cdev,aif,lif) in enumerate(tiles):
        devidx=k   # laptop DeviceList index: loopback is not a NetDevice in ns-3 DeviceList; wifi devices are 0..NR-1
        ns.Config.Set(f"/NodeList/0/DeviceList/{devidx}/$ns3::WifiNetDevice/Mac/VO_Txop/NMaxInflights",ns.UintegerValue(nl))
        apA=aif.GetAddress(0)
        R.connectRx(flow(lap.Get(0),apA,ap.Get(0),9000,64,1e6,0xc0,100.0), k)
        R.addSock(g, lap.Get(0), lif.GetAddress(0), apA, 9000)
        R.watchTile(D(ldev,0), k); R.laneStart(D(ldev,0), k, t0+T+0.5)
        R.lane[k].lead=A["lead"]*1e-6
        flow(ap.Get(0),lif.GetAddress(0),lap.Get(0),9001+k,1472,1472*8/1.2e9,0x00,1.0)
        for i in range(A["ncont"]): R.connectConRx(flow(con.Get(i),apA,ap.Get(0),9100+i,1472,1472*8/4e8,0x00,1.0+0.0001*i))
ns.Simulator.Stop(ns.Seconds(T+2.5)); ns.Simulator.Run()
ages=[{int(p.first):float(p.second) for p in R.age[k]} for k in range(NR)]
txt=[{int(p.first):[float(x) for x in p.second] for p in R.txTimes[k]} for k in range(NR)]
latch=[sorted(float(x) for x in R.lane[k].latch) for k in range(NR)]
drops={int(p.first):int(p.second) for p in R.drops}; conMbps=R.conBytes*8/T/1e6/NR
ns.Simulator.Destroy()
sent=int(g.sent); warm=13; seqs=list(range(warm,sent)); STEP=0.0005
hop=[]; fresh=[]; lanes=[]; lost=0; wins=[0]*NR; per=[[] for _ in range(NR)]
for q in seqs:
    for k in range(NR):
        if q in ages[k]: per[k].append(ages[k][q]*1e3)
    c=[(ages[k][q],k) for k in range(NR) if q in ages[k]]
    if not c: lost+=1; continue
    a,k=min(c); wins[k]+=1; hop.append(a*1e3)
    gen_t=t0+q*tick; arr=gen_t+a; tt=txt[k].get(q,[])
    ok=[t for t in tt if t<=arr-50e-6]; ta=max(ok) if ok else (tt[0] if tt else gen_t)
    fresh.append((arr-(gen_t+math.floor((ta-gen_t)/STEP+1e-9)*STEP))*1e3)
    i=bisect.bisect_right(latch[k], ta)-1; lt=latch[k][i] if i>=0 and latch[k][i]>=gen_t else gen_t
    lanes.append((arr-lt)*1e3)
for v in [hop,fresh,lanes]+per: v.sort()
assert len(hop)+lost==len(seqs)
def P(d,q): return round(d[min(len(d)-1,int(q*len(d)))],3) if d else None
def S(d): return dict(p50=P(d,.5),p95=P(d,.95),p99=P(d,.99),p999=P(d,.999),max=round(d[-1],3) if d else None)
print(json.dumps(dict(A, ticks=len(seqs), lost=lost, drops=drops, wins=wins, hop=S(hop), fresh=S(fresh), lane=S(lanes),
  per_tile_hop=[S(p) for p in per], per_tile_lost=[len(seqs)-len(p) for p in per], neighbour_Mbps_per_router=round(conMbps,1),
  hop_ms=[round(x,4) for x in hop], lane_ms=[round(x,4) for x in lanes])))
