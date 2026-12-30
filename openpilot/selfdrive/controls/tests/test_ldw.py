from types import SimpleNamespace

from openpilot.cereal import log
from openpilot.common.realtime import DT_MDL
from openpilot.selfdrive.controls.lib.ldw import LaneDepartureWarning


def test_blinker_cooldown_is_five_seconds_of_model_frames():
  ldw = LaneDepartureWarning()
  desire = [0.0] * 8
  desire[log.Desire.laneChangeLeft] = 1.0
  model = SimpleNamespace(
    meta=SimpleNamespace(desirePrediction=desire),
    laneLineProbs=[0.0, 1.0, 1.0, 0.0],
    laneLines=[SimpleNamespace(y=[y]) for y in (-5.0, -0.5, 1.8, 5.0)],
  )
  car = SimpleNamespace(leftBlinker=True, rightBlinker=False, vEgo=20.0)
  control = SimpleNamespace(latActive=False)
  ldw.update(0, model, car, control)
  car.leftBlinker = False
  ldw.update(round(5.0 / DT_MDL) - 1, model, car, control)
  assert not ldw.warning
  ldw.update(round(5.0 / DT_MDL), model, car, control)
  assert ldw.left
