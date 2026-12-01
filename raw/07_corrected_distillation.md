# 07. 보정 증류 (two-phase / prediction-powered MaskedKD) (2026-11-13 ~ 11-16)

작성: Claude. 정리 전 원자료. 출처: `Loop-Research-for-MaskedKD` 브랜치 `surgical`(커밋 6993390a, d9c65891), `corrected/README.md`, `harness/twophase.py`, `analysis/masked_teacher_dissection.py`, 대화 기록, 직접 확인한 선행연구.

## 1. 출발

- 서지컬 실패 후 사용자 요구: "답을 내지 말고 아예 다른 분야 논문을 보면서, 선택기를 바꾸는 게 아니라 MaskedKD를 해부하고 데이터 범용적으로 개선하는 방법."
- 내 진단: MaskedKD 손실 KL(T(x_S) ‖ s(x))은 최소점이 s = T(x_S)라 전체 teacher T(x)와 어긋난다. student가 teacher와 같아져도 벌을 받는다. 선택기를 아무리 좋게 해도 이 치우침은 줄 뿐 0이 안 된다.
- 오차 분해(제안): (I) 정보 손실 T(x) − E[T|x_S], (II) 분포 밖 입력 편향 E[T|x_S] − T(x_S), (III) student가 고르는 데서 오는 자기 참조.
- 다른 분야에서 가져온 보정 원리 (병렬 문헌 에이전트 3개로 조사):
  1. 이중 표본(Neyman 1938), multifidelity Monte Carlo(Peherstorfer–Willcox–Gunzburger 2016), PPI/PPI++, doubly robust: 싼 답을 모든 이미지에, 전체 teacher를 무작위 일부에, 차이를 1/π로 더함 → 전체 KD 기울기의 비편향 추정.
  2. forward loss correction / noisy channel(Patrini 2017): C(T(x)) ≈ T(x_S)인 채널을 맞추고 KL(T(x_S) ‖ C(s(x)))로 학습.
  3. 제거 기반 설명 이론(ROAR, ViT-Shapley surrogate).
  4. function matching(Beyer 2022): 같은 입력 일관성.
  5. 예측 치안의 runaway feedback loop(Ensign 2018): 자기 참조.

## 2. 첫 번째 수정: "라벨은 공짜 보조 신호"

- 통계 에이전트 결과: 라벨이 이미 teacher 출력의 큰 부분을 설명하므로, 가린 teacher는 라벨이 못 설명하는 나머지의 4w/(1+w)² 이상을 설명해야 본전 (w = 상대 비용). K=12 → 21%, K=29 → 45%, K=98 → 89%.
- 루프 측정: K=29에서 이미지의 61%가 "가린 teacher가 라벨보다 나쁜 목표". → 많이 가리면 문턱을 못 넘을 가능성 → 연구 질문이 "토큰을 줄일까, 이미지를 줄일까"로 바뀜.
- 예전 rand_dyn(14% 이미지에만 전체 teacher)이 KD 이득의 1/3만 회복한 것은 1/π 가중치가 없어서 사실상 CE + 0.14·KD를 푼 것이라는 재해석.
- 경고(선행): 비편향 보정이 실제로 불안정했다는 보고(Doubly Robust Self-Training은 강도를 t/T로 올려야 했음), forward 보정이 backward보다 안정적(Patrini).

## 3. 구현 (하네스 안, 커밋 6993390a / d9c65891)

- `harness/twophase.py`: 메서드 `twophase`, 설정은 sel_args. 싼 답 cv ∈ {student, label, masked, recal, fit, channel}. 목표 q = h + ρ·(B/m)·ξ·(T(x) − h), 손실 logsumexp(u) − ⟨q,u⟩. recal/channel은 온도 + 클래스 bias를 온라인 Adam으로 맞춤. fit은 (student, label, recal masked)의 음이 아닌 최소제곱 혼합(EMA 0.99 Gram). 예산: mask_keep + full_n·196/B ≤ keep.
- 테스트: 모든 추출에 대해 평균 기울기 = 전체 KD 기울기(비편향) 검증, MaskedKD·Full KD로 정확히 환원 검증, 66개 테스트 통과(가짜 데이터).
- 선형 장난감 모델 확인: Full KD 0.0568, MaskedKD식 0.5129, 이미지만 m=20 0.0574, 이미지+fit 0.0571, 조각+이미지 fit 0.0579 (teacher와의 KL, 낮을수록 좋음). 장난감에서는 비편향 쪽이 전부 Full KD 수준이고 "이미지만"과 차이 없음.
- `analysis/masked_teacher_dissection.py` (학습 없음): 크기, 체계적 부분(온도+bias로 제거되는 몫), 기울기 치우침² 대 잡음, ρ², 라벨 넘어 설명하는 몫, 등비용 설계 비교.
- `corrected/` (arms, autorun, table, README): MaskedKD K=29/49와 같은 teacher GFLOPs로 맞춘 11팔. 판정 R1~R4 사전 고정(R1 치우침: 비편향 > MaskedKD, R2 토큰 vs 이미지: 예측 대 결과, R3 가중치: images > rand_dyn, R4 바닥: 비편향 ≥ CE).
- 측정한 teacher 비용: K=12 2.44, 25 4.648, 29 5.327, 45 8.045, 49 8.725, 98 17.048, 196 33.695 GFLOPs (DeiT-B, 이미지 2장 기준 1장당). 가린 패스도 패치 임베딩은 전체 이미지에 대해 돈다.

**서버 실행: 기록 없음.** 이 하네스 그리드(`corrected.autorun`)를 서버에서 실제로 돌렸다는 기록을 찾지 못함. 다음 단계(08)에서 하네스 밖 Colab/독립 스크립트로 옮겨 감.

## 4. 노벨티 검토 (직접 검색·읽음, 11-14 ~ 11-15)

이미 있는 것:
- 배치 일부에만 teacher: Dynamic KD(Li et al., EMNLP 2021, 2109.11295) — 학생 불확실성 상위 r, 가중치 보정 없음, 무작위도 비슷.
- 데이터를 줄여 KD 비용 절감: POSTECH 2609.34489 (2026-09, 정적 부분집합, 토큰 비교 없음).
- 같은 손실 꼴: Doubly Robust Self-Training(NeurIPS 2023, 2306.00265) — 결론에서 "model distillation 적용"을 향후 과제로 언급, 그대로 SGD하면 불안정해서 α_t = t/T 램프 사용.
- 비편향 KD 추정: Sparse Logit Sampling(ACL 2025, 2503.16870, 클래스 축), Rethinking Selective KD(2602.01395, 위치·클래스·샘플 축; 중요도 보정 비편향 위치 샘플러가 top-k보다 **나빴음**).
- PP-SSL(NeurIPS 2025, 2510.22586): PPI 기울기로 teacher-student 학습 + 온라인 λ.
- PPI-SVRG(2601.21470), AM-PPI(2605.08429: 비용 다른 예측기 라우팅 + 잔차 비례 라벨링, 추론 전용), Multiple-PPI(ICLR 2026, 2603.27414).
- MGE(TMLR 2026, 2501.12739): 해상도별 다단계 기울기.
- Robust Active Distillation(ICLR 2023, 2210.01213): teacher 질의 importance sampling.
- TinyDrop(2509.03379): 작은 모델 확신도로 큰 ViT 토큰 드롭 비율 결정, 추론 전용.
- 순위/확신 분리: O³PD(2611.02112, 순위만 증류), POSTECH 2609.34489(순위·크기 교체 실험).
- "중요도 ≠ 지워도 되는 정도": Conditional Removability(2609.26484).
- Masters(CVPR 2026, 2512.22238): teacher 가중치를 가렸다 복원(입력 아님).
- 사용자 계획에 있던 "ResOPD"는 찾지 못함(REOPD 2608.11698은 있음).

못 찾은 것(없다는 증명 아님): 입력을 가린 teacher를 전체 패스와 짝지어 보정하는 KD, 그 전체 패스를 student 쪽 손상 예측으로 배치하는 것, 같은 teacher 비용에서 토큰 vs 이미지 맞비교.

평가: 부품은 전부 빌린 것. 노벨티는 "적용 지점(입력 가린 teacher)"과 "student가 배치"에만 있고, 실험으로 효과가 나와야 성립. 국내 학회 수준.

## 5. 사용자가 가져온 계획 (11-15, 다른 채팅): "Active Prediction-Powered MaskedKD"

- 가린 teacher → q_mask, π_i ∝ √score(학생 삭제 반응 KL, 지운 패치 attention 질량), 하한 pmin, B~Bernoulli(π)로 전체 teacher, q̃ = q_mask + (B/π)(q* − q_mask), q* = "방향만"(전체 teacher 순위 + 가린 teacher 엔트로피, 온도 이분탐색). ImageNet-100, DeiT-S 사전학습 teacher(100개 logit), DeiT-Ti scratch, 30 epoch.
- 내가 지적한 구멍: (1) 같은 비용 "이미지만" 대조군 없음, (2) "방향만"은 온도 효과와 혼재되고 비편향 대상이 전체 teacher가 아님, (3) 학생 추가 forward 비용(teacher 예산의 ~20%) 미계산, (4) drop_attn에 CLS 자기 attention 포함 버그, (5) A100 8장 가정 vs A5000 1장, (6) "소수 샘플에서만 뒤집힌다" 가정이 루프 측정(61%)과 충돌.
- 귀납적 편향 B1~B7로 재정리(B1 치우침, B2 소수에 몰림, B3 student가 예측 가능, B4 공통 밀림, B5 student가 최선의 싼 답, B6 초반 약한 지도, B7 가린 답이 충분한 정보). 결론 규칙 사전 고정.

## 6. 결과 → 08로

이 방향의 실제 판정은 Colab/서버 독립 스크립트(`quick/`)에서 났다. 요약: B1만 강하게 성립, B4·B7은 실패, 보정은 학습에서 MaskedKD보다 나빴다 (08 참조).

## 7. 실패 이유 (기록 기준)

- 목표를 전체 teacher 쪽으로 당기는 것 자체가 이 설정에서 해로웠다: 가린 teacher가 전체 teacher보다 좋은 선생이었다(08의 Imagewoof: mkd25 65.12 > full 62.49). "MaskedKD의 치우침을 고친다"는 전제가 정확도 관점에서 틀렸다. 치우침은 있었지만 해가 아니라 이득(정규화)이었다.
- 하네스 설정(사전학습 student, 작은 데이터)에서는 KD 이득 자체가 작아 판정 불가였고, 그래서 하네스 그리드를 버리고 scratch student 설정으로 옮김 → 하네스용 코드(twophase, corrected/)는 실행되지 않은 채 남음.
- 장난감 모델은 "teacher를 정확히 따라가는 게 좋다"는 가정 위에서만 작동 → 실제 학습의 정규화 효과를 못 잡음.
