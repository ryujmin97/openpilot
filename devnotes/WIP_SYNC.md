# WIP SYNC

## 2026-12-30 (373차) -- carrot-ms `7b40134..2f3bfc9` 35건 점검, 3건 이식(carrot-ryu `e1917cb1f419333da062b6695afbfe889e1ff9ba`), 체크포인트 `6ae1dfbb` 유지

- 반영(사용자 확정): `89a01cae`(수동), `af7222c3`, `e3145ce0`(레이더 지연·MPC 설정을 carrot-ryu에 맞춤). 상세는 WIP.md 373차.
- 제외 제안 32건(사용자는 3건 이식만 지정): ControlIO·cereal 전달·모델셀렉터 미러 9, CAN·card 성능·ARM64 prebuilt 8, Parallax V4.4.4·Jetson 서명 5, 거리 0.1 m 표시·USB HUD 과속카메라 4, CN7 버튼·CAN-FD 현지시각 3, JetLink·CI·문서 3. 대부분 제목·설명·파일 목록으로 판단.
- 다음 점검은 `2f3bfc9` 이후를 본다(`git cat-file -t`로 존재 확인).
- 실차 검증: 미실시.

## 2026-12-29 (368차) -- carrot-ms `0573599..7b40134` 56건 점검, 3건 이식(carrot-ryu `6ca2a74`), 체크포인트 `6ae1dfbb` 유지

- 반영(사용자 확정): `ca6ac983`, `87ff0c9d`, `b60aabfb`. 상세는 WIP.md 368차.
- 제외 제안(사용자는 1·2·3만 지정): `23e9ea94`(레이더 트랙 꺼짐), `d034a5de`(코너 레이더), `11a393d4`·`931f4a1c`(카메라 SCC 계기판 표시), CarrotAssist·Modern UI·USB HUD·Tesla·Casper EV·Jetson/Parallax/Jetlink·Carrot Web·조향 연구 제거·모델셀렉터 미러. 상당수는 제목과 파일 목록으로 판단.
- 다음 점검은 `7b40134` 이후를 본다(`git cat-file -t`로 존재 확인).
- 실차 검증: 미실시.

## 2026-12-28 (365차) -- carrot-ms `04b290c..0573599` 26건 점검, 이식 없음, 체크포인트 `6ae1dfbb` 유지

- 검토 후보: 앞차 접근 감속 보정(`lead_margin.py`; `03632c2` 일부, `9d1efc6`, `1905f4f`). 364cha 주행 확인 뒤 결정(사용자 결정 대기).
- 선택 후보: `987ffea` MODE 리미트 동기화, `08e1105` comma 3 DOS 판다 USB 복구.
- 그 밖은 제외 제안(일부는 제목과 파일 목록으로 판단).

## 2026-12-26 (364차) -- carrot-ms `0fa7157..04b290c`: `630ba54d` 일부 이식(carrot-ryu `cffeb6a`), 나머지 제외(사용자 확정), 체크포인트 `6ae1dfbb` 유지

- 반영: `630ba54d`의 A(페달 해제 뒤 가속 억제), C(정체 추종), D(안전 모드 응답 상한).
- 제외: `630ba54d`의 B(앞차 미리보기)와 그 테스트 보완 `a2183a45`, 나머지 57건(서명 패키지·모델 기준선 40건은 제목, Parallax/Jetson·C4 표시·조향 연구 17건은 제목과 파일 목록으로 판단).
- `6ae1dfbb..0fa7157`의 개별 기록 없는 범위가 남아 있어 체크포인트는 전진하지 않는다. 다음 점검은 `04b290c` 이후를 본다(`git cat-file -t`로 존재 확인).
- 실차 검증: 미실시.

## 2026-12-23 (354차) -- 화면 녹화 배속 수정(carrot-ryu `83dabf3`), 체크포인트 `6ae1dfbb` 유지

- carrot-ms `3211ef42`("web fix")의 녹화 배속 부분에 해당하는 수정만 직접 반영했다(원본 diff는 이 세션에서 대조 못함). 나머지 부분은 미점검.
- 실차 검증: 미실시.

## 2026-12-23 (352차) -- AGNOS 20.8 관련 3건 이식(carrot-ryu `a7480ae`), 체크포인트 `6ae1dfbb` 유지

- 반영: `8ecbcf2f`(일부: C3는 19.6.3 유지, `test_c3_modem.py`는 carrot-ryu에 없음), `0122dcd7`(`carrot_serv.py`는 수동), `fbcbef1b`(`CHANGELOG.md` 제외).
- 기기는 C3X다. 19.8 전환 커밋 `5bad3dd2`는 버전·이미지 목록·문서·테스트만 바꿨고 20.8이 대체한다.
- 전체 점검이 아니므로 체크포인트는 전진하지 않는다. 다음 점검 때 위 3건은 반영됨으로 본다.
- 실차 검증: 미실시.

## 2026-12-22 (350차) -- carrot-ms `bc54cc3..0fa7157` 5건 제외, 신호등 추적 기능 제외(사용자 확정), 체크포인트 `6ae1dfbb` 유지

- 범위: carrot-ms HEAD `0fa7157ed1778d3f8e6adbca60646e548a0f8666`. 직전 기록 `bc54cc3` 뒤 5건. carrot-ryu `7ed52f5`는 바뀌지 않았다.
- `c4168825`(C3/USB HUD 크루즈 색상): 제외. 표시 전용이며 carrot-ryu에 없는 `parallax_auto.py`에 의존하고 `git apply --check` 실패.
- `5866ad09`, `f44f6cf9`(Parallax/NOO Jetson 패키지 갱신): 제외. 대상 파일 없음.
- `d867afda`(NOO v8 modeld 충돌 수정): 제외. 수정 대상 `noo_readout.py` 없음.
- `0fa7157e`(C3/3X 신호등 추적·표시): 제외. 기반 코드 없음.
- 신호등 추적 기능 전체(`5f97f5bf`부터, `SignalAssistMode`): 이식하지 않음(사용자 확정). C3는 색 표시만 되고 옮길 범위가 크다. 후속 커밋은 하나씩 분류하지 않았으며, 이후 점검에서 신호 기능 전용 커밋은 이 결정에 따라 제외한다. 다른 기능과 섞인 커밋은 따로 판단한다.
- 남은 범위: `6ae1dfbb..0fa7157` 140건 중 반영 6건(349차)과 이번 5건을 뺀 129건은 개별 검토 기록이 없어 체크포인트를 전진하지 않는다.
- 실차 검증: 미실시.

## 2026-12-21 (349차) -- carrot-ms 6건 이식 사후 기록(carrot-ryu `7ed52f5`), 체크포인트 `6ae1dfbb` 유지

- 반영(carrot-ryu `7ed52f579b3240ad11d8566c0dcbcfd9c14abc0b`, 커밋 1개): `71939a3f`(P단 CANCEL 1초 유지 종료), `342d20e1`(내비·커브 CPU 절감), `59f159f6`(NetworkMetered), `94c6f1f7`(shallow git), `0df43a81`, `1f6f64c4`의 `cruise.py` 부분(유효 제한속도일 때만 모델 가속).
- 미이식: `externalRouteActive`, `1f6f64c4`의 OBD·문서 부분(커밋 메시지), `test_carrot_serv_native_params.py`와 `tests.yaml` 변경(numstat 대조).
- 범위: 기록 시점 carrot-ms HEAD `bc54cc3d72f6d7ec581cf369b0eb99246d8e7e9c`, `6ae1dfbb..bc54cc3` 135건 중 위 6건 외에는 검토 기록이 없다. 전체 점검을 한 것이 아니므로 체크포인트는 전진하지 않는다. 다음 점검 때 위 6건은 반영됨(일부 이식 포함)으로 본다.
- 실차 검증: 미실시. 상세는 WIP.md 349cha.

## 2026-12-21 (348차) -- 점검 없음, carrot-ryu 변경 없음(`d78599e`), 아카이브 `carrot-ryu-v5` 생성, 체크포인트 `6ae1dfbb` 유지

- 범위: 이 대화는 carrot-ms 신규 커밋 점검을 하지 않았다. 사용자 지정으로 아카이브 `carrot-ryu-v5`를 현재 carrot-ryu HEAD `d78599eea9ec54ba3400ed66cfd7e6be71365ef4`에 만들었고, `git ls-remote`로 두 브랜치가 같은 SHA임을 확인했다(`carrot-ryu-v4`는 `2bb1e79` 불변).
- 효과: 코드 내용은 바뀌지 않았다. carrot-ms 대비 달라진 것 없음.
- 회차: 1차로 초기화하지 않고 347차 다음인 348차로 이어간다(사용자 결정, 7절·21절). 다음 번호는 v6, 다음 회차는 349차.
- 체크포인트: `6ae1dfbb`(`6ae1dfbbf6f4b644216551bbfbf942bb39624c47`) 그대로. 다음 점검은 `git cat-file -t 6ae1dfbb`로 존재부터 확인한다.
- 실차 검증: 미실시. 상세는 WIP.md 348cha.

## 2026-12-20 (347차) -- 점검 없음, carrot-ryu `d78599e`(route 목표속도 1초 중앙값 + 위치 후퇴 억제 필터) 사후 기록, 체크포인트 `6ae1dfbb` 유지

- 범위: 이 대화는 carrot-ms 신규 커밋 점검을 하지 않았다. 이전 대화가 만들어 사용자가 push한 carrot-ryu 커밋 1개 `d78599eea9ec54ba3400ed66cfd7e6be71365ef4`(`42dfcd4` 위, 2026-12-20 18:09:57 KST, `carrot_man.py` +85/-0, 신규 `test_route_ramp_smoothing.py` +181/-0)를 GitHub에서 부모·numstat·blob·`py_compile`로 직접 확인해 기록한다.
- 효과: route 목표속도(`_route_curve_speed`의 반환값)가 최근 1초 중앙값이 되고 route 계산용 위치가 후퇴 억제 필터를 거친다. carrot-ms와의 대응 여부는 이 세션에서 확인하지 않았다. carrot-ms의 `route_speed.py`나 `carrot_man.py` route 부분을 이식할 때는 이 두 클래스와 `_route_curve_speed`·`carrot_navi_route`의 변경부터 대조한다.
- 체크포인트: `6ae1dfbb`(`6ae1dfbbf6f4b644216551bbfbf942bb39624c47`) 그대로. 다음 점검은 `git cat-file -t 6ae1dfbb`로 존재부터 확인한다.
- 정적 확인(새 테스트 10개 중 클래스 단위 7개만 추출 모듈에서 통과). 상세는 WIP.md 347cha. 실차 검증: 미실시.

## 2026-12-17 (346차) -- 점검 없음, carrot-ryu `42dfcd4`(route 목표속도 기본 배율 1.45 -> 1.20) 기록, 체크포인트 `6ae1dfbb` 유지

- 범위: 이 대화는 carrot-ms 신규 커밋 점검을 하지 않았다. 사용자 요청("120%로 바꿔서 코딩")으로 carrot-ryu `5dd7e3f` 위에 커밋 1개 `42dfcd41a4394ddd90668b0067ccd77ac51e0f80`(2026-12-17 15:17:41 KST, `carrot_serv.py` +2/-2, `test_route_turn_speed_scale.py` +5/-5)를 반영했고 GitHub에서 부모·numstat·blob·`py_compile`을 직접 확인했다.
- 효과: carrot-ryu 고유 값이다(carrot-ms에 대응 커밋 없음). `ROUTE_TURN_SPEED_BASE_SCALE`(`carrot_serv.py`)가 1.45에서 1.20이 돼 설정 100%의 route 목표속도 배율이 약 17% 낮아진다. carrot-ms가 `MapTurnSpeedFactor`나 `carrot_serv.py`의 해당 부분을 바꾸면 이식 전에 이 상수와 `map_turn_speed_factor` 함수부터 대조한다.
- 체크포인트: `6ae1dfbb`(`6ae1dfbbf6f4b644216551bbfbf942bb39624c47`) 그대로. 다음 점검은 `git cat-file -t 6ae1dfbb`로 존재부터 확인한다.
- 정적 확인. 상세는 WIP.md 346cha. 실차 검증: 미실시.

## 2026-12-17 (345차) -- 점검 없음, carrot-ryu `5dd7e3f`(`01c05c0b`·`017eb631` 재이식, route 145% 기준 배율) 사후 기록, 체크포인트 `6ae1dfbb` 유지

- 범위: 이 대화는 carrot-ms 신규 커밋 점검을 하지 않았다. carrot-ryu `fe1f69b..5dd7e3f` 커밋 3개(`07b0ed1`, `7008281`, `5dd7e3f`, 2026-12-17 14:16 KST)가 올라갔고 GitHub에서 numstat·blob·`py_compile`을 직접 확인했다. 만든 대화의 요청·승인·스크립트는 보지 못했다.
- 효과: carrot-ms `8b688ab5`·`37707fd2` 일부 이식분(`01c05c0b`)과 `017eb631`(carrot-ms `route_speed.py` 교체)이 파일 내용 기준으로 다시 carrot-ryu에 들어왔다. 343차의 "`01c05c0b`가 빠졌다"와 342차의 "`017eb631`이 되돌려졌다" 서술은 현재 코드에 해당하지 않는다. `5dd7e3f`는 carrot-ryu 자체 변경이다(`MapTurnSpeedFactor` 100%가 배율 1.45).
- 체크포인트: `6ae1dfbb`(`6ae1dfbbf6f4b644216551bbfbf942bb39624c47`) 그대로. 다음 점검은 `git cat-file -t 6ae1dfbb`로 존재부터 확인한다. 344차 이후 carrot-ms 점검은 없었다.
- 정적 확인. 상세는 WIP.md 345cha. 실차 검증: 미실시.

## 2026-12-17 (344차) -- 점검 없음, carrot-ryu `fe1f69b`(339차 `0b4efb5` turn desire 재발행 차단 재이식) 기록, 체크포인트 `6ae1dfbb` 유지

- 범위: 이 대화는 carrot-ms 신규 커밋 점검을 하지 않았다. 사용자 요청으로 carrot-ryu `fe1f69b0d2ae40d84d0edd81d5cd4ed08e64a17a`(부모 `b2fbcda`, 2026-12-17 13:46:03 KST)이 올라갔고, `desire_helper.py` 26/1과 `test_desire_helper.py` 55/0, blob 두 개가 기대값과 같음을 GitHub에서 직접 확인했다. carrot-ms 커밋 이식이 아니라 carrot-ryu 자체 커밋(`0b4efb5`, 339차)의 재이식이다.
- 효과: 343차가 적은 "`0b4efb5`가 빠졌다"는 해소된다. `01c05c0b`(carrot-ms `8b688ab5`·`37707fd2` 일부 이식분)는 계속 빠져 있고 343차의 해당 서술은 그대로 유효하다.
- 체크포인트: `6ae1dfbb`(`6ae1dfbbf6f4b644216551bbfbf942bb39624c47`) 그대로. 다음 점검은 `git cat-file -t 6ae1dfbb`로 존재부터 확인한다.
- 정적 확인. 상세는 WIP.md 344cha. 실차 검증: 미실시.

## 2026-12-17 (343차) -- 점검 없음, carrot-ryu `b2fbcda`(트리를 `44cab899`와 동일하게 복원) 기록, 체크포인트 `6ae1dfbb` 유지

- 범위: 이 대화는 carrot-ms 신규 커밋 점검을 하지 않았다. 사용자 요청(12월 13일자 코드로 원복, 사유: route 코드가 고속도로에서 주행감이 좋지 않음)으로 carrot-ryu `b2fbcda484643b9bb76793e5b875a57f158c6299`(부모 `6e6e122`, 2026-12-17 13:32:13 KST)이 올라갔고, 그 트리가 12월 13일 시점 마지막 커밋 `44cab899`와 같음을 GitHub에서 직접 확인했다. 4개 파일 추가 2/삭제 204.
- 효과: carrot-ryu에서 `01c05c0b`(carrot-ms `8b688ab5`·`37707fd2`의 일부 이식)와 `0b4efb5`(339차 turnLeft 재발행 차단)가 빠졌다. 340차의 "`8b688ab5`·`37707fd2` 일부만 이식" 서술과 337차의 같은 항목은 더 이상 유효하지 않다. `017eb631`은 342차 기록대로 이미 빠져 있었다. 다시 이식하려면 사용자 결정 후 2절 절차를 따른다.
- 체크포인트: `6ae1dfbb`(`6ae1dfbbf6f4b644216551bbfbf942bb39624c47`) 그대로. 다음 점검은 `git cat-file -t 6ae1dfbb`로 존재부터 확인한다.
- 정적 확인. 상세는 WIP.md 343cha. 실차 검증: 미실시.

## 2026-12-17 (342차) -- 점검 없음, carrot-ryu `6e6e122`(`017eb631` revert) 사후 기록, 체크포인트 `6ae1dfbb` 유지

- 범위: 이 대화는 carrot-ms 신규 커밋 점검을 하지 않았다. carrot-ryu `6e6e1228e00279396d9bf8af70663a53ce016013`(부모 `0b4efb5`, 2026-12-17 13:13:11 KST)이 338차에 들인 `017eb631`(route 곡률 감속을 carrot-ms `route_speed.py`로 교체)을 통째로 되돌렸다. 5개 파일 +150/-723, `017eb631`의 부모 `01c05c0b` 시점 blob과 같음을 GitHub에서 직접 확인했다. 원복 사유는 모른다.
- 효과: carrot-ryu에 `route_speed.py`와 관련 테스트 2개가 다시 없다. 338차의 "`route_speed.py` 바꾼 carrot-ms 커밋 5건은 반영된 것으로 본다"는 서술은 더 이상 유효하지 않다. 그 5건과 `cfe5a39..d7d825eb`의 판단은 340차 정리(체크포인트 전진)를 그대로 따르고 이 원복으로 바꾸지 않았다. 다시 이식하려면 사용자 결정 후 2절 절차를 따른다.
- 체크포인트: `6ae1dfbb`(`6ae1dfbbf6f4b644216551bbfbf942bb39624c47`) 그대로. 다음 점검은 `git cat-file -t 6ae1dfbb`로 존재부터 확인한다.
- 정적 확인. 상세는 WIP.md 342cha. 실차 검증: 미실시.

## 2026-12-17 (341차) -- carrot-ms `b1d0eb02..6ae1dfbb` 신규 9건 전부 제외 확정, 체크포인트 `b1d0eb02` -> `6ae1dfbb`

- 제외(사용자 "제외확정"): `c068e7ba`(ATC 차선 개방 판정, 차선 종류 입력이 CAN-FD 전용), `fffb44eb`(그림자 로그, 기반 없음), `f37f83b8`·`39757f85`·`ca59ee3f`·`6ae1dfbb`(Jetson/eGPU 모델, 기반 없음), `d3bd21b5`·`57206c3f`(Scarab 대응), `187f407b`(웹 설정 문구).
- 체크포인트: `6ae1dfbbf6f4b644216551bbfbf942bb39624c47`. 다음 점검은 `git cat-file -t 6ae1dfbb`로 존재부터 확인한다.
- 정적 분석. 상세는 WIP.md 341cha. 실차 검증: 미실시.

## 2026-12-16 (340차) -- carrot-ms `d7d825eb..b1d0eb02` 신규 3건 전부 제외 확정, 체크포인트 `cfe5a39` -> `b1d0eb02`

- 제외(사용자 "제외 확정"): `2e794953`, `d2b21b45`, `b1d0eb02` -- 모두 캐스퍼 EV(`HYUNDAI_CASPER_EV`) SCC/FCA 고장 판정. carrot-ryu에는 기반인 `vehicle_faults.py`·`stockSccFault`가 없다.
- `cfe5a39..d7d825eb` 35건: 2026-12-14 사용자 결정(프로젝트 메모 기록)으로 `8b688ab5`·`37707fd2` 일부만 이식, 나머지 제외. 337·338차의 "미점검" 표기를 이 항목으로 갱신한다. 그 결정 대화와 35건 diff는 이 세션에서 보지 못했다.
- 체크포인트: `b1d0eb02fd073d59db24647b0d2ad075be555fe7`. 다음 점검은 `git cat-file -t b1d0eb02`로 존재부터 확인한다.
- 정적 분석. 실차 검증: 미실시.

## 중간 기록: 2026-12-15 (338차) -- 점검 없음, carrot-ryu `017eb631`(route 곡률 감속을 carrot-ms `route_speed.py`로 교체, freeze 제거) 사후 기록, 체크포인트 `cfe5a39` 유지

- 범위: 이 대화는 carrot-ms 신규 커밋 점검을 하지 않았다. carrot-ryu `017eb631`(`017eb631629db2c96c9e9a7eeba4de262c0b773c`, 부모 `01c05c0b`, 2026-12-15 07:57:37 KST, 파일 5개: `carrot_man.py` +71/-117, `route_speed.py` +181 신규, `test_carrot_route_sufficient.py` +147/-33, `test_route_geometry.py` +191 신규, `test_route_turn_preview.py` +133 신규)를 GitHub에서 직접 확인해 기록했다(WIP.md 338cha). 이 커밋의 요청·승인·반영 스크립트는 이 세션에서 보지 못했다.
- 이식 원본(carrot-ms, 모두 체크포인트 `cfe5a39`의 자손): `route_speed.py`를 바꾼 `eb48d95`(`Preview navigation route turn reductions five seconds earlier`), `f851cf6`(`Improve route curve geometry and distance-based speed planning`), `d3c50ff`(`fix: plan route braking from curve position and speed gap`), `37707fd`, `8b688ab`. carrot-ryu `route_speed.py`가 carrot-ms HEAD `d7d825eb069288ce9cdf1485f1a0480267dfca0c`의 같은 파일과 바이트 단위로 같고(10,483바이트), `test_route_geometry.py`도 같다. `test_route_turn_preview.py`는 carrot-ryu 전용 상태 초기화 4줄만 다르다. `carrot_man.py` 쪽은 carrot-ryu 고유 구조라 줄 단위로 대조하지 않았다.
- 337차 기록 갱신: `8b688ab5`·`37707fd2`의 `route_speed.py` 부분은 337차에 "이식하지 않음"으로 적었으나 이 커밋으로 반영됐다. 나머지(`carrot_settings.json`, `docs/*`, `AGENTS.md`, `test_desire_helper_stalk.py`)는 이식하지 않은 상태 그대로이고 일부러 뺀 것인지 모른다. `eb48d95`·`f851cf6`·`d3c50ff`는 이전 devnotes에 문자열이 없던 커밋이다.
- 체크포인트: `cfe5a39` 유지(전진 없음). 점검 때 carrot-ms HEAD는 `d7d825eb069288ce9cdf1485f1a0480267dfca0c`였고 `cfe5a39..HEAD` 35건은 미점검이다. 다음 점검은 `git cat-file -t cfe5a39`로 존재부터 확인하고 위 다섯 커밋은 "`route_speed.py` 부분 반영됨"으로 보고 나머지를 판단한다.
- 한계: 정적 분석과 샌드박스 테스트(107개 통과, 의존 6개는 모의)이고 `git apply --check`·기기·실차 검증은 하지 않았다. 상세는 WIP.md 338cha.

## 중간 기록: 2026-12-14 (337차) -- 점검 없음, carrot-ryu `01c05c0b`(ATC 차선변경 반대 조향 취소 + route 가속 페달 하한, carrot-ms `8b688ab5`·`37707fd2` 일부 이식) 사후 기록, 체크포인트 `cfe5a39` 유지

- 범위: 이 대화는 carrot-ms 신규 커밋 점검을 하지 않았다. carrot-ryu `01c05c0b`(`01c05c0b3cbdb354b51662517bcc65c9c6660709`, 부모 `44cab899`, 2026-12-14 16:50:56 KST, 파일 4개 +123/-1: `desire_helper.py` +26/-1, `test_desire_helper.py` +67, `carrot_serv.py` +12, `test_vehicle_speed_camera_control.py` +18)를 GitHub에서 직접 확인해 기록했다(WIP.md 337cha). 이 커밋의 요청·승인·반영 스크립트는 이 세션에서 보지 못했다.
- 이식 원본(carrot-ms, 둘 다 체크포인트 `cfe5a39`의 자손): `8b688ab5`(`Cancel executing ATC lane changes on countersteer and start route slowing earlier`, ajouatom, 2026-12-13 UTC, 11개 파일 +136/-21)의 `desire_helper.py` 반대 조향 취소 부분과 `37707fd2`(`Fix route braking after pedal release and through compact turns`, ajouatom, 2026-12-12 UTC, 11개 파일 +113/-3)의 `carrot_serv.py` route 가속 하한 부분. 두 원본의 해당 diff 본문을 읽어 형태가 같음을 확인했고 차이(`atc_dashed_count`·`atc_repeat_crossed` 없음, `gas_override_started_at = None` 추가, `atc_lane_change` 속성 선언·기록 포함)는 WIP.md 337cha 5항에 적었다.
- 이식하지 않은 부분(stat만 확인, 본문 미확인): `route_speed.py`, `carrot_settings.json`, `docs/*`, `AGENTS.md`, `test_route_turn_preview.py`, `test_route_geometry.py`, `test_desire_helper_stalk.py`. 일부러 뺀 것인지 모른다.
- 체크포인트: `cfe5a39` 유지(전진 없음). 점검 때 carrot-ms HEAD는 `d7d825eb069288ce9cdf1485f1a0480267dfca0c`였고 `cfe5a39..HEAD`는 35건이며 미점검이다. 다음 점검은 `git cat-file -t cfe5a39`로 존재부터 확인하고 `cfe5a39` 이후를 보되(carrot-ms는 재생성되므로) `8b688ab5`·`37707fd2`는 "일부 이식됨"으로 보고 이식하지 않은 부분을 판단한다.
- 한계: 정적 분석이고 테스트·`git apply --check`·기기·실차 검증은 하지 않았다. 상세는 WIP.md 337cha.

## 중간 기록: 2026-12-08 (336차) -- carrot-ms `984d670f..cfe5a39` 신규 18건 점검, 전부 제외 확정, 체크포인트 `984d670f` -> `cfe5a39`

- 점검 범위: carrot-ms(`happymaj11r/openpilot`) `984d670f`(`984d670fefc9e50fad957234512f32363ce49ef8`)..`cfe5a39`(`cfe5a39b10c5b7cc0bf6835713e74d000f2b0e3e`) 신규 18건. `984d670f`는 존재하고 `cfe5a39`의 조상이다. 점검 때와 기록 때 HEAD가 `cfe5a39`였고 이후 올라갔을 수 있다. carrot-ryu `44cab899` 트리와 대조했다. 정적 분석이고 `git apply --check`·테스트·기기·실차 검증은 하지 않았다. 상세는 WIP.md 336cha.
- 제외 18건: ATC 차선 변경 안내음 1(`e50ac71`, `selfdrived.py`의 `str(meta.laneChangeDirection)`와 테스트는 `44cab899`에 이미 같은 형태, 나머지 `desire_helper.py` 점선 허용 등은 바탕 코드 없음), 순정 내비(vNAVI)·EV4 CAN-FD 포팅 7(`c0b1150`, `220b94b`, `2c9ea4f`, `6f77710`, `b61da68`, `b5bafa5`, `e3918c8`, carrot-ryu는 vNAVI 처리가 `update_canfd`에서만 호출되고 `AtcPreLaneChange`·`VehicleNaviAtc*`·`atc_params.py`·`signal_road_policy.py` 없음, `c0b1150` 이식 시 `car.capnp`·`custom.capnp` 변경으로 기기 재빌드 필요), SPAS/Kick 정리 1(`6230042`, CAN-FD Panda 경로), 다른 차종 3(`90454f3`, `47fb737` K7 하이브리드 MDPS12, `f2673ac` GV80 JX1 FW), Tesla 2(`b91d768`, `254f125`), 중국어 웹 번역·블루투스 2(`6afc747`, `d4e67c7`), CI·Params 보강 2(`30ec94e` CI 워크플로, `cfe5a39` `_get_int_param` 헬퍼가 carrot-ryu에 없음).
- 추가 확인: carrot-ryu `carrot_serv.py`가 읽는 키 20개와 `carrot_man.py`의 키 3개는 모두 `params_keys.h`에 등록돼 있었다.
- 사용자 결정: "전부 제외. 파워쉘"을 18건 전부 제외 확정과 PowerShell 스크립트 요청으로 해석했다. 이식 0건, carrot-ryu 반영 없음. 한계: "제네시스 DH 2015는 비 CAN-FD"는 기기에서 확인하지 않은 가정이다.
- 체크포인트: `984d670f` -> `cfe5a39`. 다음 점검은 `git cat-file -t cfe5a39`로 존재부터 확인하고 `cfe5a39` 이후를 본다(carrot-ms는 재생성되므로).

## 중간 기록: 2026-12-07 (335차) -- 점검 없음, carrot-ryu `44cab899`(ATC 차선 변경 시작 음성 안내) 사후 기록, 334차 `94e933e` 제외 기록 정정 메모, 체크포인트 `984d670f` 유지

- 범위: 이 대화는 carrot-ms 신규 커밋 점검을 하지 않았다. carrot-ryu `44cab899`(부모 `16afb814`, `selfdrived.py` +30/-11, 신규 `test_atc_lane_audio.py` +111, 메시지 `selfdrived: announce ATC lane cue at actual lane change start (port of carrot-ms update_atc_events, no atcTurn fields)`)는 이전 대화가 반영한 코드이고 이 대화는 GitHub에서 확인만 했다. 정적 분석, 실차 검증 미실시. 상세는 WIP.md 335cha.
- 대응 관계(코드 내용 대조, 추정): carrot-ms `94e933e`(ajouatom, 2026-12-02)의 `selfdrived.py`·`test_atc_lane_audio.py` 변경과 `e50ac71`(ajouatom, 2026-12-05)의 `selfdrived.py` 변경(`str(meta.laneChangeDirection)`)이 carrot-ryu 코드와 같은 줄이다. 어느 커밋을 기준으로 했는지와 사용자 승인은 이 대화에서 확인하지 못했다. `94e933e`의 `desire_helper.py`(ATC 점선 차선 재판정, `atc_valid`)와 `984d670`(`carrot_modeld.py`)은 이 커밋의 파일 목록에 없다.
- 334차 정정 메모: 위 334차 항목은 `94e933e`를 통째로 제외로 적었다. 그 중 `selfdrived.py`의 실제 시작 시점 음성 안내와 테스트 부분은 이후 carrot-ryu에 들어갔다(`44cab899`). 334차의 제외 사유는 `desire_helper.py` 쪽(`atc_valid` 없음)에 대한 것이고 그 부분은 여전히 미이식으로 읽는다. 334차 분류와 체크포인트는 고치지 않았다(사용자 결정 없음).
- 미점검: carrot-ms `984d670f` 이후 8건(`git rev-list --count 984d670f..HEAD`, depth 80 blobless fetch, HEAD `47fb737`, 2026-12-06). 이 중 `e50ac71`만 selfdrived diff를 읽었고 나머지 7건은 점검하지 않았다.
- 체크포인트: `984d670f` 그대로. 다음 점검은 `git cat-file -t 984d670f`로 존재부터 확인하고 `984d670f` 이후를 본다(carrot-ms는 재생성되므로).

## 중간 기록: 2026-12-04 (334차) -- carrot-ms `f459557..984d670f` 신규 6건 점검, `4175dc6` 이식(carrot-ryu `16afb814`), 나머지 5건 제외, 체크포인트 `f459557` -> `984d670f`

- 점검 범위: carrot-ms(`happymaj11r/openpilot`) `f459557`(`f45955784295a725eea360c03cbfebea82256e7f`)..`984d670f`(`984d670fefc9e50fad957234512f32363ce49ef8`) 신규 6건. 점검 결과는 앞 대화 사본의 것이고 이 세션에서는 HEAD, 6건 제목, `4175dc6` 원본 패치(`controlsd.py`·`drive_helpers.py`)만 직접 확인했다. 점검 때 HEAD가 `984d670f`였고 이후 올라갔을 수 있다. 정적 분석, 실차 검증 미실시. 상세는 WIP.md 334cha.
- 이식 1건: `4175dc6`(ssikssik, 2026-12-02, laneless 곡률 LPF tau를 30 km/h 미만 직진·완만 곡률에서 0.10초에서 최대 0.26초로 올림) -> carrot-ryu `16afb814`(부모 `3f57c50`, 3개 파일 +68/-3: `drive_helpers.py` +17, `controlsd.py` +4/-2, `test_lateral_startup_control.py` +47/-1). 원본 헬퍼를 그대로 가져오고 laneless 분기에만 연결, 차선 모드 분기는 그대로, 테스트 5건과 픽스처 네임스페이스 주입 추가(샌드박스 46 -> 51건 통과). 원본 패치는 `drive_helpers.py`만 `git apply --check`를 통과했고(앞 대화) 나머지는 carrot-ryu용으로 다시 만들었다. 새 Params 키 없음. 사용자 승인: "이식하되 의도대로 적용될수 있도록 코팅해줘".
- 제외 5건: `1f4d3d4`(Mapbox 안내 enum 28과 안내 거리 상한, `selfdrive/navigation/` 없음, Jetson N16 Nav RL 모델 원인), `94e933e`(ATC 우측 점선 차선 재판정과 시작 음성 안내, `DesireHelper.update()`에 `atc_valid` 인자 없음, `atc_gap.py`·`tbtRearInputsAvailable` 등 없음), `984d670`(94e933e의 `atc_valid`를 `carrot_modeld.py`에 넘기는 후속, 단독 이식 시 `TypeError`로 읽음, 코드 읽기), `6d37c2c`(Tesla 테스트 파일뿐), `b647cf0`(CI 워크플로뿐). 제외 확정은 "기록"을 확정으로 해석했다(WIP.md 334cha 8항).
- 체크포인트: `f459557` -> `984d670f`. 다음 점검은 `git cat-file -t 984d670f`로 존재부터 확인하고 `984d670f` 이후를 본다(carrot-ms는 재생성되므로).

## 중간 기록: 2026-12-02 (333차) -- carrot-ms `f1df3fa2..f459557` 신규 2건 점검, 전부 제외 확정, 체크포인트 `f1df3fa2` -> `f459557`

- 점검 범위: carrot-ms(`happymaj11r/openpilot`) `f1df3fa2`(`f1df3fa2ca9b8073449ec1970e8f40d724d327e4`)..`f459557`(`f45955784295a725eea360c03cbfebea82256e7f`) 신규 2건(전부 ajouatom, 2026-12-01, `git rev-list --count` 2, `f1df3fa2`는 `f459557`의 조상). 점검 시작 때와 스크립트 작성 때 HEAD가 `f459557`였고 이후 올라갔을 수 있다. carrot-ryu `3f57c50` 트리와 대조했다. 정적 분석, `git apply --check` 출력은 앞부분만 확인, 실차·기기 검증 미실시. 상세는 WIP.md 333cha.
- 제외 2건: `f459557`(`AGENTS.md` 한 줄 정정, 동작 변경 없음), `68ec646`(온디바이스 HUD `hud_renderer.py`의 TMAP 차선 안내 패널 추가와 내비 문구 글꼴 `_font_bold` -> `_font_display` 교체, 테스트 +266줄. 원본 패치가 3개 파일에서 `git apply --check`에 실패, carrot-ryu `_draw_turn_info_hud`의 TBT 카드와 약 88px 겹칠 것으로 계산(코드 계산, 화면 확인 없음), 이 차에서 내비 앱이 차선 정보를 보내는지 모름, 원본도 Windows Raylib 미리보기만 확인, 글꼴 교체는 기기 UI 언어가 영어일 때만 효과).
- 사용자 결정: "제외. 파워셀"을 2건 전부 제외 확정으로 해석했다. 이식 0건, carrot-ryu 반영 없음. 재검토 조건은 WIP.md 333cha 6항.
- 체크포인트: `f1df3fa2` -> `f459557`. 다음 점검은 `git cat-file -t f459557`로 존재부터 확인하고 `f459557` 이후를 본다(carrot-ms는 재생성되므로).

## 중간 기록: 2026-11-30 (332차) -- carrot-ms `798e24b5..f1df3fa2` 신규 14건 점검, 전부 제외 확정, 체크포인트 `798e24b5` -> `f1df3fa2`

- 점검 범위: carrot-ms(`happymaj11r/openpilot`) `798e24b5`(`798e24b5663a1fddc91f59b9120b0e24c90584b7`)..`f1df3fa2`(`f1df3fa2ca9b8073449ec1970e8f40d724d327e4`) 신규 14건(전부 ajouatom, 2026-11-26~29, `git rev-list --count` 14, `798e24b5`는 `f1df3fa2`의 조상). 점검 중과 스크립트 작성 때 HEAD가 `f1df3fa2`였고 이후 올라갔을 수 있다. carrot-ryu `3f57c50` 트리와 대조했다. 정적 분석, 일부 diff만 읽음(`950ecd31` 등 큰 변경은 변경 파일 목록과 함수·키 이름까지만), `git apply --check` 미실시, 실차 검증 미실시. 상세는 WIP.md 332cha.
- 제외 14건: CAN-FD 전용 4건(`a0a65741`, `1a602b33`, `f4299fb2`, `950ecd31`), carrot-ryu에 바탕 코드 없음 6건(`58e8a66b` 빌드 중단 복구 보강, `0f8bee5b`·`a9b2841b` CarrotAssist, `06879321` 깜빡이 유지·TBT, `5ad8fdeb` Jetson 문구, `db73891a` Toyota ARS510), mph 사용자용 1건(`5c6a2eea`), Mapbox 요금 경고 문구 1건(`d9821b06`), Waze·Mapbox 공존 2건(`29976a30`과 테스트 후속 `f1df3fa2`, 불확실하나 제외: carrot-ryu에 `route_source`·`_external_route_connected`·`externalRouteActive`가 없어 그대로 못 넣고 `active_kisa_count` 분기가 이미 일부 구분함, 같이 쓰는지·증상 여부는 모름).
- 사용자 결정: "전부 제외."를 14건 전부 제외 확정으로 해석했다. 이식 0건, carrot-ryu 반영 없음. 재검토 조건은 WIP.md 332cha 6항.
- 체크포인트: `798e24b5` -> `f1df3fa2`. 다음 점검은 `git cat-file -t f1df3fa2`로 존재부터 확인하고 `f1df3fa2` 이후를 본다(carrot-ms는 재생성되므로).

## 중간 기록: 2026-11-25 (331차) -- carrot-ms `70d86946..798e24b5` 신규 1건 점검, carrot-ryu용으로 변형 이식(carrot-ryu `3f57c50`), 체크포인트 `70d86946` -> `798e24b5`

- 점검 범위: carrot-ms(`happymaj11r/openpilot`) `70d86946`(`70d869461f23298ffee1026f6086c51c89790780`)..`798e24b5`(`798e24b5663a1fddc91f59b9120b0e24c90584b7`) 신규 1건(ajouatom, 2026-11-25, `git rev-list --count` 1). 점검 시작 때와 이 세션 확인 때 HEAD가 `798e24b5`였고 이후 올라갔을 수 있다. carrot-ryu `dbe6fa3` 트리와 대조했다. 정적 분석, `git apply --check`는 원본 패치를 파일별로만 했고, 실차·기기 검증 미실시. 상세는 WIP.md 331cha.
- 이식 1건(변형): `798e24b5` "Prepare pyserial before AGNOS updater initialization"(`2e8908ef`의 cherry-pick, 5개 +71/-2). AGNOS 업데이트 UI가 application -> HARDWARE -> TiciLPA -> `import serial`을 최상위에서 불러오는데 pyserial 준비가 그 뒤라서 pyserial이 없으면 업데이트 UI가 못 뜬다. carrot-ryu에도 같은 import 경로가 있다(AST 확인). 원본은 carrot-ryu에 없는 `run_startup_command`/`show_startup_failure`를 쓰고 `agnos_init` 앞에 호출을 넣는 구조라 그대로 넣지 않고, `agnos_init`의 업데이트 분기(`--verify` 직후, `jeepney` 앞)에 `ensure_python_package serial pyserial 1`과 실패 시 `show_agnos_update_failure` + `return 1`을 넣었다(`launch_chffrplus.sh` +8, `test_launch_order.py`에 순서 테스트 +17, carrot-ryu `dbe6fa3` -> `3f57c5060744ab6c02d39c4752efda939a82a1fd`, 총 +25/-0).
- 가져오지 않은 부분: `.github/workflows/tests.yaml`, `AGENTS.md`(첫 대화에서 가져오지 않기로 함), `test_runtime_python_install.py`(+52, carrot-ryu에도 같은 이름 파일이 있고 원본 추가분의 적용 가능 여부는 점검하지 않았다). 원본 `test_launch_order.py` 변경은 적용되지 않아(`git apply --check` 실패) 순서 테스트를 새로 작성했다.
- 사용자 결정: 첫 보고의 "제외" 제안(기기에 영향이 없을 가능성이 크다는 추측 근거)에 사용자가 AGNOS 업데이트는 중요하니 다시 분석하라고 했고, 재분석으로 제안을 철회한 뒤 "파워셀 진행"으로 승인했다.
- 체크포인트: `70d86946` -> `798e24b5`. 다음 점검은 `git cat-file -t 798e24b5`로 존재부터 확인하고 `798e24b5` 이후를 본다(carrot-ms는 재생성되므로). 재검토 조건: 기기에서 OS 업데이트 때 업데이트 UI 동작을 확인하거나 `test_runtime_python_install.py` 원본 추가분을 이식할지 정할 때.

## 중간 기록: 2026-11-24 (330차) -- carrot-ms `b9d0d5d5..70d86946` 신규 3건 점검, 전부 제외 확정, 체크포인트 `b9d0d5d5` -> `70d86946`

- 점검 범위: carrot-ms(`happymaj11r/openpilot`) `b9d0d5d5`(`b9d0d5d5fef502adbe32e3f535230828f8b58d3f`)..`70d86946`(`70d869461f23298ffee1026f6086c51c89790780`) 신규 3건(전부 ajouatom, git log 표시 기준 2026-11-22~23, `git rev-list --count` 3, `b9d0d5d5`는 `70d86946`의 조상). 점검 중과 스크립트 작성 때 HEAD가 `70d86946`였고 이후 올라갔을 수 있다. carrot-ryu `dbe6fa3` 트리와 대조했다. 정적 분석, 일부 diff만 읽음(`hyundai_kick.py`·`tbt_signal.py`·`indicator_display.py`·jetlink 테스트·문서·PV5 테스트 본문 미확인), `git apply --check` 미실시, 실차 검증 미실시. 상세는 WIP.md 330cha.
- 제외 3건: ATC 우회전 전 자동 차선변경 거리 2000m 확장 1건(`44a36409`, carrot-ryu에 `AutoTurnControlRightLaneChange`·`atc_params.py`·`tbt_signal.py`·`hyundai_kick.py` 없음, `desire_helper.py`에 `kick_supported`·`tbt_lane_signal` 없음, USB2CAN/BLE/SPAS와 CAN-FD Kick 전제), 그 웹 테스트 최대값 수정 1건(`ec92c920`, 대상 설정 없음), Kia PV5 CAN-FD 클러스터 차선 표시 1건(`70d86946`, `CAR.KIA_PV5` 전용, carrot-ryu에 `KIA_PV5`·`_pv5_stock_lane_lines` 없음).
- 사용자 결정: "제외확정. 파워셀"을 3건 전부 제외 확정과 PowerShell 스크립트 요청으로 해석했다. 이식 0건, carrot-ryu 반영 없음. 재검토 조건은 WIP.md 330cha 6항.
- 체크포인트: `b9d0d5d5` -> `70d86946`. 다음 점검은 `git cat-file -t 70d86946`로 존재부터 확인하고 `70d86946` 이후를 본다(carrot-ms는 재생성되므로).

## 중간 기록: 2026-11-22 (326차) -- carrot-ms `e1fdfafe..b9d0d5d5` 신규 7건 점검, 전부 제외 확정, 체크포인트 `e1fdfafe` -> `b9d0d5d5`

- 점검 범위: carrot-ms(`happymaj11r/openpilot`) `e1fdfafe`(`e1fdfafe60e090db6bfed66a16b669cfbe18d192`)..`b9d0d5d5`(`b9d0d5d5fef502adbe32e3f535230828f8b58d3f`) 신규 7건(ajouatom 5, Hermes Agent 2, git log 표시 기준 2026-11-20~21, `git rev-list --count` 7, `e1fdfafe`는 `b9d0d5d5`의 조상). 점검 중과 스크립트 작성 때 HEAD가 `b9d0d5d5`였고 이후 올라갔을 수 있다. carrot-ryu `7ac4438` 트리와 대조했다. 정적 분석, 일부 diff만 읽음(`a439daf5`·`b9d0d5d5` 본문 미확인), `git apply --check` 미실시, 실차 검증 미실시. 상세는 WIP.md 326cha.
- 제외 7건: CAN-FD vNAVI 1건(`a439daf5`, GV80 0x4B8 대체 프로필, carrot-ryu `carstate.py`에 `4B8` 0건), 헬퍼 import 수명 1건(`96adc16e`, `egpu_diagnostics`·`common/reboot`·`signal_mode`·`signal_display.py`가 carrot-ryu에 없음), CAN-FD HDA2 SCC 1건(`ffe8fbc2`, CAN-FD 분기 전용), 내부 모델 CD210 복원 1건(`e0a45c07`, carrot-ryu `driving_supercombo.onnx` LFS 포인터 oid·크기가 복원본 sha256·크기와 같아 이미 동일), 모델셀렉터 미러 baseline 1건(`7f40727b`, carrot-ryu baseline에 `__new__`·`MODELD_MODELS_DIR`·`Cheddar` 이미 없음), APRK 방향지시등 2건(`457d6f20` `b9d0d5d5`, carrot-ryu `carcontroller.py`에 `APRK` 0건, `manual_turn_indicator.py` 없음).
- 사용자 결정: "Termix"(Termux 오타로 해석)를 7건 전부 제외 확정과 Termux bash 스크립트 요청으로 해석했다. 이식 0건, carrot-ryu 반영 없음. 재검토 조건은 WIP.md 326cha 6항.
- 체크포인트: `e1fdfafe` -> `b9d0d5d5`. 다음 점검은 `git cat-file -t b9d0d5d5`로 존재부터 확인하고 `b9d0d5d5` 이후를 본다(carrot-ms는 재생성되므로).

## 중간 기록: 2026-11-20 (325차) -- carrot-ms `6c87a29..e1fdfafe` 신규 26건 점검, 전부 제외 확정, 체크포인트 `6c87a29` -> `e1fdfafe`

- 점검 범위: carrot-ms(`happymaj11r/openpilot`) `6c87a29`(`6c87a295ce7eeee36a140b8a97fb8b7f3e27f9df`)..`e1fdfafe`(`e1fdfafe60e090db6bfed66a16b669cfbe18d192`) 신규 26건(ajouatom 20, Hermes Agent 3, kgr·KINGBEAKSUU·MinSik Shin 각 1, git log 표시 기준 2026-11-17~20, `git rev-list --count` 26, `6c87a29`는 `e1fdfafe`의 조상). 점검 시작 때와 스크립트 작성 때 HEAD가 `e1fdfafe`였고 이후 올라갔을 수 있다. 변경 파일 78개를 carrot-ryu `7ac4438` 트리와 대조했다(있음 31, 없음 47). 정적 분석, `git apply --check`는 `706a4daa` 1건만(실패), 실차 검증 미실시. 상세는 WIP.md 325cha.
- 제외 26건: 방향지시등·Kick/SPAS 5건(`6bbfe846` `a3094140` `b67ff9ab` `444fed2d` `6b5d9637`, `hyundai_kick.py`·`spas.py`·`indicator_observer.py`·`manual_turn_indicator.py`·`boundary_indicator.py`가 carrot-ryu에 없고 CAN-FD 경로), Cheddar 내부 모델·Jetson 14건(`3cf7e7a8` `1ed3fbc9` `bf2572f1` `73e85fc7` `350b1f3e` `012046e0` `a4f1a526` `81c16a20` `ccf6eba1` `9eda85c1` `b56e3d94` `38a676b7` `8605c910` `6ee4db8a`, `cheddar_*.py` 없음, `012046e0`은 `driving_supercombo.onnx` 교체, `b56e3d94`는 tinygrad Gather 병합으로 현재 모델에서 문제 미관측), CAN-FD vNAVI 5건(`cfae6f66` `7fa0b829` `4e88cddd` `e4744c5a` `e1fdfafe`, Kia EV4·제네시스 GV80, DH 2015 무관), 크루즈 타이밍 진단 1건(`bcb14d70`, `RuntimeDiagnostics`·`CommandReader`·`AssistantSpeed` 없음), 레이더 1건(`706a4daa`, `git apply --check` 실패, `EnableRadarTracks`=0). 점검 보고에서 `9eda85c1`을 두 분류에 넣은 것을 정정했다(Cheddar 쪽 1건).
- 사용자 결정: "Termux 제외 확정"(점검 보고의 "26건 전부 제외로 확정할까요"에 대한 답으로 26건 전부 제외와 Termux bash 스크립트 요청으로 해석했다). 이식 0건, carrot-ryu 반영 없음. 재검토 조건은 WIP.md 325cha 6항.
- 체크포인트: `6c87a29` -> `e1fdfafe`. 다음 점검은 `git cat-file -t e1fdfafe`로 존재부터 확인하고 `e1fdfafe` 이후를 본다(carrot-ms는 재생성되므로).
- 별도 확인(동기화 항목 아님): carrot-ryu HEAD `7ac4438`까지 코드 커밋 2건(`015ad72`, `7ac4438`)이 devnotes에 기록돼 있지 않다. 상세는 WIP.md 325cha 4항.

## 중간 기록: 2026-11-17 (324차) -- carrot-ms `50a9dd2..6c87a29` 신규 10건 점검, 전부 제외 확정, 체크포인트 `50a9dd2` -> `6c87a29`

- 점검 범위: carrot-ms(`happymaj11r/openpilot`) `50a9dd2`(`50a9dd2ccf1a75a7435450916718e44c2e934cf9`)..`6c87a29`(`6c87a295ce7eeee36a140b8a97fb8b7f3e27f9df`) 신규 10건(전부 ajouatom, git log 표시 기준 2026-11-16~17, `git rev-list --count` 10, `50a9dd2`는 `6c87a29`의 조상). 점검 시작 때와 스크립트 작성 때 HEAD가 `6c87a29`였고 이후 올라갔을 수 있다. 323차 기록의 점검하지 않은 5건(`13d4727` `9791b3c` `5619403` `25dd879` `0d77b23`)을 포함한다. 변경 파일 44개를 carrot-ryu `2bb1e79` 트리와 대조했다(있음 19, 없음 25). 정적 분석, `git apply --check` 미실시, 실차 검증 미실시. 상세는 WIP.md 324cha.
- 제외 10건: 방향지시등 Kick/SPAS 7건(`13d4727` `9791b3c` `a153595` `941a2a0` `ac4644a` `4161db6` `6c87a29`, `hyundai_kick.py`·`voice_indicator.py`·`boundary_indicator.py`·`indicator_observer.py`·`lane_crossing.py`·`stopping.py`가 carrot-ryu에 없고 `carcontroller.py`에 `CanfdBlinkerKick`·`aprk_blinkers` 0건, 설정 키 `CanfdBlinkerKick`·`AutoBlinkerControl` 등 0건, CAN-FD Panda/SPAS2 전용), StopGo 3건(`25dd879` `5619403` `0d77b23`, `25dd879`는 `StopGoLongAssist`·`lead_close_brake`·`stop_go_assist.py`를 제거하는 커밋인데 carrot-ryu에는 처음부터 이 심볼이 0건이라 지울 대상이 없고 323차에서 제외한 (A)와 같은 기능이다, `5619403`은 그 가이드 문구, `0d77b23`은 `test_t_follow.py` 테스트 선택 방식 수정으로 carrot-ryu 테스트는 `update.body[:3]` 그대로이며 carrot-ryu `update()` 본문과 테스트 실행은 확인하지 않았다).
- 사용자 결정: "Termux로 제외"(점검 보고의 "10건 전부 제외로 확정할까요"에 대한 답으로 10건 전부 제외와 Termux bash 스크립트 요청으로 해석했다). 이식 0건, carrot-ryu 반영 없음. 재검토 조건: 방향지시등·Kick 계열은 CAN-FD 또는 Kick 개념을 도입할 때, StopGo 계열은 같은 기능을 포팅할 때.
- 체크포인트: `50a9dd2` -> `6c87a29`. 다음 점검은 `git cat-file -t 6c87a29`로 존재부터 확인하고 `6c87a29` 이후를 본다(carrot-ms는 재생성되므로).
## 중간 기록: 2026-11-16 (323차) -- carrot-ms `4bd6cd7..50a9dd2` 신규 27건 점검, 전부 제외 확정, 체크포인트 `4bd6cd7` -> `50a9dd2`

- 점검 범위: carrot-ms(`happymaj11r/openpilot`) `4bd6cd7`(`4bd6cd7ebc1a813d0efffce891103dcc513589c2`)..`50a9dd2`(`50a9dd2ccf1a75a7435450916718e44c2e934cf9`) 신규 27건(2026-11-14~16, `git rev-list --count` 27, `4bd6cd7`은 `50a9dd2`의 조상이고 `50a9dd2`는 HEAD의 조상). 점검 시작 때 HEAD가 `50a9dd2`였고 기록 시점 HEAD는 `0d77b23`(`0d77b23366b05c9ee36929c0b4c0f7163f8baa02`, `50a9dd2` 뒤 5건, 점검하지 않았다). 변경 파일을 carrot-ryu `2bb1e79` 트리와 대조했고 `25e3b93`의 `long_mpc.py`·`longitudinal_planner.py`·`carrot_functions.py`·`params_keys.h`·설정 JSON, `panda.cc`, `launch_chffrplus.sh`·`build.py`에만 `git apply --check`를 돌렸다(앞 대화 사본 기준). 정적 분석, 실차 검증 미실시. 상세는 WIP.md 323cha.
- 제외 27건: Jetson/Jetlink(SD·NVMe 설치, 연결 진단) 13건(`f219f63` `3dd974b` `2ea175b` `b974b33` `0254413` `4730bbb` `94af41c` `766d193` `db86972` `487fc06` `c7970fa` `26b80f6` `8c610ea`, `tools/jetlink/*`·`modeld/jetlink/*`·`jetlink_status.py`가 carrot-ryu에 없음), 방향지시등·B1 BLE 5건(`d1e8aa7` `1b608f9` `370f9f0` `3b8c13d` `6927c53`, `indicator_observer.py`·`boundary_indicator.py`·`bluetooth/`가 carrot-ryu에 없음), 레이더 앞차 1건(`4610944`, `source == "frontRadar"` 조건인데 기기는 `EnableRadarTracks` 0이라 작동하지 않고 `git apply --check`도 실패), 웹 모델 선택 UI 1건(`49e3210`, eGPU/Jetlink 모델 라이브러리 화면이고 `model_library.js`가 carrot-ryu에 없음), 클라우드·C3 모뎀 3건(`01d0846` `591b465` `8070da9`, 모뎀 변경은 `device_type == "tici"` 전용인데 HANDOFF의 로그 기록은 tizi, 클라우드 서비스 기본 꺼짐은 요청한 적 없는 정책 변경), CAN-FD PR580 3건(`25e3b93` `86c6787` `d349ce8`, CAN-FD·패들·CCNC 클러스터 전용이고 레이더 방패 로직은 `frontRadar` 전용, 예외 (A)~(C)는 아래), 모델셀렉터 미러 1건(`50a9dd2`, Kick은 `25e3b93`이 도입하는 개념이고 `hyundai_kick.py`와 `KICK_CARS`가 carrot-ryu에 없어 미러만 넣으면 구형 엔진 시작 때 `ImportError`·`TypeError` 가능성, 코드 읽기 추정).
- 예외 (A)~(C)(전부 `25e3b93` 안): (A) `StopGoLongAssist`(기본 0 옵트인, 정지 접근 제동 보강·정차 후 출발 보조·근접 제동 TF·적신호 저속 접근 유지 `stop_hold`, 5개 파일이 `git apply --check` 실패, `BrakingGapState` 대 `LeadComfortState`라 수동 포팅과 `cl_sim` 검증·`params_keys.h` 등록이 필요하고 근거가 업스트림 재생뿐), (B) `panda.cc` 디버그 읽기 제한 3줄(깨끗이 적용되나 근거가 TUCSON CAN-FD의 panda SILENT, 우리 로그에 panda 폴트 없음), (C) 빌드 중단 복구 마커(`launch_chffrplus.sh`·`build.py`, carrot-ryu `build.py`는 `427bc8c`로 달라 launch 쪽 hunk 실패, 관측된 문제 없음).
- 사용자 결정: "모두 제외 확정 기록"(보고의 질문 "27건 전부 제외로 확정해 체크포인트를 올릴지, (A)를 포팅 후보로 남길지"에 대한 답이라 (A)~(C) 포함 27건 전부 제외로 해석했고, (A)~(C)를 따로 말하지는 않았다). 이식 0건, carrot-ryu 반영 없음. 재검토 조건: (A)는 새 로그에서 정차 간격과 앞차 출발 후 지연이 계속될 때, (B)는 panda SILENT이 관측될 때, (C)는 전원이 끊긴 빌드의 문제가 관측될 때. Jetson/Jetlink·방향지시등·CAN-FD 계열은 그 기능을 도입하면 다시 본다.
- 체크포인트: `4bd6cd7` -> `50a9dd2`. 다음 점검은 `git cat-file -t 50a9dd2`로 존재부터 확인하고 `50a9dd2` 이후를 본다(carrot-ms는 재생성되므로).
## 중간 기록: 2026-11-13 (320차) -- carrot-ms `6ab0ca9..4bd6cd7` 신규 12건 점검, 전부 제외 확정, 체크포인트 `6ab0ca9` -> `4bd6cd7`

- 점검 범위: carrot-ms(`happymaj11r/openpilot`) HEAD `4bd6cd7`(`4bd6cd7ebc1a813d0efffce891103dcc513589c2`). `6ab0ca9`는 존재했고 조상이다(`git cat-file -t`, `git merge-base --is-ancestor`). `6ab0ca9..4bd6cd7` 신규 12건(전부 ajouatom, 2026-11-12). 변경 파일 28개를 carrot-ryu `2bb1e79` 트리(5,470개)와 대조했고 공용 3개 파일(`AGENTS.md`, `docs/user/en/carrot-web.md` 등)의 diff만 본문을 읽었다. 나머지는 파일 목록과 제목 기준이다. 정적 분석, `git apply --check` 미실시, 실차 검증 미실시. 상세는 WIP.md 320cha.
- 제외 12건: Super 전원 모드 자동 설정·검증 4건(`01a7e75`, `44b0563`, `57a8256`, `2112371`), SD 첫 부팅 Super 펌웨어 자동 설치·이미지 검증 4건(`acce122`, `e892d25`, `a30391b`, `15d3763`), Windows 설치기·펌웨어 진단 게시 1건(`22aea48`), 문서·AGENTS 기록 3건(`e5f075f`, `ae8b79c`, `4bd6cd7`). 근거: 변경 파일 28개 중 25개가 carrot-ryu에 없고(`tools/jetlink/*`, `modeld/jetlink/*`, `docs/jetlink_*`, jetson-sd-image 워크플로), 있는 3개는 Jetson 안내·기록 추가뿐이다.
- 사용자 결정: "제외 확정.termux"(12건 전부 제외, 체크포인트 이동). 이식 0건, carrot-ryu 반영 없음. Jetson/Jetlink 계열을 도입하면 다시 본다.
- 체크포인트: `6ab0ca9` -> `4bd6cd7`. 점검 시작 때 HEAD가 `4bd6cd7`였고 이후 올라갔을 수 있다. 다음 점검은 `git cat-file -t 4bd6cd7`로 존재부터 확인하고 `4bd6cd7` 이후를 본다(carrot-ms는 재생성되므로).
## 중간 기록: 2026-11-12 (319차) -- carrot-ms `9dc26ad..6ab0ca9` 신규 2건 점검, 전부 제외, 체크포인트 `9dc26ad` -> `6ab0ca9`

- 점검 범위: carrot-ms(`happymaj11r/openpilot`) HEAD `6ab0ca9`(`6ab0ca9fb38a2b458d75f63daed159ce6d1ebe69`). `9dc26ad`는 존재했고 조상이다(`git cat-file -t`, `git merge-base --is-ancestor`). 점검 전에 note HEAD `7c6fa06`(부모 `332b718`, 318cha 반영)과 HANDOFF 체크포인트 `9dc26ad`를 확인했다. `9dc26ad..6ab0ca9` 신규 2건(2026-11-11, ajouatom 1, jixiexiaoge 1). 변경 파일을 carrot-ryu `2bb1e79` 트리(5,470개)와 `git ls-tree`로 대조했고 `84841eb`의 `values.py`·`longcontrol.py`, `6ab0ca9`의 `interface.py`·`params_keys.h` diff는 본문을 읽었다. 나머지는 파일 목록과 제목 기준이다. 정적 분석, `git apply --check` 미실시, 실차 검증 미실시. 이 점검에서는 지침 문서를 다시 읽지 않았다. 상세는 WIP.md 319cha.
- 제외 2건: `84841eb`(Ray Comma Pedal 속도 PID 게인, carrot-ryu에 `comma_pedal.md`·`pedal_interceptor.py`·`get_pedal_interceptor_params` 없음, Ray EV 전용이나 `longcontrol.py`의 Hyundai 고정 튜닝 분기를 바꿈), `6ab0ca9`(Tesla 자동 속도 휠 옵트인, carrot-ryu `params_keys.h`에 Tesla 키 0건).
- 사용자 결정: 제외 제안에 "파워쉘"로만 답했고 Claude가 이를 제외 제안을 진행하라는 뜻으로 해석했다(제외에 대한 별도 답 없음). 이식 0건, carrot-ryu 반영 없음. Ray EV 페달이나 Tesla를 도입하면 다시 본다.
- 체크포인트: `9dc26ad` -> `6ab0ca9`. 점검 시작 때 HEAD가 `6ab0ca9`였고 이후 올라갔을 수 있다. 다음 점검은 `git cat-file -t 6ab0ca9`로 존재부터 확인하고 `6ab0ca9` 이후를 본다(carrot-ms는 재생성되므로).
## 중간 기록: 2026-11-11 (318차) -- carrot-ms `f69062b..9dc26ad` 신규 13건 점검, 전부 제외 확정, 체크포인트 `f69062b` -> `9dc26ad`

- 점검 범위: carrot-ms(`happymaj11r/openpilot`) HEAD `9dc26ad`(`9dc26ad05fc41f266efdfed9df2d44e8cec2e8f5`). `f69062b`는 존재했고 조상이다(`git cat-file -t`, `git merge-base --is-ancestor`). `f69062b..9dc26ad` 신규 13건(전부 ajouatom, 2026-11-10~11). 변경 파일을 carrot-ryu `2bb1e79` 트리(5,470개)와 `git ls-tree`로 대조했고 `bb2518f`의 공용 파일 4개, `ceeaf2b`의 `hyundaicanfd.py`와 설계 문서 앞부분은 본문을 읽었다. 나머지는 파일 목록과 제목 기준이다. 정적 분석, `git apply --check` 미실시, 실차 검증 미실시. 상세는 WIP.md 318cha.
- 제외 13건: 방향지시등 자동·모델 표시 2건(`bb2518f`, `aaa4a02`, 전제 `indicator_observer.py`·`tesla_turn_signals.py`·`boundary_indicator`·`model_indicator`가 carrot-ryu에 없고 `cruiseCancelState`도 없음, `car.capnp` 변경으로 재빌드 필요), CAN-FD 최종 정차 1건(`ceeaf2b`, carrot-ryu에 `stop_controller`·`apply_canfd_stopping` 없음), Casper·Ray EV 조사 문서 4건(`b789b62`, `3c5b170`, `55b3980`, `e864301`), Jetson/Jetlink 진단·배포 6건(`66ecab7`, `60dc0fb`, `fb9a78a`, `d6ff8f6`, `cf177cd`, `9dc26ad`, `tools/jetlink/*`·`modeld/jetlink/*` 없음).
- 사용자 결정: "전부제외"(13건 전부 제외, 체크포인트 이동). 이식 0건, carrot-ryu 반영 없음. Jetson/지시등 계열을 도입하면 해당 건들을, CAN-FD 차량을 다루게 되면 `ceeaf2b`를 다시 본다.
- 체크포인트: `f69062b` -> `9dc26ad`. 점검 시작 때 HEAD가 `9dc26ad`였고 이후 올라갔을 수 있다. 다음 점검은 `git cat-file -t 9dc26ad`로 존재부터 확인하고 `9dc26ad` 이후를 본다(carrot-ms는 재생성되므로).
## 중간 기록: 2026-11-10 (317차) -- carrot-ms `2545c15b..f69062b` 신규 4건 점검, 전부 제외 확정, 체크포인트 `2545c15b` -> `f69062b`

- 점검 범위: carrot-ms(`happymaj11r/openpilot`) HEAD `f69062b`(`f69062beaed14edccff8bb2549b21918ef731acd`, 2026-11-09 21:44 KST). `2545c15b`는 존재했고 조상이다(`git cat-file -t`, `git merge-base --is-ancestor`). `2545c15b..f69062b` 신규 4건(ajouatom 3, young 1, 2026-11-09). 변경 파일을 carrot-ryu `2bb1e79` 트리와 `git cat-file -e`로 대조했고 `42e2290`의 `controlsd.py`, `e30bd3c`의 `tools/__init__.py`, `92b5f4c`의 공용 파일 5개, `f69062b`의 설정·문서 diff는 본문을 읽었다. 정적 분석, `git apply --check` 미실시, 실차 검증 미실시. 상세는 WIP.md 317cha.
- 제외 4건: `42e2290`(controlsd publish 크래시 수정, carrot-ryu `controlsd.py`에 `signalStopObject` 호출부가 없어 같은 버그 없음), `e30bd3c`(Bluetooth import 경로, carrot-ryu에 `selfdrive/carrot/bluetooth/` 없음), `92b5f4c`(full GC·private dirty 메모리 rlog 진단, carrot-ryu에 `memory_trace.py`·`proclog_smaps.py`·`SmapsSampler`·`memPssMonoTime @20` 없음, 진단 전용), `f69062b`(외부 HUD P/R 기어 화면, EV6 제원·날씨 조회, 302차 "hud를 안씀" 결정과 같은 범위).
- 사용자 결정: "제외 확정"(4건 전부 제외, 체크포인트 이동). 이식 0건, carrot-ryu 반영 없음. 외부 HUD를 다시 쓰면 `f69062b`를, 프로세스 메모리 증가가 관측되면 `92b5f4c`를 다시 본다.
- 체크포인트: `2545c15b` -> `f69062b`. 점검 시작 때 HEAD가 `f69062b`였고 이후 올라갔을 수 있다. 다음 점검은 `git cat-file -t f69062b`로 존재부터 확인하고 `f69062b` 이후를 본다(carrot-ms는 재생성되므로).

## 중간 기록: 2026-11-09 (316차) -- carrot-ms `00fd31c..2545c15b` 신규 35건 점검, 전부 제외 확정, 체크포인트 `00fd31c` -> `2545c15b`

- 점검 범위: carrot-ms(`happymaj11r/openpilot`) HEAD `2545c15b`(`2545c15b923984b560766b3d6e2895eff2108722`, 2026-11-09). `00fd31c`는 존재했고 조상이다. `00fd31c..2545c15b` 신규 35건(2026-11-07~11-09, 315차에서 `git ls-remote`로만 본 앞 16건 `00fd31c..533758b3` 포함). 변경 파일을 carrot-ryu `2bb1e79` 트리와 `git ls-tree`로 대조했고 `194b8ea6`, `0e4e5853`의 `long_mpc.py`·`longitudinal_planner.py`(앞부분), `53f351f5`의 `vehicle_faults.py`와 호출부 diff는 본문을 읽었다. 나머지는 파일 목록과 제목 기준이다. 정적 분석, `git apply --check` 미실시, 실차 검증 미실시. 상세는 WIP.md 316cha.
- 제외 35건 요약: CarrotAssist 17건, 음성 차선변경·방향지시등(Ioniq 5 PE/Jetlink) 4건(`c34fff19`, `4f24cf8e`, `533758b3`, `eadaa826`), 수동 방향지시등 opt-in 3건(`76ec0310`, `2a705ef4`, `27d43f1e`), Tesla 4건(`0e4e5853`, `c98eaed2`, `a86bcf02`, `bbfde637`), 모델셀렉터 미러 3건(`86fc8d58`, `05bfcf06`, `eb28ffa5`, `modeld.py`가 음성 지시등·Tesla 입력을 받지 않아 불일치), VW Golf `194b8ea6`, CAN-FD·Casper 3건(`53f351f5`, `ce5a025b`, `2545c15b`). 커밋별 목록은 WIP.md 316cha.
- 사용자 결정: "제외 확정"(35건 전부 제외, 체크포인트 이동). 이식 0건, carrot-ryu 반영 없음. 보류 후보 `pandaCanFault`(`53f351f5` 안의 범용 Panda CAN 오류 즉시 해제)는 관측된 문제가 없어 제외했고, Panda CAN 오류가 로그에서 관측되면 다시 본다.
- 체크포인트: `00fd31c` -> `2545c15b`. 다음 점검은 `git cat-file -t 2545c15b`로 존재부터 확인하고 `2545c15b` 이후를 본다(carrot-ms는 재생성되므로).

## 중간 기록: 2026-11-08 (315차) -- carrot-ms `8155cf1..00fd31c` 신규 77건 점검, 전부 제외 확정, 체크포인트 `8155cf1` -> `00fd31c`

- 점검 범위: carrot-ms(`happymaj11r/openpilot`) HEAD `00fd31c`(`00fd31ccf4794aaf0152be7f49375b52753877bf`, 2026-11-06). `8155cf1`은 존재했다(`git cat-file -t` = commit). `8155cf1..00fd31c` 신규 77건(2026-10-26~11-06). 변경 파일을 carrot-ryu `2bb1e79` 트리(5,470개 파일)와 대조했고 `af118b33`, `5f156971`, `a0572da8`, `db6a1ff7`(modeld 쪽), `f5baed5c`(`cruise.py` 앞부분), `94e6e9ad`, `7c127331`(설정 json)은 diff 본문을, `62a10da5`는 메시지와 적용 검사를 읽었다. 나머지는 파일 목록과 커밋 제목 기준이다. 정적 분석, 실차 검증 미실시. 상세는 WIP.md 315cha.
- 제외 77건 요약: Jetson/CANable/B1 BLE/eGPU/Light speed/USB/C4 S3 29건, CarrotAssist(ChatGPT 음성·OAuth·안드로이드) 25건, Comma Pedal / Kia Ray EV 11건, CAN-FD·CameraSCC·ALT2 3건(`c5262114`, `94e6e9ad`, `390e7793`), Hermes Agent linear sync 복구 4건(`daa8fcd`, `2f5fd89`, `62a10da`, `305833b`), Mapbox 임시 지오코딩 2건(`a9ac52e`, `7e25eda`), 레이더 2건(`af118b3`은 `EnableRadarTracks <= 0`이면 입력을 그대로 반환해 작동 안 함, `5f156971`은 코너 레이더 전제), 모델셀렉터 미러 `a0572da`(CarrotAssist의 `DesireHelper` 인자 변경이 전제). 커밋별 목록은 WIP.md 315cha.
- 사용자 결정: "제외승인"(77건 전부 제외, 체크포인트 이동). 이식 0건, carrot-ryu 반영 없음. `EnableRadarTracks`를 0이 아닌 값으로 바꾸면 `af118b33`과 `5f156971`을, UI 한글 폰트 문제가 확인되면 `62a10da5`를 다시 본다.
- 체크포인트: `8155cf1` -> `00fd31c`. 점검 뒤 `git ls-remote`로 carrot-ms HEAD가 `533758b`로 올라간 것(`00fd31c..533758b` 신규 16건)만 확인했고 점검하지 않았다. 다음 점검은 `git cat-file -t 00fd31c`로 존재부터 확인하고 `00fd31c` 이후를 본다(carrot-ms는 재생성되므로).

## 중간 기록: 2026-11-03 (314차 후속) -- `c3c9cc9`+`8155cf1` 이식 원복, 아카이브 `carrot-ryu-v4`

- 314차에서 이식한 `c3c9cc9`+`8155cf1`(carrot-ryu `d797221`)을 사용자 지시("원복하고 ryu-v4로 저장")로 되돌렸다. `carrot-ryu` HEAD = `2bb1e79`(`2bb1e79d439e1cc9af08e68d42b822e5d759df89`, `d797221`의 revert, 트리가 `d312547`과 같음)이고 `carrot-ryu-v4`가 같은 SHA를 가리킨다(GitHub에서 SHA 고정으로 재확인).
- 결과적으로 `d878b51..8155cf1` 36건의 carrot-ryu 반영은 0건이다(이식 2건은 원복, 제외 34건 그대로). 체크포인트는 `8155cf1` 그대로다. 원복 사유는 확인하지 못했다. 상세는 WIP.md 314cha 후속.
- carrot-ms HEAD가 `5f15697`까지 올라간 것을 `git ls-remote`로만 확인했고 점검하지 않았다.

## 중간 기록: 2026-11-03 (314차) -- carrot-ms `d878b51..8155cf1` 신규 36건 점검, 이식 2건·제외 34건 확정, 체크포인트 `d878b51` -> `8155cf1`

- 점검 범위: carrot-ms(`happymaj11r/openpilot`) HEAD `8155cf1`(`8155cf188872494b868ad7ddf8631112b09082c3`). 체크포인트 `d878b51`은 commit이고 조상이다. `d878b51..89529f8` 30건(ajouatom 2026-10-30~11-01, Hermes Agent 4건 포함)을 먼저 점검했고, 같은 세션에서 `89529f8..8155cf1` 6건(ajouatom 5, Hermes Agent 1)을 추가 점검했다.
- 이식 2건: `c3c9cc9`(modeld action-head 곡률 변환 저속 하한 1.0 -> 2.5 m/s)와 `8155cf1`(모델셀렉터 baseline 미러 1줄) -> carrot-ryu `d797221`(`d79722106236c28552c8bfcbce711cf2d59c65d9`, 부모 `d312547`), `modeld.py`와 `modeld.py.baseline` 각 +1 -1. 테스트 `test_action_curvature.py`, CI yaml, AGENTS.md는 이식하지 않았다. 효과는 `'action'` 출력 모델에서 9km/h 아래에만 해당하며 사용 모델 여부는 미확인, 실차 검증 미실시.
- 제외 34건(사용자 확정): 방향지시등 자동·수동 계열 16(`4417d93`, `5608646`, `193942d`, `3b655e9`, `6168b02`, `348fc87`, `9ca2396`, `b0d6eb7`, `6636e89`, `3207b7f`, `a6e83a3`, `1d34ba3`, `cfd8a92`, `8d57a0d`, `746f0b2`, `89529f8`), 모델셀렉터 미러 4(`f386595`, `554cb48`, `c0b861e`, `02f9ed1`), 표시등 HUD 런타임 고정 3(`e0b2585`, `10c25db`, `d282ca9`), Light speed 모델 5(`002c942`, `5984934`, `223c80a`, `5f485e8`, `d85bf9f`), eGPU 2(`593a0b2`, `7fe334d`), TBT/ATC 4(`2d1a2a4`, `66c5dc6`, `aba1690`, `30e607b`).
- 사유: 지시등·TBT/ATC 계열은 Ioniq 5 PE Jetson USB2CAN 경로(`AutoBlinkerControl` 1/2)가 전제이고 carrot-ryu에 `tools/jetlink/*`, `selfdrive/carrot/bluetooth/`, `boundary_indicator.py`, `indicator_observer.py`, `rear_gap.py`, `lane_line_time.py`, `indicator_display.py`, `AutoTurnControl*` 키가 없다. 미러 4건은 `modeld.py` 변경의 복사본이라 본체를 제외하면 필요 없다(원본 짝은 제목과 시각으로 맞춘 것). Light speed와 eGPU는 eGPU/Jetson 전제(내 차량에서 쓰지 않는다는 이전 회차 전제, 기기 미확인). 상세는 WIP.md 314cha.
- 읽은 범위: 36건 전체 목록과 numstat, 공용 파일 diff 본문 일부(`desire_helper.py`, hyundai `carstate.py`, `precompiled_model.py`, `precompiled_worker.py`, `egpu_model.js`, HUD 렌더러 2개, `c3c9cc9`의 `modeld.py`와 테스트, `aba1690`의 `params_keys.h`와 설정). 첫 구간 `modeld.py` diff 본문, Jetlink 신규 파일 본문, Light speed 문서, 두 번째 구간 문서와 Jetlink 테스트 본문은 읽지 않았고 `git apply --check`는 하지 않았다. 정적 분석, 실차 검증 미실시.
- 체크포인트: `d878b51` -> `8155cf1`. 다음 점검은 `git cat-file -t 8155cf1`로 존재부터 확인하고 `8155cf1` 이후를 본다(carrot-ms는 재생성되므로).

## 중간 기록: 2026-10-29 (313차) -- carrot-ms `9b5e12f..d878b51` 신규 10건 점검, 3건 이식(carrot-ryu `7ff0004`, `d312547`), 7건 제외 확정, 체크포인트 `9b5e12f` -> `d878b51`

- 점검 범위: carrot-ms(`happymaj11r/openpilot`) HEAD `d878b51`(`d878b51e10576f5903e5d9f9cdddf892957201f6`, 2026-10-29). 체크포인트 `9b5e12f` 이후 신규 10건.
- 이식 3건(carrot-ryu 2커밋): `43182b1`(GPS 재시작을 spawn으로, 2026-10-26) -> carrot-ryu `7ff0004`(3개 파일 +14 -10). `0131669`와 `d878b51`(무게중심 비율 `CenterToFrontRatio`, 둘 다 2026-10-29)은 `d878b51` 최종 형태로 합쳐 carrot-ryu `d312547`(18개 파일 +384 -32). 폐기된 스위치 마이그레이션과 `lane_model_speed` 테스트는 이식하지 않았다. `log.capnp` 필드가 추가돼 기기에서 재빌드가 필요하다.
- 제외 7건(사용자 "확정"): `73fce49`(문서), `1b34d6e`(CI, 문서), `57b1511`(CI), `5051093`(Tesla 자동 깜박이 미러, 이식 대상 인자와 필드가 carrot-ryu에 없음), `379225b`(ATC 모드 4 토글, carrot-ryu는 모드 3까지), `694d24c`(DM2 정차 중 일시정지 문서, carrot-ryu에 `dm2d.py` 없음), `e7d9e53`(352개 파일을 모은 Tesla, CAN-FD, eGPU NAV, Jetlink 묶음). `694d24c`는 DM2 스택 도입 여부가 열린 항목으로 남았다.
- 읽은 범위: 코드와 diff를 읽은 정적 확인이며 실행하지 않았다. `e7d9e53`의 jetlink, third_party, 테스트, docs는 경로와 제목으로 분류했고, 모드 4 흔적 grep은 시간 초과였다. 실차 검증: 미실시.
- 체크포인트: `9b5e12f` -> `d878b51`. 다음 점검은 `git cat-file -t d878b51`로 존재부터 확인하고 `d878b51` 이후를 본다(carrot-ms는 재생성되므로).

## 중간 기록: 2026-10-25 (312차) -- carrot-ms `632e8bc..9b5e12f` 신규 46건 점검, 전부 제외 확정, 체크포인트 `632e8bc` -> `9b5e12f`

- 점검 범위: carrot-ms(`happymaj11r/openpilot`) HEAD `9b5e12f`(`9b5e12fe53067f55eda2e8e8a00def654b11d403`, 2026-10-24). `632e8bc`는 존재했다(`git cat-file -t` = commit). `632e8bc..9b5e12f` 신규 46건(ajouatom, 2026-10-20~24). 변경 파일을 carrot-ryu `5339d98` 트리(5,468개 파일)와 대조했고 `fd834a3`, `e70a357`, `822f9b3`, `4e5d9d4`의 modeld 3개 파일, `5fb1021`의 앞부분은 diff 본문을 읽었다. 나머지는 파일 목록과 커밋 제목 기준이다. 정적 분석, 실차 검증 미실시. 상세는 WIP.md 312cha.
- 제외 46건 요약: Jetlink/Jetson USB·NAV 코드 20건(파일이 carrot-ryu에 없음) + 모델셀렉터 미러 `2d279e8`, 문서 전용 17건, CI 전용 3건, `fd834a3`(CAN-FD 전용), `822f9b3`(`peak_metric`은 Jetlink 데몬만 사용), `b297075`(HUD 인코더 옵션, 302cha "hud를 안씀"), `5fb1021`(카메라 BSD 기본 꺼짐 + 7711 텔레메트리 축소, `ShareData` 사용 여부 미확인), `e70a357`(UI 종료 시 EGL 이미지 해제, Jetson C4 관측이 근거, C3 증상 없음으로 최소 변경 원칙 적용). 커밋별 사유는 WIP.md 312cha.
- 사용자 결정: "제외"(전체 46건, 체크포인트 이동). 이식 0건, carrot-ryu 반영 없음. `ShareData`를 쓰는 것으로 밝혀지면 `5fb1021`, UI 재시작 뒤 메모리 누적이 확인되면 `e70a357`을 다시 본다.
- 체크포인트: `632e8bc` -> `9b5e12f`. 다음 점검은 `git cat-file -t 9b5e12f`로 존재부터 확인하고 `9b5e12f` 이후를 본다(carrot-ms는 재생성되므로).

## 중간 기록: 2026-10-20 (308차) -- 307차 뒤 6건 제외 확정, 체크포인트 `2353af8` -> `632e8bc`

- 사용자가 307차 뒤 6건(`2a10514`, `85fc0b9`, `bf36c99`, `d71f258`, `1317b2f`, `632e8bc`)을 "6건 제외 확정"으로 답했다. 제외 사유와 읽은 범위는 아래 307차 항목 그대로다(새 분석 없음). carrot-ryu 반영 없음, 코드 변경 없음. 상세는 WIP.md 308cha.
- 확정 전에 `git ls-remote`로 carrot-ms HEAD를 다시 확인했고 여전히 `632e8bc`(`632e8bc84223fa79ebe9f5b7543c27cc7cc3e0d4`)였다(새 커밋 없음). 307차에 "승인"으로 확정된 앞 3건(`37af1fb`, `0e8e9bc`, `2353af8`)과 합쳐 `12da1a1..632e8bc` 9건 전부 제외 확정이다.
- 체크포인트: `2353af8` -> `632e8bc`. 다음 점검은 `git cat-file -t 632e8bc`로 존재부터 확인하고 `632e8bc` 이후를 본다(carrot-ms는 재생성되므로). `2353af8`의 한 줄 방어 변환 이식은 하지 않았고 사용자도 요청하지 않았다.

## 중간 기록: 2026-10-20 (307차) -- carrot-ms `12da1a1` 이후 신규 9건 점검, 제외 제안 9건(앞 3건 사용자 승인), 체크포인트 `12da1a1` -> `2353af8`

- 점검 범위: carrot-ms(`happymaj11r/openpilot`) 점검 시작 때 HEAD `2353af8`(`2353af89926417fe3f51f4a81c5c9a7180f6a94c`, 2026-10-19 19:27 KST). `12da1a1`은 조상이고 `12da1a1..2353af8` 신규 3건이다(`git cat-file -t 12da1a1`로 존재 확인). 승인을 받은 뒤 `git ls-remote`를 다시 하니 HEAD가 `632e8bc`(2026-10-20 13:32 KST)로 올라와 있었고 `2353af8..632e8bc` 6건이 더 있었다(ajouatom 6건, `2353af8`은 조상). 총 9건이다. 상세는 WIP.md 307cha.
- 사용자 승인의 범위: 앞 3건(`37af1fb`, `0e8e9bc`, `2353af8`)을 제외로 제안하고 "devnotes 기록 + 체크포인트 `12da1a1` -> `2353af8`" 또는 `2353af8`만 한 줄 방어 변환으로 이식하는 두 갈래를 물었는데 사용자는 "승인"만 답했다. 첫 갈래(제외 기록)로 해석했고 `2353af8` 이식은 하지 않았다(해석이 틀렸으면 알려 달라고 보고서에 적음). 뒤 6건은 승인 뒤에 분석한 것이라 사용자 확정 전이다. 그래서 체크포인트는 `2353af8`까지만 올리고 뒤 6건은 "점검했고 제외 제안, 사용자 확정 대기"로 둔다.
- 앞 3건(제외, 사용자 승인):
  - `37af1fb`(2026-10-19, 온로드 DM 카메라 창을 진주색 눈 애니메이션으로 교체, UI 6개 파일 +375/-207): 바꾸는 `selfdrive/ui/dm_preview.py`, `ui/onroad/driver_preview.py`가 carrot-ryu `5339d98`에 없다(raw 404). 기기 `DisableDM = 2`는 208cha에 사용자가 의도한 설정이라고 확인함.
  - `0e8e9bc`(2026-10-19, 신호보조의 정차 적색 기억을 5 km/h 초과 시 해제, 12개 파일 +226/-11): 고치는 `signal_assist.py`, `signal_start_guard.py`가 carrot-ryu에 없고 `carrot_settings.json`에 `SignalAssistMode`가 0건, `carrot_functions.py`에 `signal_assist`/`signal_start_guard`/`_signal_stop_owned`가 0건이다. 270cha에 제외로 확정한 신호등 정지 준비 계열의 후속이다.
  - `2353af8`(2026-10-19, Mapbox 안내 `allManeuvers` 거리를 `float()`로 변환, 4개 파일 +106/-1): 증상은 carrot-ms nav 브랜치의 `np.cumsum`이 만든 `numpy.float64`를 cereal list-of-struct 변환이 거부하는 것이다. carrot-ryu `navd.py`는 같은 자리에 일반 `sum`을 쓰고 `cumsum`이 없으며 `distance_along_geometry`(`helpers.py`)도 `0.0`에서 시작하는 합과 `Coordinate.distance_to`의 합이다. 작성자도 wip 쪽은 변환 전에 재현되지 않았다고 문서에 적었다. `Coordinate.distance_to`가 일반 float를 돌려주는지는 파일을 못 받아(`common/mapbox_utils.py` 404) 확인하지 못했으므로 "carrot-ryu에서 재현되지 않는다"는 코드 읽기에 의한 추정이다. 이식하려면 `navd.py` 277행 부근 `maneuver = {'distance': distance_to_maneuver}`를 `float(...)`로 한 줄 바꾸고 테스트를 추가하면 된다(하지 않음).
- 뒤 6건(제외 제안, 사용자 확정 전):
  - `2a10514`(2026-10-20 11:36, ESP32-S3 디스플레이 지원 제거와 Jetson USB 패널 유지, 삭제 다수 + `cluster_h264_pipeline.py` 4줄, `main.py` 33, `cluster_autorun.py` 77, `viewer.py` 43 등): 삭제 대상 `cluster_wifi_display.py`, `cluster_wifi_protocol.py`, `tools/esp32s3_display/`가 carrot-ryu에 없다(404). 공용 파일 `cluster_h264_pipeline.py`, `cluster/main.py`, `cluster_autorun.py`, `tools/carrot_route_vault/viewer.py`, `test_cluster_autorun.py`는 carrot-ryu에서 wifi/esp32/jetson/jetlink/cluster_wifi 계열이 0건이라 hunk 적용 대상이 없다. `test_cluster_gc_lifecycle.py`, `test_cluster_retry_logging.py`는 carrot-ryu에 없다(404). `cluster_h264_pipeline.py`의 두 줄은 오류 문구("S3 ..." -> "Display ...")만 바꾸는 것이고 carrot-ryu 파일에 그 문구가 있는지는 보지 않았다. 302차 제외(S3 Wi-Fi HUD 7건)의 마무리 커밋이다.
  - `85fc0b9`(2026-10-20 11:44, S3 퇴역과 브랜치별 Jetson 런타임 기록): 문서와 `carrot_settings.json` 6줄(HUD 설명 문구, carrot-nav Jetson 안내), `docs/user/{en,ko}/settings.md` 2줄이다. 문구만이고 기능 변경이 없다.
  - `bf36c99`(2026-10-20 11:12, `test_cluster_scene.py`를 기기 신호 설정에서 분리): 테스트에 `openpilot.selfdrive.carrot.signal_display.display_requested`를 monkeypatch하는 줄을 넣는다. carrot-ryu에 `signal_display.py`가 없어(404) 이식하면 대상이 없는 monkeypatch가 될 것이다(추정, 실행하지 않음).
  - `d71f258`, `1317b2f`, `632e8bc`(2026-10-20 12:40, 13:18, 13:32): carrot-nav Jetson 하드웨어/N16 배포/업데이트 정책 문서(`AGENTS.md`, `docs/jetson_*`, `docs/INSTALL-WINDOWS-KO.md`, `docs/jetlink_updates.md`)만이고 코드 변경이 없다(stat만 봤다).
- 읽은 범위: 9건 모두 커밋 메시지와 `git show --stat`, 앞 3건은 diff 본문(`0e8e9bc`는 5개 코드 파일과 설정 JSON, `2353af8`는 `navd.py`와 문서), `2a10514`는 설정 JSON과 `cluster_h264_pipeline.py` hunk만, `bf36c99`는 diff 전체, `85fc0b9`는 설정 JSON hunk, 문서 3건과 `2a10514`의 삭제 목록(펌웨어, 테스트, 문서)은 stat만. 실차 검증: 미실시.
- 체크포인트: `12da1a1` -> `2353af8`(앞 3건 확정). 뒤 6건(`2a10514`, `85fc0b9`, `bf36c99`, `d71f258`, `1317b2f`, `632e8bc`)은 사용자가 제외로 확정하면 체크포인트를 `632e8bc`로 올린다. 다음 점검은 `git cat-file -t 2353af8`로 존재부터 확인하고 `2353af8` 이후를 본다(carrot-ms는 재생성되므로).

## 중간 기록: 2026-10-19 (302차) -- carrot-ms `b82f4a8..12da1a1` 신규 20건 점검, 전체 제외 확정, 체크포인트 `b82f4a8` -> `12da1a1`

- 점검 범위: carrot-ms HEAD `12da1a1`(`12da1a10ce32c61a653a3c4f8b371e04bbaa1940`, 2026-10-19 13:09 KST, depth 60 blobless fetch), `b82f4a8`은 조상이고 `b82f4a8..12da1a1` 신규 20건(ajouatom 19건, Hermes Agent 1건). 사용자가 "hud를 안씀. 모두 제외"로 답했다. carrot-ryu 반영 없음, 코드 변경 없음. 상세는 WIP.md 302cha.
- 제외 사유 공통: carrot-ryu `007d9b9`에 해당 기능이 없거나(신호등, S3 Wi-Fi HUD, Jetlink, eGPU 대기 shadow, 차량 CAN GPS), 사용자가 HUD를 쓰지 않는다고 답했다. 기기 `ClusterHud` 값은 직접 확인하지 않았다(사용자 진술).
- 신호등 4건: `bfef002`(2026-10-17, 보조 적색 veto 중 기존 리드 인계 존중), `34b37fd`(리드 추종 중 신호 알림 억제), `bac7977`(녹화 주행 기반 중앙 신호 선택 실험, 도구와 문서), `cd05c4c`(신호 인식 실패 진단 문서). 제외 근거: carrot-ryu `carrot_functions.py`에 `start_guard`/`signal_decision` 등이 0건이라 diff가 기반 기능 없이 적용되지 않는다(299cha, 297cha의 신호등 제외와 같은 이유). `bfef002`, `34b37fd`는 diff 본문을 읽었고 나머지 둘은 stat만 봤다.
- S3 Wi-Fi HUD·펌웨어·HUD 메모리 7건: `68a16c4`(S3 H264 버스트 제한, QP 범위, `main.py`/인코더 일부 공용 파일 포함), `6b0f7a3`(Wi-Fi 복구 시 USB 대기 생략), `2a9f80d`(S3 Wi-Fi 세션 복구와 HUD 화질, 펌웨어 19개 파일), `12da1a1`(최종 복구 문서), `fdb09f1`(HUD 세션 메모리 재연결 전 회수, `cluster_wifi_protocol` import 추가), `51bf5d9`, `cbc2c5d`(HUD 메모리 문서). 제외 근거: `cluster_wifi_*`, `tools/esp32s3_display`가 carrot-ryu에 없고 `main.py`, `cluster_autorun.py`에 wifi 코드가 없어 공용 파일 hunk도 적용되지 않으며, HUD를 쓰지 않는다. `68a16c4`의 `.cc`와 `fdb09f1`은 diff 출력이 잘려 끝까지 읽지 못했다.
- `345b257`(HUD H.264 패킷 파싱 지연 감소, `_h264_start_codes`를 `bytes.find`로, 신규 테스트 `test_cluster_h264_complexity.py`): 사용자 판단 1건으로 보고했고 HUD를 안 쓴다는 답으로 제외. 파이프라인 파일은 carrot-ryu에 있어 HUD를 켜면 적용 가능해 보이므로 재검토 조건은 WIP.md 302cha 6번.
- 차량 CAN GPS 2건: `657fbf2`(아이오닉5 PE CAN-FD 위치 GPS 우선, 15개 파일 +604/-80, `hyundai_canfd.dbc`와 `custom.capnp`, `carrot_serv.py` +75/-79), `f29befc`(DBC 프로필로 차량 GPS 선택). 제외 근거: CAN-FD DBC에 신호를 추가하는 변경이고 carrot-ryu `carstate.py`에 gps 코드가 없으며 `carrot_serv.py`가 크게 달라져 있다. diff 본문은 읽지 않았다(stat과 grep만). 제네시스 DH 2015가 CAN-FD가 아니라는 것은 가정이다.
- eGPU 대기 2건: `e0c9197`(대기 모델에서 shadow 비교 워커 비활성화, `modeld.py` +7/-3), `d2f76ea`(model_selector의 `modeld.py.baseline` 갱신, Hermes Agent). 제외 근거: carrot-ryu `modeld.py`에 `signal`/`shadow`/`standby`가 0건이라 대상 코드가 없다. `e0c9197`의 `modeld.py` diff는 읽었다.
- Jetlink 1건: `926bb2a`(빈 포트의 USB 입력 전류 보호, 7개 파일 +415). 제외 근거: `jetlink/daemon.py`, `power.py`, `tools/jetlink/*`가 carrot-ryu에 없다. diff 본문은 읽지 않았다.
- 진단·문서 2건: `f84b89b`(기기 메모리 이력 캡처 도구 `capture_device_memory.py`와 HUD 메모리 문서), `5b61783`(철회된 locationd CPU 실험과 복원 기록). 동작 변경이 없고 제외.
- `0d9f2c7`(`fix: bound proclog metadata and preserve inherited heap sharing`): 301차에 프로세스 메타데이터 캐시 부분만 `007d9b9`로 이식했다. 나머지(힙 공유와 `gc.freeze()`, 문서, `test_proclog_smaps.py`)는 이번 "모두 제외"에 포함돼 제외 확정됐다. 나머지 diff 본문은 읽지 않았다.
- `AGENTS.md`는 대부분의 커밋이 몇 줄씩 추가하는 업스트림 작업 문서이며 carrot-ryu에도 있으나 이식하지 않는다.
- 체크포인트: `12da1a1`로 전진(301차의 17건 중 `0d9f2c72`와 위 16건, 그 뒤의 3건 `68a16c4`, `2a9f80d`, `12da1a1`까지 모두 처리). 다음 점검은 `12da1a1` 이후부터이며 `git cat-file -t 12da1a1`로 존재부터 확인한다(carrot-ms는 재생성되므로).
- 정적 분석이며 `git apply --check`, pytest, 실차 검증은 하지 않았다.

## 중간 기록: 2026-10-19 (301차) -- carrot-ms `0d9f2c72`의 proclogd 프로세스 캐시 부분만 carrot-ryu `007d9b9`로 이식, 체크포인트 `b82f4a8` 유지

- 반영: 다른 세션이 만든 `proclogd_cache_fix_v1.ps1`(주석 머리 "302차 후보", 만든 세션과 그 세션의 점검 기록은 devnotes에 없음)을 사용자가 올리고 푸시를 요청해 PowerShell로 실행했고, carrot-ryu `ac92b84` 위에 `007d9b9`가 올라갔다(`proclogd.py` +15/-4, 신규 `test_proclogd_cache.py` +94, GitHub에서 blob 일치 확인).
- 이식한 것: 프로세스 메타데이터 캐시를 `starttime`으로도 구분하고(`name`과 함께) 종료된 프로세스를 정리하는 부분(`_prune_proc_cache`). ps1 주석 기준으로 `gc.freeze()` 부분은 이식하지 않았다.
- 대상 커밋: `0d9f2c72`(`0d9f2c72a6a70d538449deae9cd2caafb763d4b3`, ajouatom, 2026-10-18 11:39 KST, `fix: bound proclog metadata and preserve inherited heap sharing`, 5개 파일 +326/-5: `AGENTS.md`, `docs/memory_scope_followup_20261018.md`, `docs/proclog_memory_20261018.md`, `proclogd.py`, 신규 `test_proclog_smaps.py`). 이 세션은 메시지와 `--stat`만 읽었고 diff 본문은 읽지 않았다. `proclogd.py`의 나머지 변경, 문서 3개, `test_proclog_smaps.py`의 이식 여부와 필요성은 판단하지 못했다.
- carrot-ms HEAD `345b257`(`345b25706332314df941e4c11ff566d4aab0f9b0`), `b82f4a8`은 조상이고 `b82f4a8..HEAD`는 17건이다. `0d9f2c72` 외 16건은 점검하지 않았다(제목만 봤다): `345b2570`, `d2f76eae`, `e0c9197d`, `926bb2ab`, `f29befc7`, `f84b89b1`, `657fbf2e`, `6b0f7a37`, `cd05c4ce`, `5b617838`, `bac79777`, `cbc2c5d9`, `51bf5d9c`, `fdb09f1c`, `34b37fd1`, `bfef0029`.
- 체크포인트: `b82f4a8` 유지(전진 안 함). 다음 점검은 `b82f4a8` 이후 17건부터이며 `git cat-file -t b82f4a8`로 존재부터 확인한다(carrot-ms는 재생성되므로). `0d9f2c72`는 proclogd 캐시 부분이 이미 반영된 상태로 보고 나머지 부분만 판단한다.
- 정적 확인이며 pytest와 실차 검증은 하지 않았다. 상세는 WIP.md 301cha.

## 중간 기록: 2026-10-17 (299차) -- carrot-ms `e17bcb1..b82f4a8` 신규 3건 점검, 전체 제외 확정, 체크포인트 `e17bcb1` -> `b82f4a8`

- 점검 범위: carrot-ms HEAD `b82f4a8`(`b82f4a812bbd17b6934ca4ef73c3d3ac82e0ff3c`, blobless bare clone), `e17bcb1`은 조상이고 `e17bcb1..b82f4a8` 신규 3건(2026-10-16, 셋 다 cherry-pick 표기). 사용자가 "전체제외"로 답했다. carrot-ryu 반영 없음, 코드 변경 없음.
- 읽은 범위: 세 커밋의 메시지와 `--stat`, carrot-ryu `f295c96` 트리와 변경 파일 유무 대조, 공용 경로 diff 본문(`cluster_h264_pipeline.py`, `cluster_usb_display.py`, `main.py`, `carrot_settings.json`, `params_keys.h`, `cluster_renderer.py`, `signal_neural_shadow.py`, `signal_tracking_shadow.py`), `docs/signal_speed_brake_lamps_20261016.md`. 신규 파이썬 파일 본문, 펌웨어, `docs/s3_h264_release_20261016.md`, 테스트는 읽지 않았고 `git apply --check`는 하지 않았다.

| 분류 | 커밋(carrot-ms) | 결과 | 사유 |
|---|---|---|---|
| S3 Wi-Fi HUD H.264 (2) | `d3fde7a`, `b82f4a8` | 제외 확정 | 22개 파일 +457/-45와 7개 파일 +145/-13. carrot-ryu에 `cluster_wifi_display.py`, `cluster_wifi_protocol.py`, `tools/esp32s3_display/*`가 없고 `main.py`에 wifi 코드가 없어 `main.py` hunk 문맥이 맞지 않는다. 공용 경로 변경(`cluster_h264_pipeline.py` 참조 프레임 큐와 백프레셔, `cluster_usb_display.py` 1줄)은 S3 디스플레이 경로용으로 읽힌다. 297차에 제외한 ESP32-S3 Wi-Fi HUD 13건의 후속 |
| 신호 처리 부하 감소와 앞차 브레이크등 관찰 (1) | `0207b13` | 제외 확정 | 13개 파일 +539/-6. carrot-ryu에 `signal_display.py`, `signal_assist_runtime.py`, `signal_start_guard.py`, modeld `signal_tracking_shadow.py`/`signal_neural_shadow.py`가 없고 `SignalAssistMode`가 없다. 신규 `LeadBrakeLights`는 기본 OFF이고 표시·기록 전용(문서 기준, 코드 본문 미확인). 297차에 제외한 신호등 계열의 후속 |

- 재검토 조건: S3 Wi-Fi HUD나 신호등 보조 계열을 carrot-ryu에 도입하기로 할 때. 그때는 297차 제외 목록과 함께 다시 본다.
- 문서의 성능·검증 수치는 업스트림 주장이며 확인하지 않았다.
- 체크포인트: `e17bcb1` -> `b82f4a8`. 다음 점검은 `b82f4a8` 이후부터이며 `git cat-file -t b82f4a8`로 존재부터 확인한다(carrot-ms는 재생성되므로).

## 중간 기록: 2026-10-16 (298차) -- carrot-ms `dc1f47b..e17bcb1` 신규 3건 점검, 전체 제외 확정, 체크포인트 `dc1f47b` -> `e17bcb1`

- 점검 범위: carrot-ms HEAD `e17bcb1`(`git ls-remote`), `dc1f47b`는 조상이고 `dc1f47b..e17bcb1` 신규 3건(297차에 stat만 읽은 `ed83b18`, `86c666b`와 신규 `e17bcb1`). 사용자가 "제외확정"으로 답했다. carrot-ryu 반영 없음, 코드 변경 없음.
- 읽은 범위: `ed83b18` 커밋 메시지와 문서 본문, `e17bcb1` 문서 본문, 세 커밋의 `--numstat`, carrot-ryu `f295c96` 트리와 파일 유무 대조, 기존 6개 파일 `git apply --check`(4개 결과 확인, `cluster_run.py`/`cluster_autorun.py`는 출력이 잘려 미확인). 코드 diff 본문과 `86c666b` 문서 본문은 읽지 않았다.

| 분류 | 커밋(carrot-ms) | 결과 | 사유 |
|---|---|---|---|
| HUD GBM 자원 회수 (1) | `ed83b18` | 제외 확정 | 12개 파일 +681/-34. `ClusterHud` 기본값 0(내 기기 값은 미확인). 업스트림 근거가 C4의 comma-raylib post98/post103이고 SHA256 검증된 바이너리만 허용(미지 바이너리는 그래픽 초기화 전에 실패). carrot-ryu에 신규 7개 파일 없음, `main.py` hunk 거부와 `SConstruct`/`AGENTS.md` 적용 불가. S3 Wi-Fi HUD 계열은 297차에 제외한 것과 같은 하드웨어 경로 |
| 문서 (2) | `86c666b`, `e17bcb1` | 제외 확정 | 문서와 `AGENTS.md`만 변경(코드 파일 없음). `e17bcb1`은 저메모리 경고와 재부팅 사례 기록 |

- 재검토 조건: 기기에서 ClusterHud를 켜 두었고 HUD 프로세스 메모리 증가나 저메모리 경고가 확인될 때. 그때는 설치된 raylib 버전과 바이너리부터 확인한다.
- 체크포인트: `dc1f47b` -> `e17bcb1`. 다음 점검은 `e17bcb1` 이후부터이며 `git cat-file -t e17bcb1`로 존재부터 확인한다(carrot-ms는 재생성되므로).

## 중간 기록: 2026-10-16 (297차) -- carrot-ms `88803f6..dc1f47b` 신규 41건 점검, 전체 제외 확정, 체크포인트 `88803f6` -> `dc1f47b`

- 점검 범위: carrot-ms HEAD `dc1f47b`(2026-10-16 07:55 KST), `88803f6`은 조상이고 `88803f6..dc1f47b` 신규 41건 전부를 개별 점검했다(변경 파일을 carrot-ryu `f295c96` 트리와 대조, 공용 경로 커밋은 diff 본문). 사용자가 "전체 제외 확정"으로 답했다. carrot-ryu 반영 없음, 코드 변경 없음.
- 점검 뒤 carrot-ms HEAD가 `86c666b`로 바뀌었다(`dc1f47b`가 조상). 신규 2건 `ed83b18`(HUD GBM 자원 회수, 12개 파일 +681/-34), `86c666b`(문서 +8)은 stat만 읽었고 미검토이며 체크포인트에 넣지 않았다.

| 분류 | 커밋(carrot-ms) | 결과 | 사유 |
|---|---|---|---|
| eGPU·MD v3 (15) | `0a1e1dd`, `c6a5405`, `01a7c2f`, `d585230`, `3dff1fe`, `cf9061f`, `a50e7a2`, `a58e5d1`, `84a8952`, `c30637d`, `ebe86d0`, `0600ddf`, `791a9ec`, `d2b0a5c`, `2eeaa96` | 제외 확정 | eGPU 런타임·UI·모델 선택 경로(`d2b0a5c`는 메시지상 eGPU용 MD v3 선택). eGPU를 쓰지 않는다는 전제는 기기에서 확인하지 않았다. 메시지와 stat 위주로 확인, 본문 미확인 |
| ESP32-S3 Wi-Fi HUD (13) | `0e162ca`, `7a02b6e`, `b5a981a`, `e3b81f5`, `2b305d6`, `7d3f1c3`, `1eab1ad`, `bd4ddbd`, `67ee505`, `a2bec9f`, `239e28a`, `1938673`, `dc1f47b` | 제외 확정 | S3 보드와 허브를 쓰는 별도 디스플레이 하드웨어용(`0e162ca` 메시지: C4에서 HUD를 렌더해 S3로 전달). 메시지와 stat 위주, 본문 미확인 |
| 코너 레이더 (3) | `e2e7228`, `2ea0781`, `de3dccd` | 제외 확정 | `enable_radar_tracks > 0 and motion_sensor == "corner"`일 때만 작동(기기 `EnableRadarTracks` 0). `radar_only_warning`도 frontRadar와 corner 점이 짝지어져야 울린다. 선행 파일 없음, `selfdrived.py` hunk 거부. 제네시스 DH 2015에 코너 레이더가 없다는 것은 가정 |
| Jetlink (1) | `5521d28` | 제외 확정 | carrot-ryu에 Jetlink 없음(263차 제외 계열과 같음) |
| Tesla (1) | `e04d756` | 제외 확정 | Tesla 전용. 공용 `latcontrol_angle.py` 변경은 각도 제어 차량만 영향 |
| 신호등 (2) | `8e8ab53`, `c1f5923` | 제외 확정 | carrot-ryu에 `signal_*` 계열 없음(270차 제외 이력과 같음). `c1f5923`의 `longitudinal_planner.py` diff 본문은 읽지 않았다 |
| 문서 (2) | `6fbb9e0`, `ddc5821` | 제외 확정 | 문서만 변경(코드 파일 없음 확인) |
| selfdrived (2) | `f061297`, `e3884b8` | 제외 확정 | `f061297`: NNFF 알림 재시도와 검색 전용 `NNFF` 설정, carrot-ryu에 `update_system_ready_alert`가 없어 `selfdrived.py` hunk 거부, 기본 꺼짐. `e3884b8`: 일시적 조향 경고 표시 120 ms 지연, `events.py`에 `git apply --check` 통과, 이 차량 로그에서 필요했다는 근거 없음 |
| manager 진단 (1) | `fbc6d37` | 제외 확정 | 프로세스 비정상 종료 때 tmux 보존·업로드 진단. `process.py` 등 3개 패치는 적용되나 `process_crash.py`가 부르는 `create_web_upload_session_sync`, `tmux_web_target`의 `def`를 carrot-ryu `web_upload.py`에서 찾지 못함(`def` 검색 기준). 모든 Python 프로세스 시작과 tmux 로그 외부 업로드를 건드림 |
| 레이더 메모리 (1) | `1d5acbc` | 제외 확정 | 매 프레임 `RadarState.new_message()` 재생성으로 기존 빌더 재사용(CPU 절감) 최적화를 되돌림. 근거 문서는 Elantra 한 대의 메모리 조사이고 기여 요인 하나라고 밝힘. carrot-ryu `35ce18f`로 이식됐다가 294차에 원복된 커밋(위 295차 표 "이미 원복(294차)") |

- 한계: 제외 41건 중 diff 본문을 읽은 것은 `de3dccd`, `e2e7228`, `1d5acbc`, `fbc6d37`, `e3884b8`, `f061297`, `e04d756`의 일부 파일뿐이고 나머지는 커밋 메시지와 변경 줄 수 기준이다. eGPU, ESP32-S3 하드웨어 미사용 전제는 기기에서 확인하지 않았다. 테스트 미실행. 정적 분석, 실차 검증 미실시.
- 다음 점검은 `dc1f47b` 이후 신규 커밋(`ed83b18`, `86c666b` 포함)부터다. `git cat-file -t dc1f47b`로 존재부터 확인한다(carrot-ms는 재생성된다).

## 중간 기록: 2026-10-15 (295차) -- carrot-ryu `e1fa15a`(carrot-ms `3038d4a` 이식)를 원복해 `f295c96`으로 반영, 체크포인트 `88803f6` 유지

- 점검 범위: carrot-ms는 이 세션에서 조회하지 않았다. carrot-ryu만 `git ls-remote`(`c091a24`)와 blobless fetch로 읽었다. 체크포인트는 `88803f6` 그대로이고 다음 점검은 `88803f6` 이후 신규 커밋부터다(`git cat-file -t 88803f6`로 존재부터 확인, carrot-ms는 재생성된다).

| 분류 | 커밋(carrot-ms) | carrot-ryu 반영 | 결과 |
|---|---|---|---|
| 이식 해제(원복) | `3038d4a`(제동 시작 앞차 간격 기억 제거) | `f295c96`이 `e1fa15a`를 원복(부모 `c091a24`, 11개 파일 +166/-99, e1fa15a의 정확한 역) | 284차의 "이식 완료" 상태가 이 줄로 대체된다. `longitudinal_braking_gap.py`와 `long_mpc.py`가 다시 `BrakingGapState`/`braking_gap_states`/`braking_margins`(`760905a`의 `8212379` 이식분)를 쓴다. 문서 4개, 설정 설명문 15쌍, 테스트 4개도 `e1fa15a` 직전으로 돌아갔다. 사용자 사유: 주행감이 나쁜 유력 후보(로그 근거 없음). |
| 이미 원복(294차) | `1d5acbc` | `c091a24`가 `35ce18f`를 원복 | `1d5acbc`는 WIP_SYNC.md에 검토 기록이 없었고 지금도 carrot-ryu에 없다. |

- `3038d4a`를 다시 이식할지는 주행감 증상의 원인이 정해진 뒤 사용자가 정한다. 다시 이식하면 `f295c96` 위에서 `e1fa15a`를 다시 적용하는 것과 같다(revert의 revert). 280차 (18)의 "`3038d4a` 효과 판정 로그 분석"은 이식이 해제됐으므로 다시 열린 항목이다.
- 한계: carrot-ms 원본과 대조하지 않았다. `e1fa15a`/`3038d4a` diff 본문은 이 세션에서 읽지 않았다(284차 기록과 numstat 기준). 기기 확인과 실차 검증: 미실시.

## 중간 기록: 2026-10-14 (290차) -- 289차 이식 결정 2건이 carrot-ryu `19819e5`, `427bc8c`로 반영된 것을 확인하고 샌드박스 재검증, 체크포인트 `88803f6` 유지

- 점검 범위: carrot-ms는 이 세션에서 조회하지 않았다. carrot-ryu만 `git ls-remote`(`427bc8c`)와 depth 6 blobless fetch로 읽었다. 체크포인트는 `88803f6` 그대로이고 다음 점검은 `88803f6` 이후 신규 커밋부터다(`git cat-file -t 88803f6`로 존재부터 확인, carrot-ms는 재생성된다).

| 분류 | 커밋(carrot-ms) | carrot-ryu 반영 | 결과 |
|---|---|---|---|
| 이식 완료 | `7514554` | `19819e5`(부모 `e1fa15a`, `process.py` +4/-3, `process_config.py` +3/-1, 신규 테스트 관련 2개 +121/+66) | `PythonProcess`에 `spawn` 인자를 추가하고 `carrot_man`에 `spawn=True`. 시작 복구 CI 워크플로와 사고 문서는 이식하지 않았다(커밋 메시지 기준). 테스트는 carrot-ryu에 있는 `carrot_man`만 기대한다. |
| 이식 완료(부분) | `9381d34`의 `build.py` | `427bc8c`(부모 `19819e5`, `build.py` +15/-1, 신규 `test_build_cache_prune.py` +61) | 정리 대상을 캐시 버킷 파일(2글자 디렉터리 아래)로 한정. 업스트림이 정리 때 잡는 캐시 잠금과 `SConstruct`, 런처, 시작 복구 부분은 이식하지 않았다(커밋 메시지 기준). 289차에 정한 최소 범위와 일치. |

- 샌드박스 재검증(`427bc8c`, 정적 분석과 단위 테스트): 신규 테스트 9건 통과, 변이 3종은 각 2건 실패로 잡힘, 기존 `test_manager.py` 실패 4건과 `test_model_build_cache.py` 실패 1건은 `e1fa15a` 기준선에서도 같다. 상세는 WIP.md 290cha 4번.
- 한계: 이식 내용을 carrot-ms 원본과 직접 대조하지 않았다. 이식 세션의 결정 경위는 보지 못했다. 기기 확인과 실차 검증: 미실시. 체크포인트 `88803f6` 이후 carrot-ms 점검은 하지 않았다.

## 체크포인트: 2026-10-14 (289차) -- carrot-ms `1728400..88803f6` 신규 17건 점검, `7514554`와 `9381d34`의 `build.py` 캐시 정리 이식 결정(코드 미반영), 나머지 제외 확정, 체크포인트 `1728400` -> `88803f6`

- 점검 범위: carrot-ms HEAD `88803f6`(`git ls-remote`). `1728400`은 commit으로 존재하고 HEAD의 조상이다(rebase 없음, depth 40 blobless bare fetch). `1728400..HEAD` 17건을 모두 분류했다. 사용자가 "1번과 2번을 각각 이식하고, 나머지는 제외 확정하는 내용으로 기록부터"로 답했다.
- 체크포인트: `1728400` -> `88803f6`. 다음 점검은 `88803f6` 이후 신규 커밋부터이고 `git cat-file -t 88803f6`로 존재부터 확인할 것(carrot-ms는 재생성된다).

| 분류 | 커밋 | 결과 |
|---|---|---|
| 이식 결정(코드 미반영) | `7514554` | `carrot_man`을 `spawn=True`로 시작해 크래시 복구 때 live manager를 fork하지 않게 한다(`process_config.py` +3/-1). carrot-ryu `process.py`에 `spawn` 인자가 없어 함께 필요할 가능성이 높다. 상세와 확인할 것은 WIP.md 289cha 3번. |
| 이식 결정(코드 미반영, 범위 확정 전) | `9381d34`의 `build.py` 캐시 정리 | 정리 대상을 캐시 버킷 파일로 한정하고 정리 때 잠금을 잡는다. 최소 범위와 의존(`scons_cache_lock.py` 등)은 이식 세션에서 확정. 상세는 WIP.md 289cha 4번. |
| 제외 확정 | `9381d34` 나머지 | 시작 복구 UI, `Rebuild All` 지연 요청, 터치 로그, 워크플로, 문서, CAN-FD 변경. carrot-ryu에 `startup_recovery` 등이 없고 HANDOFF 12번(자동 Git 복구)이 보류 중이다. |
| 제외 확정 | `1537d18` | `dm2d.py`가 carrot-ryu에 없다(DM2 계열은 217cha 제외). |
| 제외 확정 | `0f178af`, `6ca44d8` | 현대 내비/레버/구간 단속(CAN-FD 내비 메시지 의존, 기능 호출은 `update_canfd`에서만)과 RAV4 ARS510 레이더, 이에 딸린 모델셀렉터 메타. 비 CAN-FD 경로에 미치는 영향은 확인하지 않았다. 정정은 WIP.md 289cha 6번. |
| 제외 확정 | `ed7813b` | eGPU USB 링크 실패 처리. 283차 `804b44f` 제외와 같은 분류이고 내 차량에서 eGPU를 쓰는 것으로 확인되면 재점검한다. |
| 제외 확정 | `0fcf436`, `28057bc`, `8796c65`, `88803f6` | 신호등 계열. 전제 파일(`signal_road_policy.py`, `signal_start_guard.py` 등)이 carrot-ryu에 없고 정차/출발 동작을 바꾸는 계열이다(263~270차 전례). |
| 제외 확정 | `2236029`, `719e452` | 테스트 전용(전제 코드 없음). |
| 제외 확정 | `eb269e7`, `16f8b9d`, `589bef9` | 문서 전용. |
| 보류 유지(추적) | `ad17ce5`, `97515da`, `1728400` 나머지 UI 15개 | 282차 사용자 선택지 A 그대로. `97515da`가 C3 오버레이 소실(프레임버퍼 대상 복원 결함)을 고친 최종 형태이므로 이식을 다시 검토하면 이 시점의 코드를 기준으로 한다. carrot-ryu에는 번갈아 그리기가 없어 이 결함도 없다. |

- 한계: 정적 분석이다. 제외 확정 중 `0f178af`, `0fcf436`, `28057bc`, `8796c65`는 diff 본문을 읽지 않았다(stat과 일부 함수 위치까지). 이식 2건은 carrot-ryu 반영 전이다. 실차 검증: 미실시. 상세는 WIP.md 289cha.

## 중간 기록: 2026-10-13 (284차) -- 보류였던 `3038d4a`와 `ef2660e` CAN 파서가 carrot-ryu에 이식된 것을 확인(`e1fa15a`, `044fa76`), 체크포인트 `1728400` 유지, `1728400` 이후 신규 2건 미검토

- 점검 범위: carrot-ms HEAD `97515dac023c`(`git ls-remote`). `1728400`은 commit으로 존재하고 HEAD의 조상이다(rebase 없음). `1728400..HEAD` 2건은 제목과 날짜만 읽었다.
- 체크포인트는 `1728400` 그대로다. 283차의 보류 3건 중 2건이 carrot-ryu에 이식됐고(아래 표), 이식 결정과 push는 앞 구간에서 이루어졌으며 그 대화는 이 구간에서 보지 못했다.

| 분류 | 커밋 | 결과 |
|---|---|---|
| 이식 완료(보류 해제) | `3038d4a`(거리 기억 제거) | carrot-ryu `e1fa15a`(부모 `044fa76`, 11개 파일 +99/-166). 설계 문서 `docs/longitudinal_approach_20261011.md`는 제외. `docs/user`와 `openpilot/selfdrive` 변경 줄 265줄이 carrot-ms와 같고, `carrot_settings.json` 설명문 15쌍만 carrot-ryu 기존 문장 기준으로 다르다. 280차의 "로그 분석 후 결정"보다 이식이 먼저였고 효과 판정 로그 분석은 하지 않았다. |
| 이식 완료(보류 해제) | `ef2660e`의 CAN 파서 변경(`parser.py`, `test_packer_parser.py`) | carrot-ryu `044fa76`(부모 `91a6deb`, 2개 파일 +37/-3). 281차 사용자 보류를 그 뒤에 푼 것이다(결정 경위 미확인). 나머지 `ef2660e` 부분은 281차에 `64d3469`/`9033753`로 이식됐다. |
| 보류 유지(추적) | `1728400`의 나머지 UI 15개 파일 | 282차 사용자 선택지 A 그대로. 다음 주행 로그의 `runtimeTiming`을 본 뒤 재결정. |
| 신규 미검토 | `ad17ce5`(C3 overlay flicker 뒤 프레임별 UI 렌더 복원), `97515da`(overlay 재사용 때 comma window 프레임버퍼 보존) | `1728400`의 UI 번갈아 그리기와 같은 계열로 읽히는 제목이다. diff를 읽지 않았고 분류하지 않았다. 다음 점검에서 보류 UI 15개와 함께 본다. |

- 다음 점검은 `1728400` 이후 신규 커밋부터이고 `git cat-file -t 1728400`로 존재부터 확인할 것(carrot-ms는 재생성된다).
- 한계: 정적 분석이다. 이식 2건은 GitHub로 직접 확인했고 샌드박스 단위 테스트를 돌렸다(변경된 테스트 4개 파일 통과, 기존 실패 `test_parser_can_valid`와 `test_radar_fault`는 `91a6deb`의 구 파서로도 재현됨). 실차 검증: 미실시. 상세는 WIP.md 284cha.

## 체크포인트: 2026-10-13 (283차) -- carrot-ms 280차 제안 22건 중 미확정 20건 제외 확정(Claude 판단, 사용자 위임), 체크포인트 `b7dd150` -> `1728400` 전진, 보류 3건 추적 유지

- 점검 범위: carrot-ms HEAD `1728400acbeec422cdc4d5c784b02c019c2ca6c6`(`git ls-remote`). `b7dd150`은 commit으로 존재하고 HEAD의 조상이다(rebase 없음). `b7dd150..HEAD` 24건은 모두 분류됐다(아래 표와 이전 기록). 사용자가 "너의 판단대로 진행"으로 위임해 선택지 A(나머지 제외 확정, 체크포인트 전진, CAN 파서 보류)를 적용했다.
- 체크포인트: `b7dd150` -> `1728400`. 다음 점검은 `1728400` 이후 신규 커밋부터이고 `git cat-file -t 1728400`로 존재부터 확인할 것(carrot-ms는 재생성된다).

| 분류 | 커밋 | 결과 |
|---|---|---|
| 제외 확정 | `cc539b2`, `6fd695a`, `8a4dc5e`, `804b44f` | Bosch MRRevo14F 지원(제네시스 DH 2015 근거 없음, 공용 경로 파일 포함이나 Bosch 전용), CAN-FD 정지 가속도 하한, eGPU 재학습 모델 통합과 표시명. |
| 제외 확정(신호등 정지 준비 10건) | `8675127`, `a3d8efe`, `064bc77`, `1a96636`, `830775d`, `529d4e7`, `a20ed50`, `21d1372`, `ca2c55f`, `e036d89` | carrot-ryu에 전제 파일(`signal_assist`, `signal_start_guard`, `signal_tracking_shadow`, `signal_stop_prepare`)이 없고 263~270차 제외 전례와 같은 계열. 281차에 6건 제외, 이번에 10건 전체 확정. |
| 제외 확정(테스트/문서 6건) | `4646ccb`, `2977fb5`, `239eea8`, `f289f8e`, `c3f6b5c`, `0e91e42` | Bosch 폴링 테스트 격리(Bosch 미이식), 문서. |
| 이식 완료(변화 없음) | `ef2660e`/`46ce7a8` 부분, `1728400` 3개 파일 | carrot-ryu `64d3469`, `9033753`(281차), `91a6deb`(281차 계속). |
| 보류 유지(추적, 체크포인트 전진 후에도 남음) | `3038d4a` | 거리 기억 제거. 현 상태 유지, 로그 분석 후 이식 결정(280차 사용자 결정). `long_mpc.py` 수동 적응 필요. |
| 보류 유지(추적) | `ef2660e`의 CAN 파서 변경(`opendbc_repo/opendbc/can/parser.py` +11, `test_packer_parser.py` +29) | `CANParser.update()`가 직전 업데이트에서 값이 들어온 리스트만 비우도록 바꾸는 최적화(결과 동일, 공용 경로). 이식하면 CPU 소폭 절감뿐이고 효과는 재지 않았다. 사용자 보류(281차) 유지. |
| 보류 유지(추적) | `1728400`의 나머지 UI 15개 파일 | 282차 사용자 선택지 A. 다음 주행 로그의 `runtimeTiming`(`uiHud` 등)을 본 뒤 재결정. |

- 한계: 정적 분석이다. 제외 20건은 이 구간에서 변경 파일 목록(stat)까지 읽었고 diff 본문은 읽지 않았다. `ef2660e`의 `parser.py` diff 본문은 읽었다. `cc539b2`의 제네시스 DH 2015 비해당 판단은 280차 기록을 따랐다. 실차 검증: 미실시. 상세는 WIP.md 283cha.

## 중간 기록: 2026-10-13 (282차) -- carrot-ms `1728400` 나머지 UI 번갈아 그리기 15개 파일 분류, 이식 보류(사용자 선택지 A), 체크포인트 `b7dd150` 유지

- 점검 범위: carrot-ms HEAD는 `1728400acbeec422cdc4d5c784b02c019c2ca6c6`(`git ls-remote`, depth 3 blobless fetch, 281차 계속과 같다). `b7dd150..HEAD` 24건은 281차 기록 그대로다. 이번에는 `1728400` 중 281차 계속에서 이식하지 않은 15개 파일만 읽었다.
- 체크포인트는 `b7dd150` 그대로다. `1728400`은 3개 파일만 부분 이식(carrot-ryu `91a6deb`)했고 나머지 15개는 이번에 분류만 하고 이식을 보류했다.

| 분류 | 파일 | 결과 |
|---|---|---|
| 보류(신규 파일) | `system/ui/lib/overlay_cache.py`, `selfdrive/ui/overlay_state.py`, `selfdrive/ui/tests/test_overlay_cache.py` | carrot-ryu에 없음, 그대로 추가 가능하나 이식 보류 |
| 보류(그대로 적용됨) | `system/ui/lib/application.py`, `selfdrive/ui/onroad/model_renderer.py`, `tests/test_carrot_model_renderer.py`, `tests/test_ui_render_costs.py` | `git apply --check` 통과(줄 번호 offset만) |
| 보류(손질 필요) | `selfdrive/ui/onroad/hud_renderer.py`(14 중 2 거부), `onroad/augmented_road_view.py`(4 중 3 거부), `tests/test_carrot_hud_renderer.py`(4 중 2 거부) | carrot-ryu 고유 코드(스크린샷/녹화 버튼, `uiHud` 계측, `DriverStateRenderer`, `close()` 없음)와 맞지 않음. 이식하면 `_render` 재구성, `close()` 추가, 테스트 보정 필요 |
| 내 차량 해당 없음으로 읽음(C4 전용) | `selfdrive/ui/mici/onroad/{augmented_road_view,hud_renderer,model_renderer}.py`, `tests/test_mici_road_view_mode.py` | 큰 UI는 tici/tizi, 그 외는 `MiciMainLayout`(코드 읽기). 본문 전체는 읽지 않았다 |
| 이식 불필요 | `docs/ui_alternating_layers_20261013.md` | 문서 |

- 보류 사유: 업스트림 실측이 C3 실기기가 아니다(C4 하드웨어에서 C3 UI 코드 오프스크린 측정, 27.6% 감소), GPU/메모리 증가(렌더 텍스처 2장, 약 36 MiB 추정)와 프레임당 합성 2회로 순효과를 모른다, 이 기기의 fps 저하는 원래 수준일 가능성이 크다는 227cha 판단, 화면 갱신 10 Hz로 움직임이 덜 부드러울 수 있다.
- 재결정 조건: 다음 주행 로그의 `runtimeTiming` UI 구간 시간(`uiHud` 등)을 먼저 확인한다. 이식하면 선택지 B(부분) 또는 C(전체)와 5절 순차 전달을 따른다.
- 정적 분석이며 carrot-ryu `91a6deb`에 대한 `git apply --check`/`--reject`(임시 사본)만 실행했다. 실차 검증은 미실시다. 상세는 WIP.md 282cha.

## 중간 기록: 2026-10-13 (281차 계속) -- carrot-ms `1728400` 부분 이식 반영 확인(carrot-ryu 91a6deb, 3개 파일: SubMaster 헬스 캐시), UI 번갈아 그리기 15개 파일 미이식·미결, 체크포인트 `b7dd150` 유지

- 점검 범위: carrot-ms HEAD는 이 구간에서도 `1728400acbeec422cdc4d5c784b02c019c2ca6c6`(depth 3 blobless fetch로 확인, 281차 때와 같다). `b7dd150..HEAD` 24건은 281차 기록 그대로다.
- 체크포인트는 `b7dd150` 그대로다. `1728400`은 일부만 이식했고 나머지는 판정하지 않았다.
- 이 세션은 push를 만든 앞 구간의 대화를 보지 못했다. 반영 내용은 carrot-ryu `91a6deb`의 커밋 메시지, diff 본문, carrot-ms `1728400`의 stat과 같은 파일 patch 대조에서 얻었다.

| 분류 | 커밋 | 결과 |
|---|---|---|
| 부분 이식 반영(사용자 push, 승인 대화는 이 세션 미확인) | `1728400` 중 3개 파일 | carrot-ryu `91a6deb`(부모 `9033753`, 3개 파일 +77/-5). 가져온 것: `cereal/messaging/__init__.py`(SubMaster 수신 시점 `freq_ok` 캐시와 `all_*` 조기 종료), `selfdrive/selfdrived/selfdrived.py`(managerState `recv_frame`이 바뀔 때만 not-running 집합 재계산), 신규 `cereal/messaging/tests/test_health_cache.py`. carrot-ms 같은 3개 파일 patch와 비교해 내용이 같다(`selfdrived.py`는 hunk 줄 번호만 다름). 샌드박스: 신규 테스트 1 passed, 변이 2종은 실패로 잡힘, 관련 기존 테스트의 실패 5건은 기준선(`9033753`)에서도 같음. 정적 분석과 샌드박스 단위 테스트, 실차 미실시. 상세는 WIP.md 281cha 계속. |
| 미이식, 미결 | `1728400` 중 나머지 15개 파일 | `docs/ui_alternating_layers_20261013.md`, `ui/mici/onroad/{augmented_road_view,hud_renderer,model_renderer}.py`, `ui/onroad/{augmented_road_view,hud_renderer,model_renderer}.py`, `ui/overlay_state.py`, `system/ui/lib/{application,overlay_cache}.py`, 테스트 5개. C3/C4 모델/HUD 그리기를 번갈아 하는 표시 변경이다(메시지: 카메라, 알림, 상호작용, 100 Hz selfdrived 판단은 그대로, 문서에 실기기 한계가 남음). diff 본문은 읽지 않았다. 이식 여부는 사용자가 고른다. `ui/onroad/model_renderer.py`는 carrot-ryu `64d3469`도 건드린 파일이라 먼저 대조한다. |
| 변화 없음 | `3038d4a`, 280차 제안의 나머지, `ef2660e`의 CAN 파서 | 281차 기록 그대로다(`3038d4a` 현 상태 유지, 280차 제안 중 미확정분은 사용자 확정 전, CAN 파서 보류). |

- 한계: 정적 분석이다. 코드 변경은 앞 구간의 push이고 이 세션은 devnotes만 기록한다. 장치 통합, 실차 검증 없음. 실차 검증: 미실시.
- 다음 점검: `git cat-file -t b7dd150`로 존재부터 확인하고 b7dd150 이후를 이어서 한다(carrot-ms는 재생성되므로).

## 중간 기록: 2026-10-13 (281차) -- carrot-ms `ef2660e`/`46ce7a8` 부분 이식 반영(carrot-ryu 64d3469, 9033753), 신호등 6건 제외 결정, CAN 파서 보류, 신규 `1728400` 미검토, 체크포인트 `b7dd150` 유지

- 점검 범위: carrot-ms HEAD `1728400acbeec422cdc4d5c784b02c019c2ca6c6`. `git rev-list --count b7dd150..HEAD` = 24(280차의 23건 + 신규 `1728400`). `b7dd150`과 `3038d4a`는 commit으로 존재하고 HEAD의 조상이라 rebase는 없었다.
- 체크포인트는 `b7dd150` 그대로다. 280차 제안 22건 중 이 세션에서 확정된 것은 아래 반영분과 신호등 6건 제외뿐이고, 신규 `1728400`은 아직 검토하지 않았다.
- 이 세션은 앞 구간(성능 커밋 분석과 코드 반영)의 대화를 보지 못했다. 반영 내용은 carrot-ryu 두 커밋의 메시지와 변경 파일 목록, carrot-ms 커밋의 stat을 이 세션에서 GitHub로 읽은 것이다.

| 분류 | 커밋 | 결과 |
|---|---|---|
| 부분 이식 반영(사용자 승인) | `ef2660e`, `46ce7a8` | carrot-ryu `64d3469`(1차, 13개 파일 +209/-26)와 `9033753`(2차, 6개 파일 +135/-30). 가져온 것: MPC 비용 캐시(`long_mpc.py`, `lat_mpc.py`)와 `A_CHANGE_FACTORS`, 앞차 간격 여유 루프 재사용, `longitudinal_braking_gap.py` 만료 floor 조기 반환, hyundai `clip_float`(신규 `scalar.py`), `carrot_functions.py` t_follow 정리, `runtime_diagnostics.py` 집계, `model_renderer.py` 초기화, `carrot_controls.py`/`controlsd.py` 파라미터 조건부 읽기, `longitudinal_planner.update_coasting` 조기 veto, 테스트(신규 `test_cpu_cost_cache.py`, `test_carrot_controls_cpu.py`, `test_scalar.py` 등). 가져오지 않은 것: 문서 2개, `hyundaicanfd.py`(CAN-FD), `signal_*` 계열과 `tools/signal_analysis`, `cluster_renderer.py` 5줄(신호등 표시), `impact_detector.py` 관련(carrot-ryu에 파일 없음). 정적 분석과 샌드박스 단위 테스트(커밋 메시지 표기), 실차 미실시. 상세는 WIP.md 281cha. |
| 보류 | `ef2660e`의 CAN 파서 변경(`opendbc_repo/opendbc/can/parser.py` +11, `test_packer_parser.py` +29) | 이식하지 않았다. 사유는 이 세션에서 보지 못했고 사용자가 보류로 정했다. 재결정은 사용자가 고른다. |
| 제외 결정(사용자) | 신호등 정지 준비 계열 6건 | 280차 표의 신규 6건 `8675127`, `064bc77`, `1a96636`, `830775d`, `529d4e7`, `a20ed50`으로 읽는다(앞 구간에서 6건의 해시를 이 세션에서 보지 못해 280차 기록과의 연결은 추정). 전제 파일(`signal_assist`, `signal_start_guard`, `signal_tracking_shadow`, `signal_stop_prepare`)이 carrot-ryu에 없고 263~270차에 같은 계열을 제외 확정한 전례가 있다. |
| 신규, 미검토 | `1728400` | "perf: alternate onroad display layers and cache unchanged health work"(ajouatom 2026-10-13 12:56 KST, 체리픽 원본 `0611d489`). 18개 파일 +722/-64. C3/C4 모델/HUD 그리기 번갈아 하기와 health 디코딩 캐시. 공용 경로(`cereal/messaging/__init__.py`, `selfdrived.py`, `ui/onroad/*`, `system/ui/lib/application.py`)를 건드린다. 이 세션에서는 stat과 커밋 메시지만 읽었고 diff 본문은 읽지 않았다. `ui/onroad/model_renderer.py`는 carrot-ryu 64d3469도 건드린 파일이다. |
| 변화 없음 | `3038d4a`, 280차 제안의 나머지 | `3038d4a`는 현 상태 유지, 로그 분석 후 재결정(280차 결정 그대로). 1차 `64d3469`가 비용 캐시와 `A_CHANGE_FACTORS`를 carrot-ryu에 넣었으므로 `long_mpc.py` 충돌 범위가 달라졌을 수 있다(`git apply --check` 재실행 전이라 미확인). 280차의 Bosch 4건 제외 제안, 신호등 나머지 4건(`a3d8efe`, `21d1372`, `ca2c55f`, `e036d89`) 보류 제안, 테스트/문서 6건은 사용자 확정을 받지 않았다. |

- 한계: 정적 분석이다. `1728400`과 성능 커밋의 diff 본문 전체는 읽지 않았다. 코드 변경(이 세션은 devnotes만), 테스트 실행, 장치 통합, 실차 검증 없음. 실차 검증: 미실시.
- 다음 점검: `git cat-file -t b7dd150`로 존재부터 확인하고 b7dd150 이후를 이어서 한다(carrot-ms는 재생성되므로).

## 중간 기록: 2026-10-13 (280차) -- carrot-ms `b7dd150..3038d4a` 신규 23건 1차 분류, 체크포인트 `b7dd150` 유지 (`3038d4a`는 현 상태 유지 후 로그 분석으로 결정)

- 점검 범위: carrot-ms HEAD `3038d4aa93d7bb174b88501b3f1dca47b588ddca`. `git rev-list --count b7dd150..3038d4a` = 23. `b7dd150`은 commit으로 존재하고 HEAD의 조상이라 rebase는 없었다. 첨부된 앞 응답은 HEAD를 `4646ccb`(22건)로 봤고, `4646ccb`는 조상이다. 이후 1건(`3038d4a`)이 늘었다.
- 체크포인트는 `b7dd150` 그대로다. 사용자가 확정한 것은 `3038d4a`의 처리(현 상태 유지) 하나이고, 나머지 22건의 제외/보류는 제안이다. 확정 후 체크포인트를 전진한다.
- 사용자 결정(280cha): `3038d4a`는 이식하지 않고 현 상태 유지, 로그 분석을 거쳐 이식 여부를 결정한다.

| 분류 | 커밋 | 결과 |
|---|---|---|
| 결정: 현 상태 유지, 로그 분석 후 재결정(이 세션에서 diff 본문 확인) | `3038d4a` | 269cha 이식분(`8212379`, carrot-ryu `760905a`)의 거리 기억 `BrakingGapState`를 제거하고 `LeadComfortState`로 바꾼다. 편안함 완화, 레이더 `closing_range`, 물리 제약은 유지. 12개 파일. carrot-ryu에는 `git apply --check`로 문서 2개와 테스트 3개만 적용되고 `long_mpc.py`, `longitudinal_braking_gap.py`, `settings.md` 2개, `carrot_settings.json`은 적용 불가(carrot-ryu 맞춤 변경과 부모에만 있는 변경(비용 캐시 등) 때문, 수동 적응 필요). 업스트림은 데스크톱 332건과 회귀 12건, native/실차 미실시. 거리 기억의 효과는 기준선 로그가 없어 판정 못 했다. |
| 제외 제안(앞 세션 기록, 이 세션 미재확인) | `cc539b2`, `6fd695a`, `8a4dc5e`, `804b44f` | Bosch MRRevo14F는 제네시스 DH 2015 지원 근거 없음. `6fd695a`는 CAN-FD 정지 가속도 하한이라 비-CAN-FD에 직접 적용 불가. `8a4dc5e`는 eGPU 모델 전환(기존 eGPU 제외 결정과 일치). `804b44f`는 그 모델 표시명 UI. |
| 보류 제안(신호등 정지 준비 계열, 전제 코드 부재) | `8675127`, `a3d8efe`, `064bc77`, `1a96636`, `830775d`, `529d4e7`, `a20ed50`, `21d1372`, `ca2c55f`, `e036d89` | `8675127`, `064bc77`, `1a96636`, `830775d`, `529d4e7`, `a20ed50`은 이 세션에서 stat만 확인(diff 본문 미확인). 나머지 4건은 앞 세션 기록. carrot-ryu에는 `signal_assist`, `signal_start_guard`, `signal_tracking_shadow`, `signal_stop_prepare` 파일이 없다. 270차에 사용자가 같은 계열을 제외 확정한 전례가 있다. |
| 선택적 이식 후보(앞 세션 기록) | `ef2660e`, `46ce7a8` | MPC 비용 캐시, CAN 파서, 신호/플래너 핫패스 성능 개선. carrot-ryu `long_mpc.py`에는 맞춤 비용과 리드 감속 게이트가 있어 체리픽 불가, 캐시만 선택 이식 검토. `3038d4a`의 `long_mpc.py` 충돌에도 비용 캐시 등 부모에만 있는 변경이 얽혀 있을 수 있다(추정). |
| 테스트/문서 | `4646ccb`, `2977fb5`, `239eea8`, `f289f8e`, `c3f6b5c`, `0e91e42` | `4646ccb`는 Bosch 폴링 테스트 격리(Bosch를 이식하지 않으면 실익 작음). 나머지는 문서. |

- 한계: 정적 분석이다. 신호등 계열 6건과 성능 커밋의 diff 본문은 읽지 않았다. 앞 세션 기록의 분류는 이 세션에서 재확인하지 않았다. 코드 변경, 테스트 실행, 장치 통합, 실차 검증 없음. 실차 검증: 미실시. 상세는 WIP.md 280cha.

## 체크포인트: 2026-10-12 (270차) -- carrot-ms 28d2386..b7dd150 신규 3건 점검, 제외 확정 · 268차 `4896f0d`와 제외안 27건 제외 확정, carrot-ryu 반영 없음 (체크포인트 28d2386 -> b7dd150)

- 점검 범위: `28d2386..b7dd150` 신규 3건(ajouatom, 2026-10-12 11:02~11:51 KST, 모두 carrot-wip 체리픽). 체크포인트 28d2386은 commit으로 존재하고 HEAD(b7dd150)의 조상이라 rebase는 없었다. 변경 파일은 `show --stat`으로 읽었고 `cc34d6a`의 공용 경로 diff 본문을 읽었다.
- 사용자 선택: 신규 3건 "제외", 이전 것도 "제외로 확정"(268차 판정의 `4896f0d`와 제외안 27건). 아래 모든 항목은 확정이다.

| 분류 | 커밋 | 결과 |
|---|---|---|
| 신호등 정지 준비 실험(신규 3건, 제외 확정) | `cc34d6a`, `d9c226f`, `b7dd150` | 전제 코드(`signal_assist`, `signal_start_guard`, `signal_tracking_shadow` 등)가 carrot-ryu에 없고, `cc34d6a`는 `longitudinal_planner.py`/`carrot_functions.py`(`XState.e2eStopPrepare = 6`)를 바꾸는 종방향 실험이다. 커밋 메모가 차량 배포 없음과 관측 3,348건 선별 통과 0건을 명시. 268차 신호등 24건과 같은 분류. |
| 제외 확정(268차 판정) | `4896f0d` | 한글 자모와 기호 글리프 추가가 실효 전부(`text` 인자는 호출부가 안 씀). 화면 글자 깨짐 증상이 있을 때만 필요했고 사용자가 제외로 확정. |
| 제외 확정(268차 판정) | 제외안 27건(신호등 인식 보조 24, eGPU/MDM 2, CAN-FD 1) | 268차 표의 판정 그대로 제외로 확정. 커밋 목록과 근거는 268차 표를 본다. |

- 체크포인트: 점검은 `b7dd150`까지 끝났다. 268차 판정의 확정 대기 항목은 없다. 다음 점검은 b7dd150 이후 신규 커밋부터이고 `git cat-file -t b7dd150`로 존재부터 확인할 것(carrot-ms는 재생성된다).
- 한계: 정적 확인이다. 신규 `signal_stop_prepare.py`, `signal_stop_prepare_runtime.py`, 테스트, docs 본문과 `d9c226f`, `b7dd150`의 diff 본문은 읽지 않았다(stat과 커밋 제목까지). 실차 검증: 미실시.

## 체크포인트: 2026-10-12 (269차) -- carrot-ms `8212379` carrot-ryu 반영 확정(760905a), 점검 체크포인트 28d2386 유지 (`4896f0d`와 제외안 27건은 확정 대기)

- 범위: 268차 판정안 후보 `8212379`("Qualify slower front-radar matches and retain braking-onset distance", carrot-wip 910bd82 체리픽)의 반영 결과 기록이다. 새 carrot-ms 점검은 하지 않았다(체크포인트는 28d2386 그대로, 다음 점검은 `git cat-file -t 28d2386`로 존재 확인부터).
- 반영 확정: 전체 이식(거리 기억 + 편안함 완화 + 레이더 `closing_range` 매칭)이 carrot-ryu 760905a(부모 110cff9, 10개 파일 +415/-4)로 push됐고 GitHub에서 확인했다.

| 분류 | 커밋 | 결과 |
|---|---|---|
| 반영 확정(전체) | `8212379` | carrot-ryu 760905a. 가져온 것: `long_mpc.py`, 신규 `longitudinal_braking_gap.py`, `radar_motion/controller.py`와 `primary.py`, 테스트 3개(`test_longitudinal_braking_gap.py` 신규, `test_longitudinal_gap_recovery.py` +23, `test_cutout_mpc_integration.py` +4), `docs/user/{en,ko}/cruise-gap.md`. 가져오지 않은 것: 업스트림의 `docs/longitudinal_approach_20261011.md`, `test_radar_corroboration.py`(carrot-ryu에 없는 파일이라 carrot-ryu용 `test_radar_closing_range.py` 신규 43줄로 대체). `test_cutout_mpc_integration.py`의 268차 hunk 충돌은 carrot-ryu 기준으로 맞춰 반영. 레이더 `closing_range` 부분은 `EnableRadarTracks` 0/-1에서 작동하지 않음(269cha 재확인, 이 기기 설정에서는 비작동). 검증: 관련 테스트 164건, 폐루프 시뮬레이션(실제 acados), 실차 미실시. 상세는 WIP.md 269cha. |
| 확정 대기(그대로) | `4896f0d` | 268차 판정안 유지(화면 글자 깨짐 증상이 있을 때만). 이 세션에서 사용자 답 없음. |
| 확정 대기(그대로) | 제외안 27건(신호등 인식 보조 24, eGPU/MDM 2, CAN-FD 1) | 268차 표 그대로. 이 세션에서 확정 답 없음. |

## 체크포인트: 2026-10-12 (268차) -- carrot-ms 0e7f299..28d2386 신규 29건 점검(판정안, 사용자 확정 대기), carrot-ryu 반영 없음 (체크포인트 0e7f299 -> 28d2386 점검 완료, 반영/제외 확정 대기)

- 점검 범위: `0e7f299..28d2386` 신규 29건(2026-10-10~10-12). 체크포인트 0e7f299는 commit으로 존재하고 HEAD의 조상이라 rebase는 없었다. 변경 파일은 `log --numstat`으로 읽었고 후보와 공용 경로는 diff 본문을 읽었다.
- 사용자 선택: 판정안을 본 뒤 "우선 기록"으로 답했다. 반영 여부와 제외 확정은 아직 받지 않았다. 아래 "제외"는 판정안이다.

| 분류 | 커밋 | 판정과 근거 |
|---|---|---|
| 후보(부분, 확정 대기) | `8212379` | 앞차 제동 시 간격 유지(`long_mpc.py` + 신규 `longitudinal_braking_gap.py`)는 모드와 무관하게 내 차에 작동한다. 레이더 `closing_range` 매칭은 `frontRadar` 전용이라 `EnableRadarTracks=0`에서 작동하지 않는다. `apply --check` 성공(controller/primary/long_mpc/gap_recovery 테스트), `test_cutout_mpc_integration.py` hunk 충돌, `test_radar_corroboration.py`는 carrot-ryu에 없음. 커밋 메시지가 실차/acados 검증 없음을 명시. 옵션: 보류 / long_mpc 쪽만 / 전체. 의견은 보류. 상세는 WIP.md 268cha. |
| 선택(가치 낮음) | `4896f0d` | 한글 자모와 기호 글리프 추가가 실효 전부(`text` 인자는 호출부가 안 씀). 적용은 가능. 네모 깨짐 증상이 있을 때만 필요. |
| 신호등 인식 보조 실험(24건) | `5f97f5b`, `84a2f7e`, `4ba2ee2`, `d8a9eff`, `13b6d78`, `528b130`, `ca378aa`, `30e42c8`, `f66a972`, `ec94fbb`, `ace1c84`, `e430957`, `897cac1`, `e46bd0e`, `83c8041`, `22cb9ea`, `cdefda8`, `5e61aae`, `885e292`, `908ae0a`, `b422197`, `28d2386`, `3b23621`, `4ca3de0` | 별도 신호 모델/신경망 관측기와 `modeld.py`, `CarrotPlanner` opt-in 훅(정지 강제 포함). carrot-ryu에 `signal_*` 파일이 없고 공용 `modeld.py` 경로를 건드린다. 커밋 자체가 재검증 실패/false green 진단 단계. `3b23621`은 modeld 미러 baseline 갱신, `4ca3de0`은 USB 클러스터 오버레이(클러스터 미사용). |
| eGPU / Mountain Dew | `c4575b3`, `7f3f315` | 내 차에 eGPU가 없다(111차 확인). `7f3f315`가 `c4575b3`를 사실상 되돌린다. |
| CAN-FD 차량 | `91f40a6` | CAN-FD StopReq 중 aReq 0 시험(`hyundaicanfd.py`, carrot-ryu에 없는 `stopping.py`). 내 차는 비 CAN-FD. |

- 체크포인트: 점검은 28d2386까지 끝났다. 다음 점검은 28d2386 이후 신규 커밋부터이고 `git cat-file -t 28d2386`로 존재부터 확인할 것(carrot-ms는 재생성된다). 8212379와 4896f0d의 반영 결정, 제외 27건 확정은 사용자 답을 기다린다.
- 한계: 정적 확인이다. 신호 계열 `signal_*.py` 본문, `process_config.py` 훅, `91f40a6`의 `stopping.py`와 `carrot_settings.json` diff 본문, docs diff는 읽지 않았다. 8212379는 `apply --check`와 코드 읽기까지만 했고 pytest는 돌리지 않았다. 실차 검증: 미실시.

## 체크포인트: 2026-10-10 (265차) -- carrot-ms a0698918..0e7f299 신규 23건 점검, 시동 직후 조향 차단 3건 이식(carrot-ryu d082d92 -> 353cc8e) · 제외 20건 확정 (체크포인트 a0698918 -> 0e7f299)

- 점검 범위: `a0698918..0e7f299` 신규 23건(2026-10-08~10-10). 체크포인트 a0698918은 commit이고 HEAD의 조상이라 rebase는 없었다. 변경 파일은 `diff-tree --name-status`(트리 기준)로 읽었고 반영 후보와 공용 경로는 diff 본문을 읽었다.
- 사용자가 고른 것: 판정안 중 "1번 진행. 나머지 제외 확정". 이식 3건(= 1개 수정), 제외 20건.

| 분류 | 커밋 | 판정과 근거 |
|---|---|---|
| 이식(carrot-ryu 353cc8e) | `7bc3c84`, `1ab76a5`, `0e7f299` | 시동 직후 입력 준비 전 조향 차단(`LateralStartupGate`). carrot-ryu `controlsd.py` 129행에 같은 AlwaysLateral 경로가 있고 가드가 없었다. 공용 부분만 이식하고 Hyundai CAN-FD `carcontroller.py` 변경, docs, AGENTS.md는 제외. 상세는 WIP.md 265cha. |
| eGPU / Mountain Dew | `9ef34d8`, `a877bc6`, `c2eafb0`, `2971071`, `13d4357`, `e4aea11`, `8e827cb`, `e18cd51`, `fe61994` | eGPU 모델 선택/복구/진단과 MDM2 CI다. 내 차에 eGPU가 없다(111차 확인). |
| Toyota / RAV4 | `ac314e0`, `f9ca034` | Toyota 전용이다. `cruise.py` 변경도 `brand == "toyota"` 조건이다. |
| CAN-FD 차량 | `32b1178` | Sorento HEV 카메라 팝업 필터(`hyundaicanfd.py`). 내 차는 비 CAN-FD. |
| Tesla | `2cb76e8`, `0c9827c` | Tesla 속도제한 컨트롤러와 테스트. |
| 기록 문서 | `9ac9e43` | 아이오닉5 신호 헤드 실험 기록 문서만 추가. |
| 테스트/CI 정리 | `89c870e`, `b8602f8` | loggerd 테스트 파이프 쓰기 검사, 사각지대 테스트 정렬. 동작 변경 없음. |
| YouTube 라이브 삭제 | `c95f5cd` | YouTube 라이브 기능 전체 삭제(62파일). 공용 파일(`services.py` 1줄, `params_keys.h` 3줄, `process_config.py` 27줄, loggerd/encoderd 삭제, `carrot_settings.json` 59줄)도 모두 YouTube 전용 삭제다(`loggerd.cc` 1줄은 수정, 본문 미확인). carrot-ryu에는 `CarrotYouTube*` 키 3개와 관련 코드가 남아 있어 반영하면 기능이 사라진다. 사용자 요청 없음. |
| Carrot Web / 설정 UI | `a5e028c`, `2c78e09` | 대시캠 업로드 파일 범위 선택, 설정 검색 UI(PR #536 병합 복구). 웹 UI 기능이고 주행 동작과 무관. 필요해지면 별도 판단. |

- 체크포인트: a0698918 -> 0e7f299. 다음 점검은 0e7f299 이후 신규 커밋부터이고, `git cat-file -t 0e7f299`로 존재부터 확인할 것(carrot-ms는 재생성된다).
- 한계: 정적 확인이다. eGPU/Toyota/Tesla 코드 본문과 웹 JS는 읽지 않았다. `c95f5cd`의 `loggerd.cc` 1줄 변경 본문과 `a5e028c`/`2c78e09`의 diff 본문은 읽지 않았다. 실차 검증: 미실시.

## 체크포인트: 2026-10-09 (264차) -- carrot-ms 체크포인트 변화 없음(a0698918), 후보 d14303d5 반영 완료 (carrot-ryu 1326f21 -> d082d92)

- carrot-ms 체크포인트: `a0698918` 그대로. 이번 세션은 신규 점검을 하지 않았다.
- 263차에서 "후보 유지"로 둔 `d14303d5`를 carrot-ryu에 반영했다. 반영 범위는 `selfdrived.py` 529행 한 줄 교체(+2/-1)이고, modeld 계측, docs, 테스트는 제외했다. 커밋은 `d082d92`(ryujmin97)다.
- 반영 근거: 사용자가 "d14303d5 코드 진행"으로 승인했다. 반영 전에 carrot-ryu 기준 앵커(529행, 앞 줄 문맥, 중복 적용 여부)를 확인했다.
- 검증: GitHub에서 직접 재조회했다(내용, 변경 파일 1개, 트리 5,449개, 파일 모드 100755). 실차 검증은 미실시다.
- 다음 점검: `a0698918` 이후 신규 커밋부터. 체크포인트 존재는 `git cat-file -t a0698918`로 먼저 확인할 것.

## 체크포인트: 2026-10-09 (263차) -- carrot-ms 9fe7fa5..a0698918 신규 31건 점검, 제외 30건 확정 · d14303d5 후보 유지 (carrot-ryu 반영 없음, 체크포인트 9fe7fa5 -> a0698918)

- 점검 범위: `9fe7fa5..a0698918` 신규 31건(2026-10-07~10-09, 대부분 ajouatom, 그 밖에 Hermes Agent, jixiexiaoge). 체크포인트 9fe7fa5는 carrot-ms blobless 클론에서 `git cat-file -t`가 commit이었고 `merge-base --is-ancestor`로 HEAD의 조상임을 확인해 rebase는 없었다. 변경량은 `git show --numstat --format=`의 합계다. carrot-ryu는 1326f21의 blobless 클론에서 앵커를 확인했다.
- 사용자가 고른 것: 판정안 중 "1번"(제외 확정 기록 + 체크포인트 이동, carrot-ryu 반영 없음). 제외는 30건으로 확정하고 d14303d5만 후보로 남긴다. 제외 목록에는 승인 전 "검토 필요/승인 필요"로 분류했던 a0698918, 673d5e74, Xiaoge 4건도 포함된다. Xiaoge 사용 여부는 확인하지 않았으므로, 필요해지면 재점검 대상으로 다시 본다.

| 분류 | 커밋 | 판정과 근거 |
|---|---|---|
| CAN-FD 전용 | `76deea3c`, `13ea21d5`, `44b5013f` | 변경이 `hyundaicanfd.py`, `safety_hyundai_canfd.h`와 CAN-FD 테스트다. 내 차(제네시스 DH 2015)는 비 CAN-FD 플랫폼이다. `13ea21d5`의 `stopping.py`는 carrot-ryu에 해당 경로가 없다. |
| 클러스터 USB / C4 전용 | `1763e6d0`, `3848ff89` | USB 클러스터 워커 코어 이동과 C4 mici UI 전용이다. 클러스터 HUD는 내 차에서 쓰지 않는다(181차 확인). |
| Jetlink / Jetson | `3a98ea32`, `ed38850b`, `6724c05f`, `e65cd8fa`, `f24c8328`, `cf6e6fc4`, `682ed680`, `767d3963`, `5c078bfa`, `cabb10a8`, `6f57ed3e`, `a1b6539c`, `dd2a045e` | Jetlink 어댑터, Jetson 업데이트, modeld mirror baseline 계열이다. carrot-ryu에 Jetlink 경로가 없다. |
| eGPU | `534636c5`, `63c10e11`, `9f4858b7` | eGPU 모델 선택, USB 재시도, CI다. 내 차에 eGPU가 없다(111차 확인). `534636c5`의 launch_chffrplus.sh, helpers.py 공용 변경도 eGPU 분기 안에 있어 이 판정은 eGPU 미보유 근거로 한다. |
| Tesla | `176c98fb`, `0448329a` | Tesla 전용이다. |
| 공용 경로, 검토 후 제외 | `a0698918` | camerad poll 구조 변경(`camera_qcom2.cc`, `spectra.cc`), HUD teardown, 기어 no-entry 알림 억제를 담는다. 커밋 본문에 실물 재연결과 점화 사이클 검증이 미완으로 적혀 있다. 공용 카메라 코드라 위험 대비 근거가 약하다. carrot-ryu `camera_qcom2.cc`에 poll 앵커가 있어 적용 자체는 가능하다. |
| 공용 경로, 검토 후 제외 | `673d5e74` | 운전자 카메라 사용 불가 배너 제거와 `dm_alerts.py` 삭제다. 안전 관련 알림 변경이라 사용자 승인 없이 반영하지 않는다. |
| Xiaoge (사용 여부 미확인) | `12e01eb5`, `986b4979`, `1c9351b5`, `4a2115dc` | Xiaoge 시동 게이트, 실행 방식, telemetry, ONNX BSD 분류기다. 내 차량에서 Xiaoge를 쓰는지 확인하지 않았다. 쓰지 않는다면 제외가 맞다. 쓴다면 `manager.py`, `process_config.py`, `card.py` 공용 변경을 따로 본다. |
| 기록 문서 | `a095cd59` | parked MDM2 복구 기록 문서다. 코드 변경이 없다. |

- 후보 유지: `d14303d5`(온라인 초기화 대기 6초 -> 10초, `selfdrived.py` 1줄 + modeld 로그 계측). carrot-ryu 529행 `DT_CTRL > 6.` 앵커가 있음을 확인했다. 커밋 본문에 "Device timing unvalidated"(기기 시간 미검증)라고 적혀 있다. 반영 미결정, 승인 필요한 코드 세션(HANDOFF.md 미완료 항목으로 이관 필요).
- 체크포인트: 9fe7fa5 -> a0698918. 다음 점검은 a0698918 이후 신규 커밋부터이고, 그때도 `git cat-file -t a0698918`로 체크포인트 존재부터 확인할 것.
- 한계: 정적 확인이다. 31건 전체의 변경 파일 목록(numstat)과 공용 경로 diff(`d14303d5`, `a0698918`, `673d5e74`, `12e01eb5`의 manager/process_config, `534636c5`의 launch_chffrplus.sh와 helpers.py)을 읽었다. 나머지 대형 커밋(`767d3963`, `176c98fb`, `4a2115dc` 등)은 파일 목록으로만 분류했다. 테스트, 빌드, pytest는 하지 않았다. 실차 검증 미실시. carrot-ryu 코드 변경 없음.

## 체크포인트: 2026-10-07 (262차) -- carrot-ms 0a67f68..9fe7fa5 신규 8건 점검, 모두 제외 확정 (carrot-ryu 반영 없음, 체크포인트 0a67f68 -> 9fe7fa5)

- 점검 범위: `0a67f68..9fe7fa5` 신규 8건(모두 ajouatom, 2026-10-06~07). 체크포인트 0a67f68은 carrot-ms(happymaj11r/openpilot) blobless `--no-checkout` 클론에서 `git cat-file -t`가 commit이었고 `merge-base --is-ancestor`로 HEAD의 조상임을 확인해 rebase는 없었다. 오래된 것부터 8b65fb9, a85912d, b4b2ded, 679e633, b72237d, 30ee43d, 22af6b2, 9fe7fa5 순이다. 변경량은 `git show --numstat --format=`의 합계다. carrot-ryu는 1326f21의 blobless 클론에서 `git ls-tree -r --name-only`로 파일 5,449개를 얻어 대조했고, 경로에 jetlink/jetson이 들어간 파일은 0개였다.
- 사용자가 고른 것: 판정안(제외 8건, 반영 후보 0건)을 보고 "제외승인 기록"을 택했다. 따라서 carrot-ryu 반영은 하지 않고 체크포인트를 0a67f68 -> 9fe7fa5로 올린다.

| 커밋 | 내용 | 변경량 | 판정과 근거 |
|---|---|---|---|
| `8b65fb9` | Support Jetlink protocol v3 while retaining deployed v2 Jetsons | 9 files +651/-13 | **제외.** 변경이 `modeld/jetlink/*`, `third_party/jetlink/*`, `tools/jetlink/*`, `common/jetlink_peer.py`, 문서 1개다. carrot-ryu에 해당 경로가 없다(파일명만 확인, 코드 본문은 읽지 않음). |
| `a85912d` | Gate Jetson startup on verified updates and add legacy migration wait | 30 files +1128/-69 | **제외.** Jetson 부팅 업데이트 검증과 웹 도구 카드다. 비 Jetlink 파일의 diff를 읽었다: `hardwared.py`(offroad 조건 `not_jetson_update_wait`과 알림, carrot-ryu에 없는 `common/jetson_maintenance.py`를 import), `params_keys.h`(`JetsonLegacyUpdatePending`, `Offroad_JetsonLegacyUpdate` 키 추가), `alerts_offroad.json`(알림 1개), 양쪽 `hud_renderer.py`(Jetlink 배지의 비ASCII 글꼴/크기 분기), `jetlink_status.py`(`update_badge`). carrot-ryu에는 `jetlink_status.py`와 `jetson_maintenance.py`가 없다. 웹 생성 번들(`tools.js` 등)은 읽지 않았다. |
| `b4b2ded` | Pin signed Jetson boot-update runtime release | 2 files +17/-5 | **제외.** `modeld/jetlink/host_release.json`과 문서 1개다(파일명만 확인). |
| `679e633` | Fix Jetson update wait card width and explain legacy check timing | 9 files +69/-36 | **제외.** Jetson 업데이트 대기 카드의 웹 UI/CSS와 생성 번들이다(파일명만 확인). |
| `b72237d` | Record parked Jetson migration activation and onroad return | 1 file +11/-0 | **제외.** 문서 1개다. |
| `30ee43d` | Show elapsed time and clarify legacy Jetson update wait | 12 files +234/-77 | **제외.** `common/jetson_maintenance.py`, 웹 카드, 테스트다(파일명만 확인). |
| `22af6b2` | Replace manual Jetson update wait with a Windows storage patch | 32 files +966/-659 | **제외.** a85912d의 수동 대기(hardwared 분기, `jetson_maintenance.py`, 웹 카드)를 제거하고 `tools/jetlink/*`와 Windows 인스톨러 기반 오프라인 부팅 패치로 바꾼다. `params_keys.h` diff는 읽었다: `JetsonLegacyUpdatePending`을 PERSISTENT에서 CLEAR_ON_MANAGER_START로 바꾸는 한 줄이다. |
| `9fe7fa5` | Document the published Jetson automatic update patch download | 1 file +30/-1 | **제외.** 문서 1개다. |

- 공통 근거: 8건 모두 Jetson 보조 장치(Jetlink)와 그 업데이트 경로다. 제외의 근거는 carrot-ryu에 Jetlink 관련 경로가 0개라는 점이다. 사용자가 Jetson 기기를 쓰는지는 이번 세션이 새로 확인하지 않았다.
- 체크포인트: 0a67f68 -> 9fe7fa5. 다음 점검은 9fe7fa5 이후 신규 커밋부터이고, 그때도 `git cat-file -t 9fe7fa5`로 체크포인트 존재부터 확인할 것(carrot-ms는 재생성될 수 있다).
- 한계: 정적 확인이다. 8건 전체의 변경 파일 목록(`--numstat`)은 읽었으나 diff는 위에 적은 비 Jetlink 파일만 읽었다. Jetlink/Jetson 코드 본문, 웹 JS, 테스트, 문서 본문은 읽지 않았다. pytest, py_compile, 빌드는 하지 않았다. 실차 검증 미실시. carrot-ryu 코드 변경 없음.

## 체크포인트: 2026-10-06 (254차) -- carrot-ms 95d07bc..0a67f68 신규 7건 점검, 모두 제외 확정 (carrot-ryu 반영 없음, 체크포인트 95d07bc -> 0a67f68)

- 점검 범위: `95d07bc..0a67f68` 신규 7건(모두 2026-10-06). 체크포인트 95d07bc는 carrot-ms blobless `--no-checkout` 클론에서 `git cat-file -t`가 commit이었고 `merge-base --is-ancestor`로 HEAD의 조상임을 확인했다. `95d07bc..HEAD`는 7건이고 모두 2026-10-06이다(8ad0440, 64311be, 20ff21f, 7fb0f19, 311c58a, e4b35cc, 0a67f68 순). 변경량은 `git show --numstat --format=`의 합계다. carrot-ryu는 670f72c의 blobless `--no-checkout` 클론에서 `git ls-tree -r --name-only HEAD`로 파일 5,449개와 이름 일치 여부를 확인했고, 필요한 파일은 `git show HEAD:<경로>`로 읽었다.
- 사용자가 고른 것: 사용자가 판정안(제외 7건, 반영 후보 0건)을 보고 "제외 확정 기록"을 택했다. e4b35cc를 후보로 남기자는 선택은 하지 않았다. 따라서 carrot-ryu 반영은 하지 않고 체크포인트를 95d07bc -> 0a67f68로 올린다.

| 커밋 | 작성자 | 내용 | 변경량 | 판정과 근거 |
|---|---|---|---|---|
| `8ad0440` | ajouatom | Reduce Jetlink hotplug blocking and display memory overhead | 6 files +364/-9 | **제외.** 변경 파일이 `modeld/jetlink/{daemon,link,model}.py`, `tools/jetlink/{hud_protocol,test_hotplug_resources}.py`, 문서 1개다. carrot-ryu 670f72c의 5,449개 파일 중 경로에 jetlink/jetson이 들어간 것은 0개다. |
| `64311be` | ajouatom | Run Jetson-attached HUD independently and show thermal warnings | 11 files +303/-23 | **제외.** `tools/jetlink/*` 중심이다(파일명만 확인). 그 밖에 `carrot_settings.json`과 `docs/user/{en,ko}/settings.md`, 문서 1개가 있으나 이 세션은 그 diff를 읽지 않았다. |
| `20ff21f` | ajouatom | Pin signed Jetson HUD temperature release | 2 files +15/-5 | **제외.** `modeld/jetlink/host_release.json`과 문서 1개다. |
| `7fb0f19` | ajouatom | Bound eGPU startup retries and preserve timeout diagnostics | 24 files +436/-51 | **제외.** `modeld.py` diff를 읽었다: `if USBGPU:` 분기 안에서 precompiled 모델의 초기화 시도를 6회에서 2회로 줄이는 변경이다. 신규 `egpu_diagnostics.py`, `egpu_worker_progress.py`, `generic_model_runtime.py`, `local_gpu_warp.py`는 carrot-ryu에 없다(경로 일치 0개, `precompiled_runner`는 2개 있음, 구버전 스택). 제외 근거는 파일 부재가 아니라 eGPU 미보유다(WIP_SYNC.md 111차 "사용자가 eGPU 미보유 확인", 233차 `dab4f89` 제외). |
| `311c58a` | Hermes Agent | Refresh the modeld mirror baseline for bounded precompiled eGPU retries | 1 file +9/-4 | **제외.** 7fb0f19를 가져오지 않으므로 필요 없다(제목과 변경량만 확인, diff는 읽지 않음). |
| `e4b35cc` | jominki354 | web work (#533) | 18 files +711/-122 | **제외 제안.** 변경 파일이 화면 녹화 서버(`screenrecord/catalog.py`, `routes.py`), 웹 JS·CSS, 번역 3종이다(생성 번들 제외 13개 파일명 확인, diff는 읽지 않음). 주행 제어 경로가 아니다. 가져오려면 수동 병합과 `node build.mjs` 번들 재생성(9절)이 필요하다. |
| `0a67f68` | ajouatom | Keep CCNC cluster TX counter independent of RX snapshots | 3 files +94/-1 | **제외.** 코드 변경은 `hyundaicanfd.py`의 `create_ccnc_messages` 안 CCNC_0x162 한 곳이다(RX에서 COUNTER를 한 번 빼 `rx_counter`로 전달). carrot-ryu `hyundaicanfd.py` 884행에 같은 구버전 블록이 있다. 호출부는 `opendbc_repo/opendbc/car/hyundai/carcontroller.py` 526행이고 들여쓰기로 496행 `if self.CP.flags & HyundaiFlags.CANFD:` 블록 안임을 확인했다. 제네시스 DH 2015(`HYUNDAI_GENESIS`, `values.py` 239~246행)의 플래그는 `CHECKSUM_6B | LEGACY`라 이 경로가 실행되지 않는다. |

- 체크포인트: 95d07bc -> 0a67f68. 다음 점검은 0a67f68 이후 신규 커밋부터이고, 그때도 `git cat-file -t 0a67f68`로 체크포인트 존재부터 확인할 것(carrot-ms는 재생성될 수 있다).
- 한계: 정적 확인이다. 파일 목록과 일부 diff만 읽었다: 8ad0440, 64311be, 20ff21f는 파일명과 carrot-ryu 경로 존재 여부만 봤고 Jetlink 코드 본문과 `carrot_settings.json` diff는 읽지 않았다. 7fb0f19는 `modeld.py` diff만 읽었고 나머지 코드·테스트·워크플로·문서는 읽지 않았다. 311c58a와 e4b35cc는 제목, 변경량, 파일명만 봤다. 0a67f68은 `hyundaicanfd.py` hunk만 읽었고 테스트 파일은 읽지 않았다. DH 2015가 비 CAN-FD라는 판단은 `values.py` 정의 기준이며 기기 로그로 확인한 것이 아니다. pytest, py_compile, 빌드는 하지 않았다. 실차 검증 미실시. carrot-ryu 코드 변경 없음.

## 체크포인트: 2026-10-05 (251차) -- carrot-ms 47d35da..95d07bc 신규 3건 점검, 모두 제외 제안 (carrot-ryu 반영 없음, 체크포인트 47d35da -> 95d07bc)

- 점검 범위: `47d35da..95d07bc` 신규 3건(모두 ajouatom, 2026-10-05). 체크포인트 47d35da의 존재를 `git cat-file -t`로 확인했고 부모 사슬 47d35da -> 37f39fc -> c185343 -> 95d07bc라 rebase는 없었다.
- `37f39fc` Fix offline device clock floor before startup builds (6 files +178/-1): 제외 제안. 부팅 시 시계를 HEAD 커밋 시각 이상으로 올리는 `build_time.py`와 `launch_chffrplus.sh` 호출이다. carrot-ryu `launch_chffrplus.sh`에는 `run_startup_command`/`show_startup_failure`가 없고 `test_launch_order.py` 앵커도 달라 줄 패치로 들어가지 않는다. sudo로 시계를 바꾸는 부팅 경로 변경이라 위험 대비 이득이 불분명하고, upstream 문서도 AGNOS 실기기 검증은 하지 않았다고 적었다. 필요해지면 carrot-ryu 구조에 맞춰 따로 포팅한다.
- `c185343` Show single JotPluggler logs from zero seconds (1 file +21): 제외. PC 로그 뷰어 변경이다.
- `95d07bc` Corroborate stopped leads without trusting inconsistent corner motion (4 files +612/-2): 제외 제안. 앞/코너 레이더 쌍 판정 변경이라 코너 레이더가 있는 차량에서만 의미가 있다(`corner_radar_enabled`는 hyundai, `enable_corner_radar > 0`, `extFlags & CORNER_RADAR_FLAGS` 필요). 내 차는 비 CAN-FD라 해당 없을 가능성이 높고, carrot-ryu `primary.py`에는 `preferred_identity` 앵커도 없다.
- 사용자가 고른 것: 판정안은 Claude가 제시했고 사용자는 "기록"을 택해 제외로 기록했다. carrot-ryu 반영은 하지 않았다.
- 체크포인트: 47d35da -> 95d07bc. 다음 점검은 95d07bc 이후 신규 커밋부터이고, 그때도 `git cat-file -t 95d07bc`로 체크포인트 존재부터 확인할 것.
- 한계: 정적 분석(diff 읽기, carrot-ryu 670f72c 파일/앵커 grep)이다. `primary.py` 전체 줄 단위 비교, 기기의 코너 레이더 설정값 확인, pytest는 하지 않았다. 실차 검증 미실시.


## 체크포인트: 2026-10-05 (250차) -- carrot-ms 47d35da 부분 반영: carrot-ryu 670f72c (체크포인트 06639e5 -> 47d35da)

- 점검 범위: `06639e5..47d35da`는 `47d35da`(ajouatom, 2026-10-05 10:06:50 +0900, Limit extra following headroom hold to a smooth distance band, cherry-pick of be1a944, 10 files +316/-61) 1건이다. 부모가 06639e5라 rebase는 없었다.
- 반영한 것: 코드 3개 파일(carrot-ryu `670f72c54422395838e725c9297e0283097601e2`, 부모 `f9ffbc2`, 3 files: `longitudinal_gap_recovery.py` 38/20, `long_mpc.py` 3/2, `test_longitudinal_gap_recovery.py` 162/14). 내용은 간격 헤드룸 유지를 기준 거리(속도 x TF + 정지 간격)의 1.2배까지 유지하고 1.5배까지 부드럽게 푸는 거리 대역과 `stop_distance` 전달이다. `J_EGO_COST`는 12.0 그대로.
- 가져오지 않은 것: `carrot_settings.json` 설정 문구(이전 대화 글 기준 10곳), 문서 5개(`docs/longitudinal_gap_hold_band_20261005.md`, `docs/user/{en,ko}/{cruise-gap,settings}.md`), `AGENTS.md`. 커밋 메시지는 `settings text and docs not ported`. 개별 사유는 이 세션에 없다. 이 중 `carrot_settings.json`은 동작 코드가 아니라 설정 설명이다.
- 사용자가 고른 것: 이전 대화에서 요청과 승인이 있었고(이 세션에는 그 맥락이 없다), 이 세션에서 사용자는 devnotes 기록을 택했다.
- 체크포인트: 06639e5 -> 47d35da. 이 세션이 본 carrot-ms HEAD는 c1853434c7634b4e154c244b8832a4153508721a이고 47d35da 이후 신규 2건 `37f39fc`(Fix offline device clock floor before startup builds), `c185343`(Show single JotPluggler logs from zero seconds)은 제목만 봤고 점검하지 않았다. 다음 점검은 47d35da 이후 신규 커밋부터이고, 그때도 `git cat-file -t 47d35da`로 체크포인트 존재부터 확인할 것.
- 한계: 이 세션은 pytest를 돌리지 않았다(이전 대화 글: 같은 blob에서 116 passed, 20 passed). upstream 대비 줄 단위 비교는 `long_mpc.py` hunk만 했다. 실차 검증 미실시.

## 체크포인트: 2026-10-05 (247차) -- carrot-ms 06639e5 테스트 부분 변형 반영: carrot-ryu 0a1ad62 (새 점검 없음, 체크포인트는 06639e5 그대로)

- 반영 대상: `06639e5`(Raise ACC MPC jerk cost to 20 for a driving trial) 중 테스트 2개 수정 부분. upstream처럼 하드코딩 `J_EGO_COST` 5를 지우고 운영 소스 `long_mpc.py`의 `J_EGO_COST`를 AST로 읽게 했다(carrot-ryu `0a1ad62c44cf9aa7d5587fb5921abeb0710805b9`, 부모 `e85b318`, 2 files 각 +4/-2: `selfdrive/carrot/tests/test_cutout_mpc_integration.py`, `selfdrive/controls/tests/test_longitudinal_gap_recovery.py`). carrot-ryu에는 `GATE_` 대입이 더 있어 upstream 줄 단위 patch가 아니라 같은 방식의 문자열 치환으로 만들었다고 이전 대화 글에 적혀 있다. 운영 코드는 건드리지 않았다.
- 이미 반영된 것: 246차의 `J_EGO_COST` 5.0 -> 12.0(운영 상수, upstream 20과 다름). 이번 보정으로 테스트가 12를 따라간다.
- 가져오지 않은 것: 문서 `docs/longitudinal_jerk_cost_trial_20261004.md`(여전히 미반입). upstream과 다른 점은 운영 상수 12(upstream 20)뿐이다.
- 사용자가 고른 것: 이전 대화에서 요청과 승인이 있었고(이 세션에는 그 맥락이 없다), 이 세션에서 사용자는 "푸시완료"와 "진행"이라고 했다.
- 체크포인트: 변경 없음(06639e5). 다음 점검은 06639e5 이후 신규 커밋부터이고, 그때도 `git cat-file -t 06639e5`로 체크포인트 존재부터 확인할 것.
- 한계: 이 세션은 push를 GitHub 조회로 확인했을 뿐 pytest를 다시 돌리지 않았다(이전 대화 글: 대상 2개 파일 98 passed 전후 동일). 실차 검증 미실시(테스트만 변경).

## 체크포인트: 2026-10-04 (246차) -- carrot-ms 06639e5 변형 반영: carrot-ryu `J_EGO_COST` 5.0 -> 12.0 (20이 아님, 새 점검 없음, 체크포인트는 06639e5 그대로)

- 반영 대상: `06639e5`(Raise ACC MPC jerk cost to 20 for a driving trial). upstream 값 20을 그대로 가져오지 않고 사용자가 고른 12.0으로 carrot-ryu `long_mpc.py` 43행 한 줄만 바꿨다(carrot-ryu `e85b318fd99df5dbc710d43b85b4abd6ec51052f`, 부모 `11d7e8904eb227bbde3875cc7df61c260c603183`, 1 file +1/-1). carrot-ms와 같은 값이 아니므로 이후 carrot-ms 동기화 때 이 줄은 upstream과 다름이 정상이다.
- 사유: 이전 대화에서 J=20은 `test_longitudinal.py`에 서브테스트 실패 1건을 더하고(7 failed -> 8 failed, "Crashed") 앞차 급정지 시뮬레이션에서 aggressive/standard 최소 간격이 0.15/0.14 m로 충돌했다는 결과가 있었다(이 세션에서 재측정하지 않음). 이 세션에서 J=12를 같은 pytest로 비교했고 변경 전후 실패 목록이 같았다(test_longitudinal.py 7 failed, 관련 종방향 11개 파일 1 failed / 426 passed 둘 다 동일).
- 같이 가져오지 않은 것: `06639e5`의 테스트 2개 수정(하드코딩 5를 운영 소스에서 읽게 함)과 문서 `docs/longitudinal_jerk_cost_trial_20261004.md`. carrot-ryu 두 테스트의 `J_EGO_COST` 5 하드코딩(31행, 33행)은 그대로다(HANDOFF.md 미완료 43번).
- 사용자가 선택한 것: 값 12("12정도면 좋을듯한데")와 제안(pytest 비교 후 코드 스크립트, Termux). 245차 판정안의 "후보 유지"는 이 반영으로 "변형값 12로 반영"이 됐다. 실행 후 GitHub 직접 확인으로 반영을 확인했다(WIP.md 246cha 6번).
- 체크포인트: 변경 없음(06639e5). 다음 점검은 06639e5 이후 신규 커밋부터이고, 그때도 `git cat-file -t 06639e5`로 체크포인트 존재부터 확인할 것.
- 한계: 샌드박스 pytest이며 실차 검증 미실시. 성격별 유효 가중치(jerk_factor, jerk_cost_factor)는 읽지 않았다(WIP.md 246cha 7번).

## 체크포인트: 2026-10-04 (245차) -- carrot-ms a2139b7..06639e5 신규 6건 점검 (제외 5건, 06639e5 후보 유지, 코드 변경 없음, 사용자는 "너의 제안대로 진행"을 택함)

- 점검 범위: carrot-ms(happymaj11r/openpilot) HEAD 06639e5939bf14f82e0b439a7aedc9c247224c99, 체크포인트 a2139b7는 존재하고 HEAD의 조상(rebase 없음), `a2139b7..HEAD` 6건(오래된 순, 모두 2026-10-04): `83ba935`, `f458f6b`, `b16e0b7`, `c43ecf1`, `92f3076`(작성자 Hermes Agent, 나머지는 ajouatom, 모두 cherry-pick 표기이나 92f3076은 없음), `06639e5`.
- `06639e5`(ACC MPC `J_EGO_COST` 5.0 -> 20.0 여러 날 주행 시험, 4 files +38/-5): 공유 ACC MPC 변경이다. carrot-ryu `long_mpc.py` 43행도 5.0이고 `set_weights` 구조가 같아 상수 한 줄로 적용 가능하지만 파일 blob이 달라(f4f81e2 대 a3706e3, carrot-ryu 고유 리드 감속 게이팅) 통째 교체는 안 된다. 두 테스트(test_longitudinal_gap_recovery.py 31행, test_cutout_mpc_integration.py 33행)는 carrot-ryu에서 `J_EGO_COST` 5를 하드코딩해 상수만 바꾸면 어긋난다. upstream 근거는 오프라인 재구성이고 초기 최대 감속은 낮아지나 일부 구간 해제 지연과 정지 판정 지연이 문서에 적혀 있다. 이 기기 실차 근거 없음. 판정안: 후보 유지(반영 미결정, 승인 필요한 코드 세션, HANDOFF.md 미완료 42번). 되돌리기는 5.0 복원.
- `f458f6b`(panda H7 안전모드 전환 때 CAN 컨트롤러 재초기화 생략, 8 files +411/-21): 보존 조건이 ELM327에서 `SAFETY_HYUNDAI_CANFD`로의 전환뿐이라 내 차(비 CAN-FD)는 그 분기를 타지 않는다. 다만 `can_set_mode()` 래퍼, 모든 모드의 `safety_can_transition` 시리얼 출력, H7 공통 `can_init`·슬립 종료 대기 상한이 함께 들어가고 panda 펌웨어 빌드·설치가 필요하다. 237차 `a7fa8fb`, 244차 `a2139b7`과 같은 CAN-FD 계열이다. 판정안: 제외 제안.
- `b16e0b7`(외부 HUD와 웹 카메라 동시 사용 허용, 16 files +131/-42): carrot-ryu에 `CarrotVisionEnabled` 설정이 없고 `enable_webrtc`가 `DisableDM == 2` 조건이라 diff가 붙지 않으며 181차에 사용자가 클러스터 HUD 미사용을 확인했다. 판정안: 제외 제안.
- eGPU 3건 `83ba935`(진단 첨부, 7 files +337/-0), `c43ecf1`(런타임 전달 복구, 18 files +438/-94), `92f3076`(modeld 미러 baseline 2줄): 111차에 사용자가 eGPU 미보유를 확인했고 233차 `dab4f89`도 같은 이유로 제외했다. 판정안: 제외 제안.
- 체크포인트: a2139b7 -> 06639e5. 다음 점검은 06639e5 이후 신규 커밋부터이고, 그때도 `git cat-file -t 06639e5`로 체크포인트 존재부터 확인할 것.
- 이 판정안은 Claude가 제시했고 사용자는 "너의 제안대로 진행"을 택했다(응답 끝의 반영/기록 두 선택지 중 어느 쪽인지는 명시하지 않아 기록으로 해석). 제외 5건은 제외로 기록하고 06639e5는 후보로 유지하며 carrot-ryu에는 반영하지 않는다.
- 한계: 읽은 것은 메시지, 변경 파일 목록, `06639e5` diff 전체, `f458f6b`의 panda 6개 파일과 문서 diff, `b16e0b7`의 `process_config.py`·`stream.py`·`carrot_settings.json`·문서 diff다. eGPU 3건은 diff를 읽지 않았고 테스트 파일, JS·번역 변경, 적용 시뮬레이션, pytest는 하지 않았다(WIP.md 245cha 8번).

## 체크포인트: 2026-10-04 (244차) -- carrot-ms a7fa8fb..a2139b7 신규 1건 점검 (제외 제안, 코드 변경 없음, 사용자는 "기록"을 택함)

- 점검 범위: carrot-ms(happymaj11r/openpilot) HEAD a2139b7742df1e79e4f97491d6b12e892d096c27, 체크포인트 a7fa8fb는 존재하고 HEAD의 조상(rebase 없음), `a7fa8fb..HEAD` 1건: `a2139b7`(작성자 ajouatom, 2026-10-04 11:40:23 +0900, cherry-pick 표기 a32a570).
- `a2139b7`(Recover CAN-FD camera TX templates after startup receive gaps, 3 files +222/-9): 시동 직후 CAN 수신 공백으로 CAN-FD 카메라 TX 템플릿(LFA, LFA_ALT, LFAHDA_CLUSTER, ADRV_0x161/0x200/0x1ea/0x160, CCNC_0x162) 등록이 ControlsReady 121/122 한 번에 실패하면 그 세션 내내 빠지던 문제를 `carstate.py`의 새 탐색 함수로 계속 재탐색하게 고친다. 호출은 `canfd and self.CP.flags & HyundaiFlags.CANFD` 조건 안에만 있고 대상도 CAN-FD 전용이다. 내 차(제네시스 DH 2015, carrot-ryu `HYUNDAI_GENESIS` = 비 CAN-FD 플랫폼)에는 해당 없다. 237차 a7fa8fb(CAN-FD 클러스터 직접 TX 옵션)의 후속 보정이다. 판정안: 제외 제안.
- 체크포인트: a7fa8fb -> a2139b7. 다음 점검은 a2139b7 이후 신규 커밋부터이고, 그때도 `git cat-file -t a2139b7`로 체크포인트 존재부터 확인할 것.
- 이 판정안은 Claude가 제시했고 사용자는 "기록"을 택했다. 제외로 기록하며 carrot-ryu에는 반영하지 않는다.
- 한계: 읽은 것은 메시지, 변경 파일 목록, 문서와 carstate.py diff 전체, 테스트 파일 앞 30줄 정도다. 테스트 나머지는 읽지 않았고 carrot-ryu의 carstate.py와 대조하지 않았다(WIP.md 244cha 3~5번).

## 체크포인트: 2026-10-03 (237차) -- carrot-ms d0a4038..a7fa8fb 신규 2건 점검 (둘 다 제외 제안, 코드 변경 없음, 사용자는 "기록"을 택함)

- 점검 범위: carrot-ms(happymaj11r/openpilot) HEAD a7fa8fbcb24f78f4db676c287b23100586fc2895, 체크포인트 d0a4038은 존재하고 HEAD의 조상(rebase 없음), `d0a4038..HEAD` 2건: `1d5f431`, `a7fa8fb`(작성자 ajouatom, 2026-10-03, 모두 cherry-pick 표기).
- `1d5f431`(C3 UI가 core7을 낮은 우선순위로 공유, 8 files +69/-18): C3(tici/tizi) 온로드 UI 친화도를 cores 0,1,2,3,6,7로 확장하고 `DisplayScheduler`에 `extra_onroad_cores`를 추가한다. carrot-ryu에 선행 파일 `display_scheduling.py`와 `docs/camera_core5_trial.md`가 없고, carrot-ryu `ui.py`는 `cores = {5}`와 `carrot_ui_sched` 방식이며 core7 UI 재배치를 금지하는 기존 주석과 테스트 취지가 있다(이 커밋은 해당 테스트를 삭제). 커밋 메시지가 기기 FPS와 모델/DM 영향 미검증이라고 밝힌다. 판정안: 제외 제안. UI fps 저하 조사(HANDOFF 미완료 29번)를 다시 열 때 참고만 한다.
- `a7fa8fb`(현대 CAN-FD 클러스터 메시지 직접 TX 옵션, 13 files +264/-15): `HyundaiCanfdClusterDirectTx`(기본 OFF) 설정이 켜진 CAN-FD CAMERA_SCC 차량에서만 동작하고 panda safety 헤더를 바꾼다. 내 차(제네시스 DH 2015, carrot-ryu `HYUNDAI_GENESIS` = 비 CAN-FD 플랫폼)에는 해당 없고 전제 문서 `canfd_cluster_rx_forwarding.md`도 carrot-ryu에 없다. 판정안: 제외 제안.
- 체크포인트: d0a4038 -> a7fa8fb. 다음 점검은 a7fa8fb 이후 신규 커밋부터이고, 그때도 `git cat-file -t a7fa8fb`로 체크포인트 존재부터 확인할 것.
- 이 판정안은 Claude가 제시했고 사용자는 확정 문구 없이 "기록"을 택했다. 반영 여부는 정하지 않았다.
- 참고(WIP_SYNC 범위 밖 관찰): 236차가 후보로 남긴 UI 배치 3건(eba4e37, 3456706, ef4ae2d)의 UI 부분집합(3 files +63/-0)이 carrot-ryu 11d7e89(2026-10-03 19:32 +0900, 부모 0f08f08)로 반영돼 있다. 승인 맥락과 검증은 이 세션에 없다(WIP.md 237cha 2번).
- 한계: 읽은 것은 메시지, 변경 파일 목록, `1d5f431`의 `display_scheduling.py`/`ui.py`/`test_carrot_ui_sched.py` diff, `a7fa8fb`의 interface.py/values.py/params_keys.h/safety 헤더 변경 줄과 문서 앞 25줄이다. 테스트 본문과 나머지 문서/설정은 읽지 않았다(WIP.md 237cha 4·5·7번).

## 체크포인트: 2026-10-03 (236차) -- carrot-ms 53d88ef..d0a4038 신규 5건 점검 (UI 배치 3건 후보 유지, 5a78d6f 후보 유지, d0a4038 제외, 코드 변경 없음, 사용자는 "1번"(기록)을 택함)

- 점검 범위: carrot-ms(happymaj11r/openpilot) HEAD d0a40384076cfe931c759db0cf5018d13c8bbc9c, 체크포인트 53d88ef는 존재하고 HEAD의 조상(rebase 없음), `53d88ef..HEAD` 5건: `eba4e37`, `5a78d6f`, `3456706`, `ef4ae2d`, `d0a4038`(작성자 ajouatom, 2026-10-03, 모두 cherry-pick 표기).
- UI 3건(`eba4e37` 라벨 캐시와 C3/C4 기하 배치, `3456706` 캐시 우회, `ef4ae2d` 캐시 제거와 네이티브 배치 유지): 순 효과는 5 files +84/-1(`path_geometry.py` +2, `native_geometry.py` +3, `_draw_native.pyx` +58, `tools/native_cpu/test_ui_geometry.py` +19, native-cpu.yaml). 새 Cython 함수 `project_path_batch`/`project_ribbon_batch`와 그 분기다. 캐시 파일(`geometry_cache.py`, `text_texture.py`)은 최종 트리에 없다. carrot-ryu 0f08f08의 `path_geometry.py` 0f1f096, `native_geometry.py` 17544b5, `_draw_native.pyx` 70ac9a7이 carrot-ms 53d88ef와 blob이 같아 이 부분은 그대로 얹힐 수 있는 상태로 보인다(적용해 pytest를 돌리지는 않았다). `application.py`(carrot-ryu 6d5a04f 대 carrot-ms 55c14fd), mici `augmented_road_view.py`(5370e98 대 82b5109)는 수동 병합 때문에 다르고, carrot-ms 쪽은 53d88ef와 d0a4038 사이에 바뀌지 않았다. 판정안: 후보 1건으로 유지, 반영 미결정(HANDOFF.md 미완료 39번). 기기 `_draw_native` 빌드 확인(미완료 38번) 뒤에 보는 것을 권한다.
- `5a78d6f`(레인 MPC 가드): `lane_model_speed.py` 신규와 `lateral_planner.py` 교체(+8/-9), 테스트 2개, 설정 설명문, Tucson 문서. 모델 속도 궤적이 차속 대비 70% 미만으로 붕괴하면 레인리스로 전환하고 1초 정상 확인 뒤 복귀한다. carrot-ryu `lateral_planner.py` 8f800a4는 carrot-ms 53d88ef판 42d7d3f와 `deque` import 한 줄만 달라 그대로 적용될 상태로 보인다. 이 가드는 레인 모드를 쓸 때만 의미가 있는데 사용자의 params_backup-1.json(백업 날짜 모름)에서 `UseLaneLineSpeed`는 '0'이다. 값 0이면 코드상 레인 모드를 쓰지 않아 효과가 없어 보이나 `useLaneLineSpeedApply`의 출처는 읽지 않았다. 근거는 Tucson 로그 1건과 같은 입력 재생이며 이 차량(DH 2015)에서 같은 현상이 있었는지는 모른다. 판정안: 후보 유지(반영 미결정, 승인 필요한 코드 세션).
- `d0a4038`(DM publication burst 수정, `dm2_cadence.py`/`dm2d.py`): DM2 계열이라 제외(217차 DM2 제외 확정, carrot-ryu에 dm2d.py 없다는 208·218차 기록). 본문 diff는 읽지 않았다.
- 체크포인트: 53d88ef -> d0a4038. 다음 점검은 d0a4038 이후 신규 커밋부터이고, 그때도 `git cat-file -t d0a4038`로 체크포인트 존재부터 확인할 것.
- 이 판정안은 Claude가 제시했고 사용자는 "1번"(결과를 devnotes에 기록하고 체크포인트를 올림)을 택했다. 반영 여부는 정하지 않았다.
- 한계: 읽은 것은 메시지와 변경 파일 목록, UI 순 diff 5개 파일, `5a78d6f` 코드 diff(`AGENTS.md`, `carrot_settings.json`, `lane_model_speed.py`, `lateral_planner.py`)다. 문서와 테스트 본문, `d0a4038` diff는 읽지 않았다(WIP.md 236cha 8번).

## 체크포인트: 2026-10-03 (235차) -- carrot-ms UI 렌더링 최적화 후보 4건(45496f4, 8cb96d7, 63f4ce4, 53d88ef)의 UI 부분집합이 carrot-ryu 0f08f08로 반영됨 (사용자 실행, 이 세션은 GitHub로 독립 확인만, 코드 변경 없음, carrot-ms 점검 없음)

- 점검 범위: 없음. carrot-ms 체크포인트는 53d88ef 그대로이고 이 세션에서 carrot-ms를 조회하지 않았다(다음 점검은 53d88ef 이후 신규 커밋부터이고, 그때도 `git cat-file -t 53d88ef`로 체크포인트 존재부터 확인할 것).
- 상태 변경: 233차가 후보 유지(반영 미결정)로 둔 4건이 carrot-ryu 0f08f08(부모 76b182a, 16 files +932/-186, 수정 10 + 신규 6, 메시지 `carrot: port carrot-ms UI render optimizations (45496f4, 8cb96d7, 63f4ce4, 53d88ef), UI-only subset`)에 UI 부분집합으로 들어갔다. 234차가 정리한 선택지 중 무엇을 어떻게 정했는지의 결정 기록과 반영 스크립트는 이 세션에 없다. 커밋 내용은 4건 모두다(그리기 배치 45496f4+8cb96d7, 기하 63f4ce4, 텍스트 캐시·셰이더 uniform·녹화 타깃 해제 53d88ef).
- 반영하지 않은 것(커밋 파일 목록에 없음): `proclogd.py`, `system/proclog_smaps.py`, `cereal/log.capnp`(memPssMonoTime), CI 워크플로, `tools/`.
- carrot-ryu 0f08f08의 blob(다음 점검에서 carrot-ms의 같은 경로와 대조할 기준값): `SConstruct` 778b9e9, `openpilot/selfdrive/ui/mici/onroad/augmented_road_view.py` 5370e98, `openpilot/selfdrive/ui/mici/onroad/model_renderer.py` 545efca, `openpilot/selfdrive/ui/onroad/model_renderer.py` db6cf62, `openpilot/selfdrive/ui/onroad/path_geometry.py` 0f1f096, `openpilot/selfdrive/ui/road_markings.py` 90e6f1c, `openpilot/selfdrive/ui/tests/test_ui_render_costs.py` d777726, `openpilot/system/ui/lib/_draw_native.pyx` 70ac9a7, `openpilot/system/ui/lib/application.py` 6d5a04f, `openpilot/system/ui/lib/native/SConscript` 2e770e5, `openpilot/system/ui/lib/native_draw.py` 8e1a17a, `openpilot/system/ui/lib/native_geometry.py` 17544b5, `openpilot/system/ui/lib/native_text.py` e81322e, `openpilot/system/ui/lib/shader_polygon.py` 327dee9, `openpilot/system/ui/lib/text_draw.py` 745d3b0, `openpilot/system/ui/lib/text_measure.py` 8f62c50.
- 수동 병합 지점(234차 기록과 일치함을 diff로 확인): `SConstruct` 1줄(290행), mici `augmented_road_view.py`, `application.py`(`_release_unused_render_texture()` 호출 884행이 `_temp_capture_*` 블록 889행 앞), 테스트 fixture 3속성(`test_ui_render_costs.py` 46행).
- 다음 점검 때: carrot-ms가 `model_renderer.py`(C3/mici), `shader_polygon.py`, `text_draw.py`, `text_measure.py`, `path_geometry.py`, `road_markings.py`, `application.py`, mici `augmented_road_view.py`를 또 바꾸면 위 blob과 먼저 대조한다. `application.py`는 carrot-ryu 고유의 54cha 일회성 캡처가 있어, upstream 변경이 프레임 시작 부분을 건드리면 순서(해제 -> 캡처용 텍스처 생성 -> begin_texture_mode)부터 확인한다.
- 한계: 반영본과 carrot-ms 53d88ef의 같은 경로 blob 비교는 하지 않았다. 콤마 C3 SCons 빌드(`_draw_native*.so` 생성), pytest(0f08f08), 픽셀 비교, fps 효과는 확인되지 않았다(WIP.md 235cha 7번).
- 재검토 조건: 기기에서 `_draw_native` 빌드가 실패하거나 UI 화면/fps가 나빠지면 `git revert 0f08f08`(새 커밋, force 아님) 여부를 사용자가 결정한다. 0f08f08 뒤 커밋이 같은 파일을 건드렸다면 충돌할 수 있다.

## 체크포인트: 2026-10-03 (234차) -- UI 렌더링 최적화 후보 4건(45496f4, 8cb96d7, 63f4ce4, 53d88ef)을 carrot-ryu 76b182a 위에 샌드박스 임시 사본으로 병합 시뮬레이션하고 pytest 실행 (사용자 승인 없는 시뮬레이션, 코드 반영 미결정, carrot-ryu 코드 변경 없음)

- 점검 범위: 233차 체크포인트와 같다(carrot-ms 128d58d..53d88ef, 체크포인트는 53d88ef 그대로). 이번엔 후보로 남긴 4건의 UI 쪽 diff(`system/ui`, `selfdrive/ui`, `SConstruct`)를 끝까지 읽고 carrot-ryu 76b182a 사본에 수동 병합해 pytest를 돌렸다. CI 워크플로, `proclogd.py`, `proclog_smaps.py`, `cereal/log.capnp`는 UI와 무관해 제외했다. 45496f4의 문서 3개는 읽지 않았다.
- 결과: 4건은 그대로 얹을 수 없다. 수동 병합이 필요한 곳은 `SConstruct`(등록 줄 위치), mici `augmented_road_view.py`(import 줄 컨텍스트와 `timing.finish()` 호출), `application.py`다.
- `application.py` 충돌: carrot-ryu의 54cha 일회성 캡처(`_temp_capture_*`)와 53d88ef의 `_release_unused_render_texture()`의 순서 문제다. upstream 위치(프레임 시작)에 그대로 두면 캡처용 텍스처를 곧바로 해제하므로, 해제 호출을 캡처 블록 앞으로 옮겨야 한다(음성 대조: 순서가 틀리면 캡처 콜백 0회, `pending` 영구 True). 53d88ef의 새 테스트 `test_ui_render_costs.py`의 녹화 fixture는 `_temp_capture_*` 속성 3개가 없어 4건 실패하므로 fixture에 3줄을 더해야 한다(코드 결함은 아님).
- carrot-ryu에는 `tools/` 폴더가 없어 `tools/native_cpu`와 빌드 스크립트를 가져올 수 없다. 반영해도 upstream의 CI 검증 경로는 따라오지 않는다.
- pytest(Linux x86, Python 3.13 샌드박스): 베이스라인 `selfdrive/ui/tests` 209 passed / 86 skipped, 병합본 223 passed(Python 경로와 `_draw_native` 빌드 후 모두), 폴백 강제(`CARROT_UI_NATIVE=0 CARROT_UI_TEXT_NATIVE=0`, `tools/native_cpu` 포함) 304 passed, upstream `tools/native_cpu` 81 passed, `system/ui/lib/tests` 베이스라인·병합본 61 passed / 1 xfailed.
- 한계: 콤마 C3(ARM)의 SCons 빌드와 실행, 실제 화면 픽셀 비교, 문서의 36,304개 폴리곤 일치, 실차 검증은 하지 않았다. 샌드박스에는 scons가 없어 Cython 확장을 setuptools로 따로 빌드했다. C3 주행 fps 개선은 입증되지 않았다(233차의 `c5ed0b9`·`ui_text_optimization` 근거 그대로).
- 반영 여부: 결정하지 않았다. 선택지는 4건 모두 반영(코드 반영 스크립트), 또는 45496f4+8cb96d7·63f4ce4만 먼저 반영하고 53d88ef(`application.py` 병합과 텍스트 캐시)는 미루기이며, 어느 쪽이든 기기에서 `_draw_native.so`의 SCons 빌드 확인이 먼저다. 반영하려면 사용자 승인 뒤 코드 세션(5절).
- 재검토 조건: 233차와 같다. 반영하기로 하면 이후 점검에서 `model_renderer.py`·`shader_polygon.py`·`text_draw.py`·`application.py`의 blob부터 carrot-ms와 비교한다.

## 체크포인트: 2026-10-03 (233차) -- carrot-ms 128d58d..53d88ef 신규 14건 판정: 10건 제외, UI 렌더링 최적화 4건(45496f4, 8cb96d7, 63f4ce4, 53d88ef) 후보 유지 (사용자 승인, 코드 변경 없음)

- 점검 범위: 직전 체크포인트(228차 계속2)의 128d58d부터 carrot-ms HEAD 53d88ef99ad5eb65ba6a4c51571a592540190bd1까지 14건. blobless depth 120 fetch에서 `git cat-file -t 128d58d`(commit)와 `git merge-base --is-ancestor 128d58d HEAD`(참)를 확인해 재생성(rebase)은 없었다. 오래된 순으로 3020aea, 833808b, 3168e10, c61b553, bbab4ca, 35b934b, d55d305, dab4f89(2026-10-02), 21d6135, 45496f4, 8cb96d7, c5ed0b9, 63f4ce4, 53d88ef(2026-10-03). 다음 점검은 53d88ef 이후 신규 커밋부터이고, 그때도 `git cat-file -t 53d88ef`로 체크포인트 존재부터 확인할 것.
- 사용자 결정(233cha): "14건 전체" 분류 요청 뒤 판정안(제외 10건, 후보 4건)을 "승인. Termux"로 확정했다. 후보 4건은 반영하기로 결정한 것이 아니라 후보로 남긴 것이다.
- 방법과 한계: 커밋별 `git show --numstat`로 변경 파일을 보고, carrot-ryu 76b182a(blobless depth 1)의 `git cat-file -e`/`git rev-parse FETCH_HEAD:<경로>`로 파일 존재와 carrot-ms 128d58d 대비 blob 일치를 확인했다. diff는 dab4f89, 21d6135, 833808b(파이썬 부분), 45496f4(빌드·폴백·proclogd 앞부분)만 읽었고 효과 문서는 일부만 읽었다(WIP.md 233cha 7번). 라인 단위 전체 대조는 하지 않았다.
- 3020aea 제외: Ioniq 5 PE 시작과 조향 핸드오버 공백 조사 문서 1개뿐이다.
- 833808b 제외: 레이더·CAN 네이티브 CPU 커널 실험(Cython 확장, `opendbc/can` 파서·패커와 `radar_motion` 예측기·궤적 컷인에 네이티브 경로 추가, CI·빌더 포함). 가져오면 CAN 디코딩과 레이더 앞차 선택(종방향 표적)에 닿는데, 문서의 효과 수치는 EV9 PC 재생 기준(레이더 컨트롤러 3.685 -> 2.447 ms 등)이고 DH 2015·C3 실측이 없다. carrot-ryu는 `card.py`(diff 111줄), `predictor.py`(78줄), `trajectory_cutin.py`(15줄)가 갈라져 있고 `native.py`류와 SConscript가 없다. 안전 관련 동작이라 이득이 불확실한 상태로는 가져오지 않는다. 사용자가 DH 2015 측정 근거를 가져오거나 CPU 여유가 실제 문제로 확인되면 다시 본다.
- 3168e10 제외: 네이티브 커널의 SCons 타깃·Python 폴백 검증용 CI와 `tools/native_cpu` 테스트. 833808b 없이는 의미가 없다.
- c61b553 제외: 네이티브 커널의 carrot-wip 승격 문서와 워크플로 정리(`AGENTS.md`, `native-cpu.yaml`, `carrot-route-vault-publish.yaml`).
- bbab4ca와 d55d305 제외: 둘 다 `openpilot/common/display_scheduling.py` 1/1 줄이고 제목상 d55d305가 bbab4ca("core tune (#531)")의 되돌림이다. 내용은 읽지 않았다. 이 파일은 carrot-ryu에 없다(213cha 이전부터 기록된 차이).
- 35b934b 제외: 시작 오류 화면 유지와 오프라인 SCons 정리·재부팅 복구(`startup_recovery`). carrot-ryu에 `common/startup_recovery.py`와 `system/ui/startup_recovery.py`가 없고 같은 계열 4770067이 제외(보류) 상태(WIP_SYNC.md 201차)다. 4770067을 재검토할 때 함께 본다.
- dab4f89 제외: eGPU 시작 구간에서 레이더 집계 무효를 모델 준비 중으로 분류하고 `radarFault`·`locationdTemporaryError` 판정을 바꾸는 `selfdrived.py` 변경(+30/-4)과 테스트. 커밋 본문이 기기 복구 미검증이라 적고 있고, carrot-ryu의 `selfdrived.py`는 blob이 달라 수동 병합이 필요하며 이 기기에서 그 상황이 있었다는 근거가 없다. carrot-ryu에는 `_big_model_settling`이 이미 있다(172행). 이 기기에서 시작 직후 radarFault/commIssue가 반복 보고되면 다시 본다.
- 21d6135 제외: Hyundai 각도 조향 핸드오버를 모드 3으로 고정하고 `SteerHandoverMode` 설정을 제거하는 변경. carrot-ryu `carcontroller.py`에는 `steer_handover`·`SteeringHandover`가 0건이고 `steering_handover.py`가 없다. 225차의 "조향각 핸드오버 4건 제외"와 같은 기준이다.
- c5ed0b9 제외(가져올 코드 없음): Casper C3 UI 후속 분석 문서. 같은 C3에서 네이티브 그리기가 켜진 상태에서도 주행 중 UI가 약 13.8 Hz이고 PSS 간격 조정은 proclogd CPU 피크를 낮췄지만 UI 스케줄 경합을 해결하지 못했다고 결론낸다. 이 결론은 후보 4건의 기대 효과를 판단할 때 근거로 쓴다.
- 후보 45496f4+8cb96d7: 공유 C3/C4 그리기 호출을 네이티브 배치로 처리(`_draw_native.pyx`의 outline/ribbon, `native_draw.py`, `shader_polygon.py`, `model_renderer.py` C3·mici)하고 PSS 샘플링을 분산하는 변경. UI와 무관한 부분(`proclogd.py` 재작성과 `proclog_smaps.py`, `log.capnp`의 `memPssMonoTime` 필드, CI·tools)은 가져오지 않는 분리안이 필요하다. 8cb96d7은 `.pyx`에 C++ 생성 선언 1줄을 더하는 보완이라 45496f4와 함께 다룬다.
- 후보 63f4ce4: 경로·타이어 기하 계산(원근 나눗셈, 화면 클리핑, 언덕 필터, 정점 패킹)을 네이티브 루프로 옮기고 C3·mici가 `native_geometry.project_ribbon`을 공유하게 한다. 문서는 실로그 36,304개 폴리곤이 원본과 정확히 일치했다고 하며 이 세션에서 재현하지 않았다. `path_geometry.py`·`road_markings.py`·`model_renderer.py`는 carrot-ryu와 carrot-ms 128d58d의 blob이 같아 그대로 얹힌다.
- 후보 53d88ef: 텍스트 레이아웃 캐시(`native_text.py`), 셰이더 uniform 재사용, 녹화 전용 렌더 타깃 해제, 폭 측정 LRU와 새 테스트(`test_ui_render_costs.py`). `application.py`는 carrot-ryu와 blob이 달라(a18b923 대 ae603d1) 수동 병합이 필요하다. 문서의 정차 C4 OFF/ON/OFF 비교는 렌더 CPU 약 21% 감소, UI rate 변화 없음이고 C3 주행 fps 개선은 입증되지 않았다고 문서가 적는다.
- 후보 4건의 공통 전제: 기기에서 `_draw_native.so`가 SCons로 빌드돼야 효과가 있고(carrot-ryu SConstruct에는 `envCython`이 있으나 `native/SConscript`와 SConscript 등록 줄이 없다) 빌드되지 않으면 Python 경로로 폴백한다. 이 빌드는 확인하지 못했다. 14건의 파일 목록에 `hud_renderer.py`가 없어 232cha의 plot 경량화(76b182a)와 겹치지 않는다. 반영 여부는 사용자가 정하지 않았고, 정하면 코드 세션(승인 필요)에서 diff 전체 읽기와 `selfdrive/ui/tests` 실행 뒤 진행한다(HANDOFF.md 미완료 36번).
- 재검토 조건: 833808b는 DH 2015 실측 근거가 생기거나 CPU 여유가 실제 문제로 확인될 때, dab4f89는 시작 직후 radarFault/commIssue가 반복될 때, 35b934b는 4770067을 재검토할 때.

## 체크포인트: 2026-10-02 (228cha 계속2) -- carrot-ms 419263c..128d58d 5건 판정 확정: 620724d 부분 이식(-1만) 유지와 모드 0 이식 안 함, 0a006ef 문서 전용(가져올 것 없음), 6dcad91·8a2f7b6·128d58d 제외 (사용자 결정, 코드 변경 없음)

- 점검 범위: 직전 체크포인트(228cha 계속)와 같다. `419263c..128d58d` 5건(모두 2026-10-01, 작성자 ajouatom): `620724d`, `0a006ef`, `6dcad91`, `8a2f7b6`, `128d58d`. 이 세션에서 carrot-ms를 blobless depth 80 bare clone으로 다시 받아 5건의 `git log`와 커밋별 `git show --numstat`을 확인했고, `0a006ef`의 diff 전체와 `6dcad91`의 `carcontroller.py`·`hyundaican.py`·`dm_alerts.py` diff를 읽었다.
- 사용자 결정(228cha 계속2): 앞선 제안("`6dcad91`, `8a2f7b6`, `128d58d` 제외, `620724d`와 `0a006ef`는 -1 전용 부분 반영")을 "그대로 확정"했고, 모드 0 이식 여부는 "이식 안 함"으로 결정했다. 5건 판정은 이것으로 끝났다.
- 620724d: 부분 이식(-1만) 확정. carrot-ryu b3e16c5에 `vision_only_lead_allowed <= -1`만 들어 있고 그대로 둔다. 모드 0 이하(컨트롤러 `in (-1, 0)`, SCC 횡 성분 무시, `vision_only_lead_allowed <= 0`)는 이식하지 않는다. 이 기기는 EnableRadarTracks 0이라 b3e16c5는 값을 -1로 바꾸기 전에는 주행에 영향이 없다.
- 왜 -1만 이식했는가(사용자가 채팅에 붙여넣은 이전 설명 글 기준, 이 세션에서 그 글의 주장 전부를 코드로 다시 대조하지는 않았다): (1) 모드 0 이상의 기존 로직과 220cha 완화 코드는 그대로 두고 -1만 바꾸는 한 줄 변경으로 끝난다. (2) 620724d의 `controller.py` 변경은 -1 동작에 영향이 없다(-1은 이미 SCC를 비전 매칭 없이 항상 쓰고 8 m 규칙을 건너뛴다). (3) -1에서 실제로 달라지는 것은 SCC 앞차가 없을 때 비전 앞차 대체가 중앙 경로 게이트(`_central_vision_fallback_allowed`)를 거치지 않게 되는 것뿐이고, 이는 설정 설명("-1: SCC 없으면 비전")과 코드의 어긋남을 맞춘다. (4) 620724d의 `primary.py` 횡좌표 수정은 모드 2·3용이고 -1에서는 매칭 결과가 덮어써지므로 가져오지 않는다. (5) 알려진 한계: -1은 8 m 규칙이 꺼져 있어 SCC가 더 먼 차를 잡고 있을 때 끼어드는 가까운 비전 앞차를 무시하고, 경로 밖 차를 표적으로 쓸 가능성도 실차 검증이 없어 이번 반영은 정적 검증까지만이다(12절).
- 0a006ef: 제목 `Record SCC regression and NAS deployment verification`, `docs/scc_longitudinal_lead_20261001.md` 1개 +25/-4(이 세션에서 diff 전체를 읽음). 내용은 620724d 문서에 모드 2·3 코퍼스 no-regression 비교 수치(100 logs / 497 items) 보정과 Publication 절(carrot-wip 구현 커밋 `b3354534`, upstream CI 1,523 테스트 통과, 이미지 배포, NAS 갱신기와 Casper 업로드 결과 페이지 검증, 차량 설치나 새 주행 시험은 아님) 추가다. 코드 변경이 없고 carrot-ryu에 가져올 것이 없다. 문서도 가져오지 않는다. 판정: 620724d와 같은 "-1 전용 부분 반영" 묶음(실제 반영 내용 없음).
- 6dcad91 제외(사용자 확정): 제목 `Show DM warnings on Hyundai clusters and defer startup fallback notice`, 9파일 +약 270(문서 91, `hyundaican.py` 18/1, `hyundaicanfd.py` 22/1, `test_dm_cluster.py` 128, `dm_alerts.py` 26 신규 등). 운전자 모니터링 경고를 Hyundai 클러스터에 표시하는 기능이다. 이 세션에서 확인한 점: CAN-FD 파일만이 아니라 `hyundaican.py`의 `create_lkas11`에 `dm_alert` 인자를 추가해, `SEND_LFA` 플래그가 없는 구형 CAN 차량(Santa Fe, Optima G4는 별도 값, 그 외는 `CF_Lkas_SysWarning = 3`)의 LKAS11 경고 필드와 `CF_Lkas_LdwsSysState`를 DM 경고 때 쓴다. DH 2015가 이 경로(SEND_LFA 없음)를 타는지는 확인하지 않았다. 표시 기능이고 제어 출력은 바꾸지 않는다고 코드 주석에 적혀 있으나 실차 검증이 없어 제외로 확정했다.
- 8a2f7b6, 128d58d 제외(사용자 확정): 제목 `Use CAN-FD hands-on warnings for driver monitoring`, `Pair terminal CAN-FD DM hands warning with cluster chime`. 변경 파일이 `hyundaicanfd.py`, `test_dm_cluster.py`, `docs/dm_cluster_alerts_20261001.md`뿐이다(numstat 기준, 코드 diff 자체는 읽지 않음). CAN-FD 전용이라 DH 2015에는 해당 없고 6dcad91 위에 쌓인 후속 수정이다. 제외.
- b3e16c5 테스트 실행(미완료 30번 (c), 이 세션에서 수행): carrot-ryu b3e16c5를 `git clone --depth 1`로 받아 Linux 샌드박스(Python 3.12, pytest·numpy·pycapnp만 pip 설치)에서 `python3 -m pytest openpilot/selfdrive/carrot/tests/test_radar_motion_predictor.py -o addopts="" --noconftest -p no:cacheprovider -q`로 실행해 441 passed, 같은 방식으로 `test_stationary_front_evidence.py` 64 passed였다. -1·모드 0~3 관련 10건은 이름까지 확인해 전부 PASSED: `test_scc_mode_uses_vision_when_scc_object_is_missing[-1]`/`[0]`, `test_unconditional_scc_mode_uses_scc_without_vision_match`, `test_unconditional_scc_mode_keeps_vision_when_scc_absent`, `test_other_scc_modes_keep_central_vision_fallback_gate[0..3]`, `test_stock_scc_mode_uses_vision_while_scc_object_conflicts`, `test_stock_scc_mode_uses_vision_for_lateral_conflict`. 대조: 샌드박스 사본에서 조건만 `<= -2`(변경 전)로 되돌리면 `test_unconditional_scc_mode_keeps_vision_when_scc_absent`가 실패하고(선택한 5건 중 1 failed, 4 passed) 모드 0~3 테스트는 계속 통과해, 이 테스트가 -1 변경을 가르고 모드 0 이상은 건드리지 않음을 확인했다(사본은 `git checkout`으로 복원, carrot-ryu에는 아무것도 push하지 않음).
- 확인하지 못한 것: 위 테스트는 저장소 표준 설정(`conftest.py`의 컴파일 모듈 의존, `-n --dist=loadgroup`)을 쓰지 않은 샌드박스 실행이다. b3e16c5의 새 테스트 +27줄은 shallow clone이라 diff로 직접 대조하지 못했고 테스트 내용을 읽어 위 이름들로 판단했다. 620724d diff 후반(test_scc_lead_policy.py 후반, carrot_settings.json, tools/carrot_route_vault/tests/test_radar.py), replay 도구 변경의 carrot-ryu 대조, 이 기기 로그의 SCC yRel과 leadOne 끊김은 확인하지 않았다. 실차 검증: 미실시(12절).

## 체크포인트: 2026-10-02 (228cha 계속) -- carrot-ms 620724d 부분 이식(-1만, carrot-ryu b3e16c5) 기록, 모드 0 이하 미이식 (코드 변경 없음)

- 점검 범위: carrot-ms 현재 HEAD 128d58d(blobless depth 80 fetch)에서 체크포인트 419263c가 HEAD의 조상임을 `git merge-base --is-ancestor`로 확인했다(재생성 없음). `419263c..HEAD`는 5건(모두 2026-10-01): `620724d`, `0a006ef`, `6dcad91`, `8a2f7b6`, `128d58d`. 이 기록은 `620724d` 하나만 다룬다. 나머지 4건은 이 세션에서 판정하지 않았고 미검토다.
- 620724d: 제목 `Use SCC longitudinal leads without unreliable lateral gating`, 작성자 ajouatom, cherry picked from b3354534acebe83179730d1f3675dd047a2fe83e, 17파일 +310/-48. 문서 `docs/scc_longitudinal_lead_20261001.md` 앞부분의 근거: Casper EV 세그먼트(EnableRadarTracks=0)에서 측정된 SCC 점이 전부 SCC 소스이고 SCC yRel이 전부 0이었으며, 모드 0 production 컨트롤러 replay가 1,199프레임 중 30프레임에서 leadOne을 잃었다(그 프레임은 모두 측정된 SCC 객체와 비전 확률 0.40 이상이 있었음). 코드 diff(앞 약 16,000자, 컨트롤러·primary.py·대부분의 테스트까지 읽음, 신규 `test_scc_lead_policy.py` 후반과 `carrot_settings.json`, `tools/carrot_route_vault/tests/test_radar.py` diff는 읽지 못함)의 변경:
  1. `radar_motion/controller.py`: `enable_radar_tracks == -1`을 `in (-1, 0)`로 바꿔 모드 0과 -1 모두 `unconditional_scc_match`(비전 매치와 SCC 횡/경로 게이트 없이 측정된 SCC 종방향 객체 사용)를 쓴다.
  2. `radar_motion/primary.py`: `vision_only_lead_allowed`를 `<= 0`으로(상수 `VISION_ONLY_RADAR_TRACK_MODE` 제거). SCC 비전 연관에서 SCC 횡 성분을 무시(lateral_error를 0으로, 점수의 y 항을 1로, y_rel 게이트 제외, d_path를 0으로), 정지 후보에서 SCC 제외, `lead_from_radar_point`의 SCC yRel/dPath/vLat을 0으로.
  3. replay 도구 `recorded_radar_track_mode`(`radar_validation_replay.py`, `radar_web_export.py`), 테스트 갱신, 신규 `test_scc_lead_policy.py`(87줄), `test_radard_dpath.py`(+29), 문서/설정 설명/워크플로 갱신.
- carrot-ryu 반영 상태(b3e16c5 blobless depth 1 fetch로 확인): 위 2번 중 `vision_only_lead_allowed` 조건만 `<= -1`로 반영하고 상수 `UNCONDITIONAL_SCC_RADAR_TRACK_MODE = -1`을 추가했다(커밋 메시지 `-1 only`). `controller.py` 861행은 아직 `== -1`이다. primary.py에는 SCC 횡 성분 무시 변경(`lateral_error = 0.0 if point.source == "scc"` 등)이 없고, `tests/test_scc_lead_policy.py`가 없다. carrot-ryu의 `EnableRadarTracks` 설정 설명은 모드 0을 "SCC 비전매치, 실패하면 비전"으로 적고 있다. replay 도구 변경(3)은 대조하지 않았다.
- 판정: 부분 이식(-1만). 모드 0 이하 변경은 미이식. 이 기기는 사용자가 EnableRadarTracks 0으로 계속 쓸 예정이라고 했으므로 b3e16c5(모드 -1 전용)와 620724d의 나머지 모두 현재 설정에서는 동작에 반영되지 않는다. 620724d의 핵심은 모드 0이며, 모드 0 쪽(컨트롤러 `in (-1, 0)`과 SCC 횡 성분 무시)을 이식할지는 사용자 결정 전이고 이 세션에서 결정하지 않았다. 왜 -1만 이식했는지는 이 세션에서 확인하지 못했다(코드 스크립트와 승인 맥락이 이 세션에 없음).
- 확인하지 못한 것: 이 기기(제네시스 DH 2015) 로그에서 SCC yRel이 0인지, 모드 0에서 leadOne이 끊기는 구간이 있는지(upstream 근거는 Casper EV 로그다), upstream이 주장한 테스트 통과(1,519개 등), 위 읽지 못한 diff 부분, 나머지 4건의 내용.

## 체크포인트: 2026-10-01 (225차) -- carrot-ms d03c0ae -> 419263c 신규 25건 판정: 전부 제외 (사용자 결정, 코드 변경 없음)

- 점검 범위: 마지막 체크포인트 d03c0ae(218차)가 carrot-ms 현재 HEAD 419263c("Apply manual steering ratio and live scaling to Volkswagen MEB")의 조상임을 `git merge-base --is-ancestor`로 확인했다(재생성 없음). `d03c0ae..HEAD` 25건(2026-09-29~09-30)을 대상으로 했다(blobless bare clone + git log, 변경 파일은 커밋별 `git show --numstat`). carrot-ryu는 a9a37fa 기준 blobless depth 1 clone의 `git cat-file -e`로 파일 존재를 확인했다.
- 판정(25건 전부 제외, 사용자 "전부제외", 225cha):
  1. 조향각 핸드오버 4건 `76810ec`, `6ad5a46`, `0a72619`, `821b692`: `SteerHandoverMode`(0~3)와 `steering_handover.py`로 Hyundai/Kia/Genesis `ANGLE_CONTROL` 차량의 운전자 개입 후 조향 권한 복구 방식을 고른다. 문서가 angle-control 전용이라고 명시하고 carrot-ryu에 `steering_handover.py`가 없으며, DH 2015는 토크 제어(LKAS11)라 이 경로를 쓰지 않는다. 제외.
  2. Ioniq 5 / CAN-FD 7건 `0963a6e`(CAN-FD 클러스터 수신 전달, `safety_hyundai_canfd*.h`와 안전 테스트), `52d4724`, `d5ef311`, `0d38f33`, `a34139c`, `2216f6b`, `2bc3d86`(Ioniq 5 PE 클러스터 경고 조사 문서). DH 2015는 CAN-FD 차량이 아니다. 제외.
  3. VW MEB 3건 `51a045f`(MEB 종방향 Ki), `c3d7c59`(ID4 조향 비교 문서), `419263c`(MEB 수동 조향비). 다른 차종이다. `419263c`의 `steer_ratio.py`는 carrot-ryu와 blob `e679268`이 같고 `controlsd.py`의 호출도 같은 3인자 형태라 코드는 이미 동일하다. 차이는 `test_steer_ratio.py`(carrot-ryu 91f3c32, carrot-ms cffe4c8)와 문서뿐이며 테스트는 가져오지 않는다. 제외.
  4. Jetson 4건 `ce57f85`, `919df1a`, `4aeace2`, `aa71379`: SD/NVMe 오프라인 패치, 설치 가이드, SSH 키 문서. carrot-ryu에 jetlink가 없다(기존 Jetlink 제외 이력과 동일). 제외.
  5. `cc7238c`(DriverMonitoringEnabled를 설정 백업/복원에서 제외): DM2 설정이 대상이고 DM2는 217차에 제외 확정했다. 제외.
  6. `b57d8ad`(온로드 준비 완료 효과음): engagement 가능 상태가 0.5초 이어지면 기존 prompt.wav를 selfdrived 수명당 1회 재생한다. 제어에는 영향이 없으나 `selfdrived.py`, `events.py`, `soundd.py`와 cereal `log.capnp`/`car.capnp` 이벤트 스키마를 바꾼다. carrot-ryu에 관련 테스트 파일이 없어 새로 들이는 기능이다. 사용자가 제외로 확정했다. 코드 diff는 읽지 않았고 문서 기준이다. 재검토는 사용자가 원할 때.
  7. `846d661`(재부팅 전 알림음): `common/reboot.py` 신규, `Tici.reboot`(tici/hardware.py)와 carrot 서버 재부팅 경로를 바꾼다. `startup_recovery.py` 부분은 carrot-ryu에 파일이 없어 그대로 적용할 수 없다. 기기 재부팅 경로 변경 대비 이득이 작아 제외.
  8. `5eaed8d`(충격 감지 후 Dashcam 재부팅): IMU 1.5g 충격을 감지하면 10초 터치 취소 창을 주고, 취소가 없으면 `OpenpilotEnabledToggle` OFF를 저장한 뒤 재부팅한다. 문서가 스스로 실험적이며 충돌 분류기가 아니라고 하고, 거치대 흔들림 등 오탐 시 주행 중 재부팅 위험이 있다. 19개 파일(cereal, params_keys, controlsd, card, selfdrived, ui.py 포함)이라 10절 최소 변경 원칙과도 어긋난다. 코드 diff는 읽지 않았고 문서 기준이다. 제외.
  9. 웹 UI 3건 `3211ef4`(웹 소리 on/볼륨을 기기에 저장하는 `web_sound_enabled`/`web_sound_volume`, Record 버튼 이동), `ed1ca73`(설정 화면 CSS), `c9f281a`(선택지 이름 배치 CSS/`setting.js`와 `carrot_settings.json`의 SteerHandoverMode 설명 문구). 표시 개선이고 반영하려면 웹 번들 재생성이 필요하다(지침 9절). `c9f281a`의 json 부분은 carrot-ryu에 없는 핸드오버 항목(1번)의 문구 수정이다. `3211ef4`의 `application.py`(+5/-1) diff는 읽지 못했다. 제외.
- 판정 근거의 깊이: 커밋 제목/본문, 커밋별 변경 파일 목록, 일부 diff(`419263c`, `76810ec` carcontroller.py, `cc7238c`, `846d661`, `3211ef4` web_settings.py/web_sound.js 일부, `c9f281a`), carrot-ryu 파일 존재 여부까지다. `b57d8ad`와 `5eaed8d`는 문서만 읽었다. 라인 단위 전체 대조는 하지 않았다.
- 새 체크포인트: d03c0ae -> 419263c. 다음 점검은 419263c 이후 신규 커밋부터이며, 그때도 `git cat-file -t 419263c`로 존재부터 확인하고 없으면 커밋 메시지 기준으로 범위를 잡는다.
- 이 결정과 무관하게 그대로인 것: DM2 제외 확정(217차), `f992f9c` 보류 유지, `fc7ee88` 제외 유지, `4770067` 제외(재검토하면 `e57f1e5`/`d03c0ae`도 함께 볼 것).
- 실차 검증: 미실시(12절, 해당 없음: 코드 변경 없음).

**한계:** 코드 변경 없음, 실차 검증 미실시(12절).

## 체크포인트: 2026-09-29 (218차) -- carrot-ms 8472d35 -> d03c0ae 신규 8건 판정: 전부 제외 (사용자 결정, 코드 변경 없음)

- 점검 범위: 마지막 체크포인트 8472d35(208차)가 carrot-ms 현재 HEAD d03c0ae("Restore manager line buffering after PTY fork")의 조상임을 `git merge-base --is-ancestor`로 확인했다(재생성 없음). `8472d35..HEAD` 8건을 대상으로 했다(blobless bare clone + git log, 변경 파일은 `git show --numstat`). 213cha/216cha 세션에서 본 carrot-ms HEAD(771f118, d03c0ae)는 모두 이 범위 안이다.
- 판정(8건 전부 제외, 사용자 "제외 확정", 218cha):
  1. `18eee9e`, `b5a0b0f` (GV70 카메라 경고 조사): `docs/canfd_feedback_counters.md`만 수정하는 조사 문서. carrot-ryu에 그 문서가 없다. 제외.
  2. `e83919d` (GV70 스톡 카메라 자동해제 팝업 억제): `hyundaicanfd.py`의 `create_lfahda_cluster`와 `carcontroller.py` 호출부, AGENTS.md, 문서, 테스트 추가. 억제 조건이 `CAR.GENESIS_GV70_1ST_GEN`과 `camera_scc` 한정이다. carrot-ryu `carcontroller.py`에 `GV70` 문자열이 0건이고 DH 2015는 CAN-FD 차량이 아니다. 제외.
  3. `e57f1e5`, `d03c0ae` (manager stdout flush / line buffering): `openpilot/system/manager/helpers.py`의 `unblock_stdout`에 `sys.stdout.flush()`와 `reconfigure(line_buffering=True)`를 넣는다. 커밋 주석의 전제는 startup recovery가 stdout을 파이프로 캡처한다는 것인데 carrot-ryu에는 `startup_recovery` 문서/코드가 없고 4770067(부팅 실패 자동 Git 복구)도 제외 상태다. carrot-ryu `unblock_stdout`에는 두 줄 모두 없다. 지금 tmux 출력 동작에 실제 차이가 있는지는 확인하지 않았다. 제외.
  4. `e9a0a6e`, `771f118` (Jetlink 상태 표시 / 지연 로깅): carrot-ryu에 `openpilot/selfdrive/modeld/jetlink/`, `openpilot/common/jetlink_status.py`, `tools/jetlink/`, 관련 문서가 없다. `771f118`이 바꾸는 `dmonitoringmodeld.py`와 `openpilot/common/runtime_diagnostics.py`는 carrot-ryu에 있지만, 패치가 전제하는 `jetlink.phase.Gate`/`phase_gate`가 carrot-ryu `dmonitoringmodeld.py`에 없어 그대로는 적용되지 않는다. 제외(기존 Jetlink 제외 이력과 동일).
  5. `840cee8` (session-scoped driver monitoring controls): `docs/driver_monitoring_dm2.md`, 설정 JSON, params 키, 웹 UI, 테스트 등 30여 개 파일을 건드리는 DM2 기능 위의 변경이다. DM2 계열은 217차에 제외 확정했다. 제외.
- 판정 근거의 깊이: 커밋 제목/본문, 변경 파일 목록, 핵심 diff(`e83919d`, `e57f1e5`, `d03c0ae`, `771f118`의 `dmonitoringmodeld.py`), carrot-ryu 파일 존재 여부(`git cat-file -e`)까지다. 라인 단위 전체 대조는 하지 않았다. `840cee8`은 `git show --numstat` 출력이 1500자에서 잘려 파일 목록 끝부분을 확인하지 못했다.
- 새 체크포인트: 8472d35 -> d03c0ae. 다음 점검은 d03c0ae 이후 신규 커밋부터이며, 그때도 `git cat-file -t d03c0ae`로 존재부터 확인하고 없으면 커밋 메시지 기준으로 범위를 잡는다.
- 이 결정과 무관하게 그대로인 것: DM2 8건 제외 확정(217차), `f992f9c` 보류 유지, `fc7ee88` 제외 유지, `4770067` 제외(재검토하면 `e57f1e5`/`d03c0ae`도 함께 볼 것, HANDOFF 미완료 12번).
- 실차 검증: 미실시(12절, 해당 없음: 코드 변경 없음).

**한계:** 코드 변경 없음, 실차 검증 미실시(12절).

## 체크포인트: 2026-09-29 (217차) -- DM2 계열 8건 보류 -> 제외 확정 (사용자 결정, 코드 변경 없음, carrot-ms 점검 없음)

- 결정: 사용자가 "DM2는 반영하지 않음. 제외 확정. 현행 유지"라고 결정했다(217cha). 201차 3번에서 보류로 둔 DM2(실험적 운전자 모니터링) 계열 8건(`e7b9eb1`, `13eca74`, `6262570`, `7171d42`, `2326be2`, `7bd44b5`, `847d81f`, `c771c4e`)을 제외로 확정한다. 208차에 제외한 후속 4건(`c36f6e7`, `44d2707`, `2beefa3`, `8472d35`)과 같은 결정이다.
- 사유: 사용자 결정이다. 사용자가 별도 사유를 덧붙이지는 않았다. 201차 보류 당시 기록된 근거(carrot-ryu에 `dm2.py`/`dm2d.py`/`dm2_context.py`/`steering_touch.py`가 없고, `e7b9eb1`이 기능 전체를 새로 들이고 나머지 7건이 그 위의 수정이라 일부만 반영할 수 없으며, 반영하면 운전자 모니터링 경고/잠금 동작이 바뀌는 안전 관련 변경)는 그대로다.
- 재검토 조건이던 "사용자가 DM2 도입을 결정할 때"는 폐기하지 않고 남긴다(사용자가 나중에 뒤집을 수 있음). 이 결정은 위 12건에 대한 것이다. 이후 새로 들어오는 DM2 관련 커밋은 2절 7번대로 개별 확인해 판정한다.
- 이 결정과 무관하게 그대로인 것: `f992f9c`(LFS 일반 blob 전환, 194차) 보류 유지, `fc7ee88`(UI 코어 배치) 제외 유지, `4770067`(부팅 실패 자동 Git 복구)은 201차 제외(재검토 조건 그대로, HANDOFF 미완료 12번). 마지막 검토 체크포인트는 8472d35 그대로이고 다음 점검은 그 이후 신규 커밋부터다.
- 실차 검증: 미실시(12절, 해당 없음: 코드 변경 없음).

## 체크포인트: 2026-09-29 (213차) -- carrot-ms 점검 없음, 테스트 기준선 정리 중 확인한 carrot-ryu/carrot-ms 차이 기록 (코드 변경 없음)

- carrot-ms 신규 커밋 점검((d))은 하지 않았다(사용자가 나중으로 미룸). 마지막 검토 체크포인트는 그대로 8472d35(208차)다. 이 세션에서 `git ls-remote`로 본 carrot-ms HEAD는 771f118로 8472d35와 다르다(재생성 가능성). 다음 점검 때 `git cat-file -t 8472d35`로 체크포인트 존재부터 확인하고, 없으면 커밋 메시지 기준으로 범위를 잡는다.
- 테스트 기준선 정리(WIP.md 213cha) 중 carrot-ms 원본(HEAD 771f118, raw)과 대조한 것: (1) `openpilot/selfdrive/carrot/carrot_man.py`에는 `Toss upload token is not configured`(910행)가 있고 carrot-ryu에는 없다. carrot-ryu의 `send_tmux_web`은 17차에 Google Drive zip 업로드로 교체한 자체 설계다. (2) `server/tests/test_web_upload.py`는 두 브랜치가 다르다(carrot-ms에는 import 차이와 `test_carrot_man_toss_is_exclusive_and_carrot_keeps_extra_targets`가 추가돼 있다). 그래서 carrot-ryu에서 `test_carrot_man_sends_diagnostics_to_selected_target_and_carrot_logs`가 실패한다. carrot-ryu의 의도된 차이로 기록하고 코드는 바꾸지 않았다. 이후 carrot-ms의 send_tmux_web/Toss 경로가 동기화 점검에 나타나면 이 차이를 먼저 확인할 것.
- 이 대조는 위 두 파일에 한정했다(라인 단위 전체 대조 아님).

**한계:** 코드 변경 없음, 실차 검증 미실시(12절).

## 체크포인트: 2026-09-29 (212차) -- carrot-ryu-v2 아카이브 브랜치 생성(carrot-ryu 3ddf849 스냅샷, carrot-ryu 재생성 없음, 코드 변경 없음)

- 20절 2단계만 수행: carrot-ryu HEAD 3ddf849ea3f3392c16d363d9edea6a1bc8eab041를 가리키는 carrot-ryu-v2를 생성했다(사용자 실행 PowerShell, 이 세션에서 `git ls-remote`로 재확인). carrot-ryu는 변동 없음(HEAD 3ddf849). carrot-ryu-v1(6df4268eb31442be4d8abd92817111f7b26b1bf4)도 변동 없음.
- v2 스냅샷이 담은 상태: 209~211cha 온로드 HUD 이동(시간/일자, 현재속도/CPU 온도, 브랜치/모델 문구), 202/204/205cha 종방향 수정(forceDecel, comfortBrake 2.5), 201cha 948b139 이식(held_stopping_front). 즉 HANDOFF 211cha의 코드 base와 같다.
- 20절 4~7단계(carrot-ryu 재생성, 이식 체크리스트 기반 재적용, 디바이스 배포 전 재확인)는 시작하지 않았다. 재생성 여부와 시점은 사용자가 정하며, 실행 직전 명시 승인이 필요하다. 이식 체크리스트는 아직 작성하지 않았다.
- carrot-ms 마지막 검토 체크포인트는 그대로 8472d35(208차). 이번 세션에는 carrot-ms 신규 커밋 점검을 하지 않았다.

**한계:** 코드 변경 없음, 실차 검증 미실시(12절).

## 체크포인트: 2026-09-29 (208차) -- carrot-ms c771c4e -> 8472d35 신규 7건 판정: 전부 제외 (코드 변경 없음)

- carrot-ms 마지막 검토 대상 체크포인트: c771c4e(201차) -> 8472d35(2026-09-29 carrot-ms HEAD, "Use standard DM for 20 seconds on first surrounding traffic"). c771c4e가 현재 carrot-ms 히스토리에 존재함을 확인한 뒤 `c771c4e..HEAD` 범위를 잡음(blobless bare clone + git log, 변경 파일은 `git show --numstat`).
- carrot-ryu HEAD: 058391e6a3b4a1d3ac5b2eee0e4d9a4bb2f7d044(변동 없음, 이번 세션 코드 변경 없음).
- 신규 커밋 7건 중 WIP_SYNC.md에 기존 검토 기록이 있는 것은 0건. `soundd.py`(5e0060d), `augmented_road_view.py`(a24b3a5), `2beefa3`은 diff를 읽었고 나머지는 제목/커밋 본문/변경 파일 목록과 carrot-ryu 파일 존재 여부(`git cat-file -e`) 수준이며 라인 단위 대조는 하지 않음.

**판정 (2절 7번: 종류만으로 제외하지 않고 개별 확인, 제외 사유 기록) -- 사용자 결정: 7건 전부 제외**

1. `c36f6e7`(Detect steering touch by received CAN profile across Hyundai CAN-FD) -- 제외. Ioniq 5 PE 지문 게이트 제거, `steering_touch.py` STEER_TOUCH_2AF 프로파일을 CAN-FD 전 플랫폼에 적용. carrot-ryu에 `steering_touch.py`와 그 테스트가 없고(DM2 계열 의존) DH2015는 일반 CAN이라 무관.
2. `a24b3a5`(Show passive onroad DM camera insets on C3 and C4) -- 제외. 온로드 DM 카메라 인셋 표시(신규 `dm_preview.py`, `onroad/driver_preview.py`, `augmented_road_view.py` 2개에서 `DriverStateRenderer` -> `DriverPreview`). 제어와 무관한 UI 변경이고 carrot-ryu에 `driver_preview.py`/`dm_preview.py`가 없어 UI 렌더 경로 신규 도입이 필요, C3 렌더 영향을 실기기 없이 판단하기 어려움(10절).
3. `44d2707`(Apply driver monitoring mode changes live without resetting attention history) -- 제외. `dm2.py`/`dm2d.py`/`monitoring/config.py` 수정, carrot-ryu에 해당 파일 없음(201차 보류 `e7b9eb1` 위의 수정).
4. `2a14472`(docs: preserve Ioniq 5 acceleration investigation) -- 제외. 문서 1개(`docs/ioniq5_acceleration_20260926.md` +192), 코드 변경 없음, 이 차량과 무관.
5. `2beefa3`(fix) -- 제외. `dm2.py` 1개(+12/-3), experimental일 때 `_PHONE_THRESH` 0.98. carrot-ryu에 `dm2.py` 없음.
6. `5e0060d`(Move C4 DM inset beside gear and protect DM warning volume) -- 제외. C4 인셋 배치(a24b3a5 의존)와 `soundd.py`의 `dm_warning_volume`(driverDistracted2/3, driverUnresponsive2/3 알림음의 최종 PCM 볼륨 하한/최대치, `update_alert(new_alert, alert_type)` 시그니처 확장). 볼륨 부분은 표준 DM 알림음을 바꾸는 안전 관련 변경이라 실차 검증 없이 들이지 않음. 소리만 별도 후보로 올리지 않고 제외로 확정.
7. `8472d35`(Use standard DM for 20 seconds on first surrounding traffic) -- 제외. `dm2.py`/`dm2_context.py`와 테스트 수정. carrot-ryu에 DM2 파일 없음.

**다음 점검**
- 다음 점검은 `8472d35` 이후 신규 커밋부터.
- 201차 보류 8건(DM2 계열)의 보류 상태는 이번에 변경하지 않음. 이번 DM2 후속 4건(c36f6e7, 44d2707, 2beefa3, 8472d35)은 제외로 정리. 재검토 조건: 사용자가 DM2 도입을 결정할 때(`e7b9eb1`부터 순서대로, 그때 이번 4건도 함께 재검토).
- 보류 유지: `f992f9c`(194차), DM2 계열 8건(201차). 제외 유지: `fc7ee88`, `4770067`.

## 체크포인트: 2026-09-28 (201차) -- carrot-ms 4445c29 -> c771c4e 신규 23건 판정: 948b139 이식, 4770067 제외, DM2 계열 8건 보류, jetlink 12건 + 문서 1건 제외

- carrot-ms 마지막 검토 대상 체크포인트: 4445c29(194차) -> c771c4e(2026-09-28). 4445c29가 현재 carrot-ms 히스토리에 존재함을 확인한 뒤 `4445c29..c771c4e` 범위를 잡음(blobless bare clone + git log, 변경 파일은 `git show --numstat`). 세션 시점 carrot-ms HEAD는 `c36f6e7`이며 이 커밋은 이번 범위 밖(미판정, 아래 참고).
- carrot-ryu HEAD: 69eaf32ace3666a3e7669908c47df7973201b86c(이번 세션 코드 변경 1건, 부모 bef8edf).
- 신규 커밋 23건 중 WIP_SYNC.md에 기존 검토 기록이 있는 것은 0건. 판정은 사용자 위임("너가 원하는대로 진행")에 따라 Claude가 수행. 별도 표기가 없으면 제목/변경 파일 목록/carrot-ryu 존재 여부 수준 확인이며 라인 단위 diff 대조는 하지 않음.

**판정 (2절 7번: 종류만으로 제외하지 않고 개별 확인, 제외 사유 기록)**

1. `948b139`("Keep confirmed front radar leads through braking to standstill") -- 이식 완료(carrot-ryu `69eaf32`).
   내용: `primary.py`의 `held_stopping_front` 추가(+23/-2), 테스트, Sonata cutin 케이스 1건, 문서. 실차에서 Sonata 리드를 정지까지 추종하지 못하던 문제의 수정.
   carrot-ryu 차이: 제외한 `14e2cfa`(`radar_track_state == 1` 거부)가 없어 `primary.py` 두 hunk를 한 블록으로 합침, 업스트림 릴리스 테스트의 `tentative` 케이스는 이식하지 않음(그 거부 로직이 없으면 실패). DH2015는 일반 CAN이라 상태값이 항상 0이라 실제 동작 영향 없음. 테스트 +78(업스트림 +80), 문서 +93(업스트림 +89, carrot-ryu 전용 메모 4줄 추가).
   검증: 샌드박스 pytest 420 -> 436 통과, 새 테스트를 옛 코드에 적용하면 3건 실패. 실차 검증: 미실시.
2. `4770067`("Recover failed startup with automatic Git updates and reboot") -- 제외(Claude 판단, 사용자 위임).
   내용: `launch_chffrplus.sh`의 빌드/매니저 실패 처리를 모두 복구 화면(`show_startup_failure`)으로 보내고, 복구 화면이 실패 상태에서 자동으로 Git fast-forward 후 재부팅한다(`common/startup_recovery.py`, `system/ui/startup_recovery.py`, `manager.py`, `build.py`, `text_window.py` 변경, 신규 +120/+208줄과 테스트 +193줄).
   사유: (a) 디바이스 부팅 경로 자체를 바꾸는 변경이라 실기기 부팅 검증 없이 반영하기 어렵고 10절 최소 변경 원칙과 어긋난다. (b) 자동 Git 갱신 + 재부팅은 20절 7번(디바이스 배포 전 사용자 확인)과 충돌할 수 있다. carrot-ryu는 콤마 디바이스가 추적하는 브랜치이므로 사용자 승인 없는 자동 갱신은 원치 않는 배포가 될 수 있다. (c) carrot-ryu에는 `startup_recovery.py`와 복구 UI가 없어 통째로 이식해야 한다. 재검토 조건: 사용자가 부팅 실패 자동 복구를 원한다고 판단할 때(별도 코드 세션 + 승인).
3. DM2(실험적 운전자 모니터링) 계열 8건 -- 보류(반영하지 않음, 사용자 위임 판단).
   대상: `e7b9eb1`(DM2 신규 도입: `dm2.py`/`dm2d.py`/`dm2_context.py`, cereal `log.capnp`, `params_keys.h`, `carrot_settings.json` 등), `13eca74`(DM2 타이밍 재조정), `6262570`, `7171d42`, `2326be2`(DM 초기화/리더 수정), `7bd44b5`(Ioniq 5 PE 조향 터치를 DM 입력으로 사용, opendbc Hyundai `steering_touch.py`와 `car.capnp` 변경), `847d81f`(잠금 경고 한국어 문구 1줄), `c771c4e`(주차 확인 후 DM 잠금 해제, `selfdrived.py` 포함).
   보류 사유: carrot-ryu에 `openpilot/selfdrive/monitoring/dm2.py`, `dm2d.py`, `dm2_context.py`, `opendbc_repo/opendbc/car/hyundai/steering_touch.py`가 없다(clone으로 확인). `e7b9eb1`이 기능 전체를 새로 들이고 나머지 7건이 그 위의 수정/확장이라 일부만 골라 반영할 수 없다. 반영하면 운전자 모니터링 경고/잠금 동작이 바뀌므로 별도 코드 세션과 명시적 승인이 필요하다. `7bd44b5`는 제목/파일 기준으로 CAN-FD 계열(Ioniq 5 PE)용으로 보이며 DH2015 일반 CAN과 무관해 보이나 라인 단위로는 확인하지 않음. 재검토 조건: 사용자가 DM2 도입을 결정할 때(`e7b9eb1`부터 순서대로).
4. Jetson jetlink 계열 12건 -- 제외.
   대상: `ee017db`, `87f8bed`, `01b52be`, `997f839`, `c38833a`, `c5b0a63`, `097826b`, `9a36181`, `0c4b84d`, `0f37b09`, `35d2841`, `b1df74b`.
   사유: 변경 파일이 `tools/jetlink/*`, `docs/jetson_*`, `docs/jetlink_*`, `docs/INSTALL-WINDOWS-KO.md`, `.github/workflows/jetlink-checks.yaml`이며, `35d2841`만 `openpilot/common/jetlink_peer.py`, `jetlink_status.py`, `selfdrive/modeld/jetlink/daemon.py`, `mac.py`를 건드린다. 모두 외장 Jetson 호스트/SD 이미지/Windows 설치기/Mac 앱 연동 전용이며, carrot-ryu에는 `tools/jetlink`, `selfdrive/modeld/jetlink`, `common/jetlink_peer.py`가 존재하지 않는다(clone으로 확인). 이 차량(제네시스 DH 2015 + 콤마 C3) 구성에 없는 하드웨어다.
5. `a482d02`("Record verified Sonata radar fix deployment and replay results") -- 제외.
   내용: 문서 1개(`docs/sonata_stopping_lead_continuity_20260928.md`, +25/-2)만 변경, 업스트림 쪽 배포/리플레이 결과 기록. 사유: 코드 변경 없음, 업스트림 실차/리플레이 결과라 carrot-ryu 검증 기록이 아니다. 이식한 문서(`948b139` 시점 본문)에 그 결과 기록은 넣지 않았다. 필요하면 참고용으로만 재조회.

**다음 점검**
- 다음 점검은 `c771c4e` 이후 신규 커밋부터. 이 세션에서 이미 확인된 것은 `c36f6e7`(2026-09-28, "Detect steering touch by received CAN profile across Hyundai CAN-FD") 1건이며 판정하지 않았다. 그 이후 신규 커밋은 조회하지 않았다.
- 보류 유지: `f992f9c`(LFS 일반 blob 전환, 194차), DM2 계열 8건(이번). 제외 유지: `fc7ee88`(UI 코어 배치, 194차), `4770067`.

## 체크포인트: 2026-09-28 (194차) -- carrot-ms 735a9a4 -> 4445c29 신규 11건 판정: 10건 제외, f992f9c 보류(코드 변경 없음)

- carrot-ms 마지막 검토 대상 체크포인트: 735a9a4(192차) -> 4445c29(2026-09-28 carrot-ms HEAD, "Record full installer execution and verified NAS candidate artifacts"). 735a9a4가 현재 carrot-ms 히스토리에 존재함을 확인한 뒤 `735a9a4..HEAD` 범위를 잡음(api.github.com compare는 rate limit이라 blobless bare clone + git log로 대체).
- carrot-ryu HEAD: 99754dc847c5d0353a3535a46bbeadaaf055846b(변동 없음, 이번 세션 코드 변경 없음).
- 신규 커밋 11건 중 WIP_SYNC.md에 기존 검토 기록이 있는 것은 0건.

**판정 (2절 7번: 종류만으로 제외하지 않고 개별 확인, 제외 사유 기록)**

1. Jetson 보호 이미지/설치기/Wi-Fi 복구 계열 9건 -- 제외.
   대상: `3a75293`, `5aad6df`, `f29ccd5`, `330c3a3`, `dd24f8f`, `3d88361`, `a104ebe`, `97c828a`, `4445c29`.
   사유: 변경 파일이 전부 `tools/jetlink/*`, `third_party/jetlink/*`, `docs/jetson_power_loss_protection.md`, `.github/workflows/jetlink-checks.yaml`로, 외장 Jetson 호스트/SD 이미지/Windows 설치기/NAS 후보 산출물 전용이다. 이 차량(제네시스 DH 2015 + 콤마 C3) 구성에 없는 하드웨어이며 공유 런타임 파일 변경 없음. 제목/변경 파일 목록 수준 확인이고 라인 단위 diff 대조는 하지 않음.
2. `fc7ee88`("Allow C3 UI to share little cores and core6 at nice19") -- 제외(Claude 판단, 사용자 위임).
   내용: `DisplayScheduler(include_little=...)`로 C3/C3X 온로드 UI 스레드 affinity를 core6 -> cores0,1,2,3,6(SCHED_OTHER/nice19)으로 확장. `ui.py`, `display_scheduling.py`와 테스트 3개 변경.
   사유: carrot-ryu에는 `openpilot/common/display_scheduling.py`와 그 테스트가 없다(이전 9/23 UI core6/USB core7 배치 커밋 계열을 아예 가져오지 않음). carrot-ryu `ui.py`는 core0 부트스트랩 후 core5로 옮기는 별개 구조이고 "core7은 modeld+plannerd+dmonitoringmodeld 전용이라 UI 재배치 금지" 주석이 있다. 반영하려면 UI 스케줄링 인프라 전체를 이식해야 하며 코어 배치가 제어 주기에 미치는 영향이 커서 10절 최소 변경 원칙과 어긋난다. 업스트림 자체도 실차 FPS 개선은 미검증이라고 명시.
3. `f992f9c`("Store remaining LFS artifacts as ordinary Git blobs") -- 보류(반영하지 않음, 사용자 위임 판단).
   내용: 업스트림 계정의 LFS 대역폭 소진으로 LFS 포인터 7개(`driving_supercombo.onnx` 60,792,584B, `tici/updater` 24,709,487B, `xiaoge/lane.onnx`, `xiaoge/v_asm_model.onnx`, `docs/assets/comma-logo.png`, 웹 `alert_camera.svg`/`alert_police.svg`)를 원본 내용의 일반 blob으로 교체, `.gitattributes`를 `* text=auto -filter` + `.onnx`/updater `-diff -merge -text`로 변경, setup/CI의 `git lfs pull` 제거.
   carrot-ryu 상태(clone으로 확인): `.gitattributes`가 LFS 설정 그대로이고 위 대용량 파일이 133바이트 LFS 포인터 상태.
   보류 사유: 반영하면 약 60MB급 blob이 carrot-ryu 히스토리에 들어가고 콤마 디바이스의 업데이트/체크아웃 경로가 바뀐다. 저장소 운영 방식에 관한 결정이라 이번 세션에서 확정하지 않는다. ryujmin97 계정의 LFS 대역폭 소진 여부는 확인할 수 없음. 재검토 조건: 디바이스에서 LFS pull이 실패하거나 계정 LFS 한도 문제가 확인될 때(별도 코드 세션 + 사용자 승인, 20절 버전 리셋 시점에 함께 판단해도 됨).

**한계:** 실차 검증 미실시(12절, 코드 변경 없음). 위 판정은 정적 확인(커밋 목록/변경 파일/핵심 diff/carrot-ryu 파일 존재 확인)이다.

**carrot-ryu 고유 상태(향후 재동기화 시 참고)**
- 이전 기록 유지: `openpilot/common/stopping_params.py` 없음(VEgoStopping은 `get_float * 0.01` 직접 사용).
- 추가: `openpilot/common/display_scheduling.py` 없음, `.gitattributes`는 LFS 설정(대용량 파일은 LFS 포인터).

남은 이월 항목: 변동 없음(핵심 발견 68/163차 게이트/xTurn=6 로그/pytest CI 환경/102ms wide-camera BOOT_TS gap).

## 체크포인트: 2026-09-28 (192차) -- carrot-ms 3441183 -> 735a9a4 신규 74건 전수 판정: 전부 제외 확정(코드 변경 없음)

- carrot-ms 마지막 검토 대상 체크포인트: 3441183(188차) -> 735a9a4(2026-09-28
  carrot-ms HEAD, "Record verified Jetson installer layout release"). 3441183이
  현재 carrot-ms 히스토리에 존재함을 확인한 뒤 `3441183..HEAD` 범위를 잡음.
- carrot-ryu HEAD: 6ed56f0d64df0612e3993e247d03fc199903569e(변동 없음, 이번 세션
  코드 변경 없음)
- 신규 커밋 74건 중 WIP_SYNC.md에 기존 검토 기록이 있는 것은 0건.

**판정 (2절 7번: 종류만으로 제외하지 않고 개별 확인, 제외 사유 기록)**

1. Jetson/Jetlink/설치기 계열 70건 -- 제외.
   사유: 외장 Jetson 추론 호스트(USB-C 연결), SD 이미지/설치기, NAS 배포,
   Jetlink v2 전송 등 이 차량(제네시스 DH 2015 + 콤마 C3) 구성에 없는 하드웨어
   전용 기능. 일부 커밋이 공유 파일을 건드리지만(`3a12c37`: modeld.py/
   selfdrived.py/hud_renderer.py/ui_state.py/process_config.py, `619603d`:
   modeld.py/dmonitoringmodeld.py, `cf01424`: carrot_navi.py, `12f34da`/
   `ae68f74`/`fe13538`: egpu_model.py 및 웹 번들/번역, `29667d9`/`e3809fe`:
   cluster_*.py) 전부 Jetson 연동 경로 안의 변경이라 Jetson 미사용 환경에는
   무관하다고 판단해 함께 제외. 이 70건의 제외는 커밋 제목/변경 파일 목록
   수준 확인이며 라인 단위 diff 대조는 하지 않음.
2. `eefd372`("Keep stationary Hyundai CAN FD HUD leads white") -- 제외.
   사유: `hyundaicanfd.py`(CAN FD 전용). carrot-ryu values.py 기준
   Genesis DH 2015는 HYUNDAI_GENESIS(일반 CAN)라 해당 경로가 아님.
3. `72a33fb`("Raise the stopping-speed setting minimum and repair legacy
   values") + 후속 `5e10742`("Adapt the model-selector mirror to the
   stopping-speed repair") -- 사용자 결정으로 제외(선택지 c).
   내용: VEgoStopping 최소값 1->10, 기존 10 미만 저장값을 부팅 시 자동 상향,
   `openpilot/common/stopping_params.py` 신설(`get_stopping_speed`),
   longitudinal_planner.py/carrot_modeld.py가 이를 사용. 업스트림 사유는
   Ioniq 5에서 VEgoStopping=2일 때 shouldStop이 48초 지연된 사고이며 차량
   정차 개선 효과는 업스트림도 미검증으로 명시. 이 차량의 실적용값은
   VEgoStopping=5(PARAMS_REGISTRY.md)라 반영 시 5->10으로 자동 상향되어
   정차 판단/재출발 민감도가 바뀌므로 사용자가 제외 결정.
4. `14e2cfa`("Reject tentative front tracks in radar-only primary selection")
   -- 제외(사용자 확정). 사유: `radar_motion/primary.py`에
   `point.source == "frontRadar" and point.radar_track_state == 1` 조건 1건 추가.
   carrot-ryu의 `hyundai/radar_interface.py`는 `trackState`를 CAN FD 분기
   (`canfd_group2_track_status`)에서만 채우고 일반 CAN은 `track_state = 0`으로
   남으므로, DH2015에서는 조건이 참이 될 수 없는 no-op. 10절 최소 변경 원칙에
   따라 제외.

**carrot-ryu 고유 상태(향후 재동기화 시 참고)**
- carrot-ryu에는 `openpilot/common/stopping_params.py`가 없고 VEgoStopping은
  `params.get_float("VEgoStopping") * 0.01`을 그대로 쓴다(최소값 1, 기본 50 유지).
  carrot-ms가 이후 커밋에서 `get_stopping_speed`에 의존하면 이 차이를 먼저 확인할 것.

**한계:** 실차 검증 미실시(12절, 코드 변경 없음). 위 판정은 정적 확인
(커밋 목록/변경 파일/핵심 diff/radar_interface.py 코드 경로)이며, 70건의
Jetson 계열은 라인 단위로 읽지 않았다.

남은 이월 항목: 핵심 발견 68/163차 게이트/xTurn=6 로그/pytest CI 환경/102ms
wide-camera BOOT_TS gap -- 변동 없음.

## 체크포인트: 2026-09-27 (188차) -- 3441183(happymaj11r/carrot-ms 통해 노출, 원커밋 ajouatom/carrot-wip) 반영 확정, 스크립트 작성/검증 완료 push 대기; 1f56076은 제외

- carrot-ms 마지막 검토 대상 체크포인트: 087fdca(172차) -> 3441183(신규 커밋 2건
  1f56076/3441183 전부 검토 완료, 이 커밋까지 검토 확정)
- carrot-ryu HEAD: 5d2c9b0(187차 종료 시점, 변동 없음 -- 이번 세션은 반영
  스크립트만 작성/검증, 실제 push는 아직 없음)
- carrot-ryu-note HEAD: 188차 devnotes 반영으로 이동 예정(이 커밋)

**검토 결과:**
- 1f56076("Fix camera MDPS and TCS transmit counter continuity"):
  opendbc_repo/opendbc/car/hyundai/hyundaicanfd.py 수정, CAN-FD 카메라-SCC
  차량 전용 로직. carrot-ryu의 values.py 확인 결과 Genesis DH 2015는
  HYUNDAI_GENESIS(HyundaiPlatformConfig, 일반 CAN)로 분류되어
  HyundaiCanFDPlatformConfig(GV60/G70/G80 신형 등) 대상이 아님 -> 무관, 제외.
- 3441183("Release automatic Safe mode sooner on sustained lead
  acceleration"): carrot 코어 주행모드 기능(차종 무관). RECOVERY_TIME
  6.0->3.0초, ACCEL_EXIT_THRESHOLD 1.5->1.0 m/s². 사용자 승인(b: 로직+문서+
  carrot_settings.json 전부 상세 대조 후 반영)에 따라 8개 파일 변경사항을
  구성/검증(WIP.md 188차 항목에 상세 기록) -> 188cha_carrot_ryu_sync_3441183.ps1
  작성, 사용자 실행 대기.

**한계:** 실차 검증 미실시(12절). carrot-ryu 반영 스크립트의 실제 push는 아직
없음 -- push 완료 후 이 문서의 carrot-ryu HEAD를 GitHub 직접 재확인해 갱신
필요(16절).

남은 이월 항목: 핵심 발견 68/163차 게이트/xTurn=6 로그/pytest CI 환경/102ms
wide-camera BOOT_TS gap -- 변동 없음.

## 체크포인트: 2026-09-27 (187차) -- 828fc8c(고위험 웹 리팩터) carrot-ryu 반영 결과 GitHub 직접 재확인, 이월 목록에서 제외

- carrot-ryu HEAD: f56cae36ee2554087a6db82d4cd13e1a7ed693e3(186차 종료 시점) ->
  5d2c9b07230c332142a69a271ee584899983bc86(828fc8c 반영, push 완료를 GitHub
  직접 재확인)
- carrot-ryu-note HEAD: 77d42a8c9ade7e86aed2cbbc9b43764be0306714(186차 세션
  시작 시점) -> c55c2ecee0fe9aa68d31da0353215bbf7222b432(186차 devnotes
  push 완료 확인)
- carrot-ms 마지막 검토·동기화 체크포인트: 087fdca74f0e2c90b7c6b216e913736961ef8c15
  (172차와 동일, 변동 없음 -- 이번 세션은 이월 후보 828fc8c 1건의 반영 결과
  사후 확인이며 2절 정기 점검 아님)

**828fc8c("web work", happymaj11r/carrot-ms) 반영 확인:**
- 원본 43 files changed, 1982(+)/767(-) / 반영 커밋 43 files changed,
  2039(+)/824(-) -- 변경 파일 목록 43개 전부 일치.
- 포함 범위: web_settings.py, setting.js(390줄 재작성), i18n.js,
  translations(en/ko/zh), 생성 번들(settings.js/tools.js/settings.css/
  tools.css/asset-manifest.json), index.html, 신규 검색 모듈
  (search/entries.js, search/highlight.js, search/inline.js, search/panel.js,
  search/results.js), drive-layout 기본값(area_1=vision/area_2=navigation),
  신규 테스트 다수(settings_search_*.test.mjs 등), 문서 4개(en/ko x
  carrot-web/settings).
- 신규 Params.get()/.put() 키 없음(10절 대상 아님).
- 특이사항: 반영 커밋 author 이메일이 placeholder
  (`여기에_깃허브_가입이메일@example.com`)로 남음 -- 기능 영향 없음, 참고만.

**한계:** 이번 세션은 사후 GitHub 재확인(파일 목록/커밋 메시지/신규 Params
키 부재 수준)만 수행 -- py_compile/node build 재실행/라인 단위 로직 대조는
하지 않음. 실차 검증 미실시(12절).

남은 이월 항목: 핵심 발견 68/163차 게이트/xTurn=6 로그/pytest CI 환경/102ms
wide-camera BOOT_TS gap -- 변동 없음. `828fc8c`는 이번 확인으로 이월 목록에서
제외.

## 체크포인트: 2026-09-27 (186차) -- b84621a(AGNOS 자동 설치) 반영 확정, 자동 재부팅은 제외

- carrot-ryu HEAD: 세션 시작 시 226e2e653634dfdedd4135ff46907f7b79bb2011(185차
  288e212 push 완료를 GitHub 직접 재확인 후 진행) -> 186차 반영 후
  f56cae36ee2554087a6db82d4cd13e1a7ed693e3(push 완료, GitHub 직접 재확인 완료)
- carrot-ms 마지막 검토·동기화 체크포인트: 087fdca74f0e2c90b7c6b216e913736961ef8c15
  (172차와 동일, 변동 없음 -- 이번 세션은 이월된 개별 후보 커밋 b84621a에 대한
  사용자 결정 반영이며 2절 정기 점검 아님)

185차 HANDOFF "다음 작업" 3번(b84621a 반영 여부 사용자 판단)에 대해, 사용자가
"자동 설치는 유지 + 자동 재부팅은 제거하고 수동 재부팅으로 변경"해서 반영하기로
결정.

**반영(push 완료) -- 7개 파일 (전부 기존 파일 수정, 신규 파일 없음)**
- `launch_chffrplus.sh`: 무인 설치 흐름에 맞춘 실패 메시지 문구 변경.
- `openpilot/system/hardware/tici/agnos.py`: `transient_download_error()` 신설
  (SSL/영구적 HTTP 에러는 중단, 연결/타임아웃/408/429/5xx는 계속 재시도),
  `flash_agnos_update()`가 이를 사용하도록 재작성, `--retry-network` CLI 플래그
  신설, 호출부 2곳 업데이트.
- `openpilot/system/ui/mici_updater.py` / `tici_updater.py`: 설치 시작 전
  탭/확인 게이팅 제거(부팅 시 자동 시작), 진행 중 Wi-Fi 접근 유지,
  `--retry-network` 전달. **MODIFIED**: 설치 완료 시 `HARDWARE.reboot()` 자동
  호출 대신 수동 Reboot 버튼 화면 표시(mici: 신규 `UpdaterCompletePage`, tici:
  `update_complete` 플래그로 기존 reboot-button 레이아웃 재사용).
- `openpilot/system/tests/test_agnos_update_reliability.py` /
  `test_mici_updater_compatibility.py`: 자동 설치 흐름에 맞춰 갱신.
- `openpilot/system/tests/test_agnos_updater_retry.py`: 성공 경로 assertion을
  `hardware.reboot.assert_called_once()` -> `hardware.reboot.assert_not_called()`로
  변경(수동 재부팅만 허용됨을 테스트로 고정).

**제외**
- `AGENTS.md`(carrot-ms 자체 AI 작업 로그, carrot-ryu 무관),
  `docs/cinque_v3_integration_20260919.md`(carrot-ryu에 대응 파일 없음).

**carrot-ryu 고유 수정 사항(향후 carrot-ms 재동기화 시 반드시 참고)**
- 이번에 반영된 것은 b84621a 원본이 아니라 "자동 설치 + 수동 재부팅"으로 바꾼
  버전. carrot-ms가 이 영역 후속 커밋을 내면, 재부팅 방식이 여전히 자동인지
  먼저 확인하고 이 차이를 기준으로 충돌/반영 여부를 판단할 것.
- 185차의 `managerState.rebootRequired` 알림(자체 재부팅 실행 없는 정보성
  알림)과는 서로 다른 메커니즘 -- 이번 반영으로도 관계/충돌 없음, 참고용 기록
  유지(185차 HANDOFF 주의사항 참고).

남은 이월 항목: `828fc8c`(고위험 재분류, 별도 세션 필요), 핵심 발견 68/163차
게이트/xTurn=6 로그/pytest CI 환경/102ms wide-camera BOOT_TS gap -- 변동 없음.
`b84621a`는 이번 반영으로 이월 목록에서 제외.

## 체크포인트: 2026-09-27 (185차) -- 288e212(재부팅 필요 알림) 반영, PV5 전용 2건 제외 확정

- carrot-ryu HEAD: 세션 시작 시 550ed0646d7760b22d44453642d8736252e07588(184차
  push 완료를 GitHub 직접 재확인 후 진행), 이번 세션 반영분은 push 대기(스크립트
  작성 및 로컬 bare dry-run 검증만 완료, 16절)
- carrot-ms 마지막 검토·동기화 체크포인트: 087fdca74f0e2c90b7c6b216e913736961ef8c15
  (172차와 동일, 변동 없음 -- 이번 세션은 184차 이월 항목 상세 대조, 2절 정기
  점검 아님)

184차 HANDOFF "다음 작업" 순서대로 `288e212`부터 착수. 사용자 확인에 따라
`84aa7f0`/`f0ee8f2`(PV5 내비 감속 카메라 로직)는 이 차량이 PV5가 아니므로
반영 검토 대상에서 완전 제외.

**반영(push 대기) -- 11개 파일 (8 수정 + 3 신규)**
- `openpilot/cereal/log.capnp`: `OnroadEvent.EventName.updateRebootRequired @125`,
  `ManagerState.rebootRequired @1` 추가.
- `openpilot/selfdrive/selfdrived/events.py`: `updateRebootRequired` PERMANENT
  알림 추가.
- `openpilot/selfdrive/selfdrived/selfdrived.py`: `update_reboot_alerted` 플래그
  + `update_reboot_alert()` 메서드/호출 추가.
- `openpilot/system/manager/manager.py`: `UpdateStatus` 배선(초기화/스레드/`main()`).
- `openpilot/system/manager/update_status.py`(신규): 체크아웃 커밋 비교 로직.
- `openpilot/selfdrive/selfdrived/tests/test_update_reboot_alert.py`(신규),
  `openpilot/system/tests/test_update_reboot_status.py`(신규).
- `openpilot/selfdrive/ui/translations/{app.pot,app_en.po,app_ko.po,app_zh-CHS.po}`:
  신규 msgid 2종(en/ko/zh-CHS만, 원본 patch와 반영 범위 일치). ko/zh-CHS는
  carrot-ryu 자체 항목과의 위치 충돌로 파일 끝에 삽입(내용은 원본과 동일).

**제외**
- `docs/ev5_cluster_corner_display.md`(EV5 클러스터 전용 문서, DH2015 무관).

**PV5 전용 제외 확정**
- `84aa7f0`/`f0ee8f2`(navi 7713/7714 감속, carstate.py) -- 사용자 확인(이
  차량은 PV5 아님)에 따라 반영 검토 대상에서 완전 제외.

남은 이월 항목: `828fc8c`(고위험 재분류, 별도 세션 필요), `b84621a`(반영 여부
사용자 판단 필요), 핵심 발견 68/163차 게이트/xTurn=6 로그/pytest CI 환경/
102ms wide-camera BOOT_TS gap -- 변동 없음.

- 다음 확인 시점: 사용자 스크립트 실행(push) 확인 후 GitHub 직접 재확인,
  이어서 `828fc8c` 상세 대조 착수 여부 논의.

## 체크포인트: 2026-09-27 (184차) -- cfe9251→cf288c1 실제 반영 완료, 183차 tests.yaml 분류 정정

- carrot-ryu HEAD: 세션 시작 시 480b7f7 (183차 스크립트 push 완료 확인됨), 이번 세션
  반영분은 push 대기(스크립트 작성 및 로컬 bare dry-run 검증만 완료, 16절)
- carrot-ms 마지막 검토·동기화 체크포인트: 087fdca74f0e2c90b7c6b216e913736961ef8c15
  (172차와 동일, 변동 없음 -- 이번 세션은 183차 이월 항목 상세 대조, 2절 정기 점검 아님)

183차에서 "`.github/workflows/tests.yaml`만 컨텍스트 충돌하는 순서 의존 관계"로
재분류했던 `cfe9251`/`cf288c1`을 상세 대조한 결과, carrot-ryu의 tests.yaml은
carrot-ms와 구조가 달라(개별 파일 하드코딩이 아니라 glob 방식) 애초에 수동 병합
대상 자체가 없었음을 확인(분류 정정). 실제 반영 대상은 `index.html`(viewport
meta, cfe9251)과 `navigation.js`(goToSettingParent, cf288c1)였고 둘 다 무충돌
(183차 당시 WIP_SYNC.md에도 "index.html/JS 쪽은 충돌 없음"으로 이미 기록돼
있었음). 부수적으로 옛 구현을 검증하던 기존 회귀 테스트 1건을 갱신하고 신규
테스트 2건을 추가함(상세는 WIP.md 184차 참고).

**반영(push 대기) -- 5개 파일**
- `index.html`: viewport meta `interactive-widget=resizes-content` -> `resizes-visual`.
- `js/shared/ui/navigation.js`: `goToSettingParent()` 추가, `itemsTitle.onclick` 교체.
- `tests/logs_player_transport.test.mjs`: 옛 구현 검증 단언문 갱신.
- `tests/settings_parent_navigation.test.mjs`(신규), `tests/viewport_keyboard.test.mjs`(신규).

남은 이월 항목: `288e212`/`84aa7f0`/`f0ee8f2`(중간 우선순위), `828fc8c`(고위험
재분류, 별도 세션 필요), `b84621a`(반영 여부 사용자 판단 필요), 핵심 발견
68/163차 게이트/xTurn=6 로그/pytest CI 환경 -- 변동 없음.

- 다음 확인 시점: 사용자 스크립트 실행(push) 확인 후 GitHub 직접 재확인, 이어서
  288e212/84aa7f0/f0ee8f2 순차 상세 대조.

## 체크포인트: 2026-09-27 (183차) -- 저위험 소규모 9건 상세 대조, 2건 반영 + 7건 재분류

- carrot-ryu HEAD: dd357a10fe1c57712bc390dc47dcb310271b1189 (183차 스크립트 실행 후 6개 파일 반영분 push 대기, 사용자 실행 확인은 다음 세션에서 hash 재조회로)
- carrot-ms 마지막 검토·동기화 체크포인트: 087fdca74f0e2c90b7c6b216e913736961ef8c15 (172차와 동일, 변동 없음 -- 이번 세션은 기존 이월 항목(저위험 9건) 상세 대조, 2절 정기 점검 아님)

172차에서 "저위험 소규모, 아직 미착수"로만 분류돼 있던 9건을 carrot-ryu 현재 HEAD(dd357a10)에 `git apply --check`로 개별 재검증.

**반영 완료 -- 2건**
- `9800be9`(Include repository owner in Carrot startup branch log) -- 충돌 없음, `GitRemote` 파라미터 키가 carrot-ryu params_keys.h에 이미 등록돼 있음을 확인.
- `cee4054`(Allow AGNOS update retry after late Wi-Fi connection) -- 충돌 없음, 참조 심볼(GreyBigButton/BigConfirmationCircleButton/NavScroller/_wifi_button 등) 실존 확인.

**재분류 -- 7건**
- `cfe9251`/`cf288c1`(Carrot Web 키보드 안정화 / 설정 헤더 네비게이션) -- `.github/workflows/tests.yaml`만 컨텍스트 충돌(두 커밋이 원본에서 같은 파일을 연속 수정하는 순서 의존 관계). index.html/JS 쪽은 충돌 없음. 중간 우선순위로 재이월, 처리 순서는 cfe9251 -> cf288c1.
- `828fc8c`("web work", 3796줄) -- web_settings.py/생성된 css·js 번들/setting.js(390줄 재작성) 다중 충돌. 172차의 "저위험 소규모" 분류가 실제 규모와 맞지 않음 -- 고위험/상세 대조 항목으로 재분류.
- `288e212`(재부팅 필요 알림) -- log.capnp에 `updateRebootRequired @125` 추가(182차 수정 영역 @62/@63과 충돌 없음 확인), 문서/번역 파일(app_ko.po/app_zh-CHS.po 등)만 컨텍스트 충돌. 중간 우선순위로 재이월.
- `b84621a`(AGNOS 자동 설치, 사용자 확인 없이) -- AGENTS.md/agnos.py/updater UI 다중 충돌. 사용자 확인 없는 자동 설치+재부팅 동작이라 반영 여부 자체를 사용자가 먼저 판단해야 하는 항목으로 재분류.
- `84aa7f0`/`f0ee8f2`(PV5 내비 감속 카메라 로직, carstate.py) -- carrot-ryu 자체 carstate.py 커스텀과 얽혀 다중 충돌. 중간 우선순위로 재이월(172차에도 "실제 검토는 필요"로 이미 명시돼 있었음).

남은 이월 항목: log.capnp @62/@63 필드 타입 정합성(182차로 종결), 핵심 발견 68/163차 게이트/xTurn=6 로그/pytest CI 환경 -- 변동 없음. 저위험 9건은 위와 같이 2건 반영 + 7건 재분류로 갱신됨.

- 다음 확인 시점: cfe9251/cf288c1 CI yaml 수동 병합, b84621a 반영 여부 사용자 확인, 828fc8c/288e212/84aa7f0/f0ee8f2 순차 상세 대조.

## 체크포인트: 2026-09-27 (181차) -- c84b175(CPU 스케쥴링) 상세 대조 완료, 제외 확정

- carrot-ryu HEAD: 67f41f87fec16ca5626f550c213b4b03eba53c0e (180차 이후 변동 없음, 이번 세션은 분석/devnotes만)
- carrot-ms 마지막 검토·동기화 체크포인트: 087fdca74f0e2c90b7c6b216e913736961ef8c15 (172차와 동일, 변동 없음)

c84b175(happymaj11r/openpilot, ajouatom a60f554a7dfb3a229be6fa7ae6715be5c3ae14da cherry-pick, "Run onroad displays at low priority on cores 6 and 7") 26개 파일 diff 상세 대조 완료. 신규 DisplayScheduler가 onroad 시 core6(UI)/core7(클러스터 HUD)을 공유하는 구조인데, carrot-ryu는 core6=카메라 단독, core7=modeld+plannerd+dmonitoringmodeld 전용으로 이미 코어 격리 정책을 명시적으로 유지 중(carrot_ui_sched.py 주석, 이전 camera-core5-trial 롤백 9e1a5bf). 구조적 충돌 확인. 이 커밋이 노리는 이점(오프로드 little-core 배치, onroad 저우선순위 공유)은 carrot-ryu가 이미 다른 메커니즘으로 확보하고 있어 추가 실익 없음. 카롯 클러스터 HUD/eGPU 미사용도 사용자 확인.

**반영 대상에서 완전 제외 -- 종결.**

남은 이월 항목: log.capnp @62/@63 필드 타입 정합성, 저위험 9건/핵심 발견 68/163차 게이트/xTurn=6 로그/pytest CI 환경. (c84b175, dcffb7f 모두 종결됨.)


## 체크포인트: 2026-09-27 (180차) -- dcffb7f(카메라 SOF 스타트업 phase) cherry-pick 완료, CI/AGENTS.md 누락분 추가 반영

- carrot-ryu HEAD: 67f41f87fec16ca5626f550c213b4b03eba53c0e (parent c70dad323746a265be3b68939721e69845d5e9ff = dcffb7f 핵심 cherry-pick, 그 parent 005f1202 = 179차)
- carrot-ms 마지막 검토·동기화 체크포인트: 087fdca74f0e2c90b7c6b216e913736961ef8c15 (172차와 동일, 변동 없음 -- 이번 세션은 기존 이월 항목 해소, 2절 정기 점검 아님)

happymaj11r/openpilot dcffb7f(원본 ajouatom 7bdd374e cherry-pick, "Match camera startup phase to bundled Panda firmware") 반영 완료. 172차 이후 장기 이월되던 개별 커밋 이월 항목(c84b175, dcffb7f) 중 dcffb7f 해소. 코드 cherry-pick 자체(c70dad323)는 이전 세션에서 push까지 완료됐으나 devnotes 기록이 누락된 채 세션이 종료된 상태를 이번 세션이 GitHub 직접 재확인(16절)으로 발견해 devnotes를 소급 반영함. 원본 diff 중 .github/workflows/tests.yaml(CI 진단 테스트 스텝)과 AGENTS.md(이슈 요약 메모)는 최초 cherry-pick에서 누락되어 있던 것을 사용자 확인 후 이번 세션에서 추가 반영(67f41f87).

남은 이월 항목: c84b175(CPU 스케쥴링) 미착수. 그 외 저위험 9건/핵심 발견 68/163차 게이트/xTurn=6 로그/log.capnp 타입 정합성/pytest CI 환경은 변동 없음.


## 체크포인트: 2026-09-27 (179차) -- 0006296 잔여 항목(carrot_settings.json/test_settings_schema.py) 반영 완료

- carrot-ryu HEAD: 005f1202b3bd1139ca97195e7cda716e70f35588 (parent 107279570bc9110fc58b9937707f9ae448343c51, 178차)
- carrot-ms 마지막 검토·동기화 체크포인트: 087fdca74f0e2c90b7c6b216e913736961ef8c15 (172차와 동일, 변동 없음)

carrot_settings.json UI 노출(CruiseCoastingPercent, CRUISE_CARROT 그룹)과 test_settings_schema.py 가드 테스트 반영 완료. 177차에서 이월되어오던 "설정 개수 183→184 불일치" 항목은, 0006296 원문 직접 조회 결과 CruiseCoastingPercent와 무관한 RadarTrackFlip(carrot-ryu에 존재하지 않는 별개 설정) 번들로 인한 것으로 확인되어 해결(RadarTrackFlip은 반영 범위에서 제외). carrot-ryu 자체 test 파일에는 하드코딩된 개수 assert가 없어 이 불일치가 실제 반영을 막는 요인은 아니었음.

**신규 발견:** 0006296 원문 diff를 이번에 처음 직접 확보해보니, log.capnp의 cruiseCoastingPercent 필드를 원본은 UInt8로 선언했으나 carrot-ryu는 176차에 코드 사용처 기준으로 Int32로 재구성했음(타입 불일치). carrot-ryu 자체 스키마 내에서는 문제없이 동작하나, 원본 patch 기준 정합성은 미확인 상태로 남아있음(다음 이월 항목).

남은 이월 항목(0006296 자체): log.capnp @62/@63 필드 타입/번호가 원본과 일치하는지 확인만 남음(나머지 파일은 모두 반영 완료). 별개 이월 항목(c84b175, dcffb7f)은 변동 없음.

## 체크포인트: 2026-09-27 (177차) -- 0006296(크루즈 코스팅 마진) carrot-ryu 반영 완료, push 및 재확인 완료

- carrot-ryu HEAD: 5161837541d07ece15707a2ae6e3458d02befed3 (parent d751e15, 175차)
- carrot-ms 마지막 검토·동기화 체크포인트: 087fdca74f0e2c90b7c6b216e913736961ef8c15 (172차와 동일, 변동 없음)

0006296 병합의 핵심 코드 5개 파일(cruise_coasting.py 신규 / longcontrol.py / longitudinal_planner.py / cereal/log.capnp / common/params_keys.h) push 완료. log.capnp(@62 cruiseCoastingTarget, @63 cruiseCoastingPercent) / params_keys.h(CruiseCoastingPercent, 기본값 0)는 원본 patch diff를 그대로 적용한 게 아니라 코드 사용처 기준으로 최소 재구성해 추가한 것임 -- 원본 patch의 나머지 부분(test_cruise_coasting.py / carrot_settings.json / test_settings_schema.py) 반영 시 이 필드/키와의 정합성을 다시 확인해야 함(WIP.md 177차 참고).

남은 이월 항목(test_cruise_coasting.py, carrot_settings.json UI, test_settings_schema.py, c84b175, dcffb7f)은 변동 없음.

## 체크포인트: 2026-09-27 (176차) -- 0006296(크루즈 코스팅 마진) 상세 병합·검증 완료, push 대기

- carrot-ryu HEAD: d751e15ec0d5ab28022d28d7de4a6be9022b125d (175차 이후 변경 없음, 이번 세션 코드는 아직 push 전)
- carrot-ms 마지막 검토·동기화 체크포인트: 087fdca74f0e2c90b7c6b216e913736961ef8c15 (172차와 동일, 변동 없음 -- 이번 세션은 개별 커밋 병합 작업, 2절 정기 점검이 아님)

**0006296 "Add opt-in cruise coasting margin with protected braking" (happymaj11r/openpilot, cherry-picked from ajouatom 4320337) -- 상세 병합 완료**
- 16개 파일 중 13개(docs 2건, cereal/log.capnp, params_keys.h, test_settings_schema.py, carrot_settings.json, cruise_coasting.py 신규, test_cruise_coasting.py 신규 등)는 git apply --check 클린 통과 확인(단, test_ci_check.py/test_generate.py는 carrot-ryu 자체 설정 개수(184)가 이미 패치 기준(183->184)과 어긋나 있어 최소 변경 원칙에 따라 이번 반영 범위에서 제외 -- 별도 이월 항목).
- 핵심 종방향 파일 2개(longitudinal_planner.py, longcontrol.py)는 carrot-ryu 자체 커스텀(cutin_predecel_limit/force_slow_decel/accel_limits_turns 등)과 컨텍스트가 겹쳐 블록치환 방식으로 수동 병합(원본 diff와 라인 단위 대조 완료, 로직 누락 없음 확인).
- 원본 패치 자체의 결함 발견: longcontrol.py coasting relief 조건의 math.isfinite() 3회 호출에 import math가 없음(happymaj11r 원본에도 없음, carrot-ryu 병합 중 새로 만든 게 아니라 upstream 결함을 그대로 들여올 뻔한 것). carrot-ryu 병합본에는 import math 추가로 수정.
- 병행 발견: 신규 테스트가 기존 공용 픽스처 make_cp()(test_longcontrol_hyundai_tuning.py)에 openpilotLongitudinalControl 필드를 요구하는데 carrot-ryu 기존 버전엔 없어 테스트 57개 실패 -> make_cp()에 필드 추가로 해결(carrot-ryu 자체 테스트 인프라 보정, 0006296 패치 범위 밖의 부수 수정).
- 검증: py_compile 전체 통과, pytest 137/138 통과(1건은 cereal 빌드 환경 부재, 신규 버그 아님).
- 다음 확인 시점: 반영 스크립트 실행 후 GitHub 직접 재조회로 실제 push 확인(16절).

## 체크포인트: 2026-09-27 (172차) -- carrot-ms 재점검 재개(130/139차 이후 장기 이월분), 53건 1차 분류 + 1건 반영

- carrot-ryu HEAD: c6d8a2066c0839cf24509c375ef646022dd42119 -> 172cha 스크립트 실행 후 726198908c27a58a220f0bb581af137a492c6a63(carrot-ms) 반영분 push 대기(실행 확인은 다음 세션에서 hash 재조회로)
- carrot-ryu-note HEAD: bdd07e6323d0207a1425e50a0ad06d8fffabb4b2 (이 스크립트 반영 전)
- carrot-ms(happymaj11r/openpilot) 이전 체크포인트: 3756e6d5702ff6ebd2c54d12f2e25e587dca4d99 (130/139차, 신규 커밋 없음으로 종료)
- carrot-ms 신규 HEAD: 087fdca74f0e2c90b7c6b216e913736961ef8c15 (`git ls-remote`로 재확인, 2026-09-27) -- 3756e6d5는 rebase 없이 신규 로그에 원본 해시 그대로 존재(순수 추가), 그 사이 신규 53건(2026-09-22~09-26)

**분류 원칙**: 2절대로 carrot-wip 존재 여부/모델셀렉터 관련 여부로 사전 필터링하지 않고 53건 전부 개별 판단.

**제외 확정 (브랜드/하드웨어 무관, 근거 명확) -- 26건**
- CANFD 전용 7건: `e7356cd` `e6c79a2` `ea4869c` `3597fb6` `d352449` `e3ea61a` `07b3504` -- hyundaicanfd.py/safety_hyundai_canfd* 전용, DH2015는 CHECKSUM_6B|LEGACY
- EV5 전용 4건: `06a184c` `557b8f1` `c6af9f0` `c775009`
- 기타 차종 전용 3건: `2b13ef8`(Ioniq5) `087fdca`(Ioniq9) `4443bd7`(Staria EV 신규등록)
- VW 전용 2건: `3056687` `a47b838`
- OS04C10(C4 카메라 센서) 전용 3건: `b580146` `698bb09` `738a0f1` -- C3 무관
- eGPU 전용 1건: `1131286`
- 문서/CI만 변경(런타임 무영향) 7건: `93cf545` `be27dd6` `53c2ef5` `4d76b53` `b18e0db` `ad76558` `2083c3b`

**추가 제외 확정 (코드 조회 후 죽은 분기/의존성 부재로 판정) -- 2건**
- `e32d389`(정지 시 CANFD 준비/재시도 기본화, carcontroller.py) -- `CP.flags & HyundaiFlags.CANFD` 게이팅 확인, DH2015는 비CANFD라 항상 거짓인 죽은 분기
- `dbe279b`(레이더 좌우반전 옵션) -- `radarcan.py` 의존, 그 파일이 carrot-ryu에 없음(9f8619b1, 129차 제외 결정에 자동 종속, 404 확인)

**검증 후 제외 (코드는 살아있으나 이 차량에서 항상 비활성) -- 1건**
- `feb1ce7`(CameraSCC hint, carstate.py) -- `camera_scc_hint_enabled = (HyundaiCameraSCC == 0) and not CAMERA_SCC_flag`로 게이팅. PARAMS_REGISTRY.md 기준 이 차량은 `HyundaiCameraSCC=1`이라 조건이 항상 거짓 -- 반영해도 효과 없는 죽은 분기.

**반영 완료 (git apply --check 실통과 + py_compile/JSON 검증, 172cha 스크립트로 push) -- 1건**
- `726198908c27a58a220f0bb581af137a492c6a63`(happymaj11r, 단축 `7261989`) "Reject stationary roadside pairs as corner cut-in motion evidence" -- radar_motion/controller.py, trajectory_cutin.py, cutin_validation_cases.json, 테스트 2개. carrot-ryu 현재 HEAD(`c6d8a206`)에 `git apply --check` 단독 통과 확인(로컬 bare 저장소 시뮬레이션까지 실행, numstat/커밋 결과 확인). py_compile 4개 파일 통과, JSON 유효성 통과. corner cut-in 오검출(정지 노변 물체를 컷인으로 오판)을 배제하는 방향이라 93~117차 종방향 커스텀 영역과 맞닿아 있음 -- 실차 검증은 미실시.

**반영 후보이나 실제 재검증 결과 충돌 발생 (다음 세션 수동 병합 필요, 보류) -- 2건**
- `ca60022`(정지 선행차, 연속 시각/전방 위치 증거로 L1 승격, radar_motion/primary.py + cutin_validation_cases.json) -- `git apply --check` 단독 실패. 원인: `cutin_validation_cases.json`의 `"cases": [` 직후 삽입을 시도하는데, carrot-ryu에는 이미 그 위치에 별도로 반영된 케이스(`k8-306-4-slow-left-suv-5227` 등)가 먼저 들어가 있어 컨텍스트가 어긋남(의미적 충돌 아님, 삽입 위치만 문제). primary.py 쪽은 아직 상세 대조 전.
  - 부수 발견: `ca60022`(primary.py) 검토 중, carrot-ryu의 primary.py에 이번 53건과 무관한 별도 미검토 항목(`STATIONARY_DISTINCT_HANDOFF` -- 정지 물체 근접 재식별 로직)이 있음을 발견. carrot-ryu에는 있지만 WIP_SYNC.md/FINDINGS.md 어디에도 검토 기록 없음 -- 별개 이월 항목으로 등록.
- `786c597`(lead braking 지속성, radar_motion/controller.py + 신규 lead_dynamics.py) -- `git apply --check` 단독 실패. 원인: `.github/workflows/carrot-route-vault-publish.yaml`의 46번째 줄 근방이 carrot-ryu에서 이미 달라져 있어 컨텍스트 불일치(CI 구성 차이로 추정, 상세 확인 전). controller.py 쪽은 `7261989`와 같은 파일을 건드리므로 `7261989` 반영 이후 base로 재확인 필요.

**중간 우선순위, 상세 대조 미실시 (다음 세션 이월) -- 4건**
- `1ae25ef`(radar path normals 안정화, predictor.py) -- 문서는 Carnival 사례지만 코드는 공용 파일. carrot-ryu 161~162차 자체 커스텀(곡률 슬루 제한/경로 소진 방지)과 같은 영역이라 수동 병합 필요.
- `0006296`(opt-in coasting margin, cereal/log.capnp) -- 스키마 변경 동반, longitudinal_planner.py(카롯 종방향 커스텀 최다 밀집 파일)와 겹쳐 신중한 수동 대조 필요.
- `c84b175`(cores 6/7 저우선순위 배치) -- 9f8619b1/3756e6d5 camera core5 트라이얼(`d384a57`/`c6cc00e` 시도 -> `9e1a5bf`로 업스트림 스스로 롤백)의 후속 정리. 26개 파일 대규모 변경이라 이번엔 상세 분석 미실시.
- `dcffb7f`(카메라 startup phase / Panda 펌웨어 매칭) -- C3 하드웨어 공통일 가능성 있으나 C++ 드라이버 레벨이라 별도 검토 필요.

**저위험 소규모 후보, 아직 미착수 -- 9건**
`cfe9251` `cf288c1` `828fc8c`(Carrot Web UI 안정화) / `9800be9` `288e212`(로그 표기·리부트 안내) / `b84621a` `cee4054`(AGNOS 자동 업데이트 설치/재시도) / `84aa7f0` `f0ee8f2`(navi 7713/7714 감속 관련, carstate.py -- 카롯 내비 감속 기능 영역이라 저위험으로 분류했지만 실제 검토는 필요)

- 다음 확인 시점: 다음 세션에서 위 "반영 후보이나 충돌" 2건부터 파일 단위 수동 병합, 이후 중간 우선순위 4건 순서로 진행.

## 체크포인트: 2026-09-22 (130차) -- carrot-ms 정기 점검, 신규 커밋 없음 확인(변경 없음)

- carrot-ryu HEAD: b3ac7c95fcf9db39800ec8e873e73e7def37a177 (변경 없음)
- carrot-ryu-note HEAD: 03078ceb65699a9838c16e7df404f52998a203eb (변경 없음, 129차 push 확인 완료 상태. 이 130차 devnotes 스크립트는 실행/push 대기)
- carrot-ms(happymaj11r/openpilot) HEAD: 3756e6d5702ff6ebd2c54d12f2e25e587dca4d99 (129차 체크포인트와 동일, `git ls-remote`로 재확인 -- 신규 커밋 없음)
- 다음 확인 시점: 다음 세션 시작 시 `git ls-remote`로 가볍게 재확인.

## 체크포인트: 2026-09-22 (129차) -- carrot-ms 9f8619b1/3756e6d5 최종 판단: 반영 보류(제외 확정), 128차 이월 2건 종결

- carrot-ryu HEAD: b3ac7c95fcf9db39800ec8e873e73e7def37a177 (변경 없음, 코드 변경 없는 세션)
- carrot-ms(happymaj11r/openpilot) HEAD: 3756e6d5702ff6ebd2c54d12f2e25e587dca4d99 (변경 없음, 128차 체크포인트와 동일)
- 128차에서 이월된 후보 2건(9f8619b1, 3756e6d5)의 최종 처리를 이번 세션에서 확정.

**9f8619b1** "Isolate radar CAN preprocessing from card and reduce fusion cost" -- happymaj11r/openpilot에서 커밋 패치를 직접 조회(github.com/.../commit/9f8619b1.patch, 18개 파일 +640/-54)하고, carrot-ryu 현재 HEAD(b3ac7c95)를 실제 `git clone`(blobless)한 뒤 `git apply --check`로 상세 대조(11절: 추측 아님). 결과: 핵심 코드 16개 파일(card.py/신규 can_batch.py·radarcan.py/radard_dpath.py/radar_motion/controller.py·predictor.py·trajectory_cutin.py/신규 테스트 3개/test_leads.py/process_replay.py/process_config.py/car.capnp) 전부 충돌 없이 적용됨(card.py/predictor.py/process_config.py는 우리 기존 dead-code 삭제분(radar_state 인자 제거, carrot_bluetooth 미등록, predictor 미사용 함수 2개)과 라인 오프셋만 있고 패치가 건드리는 영역과 겹치지 않음을 실제 diff로 확인). 적용 후 13개 Python 파일 `py_compile` 전부 통과, 저장소 전체 grep으로 `self.RI`/`RadarInterfaceBase`/`state_update()` 시그니처 등 외부 참조 0건까지 확인해 dangling reference 없음을 실증. 실패한 2개(`.github/workflows/tests.yaml`, `AGENTS.md`)는 CI 워크플로/carrot-ms 내부 메모 문서로 우리 차량 로직과 무관.

**[제외 확정, 사용자 승인 2026-09-22]** 코드 충돌은 없지만 다음 근거로 반영하지 않음:
1) 이 리팩터의 동기(EV9/Ioniq5의 card-camerad core6 스케줄링 경합으로 인한 카메라 프레임 드랍/IFE 에러, docs/radar_process_isolation.md)를 DH2015에서 관찰/진단한 적이 없음 -- 우리 실재 문제가 아니라 타 차량 증상 대응.
2) 원문서 자체가 "C3/C4 device timing/camera improvements are NOT yet validated"라고 명시 -- carrot-ms 쪽도 실기기 미검증 상태.
3) 새 프로세스(radarcan, core4 FIFO51)의 CAN/carState IPC 배치 결합(`MAX_INPUT_AGE_NS=100ms` 타임아웃 등)이 리드 감지 경로에 새로운 실패 지점을 추가함 -- 97~114차 종방향 게이팅(GATE_M 등)이 아직 실차 미검증 상태로 쌓여있는 시점에 같은 경로에 미검증 아키텍처 변경까지 겹치는 것은 10절 최소변경 원칙에 어긋남.
4) DH2015는 `EnableRadarTracks=0`/`EnableCornerRadar=0`으로 `RadarInterface.update_carrot()`이 SCC 고정 단일점만 다루는 가벼운 연산(93차 확정)이라, 이 리팩터로 얻는 core6 완화 효과가 우리 차엔 작을 가능성.

재검토 트리거: (a) carrot-ms/carrot-wip에 이 아키텍처의 실제 C3/C4 기기 검증 결과가 후속 커밋으로 올라올 때, (b) 우리 실차 로그에서 card/camerad 경합으로 인한 프레임 드랍 등 실제 증상이 관찰될 때.

**3756e6d5** "Trial camera and IRQ placement on core5 with UI on little cores" -- 128차에서 이미 9f8619b1(radarcan.py)에 구조적으로 종속됨을 확인(회귀테스트가 radarcan.py 존재를 전제). 9f8619b1 제외 확정에 따라 자동 제외(변경 없음).

이로써 128차에서 발견된 신규 10건(97~114차 이후 carrot-ms rebase분)이 전부 분류 종결됨: 128차 제외 8건(CAN FD 전용 4 + 테스트/무관 브랜드 1 + VW 전용 1 + 클러스터 2) + 129차 제외 2건(9f8619b1, 3756e6d5) = 10건 전부 제외, 반영 0건.

- 다음 확인 시점: carrot-ms HEAD가 3756e6d5에서 바뀌었는지 다음 2절 점검(129차 이후 세션)에서 git ls-remote로 확인.

## 체크포인트: 2026-09-22 (128차) -- carrot-ms 4bb4b510→3756e6d5 rebase 확인, 신규 10건 전수 분류(7건 제외 확정 · 2건 후보 이월)

- carrot-ryu HEAD: b3ac7c95fcf9db39800ec8e873e73e7def37a177 (변경 없음, 127차 test_latcontrol.py 수정/삭제 상태)
- carrot-ryu-note HEAD: ff34025bee37cceabada4af716b4c7e93d8838b1 (변경 없음, 127차 devnotes push 확인 완료 상태. 이 128차 devnotes 스크립트는 실행/push 대기 -- 반영 후 HEAD는 다음 세션이 git ls-remote로 확인)
- carrot-ms(happymaj11r/openpilot) HEAD: 3756e6d5702ff6ebd2c54d12f2e25e587dca4d99 (이전 체크포인트 4bb4b510, 116차 대비 rebase 발생 -- `git merge-base --is-ancestor`로 4bb4b510이 3756e6d5의 조상이 아님을 확인, 0절에 명시된 "매번 재생성" 현상 실제 발생. 해시 체인 대신 커밋 메시지 기준으로 대조: 4bb4b510 쪽 400개 + 3756e6d5 쪽 410개 로그를 제목 기준 diff한 결과 OLD-only 0건(누락/스쿼시 없음, 비교 신뢰 가능) + NEW-only 10건 확인, 전부 2026-09-21 ajouatom 저자·carrot-wip cherry-pick)

10건 분류 결과(전부 개별 diff를 직접 열어 대조, 11절):

1) [제외, CAN FD 전용] e6baf4f9(CANFD 정지 준비/soft-hold, hyundaicanfd.py+CanfdStopRetry) / eebecda0(PV5 카메라 경고 수정, canfd_wrapped_navi 분기) / fb808e4e(PV5 카메라 상태 유지, 같은 함수 후속) / 3225e8c6(HUD lead 좌우 스무딩) -- 4건 전부 carcontroller.py 소스에서 `if self.CP.flags & HyundaiFlags.CANFD:` 블록 안 또는 canfd_wrapped_navi 전용 코드임을 diff로 직접 확인. DH 2015(HyundaiFlags.CHECKSUM_6B|LEGACY, 89차 확정)는 이 분기 자체가 실행되지 않는다.
2) [제외, 테스트/무관 브랜드] 9513408e -- process_replay 테스트 인프라(migration.py/process_replay.py) 정리 + KIA_EV6 안전플래그 이름 리네임(오타 수정). 런타임 동작 변화 없음.
3) [제외, VW 전용/사실상 무영향] 7ff3a457 -- radar_motion/timing.py에 신설된 front_radar_distance_delay_s()가 `car_params.brand == "volkswagen"`일 때만 0.0을 반환하고, 그 외(Hyundai 포함)는 기존 float(CP.radarDelay)에 max(0.0, ...) 클램프만 추가되어 사실상 동일하게 동작함을 diff로 확인.
4) [제외, 사용자 확인] c42437d9(Carrot Cluster L1 텍스트 크기 유지) / e2fe3e72(Carrot Cluster 스케줄링 우선순위 조정) -- 사용자가 Carrot Cluster(별도 raylib 보조화면) 기능을 사용하지 않고 향후 계획도 없음을 확인(2026-09-22).
5) [후보, 다음 세션] 9f8619b1 "Isolate radar CAN preprocessing from card and reduce fusion cost" -- RadarInterface/liveTracks를 card.py 동기 처리에서 core4 FIFO51 신규 워커(radar/radarcan.py, radar/can_batch.py)로 분리하는 브랜드 무관 아키텍처 리팩터. card.py/radar_motion/predictor.py/radar_motion/controller.py/radard_dpath.py를 함께 건드림 -- carrot-ryu의 기존 radar_motion 커스텀(93~95차 정지-lead 인계 검토 등)과의 충돌 여부를 상세 대조해야 해서 이번 세션엔 착수하지 않기로 함(사용자 승인, 2026-09-22).
6) [후보, 다음 세션 · 5)에 구조적으로 종속] 3756e6d5(현재 carrot-ms HEAD) "Trial camera and IRQ placement on core5 with UI on little cores" -- camerad+camera IRQ를 core6→core5로, UI 렌더링을 cores0~3으로 옮기는 실험적 배치. **독립 반영이 불가함을 코드로 확인**: 신규 회귀테스트(system/tests/test_camera_cpu_placement.py::test_camera_move_keeps_control_and_model_placements)가 `"openpilot/selfdrive/carrot/radar/radarcan.py": (4, "Priority.CTRL_LOW")`를 전제로 검증하는데, radarcan.py는 5)가 새로 만드는 파일이라 carrot-ryu 현재 HEAD(b3ac7c9)에는 아예 존재하지 않는다(raw 조회 404로 확인). 같은 날 커밋 순서(9f8619b1 10:41 -> 3756e6d5 22:13)로도 뒤 커밋이 앞 커밋 위에 쌓인 구조임을 확인했다. 또한 커밋 메시지/docs(camera_core5_trial.md) 자체가 "No target build or vehicle result is claimed"라고 명시하고, 대응 대상 증상도 아이오닉5 C4의 와이드카메라 SOF 갭(101ms)이라 DH2015+C3에는 재현 근거가 없다 -- 5) 반영 여부와 함께 다음 세션에서 재논의하기로 함.

- 다음 확인 시점: 5)/6) 두 항목의 반영 여부를 사용자와 논의할 때(5)를 먼저 검토하고, 반영하기로 하면 그 위에서 6)을 재검토, 5)를 반영하지 않으면 6)도 자동 보류). carrot-ms HEAD가 3756e6d5에서 다시 바뀌었는지는 착수 전 `git ls-remote`로 가볍게 재확인.

carrot-ms → carrot-ryu 동기화 이력 (carrot-ms는 매번 rebase되어 commit hash가 바뀌므로,
hash가 아닌 "커밋 메시지/내용 기준"으로 추적. 2절 참고)

## 체크포인트: 2026-09-21 (116차) -- carrot-ms 4bb4b510(camera_sync 스큐 허용오차 10ms→20ms) 적용 승인 및 반영 스크립트 준비

- carrot-ryu HEAD: 0e1bef52eb36eb01d683898be4561c243083c160 (변경 없음, 115차 dead code 배치 반영 상태). carrot-ms(happymaj11r/openpilot) HEAD: 4bb4b5104542f0f133c3034315d5f3786f90df84 (변경 없음, 신규 커밋 없음).
- 4bb4b510 개별 판단 갱신: [적용 승인] 115차에서 "후보, 반영 보류"로 남겨둔 4bb4b510을 상세 분석(diff, DH2015+C3X 실행 경로 추적, 10ms 하드리밋의 실패 사례 원인, 20ms 완화의 부작용 범위) 후 순수 upstream 버그 수정(콤마 C3X 기기 공통, 차량 브랜드/EV9 전용 아님)으로 재확인. 사용자 승인(2026-09-21).
- 반영 방식: camera_sync.py에 MAX_CAMERA_SKEW_NS 상수 추가 + 임계값 교체, test_camera_sync.py에 회귀 테스트 4종(파라미터라이즈 포함 10 케이스) 추가. carrot-ms 4bb4b510 파일과 byte-exact 동일하게 반영 예정(상세는 WIP.md 116차 참고). 사용자 스크립트 실행 대기 -- push 확인 전까지 "반영 완료"로 간주하지 않는다(16절).
## 체크포인트: 2026-09-21 (115차 계속) -- 2절 7번 항목("모델셀렉터와 무관한 커밋 기본 제외") 폐지

- carrot-ryu-note push 2358da1(2절 2번 항목 carrot-wip 배타 필터 폐지 + 아래 115차 체크포인트) 이후 추가 반영. carrot-ryu HEAD fa75aeab(변경 없음), carrot-ms HEAD 4bb4b510(변경 없음).
- 사용자 승인(2026-09-21): 2절 7번 항목도 2번 항목과 같은 취지로 폐지. 모델셀렉터 관련 여부(클러스터 HUD, PC 시뮬레이터 등 커밋 종류)로 신규 커밋을 미리 제외하지 않고, 전부 개별 분석해 제외 시 사유를 이 파일에 기록한다. 반영은 계속 사용자 승인 후에만(4번). PROJECT_INSTRUCTIONS_carrot-ryu.md 2절 7번 항목 갱신(19절 절차).
- 참고: 16절 "carrot-ms에 새 커밋(모델셀렉터 관련)이 있는데 ..." 문구와 1절 표의 "콤마 모델셀렉터" 설명은 이번에 바꾸지 않았다(범위 밖, 필요하면 별도 논의).

## 체크포인트: 2026-09-21 (115차) -- 2절 carrot-wip 배타 필터 폐지, carrot-ms 신규 1건(4bb4b510) 후보 기록

- carrot-ryu HEAD: fa75aeab7b63233db4c4942021675f0536ee7160 (변경 없음)
- carrot-ms(happymaj11r/openpilot) HEAD: 4bb4b5104542f0f133c3034315d5f3786f90df84 (111차 체크포인트 a23a77b 대비 신규 1건, git 프로토콜로 재확인)
- 신규 1건: 4bb4b510 "Tolerate bounded camera timestamp jitter without dropping valid EV9 frames" -- carrot-wip(ajouatom/openpilot) 현재 HEAD(d2973b3f)의 cherry-pick으로 확인(git show -s로 동일 제목/해시 대조). 기존 2절 필터("carrot-wip에 없고 carrot-ms에만 있는 커밋만 추린다")를 그대로 적용했다면 자동 제외됐을 커밋.
- 2절 필터 폐지(사용자 승인, 2026-09-21): 위 4bb4b510을 실제로 열어본 결과 openpilot/selfdrive/modeld/camera_sync.py의 receive_camera_pair() 카메라 SOF 페어링 허용오차를 10ms 고정값에서 20ms bounded로 완화하는 변경이었고, 이 함수는 openpilot/selfdrive/modeld/modeld.py와 carrot/model_selector/carrot_modeld.py 양쪽 실행경로에서 호출되며 use_extra_client 조건(와이드카메라 보유 여부로 결정되는 일반 로직, eGPU/EV9 전용 게이트 아님)에 걸림 -- carrot-wip에 이미 있다는 사실만으로 내 차량 관련성을 미리 걸러내면 안 된다는 것이 실증됨. 앞으로는 carrot-ms 체크포인트 이후 신규 커밋 전체를 개별 분석한다(PROJECT_INSTRUCTIONS_carrot-ryu.md 2절 갱신, 19절 절차).
- 4bb4b510 개별 판단: [후보, 반영 보류] carrot-ryu 현재 camera_sync.py blob(b810d2aa)이 이 커밋의 pre-image blob과 byte-exact 일치 확인(git hash-object) -- 반영한다면 상수 1개 추가 + 1줄 교체뿐인 깔끔한 단일 파일 변경. 다만 커밋 메시지 자체가 "Vehicle validation remains outstanding"이라고 명시해 upstream도 실차 미검증 상태 -- 사용자 판단으로 이번 세션엔 반영하지 않고 후보로만 기록.
- 다음 확인 시점: carrot-ms HEAD가 4bb4b510에서 다시 바뀌었는지, 또는 사용자가 4bb4b510 반영 여부를 다시 논의할 때.

## 체크포인트: 2026-09-20 (111차) -- carrot-ms e324f67 이후 신규 21건 전수 분류, 전부 반영 보류 확정

- carrot-ryu HEAD: a430d114f17e8b9579392071f7828324cc8bb329 (변경 없음, 110차 GATE_M_LO/HI 0.8/1.0. 이번 세션은 재검증만 수행: SHA 고정 조회로 long_mpc.py 70행 확인 + 격리 환경에서 test_lead_gate_margin.py 재실행 8 passed)
- carrot-ryu-note HEAD: bf20985ed47844ed7fa5af3865e6dac314f8c38f (110차 devnotes push 확인 완료. 이번 111차 devnotes 반영은 실행/push 대기 -- 반영 후 HEAD는 다음 세션이 git ls-remote로 확인)
- carrot-ms(happymaj11r/openpilot) HEAD: a23a77b1aa8b007d6b22bb19f2a1992b84d9b7d4 (이전 체크포인트 e324f67, 93/95차 확정 대비 신규. `git rev-list --count e324f67..a23a77b` = 21건. 21건 전부 `git merge-base --is-ancestor`로 carrot-wip(ajouatom/openpilot) HEAD 2723a8eba98404c4fa86701a2d2a49543a1028e9에 없음을 확인 -- carrot-ms 고유 추가분(모델셀렉터/부가기능)임을 확인)
- 21건 분류(전부 제외, 사용자 승인 2026-09-20):
  1) 블루투스 리모컨(Cinque v3) 페어링/HID/크루즈 제스처 11건(6ec3369/5bad3dd/5e595fd/471b477/fedc90c/a7c6e38/5077775/a5b5c64/532d866/794bfdb/6ea8936) -- [제외] 사용자가 해당 리모컨 미보유 확인
  2) Cinque v3 하드웨어 통합/브랜치 정리 3건(d4599bf/851bccb/7624951) -- [제외] 1)과 세트, 하드웨어 종속
  3) World Model 실험 브랜치 기록 2건(079bf07/0b33895) -- [제외] AGENTS.md 문서만 수정, 코드 변경 없음("no user-facing behavior changes")
  4) Hyundai 리드 표시 횡위치 보정 1건(8b5a9ae) -- [제외] opendbc_repo/opendbc/car/hyundai/hyundaicanfd.py만 수정(CAN FD 전용). DH 2015는 HyundaiFlags.CHECKSUM_6B|LEGACY로 CAN FD 미해당(89차 확정) -- 기존 f19d404/8e85a02/5ae4a25와 동일 근거
  5) C3 eGPU 이미지 준비/워프 검증 4건(4ecede0/cd6dfef/495caf5/a23a77b) -- [제외] 사용자가 eGPU 미보유 확인
- AGNOS_VERSION 별도 확인: launch_env.sh가 5bad3dd에서 "19.6.3-carrot" -> "19.8-carrot-bt1"로 바뀌어 a23a77b까지 그대로 유지됨. 커밋 메시지("Trial AGNOS 19.8 native Bluetooth with pinned Cinque v3 runtime")와 후속 문서(5e595fd, "remote input validation pending")로 볼 때 범용 안정판이 아니라 Cinque v3 블루투스 리모컨용 트라이얼 빌드임을 확인 -- 1)과 같은 사유로 제외.
- 다음 확인 시점: carrot-ms HEAD가 a23a77b에서 다시 바뀌었는지 다음 2절 점검 때 git ls-remote로 확인. carrot-ms가 "-bt1"이 아닌 안정판 AGNOS 19.8(또는 그 이상)을 내놓으면 재검토.
## 체크포인트: 2026-09-19 (95차) -- carrot-ms e324f67 이후 신규 커밋 없음 재확인, carrot-ryu 25f21d4 디바이스 실배포 확인(20절 7항)

- carrot-ms(happymaj11r/openpilot) HEAD: e324f6735d3606800045ed6b28f41e79b17e5498 (변경 없음, git ls-remote 재확인 -- 93차 체크포인트와 동일)
- 디바이스 배포 확인: 사용자가 도구 탭 "브랜치 변경"(브랜치 목록에서 carrot-ryu 재선택 -> 재체크아웃/재빌드)으로 origin/carrot-ryu 전환 실행. 사용자 업로드 tmux 로그 2건(변경 전/후)의 metadata.json git_commit + tmux.log 부팅 로그("Carrot GitBranch = ...")로 carrot-ryu-v1(c81aef07) -> carrot-ryu(25f21d406d23bfb79ad45a67890cc39e3ad9e67b, 93차 최종 HEAD와 일치) 전환을 직접 재확인. 디바이스가 61차 force reset으로 히스토리가 갈라져 있어 git pull이 아니라 "브랜치 변경"(재체크아웃)이 필요했음을 사용자가 확인.
- 첫 실차 UI 검증 결과 상세는 CURRENT_STATUS.md 95차 계속 참고(스크린샷 캡처 체인 항목30~36 + 경로안내 박스 항목13~19 첫 실차 확인).
- 다음 세션 우선순위: 항목1·2 및 carrot-ms 4건(b4f751f4 등, 종방향 관련)의 실주행 검증, 사용자 업로드 route 로그(qcamera.ts+rlog.zst) 분석 목적 확인 후 진행.

## 체크포인트: 2026-09-19 (93차 계속) -- 557e6f6a 반영 완료 확인, e324f67 제외 확정, 89차 검토대상 4건 종결

- carrot-ryu HEAD: 25f21d406d23bfb79ad45a67890cc39e3ad9e67b (93cha: reapply carrot-ms 557e6f6a, 부모 9eced40. `git ls-remote`+blobless clone으로 재검증: 변경 파일 1개 +3/-1, 결과 blob d04b52ce89e5가 원본 post-image와 일치)
- carrot-ryu-note HEAD: bd69ab0139874c7e36d6f58552923a291fc98a92 (93차 devnotes push 확인 완료, 4개 파일 sha256 일치. 이 devnotes 스크립트 실행/push 대기)
- carrot-ms(happymaj11r/openpilot) HEAD: e324f6735d3606800045ed6b28f41e79b17e5498 (변경 없음, `git ls-remote` 확인)
- 89차 검토대상 4건 처리 현황(최종):
  1) b4f751f4 -> [반영 완료] carrot-ryu 260565f
  2) 4d1a3ded -> [반영 완료] carrot-ryu f1e920d
  3) ec95363a -> [반영 완료] carrot-ryu 9eced40
  4) 557e6f6a -> [반영 완료] carrot-ryu 25f21d4
- e324f67(정지 lead 인계) -> [제외 확정, 사용자 승인] 새 분기는 서로 다른 레이더 점 2개가 있어야 하는데, 이 차량 설정(HyundaiCameraSCC=1, EnableRadarTracks=0, EnableCornerRadar=0)에서는 `radar_interface`가 SCC 고정 ID 점 하나만 발행해 발동 불가. 재검토 트리거: EnableRadarTracks>0 또는 EnableCornerRadar 활성화. 상세는 WIP.md 93차 계속.
- 61차 리셋 이후 carrot-ms 신규 16건 전부 분류 종결: 반영 4건 + 제외 12건.
- 다음 세션 우선순위: carrot-ms에 e324f67 이후 신규 커밋이 있는지 확인(2절) -> 없으면 36개 항목 + 재적용분 실차 검증 준비.

## 체크포인트: 2026-09-19 (93차) -- ec95363a push 확인, 557e6f6a 상세 대조 완료·반영 스크립트 준비

- carrot-ryu HEAD: 9eced40e12dba9ecaa71fe4bd25a812d39d956ce (92cha: reapply carrot-ms ec95363a, 부모 f1e920d. `git ls-remote`+blobless clone으로 재검증: 변경 파일 8개 +185/-39, 8개 결과 blob이 원본 patch post-image와 전부 일치). 557e6f6a 반영 스크립트 `93cha_item_557e6f6a_carrot_ryu.ps1` 실행/push 대기(HEAD 변경 전).
- carrot-ryu-note HEAD: 1f983041cd7d662f6aaae789d77c0030a1ca2190 (92차 devnotes push 확인 완료, 이 devnotes 스크립트 실행/push 대기)
- carrot-ms(happymaj11r/openpilot) HEAD: e324f6735d3606800045ed6b28f41e79b17e5498 (변경 없음, `git ls-remote` 확인)
- 89차 검토대상 4건 처리 현황(갱신):
  1) b4f751f4 -> [반영 완료]
  2) 4d1a3ded -> [반영 완료]
  3) ec95363a -> [반영 완료] carrot-ryu 9eced40 (92차 스크립트 실행 결과를 93차에서 push/blob 재검증)
  4) 557e6f6a -> [상세 대조 완료, 반영 스크립트 준비, 실행/push 대기] precompiled_worker.py 1파일(+3/-1). pre-image blob(1c2e2a3b5e)이 carrot-ryu 9eced40과 byte-exact 일치, 신규 참조 값(width/height/input_bytes/manifest['format']/manifest['pickle']['sha256']) 모두 정의·존재 확인, 적용 결과 blob d04b52ce89가 원본 post-image와 일치, py_compile 통과. pytest 미실시.
- e324f67(정지 lead 인계): 판단 이월 그대로.
- 다음 세션 우선순위: 557e6f6a 반영 스크립트 실행/push 확인 -> e324f67 필요 여부 판단 -> 36개 항목+재적용분 실차 검증.

## 체크포인트: 2026-09-19 (92차) -- ec95363a 상세 대조 완료, 반영 스크립트 준비

- carrot-ryu HEAD: f1e920d5c391d3ce44f647f29913a8b996a1a7c2 (변경 없음, ec95363a 반영 스크립트 `92cha_item_ec95363a_carrot_ryu.ps1` 실행/push 대기)
- carrot-ryu-note HEAD: 521f0ebc55d363c8f3335d62799fafb87bd070da (91차 계속2 기준, 이 devnotes 스크립트 실행/push 대기)
- carrot-ms(happymaj11r/openpilot) HEAD: e324f6735d3606800045ed6b28f41e79b17e5498 (변경 없음)
- 89차 검토대상 4건 처리 현황(갱신):
  1) b4f751f4 -> [반영 완료]
  2) 4d1a3ded -> [반영 완료]
  3) ec95363a -> [상세 대조 완료, 반영 스크립트 준비, 실행/push 대기] 6개 기존 파일의 pre-image blob이 carrot-ryu 현재 blob과 byte-exact 일치(90차 b4f751f4가 건드린 model_renderer.py 포함 -- 시간순 충돌 없음 확인), 신규 파일 2개(render_diagnostics.py/test_render_diagnostics.py)는 미존재 확인. 별도 clone에서 `git apply --check` 통과, 적용 후 8개 파일 py_compile 전부 통과. pytest는 샌드박스 컴파일 의존성 부재로 미실시.
  4) 557e6f6a -> [미반영] ec95363a 다음 순서, precompiled_worker.py 1파일(+3/-1)
- e324f67(정지 lead 인계): 판단 이월 그대로.
- 다음 세션 우선순위: ec95363a 반영 스크립트 실행/push 확인 -> 557e6f6a 착수 -> e324f67 필요 여부 판단.

## 체크포인트: 2026-09-19 (91차 계속2) -- carrot-ms 4d1a3ded 반영 완료 확인

- carrot-ryu HEAD: f1e920d5c391d3ce44f647f29913a8b996a1a7c2 (91cha-2: reapply carrot-ms 4d1a3ded, 부모 260565f. `git ls-remote`+별도 clone으로 재검증 완료)
- carrot-ryu-note HEAD: 34c5c9bb13af6e64edc793aaf0462f47e48d0cb0 (91차 계속 devnotes push 확인 완료)
- carrot-ms(happymaj11r/openpilot) HEAD: e324f6735d3606800045ed6b28f41e79b17e5498 (변경 없음)
- 89차 검토대상 4건 처리 현황(갱신):
  1) b4f751f4 -> [반영 완료] carrot-ryu 260565f (90차, 91차에서 검증)
  2) 4d1a3ded -> [반영 완료] carrot-ryu f1e920d (91차 계속에서 스크립트 작성, 91차 계속2에서 push/blob/계약 재검증 완료)
  3) ec95363a / 557e6f6a -> [미반영] 다음 순서. ec95363a는 착수 전 상세 대조 필요(augmented_road_view.py/road_markings.py 레인 대시 영역, render_diagnostics.py 신규 파일, 테스트 파일 4개; 변경 파일 8개 +185/-39). 557e6f6a는 openpilot/selfdrive/modeld/precompiled_worker.py 1파일(+3/-1).
- 계약 재점검(샌드박스, check_contracts.py, carrot-ryu f1e920d 기준): modeld-mirror PASS(반영 전 260565f는 FAIL). 나머지 FAIL 4건은 tinygrad_repo 부재로 인한 샌드박스 한계이며 반영 전후 동일.
- e324f67(정지 lead 인계): 판단 이월 그대로.
- 다음 세션 우선순위: ec95363a 상세 대조(변경 8개 파일, augmented_road_view.py/road_markings.py/render_diagnostics.py 우선) -> 반영 여부 정리 -> 승인 시 9절 방식 착수. 이후 557e6f6a, e324f67 필요 여부 판단.
## 체크포인트: 2026-09-19 (91차 계속) -- carrot-ms 4d1a3ded 반영 준비, 스크립트 실행/push 대기

- carrot-ryu HEAD: 260565f187a2d934f0e27464457eee63c8ec233a (변경 없음. 4d1a3ded 반영 스크립트 `91cha2_4d1a3ded_carrot_ryu.ps1` 실행/push 대기 -- 다음 세션이 `git ls-remote`로 실제 HEAD를 확인할 것)
- carrot-ryu-note HEAD: b55388c6b700885b0c3f5bde66e9e6f3618adf8c (91차 devnotes 반영 확인 완료)
- carrot-ms(happymaj11r/openpilot) HEAD: e324f6735d3606800045ed6b28f41e79b17e5498 (91차와 동일)
- 89차 검토대상 4건 처리 현황:
  1) b4f751f4 -> [반영 완료] carrot-ryu 260565f (90차, 91차에서 검증)
  2) 4d1a3ded -> [반영 스크립트 준비, 실행/push 대기] 사용자가 처리 순서를 Claude 판단에 위임(2026-09-19). 90차 반영으로 `modeld-mirror` 계약(check_contracts.py)이 FAIL인 상태를 해소하는 직접 후속이라 먼저 선택.
  3) ec95363a / 557e6f6a -> [미반영] 반영 승인 기록 없음. 4d1a3ded 다음 순서로 진행 예정이며 ec95363a는 착수 전 상세 대조 필요(augmented_road_view.py/road_markings.py 레인 대시 영역, render_diagnostics.py 신규 파일, 테스트 파일 4개; 변경 파일 8개 +185/-39). 557e6f6a는 openpilot/selfdrive/modeld/precompiled_worker.py 1파일(+3/-1).
- 4d1a3ded 상세(happymaj11r Hermes Agent, 2026-09-18): "Adapt model selector mirror to shared camera pairing". carrot/model_selector/carrot_modeld.py(미러)에서 자체 FrameMeta와 25 ms 고정 수신 루프를 제거하고 공유 camera_sync.receive_camera_pair()를 호출. carrot/model_selector/upstream_baseline/modeld.py.baseline 스냅샷은 check_contracts.py --sync-baselines로 갱신됨(parse_model_outputs.py.baseline은 변경 없음). +11/-80, 파일 2개. 의도적 미포팅: precompiled_runner의 fused backend publish, dropped-frame 로그 문구(미러는 prepare_only에서 정책 추론을 건너뛰므로 기존 문구가 정확).
- 충돌위험 사전 확인: 두 파일의 4d1a3ded 직전(pre-image) blob이 carrot-ryu 260565f blob과 동일(carrot_modeld.py 1d9eb7ecc5409f7eca1bed94d8911fd13615325e, modeld.py.baseline 59ea2ab20b420acc54875cde6914600f2d07f882). 스크립트의 Replace-Block 블록(3개+4개)을 pre-image에 순차 적용한 결과가 4d1a3ded의 blob(9a5a62c678b5f4ce5fef789e28e2a6ec3c870da1 / 2ebe83365471da975dfb005b986ead5b7baa0dad)과 byte 일치함을 확인.
- 계약 점검(샌드박스, check_contracts.py): modeld-mirror -- carrot-ms b4f751f4 FAIL / carrot-ms 4d1a3ded PASS / carrot-ryu 260565f FAIL. 나머지 FAIL 4건은 tinygrad_repo 부재(샌드박스 한계)로 세 상태 동일. 반영 후 carrot-ryu에서 modeld-mirror가 PASS가 되는지는 반영 뒤 재확인 대상.
- 영향 범위: 모델 셀렉터 미러(carrot_legacy) 경로만. DH 2015에서 이 경로가 실제로 쓰이는지는 미확인. 미러가 쓰이지 않는다면 동작 영향은 없고 계약 baseline 정합만 맞춰진다.
- e324f67(정지 lead 인계): 판단 이월 그대로.
- 정정: 앞 91차 체크포인트의 "기지 이슈"(이 파일의 널바이트 1개)는 이번에 정정했다(널바이트 + 2015190f58a4380a433ee0130e6374455dddc2e -> 02015190f58a4380a433ee0130e6374455dddc2e).
- 다음 확인 시점: 사용자가 반영 스크립트를 실행한 뒤 `git ls-remote`로 carrot-ryu HEAD 확인 -> 부모가 260565f이고 변경 파일이 2개뿐인지 확인하고, 이 파일의 4d1a3ded 항목을 "반영 완료"로 갱신. 이후 ec95363a 착수 전 상세 대조.
## 체크포인트: 2026-09-19 (91차) -- 90차 코드 push(b4f751f4 재적용) 사후 동기화/검증, carrot-ms 신규 1건(e324f67) 발견

- carrot-ryu HEAD: 260565f187a2d934f0e27464457eee63c8ec233a (부모 0923f83. 90차 커밋 1개 추가: "90cha: reapply carrot-ms b4f751f4 - camera pair sync, curve release confirm window, path_geometry extraction", 2026-09-19 13:06 +0900). 이번 세션은 코드 미변경.
- carrot-ms(happymaj11r/openpilot) HEAD: e324f6735d3606800045ed6b28f41e79b17e5498 (89차 체크포인트 f19d404a 대비 1건 추가, `git rev-list --count f19d404a..HEAD` = 1)
- 89차 검토대상 4건의 처리 현황:
  1) b4f751f4 -> [반영 완료] carrot-ryu 260565f (90차). 이번 세션에서 원본과 독립 대조 검증(아래).
  2) 4d1a3ded / ec95363a / 557e6f6a -> [미반영] 반영 승인 기록 없음. 커밋 발생 순서(4d1a3ded -> ec95363a -> 557e6f6a)대로 사용자 승인 후 착수. ec95363a의 augmented_road_view.py/road_markings.py 레인 대시 영역과 render_diagnostics.py 신규 파일은 착수 전 상세 대조 필요(89차 이월 사항 그대로).
- b4f751f4 반영 검증(정적/샌드박스, 실차 아님): carrot-ms b4f751f4 패치와 carrot-ryu 260565f 패치를 index 줄 제외하고 diff -- 15개 파일 660줄 동일, 차이는 carrot_man.py 헝크 헤더 시작 줄번호 1줄(1457 vs 1481, carrot-ryu 쪽 위치가 24줄 뒤)뿐. 변경 .py 11개 py_compile 통과, 단위 테스트 47개(camera_sync 5/path_geometry 8/curve_speed 22/precompiled_runner 12) 통과. 90차 세션 자체의 승인/검증 경위는 devnotes에 기록이 없어 확인하지 못했다.
- 신규 e324f67 (ajouatom, 2026-09-19 08:22 +0900, "(cherry picked from commit 1130b07462259e1f6c3950bbe4aeef3b8adc6c61)"): 정지 상태로 유지되던 전방 레이더 lead를 5 m object-spacing 게이트 밖에서도 비전 lead로 인계하는 조건을 추가(비전 매처가 고품질 전방 타깃을 선택하고, 거리/횡방향 비용이 유리하며, 비전 거리 오차가 2.5 m 이하이고 유지 오차의 절반 이하이며, 0.5 s 지속될 때만). 변경 파일 2개(openpilot/selfdrive/carrot/radar_motion/primary.py +29, tests/test_radar_motion_predictor.py +85, 합계 +112/-2).
  - 분류: CAN FD/Group3 전용이 아닌 radar_motion 공용 코드라 제외 근거(values.py 플래그 기준)가 성립하지 않는다 -> [검토대상, 보류]. DH 2015(LEGACY)가 이 경로를 실제로 타는지와 필요 여부는 아직 판단하지 않았다.
  - 충돌위험 사전 확인: 두 파일의 carrot-ms e324f67 직전(pre-image) blob과 carrot-ryu 260565f의 blob이 동일(primary.py 59a10980f606b378aee66b36ef6be19d9bf9d6b8, test_radar_motion_predictor.py 3783b522c130bd7e2a8b663c9f25dc7b7880562a) -- 반영하기로 결정되면 충돌 없이 적용 가능한 상태. 반영 여부는 사용자 결정.
- 기지 이슈(이번 세션 미정정): 이 파일 116행에 널바이트 1개(57차 항목 fork point 해시 자리, 정상 표기 02015190f58a4380a433ee0130e6374455dddc2e). 정정 여부는 사용자 결정.
- 다음 확인 시점: 남은 3건(4d1a3ded -> ec95363a -> 557e6f6a) 및 e324f67의 반영 여부를 사용자와 정할 때. carrot-ms HEAD가 e324f67에서 다시 바뀌었는지는 착수 전 `git ls-remote`로 가볍게 재확인.
## 체크포인트: 2026-09-19 (89차) -- carrot-ms 신규 15건(706efb47 이후) 전수 분석, 반영은 다음 세션 이월

- carrot-ryu HEAD: 0923f8396dacbb61a23e1c394751d8014ddddf5f (변경 없음, 코드 미변경 -- 이번 세션은 분석/기록만)
- carrot-ms(happymaj11r/openpilot) HEAD: f19d404a47a24806f876ee9d2148c112655816d2 (88차 994683d5 대비 2건 추가 확인: 8e85a02/f19d404a)
- 마지막 검토 완료 체크포인트(706efb47, 61차 20절 리셋 베이스) 대비 GitHub compare API 기준 ahead_by 15, 88차에서 처음 발견된 13건 + 이번에 추가 확인된 2건 = 총 15건. api.github.com rate limit(60/시간) 소진으로 이번 세션은 `git clone --filter=blob:none`(partial clone) 방식으로 커밋별 diff를 직접 대조했다(bash_tool 있는 세션의 대체 수단, 0단계 원칙과 별개).
- 우리 차량(HYUNDAI_GENESIS = 제네시스 DH 2015-16)의 values.py 플랫폼 정의를 재확인: `flags=HyundaiFlags.CHECKSUM_6B | HyundaiFlags.LEGACY`로, CAN FD/RADAR_GROUP3 플래그 모두 없음을 확정.

15건 분류 결과:
1) [제외, CAN FD 전용] 0beb200a/de6ee634/a6c8220/34cf65fb (CAN FD stop retry 실험+게이팅+주행중 설정반영) -- carcontroller.py에 필드가 추가되나 CAN FD 분기(hyundaicanfd.py) 안에서만 소비되어 LEGACY(비-CANFD) 차량인 DH에는 동작 영향 없음.
2) [제외, CAN FD 전용] 5ae4a25(CAN FD SCC HUD leadOne)/8e85a02(CCNC 전방객체 leadOne)/f19d404a(Hyundai CAN FD 표시 nearest lead) -- 전부 hyundaicanfd.py/CCNC 한정.
3) [제외, Radar Group3 전용] ee8d4353(Group3 레이더 객체ID CAN 슬롯 이동 버그수정) -- DH는 RADAR_GROUP3 플래그 미설정, radar_interface.py의 group3 분기 자체가 우리 차량 경로에서 호출 안 됨.
4) [제외, CI/문서/테스트픽스처] 845e725b(.github/workflows tests.yaml만 수정, 1절 원칙상 로컬 clone 작업이라 CI 무관) / 21b71f00(AGENTS.md 문서 5줄) / 994683d5(EV9 전용 cutin_validation_cases.json 회귀 테스트 데이터 추가, 코드 동작 변화 없음).
5) [검토대상, 보류 -- 사용자 결정으로 이번 세션엔 코드 미반영] b4f751f4(카메라 프레임 페어링 버그수정: 25ms 미만 간격 거부 문제 해소 + 커브 탈출시 0.25초 확인 윈도우로 조기 해제 방지 + path 투영코드를 path_geometry.py로 추출, 동작 동일/성능만 개선) / 4d1a3ded(위 리팩터에 맞춘 model_selector 미러 carrot_modeld.py 동기화, 6절 침습지점 관리 원칙) / ec95363a(레인 대시 렌더링 배치 처리 + UI 진단로그 추가, 렌더 결과물 동일) / 557e6f6a(모델 워커 진단로그 1줄 추가).
   - 충돌위험 사전 확인: 위 4건이 건드리는 정확한 함수/파일(model_renderer.py의 _build_path_polygon_update_line_data2_carrot / _dist_carrot / _dist3_carrot 3개, modeld.py 프레임 수신부, curve_speed.py의 VisionCurveSpeed 클래스)을 carrot-ryu 현재 코드(0923f83 기준)와 diff 대조한 결과 **byte-identical(fork 이후 무수정)**임을 확인 -- 순수 리팩터/버그수정이라 우리 커스텀과 충돌 없이 적용 가능할 것으로 판단됨. 단, ec95363a가 건드리는 augmented_road_view.py/road_markings.py 레인 대시 영역과 render_diagnostics.py 신규 파일은 이번 세션에서 상세 대조는 하지 않음(다음 반영 착수 세션에서 필요).
- 사용자에게 4건 반영 여부를 문의한 결과, "코드 반영 없이 WIP_SYNC.md 기록만 먼저" 진행하기로 결정. 실제 반영(9절 방식)은 다음 세션 이후 별도 승인 하에 착수.
- 다음 확인 시점: 위 4건(b4f751f4→4d1a3ded→ec95363a→557e6f6a 순, 커밋 발생 순서) 반영을 착수할 때 -- ec95363a의 augmented_road_view.py/road_markings.py 상세 대조부터 시작. 또는 carrot-ms HEAD가 f19d404a에서 다시 바뀌었는지 가벼운 git ls-remote 점검할 때.
## 체크포인트: 2026-09-17 (64차) -- 20절 이식 항목 4(13차 원본: 시계 좌측 경계 잘림 수정) 재적용

- carrot-ryu HEAD: 4e3b44a81f2fc79c3b6f23ebaee40a1bc73d370b (63차 429f105e 위에 13차 원본
  재적용 커밋 1개 추가)
- 63차에서 이월된 이식 후보 중 항목 4(13차, 2adced8 기준)를 새 베이스 위에 재적용, commit
  4e3b44a8로 push 완료. 원본이 작은 단일 함수 diff였고 12차 재적용 이후 해당 함수가 변경되지
  않아, Replace-Block으로 그대로 적용해 원본과 결과 blob까지 완전히 일치시킴.
- git ls-remote + commit diff로 반영 내용이 원본 13차 커밋과 정확히 일치함을 확인.
- 다음 확인 시점: 다음 이식 대상(스크린샷 후속 수정 / Google Drive 파이프라인 / 종방향 안전장치
  등) 순서를 다음 세션에서 사용자와 정할 것.

## 체크포인트: 2026-09-17 (63차) -- 20절 이식 항목 3(12차 원본: 시계 초단위+스크린샷 버튼) 재적용

- carrot-ryu HEAD: 429f105e16853b5230d7eb7a082de2b817a3d8e9 (62차 706efb47 위에 12차 원본
  재적용 커밋 1개 추가)
- 62차에서 이식 대상으로 확정된 "코드 수정 현황" 항목 3(12차, 684b30d 기준)을 새 베이스 위에
  재적용, commit 429f105e로 push 완료. 착수 스크립트가 CRLF/LF 불일치로 한 차례 중단됐다가
  원인(저장소 루트 .gitattributes의 "* text=auto") 확정 후 Replace-Block에 CRLF->LF 정규화를
  추가해 재시도, 성공적으로 반영됨.
- git ls-remote + commit diff로 반영 내용이 의도한 3개 파일(hud_renderer.py 7곳, 신규 파일 2개)과
  정확히 일치함을 확인.
- 12차 "원본" 그대로이며, 이후 세션들에서 누적된 스크린샷 관련 후속 수정(항목 25·26~28·30~36번)은
  아직 미반영. 다음 확인 시점: 이 항목들을 언제/어떤 순서로 이어서 반영할지 다음 세션에서 결정.

## 체크포인트: 2026-09-17 (62차) -- 61차 코드 리셋(carrot-ryu=carrot-ms) 결과를 devnotes에 사후 동기화

- carrot-ryu HEAD: 706efb47b81cf9cb02888ee536a156d8f1fc1d91 (carrot-ms와 동일. 리셋 이전 HEAD 9ccf1206은 carrot-ryu-v1에만 보존)
- 직전 61차 세션에서 20절 리셋(carrot-ryu를 carrot-ms 현재 HEAD로 force-push)을 실제로 실행·push까지 완료했으나, 뒤이어 준비하던 devnotes 61차 갱신 스크립트는 무료 사용량 소진으로 사용자에게 전달되지 못한 채 세션이 끊김.
- 62차 세션 시작 시 4절 0단계 재확인 과정에서 코드 브랜치(706efb47, 이미 리셋됨)와 devnotes(60차 상태, ff9d0e77 그대로)가 서로 다른 시점을 가리키는 것을 16절 원칙에 따라 발견·보고, 사용자 확인 후 devnotes를 코드 브랜치 실제 상태에 맞춰 사후 동기화.
- 이 시점부터 carrot-ryu에는 지금까지의 커스텀 코드(carrot-ryu-v1의 "코드 수정 현황" 36개 항목)가 전혀 없는 상태. 기존 2절 개별 선별 반영 이월분(종방향/Hyundai CAN/eGPU 클러스터 등)은 carrot-ms 최신 베이스에 이미 포함된 것으로 간주해 20절 리셋으로 흡수, 별도 반영 불필요.
- 다음 확인 시점: 36개 항목 이식을 세션별로 진행할 때마다 해당 항목의 재반영 여부를 이 파일에 기록. 이식이 상당 부분 끝나기 전까지 디바이스 git pull 금지 상태 유지.


## 체크포인트: 2026-09-16 (60차) -- devnotes 파일 오염 발견 및 복구

- carrot-ryu HEAD: 9ccf1206a034c5fb5e5f35201553f9fc4e5237e5 (변경 없음, 코드 미변경)
- carrot-ms(happymaj11r/openpilot) HEAD: 904fd107b529f4636846bedcf645e102fce007b7 (59차와 동일, 변경 없음)
- 이번 세션 본래 목적(20절 리셋 착수 여부 확인)과 별개로, 세션 시작 시 SHA 고정 조회 중
  devnotes/HANDOFF.md(59차분)에 이 WIP_SYNC.md 전체 내용이 PowerShell 히어스트링 조각과
  함께 잘못 이어붙어 있고, 실제 devnotes/WIP_SYNC.md는 0바이트로 커밋되어 있음을 발견.
  59차(또는 그 이전) 반영 스크립트의 히어스트링 종료 처리 오류로 추정.
- HANDOFF.md 안에 남아있던 원문을 정확한 경계로 추출해 이 파일을 복구. 57~59차
  체크포인트를 포함해 내용 손실은 없었음(끝부분 히어스트링 종료 따옴표만 누락된 상태로
  파일이 끝나 있었음).
- 20절 리셋(carrot-ms 베이스 재생성) 착수 여부는 이번 세션에서 다시 확정되지 않음 --
  HANDOFF.md 60차 미완료 1번 참고, 다음 세션 최우선.

## 체크포인트: 2026-09-16 (59차) -- 브랜치 버전 관리 정책 신설

- carrot-ryu HEAD: 9ccf1206a034c5fb5e5f35201553f9fc4e5237e5 (변경 없음, 코드 미변경)
- carrot-ms(happymaj11r/openpilot) HEAD: 904fd107b529f4636846bedcf645e102fce007b7 (58차와 동일, 변경 없음)
- 사용자 제안으로 2절 개별 커밋 선별 반영 방식의 누적 부담 완화를 위해 "carrot-ryu-vN
  아카이브 + carrot-ms 베이스 재생성" 정책을 합의(PROJECT_INSTRUCTIONS_carrot-ryu.md
  20절 신설). carrot-ryu 브랜치명은 디바이스 배포 대상이라 고정 유지, 리셋 시점마다
  직전 상태를 carrot-ryu-vN으로 아카이브한 뒤 carrot-ms 최신 베이스로 재생성 +
  CURRENT_STATUS.md "코드 수정 현황" 리스트를 체크리스트로 이식하는 방식.
- 이번 세션에서 1) ryujmin97/openpilot에 1절 지침과 어긋나게 남아있던 c3-ms-dev
  브랜치 삭제, 2) 현재 carrot-ryu(commit 9ccf1206) 스냅샷을 carrot-ryu-v1으로 생성
  (반영 스크립트 실행 대기).
- 다음 확인 시점: 사용자 승인 후 실제 20절 리셋(carrot-ms 베이스 재생성 + v1 코드
  이식) 착수 시. 이때 기존 2절의 25건 클러스터 분류 작업(위 58차 체크포인트)을
  이어갈지, 20절 재생성으로 대체할지 먼저 확정 필요.

## 체크포인트: 2026-09-16 (58차)

- carrot-ryu HEAD: 9ccf1206a034c5fb5e5f35201553f9fc4e5237e5 (변경 없음)
- carrot-ms(happymaj11r/openpilot) HEAD: 904fd107b529f4636846bedcf645e102fce007b7 (변경 없음, 57차와 동일)
- fork point 이후 신규 25건(57차 체크포인트 목록)을 오래된 시간순으로 1차 분류. 각 커밋 diff를 carrot-ryu 현재 코드와 직접 대조해 관련성/충돌 가능성 판정(상세 diff 대조는 채팅 세션 로그 참고, 재분석 시 git show로 재현 가능).

1) 8dcd32f7 sensord update — 제외. tizi(comma 3X) 전용 자력계 코드 + capnp 스키마 정리, comma C3에 기능 영향 없음. carrot-ryu가 관련 코드를 fork 시점과 동일하게 보존 중이라 충돌 없음.
2) 6f63ad35 Prefer external navigation exclusively while connected — 반영 후보(관련성 높음, 충돌 없음). carrot_serv.py의 _vehicle_speed_camera/bump/school_zone/section_zone_enabled, _legacy_sdi_suppressed 등 해당 함수 전부 carrot-ryu에서 fork 시점과 동일함을 라인 단위로 확인. 외부내비(Waze 등)+차량 순정 CAN내비 동시 사용 시 중복 감속/카운트다운 문제를 해소하는 실질 개선. 다만 "외부내비 연결 시 순정 내비 전체 비활성화"로 동작이 기존보다 강해지므로, 반영 전 사용자가 원하는 동작(동시 사용 원하는지)인지 확인 필요.
[클러스터 A: 종방향 gap/lead-response 대개편 — 보류, 다음 세션 최우선]
3) 154f819e / 4) 48b57971 / 10) 6c1a4499 / 12) 1d956ec7 / 13) 0201cd19 / 14) 33427531 / 15) 3cff6956 / 16) 64921a81 / 21) 25af28f1 / 25) 904fd107 (10건)
  - carrot-ms/wip 쪽은 longitudinal_safe_follow.py를 삭제하고 driving_mode.py를 신설하는 등 gap/lead-response 로직을 대규모 재설계.
  - carrot-ryu도 fork 이후 "longitudinal: move lead response into MPC costs", "longitudinal: align queued model stops to vehicle gap", "radar: ease future following demand for confirmed cut-outs" 등 같은 영역을 독자적으로 재설계해 옴 → 양쪽이 병행 발전한 대표적 고위험 지점. 단순 문자열 치환이 아니라 클러스터 전체를 함께 놓고 설계 의도부터 비교해야 함.
  - 14) 33427531(설정명 "lead response"→"following responsiveness")은 40차 체크포인트에서 이미 "커스텀 UI 한국어 문자열과 충돌 가능성" 경고된 항목과 동일 커밋.
5) dd245c7c / 8) df0027f7 / 9) 544dffe — 문서(docs)만 변경, 각각 클러스터 A(5)/클러스터 C(8,9)의 반영 여부에 종속. 별도 위험 없음.
[클러스터 B: 현대/제네시스 CAN 상태 — 보류]
6) 0b0c282c / 17) 66e75d87 (2건) — opendbc hyundaicanfd.py/carstate.py 수정. DH 2015(현대/제네시스 그룹) CAN 파싱과 직접 관련. carrot-ryu의 Hyundai CAN 커스텀(클러스터 표시 등)과 겹치는지 라인 단위 대조 미실시, 다음 세션 필요.
[클러스터 C: Cinque v2 eGPU 모델 — 보류]
7) b483035d (+ 문서 8,9) — big_model.py 등 eGPU 모델 교체. carrot-ryu도 fork 이후 "Download verified eGPU models with their matching isolated runtime", "Deliver the big eGPU model outside Git LFS" 등 독자적 eGPU 커밋 존재 → 병행 발전 가능성, 대조 필요.
11) 9d50f986 — 제외. GitHub Actions CI/문서 링크체크 툴링만 변경(.github/workflows 등). 1절 원칙대로 로컬 임시 clone 방식으로만 작업하며 CI 파이프라인 미사용 → 무관.
[저위험 — 개별 값만 확인하면 됨]
18) 685ec5ce SpeedFromPCM 기본값 0→2 / 19) 59617d38 내비감속 기본값 200→120 — carrot_settings.json 기본값만 변경. carrot-ryu가 이미 다른 기본값으로 커스텀했는지 다음 세션에 대조 필요.
20) 6b370dc7 Carrot Web 설정 페이지 인라인 검색 추가(js/css, 14파일) — carrot-ryu의 자체 Web UI 확장(로그 업로드/경로안내 등)과 파일 겹침 여부 미확인.
[빌드 인프라 — 별도 판단 필요]
22) e9b3b89b acados를 nightly_c4 번들→패키지 의존성으로 전환 / 23) c5f6e95b json11·Catch2를 벤더링→패키지 의존성으로 전환 — 대규모 삭제+uv.lock 변경. 우리 빌드 환경 호환성 확인 없이는 판단 불가.
24) ce8cbffe Disable C3XL fan supply — 제외. comma C3X/C3XL 전용 팬 제어, 사용자 기기(comma C3)와 무관.

- 다음 세션 우선순위: (a) 클러스터 A(종방향 gap/lead-response, 10건) 정밀 대조, (b) 클러스터 B(Hyundai CAN, 2건) 정밀 대조, (c) 클러스터 C(eGPU, 3건) 정밀 대조, (d) 저위험 3건(18,19,20) 개별 확인 후 반영, (e) 빌드 인프라(22,23)는 위 정리 후 판단. 6f63ad35는 사용자 의도 확인 후 반영 스크립트 작성.
- 다음 확인 시점: 위 클러스터 분석 착수 시, 또는 carrot-ms HEAD 재변경 여부 가벼운 점검 시.## 체크포인트: 2026-09-16 (57차)

- carrot-ryu HEAD: 9ccf1206a034c5fb5e5f35201553f9fc4e5237e5 (커밋메시지 "55cha: flip render-texture screenshot vertically" 기준)
- carrot-ms(happymaj11r/openpilot) HEAD: 904fd107b529f4636846bedcf645e102fce007b7 (2026-09-16)
- fork point(carrot-ryu가 갈라져 나온 carrot-ms 커밋): 02015190f58a4380a433ee0130e6374455dddc2e(6~7차 체크포인트와 동일) -- git merge-base --is-ancestor로 현재 carrot-ryu HEAD의 조상임을 재확인.
- **모델 셀렉터 전용 커밋 41건 전수 조사**: carrot-wip(ajouatom)/carrot-ms(happymaj11r)를 각각 --filter=blob:none bare clone 후 커밋 메시지 집합 비교(api.github.com rate limit 회피, 2절 방식)로 carrot-ms 전용 커밋 117건을 추출, 그중 model_selector/eGPU/modeld mirror 관련 41건을 필터링. git merge-base --is-ancestor <commit> 02015190f5로 표본 10건(최초 도입~최신 mirror 갱신 전 구간 포함) 전수 검증한 결과 **전부 fork point의 조상 -> 이미 carrot-ryu에 반영됨. 신규 반영 대상 0건**. carrot-ryu의 carrot/model_selector/도 fork 이후 무수정 상태이며 upstream 침습 지점 6곳(README 명시) + params_keys.h 등록 모두 정상 확인.
- **40차에서 "모델셀렉터/Cinque v2"로 분류했던 3건**(Consolidate Carrot development with Cinque v2 / Record Cinque v2 delivery verification / Use Cinque v2 eGPU model from PR 38823)은 이후 carrot-wip 본류에 흡수(merge)돼 더 이상 carrot-ms 전용이 아님 -- 앞으로는 일반 carrot-wip 동기화 경로로 유입됨.
- **fork point 이후 carrot-ms 전용 신규 커밋 25건**(git log 02015190f5..carrot-ms, 40차의 23건 + 이후 2건: ce8cbffe "Disable C3XL fan supply", 904fd107 "Fix stopping acceleration at -0.5"). 개별 반영 여부 미검토.
- **[57차, 설계 방향 확정]** 사용자 요청으로 분석 범위를 모델셀렉터 한정에서 위 25건(fork point 이후 carrot-ms 전체 신규 커밋)으로 확대. 다음 세션 작업 순서 합의: (1) 25건 각각이 제네시스 DH 2015(우리 차량)에 실제로 필요한지 판단해 무관한 것 제외(2절 5단계와 동일 절차), (2) 필요 판정된 것만 개별 diff 분석, (3) carrot-ryu가 이미 쌓아온 자체 커스텀 코드(로그 업로드/스크린샷/경로안내 UI 등)와 겹치는 파일이 있는지, 충돌하거나 로직이 상충하는 부분이 있는지 확인. 이번 세션은 이 설계까지만 진행, 실제 커밋별 분석은 다음 세션으로 이월.
- 다음 확인 시점: 위 25건 개별 검토를 시작할 때, 또는 carrot-ms HEAD가 다시 바뀌었는지 가벼운 git ls-remote 점검할 때.
## 체크포인트: 2026-09-15 (40차)

- carrot-ryu HEAD: bdde832654a6bbf2e3e598ea7937e61a153832a8 (39cha-fix, "40차 계속2" devnotes 세션 기준 최신)
- carrot-ms(happymaj11r/openpilot) HEAD: c5f6e95b8ee1d7daaf62acbfbe920e4ee22d4c8b (2026-09-15)
- 7차 체크포인트(커밋 메시지 "Recover evil-merge resolutions from carrot-wip PR #516 and PR #517", 당시 hash 0201519...)가 현재 carrot-ms 히스토리에 그대로 남아있어, `git log 0201519..HEAD`로 구간 diff를 직접 확인함(2절: hash가 아닌 커밋 메시지 내용 기준 추적). 신규 커밋 23건 발생(rebase로 예전 hash는 무효, 이 diff는 07차 체크포인트 커밋이 아직 히스토리에 남아있어 우연히 가능했던 것으로, 다음에 또 rebase되면 이 방식도 안 통할 수 있음 -- 그때는 메시지 텍스트로 개별 대조 필요).
- 분류: 종방향 튠 다수(7건: lead acceleration/tau/gap response 관련), 파라미터 기본값 변경 2건(SpeedFromPCM, 내비 감속), 현대차 클러스터 2건, **모델 셀렉터/Cinque v2 eGPU 3건**(11번 on-the-horizon 항목과 직결 -- "Consolidate Carrot development on carrot-wip with Cinque v2", "Use Cinque v2 eGPU model from comma PR 38823", "Record Cinque v2 delivery verification and documentation scope"), 설정 리네이밍 1건("Rename lead response setting to following responsiveness" -- 우리 커스텀 UI 한국어 문자열과 충돌 가능성 있어 확인 필요), 의존성/빌드 2건(json11/Catch2, acados), 테스트/CI 2건, 네비게이션 1건("Prefer external navigation exclusively while connected"), 기타 1건(sensord update).
- 결론: 7차 이후 carrot-ryu가 자체 커스텀 코드(39~40차 등)를 계속 쌓아왔으므로, 6차 때처럼 carrot-ryu를 carrot-ms HEAD로 전면 재생성하는 방식은 이제 쓸 수 없음. 23건 중 어떤 것을 cherry-pick할지 선별 검토가 필요하나, 이번 세션에서는 체크포인트 기록까지만 하고 개별 커밋 diff 분석/cherry-pick 판단은 다음 세션으로 이월.
- 다음 확인 시점: 위 23건 중 어느 것을 반영할지 사용자와 함께 검토를 시작할 때, 또는 시간이 지나 carrot-ms HEAD가 또 바뀌었는지 가벼운 `git ls-remote` 점검할 때.

## 체크포인트: 2026-09-13 (7차)

- carrot-ryu HEAD: 02015190f58a4380a433ee0130e6374455dddc2e
- carrot-ms(happymaj11r/openpilot) HEAD: 02015190f58a4380a433ee0130e6374455dddc2e
  → carrot-ryu와 완전히 동일
- 결론: 6차 세션에서 carrot-ryu를 carrot-ms HEAD로 전면 재생성한 이후,
  carrot-ms에 새로운 커밋(rebase)이 전혀 없음. 이번 점검 시점 기준 반영 대상 커밋 0건
- 참고: carrot-wip(ajouatom/openpilot) HEAD는 bb0e18bb8c09422fcd50dcf25c17e0d5c75072b1로
  6차 시점 이후에도 계속 진행 중. 그러나 carrot-ms가 아직 이를 따라 rebase하지 않았으므로,
  지침 2절 원칙대로 carrot-wip을 직접 비교/반영 대상으로 삼지 않음
  (carrot-ms가 다음에 rebase될 때 다시 검토)
- 다음 확인 시점: 사용자가 요청하거나, 시간이 좀 지난 뒤 carrot-ms HEAD가 바뀌었는지부터
  재확인 (git ls-remote로 HEAD hash만 비교하면 되므로 가벼운 점검)

## (6차 이전 이력 - 참고용)

6차 세션에서는 carrot-wip 대비 carrot-ms에만 있는 커밋 117개(모델 셀렉터 관련 약 58개,
무관한 것 약 59개)를 확인했으나, 선별 cherry-pick 대신 carrot-ryu 자체를 carrot-ms
HEAD(0201519...)로 전면 재생성하는 방식으로 처리함(당시 carrot-ryu에 사용자 코드가 없어
안전하게 가능했음). 따라서 그 시점까지의 carrot-ms 커밋은 모두 반영된 것으로 간주하며,
이 파일은 그 이후부터 발생하는 "신규 커밋"만 추적하는 목적으로 사용한다.