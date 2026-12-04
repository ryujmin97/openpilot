import ast
import math
from functools import partial
from numbers import Number
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np
import pytest

from openpilot.cereal import car, log
from openpilot.common.realtime import DT_CTRL
from openpilot.common.constants import CV
from opendbc.car.vehicle_model import VehicleModel
from opendbc.car.interfaces import CarInterfaceBase
from openpilot.selfdrive.controls.lib.drive_helpers import clip_curvature, get_lag_adjusted_curvature, laneless_curvature_smooth_tau
from openpilot.selfdrive.controls.lib.latcontrol import MIN_LATERAL_CONTROL_SPEED
from openpilot.selfdrive.controls.lib.latcontrol_torque import LatControlTorque
from openpilot.selfdrive.controls.lib.lateral_readiness import LateralStartupGate, lateral_vehicle_parameters
from openpilot.selfdrive.controls.lib.steer_ratio import resolve_vehicle_model_steer_ratio
from openpilot.selfdrive.controls.tests.test_lateral_readiness import Messages


def control_fixture():
  # Execute the complete production state_control and actual torque controller,
  # replacing only IPC/settings, the longitudinal loop and hardware construction.
  path = Path(__file__).parents[1] / 'controlsd.py'
  tree = ast.parse(path.read_text(encoding='utf8'))
  cls = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == 'Controls')
  names = {'lateral_control_allowed', 'state_control'}
  nodes = [n for n in tree.body + cls.body if isinstance(n, ast.FunctionDef) and n.name in names]
  ns = {'math': math, 'np': np, 'Number': Number, 'car': car, 'DT_CTRL': DT_CTRL, 'CV': CV,
        'MIN_LATERAL_CONTROL_SPEED': MIN_LATERAL_CONTROL_SPEED, 'LaneChangeState': log.LaneChangeState,
        'LaneChangeDirection': log.LaneChangeDirection, 'ACTUATOR_FIELDS': tuple(car.CarControl.Actuators.schema.fields),
        'clip_curvature': clip_curvature, 'get_lag_adjusted_curvature': get_lag_adjusted_curvature,
        'laneless_curvature_smooth_tau': laneless_curvature_smooth_tau,
        'resolve_vehicle_model_steer_ratio': resolve_vehicle_model_steer_ratio,
        'lateral_vehicle_parameters': lateral_vehicle_parameters,
        'cloudlog': NS(error=lambda msg: pytest.fail(msg))}
  exec(compile(ast.Module(body=nodes, type_ignores=[]), str(path), 'exec'), ns)
  cp = car.CarParams.new_message(brand='hyundai', steerRatio=12.81, wheelbase=2.84, mass=1600,
                                 rotationalInertia=2700, centerToFront=1.136,
                                 tireStiffnessFront=100000, tireStiffnessRear=100000)
  torque = cp.lateralTuning.init('torque')
  torque.kp = 1.0
  torque.ki = 0.1
  torque.kf = 1.0
  torque.latAccelFactor = 2.963873863
  torque.friction = 0.07813665
  torque.useSteeringAngle = True
  cp = cp.as_reader()
  ci = NS(use_nnff=False, use_nnff_lite=False,
          torque_from_lateral_accel=lambda: partial(CarInterfaceBase.torque_from_lateral_accel_linear, None),
          get_pid_accel_limits=lambda *args: (-3.0, 2.0))
  sm = Messages()
  sm.update(longitudinalPlan=NS(), radarState=NS(), carrotMan=NS(vTurnSpeed=100), liveDelay=NS(lateralDelay=0.1))
  sm.frame = 1
  sm.recv_frame = {'longitudinalPlan': 1}
  sm['carState'].gearShifter = 'drive'
  sm['carState'].latEnabled = True
  settings = {'AlwaysLateral': True, 'SteerRatioRate': 88, 'CustomSR': 0, 'LatSmoothSec': 13}
  params = NS(get_float=lambda k: float(settings.get(k, 0)), get_int=lambda k: int(settings.get(k, 0)),
              get_bool=lambda k: bool(settings.get(k, False)))
  control = NS(CP=cp, CI=ci, sm=sm, params=params, VM=VehicleModel(cp), LaC=LatControlTorque(cp, ci),
               LoC=NS(reset=lambda: None, update=lambda *args: (0.0, 0.0, 0.0), long_control_state='off'),
               carrot_controls=NS(lat_suspend_control=lambda cs, active: active), is_vw_meb=False,
               desired_curvature=0.0, lateral_startup=LateralStartupGate(), lateral_started=False,
               steer_limited_by_safety=False)
  return control, lambda: ns['state_control'](control)


@pytest.mark.parametrize('enabled', [False, True])
def test_full_control_loop_waits_only_for_first_readiness(enabled):
  control, step = control_fixture()
  sm = control.sm
  sm['selfdriveState'].enabled = sm['selfdriveState'].active = enabled
  live = sm['liveParameters']
  sm['liveParameters'] = log.LiveParametersData.new_message()
  sm.seen['liveParameters'] = sm.seen['modelV2'] = False
  for _ in range(1500):  # longer than either initialization timeout
    cc, state = step()
    assert not cc.latActive and cc.actuators.torque == 0
    assert control.VM.sR == pytest.approx(12.81 * 0.88, rel=1e-6)
    assert abs(control.curvature) < 0.01
  sm['liveParameters'] = live
  sm.seen['liveParameters'] = sm.seen['modelV2'] = True
  control.desired_curvature = -0.15  # previous geometry/activation must not leak through
  cc, state = step()
  assert cc.latActive
  assert math.isfinite(cc.actuators.torque)
  assert abs(cc.actuators.curvature - control.curvature) < 0.001
  control.LaC.pid.i = 0.8
  sm.alive['modelV2'] = False
  cc, state = step()
  assert cc.latActive and control.LaC.pid.i > 0.7
  # Neither disengagement nor later invalidity rearms startup or nominal fallback.
  sm['carState'].latEnabled = False
  sm.valid['liveParameters'] = False
  live.steerRatio = 15.5
  cc, _ = step()
  assert not cc.latActive
  assert control.VM.sR == pytest.approx(15.5 * 0.88, rel=1e-6)
  assert control.LaC.pid.i > 0.7
  sm['carState'].latEnabled = True
  control.desired_curvature = 0.01
  cc, _ = step()
  assert cc.latActive and control.lateral_startup.ready
  assert cc.actuators.curvature > 0.005  # no new measured-curvature reset on reengagement


def test_normal_torque_reset_preserves_existing_integral_and_nn_history():
  control, _ = control_fixture()
  from collections import deque
  lac = control.LaC
  lac.use_nnff = True
  for name in ('lateral_accel_desired_deque', 'roll_deque', 'error_deque'):
    setattr(lac, name, deque([100.0] * 30, maxlen=30))
  lac.pid.i = 0.8
  lac.reset()
  assert lac.pid.i == 0.8
  assert len(lac.roll_deque) == len(lac.error_deque) == len(lac.lateral_accel_desired_deque) == 30


@pytest.mark.parametrize('active,lane,points', [(False, True, True), (True, False, True), (True, True, False), (True, True, True)])
def test_lane_tuning_reads_only_when_used_and_remains_live(active, lane, points):
  control, step = control_fixture()
  control.lateral_startup.ready = True
  control.calibrated_pose = None
  reads = []
  original = control.params.get_float
  control.params.get_float = lambda key: (reads.append(key), original(key))[1]
  control.sm['carState'].latEnabled = active
  plan = control.sm['lateralPlan']
  plan.useLaneLines = lane
  if points:
    plan.psis = [0.] * 17
    plan.curvatures = [0.001] * 17
    plan.distances = list(range(17))
  for _ in range(2):
    reads.clear()
    step()
    for key in ('LatSmoothSec', 'SteerActuatorDelay'):
      assert reads.count(key) == int(active and lane and points)
    assert 'SteerRatioRate' in reads and 'CustomSR' in reads


def test_laneless_curvature_tau_is_baseline_above_30kph_and_in_real_turns():
  base = 0.10
  assert laneless_curvature_smooth_tau(30.0 / 3.6, 0.0, 0.0) == base
  assert laneless_curvature_smooth_tau(16.0, 0.0, 0.0) == base
  assert laneless_curvature_smooth_tau(3.0, 0.015, 0.0) == base  # real turn (target)
  assert laneless_curvature_smooth_tau(3.0, 0.0, -0.015) == base  # real turn (previous output)
  assert laneless_curvature_smooth_tau(3.0, 0.0, 0.0) == pytest.approx(0.26)  # straight at <= ~11 km/h
  taus = [laneless_curvature_smooth_tau(v, 0.0, 0.0) for v in np.linspace(3.0, 30.0 / 3.6, 50)]
  assert all(a >= b for a, b in zip(taus, taus[1:])) and all(0.10 <= t <= 0.26 for t in taus)


def _one_step_curvature(vego, target, prev, lane_lines=False):
  control, step = control_fixture()
  control.lateral_startup.ready = True
  control.lateral_started = True  # otherwise the first active step resets desired_curvature to the measured one
  control.calibrated_pose = None
  control.sm['carState'].vEgo = vego
  control.sm['modelV2'].action.desiredCurvature = target
  control.desired_curvature = prev
  plan = control.sm['lateralPlan']
  plan.useLaneLines = lane_lines
  if lane_lines:
    plan.psis = [0.] * 17
    plan.curvatures = [target] * 17
    plan.distances = list(range(17))
  cc, _ = step()
  assert cc.latActive
  return control.desired_curvature


@pytest.mark.parametrize('vego,target,tau', [(3.0, 0.004, 0.26), (16.0, 0.001, 0.10), (3.0, 0.02, 0.10)])
def test_state_control_laneless_branch_uses_speed_dependent_tau(vego, target, tau):
  # The production laneless branch (not just the helper) must apply the tau: one 100 Hz step from rest.
  # Targets are small enough that clip_curvature's lateral-jerk rate limit does not bind.
  alpha = 1 - math.exp(-DT_CTRL / tau)
  assert _one_step_curvature(vego, target, 0.0) == pytest.approx(alpha * target, rel=1e-6)


def test_state_control_lane_lines_branch_keeps_its_own_smoothing():
  # LatSmoothSec=13 -> 0.13 s, unchanged by the laneless low-speed damping even at 3 m/s on a straight.
  alpha = 1 - math.exp(-DT_CTRL / 0.13)
  # (sign follows this fork's plan-curvature convention, so compare magnitudes; a 0.26 s tau would give 0.00015)
  assert abs(_one_step_curvature(3.0, 0.004, 0.0, lane_lines=True)) == pytest.approx(alpha * 0.004, rel=1e-3)
