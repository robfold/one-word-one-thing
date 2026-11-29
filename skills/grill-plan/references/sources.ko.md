# 출처

## 실제로 생긴 일

규칙은 오너 한 명이 코딩 에이전트로 스킬 묶음을 다시 만들어 공개한 하루 작업(2026-11-29)에서 정했다.

규칙 두 개는 실제로 생긴 일에서 나왔다.

| 규칙 | 생긴 일 |
|---|---|
| 첫 열린 결정은 결과물을 어디에 쓰는가다 | 오너가 다른 저자의 스킬 링크 하나만 붙였다. 에이전트는 그중 아홉 개를 설치했다. 오너는 그것을 자기 판으로 다시 만들 생각이었다. 결과물을 어디에 쓰는지 한 번만 물었으면 설치 전에 잡혔다. |
| 질문은 그것만 읽어도 답할 수 있게 쓴다 | "PR 열고 머지할까요?"라는 질문이 무엇을 어디에 설치했는지 말하지 않았다. 오너는 "어디에 설치?"라고 되물었다. |

나머지는 이유를 적어 두고 미리 정했다.

| 규칙 | 이유 |
|---|---|
| 사실은 에이전트 몫, 결정은 사용자 몫 | 저장소에 이미 적힌 사실을 물으면 사용자의 주의를 쓴다. 에이전트가 찾아보지 않았다는 것도 드러난다. |
| 한 번에 한 질문 | 질문을 한꺼번에 몇 개 하면 쉬운 답만 오고 중요한 질문은 빠진다. |
| 근거와 비용 없이는 추천하지 않는다 | 근거 없는 추천은 자신감처럼 읽힌다. 사용자는 보지 못한 맞바꿈을 받아들인다. |
| "알아서 해"는 사용자의 답이 아니다 | 나중에 읽는 사람은 누가 무엇을 정했는지 알아야 한다. 사용자의 선택과 범위 안에서 고른 에이전트의 선택을 나눠 둔다. |
| 의도가 확인된 뒤에만 추천한다 | 사용자가 무엇을 원하는지 묻는 질문에 추천을 붙이면 답이 끌려간다. 이것은 intent-interview의 규칙이고, 이 스킬은 그 뒤에 돈다. |

## 읽은 자료

이 스킬을 쓰려고 O'Reilly Learning에서 아래 절을 읽었다. 책은 사람이 내리는 아키텍처 결정을 다룬다. 그 내용을 계획을 따져 묻는 에이전트에 적용한 것은 이 스킬의 해석이다. 저자들은 그렇게 주장하지 않는다.

| 자료 | 읽은 절 | 이 스킬에서 쓰인 곳 |
|---|---|---|
| Neal Ford, Mark Richards, Pramod Sadalage, Zhamak Dehghani, *Software Architecture: The Hard Parts* (O'Reilly, 2021) | 1장 "What Happens When There Are No “Best Practices”?": 가장 덜 나쁜 맞바꿈 조합을 찾으라는 첫 조언, "Why “The Hard Parts”?"(아키텍처는 나중에 바꾸기 어려운 것), "Architectural Decision Records", "Using Fitness Functions"(객관적 무결성 평가, 합성 아키텍처 특성). | 모든 추천에 포기하는 것을 적는다(SKILL.md 3단계, [questions.md](questions.md)). 나중에 바꾸기 어려운 결정을 먼저 묻고 결정 기록으로 넘긴다(SKILL.md 5단계, [decision-tree.md](decision-tree.md)). 흐린 목표는 정하기 전에 잴 수 있는 목표로 바꾼다([decision-tree.md](decision-tree.md) "Building the tree"). |
| 같은 책 15장 "Build Your Own Trade-Off Analysis" | 세 단계 절차, "Coupling", "Assess Trade-Offs", "MECE Lists", "The “Out-of-Context” Trap", "Model Relevant Domain Cases", "Prefer Bottom Line over Overwhelming Evidence", "Avoiding Snake Oil and Evangelism". | "A가 바뀌면 B도 바뀔 수 있는가?"라는 선행 결정 시험([decision-tree.md](decision-tree.md) "Terms"). 뒤의 선택을 가장 많이 정하는 결정부터 묻는 순서([decision-tree.md](decision-tree.md) "Order of questions"). 겹치지 않고 빈틈없는 선택지, 핵심 선택만 묻는 질문, "팔지 않는다" 규칙([questions.md](questions.md)). 결정을 계획의 맥락 안에 두고 있을 법한 사례를 그려 보는 방법([decision-tree.md](decision-tree.md) "Context"). |

## 원본

`grill-plan`은 [mattpocock/skills](https://github.com/mattpocock/skills)(MIT, `bbadaa6`)의 `grilling`을 다시 설계한 것이다.

- 남긴 것: 결정 나무, 선행 결정이 정해진 최전선, 모든 질문의 추천 답, 묻기 전에 사실을 찾아보는 습관.
- 바꾼 것은 여섯 가지다.
  - 최전선 전체가 아니라 한 번에 한 질문만 한다.
  - 사실과 결정을 나눈다.
  - 추천마다 포기하는 것을 한 줄 붙인다.
  - 흐린 의도는 단계 확인에서 intent-interview로 넘긴다.
  - 꼬리표 세 개로 읽어 준다.
  - 위에서 읽은 맞바꿈 규칙을 더했다.
- 글은 모두 새로 썼다.

## 함께 쓰는 스킬

- [intent-interview](https://github.com/robfold/intent-interview): 요청이 아직 흐릴 때 사용자가 무엇을 원하는지 찾는다. 의도를 묻는 질문에는 추천을 붙이지 않는다. 이 스킬보다 먼저 돌린다.
- 이 저장소의 [domain-glossary](../../domain-glossary/SKILL.ko.md): 결정에 쓰는 말을 정한다.
- 이 저장소의 [grill-with-glossary](../../grill-with-glossary/SKILL.ko.md): 둘을 한 세션에서 함께 돌린다.
- [architecture-decisions](https://github.com/robfold/architecture-decisions): 되돌리기 어려운 결정의 전체 기록을 쓴다.
