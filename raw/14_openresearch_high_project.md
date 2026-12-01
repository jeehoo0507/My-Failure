# 14. OpenResearch 프로젝트 "high": 가린 teacher(CIFAR-100 10%) → 연속 학습 → model merging → 경쟁 class 근거 마스킹 (2026-11-29 ~ 12-01)

작성: Claude (Opus 5.5). 정리 전 원자료. 출처: 이 프로젝트의 실험 노드 76개(노드 설명과 run 로그), 하위 에이전트 보고서(`.scout/` 작업 폴더, git 밖), Claude 메모리(`kd-project-status`, `feedback-new-setting-over-standard-kd`, `lab-direction-interpretable-token-kd`). 숫자 옆 괄호는 (실험 id 앞 8자리 / run id 앞 8자리).

> **13번과의 관계:** 13번은 다른 OpenResearch 프로젝트("upgrade MaskedKD")의 같은 시기 기록이다. 이 파일은 별도 프로젝트 "high"(id 60583893)의 기록이다. 하네스, 데이터 분할, 숫자가 서로 다르니 섞지 말 것.
>
> **시각:** 날짜만 KST로 적었다. 대화 로그는 UTC다. 시각이 필요한 곳은 "(추정)"으로 표시했다.
>
> **이 구간의 성격:** 3일 동안 실험 약 75개를 돌렸고, 분야가 다섯 번 바뀌었다(가린 teacher KD → 클래스 증분 학습 iCaRL → DER++ → evidence-conditioned distillation → model merging → 랩 방향 복귀). 사전 등록한 판정 규칙을 통과한 "방법"은 0개다. 확실히 남은 양성/음성 결과는 각 절 끝에 적었다.

---

## 0. 공통 설정 (가린 teacher 실험, 1~3절)

- 데이터: CIFAR-100 학습 세트의 class 균형 10% 부분집합(5,000장, seed마다 다른 부분집합). 평가는 test 10,000장. 이 설정은 Claude가 만든 것이다. 11-30 사수 피드백에서 "기존 논문 설정을 그대로 쓰라"는 지적을 받았다(3절).
- teacher: timm `vit_base_patch16_224.augreg_in21k_ft_in1k`를 CIFAR-100 전체 학습 세트로 5 epoch 미세조정. label smoothing 0.1 버전(test 93.04)과 0 버전(test 92.89) 두 가지가 있다.
- 학생: `vit_tiny_patch16_224` scratch, 150 epoch, batch 128, AdamW lr 1e-3, wd 0.05, warmup 10%, drop path 0.1, T=4, α=0.5 (loss = 0.5 CE + 0.5 KD), 15 epoch마다 평가.
- 증강: light = pad 4 crop + flip, 224로 bicubic resize. strong = RRC(0.25~1) + flip + mixup/cutmix(teacher도 같은 섞인 이미지를 봄).
- 마스킹: 입력층에서 patch token을 drop(MaskedKD 방식, 위치 임베딩 유지, CLS 유지). student-guided = 학생 마지막 블록 CLS attention 상위 k개. random = 균일.
- seed 0/1/2, 같은 seed는 같은 부분집합이라 seed별로 짝지어 비교 가능.

---

## 1. 가린 teacher: label smoothing teacher (11-29 ~ 11-30)

### 1.1 light 증강 (label smoothing 0.1 teacher)

| 실험 | 학생 정확도 (seed 0/1/2) | 평균 ± std | teacher 정확도(자기 입력, 학습 이미지) | 출처 |
|---|---|---|---|---|
| CE만 (KD 없음) | 19.43 / 20.66 / 18.99 | 19.69 ± 0.87 | – | 01b0aedb / c751e533 |
| ViT-B 전체 입력 (기준) | 21.49 / 21.10 / 19.85 | 20.81 ± 0.86 | 99.3% (label 확률 0.886, entropy 0.81) | ef0a8dae / 8e956b52 |
| ViT-S 전체 입력 (teacher test 91.85) | 21.70 / 21.69 / 19.68 | 21.02 ± 1.16 | 98.2% | a8e73e64 / d48b3d28 |
| student-guided 50% | 22.74 / 22.16 / 20.49 | 21.80 ± 1.17 | 83.7% | cf8f8d59 / b1044101 |
| student-guided 25% | 22.42 / 23.00 / 21.84 | 22.42 ± 0.58 | 51.9% | 61b8fc31 / 9904eeab |
| random 50% | 21.81 / 22.28 / 20.34 | 21.48 ± 1.01 | 92.9% | 135db37f / cd17e913 |
| random 25% | 22.71 / 23.37 / 21.90 | **22.66 ± 0.74** (+1.85, 사전 기준 1.7 통과) | 53.7% | 202514a4 / 5bb7e59a |
| random 12.5% | 21.15 / 22.19 / 20.99 | 21.44 ± 0.65 | 17.0% | a84881d2 / 4c629e44 |
| random 25%, 이미지마다 고정 마스크 | 22.50 / 23.26 / 21.45 | 22.40 ± 0.91 (+1.59) | 53.5% | 05603b66 / bfd9ef3c |
| 전체 입력, entropy를 50%에 맞춤 (logits/1.1027) | 21.37 / 21.25 / 19.76 | 20.79 ± 0.90 (−0.02) | – | 906b9c3c / 9770c174 |
| 전체 입력, entropy를 25%에 맞춤 (logits/1.2462, 1.94 nats) | 21.64 / 21.22 / 20.18 | 21.01 ± 0.75 (+0.20) | – | 0dd2c09e / 9c98ebbe |
| 학생 데이터를 안 본 teacher (36,525장으로 미세조정, test 92.79) | 21.91 / 22.70 / 20.49 | 21.70 ± 1.12 (+0.89) | 91.8% | 82dea570 / c609d1e2 |
| Gaussian noise (σ 0.56, teacher 54%에 맞춤) | 21.75 / 22.42 / 20.78 | 21.65 ± 0.82 (+0.84, random 25%보다 −1.01) | 48.2% (학습 중) | 2db2dc3c / ffa82882 |
| 섞인 teacher 출력 46% (entropy 1.94) | 20.23 / 20.22 (seed 2 중단) | – (−1.26 / −0.88) | 54.4% | 1a82f42b / 50a373a4 |

당시 결론:
- 마스킹하면 teacher는 덜 정확해지는데 학생은 오른다. 최대 이득은 25%(teacher 약 54% 정확) 근처다.
- 학생 attention으로 고르기 = random으로 고르기. teacher를 비슷하게 틀리게 만들면 이득도 같았다.
- softening(entropy만 맞추기)은 이득을 재현하지 못했다.
- 섞인 출력(이미지와 무관한 오류)은 해롭다. 그래서 일반적인 label noise 정규화는 아니다.
- 고정 마스크로도 이득 대부분이 남는다. epoch마다 답이 바뀌는 효과가 아니다.
- noise는 같은 teacher 정확도에서 마스킹 이득의 절반 이하였다. label smoothing teacher 기준이다. 아래 1.3의 probe에서는 출력 수준 차이가 보이지 않았다.

### 1.2 strong 증강 (label smoothing 0.1 teacher)

| 실험 | 학생 (seed 0/1/2) | 평균 | teacher 정확도 | 출처 |
|---|---|---|---|---|
| strong, KD 없음 | 24.62 / 25.52 / 25.05 | 25.06 ± 0.45 | – | 0b79c0db / 77c88011 |
| strong, ViT-B 전체 | 27.96 / 28.75 / 26.73 | 27.81 ± 1.02 | 68.8% | 89b700b7 / 99321063 |
| strong, ViT-S 전체 | 28.38 / 29.33 / 27.65 | 28.45 ± 0.84 | 65.3% | 33ee0c0e / 939d7d4c |
| strong, keep 75% | 28.70 / 28.46 / 27.84 | 28.33 ± 0.44 (+0.52) | 62.3% | d6659a8d / 8f06eb7f |
| strong, keep 50% | 29.05 / 29.19 / 27.30 | 28.51 ± 1.05 (+0.70) | 48.7% | e9749ac9 / e8ea8ba5 |
| strong, keep 25% | 27.94 / 28.54 / 26.83 | 27.77 ± 0.87 (−0.04) | 23.6% | ec47ffde / 0dcdbe36 |
| strong, keep 25→100% 선형 | 28.44 / 28.77 / 26.53 | 27.91 ± 1.21 (+0.10) | – | a1ced2c2 / 5d7c5f5a |
| strong, keep 100→25% 선형 | 27.99 / 28.78 / 26.83 | 27.87 ± 0.98 (+0.05) | – | f9883b65 / 98f7285e |
| strong, 30% 데이터, 전체 | 46.26 / 46.92 / 46.31 | 46.50 ± 0.37 | 68.7% | d6cb285a / 2db128d3 |
| strong, 30% 데이터, keep 50% | 46.98 / 47.36 / 47.45 | 47.26 ± 0.25 (+0.77) | 52.0% | 29ef17c4 / 3f08aef9 |

- strong 증강에서 KD 이득은 +2.75로 light(+1.12)보다 크다. 마스킹 이득은 +0.5~0.8로 줄었다. 마스킹 스케줄은 효과가 없었다.

### 1.3 학습 없는 probe: 가린 in-sample teacher가 held-out teacher처럼 답하나

5,000장(teacher가 미세조정 때 본 이미지) 대 test 5,000장. 판정 규칙은 사전 등록했다.

| teacher 쌍 | 막(full) membership AUC | 25% 마스킹 AUC | held-out teacher와의 KL (full → 75% → 50% → 25%) | 같은 teacher 정확도에서 mask/crop/noise/blur |
|---|---|---|---|---|
| label smoothing (56bce377 / c38b8d16) | 0.593 (전제 0.60 미달) | 0.529 | 0.251 → 0.238 → 0.317 → 1.580 | 약 94%: 0.317 / 0.317 / 0.319 / 0.300 |
| no LS (92cc2d40 / 41c41a62, held-out teacher test 91.92) | 0.577 | 0.523 | 0.516 → 0.479 → 0.546 → 2.425 | 약 94%: 0.546 / 0.560 / 0.502 / 0.531 |

- "부분 view가 in-sample teacher를 held-out teacher처럼 만든다"는 가설은 기각됐다. KL은 최대 5~7% 줄었다가 다시 오른다.
- 출력 수준에서는 마스킹 방식(mask/crop/noise/blur)끼리 구별되지 않았다.

---

## 2. 가린 teacher: label smoothing 없는 teacher (11-30)

label smoothing이 teacher 출력의 class 유사도 정보를 지웠을 수 있어서 teacher를 다시 미세조정했다(LS 0, test 92.89). 이후 실험의 기준이다.

| 실험 | 학생 (seed 0/1/2) | 평균 ± std | teacher 정확도 / entropy | 출처 |
|---|---|---|---|---|
| no LS, 전체 입력 | 23.46 / 24.41 / 21.93 | 23.27 ± 1.25 (LS 기준선보다 +2.45) | 99.5% / 0.036 nats | 36d384f9 / 2dad58b6 |
| no LS, random 50% | 24.48 / 26.33 / 24.15 | 24.99 ± 1.18 (+1.72) | 92.1% / 0.19 | ddb93003 / 325fcfd6 |
| no LS, random 25% | 25.43 / 25.74 / 24.86 | **25.34 ± 0.45 (+2.08)** | 51.0% / 0.92 | 5fb07c59 / 06a5821d |
| no LS, random 12.5% | 21.99 / 23.10 / 22.61 | 22.57 ± 0.56 (−0.70) | 16.2% / 1.56 | 5197bfc3 / 9a9e1fb9 |
| no LS, 전체 입력을 0.92 nats로 softening (logits/2.2616) | 23.13 / 23.95 (seed 2 중단) | – (−0.33 / −0.46) | – | 719a7dc2 / 2b15b0e4 |
| no LS, Gaussian noise (σ 0.5557) | 24.06 / 25.21 (seed 2 중단) | – (+0.60 / +0.80, random 25%보다 −1.37 / −0.53) | 50.6~50.9% | 820945bd / 288b2ce0 |
| no LS, strong, 전체 | 32.38 / 30.98 (중단) | – | 68.5% | 34edb39d / 9e0881ce |
| no LS, strong, random 50% | 32.68 / 33.55 / 32.94 | 33.06 ± 0.45 | 55.4% | 7b25d1d0 / 6ac18893 |
| no LS, random crop (77.5% 제거) | seed 0 epoch 45에서 중단 (23.62) | 결과 없음 | 51.1% (보정 시) | 5897454b / e29d0f6f |
| no LS, blur (std 9.73px) | seed 0 epoch 45에서 중단 (23.85) | 결과 없음 | 50.8% | c97282e9 / 47485d23 |
| no LS, patch를 지우되 token은 유지 (64/196 보임) | seed 0 epoch 15에서 중단 | 결과 없음 | 51.2% | d01c4dd2 / d5547b4a |

- label smoothing을 없애도 마스킹 이득은 남는다(+2.08). no LS teacher에서는 50%(teacher 92% 정확)에서 이미 이득 대부분이 나왔다.
- "중단"은 11-30 사용자가 모든 서버 run을 멈추라고 해서 생긴 것이다(3절).

---

## 3. 사수 피드백과 방향 전환 (11-30)

사용자가 전달한 외부 피드백(메모리 `feedback-new-setting-over-standard-kd`):
1. 정규화 효과로 귀결되면 기여로 주장하기 어렵다.
2. 표준 MaskedKD 설정은 소진됐다. 안 해 본 설정(OOD 반응, 연속 학습)으로 가라.
3. 실험 설정은 기존 논문 것을 그대로 가져와라.

이후 Claude는 "남이 만든 벤치마크 + 그 논문 설정 그대로" 원칙으로 연속 학습으로 옮겼다. 그 뒤 연속 학습이 실패해서 model merging으로 다시 옮겼다.

---

## 4. 클래스 증분 학습: PyCIL iCaRL (11-30 ~ 12-01)

설정: PyCIL 공개 코드 기본값. iCaRL, ResNet-32 scratch, CIFAR-100 10 step × 10 class, exemplar 2,000장, seed 1993, seed 1개. 아이디어는 이렇다. 이전 step 모델(증류 teacher)이 자기 exemplar를 외워서 exemplar 위 soft target이 망가졌을 것이다. 그러면 "안 본 이미지처럼 답하게" 고치면 된다.

### 4.1 기준선과 전제 확인

| 실험 | nearest-mean 평균 / 마지막 | linear head 평균 / 마지막 | 출처 |
|---|---|---|---|
| iCaRL | 65.50 / 49.34 (survey 2302.03648: 64.42 / 49.52, 재현됨) | 60.65 / 42.13 | 5009488e / a3465193 |
| Replay만 (증류 없음) | 62.44 / 45.09 | 58.64 / 39.84 | fb8724bd / 0ed25590 |

- 전제는 맞았다. step별 membership AUC가 0.564 → 0.888로 올랐다(0.70 기준은 step 3부터 충족). exemplar 정확도는 99.9~100%, exemplar 위 entropy는 test의 0.38배였다.

### 4.2 exemplar target 고치기: 전부 실패 (seed 1개)

| 실험 | 결과 (linear / nearest-mean, 부모 대비) | 출처 |
|---|---|---|
| teacher가 exemplar 절반 crop을 봄 | step 6에서 −5.2 / −4.0, 매 step 격차 증가. teacher가 crop의 45.6%(step 2) → 28.7%(step 6)만 맞힘 | ce8abf58 / c3678ff7 |
| teacher가 1/4 crop | step 2, 3에서 −3.00, −2.77. crop 정답률 18.6% | a618c884 / 7045dd09 |
| 모든 입력에 절반 crop | step 3에서 −6.67 | f5544045 / b791d39d |
| 학생이 crop을 봄 (대조) | step 2 59.40 (부모 79.10, −20점) | 7edbaa11 / feb64b5e |
| full 답 유지 + 정답 logit만 절반 crop 확신도로 낮춤 | step 2~4 부모보다 낮음, 온도 대조군보다도 낫지 않음 | 370f6122 / 8b568c94 |
| 온도로 평평하게 (대조) | 78.25 / 77.35, 73.47 / 73.30 (step 2, 3) | 3388b0f7 / ec3912f6 |
| full 답 + 20% crop 확신도, 정답은 1등 유지 (10 step 완주) | 평균 −0.65 / −1.85, 마지막 −1.25 / −2.53 | a2048866 / be13d5da |
| 20% 제거 crop 답 그대로 | step 4에서 격차 증가. crop 정답률 84.9%(test 79.1%와 비슷한데도 실패) | c9b8621c / ba8f3cb8 |
| 절반 crop 확신도 + 정답 1등 유지 | step 3에서 72.07 / 72.13, floor가 도움 안 됨 | 73afd172 / 8a6b75be |
| exemplar target을 정답만 (하한 기준) | step 5: 57.24 / 64.32 (부모 59.52 / 65.86, −2.28 / −1.54), step 8: 44.86 / 52.85 (부모 46.85 / 54.30, −1.99 / −1.45). run 로그에서 확인 | 60e1ac39 / 69c8a951 |
| 같이 학습한 held-out 모델로 exemplar target 교체 (상한) | step 2/3/4 linear 78.80 / 74.07 / 66.75 (부모 대비 −0.30 / +1.57 / +1.50), nearest-mean 78.75 / 74.23 / 69.58 (−0.25 / −0.54 / −0.22) | 633a452b / 57fe18d8 |
| 모든 입력을 held-out 모델로 (상한) | step 2/3/4 linear 79.50 / 74.57 / 66.88 (+0.40 / +2.07 / +1.63), nearest-mean 79.70 / 76.10 / 69.68 (+0.70 / +1.33 / −0.12) | e269345d / 119b53bf |

- 결론(Claude의 추론): 외워진 답은 대부분 정답이다. 이전 모델이 "안 외웠을 때" 내는 답은 후반 step에서 대부분 틀린다(test 정확도 42~50%). 그래서 "안 본 이미지처럼 답하게"는 오히려 나쁜 target이다. 상한 실험에서도 개선 여지가 거의 없었다.
- 20% 온도 대조군(0ce28e1d / d248fadd) linear head: step 6~9에서 55.20 / 51.07 / 45.89 / 42.82 (부모 54.57 / 52.17 / 46.85 / 43.62). 짝인 a2048866과 약 1점 이내.
- **기록 누락:** 8512f18a(crop 비율 + full 확신도 대조, run 939803ff)는 로그에 step 결과가 없다. 상한 두 실험은 step 4까지만 확인했다.

---

## 5. DER++ view 정렬 (12-01 새벽)

설정: Mammoth 공개 코드, seq-CIFAR-100, ResNet-18, 10 task, task당 50 epoch, batch 32, SGD lr 0.03(35, 45에서 감쇠), α 0.3, β 0.5, seed 1993, seed 1개. 아이디어는 이렇다. DER++는 저장한 logit을 새로 augment한 view에서 맞춘다. 그 view 불일치가 손해일 것이다. 저장할 때의 crop/flip을 같이 저장해서 같은 view에서 맞추자. 사전 기준은 정렬이 +1.0 이상, 그리고 buffer 200에서 격차가 더 클 것이었다.

| buffer | fresh view (우리 증강 코드) | view 정렬 | 차이 | 출처 |
|---|---|---|---|---|
| 200 | 26.82 | 19.79 | **−7.03** | d5b7eef3 / ced0a2aa, 3d2a1941 / ceea243b |
| 500 | 37.41 (Mammoth DER++ 37.39, X-DER 논문 38.25) | 31.71 | **−5.70** | 8179246f / 0f67e76e, 6f328998 / 479cb7b7 |
| 2000 | 52.54 | 51.41 | −1.13 | c1e47d76 / b54aeb42, 2e01ddf4 / 91a58074 |

- 예측과 반대로 나왔다. 정렬하면 logit replay 쪽 augmentation이 사라진다. 그래서 fresh view 불일치가 오히려 도움이 된다(DER 논문의 consistency regularization 해석과 일치, Claude의 추론).

---

## 6. Evidence-conditioned distillation (ECD, 12-01 새벽)

no LS teacher, 10% CIFAR, 0절 설정, seed 3개. 학생 head는 full-view teacher에서 증류한다. 추가 head 3개는 50% / 25% / 12.5% view teacher에서 증류한다. 평가는 학생 head로만 한다. 사전 기준은 S+가 random 25%(25.34)보다 +1.0, 같은 target 대조군보다 +0.7, routing 상호작용이 seed 3개 모두 양수일 것이었다.

| 조건 | seed 0/1/2 | 평균 | 출처 |
|---|---|---|---|
| S+ (ECD: 50/25/12.5% head 분리) | 25.15 / 26.57 / 24.44 | 25.39 | 9a553ba6 / 21e694c4 |
| head 3개 모두 같은 25% view (대조) | 24.63 / 27.16 / 25.88 | 25.89 | d73af70a / 38482c6e |
| 추가 head 1개, 25% | 24.87 / 25.44 / 23.80 | 24.70 | e9126b6b / 9708650f |
| T+ (full+50+25+12.5를 한 head로) | 24.52 / 25.93 / 25.10 | 25.18 | 6e5df925 / ad790137 |
| T− (12.5 대신 두 번째 25%) | 25.74 / 26.45 / 24.98 | 25.72 | 01f6802e / ffbee80c |
| S− (분리, 12.5 대신 두 번째 25%) | 25.42 / 26.39 / 24.60 | 25.47 | 36ae6abb / 0334d0e1 |

- 실패했다. 다중 target 변형은 전부 25.2~25.9로, 가장 좋은 단일 25% 마스크(25.34)와 같았다. routing 상호작용은 +0.95 / +0.70 / −0.28로 seed마다 일관되지 않았다.
- 구조는 Hydra(2001.04694)와 같다는 지적도 받았다.

---

## 7. 실행 전에 선행 연구로 폐기한 아이디어 (11-30 ~ 12-01, 하위 에이전트 반박)

| 아이디어 | 폐기 사유 (겹치는 연구) |
|---|---|
| 학생 기준 target 선택 (teacher view 답을 학생 오차 영향으로 점수 매겨 섞기) | 2611.08959 "Accuracy Is Not Value", Label Solve 2011.00050, LGTM 2305.09651, GRACE 2511.02833 |
| nested-view / 정보 순서 규칙 (teacher는 학생 view의 부분 view를 봐야 한다) | DINO global-to-local, 1511.03643, 1507.00448, FixMatch, Beyer et al. 2106.05237, FKD 2112.01528 |
| teacher 사전학습 통계 하나로 KD 이득 예측 | 2605.15689, 2301.12245, 2311.14337 |
| "logit KD는 head만 바꾼다" | WA 1911.07053, BiC 1905.13260, 2203.13381, 2610.07077 |
| crossed-view distillation | DE-MKD (MDPI 2024) Eq. 3-4, DKD Eq. 6 |
| Fisher-sparse replay | 2610.07077, DPR 2611.20619 |
| 섭동 반응의 이미지 간 전이 | BAKE 2104.13298 |
| "confidence는 무관하다" | 수학적으로 틀림 (binary KD도 도움, DKD target 항도 도움) |
| teacher 입력 섭동이 증류를 돕는다 (일반론) | 2611.11598 |
| 잡음 label에서 외워진 모델의 경쟁 logit으로 진짜 class 복원 | WEAKEN: Li et al. 2611.22449가 같은 질문(19개 설정에서 잘못된 label의 39~93% 복원, 중앙값 73%). CIFAR-100 50% 잡음에서 ProMix가 이미 80.06 |

- Claude 실수 기록: 이미 존재하는 수식의 방법을 제안한 적이 있다(2611.08959). 쉬운 사후 예측 표를 만든 적도 있다(shuffle을 잘못된 기준선과 비교).

---

## 8. Model merging: SAMerging (12-01 오전 ~ 낮)

동기: "teacher 여러 개 → 학생 하나"를 소량 데이터로 하는 증류 문제. 그리고 경쟁 class 마진 아이디어(병합 모델이 틀리고 전문가가 맞는 이미지에서 두 class 쌍만 KL)였다. 사전 반박 결과는 WEAKEN이었다. RaTW 2611.33315가 같은 선택기를 쓰고, 16장 → 1,600장으로 늘려도 3.3 / 6.5점만 회복된다.

설정: SAMerging 공개 코드(FusionBench 포함, 커밋 a194e8ed, MIT) 그대로. CLIP ViT-B/32, TA-8(SUN397, Cars, RESISC45, EuroSAT, SVHN, GTSRB, MNIST, DTD), layer-wise 계수, SAM(ρ 0.07), Adam lr 1e-3, KL T=2, batch 16. 보정 이미지는 각 test 세트에서 label 없이 뽑는다.

| 실험 | 평균 | 과제별 (SUN / Cars / RESISC / EuroSAT / SVHN / GTSRB / MNIST / DTD) | 출처 |
|---|---|---|---|
| 공개 설정 (시작값 0, 과제당 1,600장, 10 epoch, seed 42) | **81.81** | 67.20 / 69.90 / 85.08 / 91.81 / 85.41 / 91.12 / 97.29 / 66.65 | 99730525 / 91d909e5 |
| 시작값 0.3 | **83.52** | 68.85 / 71.82 / 86.95 / 93.00 / 86.05 / 92.98 / 97.87 / 70.64 | 69131649 / dadb0f41 |
| 과제당 16장, 1,000 update, 시작값 0, draw 1 (seed 1) | 79.76 | 67.88 / 68.25 / 76.29 / 90.19 / 85.89 / 86.52 / 97.39 / 65.64 | 11dfd500 / 38e687f5 (draw 2 중 취소) |

- **논문 수치와 불일치:** SAMerging 논문(2512.21288) 본문 Table 1은 87.1, Table 5(ablation)는 85.2, 부록 Table 8(ρ sweep)은 81.77~81.82(CE 0.648)다. 우리 공개 설정 결과 81.81(평가 CE 0.648)은 부록 Table 8과 정확히 일치한다. 시작값 0.3으로 +1.71이 되지만 본문 87.1과는 여전히 3.6점 차이다.
- 16장 → 1,600장의 데이터 확장 이득은 이 설정에서 약 2점뿐이었다.
- oracle 선택기(전문가는 맞히고 초기 병합 모델은 틀림)는 16장 기준 draw 1에서 56/128장, draw 2에서 53/128장이었다. 1,600장 시작값 0.3에서는 과제별 53~569장이었다.
- 결정 실험 네 갈래(feda834e 가중치 KL, 8d6fdfb7 경쟁 class 쌍 KL, fe496808 대체 경쟁 class, b9c7b6e3 정답만)는 코드만 만들고 실행하지 않았다. 랩 방향으로 돌아가면서 보류했다.
- 막힌 점: 서버에 직접 환경을 설치하는 명령이 권한 정책에 걸려서, 이후 모든 설치를 run 안에서 하도록 바꿨다.

---

## 9. 랩 방향 복귀: 해석가능성 기반 teacher token 선택 (12-01 낮)

사용자가 랩의 원래 방향(9/25~)을 다시 공유했다. "경량화를 경량화하자": MaskedKD에서 해석가능성 기법으로 teacher 입력 token을 더 잘 줄이는 것(Efficiency), 그리고 고른 token이 학생에게 배울 만한지(Teachability).

### 9.1 문헌 조사 (하위 에이전트 5개 + 반박 2개)

- MaskedKD 본문(2302.10494): Fig. 3(DeiT-B → DeiT-S, 50%)에서 teacher attention과 DINO attention이 vanilla KD보다 낮았다. 학생 attention만 vanilla 이상이었다. Table 6c(DeiT-S → DeiT-Ti, 50%)는 학생 top-k 75.1 / random 74.6 / bottom-k 71.7이다. 저자 설명은 초반에는 가린 teacher가 따라 하기 쉽고(curriculum), 후반에는 view 다양성이라는 것이다. 낮은 keep 비율에서는 규칙을 비교하지 않았다.
- 다른 분야에서도 teacher만 보고 고르는 신호가 진다: SE-KD 2602.01395(teacher entropy 63.2 < random 64.2 < 학생 entropy 64.8), DISPatch 2509.15922, crosscoder 분석 2609.35210(teacher에만 있는 feature는 전달 안 됨).
- 해석가능성 문헌의 경고: ROAD 2202.00449(마스크 모양만으로 CIFAR-10 label 약 80%), ViT-CX 2211.03064(insertion과 deletion에서 순위가 뒤집힘), registers 2309.16588.
- 이미 있는 것: 설명 맵 매칭 손실(AT, CAT-KD 2304.12777, e2KD 2402.03119), LLM token 단위 teachability 선택(TA-OPD 2605.26844, MetaOPD 2610.11989).
- 연결 직관(Claude): token 선택은 (a) 난이도(teacher가 얼마나 덜 정확해지나)와 (b) 남는 지식(경쟁 class 순위)을 동시에 바꾼다. 정답 근거를 설명하는 기법은 결정은 지키고 (b)를 지운다.
- 반박 결과 WEAKENED(정확히 같은 연구 없음). 가까운 연구는 Boundary supporting samples 1805.05532, CAT-KD, NTCE-KD(Sensors 2024, non-target 확률을 "더 많이 바꾸는" augmentation 선택), e2KD(캐시한 설명 맵), LeaF 2506.07851.

### 9.2 학습 없는 probe (090ac2c8 / 6bc97b1c)

no LS teacher, 10% 부분집합 5,000장, 이미지마다 light 증강 view 1개(teacher full 정확도 99.54%). attribution = patch token에서 grad × input. 경쟁 class = full teacher의 정답 제외 top-3. 지표 = full teacher의 정답 제외 상위 10개 class 순위의 Spearman(full vs 가림).

같은 가린 teacher 정확도로 보간한 값:

| 규칙 | 정확도 50%일 때 | 70%일 때 |
|---|---|---|
| random | 0.350 | 0.490 |
| teacher 마지막 층 CLS attention | 0.333 | 0.454 |
| attention rollout | 0.368 | 0.501 |
| 정답 attribution | 0.303 | 0.413 |
| **경쟁 class attribution** | **0.442** | **0.612** |
| 정답 대 경쟁 대비 | 0.345 | 0.464 |
| 엉뚱한 class 3개 attribution (대조) | 0.341 | 0.478 |

- 사전 기준(같은 정확도에서 random보다 +0.1, 엉뚱한 class 대조군보다 높음)은 70%에서 통과했고 50%에서는 근소하게 미달했다.
- 같은 keep 비율에서는 대비 attribution이 가장 충실했다. 37.5%에서 정확도 93.8, Spearman 0.677로, random 50%(92.4, 0.682)와 같았다.

### 9.3 학생 학습 (no LS teacher, 0절 설정, seed 3개)

| 조건 | teacher 정확도 / 정답 확률 / entropy | 학생 (seed 0/1/2) | 평균 ± std | 출처 |
|---|---|---|---|---|
| random 25% (2절) | 51.0 / 0.478 / 0.92 | 25.43 / 25.74 / 24.86 | 25.34 ± 0.45 | 5fb07c59 / 06a5821d |
| 경쟁 class attribution 25% (매 step 계산) | 54.0 / 0.512 / 0.747 | 25.84 / 26.61 / 24.68 | 25.71 ± 0.97 | 8660c171 / 71ced229 |
| 정답 attribution 18.75% (정확도 맞춤 대조) | 54.2 / 0.501 / 0.984 | 24.51 / 24.96 / 24.23 | 24.57 ± 0.37 | 57b84fef / 16f69a00 |

| 비교 | seed 0 / 1 / 2 | 평균 |
|---|---|---|
| 경쟁 − random | +0.41 / +0.87 / −0.18 | +0.37 (일관 안 됨) |
| 정답 − random | −0.92 / −0.78 / −0.63 | **−0.78 (3개 모두 음수)** |
| 경쟁 − 정답 | +1.33 / +1.65 / +0.45 | **+1.14 (3개 모두 양수)** |

- 사전 규칙(경쟁 ≥ random + 0.8 그리고 경쟁 > 정답)은 반만 통과했다. random 대비 +0.8을 못 넘었다.
- 경쟁 대 정답 쌍은 teacher 정확도와 정답 확률이 거의 같다. entropy는 다르다(0.747 vs 0.984).
- 사용자 판단: "결국 의미가 없네." 방법론 논문으로는 근거가 부족하다는 데 Claude도 동의했다. 남은 확인 실험 A(대비 attribution 37.5% 대 random 50%, 12.5% 구간, seed 5개)는 실행하지 않고 보류했다.

### 9.4 ICML 보완 조사 (하위 에이전트 4개, 실행 없음)

- 이론: 출력을 $q=a e_y+(1-a)r$로 나누면 gradient 오차는 $(g_S-g_F)/T=(a-a_S)(e_y-r)+(1-a_S)(r-r^S)$다. 확신도 항과 경쟁 class 분포 왜곡 항으로 갈린다. 분해 자체는 DKD, TPKD 2609.39338, ACD 2611.23941에 있다. "확신도를 묶은 채 patch를 고르는 목적함수"는 찾지 못했다. 탐욕적 선택의 submodularity는 반례로 깨진다.
- 따라 할 프로토콜 후보: Marrie et al. TMLR 2024(2402.11305), DINOv2 ViT-L/14 → ViT-S/14, CUB / Aircraft 80 epoch(공개 수치 CUB 87.3 → KD 89.7, Aircraft 87.8 → 89.2). 보조로 DeiT-S → DeiT-Ti, ImageNet class당 50장(e2KD 프로토콜).
- 일반성 후보: FKD식 crop 캐시에서 어떤 crop을 저장할지, LLM 객관식 지문 pruning.
- 모의 심사(일반 초안 모드, 1~5점): 1차 참신성 2.75 / 타당성 2.5 / 재현성 3.0 / 명확성 2.75. 보완 계획 기준 2차 3.0 / 2.9 / 3.0 / 3.0. 공통 위험은 학생 효과 부재와 모든 설정이 데이터가 적은 구간이라는 점이었다.

---

## 10. 남은 것 요약

- **확실한 음성:** CIFAR-100 10%에서 학생 attention 선택 = random 선택. softening ≠ 마스킹. "부분 view = held-out teacher" 기각. iCaRL exemplar target 수리 전부 실패(상한도 작음). DER++ view 정렬은 손해. ECD 효과 없음.
- **확실한 양성(분석 수준):** 마스킹 이득은 약 25% keep에서 최대(+1.85 ~ +2.08), 고정 마스크로도 유지, 섞인 출력은 해로움. 같은 teacher 정확도에서 정답 attribution 마스킹은 random보다 학생을 낮춤(−0.78, seed 3개 모두). 경쟁 class attribution은 정답 attribution보다 +1.14(seed 3개 모두).
- **재현 기록:** iCaRL(PyCIL) 65.50 / 49.34, DER++(Mammoth) 37.39, SAMerging 공개 설정 81.81(논문 부록과 일치, 본문 87.1과 불일치).
- **실행 안 한 것:** SAMerging oracle 네 갈래, 효율 확인 실험 A, crop/blur/blank 대조군(no LS, 중단), iCaRL 일부 대조군 숫자.

## 11. 보고서 쓰기 전 확인할 것

- 4.2의 하한·상한 숫자는 노드 설명에 없어서 로컬에 보관된 run 로그(69c8a951, 57fe18d8, 119b53bf)에서 직접 읽었다. Claude 메모리의 요약("−1.8 / −0.8", "+1.5 / 0")은 이 숫자의 대략값이다.
- 1.1의 섞인 출력, 2절의 softening·noise·strong 전체 입력은 seed 2개만 끝났다(사용자 중단).
- 9.3은 attribution을 매 step teacher forward+backward로 계산했다. 효율 이득은 측정하지 않았다(오히려 더 비쌈).
- 9.1과 9.4의 문헌 수치는 하위 에이전트(GPT, Opus)가 인용한 것이다. MaskedKD 본문(Fig. 3, Table 2, Table 6)과 SAMerging 본문(Table 1, 5, 8)은 Claude가 직접 읽었고, 나머지는 원문 재확인이 필요하다.
- 하위 에이전트 보고서 원문은 작업 폴더 `.scout/`(lab_A~E, attack_*, rival_*, icml_bar)에 있고 git에는 없다.
