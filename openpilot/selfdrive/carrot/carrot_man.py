import hashlib
import errno
import base64
import json
import math
import os
import socket
import struct
import shutil
import subprocess
import tempfile
import threading
import time
import zipfile
import numpy as np
import zmq
from collections import deque
from datetime import datetime
import traceback
from types import SimpleNamespace
from typing import Any, Dict, List, Optional

from aiohttp import web
import asyncio

from openpilot.cereal import log
import requests
import psutil
import ipaddress
import openpilot.cereal.messaging as messaging
from openpilot.common.realtime import Ratekeeper, set_core_affinity
from openpilot.common.params import Params, ParamKeyType
from openpilot.system.hardware import PC
from openpilot.selfdrive.navd.helpers import Coordinate

from openpilot.selfdrive.carrot.carrot_serv import CarrotServ
from openpilot.selfdrive.carrot.route_speed import RouteGeometry, ROUTE_STEP_M, route_horizon, route_turn_speed_preview, ramp_entry_curve_speed
from openpilot.selfdrive.carrot.curve_speed import VisionCurveSpeed, curve_speed
from openpilot.selfdrive.carrot.carrot_navi_control import CarrotNaviControl
from openpilot.selfdrive.carrot import gdrive_upload
from openpilot.selfdrive.carrot.server.services.web_settings import read_web_settings
from openpilot.selfdrive.carrot.web_upload import (
  carrot_logs_web_target,
  post_tmux_web,
  selected_upload_settings,
)

from openpilot.common.gps import get_gps_location_service

try:
  from shapely.geometry import LineString
  SHAPELY_AVAILABLE = True
except ImportError:
  SHAPELY_AVAILABLE = False

NetworkType = log.DeviceState.NetworkType
NAVI_HTTP_PORT = 7713
NAVI_HTTP_MAX_BODY_SIZE = 16 * 1024 * 1024
NAVI_EVENT_TYPES = ("complexCrossroad", "rgdata", "vrtx", "ssinf", "sinf", "route")
NAVI_DEBUG_PARAM = "CarrotNaviDebug"
NAVI_IMAGE_PARAM = "CarrotNaviImage"
NAVI_IMAGE_BASE64_MAX_CHARS = 6 * 1024 * 1024
NAVI_ROUTE_MAX_POINTS = 4096
NAVI_ROUTE_SUMMARY_MAX_SCAN = 20000
AUTO_ONROAD_DIAGNOSTICS = os.environ.get("CARROT_AUTO_ONROAD_DIAGNOSTICS", "0").strip().lower() in ("1", "true", "yes", "on")
BROADCAST_INTERVAL = 1.0
BROADCAST_REMOTE_INTERVAL = 0.2
BROADCAST_NETWORK_ERROR_RETRY_INTERVAL = 5.0
BROADCAST_NETWORK_ERROR_LOG_INTERVAL = 30.0
AUTO_ONROAD_TMUX_DELAY_SECONDS = float(os.environ.get("CARROT_AUTO_ONROAD_TMUX_DELAY_SECONDS", "60"))
CARROT_CAN_ERROR_TMUX_DELAY_SECONDS = float(os.environ.get("CARROT_CAN_ERROR_TMUX_DELAY_SECONDS", "5"))
CARROT_EXCEPTION_UPLOAD_RETRY_SECONDS = 60.0
CARROT_EXCEPTION_TMUX_REASONS = ("exception", "log", "tmux_send", "can_error", "spi_error", "egpu_error")
DISCORD_TMUX_FILE_MAX_BYTES = 8 * 1024 * 1024
EXCEPTION_DISCORD_WEBHOOK_KEY = b"carrot-exception-v1"
EXCEPTION_DISCORD_WEBHOOK_OBFUSCATED = (
  "CxUGAhxOAkocChYTGxsLQE4ZXEwAAhtAA0gHEAwKGwdGXlsfQgdTUEVKXkEcUkpaVEdEWkAkRwMCFzEL"
  "MF8zS1YzWh8YJlkpVk4EUwQ0ED02IkgXKjMkQzIYIRt/HgUWUTUQWCcaAS1XKhpFUT4cGDBnLiACOx1DXQ=="
)


def limit_route_points(points, max_points=NAVI_ROUTE_MAX_POINTS):
    if max_points <= 0:
        return []
    count = len(points)
    if count <= max_points:
        return list(points)

    limited = []
    last_index = count - 1
    previous_index = -1
    for i in range(max_points):
        source_index = round(i * last_index / max(1, max_points - 1))
        if source_index == previous_index:
            continue
        limited.append(points[source_index])
        previous_index = source_index
    return limited

_carrot_exception_tmux_send_lock = threading.Lock()
_carrot_exception_tmux_send_queued = False


def reset_carrot_exception_tmux_send_queue() -> None:
  global _carrot_exception_tmux_send_queued

  with _carrot_exception_tmux_send_lock:
    _carrot_exception_tmux_send_queued = False


def queue_carrot_exception_tmux_send(context: str = "", reason: str = "tmux_send") -> bool:
  global _carrot_exception_tmux_send_queued

  with _carrot_exception_tmux_send_lock:
    try:
      params = Params()
      current = params.get("CarrotException")
      if current in (None, "", b""):
        put_nonblocking = getattr(params, "put_nonblocking", None)
        if callable(put_nonblocking):
          put_nonblocking("CarrotException", reason)
        else:
          params.put("CarrotException", reason)
        _carrot_exception_tmux_send_queued = True
        print(f"[carrot_man] CarrotException {reason} queued: {context or 'exception'}")
        return True
      elif current == reason:
        _carrot_exception_tmux_send_queued = True
        return True
      return False
    except Exception as e:
      print(f"[carrot_man] failed to queue CarrotException {reason}: {e}")
      return False


def carrot_can_error_send_ready(detected_at: float | None, now: float, is_onroad: bool) -> bool:
  return is_onroad and detected_at is not None and now - detected_at >= CARROT_CAN_ERROR_TMUX_DELAY_SECONDS


def carrot_can_error_sources(car_name: str | bytes | None, car_state_current: bool, car_state,
                             radar_state_current: bool, radar_state) -> tuple[bool, bool]:
  if isinstance(car_name, bytes):
    car_name = car_name.decode("utf-8", errors="ignore")
  if not car_name or car_name.strip().upper() == "MOCK":
    return False, False

  car_can_error = car_state_current and (car_state.canTimeout or not car_state.canValid)
  radar_can_error = radar_state_current and radar_state.radarErrors.canError
  return car_can_error, radar_can_error


def carrot_can_error(car_name: str | bytes | None, car_state_current: bool, car_state,
                     radar_state_current: bool, radar_state) -> bool:
  return any(carrot_can_error_sources(car_name, car_state_current, car_state, radar_state_current, radar_state))

################ CarrotNavi
## 국가법령정보센터: 도로설계기준
#V_CURVE_LOOKUP_BP = [0., 1./800., 1./670., 1./560., 1./440., 1./360., 1./265., 1./190., 1./135., 1./85., 1./55., 1./30., 1./15.]
#V_CRUVE_LOOKUP_VALS = [300, 150, 120, 110, 100, 90, 80, 70, 60, 50, 45, 35, 30]
V_CURVE_LOOKUP_BP = [0., 1./800., 1./670., 1./560., 1./440., 1./360., 1./265., 1./190., 1./135., 1./85., 1./55., 1./30., 1./25.]
V_CRUVE_LOOKUP_VALS = [300, 150, 120, 110, 100, 90, 80, 70, 60, 50, 40, 15, 5]

# 핵심 발견 59(161차): 경로(폴리라인)가 소진돼 점이 모자라면 resample()이 만드는 조밀한 점들이 사실상
# 직선(곡률≈0)이 되어 route 후보 속도가 무제한(300)으로 오판된다. 그래서 곡률 계산 결과를 신뢰할지
# 판정한다(carrot_navi_route() 참고).
# 핵심 발견 73(267차): 예전에는 원본 점 개수(4개 이상)로 판정했다. 그런데 get_path_after_distance()는 경로가
# 남아 있으면 항상 전방 탐색거리 끝점까지 보간하므로 점 개수는 경로 소진의 지표가 못 된다. 직선 고속도로는
# 폴리라인 꼭짓점 간격이 중앙값 437 m라 300 m 창 안 점이 보통 2~3개여서 거의 항상 "부족"으로 판정됐다
# (266차 재생에서 충분 4.1%). 이제 경로가 실제로 덮는 길이가 전방 탐색거리에서 이 여유를 뺀 값 이상이면
# 충분으로 본다(같은 재생에서 99.7%, 여유 5 m).
ROUTE_PATH_COVER_MARGIN_M = 5.0

# 338차: carrot-ms route_speed.py 이식으로 carrot_navi_route()는 경로 소진 판정(route_info_sufficient)과
# 그 freeze/만료(예전 ROUTE_FREEZE_MAX_CYCLES, 핵심 발견 59/67/73)를 쓰지 않는다. 경로를 거리 기준으로 보고
# 남은 구간만 계산하므로 경로가 끝나면 곡률 후보가 없어 300(제한 없음)이 나온다. 위 route_path_covers_lookahead()
# 와 ROUTE_PATH_COVER_MARGIN_M은 테스트용 헬퍼로만 남아 있다.
#
# route 후보 속도의 사이클간(20Hz) 슬루 제한은 161차 candidate3 그대로다. 전방 창 전체의 곡률이 이 값 미만이면
# (곡선 테이블로 환산한 원시 속도가 모두 이 곡률의 속도보다 크면) 직선으로 보고 1 km/h/사이클로 제한한다.
ROUTE_STRAIGHT_CURVATURE = 0.003
ROUTE_STRAIGHT_SLEW_KMH = 1.0
# route_speed.RouteGeometry.speeds()는 곡률 0.02 미만에만 도로제한속도 하한을 씌운다. 직선 판정에 원시 속도가
# 필요해 하한 없이 받아 같은 규칙으로 직접 씌운다(테스트가 geometry.speeds(road_limit)와 같음을 확인한다).
ROUTE_ROAD_LIMIT_FLOOR_CURVATURE = 0.02


# 360차: 고속도로가 아니면 반경 150 m까지의 커브는 도로제한속도로 올리지 않고 감속한다.
# 고속도로는 지도선 꺾임 오감속을 피하려고 기존 50 m 기준을 유지한다.
ROUTE_CITY_FLOOR_CURVATURE = 1.0 / 150.0


# 378차: 고속도로·램프(highway_context)에서는 route 목표속도를 이 아래로 낮추지 않는다. 지도 경로선의 뾰족한 꺾임이
# 급커브로 계산돼 반경 약 150 m 램프에서 40까지 떨어졌다. 더 급한 곳은 비전 커브 감속에 맡긴다.
ROUTE_HIGHWAY_MIN_KPH = 70.0


def route_speeds_with_road_limit(raw_speeds, road_limit, floor_curvature=ROUTE_ROAD_LIMIT_FLOOR_CURVATURE):
  floor_from = float(np.interp(floor_curvature, V_CURVE_LOOKUP_BP, V_CRUVE_LOOKUP_VALS))
  return np.where(raw_speeds > floor_from, np.maximum(raw_speeds, road_limit), raw_speeds)

# 347차: 램프에서 route 속도가 0.4초 주기로 90~100 <-> 50~60을 오가는 문제(실차 로그 route 00000551 세그먼트 75/76,
# 램프 구간 급변 101회/43초, 최소 32). 오프라인 재현으로 두 원인을 확인했다.
# (1) 내 위치(vpPosPoint)가 약 0.8초마다 7~8 m 뒤로 튀었다가 다시 앞으로 간다(새 GPS 수신 때 추정 위치가 되돌려짐).
# (2) 램프 폴리라인은 꼭짓점이 성겨 뾰족한 코너로 들어오고, 10 m 간격 샘플이 코너를 어디에 걸치느냐에 따라
#     같은 경로에서도 위치 1~2 m 차이로 코너 최소속도가 29~47로 바뀐다.
# 그래서 route 계산에 넣는 위치는 "뒤로는 천천히, 앞으로는 빨리" 따라가게 하고, route 목표속도는 최근 1초 중앙값으로 낸다.
# 같은 로그 재현에서 램프 구간 route 속도: 기준 평균 74/최소 26/60 미만 17.3% -> 변경 후 평균 80/최소 59/60 미만 0.5%.
# 실제 코너는 몇 초 이어지므로 중앙값은 감속 시작을 최대 0.5초 늦출 뿐이다. 실차 검증은 하지 않았다.
ROUTE_SPEED_MEDIAN_WINDOW_S = 1.0
ROUTE_POSITION_BACK_GAIN = 0.03     # 측정 위치가 추정보다 뒤일 때 사이클당 반영 비율(후퇴 억제)
ROUTE_POSITION_FORWARD_GAIN = 0.3   # 측정 위치가 추정보다 앞일 때 사이클당 반영 비율(빠르게 따라잡음)
ROUTE_POSITION_RESET_GAP_S = 1.0    # 이 시간 넘게 갱신이 끊기면 필터를 새로 시작
ROUTE_POSITION_SNAP_M = 50.0        # 진행방향 오차가 이보다 크면 필터를 버리고 측정 위치로 이동
EARTH_RADIUS_M = 6371000.0


class RouteSpeedMedian:
  """route 목표속도의 최근 window_s초 중앙값. 0.4초 주기 진동의 짧은 골짜기(코너 샘플링 위상)를 걸러낸다."""

  def __init__(self, window_s=ROUTE_SPEED_MEDIAN_WINDOW_S):
    self.window_s = window_s
    self.samples = deque()

  def reset(self):
    self.samples.clear()

  def update(self, now, speed):
    self.samples.append((float(now), float(speed)))
    while self.samples and now - self.samples[0][0] > self.window_s:
      self.samples.popleft()
    return float(np.median([value for _, value in self.samples]))


class RouteForwardPosition:
  """route 계산용 위치 필터. 속도*dt로 앞으로 예측하고, 측정이 앞이면 빨리 따라가고 뒤면 천천히 따라간다."""

  def __init__(self, back_gain=ROUTE_POSITION_BACK_GAIN, forward_gain=ROUTE_POSITION_FORWARD_GAIN):
    self.back_gain = back_gain
    self.forward_gain = forward_gain
    self.position = None
    self.last_time = None

  def reset(self):
    self.position = None
    self.last_time = None

  def update(self, now, lat, lon, v_ego, heading_deg):
    if (not lat and not lon) or self.position is None or now - self.last_time > ROUTE_POSITION_RESET_GAP_S or now < self.last_time:
      self.position = (lat, lon)
      self.last_time = now
      return self.position
    heading = math.radians(heading_deg)
    advance = max(0.0, float(v_ego)) * (now - self.last_time)
    pred_lat, pred_lon = self.position
    pred_lat += math.degrees(advance * math.cos(heading) / EARTH_RADIUS_M)
    pred_lon += math.degrees(advance * math.sin(heading) / (EARTH_RADIUS_M * math.cos(math.radians(pred_lat))))
    east = math.radians(lon - pred_lon) * EARTH_RADIUS_M * math.cos(math.radians(pred_lat))
    north = math.radians(lat - pred_lat) * EARTH_RADIUS_M
    along = east * math.sin(heading) + north * math.cos(heading)  # +: 측정이 예측보다 앞
    if abs(along) > ROUTE_POSITION_SNAP_M:
      self.position = (lat, lon)
    else:
      gain = self.forward_gain if along > 0 else self.back_gain
      pred_lat += math.degrees(gain * along * math.cos(heading) / EARTH_RADIUS_M)
      pred_lon += math.degrees(gain * along * math.sin(heading) / (EARTH_RADIUS_M * math.cos(math.radians(pred_lat))))
      self.position = (pred_lat, pred_lon)
    self.last_time = now
    return self.position

# 진출 램프 안내 중에만 route 폴리라인 전방 탐색거리를 300m에서 600m로 늘린다(223차).
# 300m로는 램프 곡선이 늦게 보여 감속이 늦다는 실주행 판단. 그 외 구간은 300m 그대로.
# 판별: carrot_serv.navType == "off ramp"(_update_tbt 매핑의 101/102/104/105/111/112/114/115)이고
# xTurnInfo가 3/4(좌/우)이며 안내 지점까지 거리가 ROUTE_OFF_RAMP_TRIGGER_DIST_M 이하일 때.
# 진입 램프는 로그로 신호를 확인한 뒤 별도로 다룬다.
ROUTE_LOOKAHEAD_M = 300
ROUTE_LOOKAHEAD_OFF_RAMP_M = 600
ROUTE_OFF_RAMP_TRIGGER_DIST_M = 1000


def route_lookahead_distance(nav_type, x_turn_info, x_dist_to_turn):
    if nav_type == "off ramp" and x_turn_info in (3, 4) and x_dist_to_turn <= ROUTE_OFF_RAMP_TRIGGER_DIST_M:
        return ROUTE_LOOKAHEAD_OFF_RAMP_M
    return ROUTE_LOOKAHEAD_M


def route_path_covers_lookahead(path, lookahead_m):
    # path는 get_path_after_distance()가 돌려준 (lon, lat) 점들이다. 경로가 남아 있으면 첫 점(차 위치에서
    # 가장 가까운 경로 위 점)에서 lookahead_m까지 보간한 끝점을 포함하므로 길이가 lookahead_m와 같고,
    # 경로가 먼저 끝나면 그보다 짧다.
    if len(path) < 2:
        return False
    length = 0.0
    for p1, p2 in zip(path[:-1], path[1:]):
        length += haversine(p1[0], p1[1], p2[0], p2[1])
    return length >= lookahead_m - ROUTE_PATH_COVER_MARGIN_M


# 224차: 진출 램프 안내 지점을 지나면 시야가 곧바로 300m로 줄어 600m에서 보이던 급커브가 창 밖으로
# 빠지고(route 속도 상한 재상승), 더 가면 다시 창에 들어와 급락하던 문제를 막는다. 600m가 끝난 뒤
# 이 거리만큼은 더 달리는 동안 600m를 유지한 다음 300m로 복귀한다(223차 시뮬레이션 기준).
ROUTE_LOOKAHEAD_HOLD_M = 300


class RouteLookaheadHold:
    def __init__(self):
        self.remaining_m = 0.0
        self.last_t = None

    def reset(self):
        self.remaining_m = 0.0
        self.last_t = None

    def update(self, base_m, v_ego, now):
        dt = 0.0 if self.last_t is None else min(max(now - self.last_t, 0.0), 0.2)
        self.last_t = now
        if base_m >= ROUTE_LOOKAHEAD_OFF_RAMP_M:
            self.remaining_m = float(ROUTE_LOOKAHEAD_HOLD_M)
            return base_m
        if self.remaining_m > 0.0:
            self.remaining_m = max(0.0, self.remaining_m - max(v_ego, 0.0) * dt)
            if self.remaining_m > 0.0:
                return ROUTE_LOOKAHEAD_OFF_RAMP_M
        return base_m

# Haversine formula to calculate distance between two GPS coordinates
#haversine_cache = {}
def haversine(lon1, lat1, lon2, lat2):
    #key = (lon1, lat1, lon2, lat2)
    #if key in haversine_cache:
    #    return haversine_cache[key]

    R = 6371000  # Radius of Earth in meters
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)

    a = math.sin(dphi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2) ** 2
    distance = 2 * R * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    #haversine_cache[key] = distance
    return distance


# Get the closest point on a segment between two coordinates
def closest_point_on_segment(p1, p2, current_position):
    x1, y1 = p1
    x2, y2 = p2
    px, py = current_position

    dx = x2 - x1
    dy = y2 - y1
    if dx == 0 and dy == 0:
        return p1  # p1 and p2 are the same point

    # Parameter t is the projection factor onto the line segment
    t = ((px - x1) * dx + (py - y1) * dy) / (dx * dx + dy * dy)
    t = max(0, min(1, t))  # Clamp t to the segment

    closest_x = x1 + t * dx
    closest_y = y1 + t * dy

    return (closest_x, closest_y)


# Get path after a certain distance from the current position
def get_path_after_distance(start_index, coordinates, current_position, distance_m):
    total_distance = 0
    path_after_distance = []
    closest_index = -1
    closest_point = None
    min_distance = float('inf')

    start_index = max(0, start_index - 2)

    # 가까운 점만 탐색하도록 수정
    for i in range(start_index, len(coordinates) - 1):
        p1 = coordinates[i]
        p2 = coordinates[i + 1]
        candidate_point = closest_point_on_segment(p1, p2, current_position)
        distance = haversine(current_position[0], current_position[1], candidate_point[0], candidate_point[1])

        if distance < min_distance:
            min_distance = distance
            closest_point = candidate_point
            closest_index = i
        elif distance > min_distance and min_distance < 10:
            break

    start_index = closest_index
    # Start from the closest point and calculate the path after the specified distance
    if closest_index != -1:
        path_after_distance.append(closest_point)

        next_point = coordinates[closest_index + 1]
        first_segment_distance = haversine(closest_point[0], closest_point[1], next_point[0], next_point[1])

        # 153차: closest_point -> next_point 구간(첫 세그먼트)이 이미 distance_m을 넘는 경우,
        # next_point를 그대로 append하면 아래 루프의 remaining_distance(=distance_m-total_distance)가
        # 음수가 되어 ratio도 음수가 되고, "distance_m 지점"이라며 만들어내는 점이 진행 방향과
        # 반대(next_point에서 그 전 구간 쪽)로 튀어나간다. 이 역방향 점이 경로 끝에 인위적인 꺾임을
        # 만들고, 그 꺾임이 closest_point 위치(차량이 세그먼트 위 어디에 있는지)에 매우 민감해
        # 곡률 계산이 20Hz마다 크게 요동치는 것이 분기/램프 구간 desiredSpeed flicker의 근본 원인이었다
        # (route 폴리라인 정점 간격이 300m보다 성긴 구간에서만 발현, 153차 seg70 오프라인 재현으로 확정).
        # first_segment_distance가 이미 distance_m 이상이면 첫 세그먼트 안에서 바로 distance_m
        # 지점을 보간해 반환하고, 아래의 "다음 세그먼트로 계속 진행" 루프는 타지 않는다.
        if first_segment_distance >= distance_m and first_segment_distance > 0:
            ratio = distance_m / first_segment_distance
            interpolated_lon = closest_point[0] + ratio * (next_point[0] - closest_point[0])
            interpolated_lat = closest_point[1] + ratio * (next_point[1] - closest_point[1])
            path_after_distance.append((interpolated_lon, interpolated_lat))
            return path_after_distance, start_index, closest_point

        path_after_distance.append(next_point)
        total_distance = first_segment_distance

        # Traverse the path forward from the next point
        for i in range(closest_index + 1, len(coordinates) - 1):
            coord1 = coordinates[i]
            coord2 = coordinates[i + 1]
            segment_distance = haversine(coord1[0], coord1[1], coord2[0], coord2[1])

            if total_distance + segment_distance >= distance_m and segment_distance > 0:
                remaining_distance = distance_m - total_distance
                ratio = remaining_distance / segment_distance
                interpolated_lon = coord1[0] + ratio * (coord2[0] - coord1[0])
                interpolated_lat = coord1[1] + ratio * (coord2[1] - coord1[1])
                path_after_distance.append((interpolated_lon, interpolated_lat))
                break

            total_distance += segment_distance
            path_after_distance.append(coord2)

    return path_after_distance, start_index, closest_point


# Convert GPS coordinates to relative x, y coordinates based on a reference point and heading
def gps_to_relative_xy(gps_path, reference_point, heading_deg):
    ref_lon, ref_lat = reference_point
    relative_coordinates = []

    # Convert heading from degrees to radians
    heading_rad = math.radians(heading_deg)

    for lon, lat in gps_path:
        # Convert lat/lon differences to meters (assuming small distances for simple approximation)
        x = (lon - ref_lon) * 40008000 * math.cos(math.radians(ref_lat)) / 360
        y = (lat - ref_lat) * 40008000 / 360

        # Rotate coordinates based on the heading angle to align with the car's direction
        x_rot = x * math.cos(heading_rad) - y * math.sin(heading_rad)
        y_rot = x * math.sin(heading_rad) + y * math.cos(heading_rad)

        relative_coordinates.append((y_rot, x_rot))

    return relative_coordinates


class CarrotMan:
  def __init__(self):
    print("************************************************CarrotMan init************************************************")
    self.params = Params()
    self.params_memory = Params("/dev/shm/params")
    self.gps_location_service = get_gps_location_service(self.params)
    self.sm = messaging.SubMaster([
      'deviceState', 'carState', 'controlsState', 'radarState', 'longitudinalPlan', 'modelV2',
      'selfdriveState', 'carControl', 'navRouteNavd', self.gps_location_service,
      'navInstruction', 'carrotNavi',
    ])
    self.pm = messaging.PubMaster(['carrotMan', "navRoute", "navInstructionCarrot"])

    self.carrot_serv = CarrotServ()

    self.broadcast_ip = self.get_broadcast_address()
    self.broadcast_port = 7705
    self.carrot_man_port = 7706
    self.carrot_navi_http_port = NAVI_HTTP_PORT
    self.connection = None

    self.ip_address = "0.0.0.0"
    self.remote_addr = None

    self.vision_curve_speed = VisionCurveSpeed()
    self.carrot_curve_speed_params()

    self.is_running = True
    self.navi_points = []
    self.navi_points_start_index = 0
    self.navi_route_speed_filt = None
    self._route_geometry = None
    self._route_geometry_key = None
    self.route_lookahead_hold = RouteLookaheadHold()
    self.route_speed_median = RouteSpeedMedian()
    self.route_position_filter = RouteForwardPosition()
    self.navi_points_active = False
    self.navd_active = False
    self.carrot_navi_route_session_id = ""
    self.carrot_navi_route_sequence = -1
    self.carrot_navi_route_owned = False

    self.active_carrot_last = False

    self._rgdata_ts_lock = threading.Lock()
    self._last_rgdata_timestamp_ms = 0
    self._navi_event_lock = threading.Lock()
    self._last_navi_event: Optional[Dict[str, Any]] = None
    self._last_navi_event_by_type: Dict[str, Dict[str, Any]] = {}
    self._last_complex_crossroad: Dict[str, Any] = {}

    self.is_metric = self.params.get_bool("IsMetric")

    self.carrot_zmq_thread = threading.Thread(target=self.carrot_cmd_zmq, args=[], daemon=True)
    self.carrot_zmq_thread.start()

    self.carrot_route_thread = threading.Thread(target=self.carrot_route, args=[], daemon=True)
    self.carrot_route_thread.start()

    threading.Thread(target=self.broadcast_version_info, daemon=True).start()

  def get_broadcast_address(self):
    # Prefer the interface carrying the default route. Ubuntu PCs generally
    # do not have the C3-era br0 interface, while devices normally use wlan0.
    try:
      local_ip = self.get_local_ip()
      ipv4_addrs = [
        addr
        for addresses in psutil.net_if_addrs().values()
        for addr in addresses
        if addr.family == socket.AF_INET and not addr.address.startswith("127.")
      ]
      ipv4_addrs.sort(key=lambda addr: addr.address != local_ip)
      for addr in ipv4_addrs:
        if addr.broadcast:
          return addr.broadcast
        if addr.netmask:
          return str(ipaddress.ip_network(f"{addr.address}/{addr.netmask}", strict=False).broadcast_address)
    except Exception as e:
      print(f"[carrot_man] failed to resolve broadcast address: {e}")
    return "255.255.255.255"

  def get_local_ip(self):
      try:
          # 외부 서버와의 연결을 통해 로컬 IP 확인
          with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
              s.connect(("8.8.8.8", 80))  # Google DNS로 연결 시도
              return s.getsockname()[0]
      except Exception:
          return None


  # 브로드캐스트 메시지 전송
  def broadcast_version_info(self):
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
    frame = 0
    next_broadcast_time = 0.0
    last_network_error_log_time = 0.0
    self.save_toggle_values()

    rk = Ratekeeper(20, print_delay_threshold=None)

    while self.is_running:
      try:
        self.sm.update(0)
        navd_route_updated = self.sm.updated['navRouteNavd']
        if navd_route_updated:
          self.send_routes(self.sm['navRouteNavd'].coordinates, True)
        carrot_navi_service_active = self.sm.alive['carrotNavi'] and self.sm.valid['carrotNavi']
        carrot_navi = self.carrot_serv.read_carrot_navi(self.sm)
        if (
          self.sm.updated['carrotNavi'] or navd_route_updated
          or (self.carrot_navi_route_session_id and not carrot_navi_service_active)
        ):
          self._update_carrot_navi_route(carrot_navi, force=navd_route_updated)
        remote_addr = self.remote_addr
        remote_ip = remote_addr[0] if remote_addr is not None else ""
        vturn_speed = self.carrot_curve_speed(self.sm)
        coords, distances, route_speed = self.carrot_navi_route()

        #print("coords=", coords)
        #print("curvatures=", curvatures)
        self.carrot_serv.update_navi(remote_ip, self.sm, self.pm, vturn_speed, coords, distances, route_speed,
                                     self.gps_location_service, carrot_navi=carrot_navi)

        now = time.monotonic()
        if now >= next_broadcast_time:
          next_broadcast_time = now + (BROADCAST_REMOTE_INTERVAL if remote_addr is not None else BROADCAST_INTERVAL)
          try:
            self.broadcast_ip = self.get_broadcast_address() if remote_addr is None else remote_addr[0]
            if not PC:
              ip_address = socket.gethostbyname(socket.gethostname())
            else:
              ip_address = self.get_local_ip()
            if ip_address is None:
              raise OSError(errno.ENETUNREACH, "Network is unreachable")
            if ip_address != self.ip_address:
              self.ip_address = ip_address
              self.remote_addr = None
            self.params_memory.put_nonblocking("NetworkAddress", self.ip_address)

            msg = self.make_send_message()
            if self.broadcast_ip is not None:
              dat = msg.encode('utf-8')
              sock.sendto(dat, (self.broadcast_ip, self.broadcast_port))
            #for i in range(1, 255):
            #  ip_tuple = socket.inet_aton(self.broadcast_ip)
            #  new_ip = ip_tuple[:-1] + bytes([i])
            #  address = (socket.inet_ntoa(new_ip), self.broadcast_port)
            #  sock.sendto(dat, address)

            if remote_addr is None:
              #print(f"Broadcasting: {self.broadcast_ip}") #:{msg}")
              if not self.navd_active:
                #print("clear path_points: navd_active: ", self.navd_active)
                self.navi_points = []
                self.navi_points_active = False

          except OSError as e:
            if e.errno in (errno.ENETUNREACH, errno.EHOSTUNREACH, errno.ENETDOWN):
              if self.connection:
                self.connection.close()
              self.connection = None
              self.remote_addr = None
              self.ip_address = "0.0.0.0"
              self.params_memory.put_nonblocking("NetworkAddress", self.ip_address)
              next_broadcast_time = now + BROADCAST_NETWORK_ERROR_RETRY_INTERVAL
              if now - last_network_error_log_time >= BROADCAST_NETWORK_ERROR_LOG_INTERVAL:
                print(f"[carrot_man] broadcast skipped: {e}")
                last_network_error_log_time = now
            else:
              if self.connection:
                self.connection.close()
              self.connection = None
              print(f"##### broadcast_error...: {e}")
              traceback.print_exc()
              queue_carrot_exception_tmux_send("broadcast_version_info")
          except Exception as e:
            if self.connection:
              self.connection.close()
            self.connection = None
            print(f"##### broadcast_error...: {e}")
            traceback.print_exc()
            queue_carrot_exception_tmux_send("broadcast_version_info")

        rk.keep_time()
        frame += 1
      except Exception as e:
        print(f"broadcast_version_info error...: {e}")
        traceback.print_exc()
        queue_carrot_exception_tmux_send("broadcast_version_info")
        time.sleep(1)


  def _update_carrot_navi_route(self, navi: CarrotNaviControl | None, force: bool = False):
    previous_session = self.carrot_navi_route_session_id
    route_owned = self.carrot_navi_route_owned
    if navi is None:
      if not previous_session:
        return
      self.carrot_navi_route_session_id = ""
      self.carrot_navi_route_sequence = -1
      if force:
        self.carrot_navi_route_owned = False
        return
      if not route_owned:
        return
      points = ()
    else:
      new_session = navi.session_id != previous_session
      route = navi.route
      if not force and not new_session and route.sequence == self.carrot_navi_route_sequence:
        route_available = route.present and bool(route.polyline)
        if not route_available or self.navi_points_active or not self.params.get_bool("IsOnroad"):
          return
      self.carrot_navi_route_session_id = navi.session_id
      self.carrot_navi_route_sequence = route.sequence
      points = route.polyline if route.present else ()
      if not points and force:
        self.carrot_navi_route_owned = False
        return
      if not points and not route_owned:
        return

    coords = [
      {"latitude": latitude, "longitude": longitude}
      for latitude, longitude in points
    ]
    self.navi_points = [(point["longitude"], point["latitude"]) for point in coords]
    self.navi_points_start_index = 0
    self.navi_points_active = bool(self.navi_points)
    # 핵심 발견 65(166차): 경로가 여전히 활성으로 갱신되는 경우(navi_points_active=True)에는
    # navi_route_speed_filt를 리셋하지 않는다. 매 갱신마다 filt를 None으로 되돌리면, 그 직후
    # 사이클에서 route_info_sufficient가 False일 때(수신 직후 원본 점이 아직 부족한 경우)
    # 159/161차 freeze 로직이 얼릴 대상을 잃어 nRoadLimitSpeed로 무보정 폴백한다(핵심 발견 65).
    # 경로가 완전히 끊기는 경우에만 필터도 함께 초기화한다.
    if not self.navi_points_active:
      self.navi_route_speed_filt = None
    self.carrot_navi_route_owned = self.navi_points_active
    # Keep the existing route consumer alive without asking navd to calculate a
    # different route from the app's destination.
    self.navd_active = self.navi_points_active
    self.send_routes(coords)

  def _route_curve_speed(self, navi_points, start_point, lookahead_m):
    # 338차: carrot-ms route_speed.py 이식. 경로를 거리 기준(RouteGeometry)으로 보고 앞쪽 곡선 목표속도에서
    # 물리식(v^2 = v0^2 + 2ad)과 반응시간으로 지금 허용되는 상한을 구한다(route_turn_speed_preview).
    # 예전 time_delay/time_wait 보정, 경로 소진 freeze, 낡은 값 지움은 쓰지 않는다.
    if start_point is None:
      return 300
    # navi_points는 대부분 새 리스트로 교체되지만 외부 수신 스레드가 append로 채우는 경로도 있어
    # (객체 동일성만 보지 않고) 길이와 양 끝점까지 같아야 캐시한 지오메트리를 재사용한다.
    key = (id(navi_points), len(navi_points), navi_points[0], navi_points[-1])
    geometry = getattr(self, '_route_geometry', None)
    if geometry is None or getattr(self, '_route_geometry_key', None) != key:
      try:
        geometry = RouteGeometry(navi_points)
      except ValueError:
        self._route_geometry = None
        self._route_geometry_key = None
        return 300
      self._route_geometry = geometry
      self._route_geometry_key = key

    v_ego = self.sm['carState'].vEgo
    deceleration = self.carrot_serv.autoNaviSpeedDecelRate
    at = geometry.position(self.navi_points_start_index, start_point)
    # 진출 램프 600 m 시야(223/224차)는 유지한다: 속도 기반 시야(300~800 m)와 둘 중 긴 쪽을 쓴다.
    horizon = max(route_horizon(v_ego, deceleration), lookahead_m)
    # 359차: 고속도로 진출 안내 중이면 분기점 뒤 곡률로 진입속도를 한 번 구한다(carrot_serv가 고정해 쓴다).
    x_dist = getattr(self.carrot_serv, 'xDistToTurn', 0)
    if (getattr(self.carrot_serv, 'xTurnInfo', -1) in (3, 4) and 0 < x_dist <= 1000
        and getattr(self.carrot_serv, 'ramp_curve_speed', 0) is None):
      self.carrot_serv.ramp_curve_speed = ramp_entry_curve_speed(
        geometry, at + x_dist, max(.01, self.carrot_serv.mapTurnSpeedFactor), deceleration)
    # 358차: 고속도로·램프에서는 성긴 꼭짓점을 급커브로 보지 않는다.
    # 369차: 시내에서도 45도 미만으로 꺾인 성긴 꼭짓점은 뺀다(완만한 커브는 비전 감속에 맡긴다).
    _, _, raw = geometry.speeds(at, horizon, 0., skip_sparse=getattr(self.carrot_serv, 'highway_context', False),
                                skip_gentle_sparse=True)
    floor_curvature = (ROUTE_ROAD_LIMIT_FLOOR_CURVATURE if getattr(self.carrot_serv, 'highway_context', False)
                       else ROUTE_CITY_FLOOR_CURVATURE)
    speeds = route_speeds_with_road_limit(raw, self.carrot_serv.nRoadLimitSpeed, floor_curvature)

    # carrot_serv.update_navi()가 같은 계수와 하한을 적용하므로, 제동 기울기가 아니라 그 목표속도 기준으로 계획한다.
    factor = max(.01, self.carrot_serv.mapTurnSpeedFactor)
    lower_limit = self.carrot_serv.autoCurveSpeedLowerLimit
    if getattr(self.carrot_serv, 'highway_context', False):
      lower_limit = max(lower_limit, ROUTE_HIGHWAY_MIN_KPH)
    targets = np.maximum(speeds * factor, lower_limit)
    out_speed = route_turn_speed_preview(targets, ROUTE_STEP_M, v_ego, deceleration) / factor

    # candidate3(161차): 전방 창이 직선일 때만 사이클간 슬루 제한. 실제 커브 감속에는 관여하지 않는다.
    straight_speed = float(np.interp(ROUTE_STRAIGHT_CURVATURE, V_CURVE_LOOKUP_BP, V_CRUVE_LOOKUP_VALS))
    straight = len(raw) == 0 or float(np.min(raw)) > straight_speed
    if self.navi_route_speed_filt is not None and straight:
      out_speed = min(max(out_speed, self.navi_route_speed_filt - ROUTE_STRAIGHT_SLEW_KMH),
                      self.navi_route_speed_filt + ROUTE_STRAIGHT_SLEW_KMH)
    self.navi_route_speed_filt = out_speed
    # 347차: 슬루 제한용 filt에는 원시 값을 남기고, 호출자에게는 최근 1초 중앙값을 준다.
    speed_median = getattr(self, 'route_speed_median', None)
    if speed_median is not None:
      return speed_median.update(time.monotonic(), out_speed)
    return out_speed

  def carrot_navi_route(self):

    if self.carrot_serv.active_carrot > 1:
      if False and self.navd_active:  # mabox always active
        self.navd_active = False
        self.params.remove("NavDestination")
    is_onroad = self.params.get_bool("IsOnroad")
    if not is_onroad or not self.navi_points_active or not SHAPELY_AVAILABLE or (self.carrot_serv.active_carrot <= 1 and not self.navd_active):
      #print(f"navi_points_active: {self.navi_points_active}, active_carrot: {self.carrot_serv.active_carrot}")
      if self.navi_points_active:
        print("navi_points_active: ", self.navi_points_active, "active_carrot: ", self.carrot_serv.active_carrot, "navd_active: ", self.navd_active)
        #haversine_cache.clear()
        #curvature_cache.clear()
        self.navi_points = []
        self.navi_points_active = False
        self._route_geometry = None
        self._route_geometry_key = None
        self.route_lookahead_hold.reset()
        for route_filter in (getattr(self, 'route_speed_median', None), getattr(self, 'route_position_filter', None)):
          if route_filter is not None:
            route_filter.reset()
        if self.active_carrot_last > 1:
          #self.params.remove("NavDestination")
          pass
      self.active_carrot_last = self.carrot_serv.active_carrot
      return [],[],300

    current_position = (self.carrot_serv.vpPosPointLon, self.carrot_serv.vpPosPointLat)
    heading_deg = self.carrot_serv.bearing
    # 347차: route 계산에 쓰는 위치만 후퇴를 억제한 값으로 바꾼다(다른 소비자는 vpPosPoint를 그대로 쓴다).
    position_filter = getattr(self, 'route_position_filter', None)
    if position_filter is not None:
      filtered_lat, filtered_lon = position_filter.update(
        time.monotonic(), current_position[1], current_position[0], self.sm['carState'].vEgo, heading_deg)
      current_position = (filtered_lon, filtered_lat)

    distance_interval = 10.0
    out_speed = 300
    lookahead_m = self.route_lookahead_hold.update(
      route_lookahead_distance(
        getattr(self.carrot_serv, "navType", None),
        getattr(self.carrot_serv, "xTurnInfo", -1),
        getattr(self.carrot_serv, "xDistToTurn", 0),
      ),
      self.sm['carState'].vEgo,
      time.monotonic(),
    )
    navi_points = self.navi_points  # 수신 스레드가 교체해도 이번 사이클은 같은 리스트로 계산한다
    path, self.navi_points_start_index, start_point = get_path_after_distance(self.navi_points_start_index, navi_points, current_position, lookahead_m)
    relative_coords = []
    resampled_points = []
    resampled_distances = []
    if path:
        #relative_coords = gps_to_relative_xy(path, current_position, heading_deg)
        relative_coords = gps_to_relative_xy(path, start_point, heading_deg)
        # 앱 화면용 점/거리(10 m 간격 재표본). 338차부터 속도 계산에는 쓰지 않는다.
        line = LineString(relative_coords)
        current_distance = 0
        while current_distance <= line.length:
            point = line.interpolate(current_distance)
            resampled_points.append((point.x, point.y))
            resampled_distances.append(current_distance)
            current_distance += distance_interval

    out_speed = self._route_curve_speed(navi_points, start_point, lookahead_m)
    return resampled_points, resampled_distances, out_speed


  def make_send_message(self):
    msg = {}
    msg['Carrot2'] = self.params.get("Version")
    isOnroad = self.params.get_bool("IsOnroad")
    msg['IsOnroad'] = isOnroad
    msg['CarrotRouteActive'] = self.navi_points_active
    msg['ip'] = self.ip_address
    msg['port'] = self.carrot_man_port
    msg['navi_debug'] = 0
    msg['navi_http_port'] = self.carrot_navi_http_port
    self.controls_active = False
    self.xState = 0
    self.trafficState = 0
    v_ego_kph = 0
    log_carrot = ""
    v_cruise_kph = 0
    carcruiseSpeed = 0
    if not isOnroad:
      self.xState = 0
      self.trafficState = 0
    else:
      if self.sm.alive['carState']:
        carState = self.sm['carState']
        v_ego_kph = int(carState.vEgoCluster * 3.6 + 0.5)
        log_carrot = carState.logCarrot
        v_cruise_kph = carState.vCruise
        carcruiseSpeed = carState.cruiseState.speed * 3.6
      if self.sm.alive['selfdriveState']:
        selfdrive = self.sm['selfdriveState']
        self.controls_active = selfdrive.active
      if self.sm.alive['longitudinalPlan']:
        lp = self.sm['longitudinalPlan']
        self.xState = lp.xState
        self.trafficState = lp.trafficState

    msg['log_carrot'] = log_carrot
    msg['v_cruise_kph'] = v_cruise_kph
    msg['carcruiseSpeed'] = carcruiseSpeed
    msg['v_ego_kph'] = v_ego_kph
    msg['tbt_dist'] = self.carrot_serv.xDistToTurn
    msg['sdi_dist'] = self.carrot_serv.xSpdDist
    msg['active'] = self.controls_active
    msg['xState'] = self.xState
    msg['trafficState'] = self.trafficState
    return json.dumps(msg)


  def carrot_man_thread(self):
    while True:
      try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
          sock.settimeout(10)  # 소켓 타임아웃 설정 (10초)
          sock.bind(('0.0.0.0', self.carrot_man_port))  # UDP 포트 바인딩
          print("#########carrot_man_thread: UDP thread started...")

          while True:
            try:
              #self.remote_addr = None
              # 데이터 수신 (UDP는 recvfrom 사용)
              try:
                data, remote_addr = sock.recvfrom(4096)  # 최대 4096 바이트 수신
                #print(f"Received data from {self.remote_addr}")

                if not data:
                  raise ConnectionError("No data received")

                if self.remote_addr is None:
                  print("Connected to: ", remote_addr)
                self.remote_addr = remote_addr
                try:
                  json_obj = json.loads(data.decode())
                  self.carrot_serv.update(json_obj)
                except Exception as e:
                  print(f"carrot_man_thread: json error...: {e}")
                  print(data)

                # 응답 메시지 생성 및 송신 (UDP는 sendto 사용)
                #try:
                #  msg = self.make_send_message()
                #  sock.sendto(msg.encode('utf-8'), self.remote_addr)
                #except Exception as e:
                #  print(f"carrot_man_thread: send error...: {e}")

              except TimeoutError:
                #print("Waiting for data (timeout)...")
                self.remote_addr = None
                time.sleep(1)

              except Exception as e:
                print(f"carrot_man_thread: error...: {e}")
                self.remote_addr = None
                break

            except Exception as e:
              print(f"carrot_man_thread: recv error...: {e}")
              self.remote_addr = None
              break

          time.sleep(1)
      except Exception as e:
        self.remote_addr = None
        print(f"Network error, retrying...: {e}")
        time.sleep(2)

  def parse_kisa_data(self, data: bytes):
    result = {}

    try:
      decoded = data.decode('utf-8')
    except UnicodeDecodeError:
      print("Decoding error:", data)
      return result

    parts = decoded.split('/')
    for part in parts:
      if ':' in part:
        key, value = part.split(':', 1)
        try:
          result[key] = int(value)
        except ValueError:
          result[key] = value
    return result

  def kisa_app_thread(self):
    while True:
      try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
          sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
          sock.settimeout(10)  # 소켓 타임아웃 설정 (10초)
          sock.bind(('', 12345))  # UDP 포트 바인딩
          print("#########kisa_app_thread: UDP thread started...")

          while True:
            try:
              #self.remote_addr = None
              # 데이터 수신 (UDP는 recvfrom 사용)
              try:
                data, remote_addr = sock.recvfrom(4096)  # 최대 4096 바이트 수신
                #print(f"Received data from {self.remote_addr}")

                if not data:
                  raise ConnectionError("No data received")

                #if self.remote_addr is None:
                #  print("Connected to: ", remote_addr)
                #self.remote_addr = remote_addr
                try:
                  print(data)
                  kisa_data = self.parse_kisa_data(data)
                  self.carrot_serv.update_kisa(kisa_data)
                  #json_obj = json.loads(data.decode())
                  #print(json_obj)
                except Exception as e:
                  traceback.print_exc()
                  queue_carrot_exception_tmux_send("kisa_app_thread")
                  print(f"kisa_app_thread: json error...: {e}")
                  print(data)

              except TimeoutError:
                #print("Waiting for data (timeout)...")
                #self.remote_addr = None
                time.sleep(1)

              except Exception as e:
                print(f"kisa_app_thread: error...: {e}")
                #self.remote_addr = None
                break

            except Exception as e:
              print(f"kisa_app_thread: recv error...: {e}")
              #self.remote_addr = None
              break

          time.sleep(1)
      except Exception as e:
        #self.remote_addr = None
        print(f"Network error, retrying...: {e}")
        time.sleep(2)

  def make_tmux_data(self):
    try:
      subprocess.run("rm -f /data/media/tmux.log; tmux capture-pane -pq -S-1000 > /data/media/tmux.log", shell=True, capture_output=True, text=False, check=True)
      subprocess.run("/data/openpilot/openpilot/selfdrive/apilot.py", shell=True, capture_output=True, text=False)
      return True
    except Exception as e:
      print(f"TMUX creation error: {e}")
      return False

  def _tmux_upload_payload(self, tmux_why):
    def get_private_ip_by_iface(name="wlan0"):
      addrs = psutil.net_if_addrs().get(name, [])

      for addr in addrs:
          if addr.family == socket.AF_INET:
              try:
                  ip_obj = ipaddress.ip_address(addr.address)
                  if ip_obj.is_private:
                      return addr.address
              except ValueError:
                  continue
      return None

    def _pstr(key):
      v = Params().get(key) or ""
      return v.decode("utf-8", errors="ignore") if isinstance(v, bytes) else v

    return {
      "tmux_why"           : tmux_why,
      "car_name"          : _pstr("CarName"),
      "git_branch"        : _pstr("GitBranch"),
      "github_id"         : _pstr("GithubUsername"),
      "git_remote"        : _pstr("GitRemote"),
      "git_commit"        : _pstr("GitCommit"),
      "git_commit_date"   : _pstr("GitCommitDate"),
      "dongle_id"         : _pstr("DongleId"),
      "device_serial"     : _pstr("HardwareSerial"),
      "local_ip"          : get_private_ip_by_iface("wlan0"),
    }

  def _post_tmux_target(self, label, url, headers, payload, send_settings=False):
    settings_path = None
    if send_settings:
      self.save_toggle_values()
      settings_path = "/data/toggle_values.json"

    response = post_tmux_web(
      url,
      headers,
      payload,
      "/data/media/tmux.log",
      settings_path,
      requests.post,
    )
    print(f"[carrot_man] {label}: status={response.status_code} {response.text}")
    return response

  def _tmux_toss_only(self):
    """Return True when tmux diagnostics must stay exclusively on Toss."""
    try:
      upload_settings = read_web_settings()
    except Exception:
      upload_settings = {}
    target, _, _ = selected_upload_settings(upload_settings)
    return target == "toss"

  def send_tmux_web(self, tmux_why, send_settings=False):
    """Upload tmux diagnostics to Google Drive as a single zip
    (tmux.log [+ toggle_values.json] + metadata.json).

    기존 Carrot/Toss "선택 전송" HTTP 업로드를 대체함(17차).
    send_tmux_carrot_logs()(Discord carrot_logs 포럼용 독립 고정 전송)는
    이 변경과 무관하며 그대로 둔다.
    """
    tmp_dir = None
    try:
      payload = self._tmux_upload_payload(tmux_why)
      if send_settings:
        self.save_toggle_values()

      def build_zip(zip_path):
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
          if os.path.isfile("/data/media/tmux.log"):
            zf.write("/data/media/tmux.log", arcname="tmux.log")
          if send_settings and os.path.isfile("/data/toggle_values.json"):
            zf.write("/data/toggle_values.json", arcname="toggle_values.json")
          zf.writestr("metadata.json", json.dumps(payload, ensure_ascii=False, indent=2))

      def safe_part(value):
        text = "".join(ch if ch.isalnum() or ch in ("-", "_") else "_" for ch in str(value or ""))
        return text[:40] or "unknown"

      timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
      zip_filename = f"tmux_{safe_part(payload.get('car_name'))}_{safe_part(tmux_why)}_{timestamp}.zip"

      tmp_dir = tempfile.mkdtemp(prefix="carrot_tmux_")
      zip_path = os.path.join(tmp_dir, zip_filename)
      build_zip(zip_path)

      drive_result = asyncio.run(gdrive_upload.upload_file_resumable(zip_path, zip_filename))
      print(f"[carrot_man] gdrive tmux upload: id={drive_result.get('id')} name={drive_result.get('name')}")
      return SimpleNamespace(ok=True, status_code=200, drive_result=drive_result)
    except Exception as e:
      print(f"web tmux sending error...: {e}")
      traceback.print_exc()
      return None
    finally:
      if tmp_dir:
        shutil.rmtree(tmp_dir, ignore_errors=True)

  def send_tmux_carrot_logs(self, tmux_why, send_settings=False):
    """Send the independent copy consumed by the Discord carrot_logs forum."""
    if self._tmux_toss_only():
      print("[carrot_man] carrot_logs upload skipped: Toss-only target selected")
      return None
    try:
      payload = self._tmux_upload_payload(tmux_why)
      url, headers = carrot_logs_web_target()
      return self._post_tmux_target("carrot_logs upload", url, headers, payload, send_settings)
    except Exception as e:
      print(f"carrot_logs tmux sending error...: {e}")
      traceback.print_exc()
      return None

  def _param_text(self, key, default=""):
    try:
      v = self.params.get(key)
      if isinstance(v, bytes):
        v = v.decode("utf-8", errors="replace")
      v = str(v or "").strip()
      return v or default
    except Exception:
      return default

  def _decode_tmux_discord_webhook_url(self):
    try:
      data = base64.b64decode(EXCEPTION_DISCORD_WEBHOOK_OBFUSCATED)
      decoded = bytes(
        byte ^ EXCEPTION_DISCORD_WEBHOOK_KEY[index % len(EXCEPTION_DISCORD_WEBHOOK_KEY)]
        for index, byte in enumerate(data)
      )
      return decoded.decode("utf-8").strip()
    except Exception:
      return ""

  def _tmux_discord_webhook_url(self):
    disabled = os.environ.get("CARROT_EXCEPTION_DISCORD_WEBHOOK_DISABLE", "").strip().lower()
    if disabled in ("1", "true", "yes", "on"):
      return ""

    for key in ("CARROT_EXCEPTION_DISCORD_WEBHOOK_URL", "CARROT_DISCORD_WEBHOOK_URL", "DISCORD_WEBHOOK_URL"):
      value = os.environ.get(key, "").strip()
      if value:
        return value

    for key in (
      "CarrotExceptionDiscordWebhookUrl",
      "CarrotDiscordWebhookUrl",
      "CarrotDiscordWebhookURL",
      "DiscordWebhookUrl",
      "DiscordWebhookURL",
    ):
      value = self._param_text(key)
      if value:
        return value
    return self._decode_tmux_discord_webhook_url()

  def _github_repo_url(self):
    remote = self._param_text("GitRemote")
    if remote.startswith("git@github.com:"):
      remote = "https://github.com/" + remote[len("git@github.com:"):]
    if remote.startswith("https://github.com/") or remote.startswith("http://github.com/"):
      remote = remote.removesuffix(".git")
      return remote.replace("http://github.com/", "https://github.com/", 1)

    github_user = self._param_text("GithubUsername")
    if github_user:
      return f"https://github.com/{github_user}/openpilot"
    return "https://github.com/ajouatom/openpilot"

  def _tmux_discord_content(self, tmux_why, web_ok, web_response):
    branch = self._param_text("GitBranch", "unknown")
    commit = self._param_text("GitCommit", "unknown")
    commit_date = self._param_text("GitCommitDate", "unknown")
    repo_url = self._github_repo_url()
    commit_text = (
      f"[{commit[:8]}]({repo_url}/commit/{commit})"
      if commit and commit != "unknown"
      else "unknown"
    )
    web_status = getattr(web_response, "status_code", None) if web_response is not None else None
    lines = [
      "# Carrot Exception",
      "### Upload",
      f"- Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
      f"- Reason: {tmux_why}",
      f"- Web: {'ok' if web_ok else 'failed'}" + (f" ({web_status})" if web_status is not None else ""),
      "### Device",
      f"- Car name: {self._param_text('CarName', 'none')}",
      f"- DongleId: {self._param_text('DongleId', 'unknown')}",
      f"- Serial: {self._param_text('HardwareSerial', 'unknown')}",
      f"- GitHub: {repo_url}",
      f"- Branch: {branch}",
      f"- Commit: {commit_text} ({commit_date})",
    ]
    return "\n".join(lines)[:1900]

  def send_tmux_discord(self, tmux_why, web_ok=False, web_response=None, send_settings=False):
    if self._tmux_toss_only():
      print("[carrot_man] discord tmux skipped: Toss-only target selected")
      return False
    url = self._tmux_discord_webhook_url()
    if not url:
      return False
    if not url.startswith(("http://", "https://")):
      print("[carrot_man] discord tmux skipped: invalid webhook url")
      return False

    payload = {
      "username": "Carrot Exception",
      "content": self._tmux_discord_content(tmux_why, web_ok, web_response),
      "allowed_mentions": {"parse": []},
      "flags": 4,
    }

    tmux_path = "/data/media/tmux.log"
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    branch = self._param_text("GitBranch", "unknown").replace("/", "__")
    files = []
    opened_files = []
    try:
      if os.path.exists(tmux_path):
        tmux_size = os.path.getsize(tmux_path)
        if tmux_size <= DISCORD_TMUX_FILE_MAX_BYTES:
          tmux_file = open(tmux_path, "rb")
          opened_files.append(tmux_file)
          files.append(("files[0]", (f"{tmux_why}-{stamp}-{branch}.txt", tmux_file, "text/plain")))
        else:
          with open(tmux_path, "rb") as f:
            head = f.read(DISCORD_TMUX_FILE_MAX_BYTES // 2)
            f.seek(max(0, tmux_size - DISCORD_TMUX_FILE_MAX_BYTES // 2))
            tail = f.read(DISCORD_TMUX_FILE_MAX_BYTES // 2)
          truncated = head + b"\n\n===== DISCORD TMUX TRUNCATED =====\n\n" + tail
          files.append(("files[0]", (f"{tmux_why}-{stamp}-{branch}-truncated.txt", truncated, "text/plain")))

      toggle_path = "/data/toggle_values.json"
      if send_settings and os.path.exists(toggle_path) and os.path.getsize(toggle_path) <= DISCORD_TMUX_FILE_MAX_BYTES:
        toggle_file = open(toggle_path, "rb")
        opened_files.append(toggle_file)
        files.append(("files[1]", (f"toggles-{stamp}.json", toggle_file, "application/json")))

      if files:
        response = requests.post(
          url,
          data={"payload_json": json.dumps(payload, ensure_ascii=False)},
          files=files,
          timeout=12,
        )
      else:
        response = requests.post(url, json=payload, timeout=12)

      ok = 200 <= response.status_code < 300
      print(f"[carrot_man] discord tmux {'sent' if ok else 'failed'}: status={response.status_code} reason={tmux_why}")
      return ok
    except Exception as e:
      print(f"discord tmux sending error...: {e}")
      traceback.print_exc()
      return False
    finally:
      for fileobj in opened_files:
        try:
          fileobj.close()
        except Exception:
          pass

  def get_all_toggle_values(self):
    toggle_values = {}

    for k in self.params.all_keys():
      # key 정리
      if isinstance(k, (bytes, bytearray, memoryview)):
        try:
          key = k.decode("utf-8")
        except Exception:
          continue
      else:
        key = str(k)

      # 타입 확인 + 제외
      try:
        t = self.params.get_type(key)
      except Exception:
        continue
      if t in (ParamKeyType.BYTES, ParamKeyType.JSON):
        continue

      # default 없는 키 제외
      try:
        dv = self.params.get_default_value(key)
      except Exception:
        continue
      if dv is None:
        continue

      # 값 읽기 (이미 Params.get()이 타입 변환까지 해줌)
      try:
        v = self.params.get(key, block=False, return_default=False)
      except Exception:
        v = None

      # v가 None이면 default로 채우고 싶으면 dv로 대체 (선택)
      if v is None:
        v = dv

      # 최종 stringify (jsonify 용)
      if isinstance(v, (dict, list)):
        toggle_values[key] = json.dumps(v, ensure_ascii=False)
      else:
        toggle_values[key] = str(v)

    return toggle_values

  def save_toggle_values(self):
    try:
      toggle_values = self.get_all_toggle_values()
      file_path = os.path.join('/data', 'toggle_values.json')
      with open(file_path, 'w') as file:
        json.dump(toggle_values, file, indent=2)
    except Exception as e:
      print(f"save_toggle_values error: {e}")

  def carrot_cmd_zmq(self):

    context = zmq.Context()
    def setup_socket():
        socket = context.socket(zmq.REP)
        socket.bind("tcp://*:7710")
        poller = zmq.Poller()
        poller.register(socket, zmq.POLLIN)
        return socket, poller

    socket, poller = setup_socket()
    can_sm = messaging.SubMaster(['carState', 'radarState'])
    isOnroadCount = 0
    is_tmux_sent = False
    onroad_start_at = None
    onroad_tmux_captured = False
    onroad_tmux_next_attempt_at = 0.0
    pending_tmux_reason = None
    pending_tmux_next_attempt_at = 0.0
    can_error_detected_at = None
    can_error_tmux_requested = False
    current_onroad_car_state_seen = False
    current_onroad_radar_state_seen = False

    print("#########carrot_cmd_zmq: thread started...")
    while True:
      try:
        now = time.monotonic()
        socks = dict(poller.poll(100))

        if socket in socks and socks[socket] == zmq.POLLIN:
          message = socket.recv(zmq.NOBLOCK)
          json_obj = json.loads(message.decode())
          print(f"Received:7710 request keys: {list(json_obj) if isinstance(json_obj, dict) else []}")
        else:
          json_obj = None

        if json_obj is None:
          can_sm.update(0)
          is_onroad = self.params.get_bool("IsOnroad")
          if is_onroad:
            if onroad_start_at is None:
              onroad_start_at = now
              isOnroadCount = 1
              is_tmux_sent = False
              onroad_tmux_captured = False
              onroad_tmux_next_attempt_at = 0.0
              can_error_detected_at = None
              can_error_tmux_requested = False
              current_onroad_car_state_seen = False
              current_onroad_radar_state_seen = False
            else:
              isOnroadCount += 1
              current_onroad_car_state_seen |= can_sm.updated['carState']
              current_onroad_radar_state_seen |= can_sm.updated['radarState']
          else:
            isOnroadCount = 0
            onroad_start_at = None
            is_tmux_sent = False
            onroad_tmux_captured = False
            onroad_tmux_next_attempt_at = 0.0
            can_error_detected_at = None
            can_error_tmux_requested = False
            current_onroad_car_state_seen = False
            current_onroad_radar_state_seen = False

          network_type = self.sm['deviceState'].networkType # if not force_wifi else NetworkType.wifi
          networkConnected = False if network_type == NetworkType.none else True

          if is_onroad and not can_error_tmux_requested:
            car_state_current = current_onroad_car_state_seen and can_sm.alive['carState']
            radar_state_current = current_onroad_radar_state_seen and can_sm.alive['radarState']
            car_can_error, radar_can_error = carrot_can_error_sources(
              self.params.get("CarName"), car_state_current, can_sm['carState'],
              radar_state_current, can_sm['radarState'],
            )
            if can_error_detected_at is None and (car_can_error or radar_can_error):
              can_error_detected_at = now
              sources = []
              if car_can_error:
                sources.append(f"carState(canTimeout={can_sm['carState'].canTimeout}, canValid={can_sm['carState'].canValid})")
              if radar_can_error:
                sources.append("radarState(radarErrors.canError=True)")
              print(f"[carrot_man] current onroad CAN error detected from {', '.join(sources)}; "
                    f"waiting {CARROT_CAN_ERROR_TMUX_DELAY_SECONDS:g}s before tmux capture")

            if carrot_can_error_send_ready(can_error_detected_at, now, is_onroad):
              can_error_tmux_requested = queue_carrot_exception_tmux_send(
                "CAN error observed in current onroad state", reason="can_error",
              )

          if AUTO_ONROAD_DIAGNOSTICS and onroad_start_at is not None and not is_tmux_sent:
            onroad_elapsed = now - onroad_start_at
            if not onroad_tmux_captured and onroad_elapsed >= AUTO_ONROAD_TMUX_DELAY_SECONDS and now >= onroad_tmux_next_attempt_at:
              if self.make_tmux_data():
                onroad_tmux_captured = True
                onroad_tmux_next_attempt_at = 0.0
                print(f"[carrot_man] onroad tmux captured after {onroad_elapsed:.1f}s; waiting for network upload")
              else:
                onroad_tmux_next_attempt_at = now + CARROT_EXCEPTION_UPLOAD_RETRY_SECONDS

            if onroad_tmux_captured and networkConnected and now >= onroad_tmux_next_attempt_at:
              web_response = self.send_tmux_web("onroad", send_settings = True)
              web_ok = web_response is not None and getattr(web_response, "ok", False)
              carrot_logs_response = self.send_tmux_carrot_logs("onroad", send_settings = True)
              carrot_logs_ok = carrot_logs_response is not None and getattr(carrot_logs_response, "ok", False)
              if web_ok or carrot_logs_ok:
                print(f"[carrot_man] onroad tmux upload complete: web_ok={web_ok}, carrot_logs_ok={carrot_logs_ok}")
                is_tmux_sent = True
              else:
                onroad_tmux_next_attempt_at = now + CARROT_EXCEPTION_UPLOAD_RETRY_SECONDS
          carrot_exception = self.params.get("CarrotException")
          if not is_onroad and (carrot_exception == "can_error" or pending_tmux_reason == "can_error"):
            if carrot_exception == "can_error":
              self.params.put("CarrotException", "")
            pending_tmux_reason = None
            pending_tmux_next_attempt_at = 0.0
            reset_carrot_exception_tmux_send_queue()
            carrot_exception = None
            print("[carrot_man] CAN error tmux canceled after going offroad")

          # tmux 자동 전송 끔: 수동 요청(tmux_send)만 전송하고 나머지 사유는 비운다.
          if not AUTO_ONROAD_DIAGNOSTICS and carrot_exception in CARROT_EXCEPTION_TMUX_REASONS \
              and carrot_exception != "tmux_send":
            self.params.put("CarrotException", "")
            reset_carrot_exception_tmux_send_queue()
            carrot_exception = None

          if carrot_exception in CARROT_EXCEPTION_TMUX_REASONS \
              and pending_tmux_reason is None and now >= pending_tmux_next_attempt_at:
            if self.make_tmux_data():
              pending_tmux_reason = carrot_exception
              pending_tmux_next_attempt_at = 0.0
              print(f"[carrot_man] tmux captured for {carrot_exception}; waiting for network upload")
            else:
              pending_tmux_next_attempt_at = now + CARROT_EXCEPTION_UPLOAD_RETRY_SECONDS
              reset_carrot_exception_tmux_send_queue()

          if pending_tmux_reason is not None and networkConnected and now >= pending_tmux_next_attempt_at:
            web_response = self.send_tmux_web(pending_tmux_reason, send_settings = False)
            web_ok = web_response is not None and getattr(web_response, "ok", False)
            carrot_logs_response = self.send_tmux_carrot_logs(pending_tmux_reason, send_settings = False)
            carrot_logs_ok = carrot_logs_response is not None and getattr(carrot_logs_response, "ok", False)
            discord_ok = self.send_tmux_discord(pending_tmux_reason, web_ok, web_response)
            if web_ok or carrot_logs_ok or discord_ok:
              print(f"[carrot_man] tmux upload complete for {pending_tmux_reason}: web_ok={web_ok}, carrot_logs_ok={carrot_logs_ok}, discord_ok={discord_ok}")
              if pending_tmux_reason == "exception":
                self.params.put_bool("CarrotExceptionSent", True)
              self.params.put("CarrotException", "")
              pending_tmux_reason = None
              pending_tmux_next_attempt_at = 0.0
              reset_carrot_exception_tmux_send_queue()
            else:
              pending_tmux_next_attempt_at = now + CARROT_EXCEPTION_UPLOAD_RETRY_SECONDS
        elif 'echo_cmd' in json_obj:
          try:
            result = subprocess.run(json_obj['echo_cmd'], shell=True, capture_output=True, text=False)
            exitStatus = result.returncode
            try:
              stdout = result.stdout.decode('utf-8')
              stderr = result.stderr.decode('utf-8')
            except UnicodeDecodeError:
              stdout = result.stdout.decode('euc-kr', 'ignore')
              stderr = result.stderr.decode('euc-kr', 'ignore')

            echo = json.dumps({"echo_cmd": json_obj['echo_cmd'], "exitStatus": exitStatus, "result": stdout, "error": stderr})
          except Exception as e:
            echo = json.dumps({"echo_cmd": json_obj['echo_cmd'], "exitStatus": exitStatus, "result": "", "error": f"exception error: {str(e)}"})
          #print(echo)
          socket.send(echo.encode())
        elif 'tmux_send' in json_obj:
          tmux_created = self.make_tmux_data()
          web_response = self.send_tmux_web("tmux_send") if tmux_created else None
          web_ok = web_response is not None and getattr(web_response, "ok", False)
          carrot_logs_response = self.send_tmux_carrot_logs("tmux_send") if tmux_created else None
          carrot_logs_ok = carrot_logs_response is not None and getattr(carrot_logs_response, "ok", False)
          discord_ok = self.send_tmux_discord("tmux_send", web_ok, web_response) if tmux_created else False
          result = "success" if web_ok or carrot_logs_ok or discord_ok else "failed"
          echo = json.dumps({"tmux_send": True, "result": result, "web_ok": web_ok, "carrot_logs_ok": carrot_logs_ok, "discord_ok": discord_ok})
          socket.send(echo.encode())
      except Exception as e:
        print(f"carrot_cmd_zmq error: {e}")
        socket.close()
        time.sleep(1)
        socket, poller = setup_socket()

  def recvall(self, sock, n):
    """n바이트를 수신할 때까지 반복적으로 데이터를 받는 함수"""
    data = bytearray()
    while len(data) < n:
      packet = sock.recv(n - len(data))
      if not packet:
        return None
      data.extend(packet)
    return data


  def send_routes(self, coords, from_navd=False):
    original_count = len(coords)
    coords = limit_route_points(coords, NAVI_ROUTE_MAX_POINTS)
    if original_count > len(coords):
      print(f"Route points limited: {original_count} -> {len(coords)}")

    if from_navd:
      if len(coords) > 0:
        self.navi_points = [(c.longitude, c.latitude) for c in coords]
        self.navi_points_start_index = 0
        # 핵심 발견 65(166차): 경로가 여전히 활성(len>0)으로 갱신되는 경우 navi_route_speed_filt를
        # 유지한다(_update_carrot_navi_route와 동일 원칙, 위 주석 참고).
        self.navi_points_active = True
        print("Received points from navd:", len(self.navi_points))
        self.navd_active = True

        # 경로수신 -> carrotman active되고 약간의 시간지연이 발생함..
        if not from_navd:
          self.carrot_serv.active_count = 80
          self.carrot_serv.active_sdi_count = self.carrot_serv.active_sdi_count_max
          self.carrot_serv.active_carrot = 2

        coords = [{"latitude": c.latitude, "longitude": c.longitude} for c in coords]
        #print("navdNaviPoints=", self.navi_points)
      else:
        print("Received points from navd: 0")
        self.navi_points = []
        self.navi_points_start_index = 0
        self.navi_route_speed_filt = None
        self.navi_points_active = False
        self.navd_active = False

    msg = messaging.new_message('navRoute', valid=True)
    msg.navRoute.coordinates = coords
    self.pm.send('navRoute', msg)

  def carrot_route(self):
    host = '0.0.0.0'  # 혹은 다른 호스트 주소
    port = 7709  # 포트 번호

    try:
      with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((host, port))
        s.listen()

        while True:
          print("################# waiting connection from CarrotMan route #####################")
          conn, addr = s.accept()
          with conn:
            print(f"Connected by {addr}")
            #self.clear_route()

            # 전체 데이터 크기 수신
            total_size_bytes = self.recvall(conn, 4)
            if not total_size_bytes:
              print("Connection closed or error occurred")
              continue
            try:
              total_size = struct.unpack('!I', total_size_bytes)[0]
              # 전체 데이터를 한 번에 수신
              all_data = self.recvall(conn, total_size)
              if all_data is None:
                  print("Connection closed or incomplete data received")
                  continue

              self.navi_points = []
              points = []
              for i in range(0, len(all_data), 8):
                x, y = struct.unpack('!ff', all_data[i:i+8])
                self.navi_points.append((x, y))
                coord = Coordinate.from_mapbox_tuple((x, y))
                points.append(coord)
              coords = [c.as_dict() for c in points]
              self.navi_points_start_index = 0
              self.navi_points_active = len(coords) > 0
              # 핵심 발견 65(166차): 경로가 여전히 존재하는 경우(len(coords) > 0)에는
              # navi_route_speed_filt를 리셋하지 않는다(_update_carrot_navi_route와 동일 원칙).
              if not self.navi_points_active:
                self.navi_route_speed_filt = None
              print("Received points:", len(self.navi_points))
              #print("Received points:", self.navi_points)

              self.send_routes(coords)
              """
              try:
                module_name = "route_engine"
                class_name = "RouteEngine"
                moduel = importlib.import_module(module_name)
                cls = getattr(moduel, class_name)
                route_engine_instance = cls(name="Loaded at Runtime")

                route_engine_instance.send_route_coords(coords, True)
              except Exception as e:
                print(f"route_engine error: {e}")

              #msg = messaging.new_message('navRoute', valid=True)
              #msg.navRoute.coordinates = coords
              #self.pm.send('navRoute', msg)
              """

              if len(coords):
                dest = coords[-1]
                dest['place_name'] = "External Navi"
                self.params.put("NavDestination", json.dumps(dest))
              else:
                self.navi_points = []
                self.navi_points_start_index = 0
                self.navi_route_speed_filt = None
                self.navd_active = False
                self.params.remove("NavDestination")

            except Exception as e:
              print(e)
    except Exception as e:
      print("################# CarrotMan route server error #####################")
      print(e)

  def carrot_curve_speed_params(self):
    self.autoCurveSpeedFactor = self.params.get_int("AutoCurveSpeedFactor")*0.01

  def carrot_curve_speed(self, sm):
    self.carrot_curve_speed_params()
    if not all(sm.alive[name] and sm.valid[name] for name in ('carState', 'modelV2')):
      return self.vision_curve_speed.update(None, time.monotonic())
    return self.vturn_speed(sm['carState'], sm)

  def vturn_speed(self, CS, sm):
    result = curve_speed(sm['modelV2'], CS.vEgo, self.autoCurveSpeedFactor,
                         self.carrot_serv.autoCurveSpeedLowerLimit,
                         speed_ratio=CS.vCluRatio, a_ego=CS.aEgo)
    return self.vision_curve_speed.update(result, time.monotonic(), model_time=sm.logMonoTime['modelV2'])

  def carrot_navi_thread(self):
    self.carrot_navi_tcp_server(7712)

  def _route_point_to_lon_lat(self, point: Any):
    if isinstance(point, dict):
      if not point.get("valid", True):
        return None

      lon_value = point.get("x")
      lat_value = point.get("y")

      if lon_value is None:
        lon_value = point.get("lon", point.get("longitude"))
      if lat_value is None:
        lat_value = point.get("lat", point.get("latitude"))

      if lon_value is None or lat_value is None:
        return None

      try:
        lon = float(lon_value)
        lat = float(lat_value)
      except Exception:
        return None
      if not math.isfinite(lon) or not math.isfinite(lat):
        return None
      if not -180.0 <= lon <= 180.0 or not -90.0 <= lat <= 90.0:
        return None
      return lon, lat

    if isinstance(point, (list, tuple)) and len(point) >= 2:
      try:
        lon = float(point[0])
        lat = float(point[1])
      except Exception:
        return None
      if not math.isfinite(lon) or not math.isfinite(lat):
        return None
      if not -180.0 <= lon <= 180.0 or not -90.0 <= lat <= 90.0:
        return None
      return lon, lat

    return None

  def _extract_route_points(self, payload: Any, depth: int = 0):
    if payload is None:
      return []
    if depth > 8:
      return None

    if isinstance(payload, dict):
      for key in ("vrtx", "vertices", "vertexes", "coordinates", "coords", "points", "path", "route"):
        value = payload.get(key)
        if value is not None:
          return self._extract_route_points(value, depth + 1)

      point = self._route_point_to_lon_lat(payload)
      return [point] if point is not None else None

    if not isinstance(payload, list):
      return None

    points = []
    for point in payload:
      lon_lat = self._route_point_to_lon_lat(point)
      if lon_lat is not None:
        points.append(lon_lat)

    return points

  def _limited_route_points(self, points: List[tuple]):
    return limit_route_points(points, NAVI_ROUTE_MAX_POINTS)

  def _route_payload_for_summary(self, payload: Any, depth: int = 0):
    if payload is None or depth > 8:
      return None
    if isinstance(payload, dict):
      for key in ("vrtx", "vertices", "vertexes", "coordinates", "coords", "points", "path", "route"):
        value = payload.get(key)
        if value is not None:
          return self._route_payload_for_summary(value, depth + 1)
    return payload

  def _route_summary(self, payload: Any) -> Dict[str, Any]:
    payload = self._route_payload_for_summary(payload)
    first = None
    last = None
    count = 0
    truncated = False

    if isinstance(payload, list):
      for point in payload:
        lon_lat = self._route_point_to_lon_lat(point)
        if lon_lat is None:
          continue
        if first is None:
          first = lon_lat
        last = lon_lat
        count += 1
        if count >= NAVI_ROUTE_SUMMARY_MAX_SCAN:
          truncated = True
          break
    else:
      lon_lat = self._route_point_to_lon_lat(payload)
      if lon_lat is not None:
        first = lon_lat
        last = lon_lat
        count = 1

    summary: Dict[str, Any] = {"pointCount": count}
    if first is not None:
      summary["first"] = {"lon": first[0], "lat": first[1]}
    if last is not None:
      summary["last"] = {"lon": last[0], "lat": last[1]}
    if truncated:
      summary["truncated"] = True
    return summary

  def handle_route(self, payload: Any):
    points = self._extract_route_points(payload)
    if points is None:
      print(f"Received route: unsupported payload type={type(payload).__name__}")
      return
    points = self._limited_route_points(points)

    arr = [{"x": lon, "y": lat, "valid": True} for lon, lat in points]
    if not arr:
      print("Received route: 0")
      # navd route가 비어오면 비활성 처리
      self.navi_points = []
      self.navi_points_start_index = 0
      self.navi_route_speed_filt = None
      self.navi_points_active = False
      self.navd_active = False
      return

    # valid만 필터 (필요 없으면 제거)
    valid_pts = [p for p in arr if isinstance(p, dict) and p.get("valid", True)]
    if not valid_pts:
      print("Received route: 0 valid")
      self.navi_points = []
      self.navi_points_start_index = 0
      self.navi_route_speed_filt = None
      self.navi_points_active = False
      self.navd_active = False
      return

    # x=lon, y=lat
    coords = []
    navi_points = []

    for p in valid_pts:
      try:
        lon = float(p.get("x"))
        lat = float(p.get("y"))
      except Exception:
        continue

      navi_points.append((lon, lat))
      coords.append({"latitude": lat, "longitude": lon})

    # 핵심 발견 66(167차): navRoute가 내용 변경 없이 약 1Hz로 재발행될 때마다
    # start_index를 0으로 리셋하면, 하필 분기/커브 부근(폴리라인 점 간격이
    # 촘촘한 구간)에서 get_path_after_distance()가 엉뚱한 최근접점을 다시
    # 잡아 경로가 인위적으로 소진된 것처럼 오판되는 문제가 있었다(seg21 3건/
    # seg22 1건 desiredSpeed 급변의 근본 원인). 내용이 동일하면 리셋을 건너뛴다.
    route_unchanged = (navi_points == self.navi_points)
    self.navi_points = navi_points
    if not route_unchanged:
      self.navi_points_start_index = 0
    # 핵심 발견 65(166차): 경로가 여전히 활성으로 갱신되는 경우 navi_route_speed_filt를 유지한다
    # (_update_carrot_navi_route와 동일 원칙).
    self.navi_points_active = True
    self.navd_active = True

    print("Received points:", len(self.navi_points))

    self.send_routes(coords)

    if coords:
      dest = dict(coords[-1])
      dest["place_name"] = "External Navi"
      try:
        self.params.put("NavDestination", json.dumps(dest))
      except Exception as e:
        print("NavDestination put error:", e)

  def _put_traffic_light(self, lamp: str, remain: Any, distance: Any = 0, lat: Any = None, lon: Any = None):
    try:
      remain_int = int(float(remain or 0))
    except Exception:
      remain_int = 0

    if remain_int <= 0:
      return

    try:
      distance_int = int(float(distance or 0))
    except Exception:
      distance_int = 0

    traffic_light = {
      "distance": distance_int,
      "lamp": lamp,
      "remain": remain_int,
      "ts": time.monotonic(),
    }

    try:
      if lat is not None:
        traffic_light["lat"] = float(lat)
      if lon is not None:
        traffic_light["lon"] = float(lon)
    except Exception:
      pass

    self.params_memory.put_nonblocking("TrafficLight", json.dumps(traffic_light))

  def handle_traffic_light(self, d: dict):
    if not isinstance(d, dict):
      return

    # {'distance': 120, 'greenLightRemainTime': 0, 'leftLightRemainTime': 0, 'location': {'coordString': 'x:127.045286, y:37.477032', 'latitude': 37.47703188722564, 'longitude': 127.04528634430659},
    #       'redLightRemainTime': 15, 'rightLightRemainTime': 0, 'uturnLightRemainTime': 0, 'greenLightOn': False, 'leftLightOn': False, 'redLightOn': True, 'rightLightOn': False, 'uturnLightOn': False}
    lamp = None
    remain = 0

    if d.get("redLightOn"):
      lamp = "red"
      remain = d.get("redLightRemainTime", 0)
    elif d.get("leftLightOn"):
      lamp = "left"
      remain = d.get("leftLightRemainTime", 0)
    elif d.get("greenLightOn"):
      lamp = "green"
      remain = d.get("greenLightRemainTime", 0)
    elif d.get("rightLightOn"):
      lamp = "right"
      remain = d.get("rightLightRemainTime", 0)
    elif d.get("uturnLightOn"):
      lamp = "uturn"
      remain = d.get("uturnLightRemainTime", 0)

    if lamp is None:
      return

    location = d.get("location", {})
    lat = None
    lon = None
    try:
      if isinstance(location, dict):
        if location.get("latitude") is not None:
          lat = float(location.get("latitude"))
        if location.get("longitude") is not None:
          lon = float(location.get("longitude"))
    except Exception:
      pass
    self._put_traffic_light(lamp, remain, d.get("distance", 0), lat, lon)

  def handle_traffic_light_detail(self, d: dict):
    if not isinstance(d, dict):
      return

    green_checks = (
      ("left", "left", "left_remain_time"),
      ("straight", "green", "straight_remain_time"),
      ("right", "right", "right_remain_time"),
      ("uturn", "uturn", "uturn_remain_time"),
    )
    for field, lamp, remain_field in green_checks:
      if str(d.get(field, "")).upper() == "GREEN_LIGHT_ON":
        self._put_traffic_light(lamp, d.get(remain_field, 0), d.get("distance", 0), d.get("lat"), d.get("lon"))
        return

    red_remain = 0
    for field in ("straight", "left", "right", "uturn"):
      if str(d.get(field, "")).upper() == "RED_LIGHT_ON":
        try:
          red_remain = max(red_remain, int(d.get(f"{field}_remain_time", 0) or 0))
        except Exception:
          pass

    if red_remain > 0:
      self._put_traffic_light("red", red_remain, d.get("distance", 0), d.get("lat"), d.get("lon"))

  def handle_complex_crossroad(self, d: dict):
    if not isinstance(d, dict):
      return

    image_base64 = d.get("imageBase64")
    image_hash = ""
    if isinstance(image_base64, str) and image_base64:
      digest = hashlib.sha256()
      for index in range(0, len(image_base64), 65536):
        digest.update(image_base64[index:index + 65536].encode("ascii", "ignore"))
      image_hash = digest.hexdigest()[:16]

    summary = {
      "show": bool(d.get("show", False)),
      "imageUrl": str(d.get("imageUrl", "")),
      "imageMime": str(d.get("imageMime", "")),
      "imageEncoding": str(d.get("imageEncoding", "")),
      "imageWidth": self._safe_int_or_none(d.get("imageWidth"), minimum=0) or 0,
      "imageHeight": self._safe_int_or_none(d.get("imageHeight"), minimum=0) or 0,
      "totalMeters": self._safe_int_or_none(d.get("totalMeters"), minimum=0) or 0,
      "remainRatio": self._safe_float_or_none(d.get("remainRatio"), minimum=0.0, maximum=1.0) or 0.0,
      "imageHash": image_hash,
      "ts": time.monotonic(),
    }
    self._last_complex_crossroad = summary
    self._write_navi_image_param(d, image_hash)


  def _safe_int_or_none(self, value: Any, minimum: Optional[int] = None, maximum: Optional[int] = None) -> Optional[int]:
    try:
      int_value = int(float(value))
    except Exception:
      return None
    if not math.isfinite(int_value):
      return None
    if minimum is not None and int_value < minimum:
      return None
    if maximum is not None and int_value > maximum:
      return None
    return int_value

  def _safe_float_or_none(self, value: Any, minimum: Optional[float] = None, maximum: Optional[float] = None) -> Optional[float]:
    try:
      float_value = float(value)
    except Exception:
      return None
    if not math.isfinite(float_value):
      return None
    if minimum is not None and float_value < minimum:
      return None
    if maximum is not None and float_value > maximum:
      return None
    return float_value

  def _remaining_time(self, value: Any) -> Optional[int]:
    return self._safe_int_or_none(value, minimum=1, maximum=999)

  def _traffic_light_debug_from_sinf(self, sinf: dict) -> Dict[str, Any]:
    return {
      "distanceM": self._safe_int_or_none(sinf.get("distance"), minimum=0),
      "redS": self._remaining_time(sinf.get("redLightRemainTime")),
      "straightS": self._remaining_time(sinf.get("greenLightRemainTime")),
      "leftS": self._remaining_time(sinf.get("leftLightRemainTime")),
      "rightS": self._remaining_time(sinf.get("rightLightRemainTime")),
      "uturnS": self._remaining_time(sinf.get("uturnLightRemainTime")),
      "redOn": bool(sinf.get("redLightOn")),
      "straightOn": bool(sinf.get("greenLightOn")),
      "leftOn": bool(sinf.get("leftLightOn")),
      "rightOn": bool(sinf.get("rightLightOn")),
      "uturnOn": bool(sinf.get("uturnLightOn")),
    }

  def _traffic_light_debug_from_ssinf(self, ssinf: dict) -> Dict[str, Any]:
    red_remaining = []
    for signal_key, remain_key in (
      ("straight", "straight_remain_time"),
      ("left", "left_remain_time"),
      ("right", "right_remain_time"),
      ("uturn", "uturn_remain_time"),
    ):
      if str(ssinf.get(signal_key, "")).upper() == "RED_LIGHT_ON":
        remaining = self._remaining_time(ssinf.get(remain_key))
        if remaining is not None:
          red_remaining.append(remaining)
    return {
      "distanceM": self._safe_int_or_none(ssinf.get("distance"), minimum=0),
      "redS": max(red_remaining) if red_remaining else None,
      "straightS": self._remaining_time(ssinf.get("straight_remain_time")),
      "leftS": self._remaining_time(ssinf.get("left_remain_time")),
      "rightS": self._remaining_time(ssinf.get("right_remain_time")),
      "uturnS": self._remaining_time(ssinf.get("uturn_remain_time")),
      "redOn": bool(red_remaining),
      "straightOn": str(ssinf.get("straight", "")).upper() == "GREEN_LIGHT_ON",
      "leftOn": str(ssinf.get("left", "")).upper() == "GREEN_LIGHT_ON",
      "rightOn": str(ssinf.get("right", "")).upper() == "GREEN_LIGHT_ON",
      "uturnOn": str(ssinf.get("uturn", "")).upper() == "GREEN_LIGHT_ON",
    }

  def _write_navi_image_param(self, crossroad: dict, image_hash: str):
    image_base64 = crossroad.get("imageBase64")
    if not isinstance(image_base64, str):
      image_base64 = ""
    image_too_large = len(image_base64) > NAVI_IMAGE_BASE64_MAX_CHARS
    if image_too_large:
      print(f"navi image too large; metadata only size={len(image_base64)} hash={image_hash}")
      image_base64 = ""
    image = {
      "receivedMono": time.monotonic(),
      "show": bool(crossroad.get("show", False)),
      "imageBase64": image_base64,
      "imageMime": str(crossroad.get("imageMime", "")),
      "imageEncoding": str(crossroad.get("imageEncoding", "")),
      "imageWidth": self._safe_int_or_none(crossroad.get("imageWidth"), minimum=0) or 0,
      "imageHeight": self._safe_int_or_none(crossroad.get("imageHeight"), minimum=0) or 0,
      "imageHash": image_hash,
      "imageUrl": str(crossroad.get("imageUrl", "")),
      "imageTooLarge": image_too_large,
    }
    try:
      self.params_memory.put_nonblocking(NAVI_IMAGE_PARAM, json.dumps(image, ensure_ascii=False))
    except Exception as e:
      print(f"navi image param error: {e}")


  def handle_carrot_state(self, d: dict):
    try:
      self.carrot_serv.update(d)
    except Exception as e:
      print("carrot_state update error:", e)

  def handle_unknown(self, obj: Any):
    print("[UNKNOWN]", str(obj)[:200])

  def _detect_navi_event_type(self, obj: Any) -> str:
    if not isinstance(obj, dict):
      return "unknown"

    for key in NAVI_EVENT_TYPES:
      if obj.get(key) is not None:
        return key
    return "unknown"

  def _get_timestamp_ms(self, obj: Any) -> int:
    if not isinstance(obj, dict):
      return 0
    try:
      return int(obj.get("timestamp_ms") or obj.get("timestamp") or 0)
    except Exception:
      return 0

  def _summarize_navi_event(self, event_type: str, obj: Any) -> Dict[str, Any]:
    summary: Dict[str, Any] = {"type": event_type}
    if not isinstance(obj, dict):
      return summary

    if event_type == "rgdata" and isinstance(obj.get("rgdata"), dict):
      rgdata = obj["rgdata"]
      summary.update({
        "lat": rgdata.get("vpPosPointLat"),
        "lon": rgdata.get("vpPosPointLon"),
        "speed": rgdata.get("nPosSpeed"),
        "roadLimitSpeed": rgdata.get("nRoadLimitSpeed"),
        "tbtDist": rgdata.get("nTBTDist"),
        "tbtTurnType": rgdata.get("nTBTTurnType"),
        "sdiType": rgdata.get("nSdiType"),
        "sdiDist": rgdata.get("nSdiDist"),
      })
    elif event_type in ("vrtx", "route"):
      summary.update(self._route_summary(obj.get(event_type)))
    elif event_type == "sinf" and isinstance(obj.get("sinf"), dict):
      sinf = obj["sinf"]
      summary.update({
        "distance": sinf.get("distance"),
        "redLightOn": sinf.get("redLightOn"),
        "greenLightOn": sinf.get("greenLightOn"),
        "leftLightOn": sinf.get("leftLightOn"),
      })
    elif event_type == "ssinf" and isinstance(obj.get("ssinf"), dict):
      ssinf = obj["ssinf"]
      summary.update({
        "distance": ssinf.get("distance"),
        "straight": ssinf.get("straight"),
        "left": ssinf.get("left"),
        "straightRemain": ssinf.get("straight_remain_time"),
        "leftRemain": ssinf.get("left_remain_time"),
      })
    elif event_type == "complexCrossroad" and isinstance(obj.get("complexCrossroad"), dict):
      crossroad = obj["complexCrossroad"]
      image_base64 = crossroad.get("imageBase64")
      summary.update({
        "show": bool(crossroad.get("show", False)),
        "imageUrl": str(crossroad.get("imageUrl", ""))[:200],
        "imageMime": str(crossroad.get("imageMime", ""))[:64],
        "imageWidth": self._safe_int_or_none(crossroad.get("imageWidth"), minimum=0) or 0,
        "imageHeight": self._safe_int_or_none(crossroad.get("imageHeight"), minimum=0) or 0,
        "totalMeters": self._safe_int_or_none(crossroad.get("totalMeters"), minimum=0) or 0,
        "remainRatio": self._safe_float_or_none(crossroad.get("remainRatio"), minimum=0.0, maximum=1.0) or 0.0,
        "hasImageBase64": isinstance(image_base64, str) and bool(image_base64),
        "imageBase64Size": len(image_base64) if isinstance(image_base64, str) else 0,
      })
    else:
      summary["keys"] = list(obj.keys())[:10]
    return summary

  def _sdi_label(self, sdi_type: Any) -> str:
    try:
      sdi_type_int = int(sdi_type)
    except Exception:
      return ""
    labels = {
      0: "Signal speed enforcement",
      1: "Fixed speed camera",
      2: "Section control start",
      3: "Section control end",
      4: "Section control",
      7: "Mobile speed camera",
      8: "Speed camera zone",
      13: "Traffic data",
      17: "Parking enforcement",
      20: "School zone start",
      21: "School zone end",
      22: "Speed bump",
      29: "Accident-prone section",
      30: "Sharp curve",
      38: "Frequent speeding",
      63: "Drowsy rest area",
      84: "Road caution",
    }
    return labels.get(sdi_type_int, f"SDI type {sdi_type_int}")

  def _navi_debug_line(self, label: str, value: Any) -> str:
    text = "" if value is None else str(value)
    return f"{label}: {text}"[:120]

  def _navi_debug_from_event(self, obj: Any, event_type: str, event_time_ms: int) -> Dict[str, Any]:
    title = f"NAVI {event_type}"
    severity = "normal"
    lines: List[str] = []
    speed_limit_kph: Optional[int] = None
    traffic_light: Optional[Dict[str, Any]] = None

    if isinstance(obj, dict) and event_type == "rgdata" and isinstance(obj.get("rgdata"), dict):
      rgdata = self._normalize_rgdata(obj["rgdata"])
      sdi_type = rgdata.get("nSdiType")
      sdi_plus_type = rgdata.get("nSdiPlusType")
      if sdi_type in (0, 1, 2, 3, 4, 7, 8, 75, 76):
        severity = "warning"
      if sdi_type == 22 or sdi_plus_type == 22:
        severity = "caution"

      road_name = rgdata.get("szPosRoadName") or rgdata.get("szNearDirName") or ""
      tbt_text = rgdata.get("szTBTMainText") or rgdata.get("szNearDirName") or ""
      speed_limit_kph = self._safe_int_or_none(rgdata.get("nRoadLimitSpeed"), minimum=1, maximum=300)
      title = "NAVI rgdata"
      lines.extend((
        self._navi_debug_line("Road", road_name),
        self._navi_debug_line("Speed", f"{rgdata.get('nPosSpeed', '--')} / limit {rgdata.get('nRoadLimitSpeed', '--')} km/h"),
        self._navi_debug_line("TBT", f"{tbt_text}  {rgdata.get('nTBTDist', '--')}m type {rgdata.get('nTBTTurnType', '--')}"),
        self._navi_debug_line("SDI", f"{self._sdi_label(sdi_type)}  {rgdata.get('nSdiDist', '--')}m limit {rgdata.get('nSdiSpeedLimit', '--')}"),
      ))
      if sdi_plus_type not in (None, 0, -1):
        lines.append(self._navi_debug_line("SDI+", f"{self._sdi_label(sdi_plus_type)}  {rgdata.get('nSdiPlusDist', '--')}m"))
      if rgdata.get("nLaneCount") is not None or rgdata.get("currentLane") is not None:
        lines.append(self._navi_debug_line("Lane", f"{rgdata.get('currentLane', '--')}/{rgdata.get('nLaneCount', '--')} rec {rgdata.get('recommendedLaneNumbers', '--')}"))

    elif isinstance(obj, dict) and event_type in ("vrtx", "route"):
      points = self._extract_route_points(obj.get(event_type))
      title = "NAVI route"
      if points:
        lines.extend((
          self._navi_debug_line("Route points", len(points)),
          self._navi_debug_line("First", f"{points[0][1]:.6f}, {points[0][0]:.6f}"),
          self._navi_debug_line("Last", f"{points[-1][1]:.6f}, {points[-1][0]:.6f}"),
        ))
      else:
        lines.append("Route points: 0")

    elif isinstance(obj, dict) and event_type == "sinf" and isinstance(obj.get("sinf"), dict):
      sinf = obj["sinf"]
      title = "Traffic light"
      traffic_light = self._traffic_light_debug_from_sinf(sinf)
      if sinf.get("redLightOn"):
        severity = "stop"
      elif sinf.get("leftLightOn") or sinf.get("greenLightOn"):
        severity = "go"
      lines.extend((
        self._navi_debug_line("Distance", f"{sinf.get('distance', '--')}m"),
        self._navi_debug_line("Red", f"{sinf.get('redLightOn')} {sinf.get('redLightRemainTime', '--')}s"),
        self._navi_debug_line("Green", f"{sinf.get('greenLightOn')} {sinf.get('greenLightRemainTime', '--')}s"),
        self._navi_debug_line("Left", f"{sinf.get('leftLightOn')} {sinf.get('leftLightRemainTime', '--')}s"),
      ))

    elif isinstance(obj, dict) and event_type == "ssinf" and isinstance(obj.get("ssinf"), dict):
      ssinf = obj["ssinf"]
      title = "Traffic light detail"
      traffic_light = self._traffic_light_debug_from_ssinf(ssinf)
      red_active = any(str(ssinf.get(key, "")).upper() == "RED_LIGHT_ON" for key in ("straight", "left", "right", "uturn"))
      green_active = any(str(ssinf.get(key, "")).upper() == "GREEN_LIGHT_ON" for key in ("straight", "left", "right", "uturn"))
      severity = "stop" if red_active else "go" if green_active else "normal"
      lines.extend((
        self._navi_debug_line("Distance", f"{ssinf.get('distance', '--')}m"),
        self._navi_debug_line("Straight", f"{ssinf.get('straight', '--')} {ssinf.get('straight_remain_time', '--')}s"),
        self._navi_debug_line("Left", f"{ssinf.get('left', '--')} {ssinf.get('left_remain_time', '--')}s"),
        self._navi_debug_line("Right", f"{ssinf.get('right', '--')} {ssinf.get('right_remain_time', '--')}s"),
      ))

    elif isinstance(obj, dict) and event_type == "complexCrossroad" and isinstance(obj.get("complexCrossroad"), dict):
      crossroad = obj["complexCrossroad"]
      title = "Complex crossroad"
      severity = "caution" if crossroad.get("show") else "normal"
      lines.extend((
        self._navi_debug_line("Show", crossroad.get("show")),
        self._navi_debug_line("Image", f"{crossroad.get('imageWidth', '--')}x{crossroad.get('imageHeight', '--')} {crossroad.get('imageMime', '')}"),
        self._navi_debug_line("Progress", f"{crossroad.get('totalMeters', '--')}m ratio {crossroad.get('remainRatio', '--')}"),
        self._navi_debug_line("URL", crossroad.get("imageUrl", "")),
      ))

    else:
      keys = list(obj.keys())[:10] if isinstance(obj, dict) else []
      lines.append(self._navi_debug_line("Keys", ", ".join(keys)))

    return {
      "receivedMono": time.monotonic(),
      "eventTimeMs": event_time_ms,
      "type": event_type,
      "title": title,
      "severity": severity,
      "lines": [line for line in lines if line],
      "speedLimitKph": speed_limit_kph,
      "trafficLight": traffic_light,
    }

  def _write_navi_debug_param(self, obj: Any, event_type: str, event_time_ms: int):
    try:
      debug = self._navi_debug_from_event(obj, event_type, event_time_ms)
      self.params_memory.put_nonblocking(NAVI_DEBUG_PARAM, json.dumps(debug, ensure_ascii=False))
    except Exception as e:
      print(f"navi debug param error: {e}")

  def _store_navi_event(self, obj: Any, event_type: str, event_time_ms: int):
    event = {
      "receivedAt": datetime.now().astimezone().isoformat(timespec="milliseconds"),
      "eventTimeMs": event_time_ms,
      "type": event_type,
      "summary": self._summarize_navi_event(event_type, obj),
    }
    with self._navi_event_lock:
      self._last_navi_event = event
      self._last_navi_event_by_type[event_type] = event

  def _normalize_rgdata(self, rgdata: Any):
    if not isinstance(rgdata, dict):
      return rgdata

    merged = dict(rgdata)
    for group_key in ("guidance", "sdi", "lane"):
      group = rgdata.get(group_key)
      if isinstance(group, dict):
        for key, value in group.items():
          merged.setdefault(key, value)
    return merged


  def _is_stale_rgdata(self, timestamp_ms: int):
    if timestamp_ms <= 0:
      return False, 0

    with self._rgdata_ts_lock:
      last_ts = self._last_rgdata_timestamp_ms
      if timestamp_ms <= last_ts:
        return True, last_ts

      self._last_rgdata_timestamp_ms = timestamp_ms
      return False, last_ts

  def _dispatch_obj(self, obj: Any):
    if obj is None:
      return

    # obj가 str이면 여기서 JSON 파싱
    if isinstance(obj, str):
      s = obj.strip()
      if not s:
        return
      try:
        obj = json.loads(s)
      except Exception:
        # JSON 아니면 unknown 처리
        return self.handle_unknown(s[:200])

    if not isinstance(obj, dict):
      return self.handle_unknown(obj)

    event_type = self._detect_navi_event_type(obj)
    event_time_ms = self._get_timestamp_ms(obj)
    try:
      self._store_navi_event(obj, event_type, event_time_ms)
    except Exception as e:
      print(f"navi event store error: {e}")

    handled = False

    if "complexCrossroad" in obj:
      self._safe_dispatch_handler("complexCrossroad", self.handle_complex_crossroad, obj["complexCrossroad"])
      handled = True

    if "rgdata" in obj:
      stale, last_ts = self._is_stale_rgdata(event_time_ms)
      if stale:
        print(f"[STALE DROP] rgdata ts={event_time_ms} <= last={last_ts}")
      else:
        self._safe_dispatch_handler("rgdata", self.handle_carrot_state, self._normalize_rgdata(obj["rgdata"]))
      handled = True

    if "vrtx" in obj:
      self._safe_dispatch_handler("vrtx", self.handle_route, obj["vrtx"])
      handled = True

    if "ssinf" in obj:
      print(f"[NAVI ssinf RX] {json.dumps(obj['ssinf'], ensure_ascii=False)}", flush=True)
      self._safe_dispatch_handler("ssinf", self.handle_traffic_light_detail, obj["ssinf"])
      handled = True

    if "sinf" in obj:
      print(f"[NAVI sinf RX] {json.dumps(obj['sinf'], ensure_ascii=False)}", flush=True)
      self._safe_dispatch_handler("sinf", self.handle_traffic_light, obj["sinf"])
      handled = True

    if "route" in obj:
      self._safe_dispatch_handler("route", self.handle_route, obj["route"])
      handled = True

    if handled:
      self._write_navi_debug_param(obj, event_type, event_time_ms)

    if not handled:
      self.handle_unknown({"type": event_type, "keys": list(obj.keys())[:10]})

  def _safe_dispatch_handler(self, label: str, handler: Any, *args: Any):
    try:
      return handler(*args)
    except Exception as e:
      print(f"navi {label} handler error: {e}")
      traceback.print_exc()
      queue_carrot_exception_tmux_send(f"navi {label} handler")
      return None

  def carrot_navi_http_thread(self):
    while True:
      try:
        asyncio.run(self.carrot_navi_http_server(self.carrot_navi_http_port))
      except Exception as e:
        print(f"navi http server error: {e}")
        traceback.print_exc()
        queue_carrot_exception_tmux_send("navi http server")
        time.sleep(2)

  def carrot_navi_tcp_server(self, port: int = 7712):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(("0.0.0.0", port))
    server.listen(5)
    print("TCP server listening", port)

    while True:
      conn, addr = server.accept()
      self.remote_addr = addr
      print("Connected:", addr)
      conn.setsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE, 1)
      try:
        f = conn.makefile("r", encoding="utf-8", errors="ignore")
        while True:
          try:
            line = f.readline()
          except socket.timeout:
            print("TCP timeout: closing connection", addr)
            break

          if not line:
            break

          s = line.strip()
          if not s:
            continue

          try:
            obj = json.loads(s)
          except Exception:
            obj = s

          try:
            self._dispatch_obj(obj)
          except Exception as e:
            print("dispatch error:", e, "raw:", repr(s[:200]))

      except Exception as e:
        print("TCP error:", e)

      finally:
        try:
          conn.close()
        except Exception:
          pass
        self.remote_addr = None

  async def carrot_http_post(self, request: web.Request):
    tmap_version = request.match_info.get("tmap_version", "")

    try:
      peer = request.transport.get_extra_info("peername")
    except Exception:
      peer = None

    #print(f"[HTTP] request from={peer} version={tmap_version}")

    try:
      raw_body = (await request.text()).strip()
      if not raw_body:
        raise ValueError("empty body")
      obj = json.loads(raw_body)
      #if isinstance(obj, dict):
      #  print(f"[HTTP] json keys={list(obj.keys())[:10]}")
      #else:
      #  print(f"[HTTP] json type={type(obj).__name__}")
    except Exception as e:
      print(f"[HTTP] json parse error: {e}")
      return web.json_response({
        "ok": False,
        "error": f"invalid json: {e}"
      }, status=400)

    if isinstance(obj, dict):
      obj["_tmap_version"] = tmap_version
    if isinstance(peer, tuple) and len(peer) >= 1 and peer[0]:
      self.remote_addr = (peer[0], self.broadcast_port)

    try:
      self._dispatch_obj(obj)
      #print(f"[HTTP] dispatch ok version={tmap_version}")
      #print(obj)
      return web.json_response({
        "ok": True,
        "tmap_version": tmap_version
      })
    except Exception as e:
      print(f"[HTTP] dispatch error: {e}")
      traceback.print_exc()
      queue_carrot_exception_tmux_send("navi http dispatch")
      return web.json_response({
        "ok": False,
        "error": str(e),
        "tmap_version": tmap_version
      }, status=500)

  async def carrot_http_health(self, request: web.Request):
    with self._navi_event_lock:
      last_event = self._last_navi_event
      by_type = dict(self._last_navi_event_by_type)

    last_summary = None
    if last_event is not None:
      last_summary = {
        "receivedAt": last_event["receivedAt"],
        "eventTimeMs": last_event["eventTimeMs"],
        "summary": last_event.get("summary", {}),
      }

    return web.json_response({
      "ok": True,
      "service": "carrot_navi_http",
      "lastEvent": last_summary,
      "receivedTypes": sorted(by_type.keys()),
    })

  async def carrot_navi_http_server(self, port: int = NAVI_HTTP_PORT):
    app = web.Application(client_max_size=NAVI_HTTP_MAX_BODY_SIZE)

    app.router.add_post("/api/navi/{tmap_version}", self.carrot_http_post)
    app.router.add_get("/health", self.carrot_http_health)

    runner = web.AppRunner(app, access_log=None)
    await runner.setup()

    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()

    print("HTTP server listening", port)

    while True:
      await asyncio.sleep(3600)

def main():
  try:
    set_core_affinity([0, 1, 2, 3])
  except Exception:
    print("[carrot_man] failed to set core affinity")

  print("CarrotManager Started")
  #print("Carrot GitBranch = {}, {}".format(Params().get("GitBranch"), Params().get("GitCommitDate")))
  carrot_man = CarrotMan()

  print(f"CarrotMan {carrot_man}")
  threading.Thread(target=carrot_man.kisa_app_thread, daemon=True).start()
  threading.Thread(target=carrot_man.carrot_navi_thread, daemon=True).start()
  threading.Thread(target=carrot_man.carrot_navi_http_thread, daemon=True).start()

  while True:
    try:
      carrot_man.carrot_man_thread()
    except Exception as e:
      print(f"carrot_man error...: {e}")
      traceback.print_exc()
      queue_carrot_exception_tmux_send("carrot_man_thread")
      time.sleep(10)


if __name__ == "__main__":
  main()
