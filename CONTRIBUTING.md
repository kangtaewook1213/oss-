# 기여 가이드

Health Log 프로젝트에 기여해 주셔서 감사합니다.

이 문서는 팀원과 타 팀·외부 기여자가 프로젝트에 기여할 때 사용하는 작업 절차를 설명합니다.

- 프로그램 소개와 실행 방법은 [README.md](README.md)를 참고해 주세요.
- 모든 참여자는 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)를 따릅니다.

## 개발 환경

- Python 3.12 이상 권장
- 별도의 외부 Python 패키지 설치는 필요하지 않습니다.

실행:

```bash
python main.py
```

환경에 따라 다음 명령을 사용할 수 있습니다.

```bash
python3 main.py
```

Linux 환경에서 `tkinter`가 설치되어 있지 않은 경우 별도로 설치해야 할 수 있습니다.

## 팀원 작업 흐름

1. 작업 전에 Issue를 만들거나 기존 Issue를 확인합니다.
2. 최신 `main`을 기준으로 작업 브랜치를 만듭니다.
3. `main`에는 직접 커밋하지 않습니다.
4. 하나의 Issue는 하나의 Pull Request로 처리하는 것을 원칙으로 합니다.
5. 변경 내용을 직접 확인한 뒤 커밋하고 Push합니다.
6. Pull Request를 만들고 작성자 외 팀원 1명 이상을 Reviewer로 지정합니다.
7. Approve 1개 이상을 받은 뒤 작성자가 `main`에 병합합니다.

### 브랜치 이름

무엇을 하는 브랜치인지 알 수 있도록 작성합니다.

예:

```text
feature/calorie-diary
fix/csv-encoding
docs/final-document-cleanup
```

### 커밋 메시지

한 커밋에는 하나의 의미 있는 변경을 담습니다.

권장 형식:

```text
종류: 변경 내용 (#이슈번호)
```

예:

```text
docs: 데이터 저장 규약 현행화 (#143)
fix: 빈 칼로리 기록 처리 오류 수정 (#120)
```

| 접두어 | 용도 |
|---|---|
| `feat:` | 기능 추가 |
| `fix:` | 버그 수정 |
| `docs:` | 문서 수정 |
| `refactor:` | 코드 구조 정리 |
| `test:` | 테스트 |
| `chore:` | 기타 설정 및 정리 |

## Pull Request

Pull Request에는 다음 내용을 포함합니다.

- 무엇을 바꿨는지
- 왜 바꿨는지
- 관련 Issue (`Closes #이슈번호`)
- 어떻게 확인했는지
- UI가 변경된 경우 스크린샷

하나의 Pull Request에는 가능한 한 하나의 Issue에 해당하는 변경만 포함합니다.

## 타 팀·외부 기여자

### Issue 선택

현재 기여 가능한 작업은 GitHub Issues의 `good first issue` 라벨을 확인해 주세요.

- 작업하고 싶은 Issue에 댓글을 남깁니다.
- 담당자로 지정된 뒤 작업을 시작합니다.
- 이미 담당자가 있는 Issue에는 중복 작업을 하지 않습니다.
- 원하는 작업이 없다면 새로운 Issue로 개선 내용을 제안할 수 있습니다.

### 과거 Good First Issue 기여 사례

프로젝트 진행 과정에서 다음 `good first issue`를 활용해 타 팀 기여를 진행했습니다.

- [#64 달력 날짜 버튼에 주말 색상 적용](https://github.com/kangtaewook1213/oss-/issues/64)
- [#65 메인 달력에 오늘 날짜로 이동 버튼 추가](https://github.com/kangtaewook1213/oss-/issues/65)

위 Issue는 이미 완료된 기여 사례입니다.

현재 새로 기여할 작업은 GitHub Issues에서 열려 있는 Issue와 `good first issue` 라벨을 확인해 주세요.

### Fork 및 작업 브랜치 생성

저장소를 Fork한 뒤 자신의 Fork를 clone합니다.

```bash
git clone https://github.com/<내-아이디>/oss-.git
cd oss-
```

작업용 브랜치를 생성합니다.

```bash
git checkout -b feature/작업이름
```

프로그램을 실행해 현재 상태를 확인합니다.

```bash
python main.py
```

### 최신 상태 반영

원본 저장소의 변경 사항이 필요한 경우 `upstream`을 등록하여 최신 `main`을 반영할 수 있습니다.

```bash
git remote add upstream https://github.com/kangtaewook1213/oss-.git
git fetch upstream
git merge upstream/main
```

GitHub Fork 페이지의 `Sync fork` 기능을 사용해도 됩니다.

### Pull Request 제출

작업이 끝나면 자신의 Fork에 Push하고 원본 저장소의 `main`을 대상으로 Pull Request를 생성합니다.

Pull Request에는 관련 Issue 번호와 변경 내용, 변경 이유, 확인 방법을 작성합니다.

리뷰에서 수정 요청을 받으면 같은 브랜치에 추가 커밋을 Push합니다. 기존 Pull Request에 변경 내용이 자동으로 반영됩니다.

## 충돌이 발생한 경우

같은 파일의 같은 부분을 서로 다르게 수정하면 충돌이 발생할 수 있습니다.

1. 충돌 파일에서 `<<<<<<<`, `=======`, `>>>>>>>` 표시를 확인합니다.
2. 두 변경 내용을 비교하고 최종적으로 남길 내용을 결정합니다.
3. 충돌 표시를 모두 제거합니다.
4. 프로그램 또는 수정한 문서를 다시 확인합니다.
5. 같은 브랜치에 커밋하고 Push합니다.

어떤 내용을 남겨야 할지 판단하기 어려운 경우 임의로 삭제하지 않고 Issue 또는 Pull Request에서 팀원과 논의합니다.

## 프로젝트 수정 시 주의사항

- 데이터 경로와 CSV 헤더는 `config.py`에서 공통으로 관리합니다.
- 각 기능 모듈에서 데이터 경로나 CSV 헤더를 임의로 새로 정의하지 않습니다.
- CSV 컬럼 구조를 변경해야 할 경우 먼저 Issue에서 논의합니다.
- 실행 중 생성되는 `data/*.csv`는 개인 데이터이므로 커밋하지 않습니다.
- 토큰, 비밀번호, 개인정보를 저장소에 올리지 않습니다.
- 공통 구조나 다른 담당자의 기능을 크게 수정할 경우 먼저 Issue 또는 팀 채널을 통해 공유합니다.

## Pull Request 제출 전 확인

- [ ] 관련 Issue가 있다.
- [ ] 변경 내용이 Issue의 작업 범위와 일치한다.
- [ ] 최신 `main`을 반영했다.
- [ ] 프로그램 또는 변경한 문서를 직접 확인했다.
- [ ] 충돌 표시(`<<<<<<<`, `=======`, `>>>>>>>`)가 남아 있지 않다.
- [ ] `data/*.csv` 등 개인 데이터가 포함되지 않았다.
- [ ] UI를 변경했다면 스크린샷을 첨부했다.
- [ ] PR 본문에 `Closes #이슈번호`를 작성했다.
- [ ] AI 도구를 사용했다면 PR 본문에 사용 여부를 작성했다.

## 코드 규칙

- Python 코드는 PEP 8 스타일을 기준으로 작성합니다.
- 기능별 코드는 가능한 한 담당 모듈로 분리합니다.
- 공통 UI 요소는 `ui.py`에서 관리합니다.
- 데이터 경로와 CSV 헤더는 `config.py`에서 import합니다.
- CSV 파일은 프로젝트에서 사용하는 UTF-8 계열 인코딩 규칙을 유지합니다.
- 새로운 외부 라이브러리를 추가할 경우 `requirements.txt`에 기록합니다.

## 리뷰

- 작성자 외 팀원 1명 이상이 Pull Request를 리뷰합니다.
- 리뷰 요청에는 가능한 한 48시간 이내에 응답합니다.
- 수정이 필요한 경우 `Request changes`, 문제가 없으면 `Approve`를 사용합니다.
- 내용 없는 승인만 남기기보다 실행 결과나 변경 내용을 확인했다는 구체적인 기록을 남깁니다.

## AI 도구

AI 도구를 사용할 수 있습니다.

생성된 코드나 문서는 직접 확인한 뒤 반영하고 Pull Request 설명에 사용 여부를 작성합니다.

## 행동 수칙

모든 참여자는 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)를 따릅니다.
