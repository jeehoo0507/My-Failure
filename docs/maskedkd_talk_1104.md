# 11/4 발표 대본 — 2부: 루프 서치 → 강건성 (숫자는 11/4 14:30 기준, final seed 1·2·3)

말할 순서대로. 각 절 = 슬라이드 한 장. **굵은 숫자**는 꼭 말할 것.

---

## 0. 루프가 뭔가 (덱 3·4번)

- 세팅이 너무 많아 사람이 못 돌린다(멘토 지적) → 에이전트가 가설 등록 → 실험 → 판정, 사람은 방향만.
- 규칙: 사전 등록, 결과는 한 번만 판정, seed 분리(탐색 0·4·5 / 최종 1·2·3), 하네스 잠금, Codex 감사.
- 닷새: **학습 run 435, 가설 약 140, 라운드 330, 사람 커밋 26.**

## 1. 탐색 0–3을 한 장으로 (덱 timeline2)

| 탐구 | 질문 | 대표 방법 | 결과 | 왜 막혔나 |
|---|---|---|---|---|
| 0 Waterbirds | 해석 지도로 고르면 나은가 | rollout, gradroll, suffdisc | suffdisc clean 89.6, MaskedKD **WGA 22** | CE와 같은 수준, Waterbirds 전용 위험 → 지나침 |
| 1 CUB 어떤 토큰 | 같은 K에 더 나은 집합 | lateroll, sinkfree, conceptcov | lateroll@29 **+1.17 [0.75, 1.58]**, K=29만 | Full−CE 0.5뿐, 충실 ≠ 학습, Aircraft 이전 안 됨(−0.14) |
| 2 몇 개 | 이미지별 배분 | dynkd, align_dyn, v2 | 어떤 신호도 무작위 이하, v2−v2r **−0.11** | 곡선이 오목: 뺏긴 손실 0.28 > 받은 이득 0.15 |
| 3 얼마나 믿을까 | teacher 지도를 어디에 | v0 필터, teacher top-K, v1 가중 | v1 **+1.76 / +1.06**, CI 0 포함 | 편향 없는 데이터셋 → 고칠 게 없음 |

**한 문장:** "student가 이미 잘 보는 곳에서는 어떤 마스킹 규칙도 ±1 안. 규칙이 갈리는 건 student가 잘못 보는 곳뿐."

## 2. 전환 (덱 pivot)

Waterbirds K=12, WGA: **MaskedKD 22 < random 37 < rollout 51 < CE 68.** 평균 정확도(84)는 멀쩡 → 평균이 붕괴를 숨긴다. → 강건성으로 좁힘.

## 3. 새 질문 + 가설 (덱 question)

student attention으로 teacher 입력을 고르면 student 편향이 teacher 신호에 되먹이는가? (MaskedKD = 입력의 on-policy distillation.) 밤새 세 게이트.

## 4. 게이트 3 — 고리 (덱 gate3) ★

Waterbirds K=29, 같은 규칙·같은 K, 다른 건 "누구의 attention인가":
online(학습 중 student) **38.6** vs frozen(step-0 student) **61.4** → **−22.8 [−26.7, −18.9].** 되먹임이 맞다.
단서: 끌림은 epoch 25에 이미 있고 더 안 자람 → "증폭"보다 "초반 고정".

## 5. 게이트 1 — 뻔한 수정은 안 된다 (덱 gate1) ★ 핵심 표

| Waterbirds K=29, WGA | 누가 고르나 | WGA | clean | vs v0 |
|---|---|---|---|---|
| MaskedKD | student 마지막 블록 | 38.6 | 87.7 | −34 |
| rollout | student 12블록 | 62.2 | 89.6 | −10.5 [−15.5, −5.6] |
| v1 신뢰 가중치 | student + 가중 | 62.4 | 90.6 | −10.3 |
| teacher top-K | teacher | 64.4 | 89.7 | −8.3 [−11.5, −5.0] |
| ToMe | teacher 안 병합 | 51.4 | 89.7 | −21.3 |
| **v0** | **teacher 영역(상위 44) 안에서 student가 29** | **72.7** | 90.9 | — |
| Full KD | teacher 196 전부 | 67.4 | 91.2 | −5.3 [−7.1, −3.4] |
| CE | teacher 없음 | 68.4 | 89.8 | −4.3 [−8.1, −0.4] |

말할 것 세 개:
1. 등록했던 P1(v1 > teacher top-K)은 **불성립**(−2.0). 가중치는 답이 아니었다.
2. 사후 관찰: **v0가 teacher 단독·student 단독·Full KD·CE 모두보다 높다.** Full KD는 teacher의 편향도 같이 전달해 CE를 못 넘는데, v0는 teacher가 배경 토큰을 못 보게 하니 편향이 걸러진다.
3. 새 seed 4·5·6 확인: v0 − teacher top-K **+6.0 [−0.5, +12.5]**, 방향 재현, CI는 0을 살짝 포함. 6 seed 합산은 기록으로.

**정직하게:** v0는 사전 등록 밖 관찰. v0 안의 lateroll 단독은 Waterbirds에서 아직 안 쟀다(rollout 62.2만). 분해(영역 vs lateroll, 교집합) 9 run이 지금 돌고 있다.

## 6. 메커니즘 (덱 mech)

- 특징이 아니라 **readout**: 분류기 문턱만 다시 맞추면 방법 간 WGA 편차 10.9 → 1.6 (MaskedKD +32.5). Last-layer retraining과 같은 그림.
- 문턱은 **가린 teacher의 class prior**에서: 가린 teacher의 p(waterbird)가 student 치우침을 ρ 0.88로 예측. MaskedKD 토큰 0.20, v0 토큰 0.31.
- **자기 확인**: online student만 고른 토큰은 teacher를 student 자신의 예측 쪽으로 끈다 (+0.069 [+0.058, +0.080]).

## 7. 게이트 2 — 다른 편향에서도? (덱 gate2path, 오늘 13:00 완료) ★ 두 번째 핵심 표

CUB long-tail (클래스 100–199 train 20%), K=29, **tail 정확도**:

| 방법 | tail | head | 전체 | vs MaskedKD |
|---|---|---|---|---|
| CE | 38.2 | 80.9 | 59.6 | −5.8 |
| Full KD | 46.3 | 81.3 | 63.8 | +2.3 (CI 0 포함) |
| MaskedKD | 44.0 | 80.7 | 62.3 | — |
| rollout | 48.8 | 80.3 | 64.6 | **+4.8 [+1.6, +7.9]** |
| teacher top-K | 46.1 | 80.7 | 63.4 | +2.1 |
| v0 | 47.3 | 82.0 | 64.7 | +3.3 [−3.4, +10.1] |
| **v1** | **50.3** | 81.3 | 65.8 | **+6.3 [+1.7, +10.9]** |
| ToMe | **29.3** | 79.9 | 54.6 | **−14.7 [−16.9, −12.5]** |

말할 것:
1. Full − CE = **+8.1 [+4.7, +11.6]**: KD가 tail에 지식을 준다. 실험이 성립하는 환경.
2. **MaskedKD는 여기서 CE 아래로 무너지지 않는다.** Waterbirds의 고리 지문이 약하다. 지름길이 아니라 데이터 부족이라서.
3. 등록 기준(v0 − MaskedKD CI 하한 > 0)은 **불성립.** 대신 **v1이 유의하게 이긴다(+6.3).** rollout도 (+4.8).
4. **ToMe tail 붕괴 −14.7**: clean 1등이던 ToMe가 소수 클래스에서 최악. 병합이 희귀 특징을 평균 내 버림. 따로 말할 가치.

**두 데이터셋을 합친 결론:** "편향이 있으면 MaskedKD(마지막 블록 attention)는 항상 student-선택 중 꼴찌. 고치는 부품은 편향 종류에 따라 다르다: 지름길(배경)은 teacher 영역(v0), 데이터 부족(long-tail)은 신뢰 가중치(v1)·rollout."
"하나의 원리"는 아직 못 세웠다.

## 8. 약점 먼저 (덱 limits2)

- v0 우위는 사후 관찰, 확인 실험은 방향만 재현(CI 0 포함).
- Waterbirds는 2클래스 합성. long-tail에서는 처방이 달랐다.
- 이 하네스에서 Full KD WGA(67)가 CE(68)를 못 넘는다 — "KD가 WGA를 올린다"고는 못 말한다.
- ToMe는 clean에서 우리 모든 방법보다 높다(비용 0.8–1.8×). 주장은 같은 FLOPs 또는 WGA/tail에서만.
- 쌍 하나, seed 3, 감사 PASS 아직 없음(증거 묶음 오늘 수정).

## 9. 다음 (덱 gate2path 오른쪽)

- 오늘 밤: **CelebA** (표준 짝, 37 run: 위 방법 + v0 분해 세 변형 + lateroll). 지름길 편향이면 v0가 재현돼야.
- 11/5: Waterbirds 6 seed 합산, lateroll 단독, K 곡선(최소 토큰 지표), FG/BG 라벨 그림.
- 11/8 동결 → 11/16 보고서 → 12월: 두 번째 쌍, ImageNet-9, 관련 연구 → 워크숍 판단.

## 질문 대비

- "lateroll 단독은?" → 아직 안 쟀다. rollout 62.2가 하한. 분해 run이 지금 돈다.
- "ToMe가 clean에서 더 좋은데?" → 맞다. teacher 비용 0.8~1.8×이고 WGA 51, tail 29. 주장은 강건성·같은 비용에서만.
- "노벨티?" → 방법은 LeaF(NeurIPS 2025) 규칙의 비전·비용 상각판. 새로운 건 (1) 고리 증명(frozen 설계), (2) 교집합이 teacher·student 단독 모두를 이김, (3) 가린 teacher가 Full teacher보다 소수 그룹에 강하다(+5.3).
- "CE가 Full KD보다 WGA가 높은데?" → teacher도 편향 train으로 미세조정돼 편향을 전달. v0는 그걸 걸러서 CE보다 +4.3.
