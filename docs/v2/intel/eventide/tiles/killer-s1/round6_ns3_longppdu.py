# Killer S1 V2, Wi-Fi hop latency with real long PPDUs. ns-3.44 (pip ns3==3.44.post0), 802.11be.
# Usage: python round6_ns3_longppdu.py key=value ...
#   ncont=8 links=2|3|4 T=10 run=1
#   big=1        contenders + AP may aggregate up to the EHT A-MPDU cap (PPDUs up to the 5.484 ms PPDU limit)
#   dup=0|1      laptop keeps each VO game MPDU in flight on every link at once (QosTxop NMaxInflights)
#   Freshest-Slot input age is computed for every run from the same packets (see the end of the script).
#   dlcap=0|N    laptop advertises a small max A-MPDU (AP's BE A-MPDU to the laptop capped at N bytes)
#   cw=std|agg   agg = AP advertises VO CWmin 0 / CWmax 1 (needs AP; reference only)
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
namespace r6 {
  using namespace ns3;
  std::map<uint32_t,double> age;        // seq -> arrival - generation (first copy)
  std::vector<double> ppdu;             // contender PPDU durations (s)
  std::map<int,int> drops;
  void drop(WifiMacDropReason r, Ptr<const WifiMpdu> m){ if(m->GetHeader().IsQosData() && m->GetHeader().GetQosTid()>=6) drops[(int)r]++; }
  void watchDrops(Ptr<WifiNetDevice> d){ d->GetMac()->TraceConnectWithoutContext("DroppedMpdu", MakeCallback(&drop)); }
  // Laptop game MPDU transmissions: first attempt start and attempt count per game sequence number.
  std::map<uint32_t,double> firstTx; std::map<uint32_t,int> attempts; std::map<uint32_t,std::vector<double>> txTimes;
  void ltx(WifiConstPsduMap psdus, WifiTxVector txv, double w){
    for(auto& kv: psdus){ for(auto& m : *kv.second){ const WifiMacHeader& hd=m->GetHeader();
      if(!hd.IsQosData() || hd.GetQosTid()<6) continue;
      Ptr<Packet> c=m->GetPacket()->Copy(); LlcSnapHeader l; Ipv4Header ip; UdpHeader u; SeqTsHeader st;
      c->RemoveHeader(l); c->RemoveHeader(ip); c->RemoveHeader(u); c->RemoveHeader(st);
      uint32_t q=st.GetSeq(); if(!firstTx.count(q)) firstTx[q]=Simulator::Now().GetSeconds(); attempts[q]++; txTimes[q].push_back(Simulator::Now().GetSeconds()); } } }
  void watchTx(Ptr<WifiNetDevice> d){ for(uint8_t l=0;l<d->GetNPhys();l++) d->GetPhy(l)->TraceConnectWithoutContext("PhyTxPsduBegin", MakeCallback(&ltx)); }
  void rx(Ptr<const Packet> p, const Address&, const Address&) {
    Ptr<Packet> c=p->Copy(); SeqTsHeader h; c->RemoveHeader(h);
    if(!age.count(h.GetSeq())) age[h.GetSeq()]=(Simulator::Now()-h.GetTs()).GetSeconds();
  }
  void connectRx(Ptr<Application> a){ a->TraceConnectWithoutContext("RxWithAddresses", MakeCallback(&rx)); }
  void txb(std::string ctx, WifiConstPsduMap psdus, WifiTxVector txv, double w){
    // ctx carries node id; record duration with the PHY's own calculator
    Ptr<WifiPhy> phy; (void)phy;
  }
  void txdur(Ptr<WifiPhy> phy, WifiConstPsduMap psdus, WifiTxVector txv, double w){
    Time d=WifiPhy::CalculateTxDuration(psdus, txv, phy->GetPhyBand());
    ppdu.push_back(d.GetSeconds());
  }
  void watch(Ptr<WifiNetDevice> dev){
    for(uint8_t l=0;l<dev->GetNPhys();l++){ Ptr<WifiPhy> p=dev->GetPhy(l);
      p->TraceConnectWithoutContext("PhyTxPsduBegin", MakeBoundCallback(&txdur,p)); }
  }
  // Game source. Every tick (128 Hz) a snapshot packet is queued. With fresh=1 it also re-snapshots every
  // 0.5 ms while a game packet is still waiting in the VO queue, so the waiting packet is replaced by a newer one.
  struct Game : public Object {
    Ptr<Socket> s; Ptr<WifiNetDevice> dev; uint32_t seq=0; bool fresh=false; double tick=1.0/128, step=0.0005, t0=1.2, T=10;
    uint32_t sent=0, superseded=0, warmseq=0, ticks=0;
    void Send(){ Ptr<Packet> p=Create<Packet>(128-12); SeqTsHeader h; h.SetSeq(seq++); p->AddHeader(h); s->Send(p); sent++; }
    uint32_t Waiting(){ Ptr<WifiMacQueue> q=dev->GetMac()->GetTxopQueue(AC_VO); return q->GetNPackets(); }
    void Tick(){ if(Simulator::Now().GetSeconds()>t0+T) return; if(ticks++==13) warmseq=seq; tickOf.push_back(ticks-1); Send(); Simulator::Schedule(Seconds(tick), &Game::Tick, this);
                 if(fresh) Simulator::Schedule(Seconds(step), &Game::Step, this, 1); }
    // Replace the waiting game packet if it has not started its first transmission; keep stepping while one waits.
    void Step(int k){ if(k*step>=tick-1e-9) return;
      Ptr<WifiMacQueue> q=dev->GetMac()->GetTxopQueue(AC_VO); Ptr<const WifiMpdu> m=q->Peek();
      if(!m) return;
      if(!m->IsInFlight() && !m->HasSeqNoAssigned()){ q->Remove(m); superseded++; tickOf.push_back(ticks-1); Send(); }
      Simulator::Schedule(Seconds(step), &Game::Step, this, k+1); }
    std::vector<uint32_t> tickOf;
  };
  Ptr<Game> mk(Ptr<Node> n, Ipv4Address dst, uint16_t port, Ptr<WifiNetDevice> dev, bool fresh, double T){
    Ptr<Game> g=CreateObject<Game>(); g->dev=dev; g->fresh=fresh; g->T=T;
    g->s=Socket::CreateSocket(n, UdpSocketFactory::GetTypeId()); g->s->SetIpTos(0xc0); g->s->Bind(); g->s->Connect(InetSocketAddress(dst,port));
    Simulator::Schedule(Seconds(g->t0), &Game::Tick, g); return g;
  }
}
""")
A=dict(ncont=8,links=2,T=10,run=1,big=1,dup=0,dlcap=0,cw="std",dl=1,rts=0)
for kv in sys.argv[1:]:
    k,v=kv.split("="); A[k]=type(A[k])(v) if not isinstance(A[k],str) else v
ncont,nl,T,run=A["ncont"],A["links"],float(A["T"]),A["run"]
ns.RngSeedManager.SetSeed(7); ns.RngSeedManager.SetRun(run)
BIG=15523200
apn=ns.NodeContainer(); apn.Create(1); lap=ns.NodeContainer(); lap.Create(1); con=ns.NodeContainer(); con.Create(ncont)
sta=ns.NodeContainer(lap,con)
wifi=ns.WifiHelper(); wifi.SetStandard(ns.WIFI_STANDARD_80211be)
for l in range(nl):
    wifi.SetRemoteStationManager(l,"ns3::ConstantRateWifiManager","DataMode",ns.StringValue("EhtMcs9"),"ControlMode",ns.StringValue("OfdmRate24Mbps") if l!=3 else ns.StringValue("ErpOfdmRate24Mbps"),"RtsCtsThreshold",ns.UintegerValue(A['rts'] if A['rts'] else 4692))
phy=ns.SpectrumWifiPhyHelper(nl)
def chan(band):
    c=ns.CreateObject[ns.MultiModelSpectrumChannel](); c.AddPropagationLossModel(ns.CreateObject[ns.LogDistancePropagationLossModel]()); phy.AddChannel(c,band)
chan(ns.WIFI_SPECTRUM_5_GHZ)
settings=["{42, 80, BAND_5GHZ, 0}","{39, 80, BAND_6GHZ, 0}","{155, 80, BAND_5GHZ, 0}","{1, 20, BAND_2_4GHZ, 0}"]
if nl>1: chan(ns.WIFI_SPECTRUM_6_GHZ)
if nl>3: chan(ns.WIFI_SPECTRUM_2_4_GHZ)
for l in range(nl): phy.Set(l,"ChannelSettings",ns.StringValue(settings[l]))
phy.Set("Antennas",ns.UintegerValue(2)); phy.Set("MaxSupportedTxSpatialStreams",ns.UintegerValue(2)); phy.Set("MaxSupportedRxSpatialStreams",ns.UintegerValue(2))
mac=ns.WifiMacHelper(); ssid=ns.Ssid("killer")
bigkw=dict(BE_MaxAmpduSize=ns.UintegerValue(BIG),MpduBufferSize=ns.UintegerValue(1024)) if A["big"] else dict(MpduBufferSize=ns.UintegerValue(1024))
def settype(t,**kw):
    args=[t,"Ssid",ns.SsidValue(ssid)]
    for k,v in kw.items(): args+= [k,v]
    mac.SetType(*args)
settype("ns3::StaWifiMac",**bigkw)
cdev=wifi.Install(phy,mac,con) if ncont else None
settype("ns3::StaWifiMac",MpduBufferSize=ns.UintegerValue(1024))
ldev=wifi.Install(phy,mac,lap)
apkw=dict(bigkw)
if A["dlcap"]: apkw["BE_MaxAmpduSize"]=ns.UintegerValue(A["dlcap"])
if A["cw"]=="agg":
    mac.SetEdca(ns.AC_VO,"MinCws",ns.StringValue(",".join(["0"]*nl)),"MaxCws",ns.StringValue(",".join(["1"]*nl)),"Aifsns",ns.StringValue(",".join(["2"]*nl)))
settype("ns3::ApWifiMac",**apkw)
adev=wifi.Install(phy,mac,apn)
if A["dup"]:
    ns.Config.Set("/NodeList/1/DeviceList/0/$ns3::WifiNetDevice/Mac/VO_Txop/NMaxInflights",ns.UintegerValue(nl))
mob=ns.MobilityHelper(); pos=ns.CreateObject[ns.ListPositionAllocator](); pos.Add(ns.Vector(0,0,0))
for i in range(1+ncont):
    a=2*math.pi*i/(1+ncont); pos.Add(ns.Vector(5*math.cos(a),5*math.sin(a),0))
mob.SetPositionAllocator(pos); mob.SetMobilityModel("ns3::ConstantPositionMobilityModel"); mob.Install(apn); mob.Install(sta)
st=ns.InternetStackHelper(); st.Install(apn); st.Install(sta)
ad=ns.Ipv4AddressHelper(); ad.SetBase(ns.Ipv4Address("10.1.0.0"),ns.Ipv4Mask("255.255.0.0"))
aif=ad.Assign(adev); lif=ad.Assign(ldev)
if ncont: ad.Assign(cdev)
apA=aif.GetAddress(0)
def flow(src,dstaddr,dstnode,port,size,interval,tos,start):
    srv=ns.UdpServerHelper(port); s=srv.Install(dstnode); s.Start(ns.Seconds(0.5))
    c=ns.UdpClientHelper(ns.InetSocketAddress(dstaddr,port).ConvertTo())
    c.SetAttribute("MaxPackets",ns.UintegerValue(4294967295)); c.SetAttribute("Interval",ns.TimeValue(ns.Seconds(interval)))
    c.SetAttribute("PacketSize",ns.UintegerValue(size)); c.SetAttribute("Tos",ns.UintegerValue(tos))
    a=c.Install(src); a.Start(ns.Seconds(start)); a.Stop(ns.Seconds(T+1.5)); return s.Get(0)
gs=flow(sta.Get(0),apA,apn.Get(0),9000,64,1e6,0xc0,100.0)  # server only (client starts after the end)
cppyy.gbl.r6.connectRx(gs)
ldevp=ns.DynamicCast[ns.WifiNetDevice](ldev.Get(0))
cppyy.gbl.r6.watchDrops(ldevp); cppyy.gbl.r6.watchTx(ldevp)
g=cppyy.gbl.r6.mk(sta.Get(0),apA,9000,ldevp,False,T)
if A['dl']: flow(apn.Get(0),lif.GetAddress(0),sta.Get(0),9001,1472,1472*8/1.2e9,0x00,1.0)
for i in range(ncont): flow(sta.Get(1+i),apA,apn.Get(0),9100+i,1472,1472*8/4e8,0x00,1.0+0.0001*i)
if ncont: cppyy.gbl.r6.watch(ns.DynamicCast[ns.WifiNetDevice](cdev.Get(0)))
ns.Simulator.Stop(ns.Seconds(T+2.5)); ns.Simulator.Run()
R=cppyy.gbl.r6
drops={int(p.first):int(p.second) for p in R.drops}
ftx={int(p.first):float(p.second) for p in R.firstTx}; txt={int(p.first):[float(x) for x in p.second] for p in R.txTimes}; att={int(p.first):int(p.second) for p in R.attempts}
gen={}
ages={int(p.first):float(p.second) for p in R.age}
ns.Simulator.Destroy()
# Warm-up cut: the first 13 ticks (0.1 s) pay one-time ARP and Block Ack setup.
sent=int(g.sent); warm=13; t0=1.2; tick=1/128
seqs=[q for q in range(warm,sent)]
hop=sorted(ages[q]*1e3 for q in seqs if q in ages)          # hop delay: tick (packet creation) to first copy at the AP
lost=sum(1 for q in seqs if q not in ages)
# Freshest-Slot (analysis on the same packets): the game snapshots input every 0.5 ms and the Killer fills the frame
# with the newest snapshot at its first transmission attempt (retries resend the same content). Input age at the AP =
# arrival - newest 0.5 ms snapshot at or before the first attempt.
STEP=0.0005
fresh=[]; fresh_first=[]
for q in seqs:
    if q not in ages or q not in ftx: continue
    gen_t=t0+q*tick; arr=gen_t+ages[q]
    snap=lambda t: gen_t+math.floor((t-gen_t)/STEP+1e-9)*STEP
    # (a) content latched at the first attempt only (retries resend the same MPDU)
    fresh_first.append((arr-snap(ftx[q]))*1e3)
    # (b) Freshest-Slot as proposed: every attempt is a new MPDU carrying the newest snapshot, so the delivered copy
    #     holds the snapshot taken just before the attempt that got through (latest attempt start <= arrival - 50 us)
    ok=[t for t in txt.get(q,[]) if t<=arr-50e-6]
    fresh.append((arr-snap(max(ok) if ok else ftx[q]))*1e3)
fresh_first.sort()
fresh.sort()
def P(d,q): return round(d[min(len(d)-1,int(q*len(d)))],3) if d else None
att_hist={}
for q in seqs:
    a=att.get(q,0); att_hist[a]=att_hist.get(a,0)+1
pp=sorted(x*1e3 for x in R.ppdu)
res=dict(A, ticks=sent-warm, lost=lost, drops=drops, attempts_hist=att_hist,
  hop=dict(p50=P(hop,.5),p95=P(hop,.95),p99=P(hop,.99),p999=P(hop,.999),max=round(hop[-1],3) if hop else None),
  fresh=dict(p50=P(fresh,.5),p95=P(fresh,.95),p99=P(fresh,.99),p999=P(fresh,.999),max=round(fresh[-1],3) if fresh else None),
  fresh_first_attempt=dict(p50=P(fresh_first,.5),p99=P(fresh_first,.99),p999=P(fresh_first,.999)),
  ppdu=dict(p50=P(pp,.5),p90=P(pp,.9),max=round(pp[-1],3) if pp else None, n=len(pp)),
  hop_ms=[round(x,4) for x in hop], fresh_ms=[round(x,4) for x in fresh])
print(json.dumps(res))
