import sys,os,math
exec(open('r.py').read())
from openpilot.cereal import car
from openpilot.selfdrive.controls.lib.longitudinal_planner import LongitudinalPlanner
from openpilot.selfdrive.carrot.carrot_functions import CarrotPlanner
from openpilot.selfdrive.carrot.radar import effective_radar_track_mode
import openpilot.selfdrive.carrot.radar_motion.controller as C
from openpilot.selfdrive.carrot.radar.radard_dpath import _yaw_rate
ON=int(sys.argv[1]); CL=int(sys.argv[2]); ts,te=float(sys.argv[3]),float(sys.argv[4])
C.VISION_CLOSING_BIAS_MAX_MPS=float(os.environ.get('CAP',str(C.VISION_CLOSING_BIAS_MAX_MPS))); C.VISION_CLOSING_BIAS_START_MPS=float(os.environ.get('ST','0.5'))
if not ON: C.VISION_CLOSING_BIAS_MAX_MPS=0.0
ALL=list(msgs())
CP=next(m.carParams for m in ALL if m.which()=='carParams')
mode=effective_radar_track_mode(CP.brand,CP.radarUnavailable,0)
ctl=C.DPathRadarController(prefer_corner_radar=False,enable_radar_tracks=mode,cut_in_sensitivity=C.PRODUCTION_CUT_IN_SENSITIVITY if hasattr(C,'PRODUCTION_CUT_IN_SENSITIVITY') else 3,front_radar_measurement_delay_s=float(CP.radarDelay),production_live_tracks=True)
planner=LongitudinalPlanner(CP); carrot=CarrotPlanner()
class SM(dict):
    def __init__(s):
        super().__init__(); s.logMonoTime={}
        class T(dict):
            def __missing__(d,k): return True
        s.valid=T(); s.alive=T(); s.updated=T(); s.seen=T(); s.recv_time=T(); s.frame=0; s.recv_frame=T()
    def all_checks(s,*a,**k): return True
sm=SM()
NEED=['carControl','carState','controlsState','liveParameters','liveTracks','modelV2','selfdriveState','carrotMan','livePose']
t0=next(m.logMonoTime for m in ALL if m.which()=='carState')
dx=dv=0.0; v=a=None; cmd=0.0; lastt=None; logplan=0.0; out=[]; acq=False
for m in ALL:
    w=m.which()
    if w=='longitudinalPlan': logplan=m.longitudinalPlan.aTarget
    if w not in NEED: continue
    sm[w]=getattr(m,w); sm.logMonoTime[w]=m.logMonoTime
    if w!='modelV2' or any(k not in sm for k in NEED): continue
    t=(m.logMonoTime-t0)/1e9
    if t>te: break
    cs=sm['carState']; vlog=cs.vEgo; dt=0.05 if lastt is None else t-lastt; lastt=t
    closed=CL and t>=ts
    if closed:
        if v is None: v,a=vlog,cs.aEgo; cmd=cs.aEgo
        a+=(cmd-a)*min(1,dt/0.3); v+=a*dt; dx+=(v-vlog)*dt; dv=v-vlog
    orig={k:sm[k] for k in ('carState','modelV2','liveTracks')}
    if closed:
        c=cs.as_builder(); c.vEgo=v; c.aEgo=a; c.vEgoCluster=cs.vEgoCluster+dv; sm['carState']=c
        md=orig['modelV2'].as_builder()
        for ld in md.leadsV3: ld.x=[x-dx for x in ld.x]
        md.velocity.x=[x+dv for x in md.velocity.x]; sm['modelV2']=md
        lt=orig['liveTracks'].as_builder()
        pts=[p for p in orig['liveTracks'].points]
        keep=[p for p in pts if acq or p.dRel-dx<=68.7]
        if keep: acq=True
        if not pts: acq=False
        nl=lt.init('points',len(keep))
        for i,p in enumerate(keep):
            nl[i]=p; nl[i].dRel=p.dRel-dx; nl[i].vRel=p.vRel-dv
        sm['liveTracks']=lt
    mt=1e-9*(sm['modelV2'].timestampEof or sm.logMonoTime['modelV2'])
    if mt<=0: mt=sm.logMonoTime['modelV2']*1e-9
    o=ctl.update(time_s=sm.logMonoTime['modelV2']*1e-9,v_ego=float(sm['carState'].vEgo),radar_points=sm['liveTracks'].points,model=sm['modelV2'],yaw_rate_rad_s=_yaw_rate(sm['livePose']),radar_to_model_time_s=(sm.logMonoTime['modelV2']-sm.logMonoTime['liveTracks'])*1e-9)
    rs=log.RadarState.new_message()
    E=C.__dict__
    from openpilot.selfdrive.carrot.radar.radard_dpath import empty_lead
    rs.leadOne=o.lead_one or empty_lead(); rs.leadTwo=o.lead_two or empty_lead(); rs.leadCutInRisk=o.lead_cutin_risk or empty_lead()
    rs.leadsCutIn=o.leads_cutin; rs.leadsCenter=o.leads_center; rs.leadsLeft=o.leads_left; rs.leadsRight=o.leads_right
    sm['radarState']=rs; sm.logMonoTime['radarState']=sm.logMonoTime['carState']
    planner.update(sm,carrot)
    cmd=planner.output_a_target
    l=rs.leadOne
    out.append((t,cmd,logplan,l.status,l.radar,l.dRel,l.vLead,v if closed else vlog))
    sm.update(orig)
import pickle; pickle.dump(out,open(f'{os.environ.get('P','')}out_{ON}_{CL}_{int(ts)}.pkl','wb'))
