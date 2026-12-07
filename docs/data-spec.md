# 데이터 저장 규약

> 논의 이슈: #143  
> 최종 수정: 2026-12-06

## 1. 저장 위치

- 프로젝트 `data/` 폴더에 실행 데이터를 저장한다.
- 데이터 파일 경로와 CSV 헤더는 `config.py`에서 공통으로 정의한다.
- 각 기능 모듈은 데이터 경로나 CSV 헤더를 별도로 정의하지 않고 `config.py`에서 import하여 사용한다.

## 2. 파일 구성

| 파일 | 용도 | 컬럼 |
|---|---|---|
| `data/calories.csv` | 칼로리 기록 | `id,date,type,name,kcal` |
| `data/todo.csv` | 할 일 기록 | `id,date,title,done` |
| `data/body_tracker.csv` | 신체 정보 기록 | `id,date,height_cm,weight_kg,skeletal_muscle_mass_kg,body_fat_percentage` |

## 3. 공통 컬럼 규칙

| 컬럼 | 형식 | 비고 |
|---|---|---|
| `id` | 숫자 ID | 기존 기록의 가장 큰 ID + 1 |
| `date` | `YYYY-MM-DD` | 예: `2026-12-06` |

## 4. 칼로리 기록

| 컬럼 | 형식 | 비고 |
|---|---|---|
| `type` | `intake` / `burn` | `intake`: 섭취, `burn`: 소모 |
| `name` | 문자열 | 음식 또는 운동 이름 |
| `kcal` | 0 이상의 정수 | 칼로리 값 |

예시:

```csv
id,date,type,name,kcal
1,2026-12-06,intake,아침 식사,500
2,2026-12-06,burn,러닝,300
```

## 5. 할 일 기록

| 컬럼 | 형식 | 비고 |
|---|---|---|
| `title` | 문자열 | 할 일 내용 |
| `done` | `True` / `False` | 완료 여부 |

예시:

```csv
id,date,title,done
1,2026-12-06,스트레칭,True
2,2026-12-06,물 2L 마시기,False
```

## 6. Body Tracker 기록

| 컬럼 | 형식 | 비고 |
|---|---|---|
| `height_cm` | 실수 | 키(cm), 0보다 큰 값 |
| `weight_kg` | 실수 | 체중(kg), 0보다 큰 값 |
| `skeletal_muscle_mass_kg` | 실수 | 골격근량(kg), 0 이상 |
| `body_fat_percentage` | 실수 | 체지방률(%), 0~100 |

예시:

```csv
id,date,height_cm,weight_kg,skeletal_muscle_mass_kg,body_fat_percentage
1,2026-12-06,174.0,72.0,32.5,18.0
```

## 7. 공통 저장 규칙

- CSV 구분자는 쉼표(`,`)를 사용한다.
- CSV는 UTF-8 계열 인코딩을 사용한다.
- 기능 모듈에서는 BOM 호환을 위해 `utf-8-sig`로 CSV 파일을 읽고 쓴다.
- 프로그램 시작 시 `data/` 폴더와 필요한 CSV 파일이 없으면 헤더와 함께 자동 생성한다.
- 데이터를 읽을 때 파일이 없으면 빈 기록으로 처리한다.
- 잘못된 형식의 데이터는 각 기능의 읽기 과정에서 예외 처리한다.

## 8. Git 처리

- 실행 중 생성되는 실제 사용자 데이터 `data/*.csv`는 Git에서 추적하지 않는다.
- `.gitignore`에서 `data/*.csv`를 제외하도록 설정한다.
- 샘플 데이터가 필요한 경우 `data/sample/` 아래에 두고 저장소에 포함할 수 있다.
