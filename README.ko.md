# Shared Language

분명한 계획을 결정 하나씩 질문으로 검증합니다. 그동안 프로젝트의 공용 용어를 `GLOSSARY.md`에 남깁니다.

Shared Language는 작은 에이전트 스킬 3개입니다. `grill-plan`은 계획에 남은 미결정 사항을 찾아 의존 순서대로 하나씩 정합니다. 질문마다 추천 답과 그 근거를 붙입니다. `domain-glossary`는 개념 하나에 이름 하나만 남깁니다. 용어를 경계 사례로 시험하고, 정해지는 즉시 적습니다. `grill-with-glossary`는 두 스킬을 한 세션에서 함께 돌립니다.

[English](README.md) | 한국어

## 막아 주는 문제

- 미결정 사항이 남은 계획으로 에이전트가 바로 만들기 시작하는 일
- 질문 순서가 틀려서 뒤 답이 앞 답을 쓸모없게 만드는 일
- 코드를 읽으면 알 수 있는 사실을 에이전트가 사람에게 묻는 일
- 한 개념에 이름이 세 개 붙거나, 한 단어가 두 뜻으로 코드와 대화에 퍼지는 일
- 사용자의 답이나 코드가 아니라 에이전트의 추측으로 용어 정의를 적는 일
- 되돌리기 비싼 결정을 결정 기록이 아니라 용어집에 묻어 두는 일

## 무엇을 얻는가

| 제공 기능 | 작동 방식 | 얻는 이점 |
|---|---|---|
| 결정 트리와 프런티어 | 선행 결정이 정해진 질문만, 한 번에 하나씩 묻습니다 | 뒤 답 때문에 앞 답을 버리지 않습니다 |
| 근거가 붙은 추천 답 | 질문마다 파일, 제약, 앞선 답을 근거로 댑니다 | "네"로 빨리 답하고, 이유도 봅니다 |
| 사실과 결정 분리 | 사실은 에이전트가 찾고, 결정은 사용자가 합니다 | 저장소에 있는 내용을 다시 묻지 않습니다 |
| 세 갈래 되읽기 | 사용자가 정한 것, 사용자가 준 범위 안에서 에이전트가 정한 것, 아직 열린 것을 나눕니다 | 말없이 가정한 것이 남지 않습니다 |
| 개념 하나에 이름 하나 | 정의를 단정하게 쓰고 `_Avoid_` 줄에 다른 이름을 적습니다 | 코드와 대화의 말이 짧고 같아집니다 |
| 경계 사례 | 구체적인 경계 상황으로 두 뜻 중 하나를 고르게 합니다 | 규칙이 어려워져도 용어가 버팁니다 |
| 결정 넘기기 | 되돌리기 비싼 결정은 `$write-adr`나 짧은 초안으로 넘깁니다 | 용어집이 용어집으로 남습니다 |

## 스킬

| 스킬 | 부르는 쪽 | 쓰는 때 |
|---|---|---|
| `skills/grill-plan` | 사용자 또는 에이전트 | 계획이 분명하고 검증이 필요할 때 |
| `skills/domain-glossary` | 사용자 또는 에이전트 | 용어를 만들거나, 따지거나, 바꿀 때 |
| `skills/grill-with-glossary` | 사용자만 | 두 일을 한 세션에서 하고 싶을 때 |

`grill-plan`은 모든 질문에 추천 답을 붙입니다. 일부러 그렇게 합니다. 이 스킬은 의도가 분명해진 **뒤에** 씁니다. 요청이 아직 흐리면 [intent-interview](https://github.com/robfold/intent-interview)를 먼저 씁니다. 그 스킬은 무엇을 원하는지 묻는 질문에 추천 답을 붙이지 않습니다. 추천 답이 사용자의 답을 끌어당기기 때문입니다.

온전한 결정 기록이 필요하면 `domain-glossary`가 [architecture-decisions](https://github.com/robfold/architecture-decisions)로 넘깁니다. 그 스킬이 설치돼 있을 때만 넘깁니다.

## 작업 흐름

`grill-plan`은 **Read → Map → Ask → Update → Read back → Record** 순서로 진행합니다.

1. 계획과 계획이 건드리는 코드를 읽습니다. 알게 된 것을 확인된 사실, 추론, 미확인으로 나눕니다.
2. 미결정 사항을 트리로 그리고 프런티어를 표시합니다.
3. 프런티어에서 질문 하나를 추천 답, 근거와 함께 묻습니다.
4. 답을 적고 프런티어를 다시 계산합니다.
5. 모든 결정을 세 갈래로 되읽고 확인을 기다립니다.
6. 확인된 목록을 다음 단계가 읽을 곳에 적습니다.

`domain-glossary`는 **Locate → Challenge → Probe → Check → Write → Hand off** 순서로 진행합니다.

## 설치

skills CLI로 설치합니다.

```sh
npx skills add robfold/shared-language
```

또는 저장소를 복제하고 스킬을 사용자 skills 폴더로 복사합니다.

```sh
git clone https://github.com/robfold/shared-language.git
cd shared-language
mkdir -p ~/.agents/skills
cp -R skills/grill-plan skills/domain-glossary skills/grill-with-glossary ~/.agents/skills/
```

Codex에서만 찾게 하려면 같은 폴더를 `~/.codex/skills/`로 복사합니다.

## 사용

```text
$grill-plan 세션을 쿠키 밖으로 옮기는 계획이야. 남은 결정을 찾아서 하나씩 같이 정하자.
```

```text
$domain-glossary 사람과 로그인을 둘 다 "계정"이라고 부르고 있어. GLOSSARY.md에서 정리해 줘.
```

```text
$grill-with-glossary docs/refunds.md의 환불 계획을 검증하고, 하는 동안 GLOSSARY.md를 갱신해 줘.
```

## 경계

- CLI, 웹앱, 런타임 의존성을 만들지 않습니다.
- 코드의 이름을 바꾸지 않습니다. 새 용어에 따라 바꿀 이름의 목록만 내고, 결정은 사용자가 합니다.
- 온전한 ADR 관례를 담지 않습니다. 그 관례는 architecture-decisions에 있습니다.
- commit, 공개, 외부 시스템 write를 자동으로 하지 않습니다.
- 질문 검증은 결정을 정합니다. 실행이나 배포를 승인하지 않습니다.

## 출처

Matt Pocock의 MIT 프로젝트 [`mattpocock/skills`](https://github.com/mattpocock/skills)의 [`grilling`](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling), [`domain-modeling`](https://github.com/mattpocock/skills/tree/main/skills/engineering/domain-modeling), [`grill-with-docs`](https://github.com/mattpocock/skills/tree/main/skills/engineering/grill-with-docs)를 다시 설계했습니다. 결정 트리, 선행 결정이 정해진 프런티어, 추천 답, `_Avoid_`가 있는 단정한 용어집은 그 프로젝트에서 왔습니다. 문장, 한 번에 한 질문, 사실과 결정의 분리, 세 갈래 되읽기, 경계 사례 안내, robfold 스킬로 넘기기는 새로 썼습니다.

- Eric Evans, *Domain-Driven Design: Tackling Complexity in the Heart of Software* (2003): 보편 언어(ubiquitous language)와 경계 맥락(bounded context)
- Martin Fowler, [Ubiquitous Language](https://martinfowler.com/bliki/UbiquitousLanguage.html), [Bounded Context](https://martinfowler.com/bliki/BoundedContext.html)
- Michael Nygard, [Documenting Architecture Decisions](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions)

## 라이선스

MIT. Copyright (c) 2026 Matt Pocock. Copyright (c) 2026 Rob.
