import math
from types import SimpleNamespace

import numpy as np
import pytest

from openpilot.selfdrive.carrot import carrot_man
from openpilot.selfdrive.carrot.carrot_man import (
  CarrotMan,
  ROUTE_POSITION_RESET_GAP_S,
  ROUTE_POSITION_SNAP_M,
  RouteForwardPosition,
  RouteSpeedMedian,
)

# 347차: 램프에서 route 속도가 0.4초 주기로 90~100 <-> 50~60을 오가는 문제(실차 로그 route 00000551 세그먼트 75/76)를
# 줄이기 위한 route 목표속도 1초 중앙값과 route용 위치 후퇴 억제 필터 테스트.

LON = 127.0
LAT0 = 37.0
M_PER_DEG_LAT = math.radians(1.0) * 6371000


def _north_lat(meters):
  return LAT0 + meters / M_PER_DEG_LAT


def _along_north(position):
  return (position[0] - LAT0) * M_PER_DEG_LAT


def test_median_removes_short_dips_of_the_ramp_oscillation():
  median = RouteSpeedMedian()
  # 로그의 패턴: 90~100이 4~5샘플 이어지고 50~60이 1~2샘플 끼어든다(20 Hz).
  pattern = [95, 95, 95, 95, 55, 95, 95, 95, 58, 57]
  out = [median.update(0.05 * i, pattern[i % len(pattern)]) for i in range(100)]
  assert min(out[20:]) >= 90
  assert max(out) <= 95


def test_median_follows_a_real_sustained_drop_within_half_a_window():
  median = RouteSpeedMedian()
  t = 0.0
  for _ in range(40):
    median.update(t, 100.0)
    t += 0.05
  out = []
  for _ in range(40):
    out.append(median.update(t, 50.0))
    t += 0.05
  assert out[0] == 100.0
  assert out[-1] == 50.0
  assert out.index(50.0) * 0.05 <= 0.55  # 낮은 값이 창의 절반을 넘기면 중앙값이 따라온다


def test_median_window_drops_old_samples_and_reset_clears():
  median = RouteSpeedMedian(window_s=1.0)
  median.update(0.0, 20.0)
  assert median.update(2.0, 80.0) == 80.0
  median.reset()
  assert len(median.samples) == 0


def _drive(filt, measured_offsets, v=17.0, dt=0.05):
  # 진행(북쪽)하는 차. measured_offsets[i]는 i번째 사이클의 "측정 위치 - 실제 위치"(m).
  out = []
  for i, offset in enumerate(measured_offsets):
    true_m = v * dt * i
    out.append(filt.update(dt * i, _north_lat(true_m + offset), LON, v, 0.0))
  return out


def test_position_filter_suppresses_backward_sawtooth():
  # 0.8초(16사이클)마다 측정 위치가 7.6 m 뒤로 튀었다가 서서히 앞선다(로그의 위치 톱니).
  offsets = [-7.6 * (1 - (i % 16) / 16.0) for i in range(160)]
  filt = RouteForwardPosition()
  out = [_along_north(p) for p in _drive(filt, offsets)]
  raw = [17.0 * 0.05 * i + offsets[i] for i in range(160)]
  raw_back = max(max(0.0, raw[i - 1] - raw[i]) for i in range(1, 160))
  filt_back = max(max(0.0, out[i - 1] - out[i]) for i in range(1, 160))
  assert raw_back > 5.0
  assert filt_back < 0.1  # 진행 중에는 뒤로 가지 않는다


def test_position_filter_catches_up_quickly_when_measurement_is_ahead():
  filt = RouteForwardPosition()
  out = _drive(filt, [0.0] * 5 + [8.0] * 40)
  error = [abs(8.0 - (_along_north(out[i]) - 17.0 * 0.05 * i)) for i in range(5, 45)]
  assert error[10] < 8.0 * (0.7 ** 10) + 0.3  # 앞 오차는 사이클당 30%씩 줄어든다


def test_position_filter_resets_on_gap_no_fix_and_large_error():
  filt = RouteForwardPosition()
  filt.update(0.0, _north_lat(0.0), LON, 17.0, 0.0)
  # 갱신이 끊기면 새로 시작
  late = filt.update(ROUTE_POSITION_RESET_GAP_S + 0.5, _north_lat(500.0), LON, 17.0, 0.0)
  assert late == (_north_lat(500.0), LON)
  # 위치 없음(0, 0)은 그대로 돌려준다
  assert filt.update(ROUTE_POSITION_RESET_GAP_S + 0.55, 0.0, 0.0, 17.0, 0.0) == (0.0, 0.0)
  # 큰 오차는 측정 위치로 바로 이동
  filt.update(10.0, _north_lat(0.0), LON, 17.0, 0.0)
  jumped = filt.update(10.05, _north_lat(ROUTE_POSITION_SNAP_M + 30.0), LON, 17.0, 0.0)
  assert jumped == (_north_lat(ROUTE_POSITION_SNAP_M + 30.0), LON)
  # 시계가 거꾸로 가면 새로 시작
  assert filt.update(9.0, _north_lat(1.0), LON, 17.0, 0.0) == (_north_lat(1.0), LON)


def test_position_filter_ignores_negative_speed_and_cross_track_error():
  filt = RouteForwardPosition()
  filt.update(0.0, _north_lat(0.0), LON, -5.0, 0.0)
  lat, lon = filt.update(0.05, _north_lat(0.0), LON + 0.00005, -5.0, 0.0)  # 옆(동쪽) 5 m 정도 오차
  assert lat == pytest.approx(_north_lat(0.0), abs=1e-9)  # 진행방향 성분만 쓴다
  assert lon == pytest.approx(LON, abs=1e-9)


class _Params:
  def get_bool(self, key):
    return True


def _man_with_filters(v_ego=17.0):
  man = CarrotMan.__new__(CarrotMan)
  man.params = _Params()
  man.navi_points = [(LON, _north_lat(i * 437.0)) for i in range(24)]
  man.navi_points_start_index = 0
  man.navi_points_active = True
  man.navd_active = True
  man.navi_route_speed_filt = None
  man.route_lookahead_hold = carrot_man.RouteLookaheadHold()
  man.route_speed_median = RouteSpeedMedian()
  man.route_position_filter = RouteForwardPosition()
  man.active_carrot_last = 2
  man.carrot_serv = SimpleNamespace(
    active_carrot=2, vpPosPointLon=LON, vpPosPointLat=_north_lat(100.0), bearing=0.0,
    nRoadLimitSpeed=100, autoNaviSpeedDecelRate=1.5, autoNaviSpeedCtrlEnd=7.0,
    mapTurnSpeedFactor=1.0, autoCurveSpeedLowerLimit=30, navType=None, xTurnInfo=-1, xDistToTurn=0)
  man.sm = {"carState": SimpleNamespace(vEgo=v_ego, vCruise=100.0)}
  return man


@pytest.mark.skipif(not carrot_man.SHAPELY_AVAILABLE, reason="shapely 없음")
def test_carrot_navi_route_returns_median_and_keeps_raw_for_slew(monkeypatch):
  monkeypatch.setattr(carrot_man.time, "monotonic", lambda: 100.0)
  man = _man_with_filters()
  for _ in range(5):
    man.route_speed_median.samples.append((100.0, 55.0))
  out = man.carrot_navi_route()[2]
  assert out == 55.0  # 55 x5, 새 값(직선 300) x1 -> 중앙값 55
  assert man.navi_route_speed_filt == 300  # 슬루 제한용 값은 원시 값


@pytest.mark.skipif(not carrot_man.SHAPELY_AVAILABLE, reason="shapely 없음")
def test_carrot_navi_route_feeds_filtered_position(monkeypatch):
  monkeypatch.setattr(carrot_man.time, "monotonic", lambda: 100.0)
  man = _man_with_filters(v_ego=20.0)
  calls = []

  class _Spy:
    def update(self, now, lat, lon, v_ego, heading_deg):
      calls.append((now, lat, lon, v_ego, heading_deg))
      return (_north_lat(300.0), LON)

    def reset(self):
      pass

  man.route_position_filter = _Spy()
  man.carrot_navi_route()
  assert calls == [(100.0, _north_lat(100.0), LON, 20.0, 0.0)]
  # 필터가 돌려준 위치(300 m 지점)가 경로 위치 탐색에 쓰였다.
  assert man._route_geometry.position(man.navi_points_start_index, (LON, _north_lat(300.0))) > 250.0


@pytest.mark.skipif(not carrot_man.SHAPELY_AVAILABLE, reason="shapely 없음")
def test_route_inactive_resets_both_filters():
  man = _man_with_filters()
  man.params = SimpleNamespace(get_bool=lambda key: False)  # onroad 아님
  man.route_speed_median.update(1.0, 60.0)
  man.route_position_filter.update(1.0, _north_lat(0.0), LON, 17.0, 0.0)
  assert man.carrot_navi_route() == ([], [], 300)
  assert len(man.route_speed_median.samples) == 0
  assert man.route_position_filter.position is None
