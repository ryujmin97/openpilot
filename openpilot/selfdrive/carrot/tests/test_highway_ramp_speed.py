from types import SimpleNamespace

import numpy as np
import pytest

from openpilot.selfdrive.carrot.carrot_serv import HIGHWAY_HOLD_M, CarrotServ
from openpilot.selfdrive.carrot.route_speed import RouteGeometry


def make_serv(**overrides):
  values = dict(autoNaviRampSpeed=60, active_carrot=2, xTurnInfo=4, xDistToTurn=400, nRoadLimitSpeed=100,
                autoNaviSpeedDecelRate=0.5, ramp_latched=False, highway_context=False, highway_hold_m=0.0,
                szPosRoadName="")
  values.update(overrides)
  serv = SimpleNamespace(**values)
  for name in ("_ramp_entry_speed", "_update_highway_context", "calculate_current_speed"):
    setattr(serv, name, getattr(CarrotServ, name).__get__(serv))
  return serv


def test_ramp_speed_brakes_toward_entry_speed():
  assert make_serv(xDistToTurn=600)._ramp_entry_speed() > 100
  assert make_serv(xDistToTurn=250)._ramp_entry_speed() == pytest.approx(80, abs=2)
  assert make_serv(xDistToTurn=20)._ramp_entry_speed() == 60


@pytest.mark.parametrize("overrides", (dict(autoNaviRampSpeed=0), dict(xTurnInfo=2), dict(xDistToTurn=-1),
                                       dict(nRoadLimitSpeed=60), dict(active_carrot=1)))
def test_ramp_speed_inactive(overrides):
  assert make_serv(**overrides)._ramp_entry_speed() == 250


def test_ramp_speed_stays_when_limit_drops_near_exit():
  serv = make_serv()
  serv._ramp_entry_speed()
  serv.nRoadLimitSpeed = 40
  assert serv._ramp_entry_speed() < 100
  serv.xDistToTurn = -5
  assert serv._ramp_entry_speed() == 250


def test_highway_context_holds_after_leaving():
  serv = make_serv(nRoadLimitSpeed=50, szPosRoadName="호남 고속도로지선")
  serv._update_highway_context(0)
  assert serv.highway_context
  serv.szPosRoadName = "대전로"
  serv._update_highway_context(HIGHWAY_HOLD_M - 1)
  assert serv.highway_context
  serv._update_highway_context(2)
  assert not serv.highway_context


def polyline(xy_m):
  lat = 36.4
  return [(127.4 + x / (40008000 / 360 * np.cos(np.radians(lat))), lat + y / (40008000 / 360)) for x, y in xy_m]


def test_sparse_vertex_is_ignored_only_when_requested():
  geometry = RouteGeometry(polyline([(0, 0), (400, 0), (500, 300)]))
  assert geometry.speeds(100, 500, 0.)[2].min() < 80
  assert geometry.speeds(100, 500, 0., skip_sparse=True)[2].min() > 150


def test_dense_curve_still_slows():
  angles = np.linspace(0, np.pi / 2, 10)
  curve = [(300 + 100 * np.sin(a), 100 * (1 - np.cos(a))) for a in angles]
  geometry = RouteGeometry(polyline([(0, 0), *curve, (400, 500)]))
  assert geometry.speeds(100, 500, 0., skip_sparse=True)[2].min() < 80
