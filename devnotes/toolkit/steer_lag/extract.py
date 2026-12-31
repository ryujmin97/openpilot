"""rlog -> lat.pkl (조향 지연 분석용). 사용: python3 extract.py <schema_dir> <segs_dir> <out.pkl>
segs_dir/*/rlog.zst 를 읽는다. initData에서는 KEYS의 조향 설정과 커밋만 읽는다."""
import sys
import capnp, zstandard, glob, pickle, numpy as np, pandas as pd
capnp.remove_import_hook()
log=capnp.load(sys.argv[1]+'/log.capnp', imports=[sys.argv[1],sys.argv[1]+'/include'])
KEYS={'SteerActuatorDelay','LatSmoothSec','LateralTorqueCustom','NNFF','NNFFLite','UseLaneLineSpeed','PathOffset','SteerRatioRate','LaneLineCheck'}
out={}
for p in sorted(glob.glob(sys.argv[2]+'/*/rlog.zst')):
  name=p.split('/')[-2]
  data=zstandard.ZstdDecompressor().stream_reader(open(p,'rb')).read()
  rows=[];cur={};info={}
  for e in log.Event.read_multiple_bytes(data, traversal_limit_in_words=2**63):
    w=e.which()
    if w=='initData':
      info['commit']=e.initData.gitCommit
      for kv in e.initData.params.entries:
        if kv.key in KEYS: info[kv.key]=bytes(kv.value).decode(errors='ignore')
    elif w=='carState':
      c=e.carState;cur.update(v=c.vEgo,sa=c.steeringAngleDeg,pressed=c.steeringPressed,st=c.steeringTorque,bl=c.leftBlinker or c.rightBlinker)
    elif w=='carControl': cur.update(lat=e.carControl.latActive)
    elif w=='liveDelay':
      d=e.liveDelay;cur.update(delay=d.lateralDelay,dstat=str(d.status),dcal=d.calPerc,dest=d.lateralDelayEstimate)
    elif w=='liveTorqueParameters':
      d=e.liveTorqueParameters;cur.update(laf=d.latAccelFactorFiltered,fric=d.frictionCoefficientFiltered,use=d.useParams,off=d.latAccelOffsetFiltered)
    elif w=='controlsState':
      c=e.controlsState
      r=dict(t=e.logMonoTime*1e-9,des_c=c.desiredCurvature,act_c=c.curvature,**cur)
      if c.lateralControlState.which()=='torqueState':
        s=c.lateralControlState.torqueState
        r.update(des=s.desiredLateralAccel,act=s.actualLateralAccel,out=s.output,p=s.p,i=s.i,f=s.f,sat=s.saturated,err=s.error)
      rows.append(r)
  out[name]=(info,pd.DataFrame(rows))
pickle.dump(out,open(sys.argv[3],'wb'))
for k,(i,df) in out.items():
  d=df.dropna(subset=['v','lat'])
  l=d[d.lat==True]
  print(k,i,'n',len(df),'v %.0f-%.0f'%(d.v.min()*3.6,d.v.max()*3.6),'lat%%=%.0f'%(100*len(l)/len(d)),'delay',round(float(d.delay.median()),3) if 'delay' in d else None, d.dstat.iloc[-1] if 'dstat' in d else None, 'est',round(float(d.dest.median()),3) if 'dest' in d else None,'laf',round(float(d.laf.median()),2) if 'laf' in d else None,'fr',round(float(d.fric.median()),3) if 'fric' in d else None,'use',d.use.iloc[-1] if 'use' in d else None)
