import pytest

from openpilot.selfdrive.carrot.carrot_serv import ROUTE_TURN_SPEED_BASE_SCALE, map_turn_speed_factor


def test_default_setting_uses_120_percent_route_speed():
  assert ROUTE_TURN_SPEED_BASE_SCALE == pytest.approx(1.2)
  assert map_turn_speed_factor(100) == pytest.approx(1.2)


@pytest.mark.parametrize(("setting", "expected"), ((50, .6), (80, .96), (100, 1.2), (145, 1.74), (300, 3.6)))
def test_setting_scales_from_the_120_percent_base(setting, expected):
  assert map_turn_speed_factor(setting) == pytest.approx(expected)
