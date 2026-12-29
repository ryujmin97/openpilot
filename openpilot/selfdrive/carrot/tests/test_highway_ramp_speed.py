from types import SimpleNamespace

import numpy as np
import pytest

from openpilot.selfdrive.carrot.carrot_serv import HIGHWAY_HOLD_M, CarrotServ
from openpilot.selfdrive.carrot.route_speed import RouteGeometry, ramp_entry_curve_speed
from openpilot.selfdrive.carrot.carrot_man import ROUTE_CITY_FLOOR_CURVATURE, route_speeds_with_road_limit


def make_serv(**overrides):
  values = dict(autoNaviRampSpeed=60, active_carrot=2, xTurnInfo=4, xDistToTurn=400, nRoadLimitSpeed=100,
                autoNaviSpeedDecelRate=0.5, ramp_latched=False, highway_context=False, highway_hold_m=0.0,
                szPosRoadName="", ramp_curve_speed=None, ramp_last_dist=0)
  values.update(overrides)
  serv = SimpleNamespace(**values)
  for name in ("_ramp_entry_speed", "_update_highway_context", "calculate_current_speed"):
    setattr(serv, name, getattr(CarrotServ, name).__get__(serv))
  return serv


def test_ramp_speed_brakes_toward_entry_speed():
  # 372차: 설정값 60은 하한 80으로 올려 쓴다.
  assert make_serv(xDistToTurn=600)._ramp_entry_speed() > 110
  assert make_serv(xDistToTurn=250)._ramp_entry_speed() == pytest.approx(96, abs=2)
  assert make_serv(xDistToTurn=20)._ramp_entry_speed() == 80


def test_ramp_setting_above_floor_is_kept():
  assert make_serv(xDistToTurn=20, autoNaviRampSpeed=85)._ramp_entry_speed() == 85


@pytest.mark.parametrize("overrides", (dict(autoNaviRampSpeed=0), dict(xTurnInfo=2), dict(xDistToTurn=-1),
                                       dict(nRoadLimitSpeed=60), dict(active_carrot=1)))
def test_ramp_speed_inactive(overrides):
  assert make_serv(**overrides)._ramp_entry_speed() == 250


def test_ramp_speed_stays_when_limit_drops_near_exit():
  serv = make_serv()
  serv._ramp_entry_speed()
  serv.nRoadLimitSpeed = 40
  assert serv._ramp_entry_speed() < 110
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


def bend_route(deg, before=600, after=500):
  a = np.radians(deg)
  return RouteGeometry(polyline([(0, 0), (before, 0), (before + after * np.cos(a), after * np.sin(a))]))


def test_city_skips_only_gentle_sparse_vertex():
  # 로그 00000571: 668 m / 512 m 선분 사이 36도 꺾임이 route 48 km/h를 만들었다.
  gentle = bend_route(36, 668, 512)
  assert gentle.speeds(500, 500, 0.)[2].min() < 60
  assert gentle.speeds(500, 500, 0., skip_gentle_sparse=True)[2].min() > 150
  for at in range(500, 700, 5):
    assert gentle.speeds(at, 500, 0., skip_gentle_sparse=True)[2].min() > 150
  turn = bend_route(90)
  assert np.array_equal(turn.speeds(400, 500, 0., skip_gentle_sparse=True)[2], turn.speeds(400, 500, 0.)[2])
  assert turn.speeds(400, 500, 0., skip_gentle_sparse=True)[2].min() < 60


def test_city_keeps_bend_with_short_neighbour_segment():
  geometry = bend_route(36, 600, 150)
  assert np.array_equal(geometry.speeds(400, 300, 0., skip_gentle_sparse=True)[2], geometry.speeds(400, 300, 0.)[2])


def test_dense_curve_still_slows():
  angles = np.linspace(0, np.pi / 2, 10)
  curve = [(300 + 100 * np.sin(a), 100 * (1 - np.cos(a))) for a in angles]
  geometry = RouteGeometry(polyline([(0, 0), *curve, (400, 500)]))
  assert geometry.speeds(100, 500, 0., skip_sparse=True)[2].min() < 80


def arc_route(radius, step_deg=6):
  angles = np.radians(np.arange(0, 181, step_deg))
  arc = [(500 + radius * np.sin(a), radius * (1 - np.cos(a))) for a in angles]
  return RouteGeometry(polyline([(0, 0), (250, 0), *arc, (100, 2 * radius)]))


def test_curve_speed_follows_radius_and_is_clamped():
  tight, wide = arc_route(80), arc_route(200)
  assert ramp_entry_curve_speed(tight, 500, 1.0, 1.2) == 80
  assert ramp_entry_curve_speed(wide, 500, 1.0, 1.2) == 80
  straight = RouteGeometry(polyline([(0, 0), (500, 0), (1000, 0)]))
  assert ramp_entry_curve_speed(straight, 500, 1.0, 1.2) == 90


def test_curve_speed_unusable_route():
  assert ramp_entry_curve_speed(RouteGeometry(polyline([(0, 0), (600, 0)])), 500, 1.0, 1.2) is None
  corner = RouteGeometry(polyline([(0, 0), (600, 0), (800, 300), (900, 600)]))
  assert ramp_entry_curve_speed(corner, 500, 1.0, 1.2) is None


def test_gentle_sparse_vertex_does_not_block_curve_speed():
  # 로그 00000572: 분기점 69 m 뒤 585 m / 757 m 선분 사이 23도 꺾임 때문에 설정값 60을 썼다.
  geometry = bend_route(23, 585, 757)
  assert ramp_entry_curve_speed(geometry, 516, 1.44, 0.5) >= 85


def test_sharp_sparse_vertex_still_blocks_curve_speed():
  assert ramp_entry_curve_speed(bend_route(50, 585, 757), 516, 1.44, 0.5) is None


def test_mid_sparse_vertex_does_not_block_curve_speed():
  # 로그 00000574: 141 m 선분 사이 31.5도 꺾임 때문에 설정값 60을 썼다.
  a = np.radians(31.5)
  xy = [(0, 0), (640, 0)] + [(640 + d * np.cos(a), d * np.sin(a)) for d in (141, 282, 423)]
  assert ramp_entry_curve_speed(RouteGeometry(polyline(xy)), 500, 1.44, 0.5) >= 80


def test_computed_speed_replaces_setting_until_guidance_changes():
  serv = make_serv(xDistToTurn=20)
  serv._ramp_entry_speed()
  serv.ramp_curve_speed = 80.0
  assert serv._ramp_entry_speed() == 80
  serv.xDistToTurn = 800
  serv._ramp_entry_speed()
  assert serv.ramp_curve_speed is None


def test_city_floor_is_lower_than_highway_floor():
  raw = np.array([55.0, 90.0])  # 반경 약 110 m, 265 m
  assert list(route_speeds_with_road_limit(raw, 100)) == [100, 100]
  assert list(route_speeds_with_road_limit(raw, 100, ROUTE_CITY_FLOOR_CURVATURE)) == [55, 100]


def test_ramp_target_keeps_route_response_lead():
  # 분기점 목표속도는 route 미리보기와 같은 여유를 둔다(단순 제동거리식보다 낮다).
  target = ramp_entry_curve_speed(arc_route(80), 350, 1.0, 1.2)
  assert target == 80
