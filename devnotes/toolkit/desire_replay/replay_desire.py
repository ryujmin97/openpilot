#!/usr/bin/env python3
"""DesireHelper를 rlog 입력으로 open-loop 재생해 로그 modelV2.meta.desire와 비교한다(339cha, 실차 검증 아님).
사용: replay_desire.py <rlog.zst> <schema_dir> <repo_dir> [t_from t_to]
schema_dir: 로그 기록 커밋의 log/custom/deprecated/car.capnp + include/c++.capnp
repo_dir: 재생할 커밋의 openpilot/ 트리가 있는 폴더(Params 값은 로그 initData에서 읽는다).
시각은 첫 carState 기준 초. 조향 중단 여부는 로그의 carControl.latActive를 그대로 쓴다.
"""
import sys, types
import capnp, zstandard

if len(sys.argv) < 4:
  sys.exit(__doc__)
rlog, schema, repo = sys.argv[1:4]
t_from, t_to = (float(sys.argv[4]), float(sys.argv[5])) if len(sys.argv) > 5 else (0.0, 1e9)
sys.path.insert(0, repo)
capnp.remove_import_hook()
log = capnp.load(schema + '/log.capnp', imports=[schema])
with open(rlog, 'rb') as f:
  evs = list(log.Event.read_multiple_bytes(zstandard.ZstdDecompressor().stream_reader(f).read()))
PAR = next(({x.key: x.value.decode(errors='replace') for x in e.initData.params.entries}
            for e in evs if e.which() == 'initData'), {})

class Params:
  def get_int(self, k): return int(float(PAR.get(k) or 0))
  def get_float(self, k): return float(PAR.get(k) or 0)
  def get_bool(self, k): return PAR.get(k) == '1'

def stub(name, **kw):
  m = types.ModuleType(name)
  m.__dict__.update(kw)
  sys.modules[name] = m

stub('openpilot.cereal', log=log)
stub('openpilot.common.params', Params=Params)
stub('openpilot.common.realtime', DT_MDL=0.05, DT_CTRL=0.01)
stub('openpilot.common.constants', CV=types.SimpleNamespace(KPH_TO_MS=1 / 3.6, MS_TO_KPH=3.6))
from openpilot.selfdrive.controls.lib.desire_helper import DesireHelper

NAMES = {0: 'none', 1: 'turnLeft', 2: 'turnRight'}
helper, last, t0, total, match, prev = DesireHelper(), {}, None, 0, 0, None
for e in evs:
  w = e.which()
  if w in ('carState', 'carControl', 'carrotMan', 'radarState'):
    last[w] = getattr(e, w)
    if w == 'carState' and t0 is None:
      t0 = e.logMonoTime
  if w != 'modelV2' or len(last) < 4:
    continue
  m, cs = e.modelV2, last['carState']
  ds = list(m.meta.desireState)
  d = int(helper.update(cs, m, last['carControl'].latActive, ds[3] + ds[4], last['carrotMan'], last['radarState']))
  new, old, t = NAMES.get(d, str(d)), str(m.meta.desire), (e.logMonoTime - t0) / 1e9
  total += 1
  match += new == old
  key = (new, old, helper.maneuver_type, cs.leftBlinker, cs.rightBlinker, last['carControl'].latActive)
  if t_from <= t <= t_to and key != prev:
    print(f"t={t:6.2f} replay={new:12} log={old:12} type={helper.maneuver_type:11} lat={last['carControl'].latActive} "
          f"blink={cs.leftBlinker}/{cs.rightBlinker} v={cs.vEgo * 3.6:4.1f} ang={cs.steeringAngleDeg:6.1f}")
  prev = key
print(f"match {match}/{total}")
