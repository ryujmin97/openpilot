# Toolkit CHANGELOG

## 2027-01-01 (382차)
- `steer_lag/extract.py`, `steer_lag/analyze.py` 신규: 조향 지연·추종 지표(README 참고).

## 2026-12-29 (371차)
- `closed_loop_real_mpc/` 신규: 실제 radar 컨트롤러·플래너·acados MPC 폐루프 재생.

## 2026-12-16 (339차)
- `desire_replay/replay_desire.py` 신규. route 00000541 세그먼트 11에서 수정 전 1,197/1,200, 수정 후 1,190/1,200(차단한 구간이 로그와 달라짐) 확인.

## 2026-10-23 (311차 후속)
- `lead_replay/start_replay.py` 신규(311cha 후속, route 000004bf 세그먼트 77 정지 후 앞차 따라 출발 재생용): `scene76_plan.py`의 `Plan`으로 열린 루프(로그 `aTargetBase`와 RMSE 0.009)와 폐루프(변형 런, `LeadAccelResponse` 레벨, 정차 간격 가정, 조합)를 돌린다. `scene76_plan.py` 수정: `Plan.lar`(기본 0)와 `Plan.ss` 추가(기본 동작은 그대로). 저장 전 `py_compile` 통과, `ol`/`gap`/`combo`/`lar`는 저장 레이아웃 사본에서 재실행해 값 확인(`cl` 제외). README에 311차 후속 추가.

## 2026-10-23 (311차)
- `lead_replay/scene76_plan.py`, `lead_replay/extract_plan_ext.py` 신규(311cha, route 000004bf 세그먼트 76 신호정지 2.7 m 재생용): `longitudinal_planner.py`의 MPC 호출부(계획 상태 `(v_desired_filter.x, a_desired)`, `get_accel_from_plan` 명령, `AChangeCostStarting` 150)를 따라 열린 루프(로그 `aTargetBase`와 RMSE 0.006)와 폐루프를 돌린다. `extract_plan_ext.py`는 `longitudinalPlan` 플래너 필드를 pkl로 뽑는다. 저장 전 `py_compile` 통과, `extract_plan_ext.py`는 실제 로그 1,300행으로 재현, `scene76_plan.py ol`은 폴더를 옮긴 사본에서 재현. README에 311차 추가.

## 2026-10-15 (293차)
- `rlog_summary/lane_win.py` 신규(293cha, route 000004a6 조향 토크 구간 대조용): 한 rlog.zst의 시간 구간에서 `modelV2`의 `laneChangeState`/방향, 차선 폭, 변경 가능 여부, `laneLines` 안쪽 두 줄의 첫 점 y/확률/중간값을 출력. `load.py`와 같은 폴더, 스키마는 `SCHEMA_DIR`

## 2026-10-15 (292차)
- `rlog_summary/lead_win.py`, `steer_win.py`, `gps_gap.py` 신규(292cha, route 000004a6 영상 대조용): 한 rlog.zst의 시간 구간만 읽어 leadOne, 조향/개입/활성/가속 명령/깜빡이, gpsLocation 공백을 출력. `load.py`와 같은 폴더, 스키마는 `SCHEMA_DIR`. 앞 대화 원본이 샌드박스 초기화로 사라져 README 사양대로 다시 썼다. `py_compile` 통과, 실제 로그 세그먼트 2, 7, 8, 9, 10으로 재실행. README에 292차 추가(영상 프레임 추출 ffmpeg 명령 포함).

## 2026-10-15 (291차)
- `rlog_summary/load.py`, `summary1.py`, `summary2.py`, `summary3.py` 신규(291cha, route 000004a6 요약 분석용): rlog.zst에서 오류/활성/속도/제어 품질/장치/panda/CAN/GPS/선행차를 세그먼트별 JSON으로 요약. 스키마 폴더는 `SCHEMA_DIR`, 세그먼트 폴더는 `SEGS_DIR` 환경변수. `summary3.py`는 `leadOne.status`(carrot-ryu)와 `present`(upstream) 모두 처리. README에 291차 항목 추가.

## 2026-10-14 (288차)
- `lead_dropout/track_dump.py`, `lead_dropout/geom_dump.py` 신규(288cha 다시 작성, 287cha에서 저장하지 못한 도구): `track_dump.py`는 liveTracks 점 전체와 비전 후보(leadsV3[0])를 프레임마다 덤프, `geom_dump.py`는 `full_replay2.py` 재생에 `VisionRadarMatcher._match_*` 반환 경로와 비전 dPath를 찍는 래퍼를 더한 사본(README 288차 추가 참고). route 000004a0(e1fa15a) 149.14초 분석에 썼고 해석은 WIP.md 288cha에 있다. 실제 로그로 돌려 출력과 `py_compile`을 확인했다. 다른 toolkit 파일은 변경 없음.

## 2026-10-14 (287차)
- `lead_dropout/full_replay2.py` 신규(287cha 다시 작성): e1fa15a 등 기록 커밋의 `DPathRadarController`를 `radard_dpath.DPathRadarD.update`와 같은 입력으로 rlog 세그먼트 전체에 재생하고 로그 leadOne과 대조하는 open-loop 도구. PROBFIX/FREEZE/YSHIFT 변형과 DUMP 프레임표를 지원한다(README 287차 추가 참고). route 000004a0에서 1,599프레임 100% 일치. `geom_dump.py`, `track_dump.py`는 저장하지 않았다. 다른 toolkit 파일은 변경 없음.

## 2026-10-14 (286차)
- `lead_dropout/` 신규(286cha 작성, 앞 구간 기록에서 복원): `dropouts2.py`(크루즈 중 앞차 끊김 구간 표), `frame.py`(pkl 프레임 덤프), `lane_check.py`(비전 후보의 차선 위치), `variants.py`(비전 앞차 중앙 차선 게이트 변형 재생, 재구현 게이트), `release_replay_dump.py`(`radar_gate/release_replay.py`에 DUMP/ROUTE_OFF 블록을 더한 사본)(README 286차 추가 참고). route 000004a0(e1fa15a)의 97.90~99.15초 분석에 썼고 해석은 WIP.md 286cha에 있다. 올린 로그로 5개 모두 실제로 돌려 앞 구간 수치와 같은 값을 얻었다. 다른 toolkit 파일은 변경 없음.

## 2026-10-13 (277차)
- `dead_scan/` 신규(277cha 새로 작성): `scan.py`(first-party 정의의 이름 기준 참조 스캔, 파일마다 ast 1회 파싱), `classify.py`(live/zero/test_only/dyn_only 분류와 연쇄 후보 고정점 계산)(README 277차 추가 참고). carrot-ryu c4f13a7에 실행해 직접 후보 19, 연쇄 11을 얻었고 해석은 WIP.md 277cha에 있다. 이름 기준 정적 분석이며 실차 검증과 무관하다. 다른 toolkit 파일은 변경 없음.

## 2026-10-13 (276차)
- `lead_replay/` 신규(276cha 작성, 전부 앞 구간 기록에서 복원): `extract_log.py`(rlog -> cs/cc/rs/lp/gt pkl), `ol_replay.py`(게이트만 끈 열린 루프 재생), `lead_fit.py`(앞차 감속 역산), `plant_fit.py`(자차 1차 플랜트 보정), `cl_replay.py`(로그 앞차 궤적 폐루프), `batch.py`(민감도 묶음), `vision_stats.py`(비전 단독 대 레이더 앞차 통계), `cruise_speed.py`(로그 설정속도 확인)(README 276차 추가 참고). 275cha 로그(route 0000049d, 기록 커밋 760905a)의 119초 급제동 분석에 썼고 수치는 WIP.md 276cha에 있다. 실제 로그로는 다시 돌리지 못했고 합성 로그로 끝까지 도는 것만 확인했다. 다른 toolkit 파일은 변경 없음.

## 2026-10-12 (269차)
- `cl_sim/` 신규(269cha 작성, 전부 복원본): `cl_sim.py`(실제 acados `LongitudinalMpc` 폐루프 하네스, HEAD 모듈 대 기준선 모듈), `scen.py`(앞차 속도 프로파일), `sweep.py`(고정 10시나리오 x TF 3종), `relief.py`(편안함 완화 경로 15케이스), `fuzz.py`/`fuzz_summary.py`(무작위 케이스와 집계), `fallback.py`(완화 해제 폴백 강제 발동), `prep_base.sh`(기준선 `long_mpc.py` 모듈 준비)(README 269차 추가 참고). carrot-ryu 760905a 대 110cff9로 실행해 sweep 30행, relief 15행, fallback 3행, fuzz 160케이스를 얻었다(269cha 샌드박스). 앞 세션에서 같은 스크립트로 얻은 값과 모두 일치했다. 다른 toolkit 파일은 변경 없음.

## 2026-10-07 (260차)
- `radar_gate/margin_scan.py` 신규(260cha 작성): 1326f21의 `_update_vision_central_gate`와 670f72c 규칙을 실제 코드로 rlog 여러 개에 재생해, 레이더 앞차가 없는 프레임 중 `cruiseState.enabled`인 프레임만 세그먼트별로 비전 후보 수, 670f72c/1326f21 present 수, 새 present 수, 차단 수와 최소 |dPath|를 집계한다(README 260차 추가 참고). route 478 세그먼트 1~10과 route 492 세그먼트 4로 실행해 478의 크루즈 작동 8,309프레임에서 새 present 0, 492-4에서 17을 얻었다(260cha 샌드박스).
- `jerk_sim/run_gap.py`, `jerk_sim/calib_gap.py` 신규(260cha 작성): `sim_jerk.py`에 앞차 끊김 유지(G) 시나리오를 더해 채움(A)과 J 5/8/12/20으로 비교하고(`run_gap.py`), 구동 지연별로 실제 속도와의 RMSE를 보는 보정 검사(`calib_gap.py`)를 한다. route 492 세그먼트 4로 실행했고 A는 256cha 수치를 재현했다(260cha 샌드박스). `sim_jerk.py`, `run_final.py`는 변경 없음.

## 2026-10-07 (259차)
- `radar_gate/release_replay.py` 신규(259cha 작성): carrot-ryu 1326f21의 `DPathRadarController._update_vision_central_gate`(비전 앞차 해제 대역 1.5 m + 3프레임 홀드)를 실제 코드 그대로 호출해 rlog의 비전 앞차 후보에 radarState 프레임마다 재생하고 670f72c 규칙(진입 1.0 m 단독)과 present/끊김/추가 프레임(dRel, prob, dPath, 비전 v, 자차 속도, 크루즈 상태)을 비교한다(README 259차 추가 참고). 670f72c로 기록된 실차 로그(route 00000492 세그먼트 4)로 실행해 레이더 앞차 없는 336프레임 670f72c 규칙 재생 일치 336/336, 앞차 끊김 10 -> 0, 추가 present 30프레임(크루즈 작동 중 17, 미작동 중 13)을 얻었다(259cha 샌드박스). `radar_gate/exact_gate.py`, `gate_replay.py`는 변경 없음.

## 2026-10-07 (258차)
- `radar_gate/exact_gate.py` 신규(258cha 작성): 비전 앞차 중앙 경로 게이트를 실제 `project_to_model_path`로 재생하고 끄는 문턱/홀드 완화안을 비교(README 258차 추가 참고). 670f72c 기록 실차 로그(route 00000492 세그먼트 4)로 실행해 레이더 앞차 없는 336프레임 재생 일치 336/336, 앞차 끊김 10회가 전부 |dPath| 1.0 m 게이트와 맞음을 얻었다(258cha 샌드박스). `radar_gate/gate_replay.py`는 변경 없음(dPath 근사 한계는 README에 추가). 다른 toolkit 파일은 변경 없음.

## 2026-10-07 (257차)
- `radar_gate/gate_replay.py` 신규(257cha 작성): `EnableRadarTracks` 0 대 -1의 비전 앞차 중앙 경로 게이트 차이를 rlog 프레임 단위로 재생(README 257차 추가 참고). 670f72c 기록 실차 로그(route 00000492 세그먼트 4)로 실행해 8.0~10.85초 앞차 끊김 로그 4회/모드 0 재생 5회/모드 -1 재생 0회를 얻었다(257cha 샌드박스). 다른 toolkit 파일은 변경 없음.

## 2026-10-07 (256차)
- `jerk_sim/sim_jerk.py` 신규(사용자가 256cha에 올린 파일, 수정 없음)와 `jerk_sim/run_final.py` 신규(256cha 작성): 정차 앞차 접근 장면의 `JerkCostEgo` 5/8/12/20 폐루프 비교(README 256차 추가 참고). 670f72c 기록 실차 로그(route 00000492 세그먼트 4)로 실행해 12행 표를 만들었다(256cha 샌드박스). 다른 toolkit 파일은 변경 없음.

## 2026-10-06 (255차)
- `gap_replay/ext2.py` 신규(사용자가 255cha에 올린 파일, README 255차 추가 참고): `gap_replay.py extract`보다 필드가 많은 병합 추출(accelCmd, aEgo, 레이더 yRel/modelProb, 계획 소스 등). 670f72c 기록 실차 로그(route 0000048e 세그먼트 144~161)로 실행해 pkl을 만들었다(255cha 샌드박스). 다른 toolkit 파일은 변경 없음.

## 2026-10-06 (252차)
- `gap_replay/gap_replay.py` 신규(README 252차 추가 참고): `extract`(rlog.zst -> longitudinalPlan 20Hz 병합 pkl, initData 파라미터 포함)와 `replay`(`longitudinal_gap_recovery.py`의 `LeadGapState`를 로그 입력으로 재생해 로그 desiredDistance와 충실도·거리비별 마진 비교, 구/신 커밋 사본 비교 지원). 670f72c 기록 실차 로그(route 0000048e 세그먼트 144~161)로 실행해 재생 수치를 재현했다(252cha 샌드박스). 다른 toolkit 파일은 변경 없음.

## 2026-09-29 (216차)
- pytest_ci_setup.sh: 5c단계(`msgq.visionipc.visionipc_pyx` 컴파일, msgq_repo/SConscript 소스 목록 기준, 5b와 같은 setuptools 방식)와 끝 자가검증 `import msgq.visionipc.visionipc_pyx` 추가(+26/-1, README 216차 추가 참고). `test_raylib_ui.py`가 ui 프로세스 조기 종료로 실패하던 것을 빌드 후 통과로 확인했고, selfdrive/ui/tests는 1 failed / 174 passed에서 175 passed / 86 skipped / 0 failed로 바뀌었다(216cha 샌드박스). mici/tests/test_widget_leaks.py는 이 변경으로 해결되지 않는 업스트림 불일치(BigConfirmationDialogV2)라 기록만 했다. 다른 단계와 다른 toolkit 파일은 변경 없음.

## 2026-09-29 (215차)
- pytest_ci_setup.sh: 3/6 단계에 `comma-deps-raylib==6.0.0.1.post103` 별도 pip install 추가(+주석 4줄), 끝 자가검증에 `import pyray` 추가(README 215차 추가 참고). selfdrive/ui/tests의 HUD 테스트가 pyray 없이는 수집 단계에서 에러였던 것을, 세션마다 수동 설치하던 방식에서 스크립트에 포함시킨 것. 215cha 샌드박스에서 수정본 전체 실행 통과와 HUD 테스트 3개 파일 46 passed 확인. 다른 단계와 다른 toolkit 파일은 변경 없음.

## 2026-09-29 (207차)
- README.md: 207차 추가 절(pytest 밖에서 Plant를 돌릴 때 OpenpilotPrefix로 감쌀 것) 추가. 197cha 측정 스크립트는 저장소에 없는 스크래치라 toolkit에 등록하지 않기로 결정(사용자 승인, WIP.md 207cha). 스크립트 파일은 변경 없음.

## 2026-09-29 (206차 계속)
- pytest_ci_setup.sh: pip 목록에 pytest-mock 추가 + 주석 2줄(README 206차 계속 추가 참고). mocker 픽스처 테스트(test_plannerd_clock.py 등)가 pytest-mock 없이 54 errors였던 것을 설치 후 54 passed로 확인(206cha 샌드박스). 다른 단계와 다른 toolkit 파일은 변경 없음.

## 2026-09-24 (154차)
- route_decel/ 추가: replay_route_geom.py (153차 get_path_after_distance() 수정 rlog 재생 교차검증, README 154차 추가 참고). 실제 함수 원문(ast 추출)을 재구현 없이 exec하는 방식. 기존 스크립트는 변경 없음.

## 2026-09-24 (149차)
- lead_decel/ 추가: replay_gate147.py, extract_radar_flag.py (147차 감속 프리뷰 게이트 실로그 재생, README 149차 추가 참고). 실제 `_gate_raw`/`longitudinal_preview.py`를 원문 재사용하는 방식. 기존 스크립트는 변경 없음.

## 2026-09-23 (144차)
- replace_block_template.ps1에 `Invoke-Git` 헬퍼 신규 등록(핵심 발견 53+54+55가 모두 반영된 버전): stderr를 stdout과 병합하지 않음(2>&1 금지) + 이름 있는 파라미터 미선언(자동 변수 $args만 참조, `git add -A`의 `-A` 접두어 충돌 차단). 142차 FINDINGS.md 핵심 발견 54/55가 예고한 "toolkit 정식 등록"을 이번에 반영. README.md에 사용법 설명 추가. 기존 Invoke-ReplaceBlock/-CrlfNative는 변경 없음.

## 2026-09-20 (113차 계속)
- route_decel/ 추가: route_extract.py (route 감속 분석 -- extract/show/replay 3모드, README 참고). 기존 스크립트는 변경 없음.

## 2026-09-20 (109차)
- lead_decel/ 추가: closedloop_ncap.py (필요 감속 기반 명령 상한 what-if, README 참고). d_target=HFLOOR×vL 구조 폐기 결정. 기존 스크립트는 변경 없음.

## 2026-09-20 (108차 계속2)
- lead_decel/ 추가: closedloop_jlim.py (closedloop108.py + 출력단 저크 제한 J_MAX 환경변수, README 참고). 기존 스크립트는 변경 없음. 직전 채팅의 TF_FLOOR 변형 코드는 자료에 없어 등록하지 않음.

## 2026-09-20 (108차 계속)
- lead_decel/ 추가: ego_extract2.py, openloop108.py, closedloop108.py (복제본 보정·플래너 상태 재구성 검증, README 참고). 기존 스크립트는 변경 없음(mpc_replica.py 기본 a_min -3.5와 cb/sd는 낡은 값이며 새 도구가 인자로 덮어씀)

## 2026-09-20 (107차)
- lead_decel/ 추가: ego_extract.py, ego_episodes.py, replay_ext.py, real_vs_replay.py (실차 로그 대조, README 참고). 106차 추가분(gating_eval_105.py 신규, merge_lead_series.py CLI 인자)은 README에만 있고 CHANGELOG에 없어 여기에 함께 기록(2026-09-20, 106차)

## 2026-09-19 (98차)
- lead_decel/ 추가: events.py, needed_decel.py, gating_eval.py (리드 감속 게이팅 후보 평가, README 참고). gating_eval.py의 별칭 B(G2T)가 98차 채택안. 97차 스크립트 5개는 변경 없음

## 2026-09-19 (97차)
- lead_decel/ 추가: parse_lead_log.py, merge_lead_series.py, counterfactual.py, mpc_replica.py, closed_loop.py (선행차 감속 과민 반응 분석용, README 참고)
