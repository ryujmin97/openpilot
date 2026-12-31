"""SCC-only highway: a closing vision-only lead is published slower."""
from types import SimpleNamespace

import pytest

from openpilot.selfdrive.carrot.radar_motion import controller as C


def make_lead(v_rel=-2.5, d_rel=80.0, v_ego=31.0):
  return {"dRel": d_rel, "vRel": v_rel, "vLead": v_ego + v_rel, "vLeadK": v_ego + v_rel}


def run(frames=40, mode=0, v_ego=31.0, prob=0.95, v_std=2.0, **lead_kwargs):
  ctl = C.DPathRadarController(enable_radar_tracks=mode)
  vision = SimpleNamespace(probability=prob, v_std=v_std)
  lead = None
  for i in range(frames):
    lead = make_lead(v_ego=v_ego, **lead_kwargs)
    ctl._apply_vision_closing_bias(lead, vision, v_ego, i * 0.05)
  return ctl, lead


def test_closing_lead_is_published_slower():
  _, lead = run()
  assert lead["vRel"] == pytest.approx(-6.5, abs=0.05)
  assert lead["vLead"] == pytest.approx(24.5, abs=0.05)
  assert lead["vLeadK"] == lead["vLead"]


def test_correction_ramps_in_and_is_capped():
  _, first = run(frames=1)
  assert -3.1 < first["vRel"] < -2.5
  _, capped = run(v_std=10.0)
  assert capped["vRel"] == pytest.approx(-2.5 - C.VISION_CLOSING_BIAS_MAX_MPS, abs=0.05)


@pytest.mark.parametrize("kwargs", [
  {"v_rel": 0.0}, {"v_rel": 1.0}, {"v_ego": 15.0}, {"prob": 0.5}, {"d_rel": 130.0}, {"mode": 1},
])
def test_no_correction_outside_scope(kwargs):
  _, lead = run(**kwargs)
  assert lead["vRel"] == kwargs.get("v_rel", -2.5)


@pytest.mark.parametrize("kph, factor", [(60.0, 0.0), (65.0, 0.25), (70.0, 0.5), (80.0, 1.0), (110.0, 1.0)])
def test_correction_fades_in_between_60_and_80_kph(kph, factor):
  _, lead = run(v_ego=kph / 3.6)
  assert lead["vRel"] == pytest.approx(-2.5 - 4.0 * factor, abs=0.05)


def lane_change_model(state):
  return SimpleNamespace(meta=SimpleNamespace(laneChangeState=state))


@pytest.mark.parametrize("state", ["laneChangeStarting", "laneChangeFinishing"])
def test_no_correction_while_changing_lanes(state):
  ctl, _ = run()
  ctl._note_lane_change(lane_change_model(state), 2.0)
  lead = make_lead()
  ctl._apply_vision_closing_bias(lead, SimpleNamespace(probability=0.95, v_std=2.0), 31.0, 2.0)
  assert lead["vRel"] == -2.5
  assert ctl._vision_closing_bias_mps == 0.0


def test_correction_returns_after_lane_change_hold():
  ctl = C.DPathRadarController(enable_radar_tracks=0)
  ctl._note_lane_change(lane_change_model("laneChangeFinishing"), 0.0)
  vision = SimpleNamespace(probability=0.95, v_std=2.0)
  hold_frames = round(C.VISION_CLOSING_BIAS_LANE_CHANGE_HOLD_S / 0.05)
  for i in range(hold_frames + 80):
    lead = make_lead()
    ctl._apply_vision_closing_bias(lead, vision, 31.0, i * 0.05)
    if i < hold_frames:
      assert lead["vRel"] == -2.5
  assert lead["vRel"] == pytest.approx(-6.5, abs=0.05)


@pytest.mark.parametrize("state", ["off", "preLaneChange"])
def test_correction_stays_without_lane_change(state):
  ctl = C.DPathRadarController(enable_radar_tracks=0)
  ctl._note_lane_change(lane_change_model(state), 0.0)
  lead = make_lead()
  ctl._apply_vision_closing_bias(lead, SimpleNamespace(probability=0.95, v_std=2.0), 31.0, 0.0)
  assert lead["vRel"] < -2.5


def test_reset_clears_correction():
  ctl, _ = run()
  ctl._reset_vision_closing_bias()
  assert ctl._vision_closing_bias_mps == 0.0
