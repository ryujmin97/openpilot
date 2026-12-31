"""Record what happens when leadOne moves from vision (blue) to radar (red).

Record only: nothing here feeds back into radarState or control. One
"lead_handoff" event per handoff goes to logMessage (rlog, not qlog).
"""

from __future__ import annotations

from collections import deque
from typing import Any

from openpilot.common.swaglog import cloudlog

MIN_VEGO_MPS = 30.0 / 3.6
BEFORE_S = 2.0
AFTER_S = 3.0
JERK_WINDOW_S = 0.5
MAX_GAP_S = 0.5


class LeadHandoffLogger:
  def __init__(self) -> None:
    self._reset()

  def _reset(self) -> None:
    self._time_s: float | None = None
    self._accel: deque[tuple[float, float]] = deque()
    self._vision: dict[str, float] | None = None
    self._vision_since_s = 0.0
    self._was_radar = False
    self._event: dict[str, Any] | None = None
    self._event_start_s = 0.0

  def update(self, time_s: float, car_state: Any, lead: dict[str, Any] | None,
             v_std: float, bias: float) -> None:
    if self._time_s is not None and not 0.0 <= time_s - self._time_s <= MAX_GAP_S:
      self._reset()
    self._time_s = time_s
    v_ego = float(car_state.vEgo)
    a_ego = float(car_state.aEgo)
    self._accel.append((time_s, a_ego))
    while time_s - self._accel[0][0] > BEFORE_S:
      self._accel.popleft()
    past = [a for t, a in self._accel if time_s - t >= JERK_WINDOW_S - 1e-3]
    jerk = (a_ego - past[-1]) / JERK_WINDOW_S if past else 0.0

    present = bool(lead) and bool(lead.get("status"))
    radar = present and bool(lead.get("radar"))
    vision = self._vision
    if vision is not None and time_s - vision["t"] > MAX_GAP_S:
      vision = self._vision = None

    if present and not radar:
      if vision is None:
        self._vision_since_s = time_s
      self._vision = {
        "t": time_s,
        "dRel": float(lead["dRel"]),
        "vLead": float(lead["vLead"]),
        "prob": float(lead.get("modelProb", 0.0)),
        "vStd": float(v_std),
        "bias": float(bias),
        "biasMax": max(float(bias), vision["biasMax"] if vision else 0.0),
      }
    elif radar and not self._was_radar and self._event is None and v_ego >= MIN_VEGO_MPS:
      self._event_start_s = time_s
      self._event = {
        "visionSeconds": round(vision["t"] - self._vision_since_s, 2) if vision else 0.0,
        "vEgo": round(v_ego, 2),
        "radarDRel": round(float(lead["dRel"]), 1),
        "radarVLead": round(float(lead["vLead"]), 2),
        "aEgoMinBefore": round(min(a for _, a in self._accel), 2),
        "aEgoAtHandoff": round(a_ego, 2),
        "aEgoMinAfter": a_ego,
        "jerkMinAfter": jerk,
        "brake": False,
        "gas": False,
      }
      if vision:
        for key, name in (("dRel", "visionDRel"), ("vLead", "visionVLead"), ("prob", "visionProb"),
                          ("vStd", "visionVStd"), ("bias", "bias"), ("biasMax", "biasMax")):
          self._event[name] = round(vision[key], 2)
    self._was_radar = radar

    event = self._event
    if event is None:
      return
    event["aEgoMinAfter"] = min(event["aEgoMinAfter"], a_ego)
    event["jerkMinAfter"] = min(event["jerkMinAfter"], jerk)
    event["brake"] = event["brake"] or bool(car_state.brakePressed)
    event["gas"] = event["gas"] or bool(car_state.gasPressed)
    if time_s - self._event_start_s >= AFTER_S:
      event["aEgoMinAfter"] = round(event["aEgoMinAfter"], 2)
      event["jerkMinAfter"] = round(event["jerkMinAfter"], 2)
      cloudlog.event("lead_handoff", **event)
      self._event = None
