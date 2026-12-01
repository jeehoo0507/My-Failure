# MaskedKD 연구 계획 (초안, 2026-11-03 23:40 KST)

검토용. QUEUE에는 아직 안 올림. 확정되면 이 파일을 QUEUE 항목으로 옮김.

## 연구 질문 (바뀐 것)

이전: 해석 가능성 신호로 토큰을 고르면 같은 비용에서 MaskedKD보다 정확한가. → CUB·Aircraft에서 ±1, 답 못 함.

**새 질문: student attention으로 teacher 입력을 고르면 student의 편향이 teacher 신호에 되먹여 소수 그룹이 무너지는가. 그렇다면 teacher 쪽 신호(캐시한 teacher 지도)가 그 고리를 끊는가.**

근거: Waterbirds 15%에서 MaskedKD WGA 55.5, rollout 71.9, TrustMask 73.3, Full KD 74.0 (노션, 5 seed). CUB·Aircraft에서는 편향이 없어 차이가 작다. 이게 메커니즘의 예측과 맞는다.

## 주장 (목표)

1. **발견:** MaskedKD는 입력에 대한 on-policy distillation이다. student가 고른 문맥만 teacher가 보므로 student의 지름길이 teacher soft label에 들어가고 다시 student를 강화한다.
2. **메커니즘:** 되먹임 고리다 (정적 필터가 아니다). 소수 그룹에서 고른 토큰의 FG 비율이 학습 중 떨어진다.
3. **진단:** student가 고른 토큰이 덮는 teacher 지도 질량(coverage)이 그룹 라벨 없이 고리를 감지한다.
4. **처방:** teacher 지도를 신뢰 가중치로 쓰는 TrustMask v1이 고리를 끊고, 같은 WGA를 지키는 데 MaskedKD보다 토큰을 3배 적게 쓴다.
5. **범위:** 편향이 없는 CUB·Aircraft·Caltech에서는 MaskedKD와 같은 비용·같은 정확도 범위 (해가 없다).

## 데이터셋 역할

| 데이터셋 | 역할 | 이유 |
|---|---|---|
| Waterbirds | 주 분석 무대 | FG/BG 정답이 있어 메커니즘을 셀 수 있음. 효과가 큼 |
| CUB (+ one-token cue) | 다중 클래스 재현 | Waterbirds의 2클래스·합성 약점을 깸 |
| CUB·Aircraft clean | "해 없음" | 이미 있음 (final seed 1·2·3) |
| Caltech-256 | "해 없음" held-out | 선택. 시간 남으면 |

규칙 유지: **Waterbirds에 맞춘 설계는 금지.** 평가 무대로만 쓴다. 방법(v1)에 Waterbirds 전용 부품이 없어야 한다. 하네스 `RETIRED`는 되돌린다.

## 실험 (11/4 발표 후 ~ 11/8 동결, GPU 4슬롯, Waterbirds run ≈ 1 h)

| # | 실험 | 묻는 것 | job | GPU |
|---|---|---|---|---|
| F | **frozen vs online selector**, Waterbirds K=12, seed 1·2·3: (a) online MaskedKD (지금), (b) epoch-0 student attention 고정, (c) 10 epoch 지연 | 고리인가(online ≪ frozen) 물려받음인가(≈) | 6 | 1.5 h |
| M | **메커니즘 분석** (학습 없음): CUB 세그멘테이션으로 Waterbirds 패치 FG/BG 라벨. epoch 0·25·50·100 student에서 그룹별 (a) 고른 K개 중 FG 비율 (b) 가린 teacher 그룹별 정확도. MaskedKD vs rollout vs v1. coverage 하위 이미지가 소수 그룹인지 AUROC | 고리의 직접 증거, 진단 지표 | 2 | 1 h |
| E1 | **Waterbirds K 곡선**: K ∈ {12, 29, 49} × {MaskedKD, rollout, v0 trustfilt, v1} × seed 1·2·3 (있는 것 제외) | 노션 결과를 잠긴 하네스에서 재현. "WGA를 Full KD −0.5 안에 지키는 최소 K" | ≈21 | 6 h |
| S | **one-token cue on CUB**: 고정 위치 패치 1개에 클래스 상관 마커, p ∈ {0.9, 1.0}. val = clean + cue-flipped. teacher 미세조정 2개. {MaskedKD, v1}@29 × seed 1·2·3 | 200클래스 자연 이미지에서 고리 재현. 용량 반응 | 2 + 12 | 5 h |
| C | **corruption 평가** (학습 없음): CUB·Aircraft 기존 final student(MaskedKD, rollout, lateroll, v1 seed 1·2·3)를 ImageNet-C식 corruption val로 평가 | 자연 분포 이동에서의 흔적 | 2 | 1 h |
| E3 | (선택) **신뢰 전환 스케줄**: K=12, 처음 E epoch은 teacher 지도, 그 뒤 student attention. E ∈ {25, 50} | 처방 규칙 | 6 | 1.5 h |

순서: F → M → E1 → S → C → E3. 합계 약 16 h, 선택 포함 17.5 h.

## 사전 등록 규칙 (그대로)

- 각 실험은 결과 전·제출 전에 PROPOSALS에 예측과 판정 규칙을 적는다.
- F 판정: online − frozen WGA 짝 차이, t 95% CI. CI 상한 < 0이면 "고리", 0 포함이면 "구분 못 함".
- E1 판정: 방법별 최소 K (Full KD WGA −0.5 안). seed 3개 평균. K 격자가 12·29·49라 "최소 K"는 격자 값으로만 말한다.
- S 판정: cue-flipped val 정확도, v1 − MaskedKD 짝 차이. p=1에서 CI 하한 > 0이면 "재현".
- 결과를 보고 seed·K·p를 더하지 않는다.
- 효과가 안 나오면 그대로 적는다. 특히 S에서 teacher도 마커를 배우면 "teacher 지도가 student attention보다 덜 편향될 때만 작동"이라는 조건으로 적는다.

## 하네스 작업 (사람, 11/4 오전)

1. `config.RETIRED`에서 waterbirds 제거 (테스트 수정).
2. F용 selector 옵션: `sel_args={"frozen": "init"|"lag10"}`을 MaskedKD 기준선에 추가. 또는 별도 selector 파일.
3. M용 데이터: CUB `segmentations.tgz` 다운로드 + Waterbirds metadata의 원본 경로로 매핑 → `state/waterbirds_fg_<split>.pt` [N,196] FG 비율.
4. S용 데이터: `prepare_data`에 `cub_cue_p{90,100}` 변형 추가 (train에 마커, val은 clean과 flipped 두 벌). teacher 미세조정은 stage2_boot 재사용.
5. C용 분석 스크립트: corruption 15종 × severity 3, 기존 student 체크포인트 평가.

## 발표 (11/4 16:00)

틀: 실패 모드 발견 → 왜(고리 가설) → 고치는 신호 → 비용. 아직 F·M 결과가 없으므로 "가설과 계획"으로 말한다. 이미 있는 숫자: Waterbirds 15% 표, CUB·Aircraft "해 없음" 표, 비용 표.

## 열린 결정 (네가 정할 것)

1. Caltech-256 held-out을 유지할지 (약 11 job, 3 h). 유지하면 E3 자리를 씀.
2. S의 마커 위치: 고정(모서리)인지 무작위인지. 고정이 분석에 쉬움.
3. E1에 v0(trustfilt)을 넣을지. 노션 TrustMask는 v0이다. 빼면 9 job 절약.
4. 발표에서 "고리" 가설을 말할지, F 결과가 나올 때까지 "관찰"로만 말할지.
