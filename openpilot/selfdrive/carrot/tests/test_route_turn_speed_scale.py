import pytest

from openpilot.selfdrive.carrot.carrot_serv import ROUTE_TURN_SPEED_BASE_SCALE, map_turn_speed_factor


def test_default_setting_uses_145_percent_route_speed():
  assert ROUTE_TURN_SPEED_BASE_SCALE == pytest.approx(1.45)
  assert map_turn_speed_factor(100) == pytest.approx(1.45)


@pytest.mark.parametrize(("setting", "expected"), ((50, .725), (80, 1.16), (100, 1.45), (145, 2.1025), (300, 4.35)))
def test_setting_scales_from_the_145_percent_base(setting, expected):
  assert map_turn_speed_factor(setting) == pytest.approx(expected)
