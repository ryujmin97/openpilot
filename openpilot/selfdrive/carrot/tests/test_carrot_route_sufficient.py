import math
from types import SimpleNamespace

import numpy as np
import pytest

from openpilot.selfdrive.carrot import carrot_man
from openpilot.selfdrive.carrot import route_speed
from openpilot.selfdrive.carrot.route_speed import RouteGeometry
from openpilot.selfdrive.carrot.carrot_man import (
  CarrotMan,
  ROUTE_LOOKAHEAD_M,
  ROUTE_LOOKAHEAD_OFF_RAMP_M,
  ROUTE_PATH_COVER_MARGIN_M,
  haversine,
  route_path_covers_lookahead,
)

# 핵심 발견 73(267차): route 충분 판정을 원본 점 개수에서 경로가 덮는 길이로 바꾸고,
# freeze가 만료되면 낡은 navi_route_speed_filt를 지운다.
# 338차: carrot-ms route_speed.py 이식으로 carrot_navi_route()는 위 판정과 freeze를 더 이상 쓰지 않는다.
# 판정 헬퍼(route_path_covers_lookahead)의 테스트는 그대로 두고, carrot_navi_route() 쪽 테스트는
# 새 동작(거리 기준 지오메트리, 슬루 제한, 지오메트리 캐시, 진출 램프 시야 유지)을 확인하도록 바꿨다.

LON = 127.0
LAT0 = 37.0
M_PER_DEG_LAT = math.radians(1.0) * 6371000  # haversine과 같은 지구 반경


def _north(meters, lat0=LAT0):
  return (LON, lat0 + meters / M_PER_DEG_LAT)


def _path(*distances_m):
  return [_north(d) for d in distances_m]


def test_path_length_helper_matches_haversine_scale():
  p = _path(0, 300)
  assert haversine(p[0][0], p[0][1], p[1][0], p[1][1]) == pytest.approx(300.0, abs=0.01)


def test_two_point_path_covering_lookahead_is_sufficient():
  # 직선 고속도로에서 꼭짓점이 300 m보다 멀면 창 안 점이 2개뿐이다(예전 판정은 4개 미만이라 부족).
  assert route_path_covers_lookahead(_path(0, 300), ROUTE_LOOKAHEAD_M)
  assert route_path_covers_lookahead(_path(0, 150, 300), ROUTE_LOOKAHEAD_M)


def test_short_or_degenerate_path_is_insufficient():
  assert not route_path_covers_lookahead([], ROUTE_LOOKAHEAD_M)
  assert not route_path_covers_lookahead(_path(0), ROUTE_LOOKAHEAD_M)
  assert not route_path_covers_lookahead(_path(0, 100), ROUTE_LOOKAHEAD_M)
  assert not route_path_covers_lookahead(_path(0, 100, 200, 290), ROUTE_LOOKAHEAD_M)


def test_margin_boundary():
  edge = ROUTE_LOOKAHEAD_M - ROUTE_PATH_COVER_MARGIN_M
  assert route_path_covers_lookahead(_path(0, edge + 0.5), ROUTE_LOOKAHEAD_M)
  assert not route_path_covers_lookahead(_path(0, edge - 0.5), ROUTE_LOOKAHEAD_M)


def test_off_ramp_lookahead_needs_longer_cover():
  assert not route_path_covers_lookahead(_path(0, 300), ROUTE_LOOKAHEAD_OFF_RAMP_M)
  assert route_path_covers_lookahead(_path(0, 300, 600), ROUTE_LOOKAHEAD_OFF_RAMP_M)


needs_shapely = pytest.mark.skipif(not carrot_man.SHAPELY_AVAILABLE, reason="shapely 없음")


class _Params:
  def get_bool(self, key):
    assert key == "IsOnroad"
    return True


def _polyline(spacing_m=437.0, count=24):
  return [_north(i * spacing_m) for i in range(count)]


def _man(polyline, v_cruise=120.0, v_ego=27.3):
  man = CarrotMan.__new__(CarrotMan)
  man.params = _Params()
  man.navi_points = polyline
  man.navi_points_start_index = 0
  man.navi_points_active = True
  man.navd_active = True
  man.navi_route_speed_filt = None
  man.route_lookahead_hold = carrot_man.RouteLookaheadHold()
  man.active_carrot_last = 2
  man.carrot_serv = SimpleNamespace(
    active_carrot=2,
    vpPosPointLon=LON,
    vpPosPointLat=LAT0,
    bearing=0.0,
    nRoadLimitSpeed=100,
    autoNaviSpeedDecelRate=1.5,
    autoNaviSpeedCtrlEnd=7.0,
    mapTurnSpeedFactor=1.0,
    autoCurveSpeedLowerLimit=30,
    navType=None,
    xTurnInfo=-1,
    xDistToTurn=0,
  )
  man.sm = {"carState": SimpleNamespace(vEgo=v_ego, vCruise=v_cruise)}
  return man


def _place(man, meters_along):
  lon, lat = _north(meters_along)
  man.carrot_serv.vpPosPointLon = lon
  man.carrot_serv.vpPosPointLat = lat
  man.navi_points_start_index = 0


def _enu(east_m, north_m):
  return (LON + east_m / (M_PER_DEG_LAT * math.cos(math.radians(LAT0))), LAT0 + north_m / M_PER_DEG_LAT)


def _right_turn_route(straight_m=600.0, radius_m=40.0):
  # 북쪽으로 straight_m 직진한 뒤 반지름 radius_m로 우회전(90도)해 동쪽으로 600 m 더 간다.
  pts = [_enu(0.0, n) for n in range(0, int(straight_m) + 1, 100)]
  cx, cy = radius_m, straight_m
  for k in range(1, 9):
    theta = math.pi - k * (math.pi / 2) / 8
    pts.append(_enu(cx + radius_m * math.cos(theta), cy + radius_m * math.sin(theta)))
  pts += [_enu(radius_m + e, straight_m + radius_m) for e in range(100, 701, 100)]
  return pts


def _place_xy(man, east_m, north_m):
  lon, lat = _enu(east_m, north_m)
  man.carrot_serv.vpPosPointLon = lon
  man.carrot_serv.vpPosPointLat = lat
  man.navi_points_start_index = 0


@needs_shapely
def test_sparse_straight_highway_has_no_route_limit_and_is_not_frozen():
  man = _man(_polyline())
  # 꼭짓점 사이 어느 위치든 직선이라 곡률 후보가 없고(300), 예전 freeze/vCruise 대체가 끼어들지 않는다.
  for meters in (10.0, 150.0, 400.0, 1000.0, 3000.0):
    _place(man, meters)
    man.navi_route_speed_filt = None
    _, _, out_speed = man.carrot_navi_route()
    assert out_speed == 300
    assert man.navi_route_speed_filt == out_speed


@needs_shapely
def test_route_end_is_not_frozen_and_not_replaced_by_vcruise():
  man = _man(_polyline())
  _place(man, 23 * 437.0 - 100.0)  # 남은 경로 100 m (예전에는 전방 300 m를 못 덮어 freeze)
  _, _, out_speed = man.carrot_navi_route()
  assert out_speed == 300  # vCruise(120)로 대체하지 않는다
  assert man.navi_route_speed_filt == 300

  # 낡은 filt(60.5)가 남아 있어도 만료/freeze 개념이 없다: 직선이면 사이클당 +1 km/h 슬루만 걸린다.
  man.navi_route_speed_filt = 60.5
  _, _, out_speed = man.carrot_navi_route()
  assert out_speed == pytest.approx(61.5)


@needs_shapely
def test_slew_limit_applies_only_to_straight_window():
  man = _man(_polyline())
  _place(man, 1000.0)
  man.navi_route_speed_filt = 60.5
  assert man.carrot_navi_route()[2] == pytest.approx(61.5)
  man.navi_route_speed_filt = 350.0  # 계산값(300)이 필터보다 낮으면 아래로도 사이클당 1 km/h만 움직인다
  assert man.carrot_navi_route()[2] == pytest.approx(349.0)

  curve = _man(_right_turn_route())
  curve.carrot_serv.nRoadLimitSpeed = 0
  _place_xy(curve, 0.0, 300.0)  # 전방 300 m에 급회전: 슬루 없이 계산값이 그대로 나온다
  raw_free = curve.carrot_navi_route()[2]
  curve.navi_route_speed_filt = 250.0
  assert curve.carrot_navi_route()[2] == pytest.approx(raw_free)
  assert raw_free < 249.0


@needs_shapely
def test_curve_ahead_lowers_route_speed_and_passed_curve_is_released():
  man = _man(_right_turn_route())
  man.carrot_serv.nRoadLimitSpeed = 0
  speeds = []
  for north in (0.0, 300.0, 450.0, 540.0, 590.0):
    _place_xy(man, 0.0, north)
    man.navi_route_speed_filt = None
    speeds.append(man.carrot_navi_route()[2])
  assert speeds[0] > speeds[1] > speeds[2] > speeds[3]  # 접근할수록 상한이 내려간다
  assert speeds[1] < 120.0  # 300 m 앞 급회전: 설정속도(120)보다 낮게 미리 감속
  assert min(speeds) >= man.carrot_serv.autoCurveSpeedLowerLimit - 1e-6

  # 회전을 지나 동쪽 직선에 들어서면 낡은 값 없이 곧바로 해제된다.
  _place_xy(man, 40.0 + 200.0, 640.0)
  man.navi_route_speed_filt = None
  assert man.carrot_navi_route()[2] == 300


@needs_shapely
def test_highway_context_floors_route_speed_at_70():
  # 378차: 고속도로·램프에서는 급한 꺾임이 있어도 route 목표를 70 밑으로 낮추지 않는다. 그 밖에서는 그대로다.
  def min_speed(highway):
    man = _man(_right_turn_route())
    man.carrot_serv.nRoadLimitSpeed = 0
    man.carrot_serv.highway_context = highway
    speeds = []
    for north in (300.0, 450.0, 540.0, 590.0):
      _place_xy(man, 0.0, north)
      man.navi_route_speed_filt = None
      speeds.append(man.carrot_navi_route()[2])
    return min(speeds)

  assert min_speed(False) < 60.0
  assert min_speed(True) == pytest.approx(carrot_man.ROUTE_HIGHWAY_MIN_KPH)


@needs_shapely
def test_off_ramp_lookahead_still_extends_horizon():
  # 저속(5 m/s)에서는 속도 기반 시야가 300 m라 550 m 앞 급회전이 보이지 않지만,
  # 진출 램프 안내 중에는 223/224차 600 m 시야가 유지돼 보인다.
  plain = _man(_right_turn_route(straight_m=550.0), v_ego=5.0)
  plain.carrot_serv.nRoadLimitSpeed = 0
  _place_xy(plain, 0.0, 0.0)
  assert plain.carrot_navi_route()[2] == 300

  ramp = _man(_right_turn_route(straight_m=550.0), v_ego=5.0)
  ramp.carrot_serv.nRoadLimitSpeed = 0
  ramp.carrot_serv.navType = "off ramp"
  ramp.carrot_serv.xTurnInfo = 3
  ramp.carrot_serv.xDistToTurn = 500
  _place_xy(ramp, 0.0, 0.0)
  assert ramp.carrot_navi_route()[2] < 300


@needs_shapely
def test_geometry_cache_reused_and_rebuilt_on_replace_or_growth():
  man = _man(_polyline())
  man.carrot_navi_route()
  cache = man._route_geometry
  assert cache is not None and cache.coordinates is man.navi_points
  man.carrot_navi_route()
  assert man._route_geometry is cache  # 같은 경로면 재사용

  man.navi_points = list(man.navi_points)  # 새 리스트로 교체
  man.carrot_navi_route()
  replaced = man._route_geometry
  assert replaced is not cache and replaced.coordinates is man.navi_points

  man.navi_points.append(_north(24 * 437.0))  # 수신 스레드가 append로 늘리는 경로
  man.carrot_navi_route()
  assert man._route_geometry is not replaced
  assert len(man._route_geometry.xy) == len(man.navi_points)


@needs_shapely
def test_unusable_route_returns_no_limit():
  man = _man([_north(0)])  # 점 1개: 경로로 볼 수 없다
  assert man.carrot_navi_route() == ([], [], 300)
  assert getattr(man, '_route_geometry', None) is None
  dup = _man([_north(0), _north(0)])  # 길이 0 경로도 예외 없이 제한 없음
  assert dup.carrot_navi_route()[2] == 300


def test_road_limit_floor_matches_geometry_speeds():
  # carrot_man은 직선 판정을 위해 원시 속도를 받아 도로제한속도 하한을 직접 씌운다.
  # route_speed.RouteGeometry.speeds(road_limit)와 같은 값이어야 한다.
  rng = np.random.default_rng(338)
  sharp_cases = 0
  for _ in range(60):
    heading, east, north = 0.0, 0.0, 0.0
    xy = [(east, north)]
    for _ in range(40):
      heading += rng.normal(0.0, rng.choice([0.01, 0.05, 0.25, 0.9]))
      step = rng.uniform(15, 120)
      east += step * math.sin(heading)
      north += step * math.cos(heading)
      xy.append((east, north))
    geometry = RouteGeometry([_enu(e, n) for e, n in xy])
    limit = float(rng.choice([0, 30, 60, 100]))
    at = float(rng.uniform(0, geometry.distance[-1] * 0.6))
    horizon = float(rng.choice([300.0, 600.0, 800.0]))
    raw = geometry.speeds(at, horizon, 0.0)[2]
    expected = geometry.speeds(at, horizon, limit)[2]
    mine = carrot_man.route_speeds_with_road_limit(raw, limit)
    assert np.array_equal(mine, expected)
    # 급회전(원시 속도가 도로제한속도보다 낮은 곳)이 실제로 섞여 있어야 하한 미적용 분기를 검증한 것이다.
    sharp_cases += int(np.any(raw < limit))
  assert sharp_cases >= 5


def test_speed_tables_match_route_speed_module():
  assert carrot_man.V_CURVE_LOOKUP_BP == route_speed.V_CURVE_LOOKUP_BP
  assert carrot_man.V_CRUVE_LOOKUP_VALS == route_speed.V_CRUVE_LOOKUP_VALS
