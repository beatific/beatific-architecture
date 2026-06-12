# Beatific Architecture

Beatific Architecture는 Codex에서 아키텍처 산출물을 단계적으로 작성하기 위한 파일 기반 플러그인입니다.  
TOGAF ADM, ADD, C4 Model, Arc42, Lightweight ATAM을 조합해 범위 정의부터 최종 아키텍처 문서까지 진행합니다.

## 설치 방법

이 저장소를 내려받은 뒤 플러그인 루트에서 설치 스크립트를 실행합니다.

```bash
git clone <repository-url>
cd beatific-architecture
python3 scripts/install_personal_plugin.py
```

설치가 끝나면 Codex를 재시작하고, 플러그인 목록에서 `beatific-architecture`를 설치 또는 활성화합니다.

기본 설치 위치는 다음과 같습니다.

```text
~/.codex/plugins/beatific-architecture
```

기본 personal marketplace 파일은 다음 위치에 생성 또는 갱신됩니다.

```text
~/.agents/plugins/marketplace.json
```

이미 같은 위치에 플러그인이 있으면 `--force` 옵션으로 교체할 수 있습니다.

```bash
python3 scripts/install_personal_plugin.py --force
```

## 빠른 시작

프로젝트 폴더에서 Codex를 열고 다음 명령으로 시작합니다.

```text
$beatific-architecture architecture start
```

이후 작업 파일은 현재 프로젝트 폴더의 `architecture-method/` 아래에 생성됩니다.

```text
architecture-method/
  steps/
  templates/
  inputs/
  reviews/
  feedback/
  outputs/
  state.md
```

## 기본 사용 흐름

```text
architecture step 1
architecture template 1
```

생성된 입력 파일을 작성합니다.

```text
architecture-method/inputs/01-scope-input.md
```

작성 후 검토와 산출물 생성을 실행합니다.

```text
architecture review 1
architecture output 1
```

산출물을 확인한 뒤 feedback 파일을 작성하고 반영합니다.

```text
architecture feedback 1
architecture step 2
```

## 단계별 개요

| 단계 | 이름 | 주요 목적 | 대표 산출물 |
| --- | --- | --- | --- |
| 1 | Scope | 아키텍처 범위, 목표, 이해관계자, 제약 정의 | `01-scope.md` |
| 2 | Requirements & Quality | 기능 요구사항과 품질속성 시나리오 정리 | `02-requirements-quality.md` |
| 3 | Context | 시스템 경계와 외부 연계 정의 | `03-context.md`, `03-context.drawio` |
| 4 | Strategy | 후보 아키텍처 스타일과 전략 수립 | `04-strategy.md` |
| 5 | Container | 상위 컨테이너 구조 설계 | `05-container.md`, `05-container.drawio` |
| 6 | Component | 주요 컨테이너 내부 컴포넌트 설계 | `06-component.md`, `06-component.drawio` |
| 7 | ADR | 주요 아키텍처 의사결정 기록 | `07-adr.md` |
| 8 | Review & Risk | 리스크, 트레이드오프, 품질속성 검토 | `08-review-risk.md` |
| 9 | Roadmap | 구현 및 전환 로드맵 수립 | `09-roadmap.md` |
| 10 | Finalize | Arc42 기반 최종 아키텍처 문서 생성 | `10-final-architecture.md` |

## 주요 명령

| 명령 | 설명 |
| --- | --- |
| `architecture start` | 작업 구조를 생성하고 전체 단계를 안내 |
| `architecture step <번호>` | 특정 단계의 목적, 입력, 산출물을 안내 |
| `architecture template <번호>` | 단계 입력 파일 생성 |
| `architecture review <번호>` | 입력 파일 검토 |
| `architecture output <번호>` | 단계 산출물 생성 |
| `architecture feedback <번호>` | feedback 파일을 반영하고 단계 완료 처리 |
| `architecture status` | 현재 진행 상태 확인 |
| `architecture finalize` | Arc42 기반 최종 문서 생성 |

## 디렉터리 구조

```text
beatific-architecture/
  .codex-plugin/plugin.json
  skills/beatific-architecture/SKILL.md
  resources/
    steps/
    templates/
    reviews/
  scripts/
    install_personal_plugin.py
  USAGE.md
  README.md
```

## 개발자

- Developer: beatific
- Email: beatific.cho@gmail.com
