# Health Log

날짜별로 식단·운동 칼로리, 인바디 수치, 할 일을 기록하고 주간 리포트로 돌아볼 수 있는 Python 데스크톱 건강 기록 프로그램입니다.

홈 화면의 달력에서 날짜를 선택하고, 왼쪽 메뉴에서 할 일·칼로리·인바디·주간 리포트 화면으로 이동하여 해당 날짜의 기록을 확인할 수 있습니다.

## 실행 화면

![Health Log 실행 화면](docs/images/demo.png)

## 주요 기능

| **기능** | **설명** | **담당** |
|---|---|---|
| 달력 | 월 단위 달력, ◀ ▶ 로 월 이동, 오늘 날짜 강조 | 공통 |
| 칼로리 기록 | 식단(섭취)/운동(소모) 입력, 조회·수정·삭제, 일일 합계 계산 | 강태욱 |
| 할 일 | 날짜별 할 일 추가·완료·수정·삭제 및 완료율 표시 | 박지원 |
| 인바디 트래커 | 신체 수치 저장, BMI 계산, 이전 기록 비교 및 체중 변화 표시 | 김도훈 |
| 주간 리포트 | 주간 칼로리 요약, 요일별 그래프, 할 일 완료율 및 미완료 목록 | 오세영 |

### 칼로리 기록

- 구분(식단/운동), 기록 이름, 칼로리(kcal)를 입력해 저장합니다.
- 선택한 날짜의 기록을 표로 조회하고, 선택해서 수정하거나 삭제할 수 있습니다.
- 하루 총 섭취, 총 소모, 순 칼로리(섭취 - 소모)를 계산합니다.

### 할 일

- 선택한 날짜에 할 일을 입력하고 저장합니다.
- 저장된 할 일은 주간 리포트의 미완료 목록에 반영됩니다.
<<<<<<< HEAD
=======
- 저장된 할 일을 수정하거나 삭제할 수 있습니다.
- 체크된 할 일의 비율이 시각적으로 반영됩니다.
>>>>>>> 4cecba449b885dfed1fa6d1f4b5aed7ad164fbf8

### 인바디 트래커

- 키, 체중, 골격근량, 체지방률을 입력해 저장합니다.
<<<<<<< HEAD
- 숫자 입력과 값의 범위를 검사합니다. (자세한 범위는 `body_tracker.py`를 참고하세요.)
- 조회·수정·삭제와 변화 추이 표시를 보여줍니다.
=======
- 숫자 입력과 값의 범위를 검사합니다. 자세한 범위는 `body_tracker.py`를 참고하세요.
- 입력한 키와 체중을 이용해 BMI를 자동 계산합니다.
- 이전 기록과 비교한 신체 수치 변화와 최근 체중 변화 그래프를 확인할 수 있습니다.
>>>>>>> 4cecba449b885dfed1fa6d1f4b5aed7ad164fbf8

### 주간 리포트

- 선택한 날짜가 속한 주(일요일~토요일)를 집계합니다.
- 주간 섭취·소모·순 칼로리를 보여줍니다.
- 요일별 섭취·소모 칼로리를 그래프로 표시합니다.
- 주간 할 일 완료율과 미완료 할 일 목록을 보여줍니다.
- 한 주의 시작 요일은 `weekly_summary.py`의 `WEEK_START`로 바꿀 수 있습니다. (`"SUN"` 또는 `"MON"`)

## 실행 방법

### 요구 사항

- Python 3.12 이상 권장
- 별도 패키지 설치 없음
- Python의 `tkinter`, `csv`, `datetime` 등의 표준 라이브러리를 사용합니다.

> Linux에서 `tkinter`가 없다면 `sudo apt install python3-tk`로 설치하세요.

### 실행

```bash
git clone https://github.com/kangtaewook1213/oss-.git
cd oss-
python main.py
```

> 환경에 따라 `python` 대신 `python3 main.py`로 실행해야 할 수 있습니다.

1. 프로그램이 실행되면 홈 화면의 달력에서 원하는 날짜를 선택합니다.
2. 왼쪽 메뉴에서 `할 일`, `칼로리`, `인바디`, `주간 리포트` 중 원하는 기능을 선택합니다.
3. 각 화면에서 선택한 날짜의 기록을 추가하거나 확인합니다.

첫 실행 시 `data/` 폴더와 CSV 파일이 헤더와 함께 자동으로 생성됩니다.

## 프로젝트 구조

```text
.
├── main.py              # 프로그램 실행 및 화면 전환
├── home.py              # 홈 화면과 달력
├── ui.py                # 공통 색상, 글꼴, 카드, 버튼, 그래프 등 UI 요소
├── config.py            # 데이터 경로, CSV 헤더, 데이터 파일 초기화
├── calorie_diary.py     # 칼로리 기록 (입력, 조회, 수정, 삭제, 일일 계산)
├── daily_todo.py        # 날짜별 할 일 추가·완료·수정·삭제
├── body_tracker.py      # 신체 수치 기록 및 변화 확인
├── weekly_summary.py    # 주간 집계 및 리포트 화면
├── docs/                # 기능 문서, 회의록, 팀원 소개
└── data/                # 실행 시 자동 생성되는 사용자 데이터
    ├── calories.csv
    ├── body_tracker.csv
    └── todo.csv
```

## 데이터 저장 형식

모든 기록은 `data/` 폴더의 CSV 파일에 저장됩니다. 경로와 헤더는 `config.py`에서 한곳으로 관리합니다.

| **파일** | **컬럼** |
|---|---|
| `calories.csv` | `id, date, type, name, kcal` (`type`: `intake` / `burn`) |
| `todo.csv` | `id, date, title, done` (`done`: `True` / `False`) |
| `body_tracker.csv` | `id, date, height_cm, weight_kg, skeletal_muscle_mass_kg, body_fat_percentage` |

날짜 형식은 `YYYY-MM-DD`입니다.

## 개발 가이드

- 데이터 경로나 CSV 헤더가 필요한 모듈은 새로 만들지 말고 `config.py`에서 import합니다.

```python
from config import CALORIE_CSV, TODO_CSV, BODY_TRACKER_CSV
```

- 각 기능 화면은 `build_xxx(app, parent)` 형태의 함수로 제공하고, `main.py`의 `App`에서 연결합니다.

```python
home.build_home(app, parent)
daily_todo.build_todo(app, parent)
calorie_diary.build_calorie(app, parent)
body_tracker.build_body(app, parent)
weekly_summary.build_weekly(app, parent)
```

- 화면 코드와 CSV 처리·계산 코드는 가능한 한 함수로 분리해 테스트하기 쉽게 유지합니다.
- 공통 색상, 글꼴, 카드, 버튼, 그래프 등의 UI 요소는 `ui.py`에서 관리합니다.

## 기여하기

프로젝트의 작업 및 기여 방법은 [CONTRIBUTING.md](CONTRIBUTING.md)를 참고해 주세요.

모든 참여자는 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)를 따릅니다.

## 팀원

| **이름** | **역할** | **담당 기능** | **GitHub** |
|---|---|---|---|
| 강태욱 | 팀장 | 칼로리 다이어리 | `kangtaewook1213` |
| 박지원 | 개발 리드 | 데일리 To-do 및 공통 구조 | `Bighipo` |
| 김도훈 | 문서 담당 | 신체 변화 트래커 | `propkim` |
| 오세영 | 리뷰·품질 담당 | 주간 건강 리포트 | `osy04` |

## 향후 개선

- 자동화된 테스트 추가
- 신체 기록 관리 기능 확장
- 주간 통계 및 리포트 항목 확장

## 라이선스

MIT License를 사용합니다.

자세한 내용은 [LICENSE](LICENSE)를 참고해 주세요.