# 출처

## 실제로 생긴 일

규칙은 오너 한 명이 코딩 에이전트로 스킬 묶음을 다시 만들어 공개한 하루 작업(2026-11-29)에서 정했다.

규칙 하나는 실제로 생긴 일에서 나왔다.

| 규칙 | 생긴 일 |
|---|---|
| 이름은 쓰기 전에 확인하고, 잘못 쓴 이름은 `_Avoid_`에 적는다 | 에이전트가 기계 하나를 다른 기계의 이름으로 불렀다. 오너의 기록에는 그 이름이 다른 서버의 것이라고 이미 적혀 있었다. 보고를 고쳐야 했다. |

나머지는 이유를 적어 두고 미리 정했다.

| 규칙 | 이유 |
|---|---|
| 개념 하나에 이름 하나 | 한 대상에 이름이 둘이면 처음에는 해가 없어 보인다. 그러다 코드가 그것을 두 대상으로 만들거나, 이름 하나가 두 대상을 덮는다. |
| 에이전트의 추론은 항목이 아니라 질문이다 | 짐작한 정의를 한 번 적으면 다음 사람에게는 사실이 된다. |
| 정해진 그 턴에 쓴다 | 세션이 끝날 즈음이면 용어 뒤의 이유를 잊는다. |
| 코드 이름 바꾸기는 목록으로만 남긴다 | 이름을 바꾸면 사용자가 바꾸라고 하지 않은 코드까지 건드린다. |
| 용어집은 말을 담고 결정은 담지 않는다 | 정의 안에 든 결정은 눈에 띄지 않고, 옆에 이유도 대안도 없다. |

## 읽은 자료

이 스킬을 쓰려고 O'Reilly Learning에서 아래 절을 읽었다. 책들은 사람 팀이 분야 전문가와 함께 소프트웨어를 만드는 일을 다룬다. 그 내용을 용어집을 관리하는 코딩 에이전트에 적용한 것은 이 스킬의 해석이다. 저자들은 그렇게 주장하지 않는다.

| 자료 | 읽은 절 | 이 스킬에서 쓰인 곳 |
|---|---|---|
| Eric Evans, *Domain-Driven Design: Tackling Complexity in the Heart of Software* (Addison-Wesley, 2003) | 2장 "Communication and the Use of Language": "Ubiquitous Language", "Modeling Out Loud", "One Team, One Language", "Documents Should Complement Code and Speech", "Documents Should Work for a Living and Stay Current". | 세 가지 실패인 통역, 갈라진 뜻, 멀어짐(SKILL.md). 용어집의 용어로 상황을 소리 내어 말하기([scenarios.md](scenarios.md) "Say it out loud"). 사용자와 코드가 한 언어를 쓰고 같은 대상에 다른 어휘를 두지 않기("개념 하나에 이름 하나" 규칙). 코드가 이미 말하는 구현은 정의에 넣지 않기([glossary-format.md](glossary-format.md)). "아무도 쓰지 않는 용어는 경고다" 규칙. 말이 바뀌면 모델이 바뀌므로 코드 이름 바꾸기를 목록으로 남기기(6단계). |
| Vlad Khononov, *Learning Domain-Driven Design* (O'Reilly, 2021) | 2장 "Discovering Domain Knowledge": "Language of the Business", "Consistency"(뜻이 둘인 용어, 같은 뜻의 다른 용어), "Continuous Effort", "Tools", "Challenges". | 기술 용어 없이 프로젝트의 말로 쓰는 정의(규칙). 뜻이 둘인 용어를 나누고 같은 뜻의 용어를 가르기([glossary-format.md](glossary-format.md) "One name, one concept"). 용어를 정한 사람이 파일을 고치기([glossary-format.md](glossary-format.md) "Files"). 명사는 용어집에, 동작은 상황과 테스트에 두기([scenarios.md](scenarios.md) "Where behaviour goes"). 순조로운 경우 너머까지 묻기([scenarios.md](scenarios.md) "Past the happy path"). |

## 원본

`domain-glossary`는 [mattpocock/skills](https://github.com/mattpocock/skills)(MIT, `bbadaa6`)의 `domain-modeling`을 다시 설계한 것이다.

- 남긴 것: `GLOSSARY.md`와 `GLOSSARY-MAP.md`, `_Avoid_`가 있는 항목 형식, 정의 안의 관계, 용어집과 대조하기, 경계 사례, 용어집 밖에 두는 결정.
- 바꾼 것은 일곱 가지다.
  - 추론은 항목이 아니라 질문으로 다룬다.
  - 사용자의 설명과 코드를 대조한다.
  - 읽어 줄 때 출처 꼬리표를 붙인다.
  - 코드 이름 바꾸기는 하지 않고 목록으로만 남긴다.
  - 전체 ADR 형식 대신 짧은 초안을 쓴다. 전체 형식은 robfold/architecture-decisions에 있다.
  - 명사는 용어집에, 동작은 상황과 테스트에 둔다.
  - 아무도 쓰지 않는 용어를 경고로 본다.
- 글은 모두 새로 썼다.

## 함께 쓰는 스킬

- 이 저장소의 [grill-plan](../../grill-plan/SKILL.ko.md): 이 말을 쓰는 결정을 정한다.
- 이 저장소의 [grill-with-glossary](../../grill-with-glossary/SKILL.ko.md): 둘을 한 세션에서 함께 돌린다.
- [architecture-decisions](https://github.com/robfold/architecture-decisions): `$write-adr`이 되돌리기 비싼 결정의 전체 기록을 쓴다.
