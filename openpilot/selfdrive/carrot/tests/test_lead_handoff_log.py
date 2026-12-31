"""Vision to radar handoff is recorded once, without touching the lead."""
from types import SimpleNamespace

from openpilot.selfdrive.carrot.radar_motion import lead_handoff_log as H


def lead(radar, d_rel=70.0, v_lead=25.0):
  return {"status": True, "radar": radar, "dRel": d_rel, "vLead": v_lead, "modelProb": 0.9}


def run(monkeypatch, leads, v_ego=28.0, accel=lambda i: 0.0):
  events = []
  monkeypatch.setattr(H.cloudlog, "event", lambda name, **kw: events.append((name, kw)))
  logger = H.LeadHandoffLogger()
  for i, item in enumerate(leads):
    car_state = SimpleNamespace(vEgo=v_ego, aEgo=accel(i), brakePressed=False, gasPressed=False)
    before = dict(item) if item else item
    logger.update(i * 0.05, car_state, item, 2.0, 1.0)
    assert item == before
  return events


def test_one_event_per_handoff(monkeypatch):
  leads = [lead(False, 80.0, 27.0)] * 40 + [lead(True)] * 80
  events = run(monkeypatch, leads, accel=lambda i: -2.0 if i >= 50 else 0.0)
  assert len(events) == 1
  name, data = events[0]
  assert name == "lead_handoff"
  assert data["visionSeconds"] == 1.95
  assert (data["visionDRel"], data["radarDRel"]) == (80.0, 70.0)
  assert (data["aEgoAtHandoff"], data["aEgoMinAfter"], data["jerkMinAfter"]) == (0.0, -2.0, -4.0)


def test_radar_without_prior_vision(monkeypatch):
  events = run(monkeypatch, [None] * 10 + [lead(True)] * 80)
  assert events[0][1]["visionSeconds"] == 0.0
  assert "visionDRel" not in events[0][1]


def test_low_speed_is_ignored(monkeypatch):
  assert run(monkeypatch, [lead(False)] * 10 + [lead(True)] * 80, v_ego=5.0) == []
