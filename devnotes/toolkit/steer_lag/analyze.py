"""lat.pkl -> 지연/추종 지표. 사용: python3 analyze.py <lat.pkl>
lag: 목표 대비 실제 횡가속의 상관 최대 지연(s). eNN: 목표를 NN*10ms 늦춰 실제와 비교한 RMS.
ratio: 커브(|목표|>0.7, 1.5초 이상) 실제 최고/목표 최고. 제외: 핸들 입력·방향지시등 앞뒤 1초, 36km/h 미만."""
import sys
import pickle,numpy as np,pandas as pd
out=pickle.load(open(sys.argv[1],'rb'))
DT=0.01
curves=[];tot=[];st=[]
for k,(info,df) in out.items():
  d=df.dropna(subset=['v','des']).reset_index(drop=True)
  bad=pd.Series((d.pressed.astype(bool))|(d.bl.astype(bool))|(~d.lat.astype(bool))|(d.v<10))
  bad=bad.rolling(201,center=True,min_periods=1).max().astype(bool).values
  des=d.des.values; act=d.act.values; good=~bad
  hp=lambda x: x-pd.Series(x).rolling(400,center=True,min_periods=1).mean().values
  a,b=hp(des),hp(act)
  lags=range(0,80,2)
  cc=[np.corrcoef(a[good&np.roll(good,-L)][:],np.roll(b,-L)[good&np.roll(good,-L)])[0,1] for L in lags]
  L=list(lags)[int(np.argmax(cc))]
  rms={}
  for D in (0,15,25,35,45):
    m=good&np.roll(good,D); m[:D]=False
    rms[D]=np.sqrt(np.mean((np.roll(des,D)-act)[m]**2))
  straight=good&(np.abs(des)<0.4)
  tot.append(dict(seg=k[-18:],kmh=round(d.v[good].mean()*3.6) if good.sum() else 0,good_s=int(good.sum()*DT),lag=L*DT,corr=round(max(cc),2),
     e0=rms[0],e15=rms[15],e25=rms[25],e35=rms[35],e45=rms[45],des_hp=np.std(a[straight]),act_hp=np.std(b[straight]),maxdes=np.abs(des[good]).max() if good.sum() else 0,sat=int(d.sat[good].sum())))
  m=good&(np.abs(des)>0.7)
  i=0;n=len(d)
  while i<n:
    if m[i]:
      j=i
      while j<n and m[j] and np.sign(des[j])==np.sign(des[i]): j+=1
      if j-i>=150:
        s=np.sign(des[i]); w=slice(max(i-100,0),min(j+100,n))
        pk_d=(s*des[w]).max(); pk_a=(s*act[w]).max()
        ent=slice(max(i-50,0),i+100)
        curves.append(dict(seg=k[-18:],t=round(i*DT,1),dur=(j-i)*DT,kmh=round(d.v[i:j].mean()*3.6),pk_des=pk_d,pk_act=pk_a,ratio=pk_a/pk_d,
          mean_ratio=(s*act[i:j]).mean()/(s*des[i:j]).mean(), ent_err=(s*(des-act))[ent].mean(), ent_p=(s*d.p.values)[ent].mean(), ent_i=(s*d.i.values)[ent].mean(),
          pressed=bool(d.pressed[w].any())))
      i=j
    else:i+=1
pd.set_option('display.width',220)
print(pd.DataFrame(tot).round(3).to_string(index=False))
c=pd.DataFrame(curves);print(c.round(2).to_string(index=False))
if len(c): print(c[['ratio','mean_ratio','ent_err','ent_p','ent_i']].describe().round(2))
