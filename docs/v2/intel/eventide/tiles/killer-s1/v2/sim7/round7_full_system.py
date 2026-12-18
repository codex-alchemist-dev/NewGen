# Killer S1 V2 round 7: Killer client + router-side features, real long PPDUs. ns-3.44 (pip ns3==3.44.post0), 802.11be.
# ns-3.44 has no Wi-Fi 8 preemption, restricted TWT or NPCA, so each is EMULATED with stock MAC controls (see ROUND-7.md):
#   (none)      round 6 setup (8 neighbours in our BSS, full 5.484 ms PPDUs)
#   pre=1       Wi-Fi 8 TXOP preemption: neighbours/AP BE PPDUs end at a preemption opportunity every po ms; Killer VO
#               contends in the first (VO) sub-window: AIFSN 1, CW 0..1
#   rtwt=1      restricted TWT: one SP of sp ms per game tick; neighbours/AP size every BE PPDU to end before the SP
#               and stay silent inside it; the game tick is aligned to the SP start
#   obss=1      neighbours are an overlapping BSS (own AP) on our primary 80 MHz channels; with npca=1 the Killer BSS
#   npca=1      (with obss=1) our BSS also owns the adjacent 80 MHz of each link and the Killer jumps there while an OBSS PPDU >= thr runs
#               (40 us preamble decode + 50 us switch, 802.11bn simulations use 50 us)
# Every run also records Lane Sense: the Killer polls its own predicted channel access (ChannelAccessManager
# GetBackoffEndFor: decoded PPDU length, NAV, own AIFS + backoff) every 10 us and latches the input when access is
# <= lead us away; the frame is rebuilt on every attempt.
# Usage: python round7_full_system.py key=value ...  (ncont=8 links=2 T=10 run=1 dup=1 pre=0 po=0.5 rtwt=0 sp=0.3 obss=0 npca=0)
import sys, json, math
from ns import ns
import cppyy
cppyy.cppdef(r"""
#include "ns3/core-module.h"
#include "ns3/network-module.h"
#include "ns3/applications-module.h"
#include "ns3/wifi-module.h"
#include "ns3/internet-module.h"
#include "ns3/llc-snap-header.h"
namespace r7 {
  using namespace ns3;
  std::map<uint32_t,double> age; std::vector<double> ppdu; std::map<int,int> drops;
  std::map<uint32_t,int> attempts; std::map<uint32_t,std::vector<double>> txTimes;
  uint64_t conBytes=0;
  void drop(WifiMacDropReason r, Ptr<const WifiMpdu> m){ if(m->GetHeader().IsQosData() && m->GetHeader().GetQosTid()>=6) drops[(int)r]++; }
  void ltx(WifiConstPsduMap psdus, WifiTxVector txv, double w){
    for(auto& kv: psdus){ for(auto& m : *kv.second){ const WifiMacHeader& hd=m->GetHeader();
      if(!hd.IsQosData() || hd.GetQosTid()<6) continue;
      Ptr<Packet> c=m->GetPacket()->Copy(); LlcSnapHeader l; Ipv4Header ip; UdpHeader u; SeqTsHeader st;
      c->RemoveHeader(l); c->RemoveHeader(ip); c->RemoveHeader(u); c->RemoveHeader(st);
      uint32_t q=st.GetSeq(); attempts[q]++; txTimes[q].push_back(Simulator::Now().GetSeconds()); } } }
  void watchLaptop(Ptr<WifiNetDevice> d){ d->GetMac()->TraceConnectWithoutContext("DroppedMpdu", MakeCallback(&drop));
    for(uint8_t l=0;l<d->GetNPhys();l++) d->GetPhy(l)->TraceConnectWithoutContext("PhyTxPsduBegin", MakeCallback(&ltx)); }
  void rx(Ptr<const Packet> p, const Address&, const Address&) {
    Ptr<Packet> c=p->Copy(); SeqTsHeader h; c->RemoveHeader(h);
    if(!age.count(h.GetSeq())) age[h.GetSeq()]=(Simulator::Now()-h.GetTs()).GetSeconds(); }
  void connectRx(Ptr<Application> a){ a->TraceConnectWithoutContext("RxWithAddresses", MakeCallback(&rx)); }
  void conRx(Ptr<const Packet> p, const Address&, const Address&){ if(Simulator::Now().GetSeconds()>1.2) conBytes+=p->GetSize(); }
  void connectConRx(Ptr<Application> a){ a->TraceConnectWithoutContext("RxWithAddresses", MakeCallback(&conRx)); }

  // ---- NPCA: OBSS PPDU watcher ----
  std::vector<double> switchLatch;  // Lane Sense latches at each NPCA switch it schedules itself
  struct Npca { Ptr<WifiMac> lap; std::map<uint8_t,uint8_t> npcaOf; double thr=0.25e-3, pre=40e-6, sw=50e-6, margin=60e-6;
    std::map<uint8_t,double> until; std::map<uint8_t,bool> open; uint32_t jumps=0;
    std::list<WifiContainerQueueType> T{WIFI_QOSDATA_QUEUE};
    Mac48Address ra, ta;
    void Set(uint8_t nl, bool o){ if(open[nl]==o) return; open[nl]=o; auto s=lap->GetMacQueueScheduler();
      if(o){ switchLatch.push_back(Simulator::Now().GetSeconds()); s->UnblockQueues(WifiQueueBlockedReason::WAITING_EMLSR_TRANSITION_DELAY, AC_VO, T, ra, ta, {6,7}, {nl}); jumps++;
             Ptr<QosTxop> vo=lap->GetQosTxop(AC_VO);
             if(vo->GetAccessStatus(nl)==Txop::NOT_REQUESTED && vo->HasFramesToTransmit(nl)) vo->StartAccessAfterEvent(nl, Txop::DIDNT_HAVE_FRAMES_TO_TRANSMIT, Txop::CHECK_MEDIUM_BUSY); }
      else s->BlockQueues(WifiQueueBlockedReason::WAITING_EMLSR_TRANSITION_DELAY, AC_VO, T, ra, ta, {6,7}, {nl}); }
    void Close(uint8_t pl){ if(Simulator::Now().GetSeconds() >= until[pl]-margin-1e-9) Set(npcaOf[pl], false); }
    void Obss(uint8_t pl, double d){ double now=Simulator::Now().GetSeconds(); if(!lap || pl==255 || d<thr) return;
      double end=now+d; bool wasOpen = until[pl] > now;
      if(end>until[pl]) until[pl]=end;
      if(!wasOpen) Simulator::Schedule(Seconds(pre+sw), &Npca::Set, this, npcaOf[pl], true);
      Simulator::Schedule(Seconds(std::max(0.0,end-margin-now)), &Npca::Close, this, pl); }
  };
  Npca npca;
  void obssTx(uint8_t pl, Ptr<WifiPhy> phy, WifiConstPsduMap psdus, WifiTxVector txv, double w){
    double d=WifiPhy::CalculateTxDuration(psdus, txv, phy->GetPhyBand()).GetSeconds(); ppdu.push_back(d); npca.Obss(pl, d); }
  void watchObss(Ptr<WifiNetDevice> dev, bool on){
    for(uint8_t l=0;l<dev->GetNPhys();l++){ Ptr<WifiPhy> p=dev->GetPhy(l);
      if(on) p->TraceConnectWithoutContext("PhyTxPsduBegin", MakeBoundCallback(&obssTx,l,p));
      else   p->TraceConnectWithoutContext("PhyTxPsduBegin", MakeBoundCallback(&obssTx,(uint8_t)255,p)); } }
  void npcaInit(Ptr<WifiNetDevice> lapdev, Ptr<WifiNetDevice> apdev, uint8_t nprim){
    npca.lap=lapdev->GetMac(); npca.ra=apdev->GetMac()->GetAddress(); npca.ta=npca.lap->GetAddress();
    npca.until[255]=0; npca.npcaOf[255]=255;
    for(uint8_t l=0;l<nprim;l++){ npca.npcaOf[l]=l+nprim; npca.open[l+nprim]=true; npca.Set(l+nprim,false); } }
  // our AP never sends its BE downlink on the NPCA channels
  void blockApBe(Ptr<WifiNetDevice> apdev, Ptr<WifiNetDevice> lapdev, std::set<uint8_t> links){
    apdev->GetMac()->GetMacQueueScheduler()->BlockQueues(WifiQueueBlockedReason::WAITING_EMLSR_TRANSITION_DELAY, AC_BE,
      {WIFI_QOSDATA_QUEUE}, lapdev->GetMac()->GetAddress(), apdev->GetMac()->GetAddress(), {0,3}, links); }

  // contender PPDU durations (our-BSS neighbours)
  double spT0=0, spPer=0, spLen=0; uint32_t spViol=0;
  void txdur(Ptr<WifiPhy> phy, WifiConstPsduMap psdus, WifiTxVector txv, double w){
    double d=WifiPhy::CalculateTxDuration(psdus, txv, phy->GetPhyBand()).GetSeconds(); ppdu.push_back(d);
    double now=Simulator::Now().GetSeconds();
    if(spPer>0 && d>1e-4 && now>spT0){ double k=std::floor((now-spT0)/spPer); double a=spT0+k*spPer;
      if(now<a+spLen || now+d>a+spPer) spViol++; } }
  void watch(Ptr<WifiNetDevice> dev){ for(uint8_t l=0;l<dev->GetNPhys();l++){ Ptr<WifiPhy> p=dev->GetPhy(l);
      p->TraceConnectWithoutContext("PhyTxPsduBegin", MakeBoundCallback(&txdur,p)); } }

  // ---- restricted TWT ----
  struct Rtwt { std::vector<Ptr<WifiMac>> macs; std::vector<Mac48Address> ra; double t0, per, sp, rate=960e6, ovh=0.3e-3, step=20e-6, end;
    std::vector<int> state; // -1 blocked, else cap bytes
    void Apply(size_t i, int cap){ if(state[i]==cap) return; Ptr<WifiMac> m=macs[i]; auto s=m->GetMacQueueScheduler();
      std::list<WifiContainerQueueType> T{WIFI_QOSDATA_QUEUE};
      if(cap<0){ s->BlockQueues(WifiQueueBlockedReason::WAITING_EMLSR_TRANSITION_DELAY, AC_BE, T, ra[i], m->GetAddress(), {0,3}); }
      else { m->SetAttribute("BE_MaxAmpduSize", UintegerValue(cap));
        if(state[i]<0){ s->UnblockQueues(WifiQueueBlockedReason::WAITING_EMLSR_TRANSITION_DELAY, AC_BE, T, ra[i], m->GetAddress(), {0,3});
          Ptr<QosTxop> be=m->GetQosTxop(AC_BE);
          for(auto id: m->GetLinkIds()) if(be->GetAccessStatus(id)==Txop::NOT_REQUESTED && be->HasFramesToTransmit(id))
            be->StartAccessAfterEvent(id, Txop::DIDNT_HAVE_FRAMES_TO_TRANSMIT, Txop::CHECK_MEDIUM_BUSY); } }
      state[i]=cap; }
    void Step(){ double now=Simulator::Now().GetSeconds(); if(now>end) return;
      double k=std::floor((now-t0)/per); double spStart=t0+k*per, next=spStart+per;
      int cap;
      if(now>=spStart && now<spStart+sp) cap=-1;
      else { double left=next-now-ovh; double b=left*rate/8*0.75; /* 0.75: EHT MCS9 2SS goodput incl. MPDU/PHY overhead measured ~0.83 of 960 Mb/s */ cap = b<3000 ? -1 : (int)(std::min(b,15523200.0)/4096)*4096; if(cap<4096 && cap>=0) cap=-1; }
      for(size_t i=0;i<macs.size();i++) Apply(i,cap);
      Simulator::Schedule(Seconds(step), &Rtwt::Step, this); }
  };
  Rtwt rtwt;
  void rtwtAdd(Ptr<WifiNetDevice> d, Ptr<WifiNetDevice> peer){ rtwt.macs.push_back(d->GetMac()); rtwt.ra.push_back(peer->GetMac()->GetAddress()); rtwt.state.push_back(-2); }
  void rtwtStart(double t0, double per, double sp, double end){ spT0=t0; spPer=per; spLen=sp; rtwt.t0=t0; rtwt.per=per; rtwt.sp=sp; rtwt.end=end;
    Simulator::Schedule(Seconds(1.05), &Rtwt::Step, &rtwt); }

  // ---- Lane Sense ----
  struct Lane { Ptr<WifiMac> mac; double lead=30e-6, step=10e-6, end; std::vector<double> latch; uint64_t polls=0;
    void Poll(){ double now=Simulator::Now().GetSeconds(); if(now>end) return;
      Ptr<QosTxop> vo=mac->GetQosTxop(AC_VO);
      if(vo->GetWifiMacQueue()->GetNPackets()>0){ double best=1e9;
        for(auto id: mac->GetLinkIds()){ if(vo->GetAccessStatus(id)!=Txop::REQUESTED) continue;
          best=std::min(best, mac->GetChannelAccessManager(id)->GetBackoffEndFor(vo).GetSeconds()); }
        polls++; if(best-now<=lead) latch.push_back(now); }
      Simulator::Schedule(Seconds(step), &Lane::Poll, this); } };
  Lane lane;
  void laneStart(Ptr<WifiNetDevice> d, double end){ lane.mac=d->GetMac(); lane.end=end; Simulator::Schedule(Seconds(1.1), &Lane::Poll, &lane); }

  struct Game : public Object { Ptr<Socket> s; uint32_t seq=0; double tick=1.0/128, t0=1.2, T=10; uint32_t sent=0;
    void Tick(){ if(Simulator::Now().GetSeconds()>t0+T) return; Ptr<Packet> p=Create<Packet>(128-12); SeqTsHeader h; h.SetSeq(seq++); p->AddHeader(h); s->Send(p); sent++;
      Simulator::Schedule(Seconds(tick), &Game::Tick, this); } };
  Ptr<Game> mk(Ptr<Node> n, Ipv4Address dst, uint16_t port, double t0, double T){
    Ptr<Game> g=CreateObject<Game>(); g->t0=t0; g->T=T;
    g->s=Socket::CreateSocket(n, UdpSocketFactory::GetTypeId()); g->s->SetIpTos(0xc0); g->s->Bind(); g->s->Connect(InetSocketAddress(dst,port));
    Simulator::Schedule(Seconds(t0), &Game::Tick, g); return g; }
}
""")
A=dict(ncont=8,links=2,T=10,run=1,dup=1,pre=0,po=0.5,rtwt=0,sp=0.3,obss=0,npca=0,thr=0.25,lead=30)
for kv in sys.argv[1:]:
    k,v=kv.split("="); A[k]=type(A[k])(v) if not isinstance(A[k],str) else v
ncont,T,run=A["ncont"],float(A["T"]),A["run"]
nl=A["links"]; obss=bool(A["obss"]); assert not (obss and A["rtwt"]), "R-TWT quiets only our own BSS"; nlo=nl*2 if (obss and A["npca"]) else nl   # links of our BSS
ns.RngSeedManager.SetSeed(7); ns.RngSeedManager.SetRun(run)
BIG=15523200; RATE=960e6
apn=ns.NodeContainer(); apn.Create(1); lap=ns.NodeContainer(); lap.Create(1); con=ns.NodeContainer(); con.Create(ncont)
oap=ns.NodeContainer(); oap.Create(1 if obss else 0)
chans={}
def chan(band):
    c=ns.CreateObject[ns.MultiModelSpectrumChannel](); c.AddPropagationLossModel(ns.CreateObject[ns.LogDistancePropagationLossModel]()); chans[band]=c
for b in (ns.WIFI_SPECTRUM_5_GHZ, ns.WIFI_SPECTRUM_6_GHZ, ns.WIFI_SPECTRUM_2_4_GHZ): chan(b)
PRIM=["{42, 80, BAND_5GHZ, 0}","{39, 80, BAND_6GHZ, 0}","{155, 80, BAND_5GHZ, 0}","{1, 20, BAND_2_4GHZ, 0}"]
NPCA=["{58, 80, BAND_5GHZ, 0}","{55, 80, BAND_6GHZ, 0}"]      # adjacent 80 MHz of each primary (5250-5330, 6185-6265 MHz)
def mkphy(settings):
    p=ns.SpectrumWifiPhyHelper(len(settings))
    for b,c in chans.items(): p.AddChannel(c,b)
    for l,s in enumerate(settings): p.Set(l,"ChannelSettings",ns.StringValue(s))
    p.Set("Antennas",ns.UintegerValue(2)); p.Set("MaxSupportedTxSpatialStreams",ns.UintegerValue(2)); p.Set("MaxSupportedRxSpatialStreams",ns.UintegerValue(2))
    return p
ours=PRIM[:nl]+(NPCA[:nl] if nlo>nl else [])
def mkwifi(n):
    w=ns.WifiHelper(); w.SetStandard(ns.WIFI_STANDARD_80211be)
    for l in range(n):
        ctl="ErpOfdmRate24Mbps" if (l==3 and nlo==nl) else "OfdmRate24Mbps"
        w.SetRemoteStationManager(l,"ns3::ConstantRateWifiManager","DataMode",ns.StringValue("EhtMcs9"),"ControlMode",ns.StringValue(ctl),"RtsCtsThreshold",ns.UintegerValue(4692))
    return w
cap = int(A["po"]*1e-3*RATE/8) if A["pre"] else BIG
mac=ns.WifiMacHelper()
def settype(t,ssid,**kw):
    args=[t,"Ssid",ns.SsidValue(ns.Ssid(ssid))]
    for k,v in kw.items(): args+=[k,v]
    mac.SetType(*args)
conkw=dict(BE_MaxAmpduSize=ns.UintegerValue(cap),MpduBufferSize=ns.UintegerValue(1024))
# neighbours: in our BSS, or (npca mode) an overlapping BSS on our primary channels only
nw=mkwifi(nl if obss else nlo); nphy=mkphy(PRIM[:nl] if obss else ours)
settype("ns3::StaWifiMac","obss" if obss else "killer",**conkw); cdev=nw.Install(nphy,mac,con)
if obss:
    settype("ns3::ApWifiMac","obss",**conkw); odev=nw.Install(nphy,mac,oap)
w=mkwifi(nlo); phy=mkphy(ours)
settype("ns3::StaWifiMac","killer",MpduBufferSize=ns.UintegerValue(1024)); ldev=w.Install(phy,mac,lap)
if A["pre"]:   # Killer VO in the first (VO) preemption sub-window
    mac.SetEdca(ns.AC_VO,"MinCws",ns.StringValue(",".join(["0"]*nlo)),"MaxCws",ns.StringValue(",".join(["1"]*nlo)),"Aifsns",ns.StringValue(",".join(["1"]*nlo)))
settype("ns3::ApWifiMac","killer",**conkw); adev=w.Install(phy,mac,apn)
if A["dup"]: ns.Config.Set("/NodeList/1/DeviceList/0/$ns3::WifiNetDevice/Mac/VO_Txop/NMaxInflights",ns.UintegerValue(nlo))
mob=ns.MobilityHelper(); pos=ns.CreateObject[ns.ListPositionAllocator](); pos.Add(ns.Vector(0,0,0))
for i in range(1+ncont):
    a=2*math.pi*i/(1+ncont); pos.Add(ns.Vector(5*math.cos(a),5*math.sin(a),0))
if obss: pos.Add(ns.Vector(1.0,0,0))    # OBSS AP 1 m from ours (worst case: heard by everyone)
mob.SetPositionAllocator(pos); mob.SetMobilityModel("ns3::ConstantPositionMobilityModel")
mob.Install(apn); mob.Install(ns.NodeContainer(lap,con))
if obss: mob.Install(oap)
st=ns.InternetStackHelper(); st.Install(apn); st.Install(lap); st.Install(con)
if obss: st.Install(oap)
ad=ns.Ipv4AddressHelper(); ad.SetBase(ns.Ipv4Address("10.1.0.0"),ns.Ipv4Mask("255.255.0.0"))
aif=ad.Assign(adev); lif=ad.Assign(ldev); ad.Assign(cdev)
if obss: oif=ad.Assign(odev)
apA=aif.GetAddress(0); conDst=(oif.GetAddress(0),oap.Get(0)) if obss else (apA,apn.Get(0))
def flow(src,dstaddr,dstnode,port,size,interval,tos,start):
    srv=ns.UdpServerHelper(port); s=srv.Install(dstnode); s.Start(ns.Seconds(0.5))
    c=ns.UdpClientHelper(ns.InetSocketAddress(dstaddr,port).ConvertTo())
    c.SetAttribute("MaxPackets",ns.UintegerValue(4294967295)); c.SetAttribute("Interval",ns.TimeValue(ns.Seconds(interval)))
    c.SetAttribute("PacketSize",ns.UintegerValue(size)); c.SetAttribute("Tos",ns.UintegerValue(tos))
    a=c.Install(src); a.Start(ns.Seconds(start)); a.Stop(ns.Seconds(T+1.5)); return s.Get(0)
R=cppyy.gbl.r7
R.connectRx(flow(lap.Get(0),apA,apn.Get(0),9000,64,1e6,0xc0,100.0))
D=lambda c,i: ns.DynamicCast[ns.WifiNetDevice](c.Get(i))
L=D(ldev,0); AP=D(adev,0)
R.watchLaptop(L)
t0=1.2; tick=1/128
g=R.mk(lap.Get(0),apA,9000,t0,T)
flow(apn.Get(0),lif.GetAddress(0),lap.Get(0),9001,1472,1472*8/1.2e9,0x00,1.0)
for i in range(ncont): R.connectConRx(flow(con.Get(i),conDst[0],conDst[1],9100+i,1472,1472*8/4e8,0x00,1.0+0.0001*i))
if obss:
    for i in range(ncont): R.watchObss(D(cdev,i), True)
    R.watchObss(D(odev,0), True)
else:
    for i in range(ncont): R.watch(D(cdev,i))
if obss and A["npca"]:
    R.npca.thr=A["thr"]*1e-3
    cppyy.cppdef("namespace r7 { void npcaLater(Ptr<WifiNetDevice> l, Ptr<WifiNetDevice> a, uint8_t n){ Simulator::Schedule(Seconds(1.0), &npcaInit, l, a, n); } }")
    R.npcaLater(L, AP, nl)
    cppyy.cppdef("namespace r7 { void blockLater(Ptr<WifiNetDevice> a, Ptr<WifiNetDevice> l, uint8_t n){ std::set<uint8_t> s; for(uint8_t i=n;i<2*n;i++) s.insert(i); Simulator::Schedule(Seconds(0.9), &blockApBe, a, l, s); } }")
    R.blockLater(AP, L, nl)
if A["rtwt"]:
    for i in range(ncont): R.rtwtAdd(D(cdev,i), AP)
    R.rtwtAdd(AP, L)
    R.rtwtStart(t0, tick, A["sp"]*1e-3, t0+T+0.5)
R.lane.lead=A["lead"]*1e-6; R.laneStart(L, t0+T+0.5)
ns.Simulator.Stop(ns.Seconds(T+2.5)); ns.Simulator.Run()
drops={int(p.first):int(p.second) for p in R.drops}
txt={int(p.first):[float(x) for x in p.second] for p in R.txTimes}; att={int(p.first):int(p.second) for p in R.attempts}
ages={int(p.first):float(p.second) for p in R.age}
latch=sorted([float(x) for x in R.lane.latch]+[float(x) for x in R.switchLatch])
conMbps=R.conBytes*8/T/1e6; spViol=int(R.spViol); jumps=int(R.npca.jumps); pp=sorted(x*1e3 for x in R.ppdu)
ns.Simulator.Destroy()
import bisect
sent=int(g.sent); warm=13
seqs=list(range(warm,sent))
hop=sorted(ages[q]*1e3 for q in seqs if q in ages); lost=sum(1 for q in seqs if q not in ages)
STEP=0.0005; fresh=[]; lanes=[]
for q in seqs:
    if q not in ages or q not in txt: continue
    gen_t=t0+q*tick; arr=gen_t+ages[q]
    ok=[t for t in txt[q] if t<=arr-50e-6]; ta=max(ok) if ok else txt[q][0]
    fresh.append((arr-(gen_t+math.floor((ta-gen_t)/STEP+1e-9)*STEP))*1e3)          # Freshest-Slot (0.5 ms game snapshots)
    i=bisect.bisect_right(latch, ta)-1                                             # Lane Sense: latest latch <= attempt start
    lt=latch[i] if i>=0 and latch[i]>=gen_t else gen_t
    lanes.append((arr-lt)*1e3)
fresh.sort(); lanes.sort()
def P(d,q): return round(d[min(len(d)-1,int(q*len(d)))],3) if d else None
def S(d): return dict(p50=P(d,.5),p95=P(d,.95),p99=P(d,.99),p999=P(d,.999),max=round(d[-1],3) if d else None)
ah={}
for q in seqs: a=att.get(q,0); ah[a]=ah.get(a,0)+1
assert len(hop)+lost==len(seqs)
res=dict(A, ticks=len(seqs), lost=lost, drops=drops, attempts_hist=ah, hop=S(hop), fresh=S(fresh), lane=S(lanes),
  neighbour_Mbps=round(conMbps,1), rtwt_sp_violations=spViol, npca_jumps=jumps, ppdu=dict(p50=P(pp,.5),p90=P(pp,.9),max=round(pp[-1],3) if pp else None,n=len(pp)),
  hop_ms=[round(x,4) for x in hop], lane_ms=[round(x,4) for x in lanes])
print(json.dumps(res))
