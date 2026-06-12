# Beatific Architecture Plugin Usage

이 문서는 `beatific-architecture` plugin을 다른 프로젝트 폴더 또는 다른 사용자 환경에서 사용하는 방법을 설명한다.

## 1. 현재 PC의 다른 폴더에서 사용

현재 PC에는 이미 개인 marketplace가 등록되어 있다.

```text
~/.agents/plugins/marketplace.json
```

따라서 다른 프로젝트 폴더에서 사용하려면 다음 순서로 진행한다.

1. Codex를 재시작한다.
2. Codex plugin 목록에서 `beatific-architecture`를 설치 또는 활성화한다.
3. 사용하려는 프로젝트 폴더에서 Codex를 연다.
4. 다음처럼 skill을 호출한다.

```text
$beatific-architecture architecture start
```

이후 작업은 현재 프로젝트 폴더에 생성되는 `architecture-method/` 기준으로 진행된다.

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

## 2. 기본 사용 흐름

```text
$beatific-architecture architecture start
architecture step 1
architecture template 1
```

생성된 입력 파일을 작성한다.

```text
architecture-method/inputs/01-scope-input.md
```

작성 후 검토와 산출물 생성을 실행한다.

```text
architecture review 1
architecture output 1
```

산출물을 검토한 뒤 feedback 파일을 작성한다.

```text
architecture-method/feedback/01-scope-feedback.md
```

feedback을 반영한다.

```text
architecture feedback 1
```

다음 단계로 이동한다.

```text
architecture step 2
```

## 3. 다른 PC 또는 다른 사용자 환경에 설치

plugin 폴더 전체를 대상 PC로 복사한다.

```text
beatific-architecture/
  .codex-plugin/
  skills/
  resources/
  scripts/
  USAGE.md
```

대상 PC에서 plugin 폴더로 이동한 뒤 설치 스크립트를 실행한다.

```bash
python3 scripts/install_personal_plugin.py
```

기본 설치 위치는 다음과 같다.

```text
~/.codex/plugins/beatific-architecture
```

기본 marketplace 파일은 다음 위치에 생성 또는 갱신된다.

```text
~/.agents/plugins/marketplace.json
```

설치 후 Codex를 재시작하고 plugin 목록에서 `beatific-architecture`를 설치 또는 활성화한다.

## 4. 설치 위치를 지정해서 설치

plugin 저장 위치와 marketplace 위치를 직접 지정할 수 있다.

```bash
python3 scripts/install_personal_plugin.py \
  --plugin-dir ~/.codex/plugins/beatific-architecture \
  --marketplace ~/.agents/plugins/marketplace.json
```

## 5. 프로젝트별 작업 파일

plugin은 원본 리소스를 설치 위치에 보관한다.

```text
~/.codex/plugins/beatific-architecture/resources/
```

하지만 실제 아키텍처 작업 파일은 Codex를 실행한 현재 프로젝트 폴더에 생성한다.

```text
<project>/architecture-method/
```

따라서 같은 plugin을 여러 프로젝트에서 사용해도 프로젝트별 입력, 검토, 산출물이 서로 섞이지 않는다.

## 6. 기존 문서를 입력으로 검토하기

이미 작성된 문서를 입력으로 사용하고 싶으면 파일 경로를 지정한다.

```text
architecture review 1 --input doc/E2160._통합알림/E2161._통합_알림(UMS)_상세_설계/E2161._통합_알림(UMS)_상세_설계.md
```

## 7. 주요 명령

| 명령 | 설명 |
| --- | --- |
| `architecture start` | 작업 구조를 생성하고 전체 단계를 안내 |
| `architecture step <번호>` | 특정 단계의 목적, 입력, 산출물을 안내 |
| `architecture template <번호>` | 단계 입력 파일을 생성 |
| `architecture review <번호>` | 작성된 입력 파일을 검토 |
| `architecture output <번호>` | 단계 산출물을 생성 |
| `architecture feedback <번호>` | feedback 파일을 읽어 산출물을 수정 |
| `architecture status` | 진행 상태를 확인 |
| `architecture finalize` | Arc42 기반 최종 문서를 생성 |

## 8. 문제 해결

plugin이 보이지 않으면 다음을 확인한다.

- Codex를 재시작했는가?
- `~/.agents/plugins/marketplace.json`에 `beatific-architecture` 항목이 있는가?
- marketplace 항목의 `source.path`가 실제 plugin 위치와 맞는가?
- plugin manifest가 존재하는가?

```text
~/.codex/plugins/beatific-architecture/.codex-plugin/plugin.json
```

