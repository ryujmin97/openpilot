from types import SimpleNamespace

from openpilot.cereal import log
from openpilot.selfdrive.controls.lib.desire_helper import DesireHelper


def make_car_state(left_blinker=False):
  return SimpleNamespace(
    leftBlinker=left_blinker,
    rightBlinker=False,
    vEgo=20.0,
    aEgo=0.0,
    trailerConnected=False,
    steeringTorque=0.0,
    steeringPressed=False,
  )


class TestDesireHelperDriverIntent:
  def setup_method(self):
    self.helper = DesireHelper()
    self.helper._update_params_periodic = lambda: None
    self.helper._process_sides = lambda car, model, radar: None
    self.helper._check_desire_state = lambda model, car, maneuver: None
    self.helper.laneChangeNeedTorque = 0
    self.helper.laneChangeBsd = 0
    self.helper.laneLineCheck = 0

    side = self.helper.left
    side.lane_available = True
    side.edge_available = False
    side.dist_to_edge_far = 2.0
    side.lane_change_available_geom = True
    side.lane_change_available = True
    side.side_object_detected = False
    side.bsd_hold_counter = 0
    side.lane_line_info_mod = 0
    side.lane_line_info_edge_detect = False
    side.lane_change_available_released = False
    side.lane_available_trigger = False
    side.lane_appeared = False
    side.lane_exist_count.counter = 10

    self.carrot_man = SimpleNamespace(
      atcType="fork left",
      carrotCmdIndex=0,
      carrotCmd="",
      carrotArg="",
    )

  def update(self, left_blinker=False, lateral_active=True):
    self.helper.update(
      make_car_state(left_blinker),
      SimpleNamespace(),
      lateral_active,
      0.1,
      self.carrot_man,
      SimpleNamespace(),
    )

  def test_driver_blinker_rearms_lane_change_while_atc_desire_is_already_active(self):
    # The first ATC frame is intentionally ignored when its type changes.
    self.update()

    # ATC keeps the combined desire high while lateral control leaves the FSM off.
    self.update(lateral_active=False)
    assert self.helper.prev_desire_enabled
    assert self.helper.lane_change_state == log.LaneChangeState.off

    # A new physical blinker request must be treated as fresh driver intent even
    # though the combined ATC/driver desire has no rising edge.
    self.update(left_blinker=True)
    assert self.helper.lane_change_state == log.LaneChangeState.preLaneChange

    self.update(left_blinker=True)
    assert self.helper.lane_change_state == log.LaneChangeState.laneChangeStarting

  def test_atc_desire_alone_does_not_rearm_lane_change(self):
    self.update()
    self.update(lateral_active=False)

    self.update()

    assert self.helper.lane_change_state == log.LaneChangeState.off


class TestDesireHelperHeldWheel:
  def setup_method(self):
    TestDesireHelperDriverIntent.setup_method(self)
    self.helper.laneChangeNeedTorque = 1
    self.carrot_man.atcType = ""

  def update_wheel(self, pressed, lateral_active=True):
    # the blinker goes on after engaging, so it is a fresh lane change request
    car = make_car_state(left_blinker=lateral_active)
    car.steeringPressed = pressed
    car.steeringTorque = 1.0 if pressed else 0.0
    self.helper.update(car, SimpleNamespace(), lateral_active, 0.1, self.carrot_man, SimpleNamespace())

  def test_wheel_held_through_engage_does_not_confirm_lane_change(self):
    self.update_wheel(True, lateral_active=False)
    for _ in range(3):
      self.update_wheel(True)
    assert self.helper.lane_change_state == log.LaneChangeState.preLaneChange

  def test_new_press_after_release_confirms_lane_change(self):
    self.update_wheel(True, lateral_active=False)
    self.update_wheel(True)
    self.update_wheel(False)
    self.update_wheel(True)
    assert self.helper.lane_change_state == log.LaneChangeState.laneChangeStarting


class TestDesireHelperTurnDone:
  def setup_method(self):
    self.helper = DesireHelper()
    self.helper._update_params_periodic = lambda: None
    self.helper._process_sides = lambda car, model, radar: None
    self.helper._check_desire_state = lambda model, car, maneuver: None
    self.helper.laneChangeNeedTorque = 0

    for side in (self.helper.left, self.helper.right):
      side.lane_available = False
      side.edge_available = True
      side.dist_to_edge_far = 6.0
      side.lane_exist_count.counter = -10

    self.carrot_man = SimpleNamespace(atcType="none", carrotCmdIndex=0, carrotCmd="", carrotArg="")

  def update(self, angle, v_ego=7.0, blinker="left", lateral_active=True):
    car = make_car_state()
    car.leftBlinker = blinker == "left"
    car.rightBlinker = blinker == "right"
    car.vEgo = v_ego
    car.steeringAngleDeg = angle
    return self.helper.update(car, SimpleNamespace(), lateral_active, 0.0, self.carrot_man, SimpleNamespace())

  def test_turn_is_not_reissued_after_lateral_suspend(self):
    assert self.update(0.0) == log.Desire.turnLeft
    assert self.update(84.0, lateral_active=False) == log.Desire.none
    assert self.update(13.0, lateral_active=False) == log.Desire.none
    assert self.update(13.0) == log.Desire.none
    assert self.update(5.0) == log.Desire.none

  def test_right_turn_is_not_reissued(self):
    assert self.update(0.0, blinker="right") == log.Desire.turnRight
    assert self.update(-84.0, blinker="right", lateral_active=False) == log.Desire.none
    assert self.update(-10.0, blinker="right") == log.Desire.none

  def test_blinker_off_rearms_turn(self):
    self.update(0.0)
    self.update(84.0)
    self.update(5.0)
    assert self.update(0.0, blinker="none") == log.Desire.none
    assert self.update(0.0) == log.Desire.turnLeft

  def test_suspend_before_turning_keeps_turn(self):
    # 교차로에서 정차(latActive False) 후 출발: 아직 돌지 않았으므로 회전 신호를 유지한다.
    assert self.update(0.0) == log.Desire.turnLeft
    assert self.update(0.0, v_ego=0.0, lateral_active=False) == log.Desire.none
    assert self.update(0.0) == log.Desire.turnLeft

  def test_turning_in_progress_keeps_turn(self):
    self.update(0.0)
    assert self.update(60.0) == log.Desire.turnLeft
    assert self.update(30.0) == log.Desire.turnLeft


class TestDesireHelperAtcCancel:
  def setup_method(self):
    self.base = TestDesireHelperDriverIntent()
    self.base.setup_method()
    self.helper = self.base.helper
    self.carrot_man = self.base.carrot_man
    self.update = self.base.update

  def start_atc_right_change(self):
    self.helper.laneChangeDelay = 0
    side = self.helper.right
    for name, value in vars(self.helper.left).items():
      if name != "name":
        setattr(side, name, value)
    side.lane_line_info_edge_detect = True
    self.carrot_man.atcType = "fork right"
    for _ in range(3):
      self.update()
    assert self.helper.lane_change_state == log.LaneChangeState.laneChangeStarting
    assert self.helper.atc_lane_change

  def update_torque(self, torque):
    car = make_car_state()
    car.steeringPressed = True
    car.steeringTorque = torque
    self.helper.update(car, SimpleNamespace(), True, 0.1, self.carrot_man, SimpleNamespace())

  def test_canceled_cue_stops_executing_atc_change(self):
    self.start_atc_right_change()
    self.carrot_man.atcType = "fork right canceled"
    self.update()
    self.update()
    assert self.helper.lane_change_state == log.LaneChangeState.off
    assert self.helper.lane_change_direction == log.LaneChangeDirection.none
    assert not self.helper.atc_lane_change

  def test_countersteer_stops_atc_change_after_cue_disappears(self):
    self.start_atc_right_change()
    self.carrot_man.atcType = ""
    self.update_torque(1.0)
    assert self.helper.lane_change_state == log.LaneChangeState.off

  def test_countersteer_does_not_rearm_while_cue_is_still_live(self):
    self.start_atc_right_change()
    self.update_torque(1.0)
    for _ in range(3):
      self.update()
      assert self.helper.lane_change_state == log.LaneChangeState.off

  def test_same_direction_torque_keeps_atc_change(self):
    self.start_atc_right_change()
    self.carrot_man.atcType = ""
    self.update_torque(-1.0)
    assert self.helper.lane_change_state == log.LaneChangeState.laneChangeStarting

  def test_driver_change_ignores_atc_cancel_cue(self):
    self.helper.laneChangeDelay = 0
    self.carrot_man.atcType = ""
    for _ in range(3):
      self.update(left_blinker=True)
    assert self.helper.lane_change_state == log.LaneChangeState.laneChangeStarting
    assert not self.helper.atc_lane_change
    self.carrot_man.atcType = "fork left canceled"
    self.update(left_blinker=True)
    assert self.helper.lane_change_state == log.LaneChangeState.laneChangeStarting
