# 08. 하네스 밖 빠른 실험: Colab 진단, 보정 학습, same-view KD (2026-11-16 ~ 11-17)

작성: Claude. 정리 전 원자료. 출처: `Loop-Research-for-MaskedKD/quick/` (커밋 a56a7005 ~ 5255c32b, 11-16), 프로젝트 메모(Claude 메모리, 11-16~17 기록). 11-17 이후 결과는 Efficient-KD-for-Vision / paper 레포 쪽(05 참조).

> **출처 경고 (12-01 확인):** 이 파일의 학습 결과 숫자(Imagenette, Imagewoof 표, sv25 66.79 등)는 **어느 레포에도 결과 파일로 남아 있지 않다.** `quick_corrected.py`의 출력 폴더 `quick_corrected_out`과 서버 `~/night_out`은 커밋되지 않았다. 숫자의 유일한 기록은 Claude 메모리(사용자가 대화에 붙여 넣은 출력을 옮겨 적은 것)다. 보고서에 쓰려면 서버·Colab의 원본 출력(`--summary`)으로 다시 확인해야 한다. 11-17에 계획한 대조군(mkd25_aug, mkd50, sv25_cross, masksub25, mkd25_msub, imagenet20, ce_aug25, sv35/sv50/mkd15, sv25_rand, sv25_both, swap, DeiT-B teacher, τ1)은 Loop-Research·paper·Efficient-KD-for-Vision 세 레포 어디에도 결과가 없다 (05 작성 에이전트가 모든 커밋을 이름으로 검색). 실행됐는지조차 기록 없음.
>
> **이후 흐름:** 11-18에 이 quick 스크립트를 ImageNet-100 scratch로 이어가는 계획이 있었으나 11-19에 폐기됐고, 연구는 survey + 통제 실험("Efficient Knowledge Distillation for Vision: A Survey and Controlled Study of What Is Saved and What Is Lost")으로 옮겨갔다. same-view KD는 논문과 발표 자료에 나오지 않는다 (05 참조).

## 1. 학습 없는 진단 (`quick/quick_check_colab.py`, Colab)

설정: 사전학습 DeiT-S teacher / DeiT-Ti student(timm, 1000-way), Imagenette·Imagewoof val 각 2000장, MaskedKD top-k. 학습된 student·깨끗한 중앙 크롭이라 "학습 후반·쉬운 view" 끝 조건.

| 가정 | 결과 | 판정 |
|---|---|---|
| B1 치우침 | 뒤집힘 비율: keep 50% 11–12%, 25% 35–48%, 15% 69–78%. 가린 teacher 정확도(Imagenette) 79 → 49 → 21 | 성립(강함) |
| B2 소수에 몰림 | 최악 10%가 차지하는 손상: 50%에서 63–69%, 25%에서 29–36%, 15%에서 18–20% | 약하게 가릴 때만 성립 |
| B3 student가 예측 | 무료 신호 'disagree' |T_mask − student|² Spearman 0.6–0.8, 원본 vs 좌우반전 지속성 0.8. 그러나 배치 이득 작음(균일 대비 잡음 0.75–0.95, oracle도 50% 0.46 / 25% 0.77 / 15% 0.9). attention 질량 신호는 약함(0.15–0.45) | 예측은 되나 쓸모 작음 |
| B4 공통 밀림 | 온도 하나가 제거하는 몫 ≈ 0% (맞춘 T ≈ 1) | 실패 |
| B7 가린 답이 충분 | 라벨 넘어 설명: 50%에서 70%(필요 93%), 25%에서 15–26%(필요 79%), 라벨+student 넘어서는 0–50% | 전 구간 실패 |

진단의 예측: 같은 teacher 비용이면 "가리지 않고 무작위 r+10% 이미지에만 전체 teacher"가 "전부 가리고 보정"보다 낫다. (분산 기준만, 학습된 student, 깨끗한 view라는 한계 명시.)
→ **이 예측은 학습에서 틀렸다** (아래 3).

## 2. 첫 학습 확인 (`quick/quick_train.py`, `quick/quick_corrected.py`, Imagenette)

- 설정: DeiT-S 사전학습 teacher(10개 logit만), DeiT-Ti scratch, 50 epoch, τ=1, seed 1, 모든 팔 MaskedKD 35% teacher 비용.
- `quick_train.py`는 epoch 10 뒤 평가에서 라벨 비교가 장치 불일치로 크래시 → 5aa3bcc0에서 CPU 비교로 수정.
- 결과: ce 75.11, full 75.57, mkd35 76.25, img35 74.17, corr(처음 계획 그대로: 25% 가림 + 10% 전체, 균일, IPW) **71.97 = 혼자 공부보다 낮음**, corr_s 72.54, ours(student 배치 + 혼합 + 램프) 75.13, 혼합 가중치가 라벨 0.9로 감.
- 판독 불가: KD 이득 full − ce = +0.46. teacher가 99.8%라 teacher 답이 곧 라벨.
- τ=4에서 가린-전체 잔차가 약 5배 작음(0.06 vs 0.33).

## 3. Imagewoof 본 확인 (서버, τ=4, 200 epoch, seed 1·2·3)

설정: DeiT-S teacher(10개 logit), DeiT-Ti scratch, teacher 96.7%. 모든 팔 MaskedKD 35% teacher 비용 근처.

| 팔 | 정확도 |
|---|---|
| ce (teacher 없음) | 59.93 |
| full (전체 KD) | 62.49 (KD 이득 +2.56) |
| mkd35 (MaskedKD 35%) | 64.50 |
| mkd25 | 65.12 |
| img35 (가리지 않고 35% 이미지만) | 60.43 |
| **sv25 (same-view KD)** | **66.79** |
| sv15 | 61.96 |
| ours_c (보정 + 이미지별 캐시) | 61.87 |
| img_c10 | 62.08 |
| mkd_f (가린 특징에 붙인 머리) | 61.76 |

- **가린 teacher > 전체 teacher** (+2~2.6). 가린 목표가 정규화처럼 작동.
- 그래서 목표를 전체 teacher 쪽으로 당기는 모든 것(B 캐시, C 머리, PPI 보정)이 2.6~3.4 손해.
- 이미지 줄이기(img35)는 mkd35보다 −4.1 → 학습 없는 진단의 예측(이미지만이 낫다)이 **틀림**.
- τ=1 / 50 epoch는 KD 이득 0.44라 판독 불가지만 같은 패턴. 단순 보정 corr은 mkd35보다 −7.1.

정리: **보정 증류 방향 전체가 실패.** 이유는 "MaskedKD의 치우침은 해가 아니라 이 설정에서는 이득".

## 4. 마감 2주 전 피벗: MaskedKD 기반 새 방법 3개 (11-16 늦게)

사용자 요구: 이전 음성 결과에 매이지 않은 새 방법. 세 개를 `quick_corrected.py`에 구현(커밋 2222ab59 이후).
- A **same-view KD (sv)**: KD 항에서 teacher와 student가 같은 가린 토큰을 봄, CE는 전체 이미지. MaskedKD의 "teacher만 가려라, student는 가리지 마라"를 다듬음.
- B **공간 + 시간 (ours_c, img_c, img_c10, cache10)**: 이미지별로 마지막 전체 teacher 답을 캐시해 싼 답으로, 드물게 새 전체 패스, 비편향 보정. (MaskedKD 서론이 증강 불일치 때문에 캐시를 기각한 것을 정면으로 다룸.)
- C **가린 입력 머리 (mkd_f, ours_f)**: 고정 teacher의 가린 특징에 선형 머리를 붙이고 짝 지은 전체 패스로 온라인 학습.
- 빠른 선행 조사: A의 최근접 = DMAE(2208.12256, 자기지도 특징 증류에서 둘 다 가림), B = FKD(2112.01528, 오프라인 크롭별 soft label), C = 근접 없음. 깊은 검색 아님.
- 결과(위 표): **A만 양성**(sv25 66.79), **B·C 실패**(61.87, 61.76: full 아래 또는 근처).

## 5. same-view KD 주장과 아직 없는 대조군

- sv25 > mkd25 +1.67 (seed별 1.17, 3.0, 0.84), sv25 > mkd35 +2.29 (1.68, 2.72, 2.47), sv25 > full +4.3. 세 seed 모두 같은 방향.
- 비용 주의: student의 추가 가린 forward 때문에 스텝 GFLOPs가 sv25 6.06 vs mkd35 5.53. 같은 스텝 비용 비교는 mkd50.
- 주장 사다리(11-17 계획): C1 sv25 > mkd50·mkd25·mkd35, C2 sv25 > mkd25_aug(아니면 "가린 student view가 도움"으로 약해짐), C3 sv25 > sv25_cross(같은 토큰이 핵심인지), C4 다른 데이터·teacher·τ에서 유지.
- 대조군 배치 1(Imagewoof τ4 200ep): mkd25_aug(증강 혼재), mkd50(같은 스텝 비용), sv25_cross, ce_aug25, sv35/sv50/mkd15(비율 곡선), sv25_rand, sv25_both. 배치 2(일반화): imagenet20(Imagenette+Imagewoof 20클래스), τ=1, DeiT-B teacher. 결과 파일은 서버 `~/night_out`, `--summary`로 요약.
- MaskSub 기준선(커밋 ede9c5f1): masksub25, mkd25_msub. sv25는 mkd25_msub를 이겨야 함.
- 원인 분리 팔(커밋 a4b1b3f2): mkd25_rand, mkd25_shuf(다른 이미지의 attention 맵), swap_fr_me / swap_mr_fe(가린·전체 teacher 간 순위×엔트로피 2×2). 예측: 자기 이미지 선택 > 섞은 것 > 무작위, 엔트로피 맞춘 전체 teacher < 가린 teacher.
- 랜덤 view 대조(커밋 5255c32b): 가린 student view를 무작위로.
- **이 대조군들의 결과는 이 세션 기록에 없음.** 05(Efficient-KD-for-Vision / paper)에서 확인 필요.

## 6. same-view KD의 노벨티 검토 (11-16 저녁, 직접 읽음)

- DMAE(CVPR 2023, 2208.12256): teacher와 student 모두 같은 보이는 패치만 받아 특징 정렬, MAE 사전학습 중 저비용 증류(무작위 마스크, 라벨·logit 없음, 전체 view 가지 없음).
- MaskSub(NAVER, 2306.11339): 두 가지 student(전체 view CE + 가린 view 증류)가 이미 있음. 가린 가지의 목표는 student 자신의 전체 view 출력(teacher 없음). MaskedKD를 인용.
- 결론: sv = DMAE의 공유 가린 입력 + MaskSub의 두 가지 student를 지도 logit KD에 적용 → 메커니즘 노벨티는 점진적. 정확히 같은 것(지도 logit KD에서 가린 teacher와 student가 같은 토큰)은 못 찾음.
- 방어 가능한 틀: MaskedKD 분석(가린 teacher가 정규화로 전체보다 낫다, 전체 쪽으로 당기면 해롭다, view 불일치, Waterbirds 선택 되먹임) + sv는 그 귀결.
- 11-16 늦은 밤 추가로 읽음: MaskedKD v4 재독 + 프로젝트 페이지 + 공식 losses.py, Beyer 2106.05237, e2KD 2402.03119, Apple OPD 진단 2605.10889, O3PD 2611.02112, AttMask 2203.12719, 2609.39704(압축 CLIP에서 마스킹과 최악 그룹 강건성), Tf-KD 1909.11723, MaskSub 재독, 2510.15516.
- 핵심 사실: MaskedKD 5.3절 "teacher를 가려라, student는 말고"는 "teacher 대신 student를 가린" 경우만 비교. 둘 다 같은 토큰을 보는 칸은 실험 안 함. 3절은 student를 안 가리는 것이 "essential"이라고 씀 → sv25 결과는 KD 항에 대해 그 주장과 충돌.
- 2×2 {teacher view x, x_S} × {student KD view x, x_S}: 세 칸 있음(full 62.49, mkd25 65.12, sv25 66.79). 빠진 칸 T(x) → s(x_S)는 새 팔 필요(가칭 tfull_sv25, 미구현).
- MaskedKD의 커리큘럼 설명은 상관(초반 이득 vs teacher 정확도)과 +0.2 비교(Table 5) 하나에 기댐 → 시간 교체 실험(전반 가림/후반 전체, 반대)으로 인과 검증 제안(미구현).
- 설정 차이 경고: 공식 코드 α 0.5, τ 1, mixup/cutmix 켬; 우리는 τ 4, λ 1, RRC+flip. τ 1 200 epoch이 가장 위험한 강건성 확인.

## 7. 이 단계의 실패 목록 (요약)

1. 학습 없는 진단의 "이미지만 낫다" 예측이 학습에서 반대로 나옴(img35 −4.1).
2. 보정(PPI/doubly robust) 계열 전부 실패(−2.6 ~ −7.1).
3. B(캐시)·C(머리) 새 방법 실패.
4. Imagenette는 teacher가 너무 정확(99.8%)해서 KD 이득 +0.46로 판독 불가 → 데이터셋 선택 실수.
5. quick_train.py 평가 크래시(장치 불일치).
6. 양성 결과(sv25)는 노벨티가 점진적이고, 핵심 대조군 결과가 이 기록에 없음.
