# one-word-one-thing

[English](README.md) · 한국어

예전 이름은 `shared-language`입니다.

분명한 계획을 결정 하나씩 질문으로 검증하고, 그동안 프로젝트의 공용 용어를 `GLOSSARY.md`에 남깁니다. 스킬은 세 개입니다. `poke-holes`는 계획의 열린 결정을 서로 기대는 순서대로 정합니다. `term-keeper`는 개념 하나에 이름 하나를 둡니다. `poke-holes-with-terms`는 둘을 한 세션에서 함께 돌립니다.

- **결정은 사용자가 합니다.** 에이전트는 사실을 코드에서 찾아보고, 사용자가 정해야 할 것만 묻습니다. 질문은 한 번에 하나씩, 결정이 서로 기대는 순서대로 합니다.
- **모든 추천은 비용을 보여 줍니다.** 질문마다 추천 답, 근거, 포기하는 것을 붙입니다. 근거가 없으면 "추천 없음"이라고 씁니다.
- **읽어 드리기 전에는 아무것도 만들지 않습니다.** 모든 결정을 **user**, **range**, **open** 가운데 하나로 읽어 드리고, 사용자가 목록을 확인합니다.
- **개념 하나에 이름 하나를 둡니다.** 용어마다 프로젝트의 말로 쓴 정의, 다른 이름을 적는 `_Avoid_` 줄, 그 용어를 시험하는 경계 사례가 붙습니다.
- **짐작은 항목이 아니라 질문입니다.** 정의는 사용자나 코드에서 나오고, 읽어 드릴 때 어느 쪽인지 밝힙니다.
- **결정은 용어집 밖으로 보냅니다.** 되돌리기 비싼 결정은 [architecture-decisions](https://github.com/robfold/architecture-decisions)의 `$write-adr`이나 짧은 초안으로 넘깁니다.

스킬 폴더마다 파일이 두 개 있습니다. `SKILL.md`는 에이전트가 읽는 정본입니다. `SKILL.ko.md`는 같은 내용을 사람이 읽도록 옮긴 한국어판입니다.

## 생김새

```
흐린 요청 ──────── intent-interview (다른 저장소)
분명한 계획 ────── poke-holes ────────── 결정 목록: user / range / open
쓰이는 말 ──────── term-keeper ───── GLOSSARY.md + 코드 이름 바꾸기 목록 (직접 하지 않음)
둘을 함께 ──────── poke-holes-with-terms (사용자가 시작)
되돌리기 어려움 ── architecture-decisions의 write-adr, 또는 짧은 초안
```

| 참고 문서 | 정하는 것 |
|---|---|
| [decision-tree.md](skills/poke-holes/references/decision-tree.md) | 결정, 선행 결정, 최전선, 질문 순서, 멈추는 조건 |
| [questions.md](skills/poke-holes/references/questions.md) | 질문 형식, 사실과 결정의 구분, 답마다 기록하는 방법 |
| [glossary-format.md](skills/term-keeper/references/glossary-format.md) | `GLOSSARY.md`, `GLOSSARY-MAP.md`, 항목 형식, `_Avoid_` |
| [scenarios.md](skills/term-keeper/references/scenarios.md) | 용어를 소리 내어 말하기, 경계 사례, 동작을 두는 곳 |
| [adr-stub.md](skills/term-keeper/references/adr-stub.md) | architecture-decisions가 없을 때 쓰는 짧은 결정 초안 |

계획이 생기기 전에 사용자가 무엇을 원하는지 찾으려면 [intent-interview](https://github.com/robfold/intent-interview)를 씁니다.

## 설치

Claude Code:

```
/plugin marketplace add robfold/one-word-one-thing
/plugin install one-word-one-thing@one-word-one-thing
```

다른 에이전트는 [skills CLI](https://skills.sh)로 설치합니다.

```
npx skills add robfold/one-word-one-thing
```

또는 저장소를 받아 스킬 폴더 세 개를 에이전트의 스킬 폴더에 복사합니다. Claude Code는 `~/.claude/skills/`입니다.

```sh
git clone https://github.com/robfold/one-word-one-thing.git
cp -R one-word-one-thing/skills/poke-holes one-word-one-thing/skills/term-keeper one-word-one-thing/skills/poke-holes-with-terms ~/.claude/skills/
```

## 사용

에이전트에게 "이 계획 그릴해 줘", "구멍 찾아줘", "account를 두 가지 뜻으로 쓰고 있어"처럼 말하면 됩니다. 이름으로 부를 수도 있습니다.

```text
$poke-holes 세션을 쿠키 밖으로 옮기는 계획입니다. 열린 결정을 찾아서 하나씩 같이 정해 주세요.
$term-keeper 사람과 로그인을 둘 다 "account"라고 부르고 있습니다. GLOSSARY.md에서 정리해 주세요.
$poke-holes-with-terms docs/refunds.md의 환불 계획의 구멍을 찾으면서 GLOSSARY.md도 같이 고쳐 주세요.
```

스킬이 하는 일은 이렇습니다.

1. 계획과 코드를 읽고, 알게 된 것을 확인된 사실, 추론, 미확인으로 나눕니다.
2. 열린 결정과 쓰이는 용어를 정리하고, 한 번에 한 질문씩 묻습니다.
3. 정해진 용어는 그 턴에 `GLOSSARY.md`에 씁니다.
4. 무엇이든 만들기 전에 결정 목록(user, range, open)과 출처를 붙인 용어집 변경을 읽어 드립니다.

## 시험

```sh
python3 -m unittest discover -s tests
```

## 출처

이 스킬들은 Matt Pocock의 MIT 라이선스 저장소 [`mattpocock/skills`](https://github.com/mattpocock/skills)에 있는 `grilling`, `domain-modeling`, `grill-with-docs`를 다시 설계한 것입니다. 그리고 다음 세 권과 대조했습니다.

- Neal Ford·Mark Richards·Pramod Sadalage·Zhamak Dehghani, *Software Architecture: The Hard Parts*
- Eric Evans, *Domain-Driven Design: Tackling Complexity in the Heart of Software*
- Vlad Khononov, *Learning Domain-Driven Design*

글은 모두 새로 썼습니다. 실제로 읽은 절, 실제로 생긴 일에서 나온 규칙, 미리 정한 규칙은 [poke-holes](skills/poke-holes/references/sources.ko.md)와 [term-keeper](skills/term-keeper/references/sources.ko.md)의 출처 문서에 적었습니다.

## 라이선스

[MIT](LICENSE). Copyright (c) 2026 Matt Pocock. Copyright (c) 2026 Rob.
