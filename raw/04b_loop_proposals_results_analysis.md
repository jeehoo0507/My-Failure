# 04b. 자율 연구 루프 기록 — PROPOSALS·RESULTS·분석 작업·selector·run 전수 정리

- 대상: `/Users/choejihu/R2E/Loop-Research-for-MaskedKD` (루프 기간 2026-10-29 ~ 11-05, KST)
- 이 문서가 다루는 것: (1) `PROPOSALS.md` 전체 1952줄 중 연구 에이전트 [claude]의 가설 등록·라운드 메모 전부, (2) `RESULTS.md` 1–383줄 전부, (3) `analysis_out/` 분석 작업 231개 전부와 출력이 없는 `analysis/*.py`, (4) `selectors/*.py` 29개, (5) `runs/`의 metrics.json 519개 집계.
- 다루지 않는 것(다른 문서 담당): `PROGRESS.md`·`QUEUE.md`(raw/03_loop_progress.md), `AUDIT.md`·`RESULTS_TABLE.md`·PROPOSALS 안의 "ideas from Codex (independent)" 절 6곳(L4–7, L166–169, L448–451, L567–570, L849–852, L1946–1952)(raw/04_loop_audit_proposals.md).
- 출처 표기: `PROPOSALS.md L번호`, `RESULTS.md L번호`, run id(예: `cub_final_full_k196_s1_1030_153055_d87b`), analysis id(예: `analysis_cub_softlabel_fidelity_1031_082711_df82`). 숫자는 원문을 옮긴 것이며 새로 계산하지 않았다. 원문에 없으면 "기록 없음".
- 표시: [긍정]=가설 지지·방법이 기준선보다 나음, [부정]=기각·실패·기준선보다 나쁨, [중립]=기술 기록·판정 없음·철회·혼재(이유를 같이 적음).
- 주의 1: 많은 분석 스크립트의 `verdict` 값 "positive/negative"는 가설 채택이 아니라 CI(또는 p)의 **부호**다(예: `analysis/cub_runlevel_fidelity.py` L173). 아래 [긍정]/[부정]은 질문이 묻는 효과와 PROPOSALS의 사전 등록 판정 줄을 기준으로 붙였다.
- 주의 2: 2·3·4절의 세부 블록은 범위를 나누어 정리한 뒤 합친 것이다. 블록마다 줄 번호·id가 붙어 있으니, 보고서에 옮길 숫자는 원문 줄에서 한 번 더 확인하기를 권한다(표본 대조 6건은 모두 원문과 일치: PROPOSALS L195, L364, L904, L1829, RESULTS L43, analysis_aircraft_runlevel_fidelity_1104_230650_162b).

## 1. 한눈에 보기

| 항목 | 수 | 출처 |
|---|---|---|
| PROPOSALS 가설 블록 ([claude]) | 276개 (고유 id 271개 + H-C1a·C2a·C2b·C2c·C2d): H-W1–W34(Waterbirds), H-C1–C33(CUB), H-A1–A204(Aircraft 이후 전부) | PROPOSALS.md 전체 grep, 2절 |
| 가설 블록 표시 집계 | [긍정] 103 · [부정] 77 · [중립] 96 | 2절 각 블록 제목 |
| RESULTS.md 1–383줄 항목 | 284개 블록: [긍정] 80 · [부정] 88 · [중립] 116 | 3절 |
| 감사 PASS(확정) 결과 | **0개** | RESULTS.md L3–L4 |
| 분석 작업(analysis_out) | 231개 (done 225, error 6), 스크립트 217종, 제출 1030_143842 ~ 1105_074004 | 4절, 각 meta.json |
| 분석 작업 표시 집계 | [긍정] 85 · [부정] 49 · [중립] 97 | 4절 |
| 출력 없는 분석 스크립트 | 4개 (analysis/*.py 221개 중) | 4.0절 |
| selector 파일 | 29개 (README 제외) | 5절 |
| 학습 run (metrics.json) | 519개, 모두 status done; id 날짜 1030_120229 ~ 1104_113600 | 6절 |

국면 흐름 (2절 개요들에서 요약):
1. **Waterbirds (10-30 ~ 10-31, 라운드 1~57, H-W1–W34)**: 주 지표 WGA. midattn, attnwin, priorroll, gradroll, adaroll, suffdisc, conceptcov 등을 시험. suffdisc@12가 final에서 CLAIM_REFS 6개 모두에 WGA WIN(center 대비 +8.77 [+4.06, +13.47], PROPOSALS.md L195)이었으나 위치 사전지식을 쓴다는 이유로 라운드 57에 주장 대상에서 빠짐(PROPOSALS.md L230). gradroll@12는 seed 3에서 WGA 51.88로 무너짐(RESULTS.md L150, L189–194). [중립]
2. **CUB-200 (10-31 ~ 11-01, H-C1–C21)**: soft label 충실도(TCKD/NCKD) 분석에서 lateroll(학생 블록 6..11 rollout) 탄생. lateroll@49 seed 0·4·5 평균 82.11 ± 0.51로 허용 오차 안(PROPOSALS.md L364)이나 Parent check(+1.00 < 2.69) UNPROVEN. [중립]
3. **이미지별 teacher 토큰 예산 (11-01 ~ 11-02, H-C22–C33)**: 0단계 판정 H1 거짓(0/5)으로 연속 배분 종료(PROPOSALS.md L478); rand_dyn은 K=12·29·49·98에서 80.89·81.00·80.89·81.28로 CE(80.83) 수준(PROPOSALS.md L534); align_dyn·kdhist_dyn도 무작위보다 낫지 않음(L514–515). 사람 결정으로 종료(RESULTS.md L160–168, L186). [부정]
4. **Aircraft 이전·TrustMask (11-02 ~ 11-03, H-A1–A36)**: CUB 결과의 Aircraft 이전은 maskedkd 대비 +1.00 [−3.97, +5.97] 불확실(PROPOSALS.md L814). TrustMask v1은 Aircraft +1.76 [−2.50, +6.03](L904), CUB +1.06 [−1.03, +3.14](L925)로 평균만 높고 CI가 0 포함 → 채택 안 됨. [부정]
5. **세 게이트 (11-04 01:40 KST ~ 11-05, H-A37–A204)**: 게이트 1(Waterbirds v1 − teacher_topk) −2.01 [−6.32, +2.31] 불성립(PROPOSALS.md L986), 게이트 3 "고리"(online − frozen) −22.81 [−26.69, −18.93] 성립(L989), cub_lt 게이트 2 P1 v1 − maskedkd tail +6.33 [+1.72, +10.94] 성립(RESULTS.md L50). v0 우위의 새 seed 재현(H-A59) 불성립(RESULTS.md L43: +6.01 [−0.46, +12.48]). 이후 H-A71~A204는 모두 "학습 없음" 분석(11-04 ~ 11-05)이며, 마지막 H-A204(라운드 468) 결과는 PROPOSALS.md L1944. [중립]
6. **분석에서 반복 확인된 사실**: MaskedKD@29의 이미지별 손실은 가린 teacher의 soft label이 망가진 이미지에 몰림(Q5−Q1 Aircraft +6.19 [+1.72, +11.12], CUB +5.83 [+0.37, +11.62]; H-A95·97, PROPOSALS.md L1256·L1266, RESULTS.md L296·L294). run 수준 가린 teacher KL은 정확도 순위를 따름(Aircraft ρ −0.739, analysis_aircraft_runlevel_fidelity_1104_230650_162b; CUB ρ −0.734, H-A158 PROPOSALS.md L1540). 같은 충실도를 내려면 MaskedKD 규칙은 lateroll@29보다 토큰이 Caltech 1.34배(L1829), CUB 1.54배(L1868), Aircraft 1.64배(L1877) 필요. 그러나 lateroll의 이득이 "충실도 회복" 때문인지는 세 데이터 모두 이미지 위치로 확인되지 않음(H-A96·100·101). [중립]

## 2. PROPOSALS.md — [claude] 가설 등록 전수 (276 블록)

각 블록: 위치·시점 / 데이터셋·selector / 주장 / 사전 등록 판정 규칙 / 계획한 run·분석 / 결과. "ideas from Codex" 절 6곳은 제외(다른 문서 담당). 범위를 일곱으로 나눠 정리했다.

### 2.1 L1–L462: Waterbirds(H-W1–W34)·CUB 1단계(H-C1–C21)
#### 개요
- 범위: PROPOSALS.md L1–L462. Codex 독립 아이디어 절(L4–7, L166–169, L448–451)은 건너뜀. H-C22는 L463부터 시작하므로 이 범위 밖이다.
- 1국면 (L8–L230, 2026-10-30 ~ 10-31, 라운드 1~57): Waterbirds(wb). 주 지표는 WGA(최악 그룹 정확도)다. 질문은 "어떤 teacher 토큰 선택이 student WGA를 지키는가"였다. midattn, attnwin, priorroll, gradroll, adaroll, suffdisc, conceptcov 등을 시험했다. 살아남은 것은 suffdisc@12(H-W11·H-W22·H-W30)이다. 그러나 라운드 57에 위치 사전지식을 쓴다는 이유로 주장 대상에서 빠졌다(L230).
- 2국면 (L232–L446, 2026-10-31 ~ 11-01, 라운드 58~128): CUB-200. 주 지표는 평균 정확도, 그리고 "허용 오차(screen 문턱 81.50) 안의 최소 K"다. 질문은 "가린 teacher의 soft label 충실도(KL·TCKD·NCKD)가 student 정확도를 예측하는가"와 "rollout을 넘는 선택기가 있는가"였다. lateroll(블록 6~11 rollout)이 가장 강한 후보였지만, Parent check 문턱(2.69 %p)은 넘지 못했다.
- 3국면 시작 (L452–L461, 2026-11-01): 연구 질문이 "이미지별 teacher 토큰 예산"으로 바뀌었다. 이 범위에는 선행연구 경계만 있다.

---

#### Waterbirds (H-W)

##### H-W1 — 배경 토큰(anti)이 지름길을 전달하는가  [중립]
- 위치·시점: PROPOSALS.md L9 (근거 인용 L27), 2026-10-30, 라운드 1 가설 등록
- 데이터셋·설정: Waterbirds 새 설정. 근거 분석 analysis_group_fidelity_1030_140543_e0ba는 대기 중이었다.
- 주장: CLS attention이 가장 낮은 토큰(`anti`)만 받은 teacher가 다수 그룹에서는 맞고 소수 그룹에서 틀리면, 배경 토큰이 지름길을 전달한다. 그렇다면 객체에 집중한 선택이 WGA를 지킨다. 근거: screen에서 MaskedKD@98 WGA 64.66 vs Full 66.67(screen_maskedkd_k98_s*, screen_full_k196_s*). 다만 threshold 2.45 안이다(L9).
- 사전 등록 판정 규칙: 기록 없음
- 계획한 run·분석: analysis_group_fidelity(anti 포함)
- 결과: 명시적 판정은 기록 없음. L27에서 H-W7의 근거로 "anti(하위 K) WGA 3.01 (analysis_group_fidelity_1030_143842_1ea0)"이 인용된다. 판정 문장이 없으므로 [중립]이다.

##### H-W2 — 퍼짐 vs 집중 (nms 이웃 억제, `attnnms`)  [부정]
- 위치·시점: L10, 2026-10-30, 라운드 1 (결과 언급 L172, L396)
- selector·parent: `attnnms` (parent=maskedkd), 계획만 있음
- 주장: 이웃 억제(nms)로 masked teacher의 소수 그룹 정확도가 오르면, CLS attention top-K에서 이웃 중복을 억제한 선택기를 만든다.
- 사전 등록 판정 규칙: 기록 없음
- 계획한 run·분석: 같은 분석에서 `half_grid`·`nms`를 `cls_attn_L11`과 비교
- 결과: L172는 "K=12에서 퍼뜨리는 규칙(nms·half_grid·grid·random)은 WGA를 잃었다(analysis_group_fidelity_1030_143842_1ea0)"고 적는다. L396은 "Waterbirds의 nms 결과(위 RESULTS 2026-10-30, H-W2 기각)"라고 적는다. 기각이다.

##### H-W3 — (Codex IDEA 1·2) DFF 개념 균형 / 강건 PCA 이상치  [중립]
- 위치·시점: L11, 2026-10-30, 라운드 1
- 주장: NMF 개념마다 예산을 나눠, 배경 개념 하나가 예산을 독점하지 못하게 한다. 근거: Collins et al. ECCV 2018(DFF). 노벨티 검색은 하지 않았다.
- 사전 등록 판정 규칙: 기록 없음
- 계획한 run·분석: group_fidelity 결과를 본 뒤 분석 신호로 먼저 넣는다.
- 결과: 이 id로는 PROPOSALS에 기록 없음. 같은 계열(개념 커버리지)은 이후 H-W23(L171–186)과 H-C20(L432–438)에서 시험되어 기각됐다.

##### H-W4 — 중간층(L9) CLS attention (`midattn`)  [부정]
- 위치·시점: L17–18 (분해 계획 L22, 경계 L28, 결과 L31), 2026-10-30, 라운드 2~5
- selector·parent: `selectors/midattn.py`, layer=9, parent none
- 주장: MaskedKD의 CLS attention을 마지막 블록이 아니라 중간 블록에서 읽는다. 해석 가설은 "마지막 블록은 register성 고노름 토큰에 정보를 모은다(Darcet et al. ICLR 2024)"였다. 근거: K=49 masked teacher WGA가 L9 72.18/69.17, L11 47.37/41.35. K=12에서는 mkd49 student 기준 L9 58.65 vs rollout 47.37 (analysis_group_fidelity_1030_143842_1ea0 / _144455_654a). MaskedKD top-K와 toknorm top-K의 겹침은 0.46, random은 0.25였다(L17). 노벨티가 약하다고 스스로 적었다.
- 사전 등록 판정 규칙: 기록 없음. 이기면 (a) register 직접 분석과 (b) CUB 일반화로 뒷받침해야 한다고 적었다(L17).
- 계획한 run·분석: screen K=12, 29, 49 (seed 0) (L18). 분해 계획: midattn 선택 중 MaskedKD와 겹치지 않는 토큰을 center 순위로 바꾼 변형(L22).
- 결과: midattn@49 student WGA 57.89. 이는 rollout 64.66, center 60.15보다 낮다(screen_midattn_k49_s0_1030_153152_3b79, L31). val WGA는 epoch 45의 70.68에서 후반 57~59로 떨어졌다(L32). K=12·29 결과는 PROPOSALS에 기록 없음.

##### H-W5 — register(고노름) 토큰 정량화  [부정]
- 위치·시점: L19 (결과 L26), 2026-10-30, 라운드 2→4
- 주장: L11 top-K 중 고노름 토큰을 빼면 fidelity가 회복된다. 회복되면 "마지막 층 attention에서 register를 빼라"를 해석 근거가 있는 방법으로 쓸 수 있다.
- 사전 등록 판정 규칙: "회복되면" 방법 후보로 삼는다(L19). 정량 기준은 기록 없음.
- 계획한 run·분석: analysis_register_tokens_1030_153157_efbe
- 결과: MaskedKD top-K에서 고노름 토큰 비율은 K=49에서 0.18이고 기저율은 0.05다. 그러나 그 토큰을 빼도 masked teacher WGA는 48.87→49.62로 그대로다(L26). 회복되지 않았다.

##### H-W6 — `l11nohn` (L11 attention에서 block-10 고노름 토큰 제외)  [부정]
- 위치·시점: L23 (판정 L26), 2026-10-30, 라운드 3→4
- selector·parent: `l11nohn` (parent=maskedkd)
- 주장: analysis_register_tokens_1030_153157_efbe에서 `L11_nohn@49`의 t_wga가 L11보다 크게 오르면 제출한다.
- 사전 등록 판정 규칙: t_wga가 L11보다 크게 오를 때만 제출(정량 기준은 기록 없음)
- 결과: 48.87→49.62로 변화가 없어 "H-W6(l11nohn)은 기각한다"(L26). 제출하지 않았다.

##### H-W7 — L11 top-K가 teacher에게 장소(배경) 정보를 넘기는가  [중립]
- 위치·시점: L27 (결과 L31), 2026-10-30, 라운드 4→5
- 주장: class 안에서 place를 맞히는 선형 탐침(Alain & Bengio 2017)을 선택기별 masked teacher feature에 붙이면 L11 > L9·rollout일 것이다. 그러면 '장소 정보가 적은 토큰'을 설계 원리로 삼는다. 그룹 라벨이 필요 없는 대리 지표 후보로 L11 − L9 attention 차이를 적었다.
- 사전 등록 판정 규칙: L11 > L9·rollout이면 설계 원리로 삼는다.
- 계획한 run·분석: analysis_shortcut_probe_1030_160112_bfc0
- 결과: place 탐침 균형 정확도는 L11이 가장 높고 L9가 가장 낮다(K=49, full student 기준 86.10 vs 71.35). 이는 masked teacher WGA와 거의 역순이라 teacher 수준에서는 지지된다. 그러나 midattn@49 student WGA는 57.89로 rollout 64.66·center 60.15보다 낮다. 그래서 "teacher가 받는 place 정보가 적을수록 student WGA가 좋다"는 연결은 서지 않았다(L31). rollout masked teacher의 place 탐침은 78.38(full student, K=49)이다(L99). teacher 수준에서는 지지, student 수준에서는 불일치라 [중립]이다.

##### H-W8 — 학습 조건 차이(cutmix/mixup, drop path)가 대리 지표를 틀리게 한다  [부정]
- 위치·시점: L32–33 (판정 L43–45), 2026-10-30, 라운드 5→7
- 주장: 학습 입력(cutmix/mixup)과 train 모드 student에서 그룹별 teacher fidelity를 다시 잰다. L9만 불안정하면 그것이 원인이다.
- 사전 등록 판정 규칙: 기록 없음 (정성적: L9만 cutmix 상자 비율이 치우치거나 drop path에서 불안정하면 원인으로 본다)
- 계획한 run·분석: analysis_train_condition_gap_1030_162956_067e. 다음 후보로 L9+rollout 순위 합, 학습 진행에 따른 층 전환을 적었다(L33).
- 결과: 학습 조건 가설은 기각됐다. 원인은 '선택기→student attention' 되먹임이다. midattn student 자신의 L9@49 masked teacher WGA는 66.92→59.40→60.90으로 떨어지고, rollout student에서 읽은 L9는 75.19다. self proxy로 재면 K=49 student 순위가 맞는다(L43–45).

##### H-W9 — student attention으로 위치만 정한 연속 창 (`attnwin`)  [부정]
- 위치·시점: L36–40 (판정 L46), 2026-10-30, 라운드 6→7
- selector·parent: `selectors/attnwin.py`, parent=center
- 주장: attention map(L9 또는 rollout)을 위치 추정(무게중심 또는 blur 뒤 최댓값)에만 쓰고, 그 주변 K개를 원판 모양으로 teacher에게 준다. 근거: K=12 screen seed 0에서 center 88.74/56.39 > rollout 87.24/45.11 > random 83.49/33.83 > maskedkd 85.15/23.31 (WGA 순, screen_*_k12_s0_1030_135953_*) (L37).
- 사전 등록 판정 규칙: off-centre crop 조건의 masked teacher WGA가 center보다 높을 때만 제출(L38)
- 계획한 run·분석: analysis_window_fidelity_1030_165418_e276. 분해용으로 shift_best(상한)와 shift_rand 변형을 적었다(L40).
- 결과: 기각. 창은 center를 일관되게 이기지 못하고, 흩어진 top_L9보다 낮다. attnwin은 제출하지 않았다(L46).

##### H-W10 — 어떤 대리 지표가 student WGA를 예측하는가  [중립]
- 위치·시점: L47–55 (판정 L58), 2026-10-30, 라운드 7→8
- 주장(작업 가설): 작은 K의 center는 teacher를 '덜 확신하게' 만든다. 그래서 cwrong_worst나 ent_minor가 t_acc_worst보다 순위를 잘 맞힐 것이다. 근거: center@12 56.39 vs rollout@12 45.11인데 clean masked-teacher WGA는 반대 순서다(L48).
- 사전 등록 판정 규칙: 기록 없음 (다음 후보 (a)·(b)는 결과에 따라 고른다고 적음, L52–55)
- 계획한 run·분석: analysis_proxy_validation_1030_170914_4668. 참 클래스 확률·확신 오답·엔트로피를 self/common student로 재고, 16개 run과 순위 상관을 낸다.
- 결과: 확신 오답이나 엔트로피가 아니라 **KL(full teacher‖masked teacher)의 최악 그룹 값**이 가장 잘 맞혔다(self, |ρ| 0.937, K=12 1.0). 작업 가설 (a)는 근거가 약해 보류했다(L58). 이 지표는 이후 H-W13에서 표본 밖 검증에 실패했다(L82). 작업 가설은 틀렸지만 다른 지표를 찾았으므로 혼재, [중립]이다.

##### H-W11 — student sufficiency로 정한 원판 위치 (`suffdisc`)  [긍정]
- 위치·시점: L59–64 등록 → L67, L81(닫음) → L129(재개) → L143–144, L147(분해) → L178–183(final 제출) → L195(final 판정) → L230(주장 대상 제외). 2026-10-30 ~ 10-31, 라운드 8~57
- selector·parent: suffdisc, parent center. 25개 위치(±2 패치) 원판 중 KL(student full‖student masked)이 가장 작은 원판을 teacher에 준다. label·teacher를 쓰지 않는다.
- 주장: 원판을 ≤2 패치 옮겨 teacher KL이 가장 작은 곳에 두면 K=12 kl_worst가 0.694→0.049로 준다(analysis_window_fidelity_1030_165418_e276, 분석 전용 상한, L60). student 자신의 sufficiency로 그 위치를 찾을 수 있다.
- 사전 등록 판정 규칙: 라운드 14(L106)에 "suffdisc가 seed 1에서도 center보다 높지 않으면 center 계열을 K=12에서 닫는다"를 정했다. 라운드 20(L143)에 분해 읽기 (a) train/eval 픽 일치율 ≤ 0.15면 승격하지 않음, (b) centre_frac ≥ 0.8이면 출처 재검토를 정했다. 라운드 36(L179–182)의 final 읽기는 Core comparison(seeds 1,2,3)에서 maskedkd·rollout·tome·grid·center·random을 모두 이기면 AUDIT_REQUEST, center 대비 WGA n.s.면 실패한 방향이다.
- 계획한 run·분석: analysis_student_sufficiency_1030_173025_6f96. screen suffdisc@12 s0·s1(이후 s2·s3은 H-W22). analysis_suffdisc_decomp_1030_202612_878c. final_suffdisc_k12_s{1,2,3}. 비용은 trysel K=12 기준 selector 4.93 GFLOPs/img, 합계 15.02(center 10.09)다(L63).
- 결과:
  - 분석: 약한 지지. 좋은 student에서 K=12 teacher kl_worst가 0.694→0.48~0.55로 줄지만, masked teacher WGA는 39.85~41.35로 그대로다. 이미지별 student-teacher KL 순위 상관은 0.25~0.30이다(L67).
  - screen s0: suffdisc@12 89.32/58.65 (screen_suffdisc_k12_s0_1030_173118_504a). parent center 대비 threshold 미만이라 UNPROVEN이고 "H-W11도 닫는다"(L81).
  - 재개: seed 1에서 suffdisc 63.91 vs center 51.88 (screen_suffdisc_k12_s1_1030_185953_9455, screen_center_k12_s1_1030_185949_1766). 2-seed 평균 차이 +1.25 / +7.14 (L129).
  - 분해: train/eval 픽 일치율 0.34~0.43 > 0.15, centre_frac 0.03 < 0.8로 둘 다 통과(analysis_suffdisc_decomp_1030_202612_878c, L147).
  - final: CLAIM_REFS 6개 모두 WGA WIN, 정확도 LOSS 없음. center 대비 WGA +8.77 [+4.06, +13.47]. AUDIT_REQUEST 작성(L195).
  - 라운드 57: QUEUE(2026-10-31 17:30·18:30)에 따라 suffdisc 계열은 위치 사전지식을 쓰므로 주장 대상이 아니다(L230).
  - 표시 이유: 사전 등록 기준으로는 기준선 대비 우위였으므로 [긍정]이다. 다만 라운드 57에 사람 지시로 주장 대상에서 빠졌다. 같은 비용 비교에서는 center@49 s4가 suffdisc@12 s4보다 앞섰다(H-W32, L228).

##### H-W12 — centre-prior rollout (`priorroll`)  [부정]
- 위치·시점: L68–71 (분석 판정 L74, 제출 L75–78, screen 판정 L81), 2026-10-30, 라운드 9~11
- selector·parent: `selectors/priorroll.py`, parent rollout. σ = √(K/π)이고 K=12/29/49에서 1.95/3.04/3.95다. σ 규칙은 분석을 본 뒤 정했다(L75).
- 주장: rollout 점수에 중앙 가우시안 사전을 곱해 top-K를 고르면, 작은 K에서는 연속성을, 큰 K에서는 rollout 순위를 살린다. 근거: center@12 student에서 읽은 rollout top-12의 kl_worst 0.603 < center 원판 0.694 (analysis_student_sufficiency_1030_173025_6f96, L69).
- 사전 등록 판정 규칙: 같은 K에서 rollout보다 승격 기준 이상 높아야 한다. K=12에서는 실질 기준이 center(56.39)를 넘는 것이다(L78). 이기면 priorrand 등으로 분해한다(L77).
- 계획한 run·분석: analysis_prior_rollout_1030_174424_16a6, screen priorroll@12·@29 s0
- 결과: 분석은 지지. rollout student 3개와 full student에서 모든 K에서 prior_s가 center·top_rollout보다 kl_worst가 낮다. 예외는 center12 student K=12(0.614 대 0.603)뿐이다(L74). screen: priorroll@12 89.07/54.89 (screen_priorroll_k12_s0_1030_175140_405f)는 center@12(56.39)와 비긴다. priorroll@29 89.82/60.15 (screen_priorroll_k29_s0_1030_175144_018d)는 rollout@29(65.41)·center@29(62.41)보다 낮아 **기각**(L81). priorroll@12의 2-seed 평균은 center와 같아(54.14 대 54.14) 닫았다(L129).

##### H-W13 — 대리 지표(kl_worst)의 표본 밖 검증  [부정]
- 위치·시점: L82–83, 2026-10-30, 라운드 11
- 주장: H-W10에서 고른 self kl_worst가 새 run의 student WGA 순위도 맞힌다.
- 사전 등록 판정 규칙: 기록 없음
- 계획한 run·분석: analysis_proxy_holdout_1030_182326_7254
- 결과: 실패. K=29에서 self kl_worst는 priorroll 0.391 < rollout 0.443 < center 0.517인데, student WGA는 rollout 65.41 > center 62.41 > priorroll 60.15다. K=12에서는 suffdisc 0.533 < priorroll 0.605 < center 0.694 < rollout 0.700이고, WGA는 suffdisc 58.65 > center 56.39 > priorroll 54.89 > rollout 45.11이다(L82). 앞으로 이 지표로 선택기를 미리 거르지 않기로 했다. 되먹임 관찰: priorroll student의 plain rollout top-K와 priorroll 선택의 겹침은 0.81~0.85이고, rollout student에서는 0.34~0.53이다(L83).

##### H-W14 — 공간 사전 계열 실패가 cutmix/mixup 때문인가  [부정]
- 위치·시점: L84–87 (실패 언급 L91), 2026-10-30, 라운드 11~12
- 주장: 학습 batch는 전부 cutmix/mixup이다. 그래서 compact한 중앙 선택은 붙여 넣은 이미지 쪽을 teacher에게서 지울 수 있다.
- 사전 등록 판정 규칙: K=29에서 cutmix/mixup kl_worst 순서가 rollout < center ≤ priorroll이면 (a)가 실패를 설명한다(L87).
- 계획한 run·분석: analysis_prior_failure_1030_182537_611c (center, priorroll, suffdisc를 self student로 잼)
- 결과: 수치는 PROPOSALS에 기록 없음. L91에 "H-W13·H-W14 실패"라고만 적혀 있다.

##### H-W15 — 지름길 상속 (full teacher가 틀린 이미지를 masked teacher가 고치는가)  [부정]
- 위치·시점: L90–94 (판정 L97), 2026-10-30, 라운드 12→13
- 주장: full teacher가 틀린 val 이미지(FW)를 masked teacher가 고쳐 맞히는 비율(fix_fw)과 위치 다양성이 student WGA를 설명한다. 지지되면 '지름길 오류 지점에서의 탈충실'을 목표로 하는 선택기를 설계한다.
- 사전 등록 판정 규칙: seed 0 run 전체에서 부호 보정 Spearman ≥ 0.8이고, K=29의 rollout > center > priorroll 순서를 맞히면 후보 축. 아니면 기각(L93).
- 계획한 run·분석: analysis_shortcut_inherit_1030_183518_f5cf (8개 방법 × K 12·29·49)
- 결과: **기각.** fix_fw Spearman 0.64. K=29 순서도 틀렸다(priorroll 40.51 > rollout 37.97 > center 36.71). 위치 다양성은 음의 상관(div_ent −0.27)이다(L97).

##### H-W16 — class-gradient-weighted rollout (`gradroll`)  [중립]
- 위치·시점: L98–102 (판정 L109, L117), final 관련 L151, L154, 2026-10-30, 라운드 13~33
- selector·parent: `gradroll`, parent rollout
- 주장: 층마다 attention을 student 자신의 예측 logit 기울기로 가중(음수 제거)해 relevance를 전파하고 teacher 입력 top-K를 고른다(Chefer et al. 2021 규칙의 적용). 근거: rollout은 K=29·49 최고, K=12에서 center에 진다. rollout masked teacher의 place 탐침은 78.38(full student, K=49)로 L9(71.35)보다 높다(L99).
- 사전 등록 판정 규칙: 같은 K에서 rollout보다 threshold 이상 높고 center·maskedkd 등도 넘어야 한다. 이기면 겹침·대체 실험·중심 거리를 본다(L102).
- 계획한 run·분석: screen gradroll@29·@12 s0. K=49는 넣지 않았다(L109).
- 결과:
  - K=29: gradroll@29 89.49/63.91 (screen_gradroll_k29_s0_1030_184255_9017). parent rollout(65.41) 대비 −1.50으로 UNPROVEN이고 비용이 더 든다(L109).
  - K=12: gradroll@12 88.16/60.90 (screen_gradroll_k12_s0_1030_184259_e2cd). rollout(45.11) 대비 WGA +15.79, center(56.39) 대비 +4.51로 **승격 후보**다(L117).
  - final s1 caveat: tome@12 대비 정확도가 두 seed 모두 threshold 이상 낮다(−0.83, −1.67). tome은 not matched(teacher 비용 2.69배)이고, total GFLOPs는 tome 12.00 < gradroll 12.81이다(L151).
  - final seed별 WGA: s3 51.88 (final_gradroll_k12_s3_1030_220958_176b), s1 63.16, s2 62.41 (L154).
  - 최종 승격·감사 판정은 이 범위에 기록 없음.
  - K에 따라 결과가 갈리므로(K=12 승격 후보, K=29 UNPROVEN) [중립]이다.

##### H-W17 — entropy-adaptive per-image budget rollout (`adaroll`)  [부정]
- 위치·시점: L110–114 (판정 L136), 2026-10-30, 라운드 15→19
- selector·parent: `adaroll`, parent rollout
- 주장: student rollout 분포의 유효 패치 수 exp(H)에 비례해 이미지별 k_i를 정한다([K/2, 2K]로 자르고 배치 평균 ≤ K). 근거: K=49에서 rollout은 WGA는 허용 오차 안(64.66 ≥ 64.22)이지만 정확도가 0.42%p 모자란다(screen_rollout_k49_s0_1030_135953_a1a9). center는 정확도 90.16으로 안이지만 WGA가 밖이다(screen_center_k49_s0_1030_135953_4476) (L111).
- 사전 등록 판정 규칙: K=49에서 rollout 대비 threshold 이상(정확도 +0.76 또는 WGA +2.45, 다른 쪽에서 지지 않음)이고, center·maskedkd·tome·grid·random보다 낮지 않을 것. 정확도 ≥ 90.08과 WGA ≥ 64.22를 동시에 만족하면 주 지표 후보다(L114).
- 계획한 run·분석: screen adaroll@49 s0
- 결과: adaroll@49 90.08/63.91 (screen_adaroll_k49_s0_1030_192757_7edc). rollout@49 대비 +0.42/−0.75로 UNPROVEN이고 WGA ≥ 64.22도 만족하지 못해 닫았다. "이미지별 예산 배분은 효과가 없다"(L136).

##### H-W18 — 작은 K에서 rollout이 무너지는 이유와 gradroll의 회복 (분해)  [중립]
- 위치·시점: L118–122 (분석 결과 L125–126, student 수준 L137, 관련 L142), 2026-10-30, 라운드 16~20
- 주장: rollout top-K가 소수 고노름/배경 토큰에 몰려서 작은 K에서 무너진다. 클래스 logit에 양의 기여를 하는 attention만 전파하면(gradroll) 그 토큰을 피한다. 근거: rollout@12 45.11 대 rollout@29 65.41, H-W5의 고노름 쏠림, gradroll@12의 회복(L119).
- 사전 등록 판정 규칙: gradroll의 hn_frac이 rollout보다 낮고, gradroll∩rollout 겹침이 K=12에서 K=29보다 낮으면 지지한다. gradroll cdist가 center(≈1.6) 수준이면 공간 배치 설명을 배제할 수 없다(L120). 대체 screen gradrep@12의 WGA가 random@12(33.83) 근처로 떨어지면 이득은 gradroll 고유 토큰에서 온다(L121).
- 계획한 run·분석: analysis_gradroll_decomp_1030_193812_07ca, screen gradrep@12 (gradroll∩maskedkd 유지 + random)
- 결과:
  - 분석: 공간 배치 설명은 배제된다(cdist 4.68 대 center 1.29). K=12에서 rollout과 덜 겹친다(0.29 대 K=29 0.50). 고노름 회피는 rollout12 student에서만 성립하고(0.049 대 0.125), gradroll12 student에서는 0.057 대 0.058이라 '고노름 회피' 부분은 지지되지 않는다. 대체 변형에서 teacher WGA는 51.88에서 25.56으로 떨어진다(L125).
  - student: gradrep@12 54.89 (screen_gradrep_k12_s0_1030_193817_c83d) 대 gradroll 60.90 → −6.01. center를 앞선 몫은 gradroll 고유 토큰에서 온다. 그러나 교집합+random도 rollout보다 9.8 높다(L137).
  - 일부는 지지, 일부는 기각이라 [중립]이다.

##### H-W19 — suffdisc 이득이 sufficiency 신호가 아니라 위치 지터에서 오는가 (`jitdisc` 대조)  [부정]
- 위치·시점: L130–133 (판정 L141–142), 2026-10-30, 라운드 18→20
- selector·parent: jitdisc (parent suffdisc, 25개 후보 위치 중 균등 무작위, student forward 없음). 방법 후보가 아니라 ROAR식 대조군이다(L133).
- 주장: suffdisc 신호는 약한데(이미지별 순위 상관 0.25~0.30) 이득은 크다(2-seed +7.14). 그러니 이득은 신호 밖 요인(원판 이동)에서 올 수 있다.
- 사전 등록 판정 규칙: jitdisc 2-seed WGA ≤ 56.6이면 이득은 sufficiency 신호에서 온다. ≥ 58.8이면 위치 지터에서 온다. 그 사이면 판정하지 않는다(L132).
- 계획한 run·분석: screen jitdisc@12 s0·s1
- 결과: jitdisc@12 2-seed 88.53/53.01 (screen_jitdisc_k12_s0_1030_195912_ead1, screen_jitdisc_k12_s1_1030_195921_48c7) ≤ 56.6 → **위치 지터 가설 기각**. suffdisc 2-seed 61.28과의 차이는 −8.27이다(L141). 이 가설이 기각되었으므로 suffdisc 쪽에는 지지 근거가 된다. 무작위 위치 다양성 자체는 K=12에서 WGA를 올리지 않는다(L142).

##### H-W20 — suffdisc 이득은 선택기와 student의 공적응에서 온다  [긍정]
- 위치·시점: L148–150 (관찰), L187–192 (등록·판정), 2026-10-30 ~ 10-31, 라운드 21~37
- 주장: suffdisc 규칙의 masked teacher WGA가 suffdisc student에서만 높다(48.12 대 다른 student 39.10~45.11, analysis_suffdisc_decomp_1030_202612_878c). e25/e50/final 값은 41.35/40.60 → 48.12다(L149). student sufficiency 순위가 학습 중 teacher 충실도 순위와 정렬된다.
- 사전 등록 판정 규칙: final에서 최악 그룹 rho가 같은 seed의 center student보다 0.05 이상 높은 seed가 4개 중 3개 이상이고, suffdisc s0~s3 평균 rho가 e25→final로 오르면 지지한다. 둘 다 아니면 AUDIT_REQUEST에서 이 설명을 빼고 기제를 미해결로 둔다(L190).
- 계획한 run·분석: analysis/suff_teacher_align.py → analysis_suff_teacher_align_1031_003305_e9b8 (suffdisc s0~s3 e25·e50·final, center s0~s3, jitdisc s0·s1)
- 결과: **지지.** 최악 그룹 rho가 같은 seed의 center student보다 +0.030/+0.052/+0.092/+0.066 높다(3/4 seed ≥ 0.05). suffdisc 평균은 e25 0.235 → final 0.315로 오른다. 전체 그룹 rho에서는 차이가 없다(L192).

##### H-W21 — gradroll@12 seed 3 WGA 하락의 원인  [중립]
- 위치·시점: L154–156 (결과 L159), 2026-10-30, 라운드 33→34
- 주장: s3의 WGA 하락(51.88, final_gradroll_k12_s3_1030_220958_176b; s1 63.16, s2 62.41)은 (a) 학습 중 선택이 무너진 것이거나 (b) student 자체가 group 2에서 약해진 것이다.
- 사전 등록 판정 규칙: s3의 gradroll masked teacher WGA가 s1·s2보다 5 이상 낮거나 grad∩maskedkd 겹침이 0.1 이상 높으면 (a), 아니면 (b)(L155)
- 계획한 run·분석: analysis_gradroll_seeds_1030_232303_4bd3
- 결과: seed 3에서는 gradroll·rollout 둘 다 masked teacher WGA가 낮고 student WGA도 낮다. gradroll∩maskedkd 겹침은 seed 사이에 같다(0.37~0.40). seed 사이 선택 일치율은 0.50~0.55다. 선택 안정화 변형은 근거가 약해 보류했다(L159). (a)/(b) 라벨은 명시되지 않아 [중립]이다.

##### H-W22 — suffdisc@12의 center 대비 이득이 seed 2·3에서도 유지되는가  [긍정]
- 위치·시점: L160–164 (결과 L178), 2026-10-30 ~ 10-31, 라운드 34→36
- 주장: screen s0 +0.58/+2.26, s1 +1.92/+12.03 (acc/WGA)의 이득이 새 seed에서도 유지된다.
- 사전 등록 판정 규칙: 세 조건 모두 필요하다. (1) 4 seed 짝지은 WGA 차이(suffdisc − center) 평균 ≥ 2.45, (2) 3/4 이상 양수, (3) 정확도 차이 평균 > −0.76. 공식 Parent check(seed 0)가 UNPROVEN이라는 사실을 함께 적고 final s1을 제출한다. 하나라도 어기면 계열을 닫는다(L163).
- 계획한 run: screen_suffdisc_k12_s2_1030_233019_98dd, screen_center_k12_s2_1030_233024_3dcf, screen_suffdisc_k12_s3_1030_233028_39ad, screen_center_k12_s3_1030_233032_bf21 (L162)
- 결과: 통과. 짝지은 차이는 acc +0.58/+1.92/+1.83/+1.08, WGA +2.26/+12.03/+12.79/+13.53이다(screen_suffdisc_k12_s{0..3}_*, screen_center_k12_s{0..3}_*). final_suffdisc_k12_s{1,2,3}를 제출했다(L178).

##### H-W23 — concept coverage (`conceptcov`, Codex 10-31 IDEA 1 채택)  [부정]
- 위치·시점: L171–175 (판정 L186), 2026-10-31, 라운드 35→37
- selector·parent: selectors/conceptcov.py, parent none, selector 0.029 GFLOPs/img. student block-6 patch feature를 부호 분리한 뒤 rank-6 NMF로 개념 지도를 만들고, 개념마다 log 체감 이득으로 K개를 탐욕적으로 고른다.
- 주장: '개념 단위 커버리지'는 '공간 퍼뜨리기'와 다르다(근거: Collins et al. ECCV 2018 DFF).
- 사전 등록 판정 규칙: seed 0 WGA가 center s0(56.39)보다 2.45 이상 높고 정확도가 88.74 −0.76 이상이면 seed 1과 분해를 한다. WGA가 rollout s0(45.11) 이하이면 계열을 닫는다. 그 사이면 seed 1 하나 더 본다(L174).
- 계획한 run: screen_conceptcov_k12_s0_1031_000621_b88e
- 결과: conceptcov@12 s0 81.82/27.07 ≤ 45.11 → **닫는다**. grid 35.34, random 33.83보다도 나쁘다(L186).

##### H-W24 — suffdisc r=1 (비용 맞춤, 후보 9개)  [부정]
- 위치·시점: L196–199 (판정 L204), 2026-10-31, 라운드 38→40
- 주장: 후보를 25개(±2)에서 9개(±1)로 줄이면 비용이 tome@12(12.00)보다 싸진다(trysel K=12: selector 1.776, total 11.864 GFLOPs/img). mean_shift가 2.03~2.06이라 이득이 줄 수 있다고 미리 적었다(L197).
- 사전 등록 판정 규칙: 2-seed WGA 평균이 같은 seed center(s0 56.39, s1 51.88)보다 2.45 이상 높고 정확도 손실이 0.76 이내면 seed 2·3을 본다. 2.45 미만이면 '이득에는 ±2 탐색 범위가 필요하다'로 기록한다(L199).
- 계획한 run: screen_suffdisc_k12_s0_1031_011600_6b15, screen_suffdisc_k12_s1_1031_011604_6add (sel_args r=1)
- 결과: 2-seed가 center 대비 WGA +1.88로 2.45에 못 미친다. '이득에는 ±2 탐색 범위가 필요하다'로 기록하고 seed 2·3은 넣지 않았다(L204). r=1 s0은 88.57/55.64, 11.8641 GFLOPs/img다(L229).

##### H-W25 — suffdisc@29 s0 (다른 K)  [부정]
- 위치·시점: L200 (판정 L209, 정정 L222), 2026-10-31, 라운드 38→41
- 주장: K=29에서도 suffdisc가 rollout@29(2-seed 89.41/64.28)·center@29(89.03/60.15)를 이긴다.
- 사전 등록 판정 규칙: 둘 다보다 WGA 2.45 이상 높으면 K=29에서도 일관, 아니면 caveat 5(K=12 한정)를 확정한다. 비용이 rollout@49(16.45)보다 커서 K=29에서는 승격하지 않는다(L200).
- 계획한 run: screen_suffdisc_k29_s0_1031_011608_3604 (total 22.62 GFLOPs/img)
- 결과: 90.16/61.65. rollout@29 대비 WGA −2.63(라운드 47에서 −3.76으로 정정, L222), center@29 대비 +1.50으로 기준 미달이다. caveat 5를 확정했다(L209). 이후 H-W28·H-W29로 다시 열렸다.

##### H-W26 — suffdisc@49 s0 (다른 K)  [부정]
- 위치·시점: L205 (판정 L213), 2026-10-31, 라운드 39→41
- 주장: K=49에서도 일관된다. 반대 예측은 "이득은 작은 K에 한정"(H-W9의 예측과 맞음)이다.
- 사전 등록 판정 규칙: rollout@49(89.66/64.66)·center@49(90.16/60.15) s0보다 WGA 2.45 이상 높으면 일관, 아니면 'K=12 한정'으로 기록한다. K=49에서는 승격하지 않는다(L205).
- 계획한 run: screen_suffdisc_k49_s0_1031_012539_2b13 (기본 r=2)
- 결과: 90.24/60.90 (31.75 GFLOPs/img). rollout@49 대비 WGA −3.76, center@49 대비 +0.75로 기준 미달이다. 'suffdisc의 이득은 K=12에 한정된다'로 기록했다(L213).

##### H-W27 — jitdisc@12 seed 2·3 (대체 실험 보강)  [긍정]
- 위치·시점: L210 (판정 L211), 2026-10-31, 라운드 41
- 주장: 이득이 sufficiency 순위에서 오는지, 원판을 중앙 밖으로 옮기는 것만으로 오는지 가린다(감사 항목 13·15). 기존 seed 0·1: jitdisc 88.16/52.63, 88.91/53.38, suffdisc 89.32/58.65, 89.91/63.91, WGA 차이 −6.02, −10.53 (L210).
- 사전 등록 판정 규칙: 4-seed 짝 비교에서 jitdisc가 suffdisc보다 WGA 평균 2.45 이상 낮고 4 seed 모두 음수이면 '이득은 sufficiency 순위에서 온다'. 아니면 '일부는 원판 이동 자체에서 온다'(L210).
- 계획한 run: screen_jitdisc_k12_s2_1031_020851_1187, screen_jitdisc_k12_s3_1031_020901_8cd5
- 결과: 지지. jitdisc s2 88.49/54.89, s3 89.41/56.39. WGA 짝 차이 −6.02/−10.53/−7.52/−12.03, 평균 −9.03, 모두 음수 → '이득은 sufficiency 순위에서 온다'(L211).

##### H-W28 — suffdisc@29 seed 1 (caveat 보강)  [중립]
- 위치·시점: L212 (판정 L216), 2026-10-31, 라운드 41→44
- 주장: H-W25가 seed 0 하나뿐이므로 seed 1로 'K=12 한정' caveat을 보강한다.
- 사전 등록 판정 규칙: center@29 s1, rollout@29 s1 두 비교 모두 WGA +2.45 이상이 아니면 caveat을 2 seed로 유지한다(L212).
- 계획한 run: screen_suffdisc_k29_s1_1031_022639_643b (비교 screen_center_k29_s1_1030_182732_85c3, screen_rollout_k29_s1_1030_182725_2086)
- 결과: **유지 조건이 깨졌다.** suffdisc@29 s1 91.74/71.43. center@29 s1(89.07/57.89) 대비 acc +2.67·WGA +13.54, rollout@29 s1(88.99/63.16) 대비 +2.75/+8.27이다. seed 0과 방향이 반대다. 2-seed 평균 90.95/66.54는 rollout 2-seed 대비 +1.54/+2.26, center 2-seed 대비 +1.92/+6.39다. 'K=12 한정'을 'K=29는 seed에 따라 엇갈려 미정'으로 바꿨다(L216). seed 0과 seed 1이 반대 방향이라 [중립]이다.

##### H-W29 — K=29 판정: suffdisc·center·rollout@29 seed 2·3  [중립]
- 위치·시점: L217 (중간 L218, center 쪽 판정 L219, rollout 쪽 판정 L222), 2026-10-31, 라운드 44~47
- 주장: H-W25·H-W28이 반대로 나왔으므로 4 seed로 K=29를 판정한다.
- 사전 등록 판정 규칙: 4-seed 짝 비교에서 suffdisc − rollout WGA 평균 ≥ +2.45이고 3/4 이상 양수면 'K=12·29에서 일관'. 평균이 ±2.45 안이면 'K=29는 rollout과 구별되지 않음', ≤ −2.45면 'K=12 한정'으로 되돌린다. center도 같은 규칙이다. K=29 final 승격은 하지 않는다(L217).
- 계획한 run: screen_suffdisc_k29_s2_1031_025411_5cac, screen_suffdisc_k29_s3_1031_025416_358a, screen_center_k29_s2_1031_025420_4cff, screen_center_k29_s3_1031_025424_fc02, screen_rollout_k29_s2_1031_025429_73a1, screen_rollout_k29_s3_1031_025433_3854
- 결과:
  - center s2 89.49/62.41, s3 89.91/60.15 (L218). suffdisc s2 90.08/63.91, s3 90.33/65.41. center 대비 WGA 차이 −0.76/+13.54/+1.50/+5.26, 평균 +4.89, 양수 3/4 → center 대비 'K=12·29에서 일관'(L219).
  - rollout s2 88.74/63.16, s3 89.24/60.90. suffdisc − rollout WGA −3.76/+8.27/+0.75/+4.51, 평균 +2.44, 양수 3/4 (acc +0.33/+2.75/+1.33/+1.08). 기준에 0.01 모자라 **'K=29는 rollout과 구별되지 않음'**(L222).
  - center 대비로는 일관, rollout 대비로는 구별되지 않아 [중립]이다.

##### H-W30 — 새 seed 4·5·6 독립 재현: suffdisc@12 vs maskedkd@12  [긍정]
- 위치·시점: L223 (결과 L224), 2026-10-31, 라운드 47→49
- 주장: 03:57 감사(codex)는 final s1~s3이 승격 전 screen과 seed가 같아 선택과 독립이 아니라고 지적했다(harness/train.py 188·207행). 그래서 쓰지 않은 seed 4·5·6에서 같은 설정(config 1, sel_args `{}`)을 다시 돌린다.
- 사전 등록 판정 규칙: 3 seed 모두 suffdisc − maskedkd acc·WGA 양수이고 WGA 평균 ≥ +2.45면 '새 seed에서 재현', 하나라도 음수면 '재현 실패'(L223)
- 계획한 run: suffdisc·maskedkd@12 screen s4·s5·s6
- 결과: **재현.** s4 +5.50 / +37.59 (screen_suffdisc_k12_s4_1031_040422_fa2a vs screen_maskedkd_k12_s4_1031_040431_c049), s5 +5.42 / +45.86 (screen_suffdisc_k12_s5_1031_040435_4e00 vs screen_maskedkd_k12_s5_1031_040439_3cc2), s6 +4.17 / +35.34 (screen_suffdisc_k12_s6_1031_040444_bb51 vs screen_maskedkd_k12_s6_1031_040448_eb48). WGA 평균 +39.60(L224).

##### H-W31 — 새 seed 기준선: suffdisc@12 vs rollout·center·tome·grid·random @12, seed 4·5·6  [중립]
- 위치·시점: L225, 2026-10-31, 라운드 49 무렵
- 주장: 3/4·4/4부 비교에도 선택과 독립인 seed가 필요하다.
- 사전 등록 판정 규칙: 기준선마다 3 seed 모두 suffdisc − 기준선 WGA 양수, WGA 평균 ≥ +2.45, acc 평균 ≥ −0.76이면 '그 기준선 대비 재현'. 아니면 '재현 실패'로 그 기준선 대비 주장을 내린다(L225).
- 계획한 run: 기준선 5개 × seed 4·5·6
- 결과: PROPOSALS L1–462에 기록 없음. 미판정이라 [중립]이다.

##### H-W32 — 같은 비용 비교: suffdisc@12 vs maskedkd@49·center@49, seed 4·5·6  [중립]
- 위치·시점: L226 (부분 결과 L228), 2026-10-31
- 주장: suffdisc@12(15.0222 GFLOPs/img)는 maskedkd@12보다 ×1.49 비싸다. 그래서 더 비싼 K=49 maskedkd·center(각 16.44·약 16.4)와 비교해 '같은 비용 이하에서 우위'인지 본다. maskedkd@49 seed 0은 89.24/51.88 (screen_maskedkd_k49_s0_1030_135953_3e16)이다.
- 사전 등록 판정 규칙: 기준선마다 3 seed 모두 WGA 양수, WGA 평균 ≥ +2.45, acc 평균 ≥ −0.76이면 '같은 비용 이하에서 우위'. 아니면 '같은 비용 우위 없음'으로 "비용 ×1.49" caveat을 유지한다. CLAIM_REFS 비교가 아니라 보조 근거다(L226).
- 계획한 run: maskedkd@49·center@49 screen s4~s6
- 결과: 최종 판정은 PROPOSALS에 기록 없음. 부분 결과(L228): center@49 s4 (screen_center_k49_s4_1031_064043_463c 90.91/64.66, 16.4588 GFLOPs/img)가 suffdisc@12 s4 (screen_suffdisc_k12_s4_1031_040422_fa2a 89.99/57.89, 15.0222)보다 앞섰다. 라운드 57에 계열이 주장 대상에서 빠졌다(L230). 최종 판정이 없어 [중립]이지만, 기록된 seed 4는 center가 앞섰다.

##### H-W33 — 주 지표 새 seed 확인: suffdisc@29 vs full@196, seed 4·5·6  [중립]
- 위치·시점: L227, (L230), 2026-10-31
- 주장: RESULTS_TABLE Primary metric에서 suffdisc의 최소 K는 29다(screen s0~s3, 90.58 ± 0.79 / 65.60 ± 4.18). 이 값도 승격 판단과 같은 seed에서 나왔으므로 새 seed로 확인한다.
- 사전 등록 판정 규칙: 3 seed 평균 suffdisc − full이 acc ≥ −0.75이고 WGA ≥ −2.45면 'K=29에서 Full KD 허용 오차 이내 재현'. 아니면 '재현 실패'로 주 지표 29를 screen s0~3 결과로만 표시한다(L227).
- 계획한 run: suffdisc@29(sel_args `{}`)·full@196 seed 4~6. H-W32 job이 빠진 뒤(대기 ≤ 8) 제출
- 결과: PROPOSALS에 기록 없음. 라운드 57에 "결과는 기록만 하고 승격·후속 등록 규칙은 적용하지 않는다"고 정했다(L230).

##### H-W34 — suffdisc 선택기 비용 축소 (`suffstride`)  [중립]
- 위치·시점: L228 (아이디어), L229 (라운드 56 등록), L230 (라운드 57), 2026-10-31
- selector·parent: selectors/suffstride.py, parent suffdisc. 탐색 범위 r=2는 그대로 두고 이동 간격만 2로 둔다(후보 {-2,0,2}² = 9개). trysel K=12 11.864 GFLOPs/img(selector 1.776)로 r=1 run과 같은 비용이다.
- 주장: H-W32 center@49 s4가 suffdisc@12 s4를 앞섰다. 그러니 비용 때문에 같은 비용에서는 이득이 사라질 수 있다. 이를 줄이는 변형이다. 아이디어 후보로 early-exit sufficiency와 탐색 빈도 축소도 적었다(L228).
- 사전 등록 판정 규칙: WGA가 center@12 s0 (screen_center_k12_s0_1030_135953_c64e 88.74/56.39)보다 +2.45 이상, acc −0.76 이상, 그리고 suffdisc@12 s0(89.32/58.65)보다 WGA가 −2.45 넘게 낮지 않으면 '비용 축소 후보'. 그때만 seed 7 이상에서 같은 비용 center(약 K=22)와 짝 비교를 등록한다. 아니면 '실패한 방향'(L229).
- 계획한 run: suffstride@12 screen seed 0 1개
- 결과: PROPOSALS에 기록 없음. 라운드 57에 suffdisc 계열이 주장 대상에서 빠져 이 규칙은 적용하지 않기로 했다(L230).

---

#### CUB-200 (H-C)

##### H-C1 — 가린 teacher가 soft label의 클래스 관계를 얼마나 보존하는가 (분석 설계)  [중립]
- 위치·시점: L233, 2026-10-31 CUB 전환 후, 라운드 57~58 무렵
- 주장: CUB는 200클래스라서 비정답 클래스 분포(dark knowledge, Hinton 2015)가 KD 이득의 원천일 수 있다. Waterbirds에서 KL이 student 순위를 잘 예측했다(analysis_proxy_validation_1030_170914_4668, Spearman 0.937)는 점이 근거다.
- 사전 등록 판정 규칙: 기록 없음 (설계만). 맞으면 student 내부 계산으로 보존량을 예측하는 토큰별 점수를 설계한다.
- 계획한 run·분석: K=98·49·25·12에서 선택기별 (i) 전체 KL, (ii) 정답 클래스를 뺀 분포의 KL, (iii) 정답 확률 차이. CUB lr sweep과 기준선 run 뒤에 낸다.
- 결과: 이 설계는 H-C1a로 구체화되었다(아래).

##### H-C1a — CUB soft label 충실도 기술 분석 (DKD 분해)  [중립]
- 위치·시점: L234–241, 2026-10-31, 라운드 58 등록 → 라운드 62 판정
- 설정: student cub_final_full_k196_s1_1030_153055_d87b(82.83), cub_final_maskedkd_k98_s1_1030_153055_cdbc(83.50), CUB val 600장. 점수 maskedkd, rollout, attnvnorm(Kobayashi 2020), gxi_top1, gxi_dark. 비교용 center·grid·random, oracle(상한, 주장 금지). K = 98·49·25·12
- 주장: 200클래스 soft label의 손실은 주로 dark knowledge(NCKD)에서 난다. 비정답 logit 기울기 점수(gxi_dark)가 그것을 더 지킨다.
- 사전 등록 판정 규칙: P1 maskedkd KL에서 NCKD가 K=49·25·12에서 절반을 넘는다. P2 K=25·12에서 gxi_dark NCKD < maskedkd(두 student 모두). 기각: P2가 두 student 모두 K=25·12 둘 다 틀리면 gxi 아이디어를 버린다. P1이 틀리면 근거를 정답 확률 보존 쪽으로 바꾼다(L235–237).
- 계획한 run·분석: analysis/cub_softlabel_fidelity.py
- 결과 (analysis_cub_softlabel_fidelity_1031_082711_df82, L239–241):
  - **P1 틀림.** NCKD 비율은 full196_s1 K=49 0.193/0.445 = 43%, K=25 25%, K=12 20%이고, maskedkd98_s1 41%/25%/19%다. 손실의 대부분은 TCKD다.
  - **P2 맞음.** gxi_dark vs maskedkd NCKD: K=25 0.312 대 0.460, 0.314 대 0.443. K=12 0.589 대 0.763, 0.613 대 0.726.
  - 단서: gxi_top1(K=25 0.308/0.296)과 rollout(0.324/0.348)도 비슷하게 낮다. 전체 KL은 rollout ≈ gxi_dark ≈ gxi_top1 < attnvnorm < maskedkd(kl_rank.json)다. oracle도 rollout보다 KL이 높다(full196 K=49 0.375 대 0.276).
  - 결정: gxi 계열은 등록하지 않는다. 더 싼 rollout이 같은 KL을 낸다(L241).
  - P1 틀림, P2 맞음이라 혼재, [중립]이다.

##### H-C2 — rollout을 넘는 TCKD 보존 점수가 있는가 (아이디어)  [중립]
- 위치·시점: L242, 2026-10-31, 라운드 62
- 주장: CUB 손실은 주로 TCKD다(예: maskedkd@25 p_true 0.374 대 full 0.801). 새 점수는 같은 비용에서 rollout보다 p_true를 더 지켜야 한다. 후보 (1) 앞쪽 일부 블록만으로 자른 rollout, (2) 시간 앙상블.
- 사전 등록 판정 규칙: 기록 없음 (규칙을 미리 커밋한 뒤 제출한다고만 적음)
- 결과: 구체 분석은 H-C2a·H-C2b·H-C2c로 이어졌다.

##### H-C2a — class-specific patch evidence (patchcam / rollcam, logit lens)  [부정]
- 위치·시점: L243–249, 2026-10-31, 라운드 63 등록 → 라운드 65 판정
- 설정: analysis/cub_tckd_scores.py. student 마지막 블록 patch 토큰을 student final norm·head에 넣어 top-1 클래스 logit을 점수로 쓴다(추가 비용 약 0.015 GFLOPs). 비교 patchcam, rollcam(log rollout + log softmax(cam)), roll6, maskedkd, rollout, random. K=98·49·25·12. student ce·full@196·maskedkd@98 (CUB final s1)
- 주장: patch가 student 예측 클래스를 얼마나 지지하는지는 정답 확률과 직접 연결된다.
- 사전 등록 판정 규칙: P1 K=25·12에서 rollcam TCKD < rollout, 전체 KL ≤ rollout, 모든 student. 기각: 어느 student든 K=25 또는 12에서 틀리면 rollcam을 등록하지 않는다. patchcam만 만족하면 "사후" 후보로 적는다(L245–246).
- 결과 (analysis_cub_tckd_scores_1031_095253_a64e, L248–249): **P1 틀림.** rollcam TCKD는 모든 student에서 rollout보다 훨씬 높다(full196_s1 K=25 3.69 대 0.56, K=12 4.18 대 2.06). patchcam은 random보다도 나쁘다(full196_s1 K=25 KL 4.83, random 3.03, rollout 0.89). 사후 기술 결과: roll6은 3개 student 모두 K=49·25·12에서 TCKD·KL이 rollout보다 낮다(예: full196_s1 K=12 TCKD 1.67 대 2.06, KL 2.22 대 2.68, p_true 0.289 대 0.233). center@25 KL은 1.38, center@12는 2.86(full196_s1)이다. 이 결과는 H-C2b로 따로 확인했다.

##### H-C2b — rollout은 어느 블록부터 곱해야 하는가 (rollout depth sweep)  [긍정]
- 위치·시점: L250–256, 2026-10-31, 라운드 65 등록·판정
- 설정: analysis/cub_rollout_depth.py. 시작 블록 s ∈ {0,3,6,8,9,10,11}, K=98·49·25·12. student ce·full@196·maskedkd@98 최종 + e25·e50 snapshot(총 9개). 위치 점검으로 중심 거리와 center@K 겹침을 잰다.
- 주장: 늦은 블록 rollout(roll6)이 teacher TCKD를 더 지키고, 그 이득은 가운데 편향이 아니다.
- 사전 등록 판정 규칙: P1 K=25·12에서 roll6 TCKD < roll0, KL ≤ roll0, 9개 student 모두. P2 K=25·12에서 roll6 KL < center@K, 최종 3개 모두. centre_overlap(roll6 − roll0) > +0.10이면 "가운데로 더 쏠린 결과일 수 있음". P1이 어디서든 틀리면 방법으로 쓰지 않는다. 맞으면 K=25·12 TCKD 평균 최저 s*를 고른다(L252–254).
- 결과 (analysis_cub_rollout_depth_1031_100143_a4b6, L256): **P1 맞음**(9개 모두). **P2 맞음**(full196_s1 K=25 0.810 대 1.379, K=12 2.225 대 2.860). centre_overlap은 −0.026~−0.067이라 roll6이 덜 가운데로 쏠린다. s=11은 maskedkd와 같다(K=25 KL 1.8228). 최종 3개의 K=25·12 TCKD 평균은 roll0 1.309, roll3 1.126, **roll6 1.092**이고, 그 뒤 roll8~11로 갈수록 커진다(U자). s*=6.

##### H-C2c — roll6의 TCKD 우위가 모든 CLAIM_REFS 대비 짝지은 CI로도 성립하는가  [중립]
- 위치·시점: L257–266, 2026-10-31, 라운드 66
- 설정: analysis/cub_lateroll_refs.py. student 3개, K=49·25·12. 기준은 roll0, roll11, grid, center, random, tome(harness/tome.py 이식), oracle. 짝지은 bootstrap 2000회.
- 주장: roll6은 위치 규칙·rollout·maskedkd·tome보다 짝지은 CI로 TCKD가 낮다.
- 사전 등록 판정 규칙: P1 K=25·12, 3 student 모두에서 roll6 − 기준(roll0·roll11·grid·center·random) TCKD CI 상한 < 0. P2 K=49 tome 대비 CI 상한 < 0. 어느 기준에서든 틀리면 그 기준을 H-C3의 위험으로 적고, K=25에서 틀리면 H-C3의 K=25 예측을 철회한다(L260–262).
- 정정: v1(analysis_cub_lateroll_refs_1031_101304_5f82)은 bootstrap index를 sin hash로 뽑아 CI가 무효였다(예: ce0_s1 K=49 center 평균 −0.204인데 CI [0.209, 0.296]). v2로 다시 냈고 규칙은 바꾸지 않았다(L264).
- 결과 (v2 analysis_cub_lateroll_refs_1031_101436_7dce, L265–266): **P1은 18칸 중 1칸이 틀렸다.** roll11·grid·center·random 대비는 모두 CI < 0이다(예: full196_s1 K=25 center 대비 −0.548 [−0.668, −0.425], grid 대비 −2.266 [−2.440, −2.088]). roll0 대비 K=12는 3개 모두 맞았다(full196_s1 −0.379 [−0.504, −0.254]). 그러나 K=25 full196_s1은 −0.066 [−0.143, +0.003]으로 0을 포함한다. **P2 맞음**: tome@49 TCKD 4.17, roll6 약 0.11. tome은 K=25·12에서도 KL 5.17로 가장 나쁘다(cost_ratio 0.986 / 1.343 / 2.693). oracle은 K=25에서 roll0보다도 TCKD가 높다(1.009, roll6 약 0.50). 그래서 headroom_closed는 무의미하다. 규칙에 따라 **H-C3의 K=25 예측을 철회**했다. 대부분 맞았지만 1칸이 틀려 [중립]이다.

##### H-C2d — TCKD 충실도가 CUB student 정확도 순서를 맞히는가 (K=12, 기준선만)  [중립]
- 위치·시점: L273–280 (판정 L285), 2026-10-31, 라운드 67→69
- 설정: CUB final tier, 100 epoch, 기준선만. rollout@12 s2·s3, maskedkd@12 s2·s3, random@12 s2. stage2_boot.sh와 겹치지 않는 seed를 골랐다(L276). 되돌아간 harness의 lr 1e-4(L280). 근거값: K=12 teacher TCKD rollout 약 2.08, maskedkd 약 3.32, random 3.59 (ce0_s1, analysis_cub_lateroll_refs_1031_101436_7dce)
- 주장: "충실도가 높으면 student 정확도가 높다"(H-C3 근거 사슬의 빠진 고리)
- 사전 등록 판정 규칙: P1 rollout − maskedkd 시드 평균(s2·s3) > 0. P2 s2에서 random@12 ≤ rollout@12. 차이가 0 이하면 고리가 약하다고 고친다. |차이| < 0.3이면 "구분 안 됨"(L278–279)
- 결과 (L285): maskedkd@12 s3 = 78.00 (cub_final_maskedkd_k12_s3_1031_103017_3c57). rollout 78.33(s2 79.00, s3 77.67) − maskedkd 78.00(s2 78.00, s3 78.00) = **+0.33 %p**로 P1은 숫자상 맞았다. 그러나 짝 차이는 s2 +1.00, s3 −0.33으로 부호가 갈리고 σ 1.35 안이다. P2도 맞았다(random 76.00 ≤ rollout 79.00). 결론은 "약한 screening 근거"다. 예측은 맞았지만 저자 스스로 불확실하다고 적어 [중립]이다.

##### H-C3 — lateroll(블록 6~11 rollout)이 CUB에서 rollout·maskedkd보다 정확도가 높은가  [부정]
- 위치·시점: L267–272 (등록·갱신), L281–284 (relock 뒤 제출·판정), 2026-10-31, 라운드 65~91
- selector·parent: selectors/lateroll.py, parent rollout. trysel: lateroll@12 총 10.075 GFLOPs/img(selector 0.076), rollout@12 10.0776 (cub_final_rollout_k12_s2_1031_102956_fadd) (L281)
- 주장: 같은 K라면 teacher 비용이 같다. H-C2b의 TCKD 우위가 정확도로 이어진다.
- 사전 등록 판정 규칙: 원래는 K=25에서 lateroll − rollout > 0, K=49 ≥ −0.3, PROMOTE 문턱 max(0.5, 2σ)였다(L270). H-C2c 뒤 주 비교를 K=12로 바꿨다("결과 뒤 변경"으로 표시, L272). relock 뒤(42906db) 기술값 K는 29·49로 바꿨다. 승격은 maskedkd보다 threshold 2.69 %p 이상, rollout·grid·center·tome보다 낮지 않음, parent보다 threshold 이상. 기각: K=12에서 lateroll ≤ rollout이면 추가 seed를 내지 않는다(L282–283).
- 막힘: 되돌아간 harness가 CUB를 2단계로 두어 처음에는 제출할 수 없었다(L271). 라운드 68 relock 뒤 제출했다.
- 계획한 run: lateroll@12·@29·@49 screen seed 0
- 결과 (L284, 라운드 91): K=12 lateroll 78.33 (screen_lateroll_k12_s0_1031_130339_f599) − rollout 78.33 (screen_rollout_k12_s0_1031_130151_9b9e) = **0.00 %p → 기각 조건**. 기술값: K=29 lateroll 81.33 (screen_lateroll_k29_s0_1031_130348_fd19) − rollout 80.83 (screen_rollout_k29_s0_1031_130150_5726) = +0.50. K=49 82.67 (screen_lateroll_k49_s0_1031_130352_adc5) − 81.67 = +1.00. maskedkd 대비는 K=12 +2.33, K=29 +2.16, K=49 +2.17로 모두 2.69 아래다. Parent check 실패. 승격하지 않고 추가 seed도 내지 않았다. (이후 주 지표가 바뀌어 H-C12에서 lateroll@49를 다시 봤다.)

##### H-C4 — CUB에서 가린 teacher KL·TCKD가 같은 K 안 student 정확도 순위를 맞히는가  [긍정]
- 위치·시점: L286–294, 2026-10-31, 라운드 69 등록 → 라운드 91 결과
- 설정: analysis/cub_proxy_validation.py. CUB screen seed 0의 maskedkd·rollout·lateroll·grid·center·random·tome × K=12·29·49 (21점). self/common student. 순열 10000번(default_rng 20261031)
- 주장: 같은 K 안에서 teacher 충실도는 student 정확도 순위를 예측한다(사람 지시 QUEUE 18:30 4번).
- 사전 등록 판정 규칙: 주 지표는 tckd_self의 K별 Spearman 평균이다. 예측: ρ ≤ −0.5, 순열 p < 0.05. ρ > −0.3이면 예측 못 함, −0.5 < ρ ≤ −0.3이면 "약한 근거"(L289–291).
- 결과 (analysis_cub_proxy_validation_1031_165024_bc29, L294): K=12 −0.618, K=29 −0.607, K=49 −0.857, **평균 −0.694, p 0.0011** → 예측이 맞았다. kl_self·common도 평균 −0.694(p 0.0006~0.0015), pooled −0.66~−0.67. 예외: tome은 TCKD가 가장 나쁜데(4.17~4.29) 정확도는 중간 이상이다(K=12 78.17, screen_tome_k12_s0_1031_130151_473d). K=12 lateroll TCKD 1.71 < rollout 2.05인데 정확도는 같다(78.33). 상위 방법끼리의 작은 차이는 설명하지 못한다고 적었다.

##### H-C5 — add-one 토큰 가치를 attention 아닌 student 신호(logit lens 등)가 더 잘 맞히는가  [부정]
- 위치·시점: L295–302, 2026-10-31, 라운드 91
- 설정: analysis/cub_token_marginal.py. common student = CUB final full-KD s1. 기준 S: lateroll top-12, 무작위 12. 후보 점수 9개(attn_last, rollout, lateroll, lens_pred, lens_conf, gradxin, tok_norm, cos_cls, center). gain_j = S에 j를 더했을 때의 TCKD 감소량. bootstrap 2000번
- 주장: 클래스 증거를 담은 토큰(lens_pred)이 teacher의 정답 확률을 되살린다.
- 사전 등록 판정 규칙: P1 무작위 기준에서 lens_pred 평균 ρ > attn_last. P2 lateroll 기준에서 lens_pred partial ρ CI > 0. 둘 다 틀리면 logit-lens 선택기는 만들지 않는다(L298–299).
- 결과 (analysis_cub_token_marginal_1031_165359_d18b, 첫 제출 _165316_c489는 bf16 변환 오류로 실패, L302): **P1·P2 모두 틀림.** lens_pred ρ −0.091 [−0.104, −0.078] < attn_last +0.058 [+0.046, +0.069]. lateroll 기준 partial −0.047 [−0.060, −0.034]. 모든 점수의 ρ가 0.1 미만이다. 무작위 기준 최고는 lateroll ρ 0.084 [0.068, 0.099], top-12 겹침 0.217(우연 ≈ 0.065)이다. cos_cls −0.082. "attention 너머의 토큰별 student 신호는 teacher 회복을 더 설명하지 못한다"고 기록했다.

##### H-C6 — add-one 가치는 이미 고른 집합과의 "새로움"으로 설명되는가  [부정]
- 위치·시점: L303–309, 2026-10-31, 라운드 91
- 설정: analysis/cub_token_novelty.py (H-C5와 같은 코드·기준). 점수 nov_last, nov_mid(블록 6), lr_x_nov
- 주장: 한계 가치는 집합에 의존한다(부분모듈성). 중복이 적은 토큰이 가치가 높다.
- 사전 등록 판정 규칙: P1 두 기준 모두에서 nov_last 또는 nov_mid 평균 ρ > lateroll. P2 lateroll 기준 partial CI > 0이고 0.05 이상. 둘 다 틀리면 새로움 기반 선택기는 만들지 않는다(L306–307).
- 결과 (analysis_cub_token_novelty_1031_165711_d835, L309): **P1·P2 모두 틀림.** 무작위 기준 nov_last 0.072 [0.057, 0.086] < lateroll 0.084. lateroll 기준 nov_last −0.020 [−0.036, −0.004] < lateroll 0.006. partial nov_last −0.016 [−0.028, −0.005], nov_mid −0.010 [−0.021, +0.001]. lr_x_nov 0.085. K=12 add-one 가치는 어떤 student 신호로도 |ρ| 0.1 넘게 설명되지 않는다.

##### H-C7 — 이미지별 K를 student 신호로 나누면 균일 K보다 TCKD가 낮아지는가  [부정]
- 위치·시점: L310–317, 2026-10-31, 라운드 91
- 설정: analysis/cub_adaptive_budget.py. common student, 토큰 순서 lateroll. 두 단계 배분: need 상위 275장에 K=49, 나머지 K=12(평균 K 28.96). need = 엔트로피, −최대확률, −집중도, −margin. oracle과 random도 넣었다.
- 주장: 같은 평균 K에서 student 신호로 예산을 나누면 TCKD가 줄어든다.
- 사전 등록 판정 규칙: P1 oracle < 균일 29 (CI < 0). P2 student 신호 중 하나 이상이 CI < 0. P2가 틀리면 이 계열 선택기는 만들지 않는다(L313–314).
- 결과 (analysis_cub_adaptive_budget_1031_170029_c9ac, L317): **P1 맞음, P2 틀림.** 균일 K=29 TCKD 0.364 대비 oracle −0.120 [−0.180, −0.060](teacher GFLOPs 2.567 대 2.565). student 신호는 엔트로피 +0.646 [+0.528, +0.758], −최대확률 +0.668, −집중도 +0.534 [+0.418, +0.653], −margin +0.694로 모두 나쁘다. random +0.611 [+0.491, +0.725]과 같은 수준이다. 신호와 이득의 |ρ| ≤ 0.10. KL로는 oracle도 +0.084 [−0.006, +0.179]. "샘플별 예산은 student 신호로는 쓸 수 있는 레버가 아니다"로 기록했다. 핵심 예측(P2)이 틀려 [부정]이다.

##### H-C8 — NCKD·top-5 누락률이 TCKD보다 정확도 순위를 더 잘 맞히고 ToMe 예외를 설명하는가  [부정]
- 위치·시점: L318–323, 2026-10-31, 라운드 91
- 설정: analysis/cub_proxy_nckd.py (H-C4와 같은 21점·검정)
- 주장: ToMe는 합치므로 클래스 관계(NCKD)를 지킬 수 있다. 근거: tome K=29 79.67 (screen_tome_k29_s0_1031_130150_b286)
- 사전 등록 판정 규칙: P1 nckd_self 평균 ρ < −0.694, p < 0.05. P2 tome이 NCKD로 각 K에서 7개 중 1~3위(L320–321)
- 결과 (analysis_cub_proxy_nckd_1031_170245_2933, L323): **P1·P2 모두 틀림.** nckd_self −0.618/−0.607/−0.857, 평균 −0.694(p 0.0016)로 TCKD와 같다. top5miss_self −0.646. tome은 NCKD로도 가장 나쁘다(3.59~3.70). top-5 누락률은 0.95~0.96이다. 맥락: CUB screen CE 80.83(RESULTS_TABLE Gate 줄, seed 0·4·5 평균), seed 0 K=12 run은 74.33~78.33으로 모두 CE보다 낮다. 다음 후보로 H-C9를 적었다.

##### H-C9 — "틀린 쪽으로 확신하는" 정도(cwrong)가 TCKD보다 정확도 순위를 잘 맞히는가  [부정]
- 위치·시점: L324–331, 2026-10-31, 라운드 92
- 설정: analysis/cub_proxy_cwrong.py (같은 21점). cwrong = 가린 teacher 최대확률 × 1[argmax 불일치], ent는 보조
- 주장: 틀렸지만 퍼진 soft label은 해가 작고, 틀렸고 확신하는 soft label은 student를 끈다. 근거: tome K=29 79.67 대 random 74.00 (screen_random_k29_s0_1031_130150_a433)
- 사전 등록 판정 규칙: P1 cwrong_self 평균 ρ < −0.694, p < 0.05. P2 tome이 cwrong으로 각 K 1~3위. P1이 틀리면 "TCKD보다 낫지 않다", P2가 틀리면 soft label 계열 대리지표는 멈춘다(L327–328).
- 결과 (analysis_cub_proxy_cwrong_1031_172236_1141, L331): **P1 틀림, P2 맞음.** cwrong_self +0.182/−0.857/−0.750, 평균 −0.475(p 0.020). tome cwrong 0.058~0.061로 K=12·29 1위, K=49 2위(lateroll 0.0545 다음)다. ent_self 평균 −0.658. tome 엔트로피 4.85(균등 ln 200 ≈ 5.30)다. 확신-오답 방향은 만들지 않았다. 주 예측(P1)이 틀려 [부정]이다.

##### H-C10 — MaskedKD top-K가 student 고노름 "sink" 토큰에 쓰여 rollout보다 충실도가 낮은가  [긍정]
- 위치·시점: L333–343, 2026-10-31, 라운드 93
- 설정: analysis/cub_sink_check.py. sink = 블록 10 출력 노름 > 이미지 median + 3×MAD. common student + seed 0 maskedkd·rollout student, K=12·29·49. closure = (TCKD_mkd − TCKD_nosink)/(TCKD_mkd − TCKD_roll). 근거: seed 0에서 rollout > maskedkd(K=49 81.67 대 80.50, K=29 80.83 대 79.17, K=12 78.33 대 76.00). Darcet et al. ICLR 2024
- 주장: 마지막 층 attention이 sink 토큰을 teacher에 넘기고, rollout은 이를 묽힌다.
- 사전 등록 판정 규칙: P1 모든 K에서 maskedkd sink 비율 > rollout이고, sink attention 몫 ≥ 0.2. P2 K 3개 중 2개 이상에서 closure ≥ 0.5이고 TCKD 차이 CI > 0. sink 평균 < 1 또는 P1 틀림이면 기각한다(L337–338).
- 결과 (analysis_cub_sink_check_1031_174301_0b30, L342–343): **P1·P2 모두 맞음.** 이미지당 sink 24.9개, attention 중 sink 몫 0.390. maskedkd sink 비율 0.573/0.471/0.384 대 rollout 0.051/0.050/0.054. closure K=12 0.902 [0.775, 1.062], K=29 0.790 [0.688, 0.892], K=49 0.600 [0.216, 0.980]. 196개 중 약 25개(13%)라 Darcet의 소수 artifact보다 넓은 집합이라고 주의를 적었다. ToMe 부수 확인: r=0 forward는 일반 forward와 같다(top-1 일치 1.000). harness 예산 r은 K=12·29에서 98, K=49에서 46이다. top-1 일치 0.005~0.008, 엔트로피 4.85~4.86이므로 top-5 누락 0.96은 버그가 아니다.

##### H-C11 — sinkfree 선택기 (MaskedKD 점수에서 고노름 토큰 제외)  [부정]
- 위치·시점: L344–355, 2026-10-31, 라운드 93 등록 → 라운드 94 결과
- selector·parent: selectors/sinkfree.py, parent maskedkd. selector 비용 0.0 GFLOPs/img(K=12 총 10.073)
- 주장: 고노름 토큰을 빼면 MaskedKD→rollout TCKD 차이의 0.60~0.90이 닫히므로 정확도도 오른다. 기대 크기는 +0.7~+2.1 %p(문턱 2.69보다 작을 수 있다고 미리 적음)다.
- 사전 등록 판정 규칙: P1 세 K 모두 sinkfree > maskedkd. P2 K=12·29에서 sinkfree ≥ rollout − 0.5. 승격은 AGENT_PROMPT 규칙을 따른다. 세 K 중 둘 이상에서 ≤ maskedkd면 계열 중단. 공간 분해 규칙: sink 평균 거리가 전체보다 0.1 이상 크고 center 겹침이 rollout보다 0.1 이상 크면 가운데 쏠림 가능성(L349–352)
- 결과 (L353–355): **P1 틀림, P2 틀림.** 기각 조건에는 걸리지 않았지만 승격·추가 seed는 하지 않았다. K=12 77.50 (screen_sinkfree_k12_s0_1031_180704_f0b3) 대 maskedkd 76.00 (+1.50), rollout 78.33. K=29 78.83 (screen_sinkfree_k29_s0_1031_180708_1cb6) 대 79.17 (−0.34), rollout 80.83. K=49 80.83 (screen_sinkfree_k49_s0_1031_180713_dba8) 대 80.50 (+0.33), rollout 81.67. 공간 분해(analysis_cub_sink_spatial_1031_180748_f303): sink 거리 0.631 대 0.582(+0.050). center@K 안 비율 sinkfree 0.227/0.401/0.475 대 rollout 0.273/0.461/0.541이라 위치 쏠림으로 설명되지 않는다. 노벨티: VLM 토큰 가지치기에 이미 같은 지적이 있다(arXiv 2604.23950, 2605.22372, 2506.08010). 이 계열은 멈췄다.

##### H-C12 — 주 지표 관점: lateroll@49가 새 seed 4·5에서도 허용 오차(81.50) 안에 드는가  [긍정]
- 위치·시점: L357–365, 2026-10-31, 라운드 95 등록 → 라운드 99 결과
- selector: selectors/lateroll.py 그대로 (parent rollout). 비용 16.4464 GFLOPs/img, rollout@49 16.4487과 같다.
- 주장: 주 지표가 "허용 오차 안 최소 K"로 바뀐 뒤 seed 0에서 98보다 작은 K에 든 에이전트 방법은 lateroll@49 하나다(82.67, screen_lateroll_k49_s0_1031_130352_adc5). K=49 기준선 seed 0·4·5 평균은 rollout 81.28, maskedkd 80.78로 문턱 밖이다.
- 사전 등록 판정 규칙: 판정은 새 seed 4·5만으로 한다. P1 seed 4·5 평균 ≥ 81.50. P2 각 seed에서 lateroll@49 > rollout@49(81.17 screen_rollout_k49_s4_1031_172246_23ee, 81.00 screen_rollout_k49_s5_1031_172253_99b6). P1이 틀리면 lateroll 계열을 완전히 멈춘다. 둘 다 맞아도 바로 승격하지 않는다(L359–362).
- 결과 (L364–365): **P1·P2 모두 맞음.** seed 4 = 81.67 (screen_lateroll_k49_s4_1031_184753_4b41), seed 5 = 82.00 (screen_lateroll_k49_s5_1031_184758_5d9f). 평균 81.83. rollout 대비 +0.50·+1.00. seed 0·4·5 평균 82.11 ± 0.51이고, RESULTS_TABLE Primary metric claim-grade 줄에 lateroll@69541b 49.0 (3 seeds)로 올라갔다. rollout 대비 짝 차이 평균 +0.83, maskedkd 대비 +1.33. Parent check(+1.00 < 2.69)는 UNPROVEN이라 승격하지 않았다.

##### H-C13 — full rollout은 앞쪽 블록에서 이미지 무관 고정 패턴을 끌어오는가  [부정]
- 위치·시점: L366–373, 2026-10-31, 라운드 99
- 설정: analysis/cub_rollout_fixed.py. common student + K=49 screen student 6개. roll0/roll6/early(0~5), fixed@K = roll0 평균 지도 top-K. bootstrap 2000번
- 주장: 앞쪽 블록 attention은 위치·이웃 섞기라서 곱하면 고정 패턴이 섞인다. lateroll은 그것을 덜어낸다.
- 사전 등록 판정 규칙: P1 세 K 모두 겹침(roll0, fixed) − 겹침(roll6, fixed) ≥ 0.05이고 겹침(early) ≥ 겹침(roll0). P2 K=29·49에서 Spearman(d_tckd, d_ov) ≥ 0.1, CI 하단 > 0. P1이 틀리면 메커니즘은 미해결이다(L369–370).
- 결과 (analysis_cub_rollout_fixed_1031_193620_442e, L373): **P1·P2 모두 틀림.** 겹침 차 0.046·0.032·0.024. early 0.245·0.383·0.469 < roll0 0.287·0.463·0.543. Spearman K=29 0.076 [−0.008, 0.159], K=49 −0.004 [−0.087, 0.080]. 기술값: d_tckd(roll0 − roll6) K=12 0.379 [0.256, 0.503], K=29 0.067 [0.012, 0.123], K=49 0.039 [0.007, 0.074]. early TCKD 2.46·0.68·0.21. fixed@K TCKD K=12 2.17(roll0 2.06), K=29·49 0.80·0.32.

##### H-C14 — teacher 지도를 "거르기"로 쓰면 student 점수만 쓸 때보다 나은가 (TrustMask)  [부정]
- 위치·시점: L374–386 (분석·규칙), L397 (단 1개 run 결과), 2026-10-31 ~ 11-01, 라운드 100~110
- 설정: analysis/cub_teacher_filter.py (QUEUE 20:40 TrustMask 지시). common student e25·e50·final, K=98·49·29·12. 조건 s_roll0, s_roll6, t_pick(teacher top-K), f_roll0·f_roll6(teacher 상위 ceil(1.5K) 안에서 student 상위 K), fa_roll6(이미지별 개수), random. 근거로 Son et al. ECCV 2024, 사람의 TrustMask(Waterbirds), Allen-Zhu & Li ICLR 2023을 들었다.
- 주장: 거르기("teacher가 증거로 쓰는 영역" ∩ "student가 보는 토큰")가 낫고, 그 이득은 작은 K·학습 초반에서 나타난다.
- 사전 등록 판정 규칙: P1 final K=12·29에서 TCKD(f_roll6) − TCKD(s_roll6) CI 위 끝 < 0, 그리고 K=12에서 더 음수. P2 epoch 25 K=29의 이득이 final보다 크다. P3 K=29 fa_roll6 − f_roll6 CI < 0. screen run 규칙 (a)/(b)/(c): 둘 다 틀리면 기본형 1개를 "분석 근거 없는 지시 시험"으로 낸다. 기각: lateroll@29(81.33)·teacher_topk@29 중 높은 쪽 이하이면 끝낸다. 81.50을 넘고 두 기준선보다 높을 때만 이어 간다. TrustMask screen은 1개로 끝낸다(L377–383).
- 결과:
  - 분석 (analysis_cub_teacher_filter_1031_202037_032d, L385): **P1·P3 틀림. P2는 등록 조건(CI 위 끝 < 0)으로 틀림.** f_roll6 − s_roll6: K=98 0.0005 [−0.0044, 0.0061], K=49 0.109 [0.066, 0.157], K=29 0.404 [0.309, 0.506], K=12 0.869 [0.720, 1.025]로, 거르기는 K가 작을수록 더 나쁘다. epoch 25 K=29는 0.367 [0.277, 0.458]. P3 0.063 [−0.007, 0.130]. t_pick K=29 1.071 vs s_roll6 0.363. 겹침 K=98 0.65 → K=12 0.29. 규칙 (c)를 적용했다(L386).
  - run (L397): trustfilt@29 s0 = 81.83 (screen_trustfilt_k29_s0_1101_052028_1577, 총 13.3425 GFLOPs/img, 선택기 0.4289 중 teacher 캐시 0.3524). lateroll@29 81.33, teacher_topk@29 80.50 (screen_teacher_topk_k29_s0_1031_202120_8e2b, 13.3554)보다 높고 81.50을 넘어 기각 조건에 걸리지 않았다. lateroll 대비 +0.50이라 승격하지 않고 H-C16으로 이어 갔다. 분석 예측과 반대다.
  - 분석 가설은 기각, seed 0 run은 통과였지만 H-C16에서 잡음으로 판정되어 [부정]이다.

##### H-C15 — full rollout 지도가 번져 상위 K가 큰 덩어리로 뭉쳐 TCKD가 나쁜가  [부정]
- 위치·시점: L387–396, 2026-10-31 ~ 11-01, 라운드 102 등록 → 라운드 110 결과
- 설정: analysis/cub_rollout_cluster.py. common student final(판정)·epoch 50. comps(4-연결 성분 수), spread, tmass, autocorr. 인과 대조 roll0_nms·roll6_nms. 스케줄러가 꺼져 있고 대기 11개라 제출이 미뤄졌다(L394).
- 주장: 앞쪽 블록 섞기 → 지도 번짐 → 뭉친 선택 → 여러 부분(view)을 덜 덮음 → TCKD 손해(Allen-Zhu & Li ICLR 2023)
- 사전 등록 판정 규칙: P1 autocorr 차 CI 하단 > 0, K=29·49 comps(roll6) − comps(roll0) CI 하단 > 0. P2 Spearman(d_tckd, d_comps) ≥ 0.1, CI > 0. P3 roll0_nms가 TCKD를 줄이고 차이의 50% 이상을 회복한다. P1 맞고 P3 틀리면 "뭉침은 있지만 원인이 아니다"(L390–391)
- 결과 (analysis_cub_rollout_cluster_1101_052312_4f10, L395–396): **P1 맞음, P2·P3 틀림.** autocorr 차 0.065 [0.061, 0.070]. comps 차 K=29 0.63 [0.43, 0.84], K=49 1.13 [0.87, 1.41]. Spearman K=29 −0.020 [−0.100, 0.069], K=49 0.013 [−0.063, 0.102]. roll0_nms − roll0: K=29 +0.386 [0.293, 0.485], K=49 +0.213 [0.149, 0.285]. roll6_nms − roll6: +0.406, +0.243. 결론은 "뭉침은 있지만 충실도 손해의 원인이 아니다"이고, 이웃 억제 방향은 만들지 않았다. 기술값: K=12 TCKD roll0 2.057, roll6 1.678, roll0_nms 2.408. tmass K=29 0.194 대 0.211.

##### H-C16 — trustfilt@29의 seed 0 결과가 새 seed에서 재현되는가  [부정]
- 위치·시점: L399–405, 2026-11-01, 라운드 110 등록 → 라운드 112 결과
- 설정: trustfilt@29 소스 그대로, screen seed 4·5. 비교 rollout@29 (81.33·80.67), maskedkd@29 (79.67·80.17)
- 주장: seed 0의 81.83은 재현된다. 메커니즘 근거는 없고 재현 확인만 한다(L400).
- 사전 등록 판정 규칙: P1 seed 4·5 평균 ≥ 81.50. P2 각 seed > rollout@29. P3 seed 0·4·5 평균 > lateroll·teacher_topk 평균. P1이 틀리면 "seed 0은 잡음"으로 보고 TrustMask 계열을 끝낸다(L402–403).
- 결과 (L405): **P1·P2 틀림.** s4 = 81.33 (screen_trustfilt_k29_s4_1101_054136_636e), s5 = 80.83 (screen_trustfilt_k29_s5_1101_054141_7ad5). 평균 81.08 < 81.50. s4는 rollout과 같다. seed 0·4·5 평균 81.33 vs rollout 80.94. "seed 0 결과는 잡음이었다", TrustMask 계열을 끝냈다.

##### H-C17 — 확률적 top-K(Gumbel)의 epoch 평균 KD 목표가 full teacher에 더 가까운가  [부정]
- 위치·시점: L407–416, 2026-11-01, 라운드 112 등록 → 라운드 115 결과
- 설정: analysis/cub_mask_average.py. common student final·e50. K=49·29·12. det(lateroll top-K), g0.5·g1·g2(M=16), random. bias = KL(full ‖ 표본 평균), single = 표본별 KL 평균. default_rng 20261101
- 주장: τ=1에서 KD 기울기는 teacher 확률에 선형이므로(Hinton 2015), student는 여러 epoch 동안 가린 teacher 확률의 평균을 따라간다. 확률적 추출은 결정적 top-K의 편향을 줄인다.
- 사전 등록 판정 규칙: P1 final K=29·12에서 bias_kl(g1) − KL(det) CI 위 끝 < 0. P2 K=12에서 K=49보다 더 음수. P3 K=29 bias_kl(random) − KL(det) CI 하단 > 0. P1이 틀리면 방향을 끝낸다. τ는 결과를 보고 고르지 않는다(L412–413).
- 재제출: analysis_cub_mask_average_1101_061802_efa4는 AttributeError로 실패했다(`_roll6`이 None 포함 목록 전체를 읽음). 한 줄만 고쳤다(L415).
- 결과 (analysis_cub_mask_average_1101_064019_340d, L416): **P1·P2 틀림, P3 맞음.** g1 − det: K=49 −0.088 [−0.116, −0.061], K=29 −0.082 [−0.146, −0.022], K=12 +0.139 [0.018, 0.263]. random@29 +1.129 [1.019, 1.252]. single g1 K=29 +0.247, K=12 +1.009. τ=0.5는 세 K 모두 det보다 낮다(K=12 −0.330 [−0.428, −0.233]). 그러나 사전 등록대로 τ=0.5 선택기는 만들지 않았다.

##### H-C18 — lateroll 승격 전 분해 (MaskedKD·rollout과 다른 토큰이 충실도를 만드는가, 가운데 쏠림)  [중립]
- 위치·시점: L417–423, 2026-11-01, 라운드 116
- 설정: analysis/cub_lateroll_decomp.py. lateroll screen student 6개(K=29·49 × seed 0·4·5) + K=29 s0 e25·e50. 조건 L, R, M, C, G, U, swapM_rand, swapM_grid, swapR_rand. 근거: lateroll은 K=29(82.00)·K=49(82.11) 모두 허용 오차 안이고, rollout 대비 짝 차이 6개가 모두 양수다(K=49 +1.00·+0.50·+1.00, K=29 +0.50·+1.00·+1.67) (L418).
- 주장: lateroll 고유 토큰이 teacher 충실도를 만들고, 가운데 쏠림 때문이 아니다.
- 사전 등록 판정 규칙: K=29 final 3개 모두에서 P1 |L∩M|/K ≤ 0.6. P2 swapM_rand − L CI 하단 > 0. P3 swapR_rand − L과 R − L 둘 다 CI 하단 > 0. P4 가운데 거리 L − R ≥ 0. P3가 틀리면 rollout 대비 메커니즘을 주장하지 않는다. 이 분석은 승격을 결정하지 않는다(L420–421).
- 결과 (analysis_cub_lateroll_decomp_1101_070348_b793, L423): **P1·P2·P4 맞음, P3 틀림.** |L∩M|/K 0.413·0.424·0.481, |L∩R|/K 0.738·0.735·0.738. swapM_rand − L +0.521 [0.418, 0.624]·+0.481 [0.386, 0.579]·+0.309 [0.235, 0.389]. swapM_grid s0 +0.513 [0.405, 0.619]. R − L +0.080 [0.031, 0.128]·+0.074 [0.025, 0.128]·+0.066 [0.013, 0.125]. swapR_rand − L +0.030 [−0.019, 0.081]·+0.033 [−0.017, 0.085]·+0.015 [−0.032, 0.063]. 가운데 거리 L − R +0.053·+0.095·+0.058 패치. center@29 대비 TCKD s0 +0.466 [0.361, 0.583]. "블록 6~11 규칙의 효과는 토큰 수준에서 보이지 않는다", rollout 대비 메커니즘은 주장하지 않는다. 예측이 일부 맞고 일부 틀려 [중립]이다.

##### H-C19 — rollout만 고르는 토큰(R∖L)은 random 토큰보다 나쁜가  [부정]
- 위치·시점: L425–431, 2026-11-01, 라운드 117 등록 → 라운드 118 결과
- 설정: analysis/cub_rollout_only.py. H-C18과 같은 student 6개. 조건 L, R, swapRL_rand, swapLR_rand
- 주장: rollout과 lateroll의 차이는 "rollout이 앞쪽 블록 때문에 나쁜 토큰을 넣는다"는 데서 온다.
- 사전 등록 판정 규칙: K=29 3개 모두에서 P1 swapRL_rand − R CI 위 끝 < 0. P2 R∖L의 앞쪽 rollout 순위 평균 < 뒤쪽. P1이 틀리면 "R − L 차이는 조합 효과이거나 잡음"으로 보고 이 방향을 끝낸다(L428–429).
- 결과 (analysis_cub_rollout_only_1101_071727_7bcc, L431): **P1 틀림, P2 맞음 → 기각.** K=29 swapRL_rand − R: s0 −0.012 [−0.062, 0.040], s4 −0.015 [−0.062, 0.036], s5 −0.022 [−0.076, 0.032]. R∖L은 이미지당 약 7.6개. 앞쪽 순위 19.6~20.1 < 뒤쪽 48.9~49.2(정의상 거의 자명하다고 적음). K=49는 −0.010·−0.023·−0.011이고, s4만 CI [−0.041, −0.006]이 0 아래다.

##### H-C20 — CLS 가중 NMF 개념 덮기(CC)가 lateroll보다 TCKD가 낮은가 (Codex 11-01 IDEA 2 다듬음)  [부정]
- 위치·시점: L432–438, 2026-11-01, 라운드 122 등록 → 라운드 123 판정
- 설정: analysis/cub_concept_cover.py. lateroll K=29 student 3개(판정), common student K=12·29·49(기술값). 조건 L, CC, CCu, CW, U. NMF rank 6, 15회, default_rng 1101. 사전 판단으로 "P1은 틀릴 가능성이 높다"고 적었다(L434).
- 주장: multi-view 가설(Allen-Zhu & Li ICLR 2023). H-W23·H-C6·H-C15와 달리 CLS 관련도 가중과 집합 수준의 개념 덮기를 쓴다.
- 사전 등록 판정 규칙: P1 CC − L CI 상한 < 0(3개 모두). P2 CC − CW CI 상한 < 0. P3 U − L CI 하한 > 0. P1이 틀리면 개념 덮기 선택기는 CUB에서도 만들지 않는다(L436–437).
- 결과 (analysis_cub_concept_cover_1101_085134_5a45, L438): **P1 틀림, P2 맞음, P3 맞음 → 기각.** CC − L +3.372 [3.190, 3.557]·+3.359 [3.151, 3.551]·+3.345 [3.141, 3.532]. random(U − L +1.70)보다도 나쁘다. CC − CW −0.116·−0.098·−0.084(쓰지 않음). CC∩L 겹침 0.040~0.042(우연 0.148). H-W23과 함께 계열을 끝냈다.

##### H-C21 — lateroll이 K=20에서도 screen 허용 오차(81.50) 안에 드는가  [중립]
- 위치·시점: L440–446, 2026-11-01, 라운드 126 등록 → 라운드 128 판정
- 설정: CUB screen seed 0, K=20. lateroll(lateroll@69541b, 소스 그대로)과 builtin maskedkd·rollout·random. val_acc_last
- 주장: K=29(82.00)는 안이고 K=12(78.33)는 밖이다. 그 사이 곡선을 채운다(STUCK 판단 재료).
- 사전 등록 판정 규칙: P1 lateroll@20 s0 < 81.50(보간 ≈ 79.8). P2 lateroll@20 ≥ rollout@20. P1이 맞으면 최소 K는 29이고 더 훑지 않는다. P1이 틀리면 seed 4·5를 내서 3 seed 평균으로만 판단한다(L443–444).
- 결과 (L446): **P1 틀림(안에 듦), P2 맞음.** lateroll@20 82.00 (screen_lateroll_k20_s0_1101_100242_f95e). rollout@20 79.83 (screen_rollout_k20_s0_1101_100255_f59b), maskedkd@20 78.00 (screen_maskedkd_k20_s0_1101_100251_336a), random@20 73.33 (screen_random_k20_s0_1101_100259_6430). 사람 지시(QUEUE 2026-11-01)로 rollout 변형 탐색을 멈추고 lateroll을 "가장 강한 고정 K 기준선"(K=29 final)으로 정했으므로 seed 4·5는 내지 않았다. seed 1개라 주 지표에 쓰지 않는다. seed 0에서는 좋게 나왔지만 후속이 미실행이라 [중립]이다.

---

#### 라운드 메모 (가설 id 없는 부분)

- **라운드 1 부속 (L12, 2026-10-30)** [중립]: 이전 설정의 초안 selectors(attnwin, gradattn, toknorm)는 근거가 archive/20261030_0235의 분석 id다. Waterbirds에서 근거를 다시 세우기 전에는 제출하지 않기로 했다.
- **라운드 2 (L15–16, 2026-10-30)** [중립]: 근거 분석 id가 analysis_group_fidelity_1030_143842_1ea0으로 바뀌었다(mkd49 student 추가). 단일 seed 관찰: K=49에서 maskedkd WGA 51.88 vs rollout 64.66 vs Full(seed0) 65.41 (screen_maskedkd_k49_s0_1030_135953_3e16, screen_rollout_k49_s0_1030_135953_a1a9, screen_full_k196_s0_1030_123806_2c89). K=49를 공략 후보로 정했다. 선행 검색(스니펫 수준) 결과, 'teacher 입력 토큰 선택 × 그룹 강건성'을 직접 다룬 논문은 찾지 못했다. 가장 가까운 것은 arXiv 2509.04009다.
- **라운드 3 (L22, 2026-10-30)** [중립]: center@49 90.16/60.15 (screen_center_k49_s0_1030_135953_4476)가 MaskedKD@49 89.24/51.88보다 강하다. cdist는 L9 4.01, center 2.64, L11 4.67이다. midattn 분해 변형(parent=midattn)을 계획했다.
- **라운드 4 경계 (L28)** [중립]: rollout@29 89.82/65.41은 이미 Full KD WGA와 같다. midattn이 이기려면 정확도나 K=12에서 차이를 내야 한다. K=12에서 L9 > rollout은 5개 student 모두에서 성립했다(analysis_group_fidelity_1030_144455_654a).
- **라운드 5 다음 후보 (L33)** [중립]: L9·rollout 순위 합, 학습 진행에 따른 층 전환(midattn WGA의 후반 하락 근거). parent check가 필요하다고 적었다.
- **라운드 7 다음 후보 (L52–55)** [중립]: (a) 확신 오답이 원인이면 student attention 엔트로피로 샘플별 K를 정한다. (b) 되먹임이 원인이면 덜 바뀌는 신호(rollout) 또는 ctx.progress 혼합을 쓴다.
- **라운드 14 (L105–106, 2026-10-30)** [중립]: K=29 seed 1 재현은 rollout 63.16 > priorroll 60.90 > center 57.89 (screen_*_k29_s1_*)다. rollout 우위와 대리 지표(H-W13~15)의 실패가 재현됐다. 새 가설은 세우지 않았다. 미해결 질문은 '왜 full teacher에 덜 충실한 rollout이 K=29·49에서 WGA가 높은가'다. K=12 seed 1 재현(center, suffdisc, priorroll)을 넣었다.
- **라운드 17 다음 확인 (L126)** [중립]: gradroll 고유 토큰이 객체 위인지 Chefer relevance나 oracle 겹침으로 보기로 했다(분석 전용). gradroll이 학습 초반(e25 teacher WGA 28.57)에 나쁜 이유도 보기로 했다.
- **라운드 19 다음 분석 후보 (L138)** [중립]: final seed 1 뒤에 gradroll 고유 토큰의 객체 위 여부와 gradrep 잔여 이득의 '위치 다양성' 설명을 보기로 했다(예측 지표는 학습 중 선택 위치 엔트로피).
- **라운드 21 (L151)** [중립]: gradroll final s1 caveat (H-W16 블록에 합침).
- **라운드 36 문헌 (L183)** [중립]: student sufficiency로 KD teacher 입력 영역을 고르는 선행은 찾지 못했다. 가장 가까운 것은 arXiv 2411.17046, arXiv 2107.01378이다.
- **라운드 38 (L195)** [긍정]: suffdisc@12 final이 라운드 36의 읽기를 충족해 AUDIT_REQUEST를 썼다(H-W11 블록에 합침).
- **라운드 57 (L230, 2026-10-31)** [중립]: QUEUE(2026-10-31 17:30·18:30)에 따라 suffdisc 계열(suffdisc, suffstride)은 위치 사전지식을 쓰므로 주장 대상이 아니다. H-W33·H-W34 결과는 기록만 한다.
- **CUB 전환 (L232)** [중립]: "1단계 CUB-200-2011 (2026-10-31 전환 후)" 절이 시작된다.
- **라운드 92 기준선 잡음 seed (L332, 2026-10-31)** [중립]: CUB screen rollout@49·maskedkd@49 seed 4·5를 냈다(harness builtin, 가설 아님). 이유: 주 지표 문턱 81.50(허용 오차 0.67 %p)에서 seed 0 rollout@49 81.67 (screen_rollout_k49_s0_1031_130150_674d)은 겨우 안이고, maskedkd@49 80.50 (screen_maskedkd_k49_s0_1031_130150_e26e)은 밖이다. seed 1·2·3은 쓰지 않는다.
- **라운드 94 기준선 잡음 seed (L356, 2026-10-31)** [중립]: CUB screen rollout@29·maskedkd@29 seed 4·5를 냈다. seed 0에서 rollout 80.83 대 maskedkd 79.17로 차이가 있는 K이고, 다음 방법을 seed 3개 평균으로 판정하기 위해서다.
- **라운드 110 (L397)** [중립]: H-C14 단 1개 run(trustfilt@29 s0 81.83) 결과 (H-C14 블록에 합침).
- **이미지별 teacher 토큰 예산 절 — 선행연구 경계 (L452–461, 2026-11-01, QUEUE 2026-11-01 연구 질문 전환 후)** [중립]: Dynamic KD(EMNLP 2021, 샘플 단위 전부/없음, 기준선 `dynkd`), Masters(arXiv 2512.22238, 학습 단계별 비율, `kd_sched`), SBAM(ECCV 2024, saliency 비율, `sal_ratio`), EGAD(arXiv 2605.01732)·EA-KD(손실 가중, `ent_weight`), EGKD(설명 일치를 손실로 씀)와의 차이를 적었다. 이전 결과로 H-C7(oracle만 균일 K=29보다 TCKD −0.120 [−0.180, −0.060], student 신호는 random 수준, KL로는 oracle도 +0.084 [−0.006, +0.179])과 H-W17 adaroll 실패를 들어 사전 기대를 "H2 실패" 쪽으로 적었다. 이번 0단계가 다른 점은 (1) K=0 포함, (2) label 없는 KD 기울기 오차, (3) 연속 배분과 attribution 일치도 신호다. 실제 등록(H-C22)은 L463부터라 이 범위 밖이다.

### 2.2 L463–L852: 이미지별 teacher 예산(H-C22–C33)·Aircraft 이전(H-A1–A24)
#### 개요
- 범위: PROPOSALS.md L463–L848 (Codex 절 L567–L570, L849–L852 제외). 라운드 128~246, run id 날짜 표기 1101~1103. 가설 블록 36개: H-C22~H-C33(12개), H-A1~H-A24(24개).
- 국면 1 (H-C22~H-C29, CUB screen): "이미지별 teacher 토큰 예산". 오프라인 0단계(H-C22)에서 H1 거짓으로 연속 배분 방향은 종료됐고, 그 뒤 전부/없음(rand_dyn) 집중이 작은 예산(K=12·29)에서 고정 K MaskedKD보다 높지만 CE 수준에 머문다는 것, 해석·학습 상태 신호로 이미지를 골라도 무작위보다 낫지 않다는 것(H-C24), K=98에서는 고정 K가 낫다는 것(H-C25·H-C27)을 기록했다.
- 국면 2 (H-C30~H-C33): CUB 효율 곡선 칸 채우기(K=98 screen, K=49·12 final, CE final). final에서 lateroll@29의 같은 총비용 비교(G2, maskedkd@49 대비 ≥ 0)는 예측이 틀려 FLOPs 주장을 하지 않기로 했다(H-C31).
- 국면 3 (H-A1~H-A19): 학습 run 없는 GPU 분석 위주. Aircraft 대리 지표(TCKD) 재현, 충실도-정확도 연결의 한계(H-A2·H-A3), Aircraft 충실도 손실은 student 점수 마스크에서 온다(H-A6~H-A11), lateroll 신호·결과 우위의 이미지별 고리(H-A14·H-A17·H-A18), 실제 GPU 시간은 GFLOPs 이득보다 작다(H-A15·H-A16).
- 국면 4 (H-A20~H-A24, Aircraft final): lateroll@29의 Aircraft 이전은 maskedkd 대비 불확실, rollout 대비 "CUB 특화"(H-A20). K=12 KD는 CE보다 나쁘고(H-A22), K=29 rollout = CE, K=49 rollout은 CE보다 높은 경향이나 불확실(H-A24).

#### 가설별 기록

##### H-C22 — 이미지별 teacher 토큰 예산 0단계 생사 판정(오프라인 G(K))  [부정]
- 위치·시점: PROPOSALS.md L463–L483, 라운드 128 등록 → 라운드 130 판정. 날짜는 절 제목 "QUEUE 2026-11-01 연구 질문 전환 후"(L452), analysis id 1101 → 2026-11-01.
- 데이터셋·설정 / 파일: CUB val 600장, 분석 스크립트 analysis/cub_budget_gonogo.py. student 5개 = lateroll@29 s0 (screen_lateroll_k29_s0_1031_130348_fd19)의 e25·e50·최종, maskedkd@29 s0 (screen_maskedkd_k29_s0_1031_130150_1393)의 e50·최종 (L465).
- 주장(가설): 이미지마다 필요한 teacher 토큰 수가 달라서, 평균 K를 유지한 채 이미지별로 K를 다르게 배분하면 KD 신호 오차 G(K) = ‖p_T − q_K‖₂ 가 줄어든다. 해석 신호(align·spread·sal_last·drift)나 비해석 신호(kd29·ent)로 그 배분을 정할 수 있다 (L464–L470).
- 사전 등록 판정 규칙: H1 = 이미지별 필요량 K*의 q25 ≤ 12 이고 q75 ≥ 49 인 student가 5개 중 3개 이상(예측 참). H3 = oracle_cont − 고정29 평균 G 차이 CI 상한 < 0 이고 상대 감소 ≥ 10%인 student 3개 이상(예측 참). H2 = 신호 하나가 lin/aon 형태로 고정29보다 CI 상한 < 0인 student 3개 이상(예측: 해석·비해석 모두 실패). H4(멘토, 기술) = 일치도 5분위 뒤집힌 U자. 규칙: H1 거짓 또는 H3 거짓이면 방향 종료 (L472–L476).
- 계획한 run·분석: K 격자 {0, 6, 12, 20, 29, 40, 49, 64, 80, 98, 128, 196}, 평균 K = 29(주)·49(보조), 배분 (a)~(f), 짝지은 이미지 bootstrap 2000번, numpy default_rng(20261101) (L465, L470).
- 결과: analysis_cub_budget_gonogo_1101_104255_4a16, 라운드 130 — H1 거짓(0/5), H3 참(5/5) → 사전 등록 규칙대로 방향 종료 (L478).
  - H1: 5개 모두 K* 분위수 [0, 0, 0, 0, 49~64], q75 = 0. 76~77% 이미지에서 G(0) = 0.250이 고정 K=29 평균 G(0.300~0.329)보다 작음. 가린 teacher가 라벨보다 full teacher에서 먼 이미지 비율 K=29 61~64%, K=49 39~42%, K=98 9~11% (L479).
  - H3: oracle_cont − 고정29 = −0.269 ~ −0.299 (상대 −90%). 그러나 random_aon도 고정29보다 나음(−0.083 ~ −0.112, 5/5). oracle_cont − oracle_aon = −0.044 ~ −0.046. K=49에서는 random_aon이 고정49보다 나쁘거나 같음(+0.019 ~ +0.025) (L480).
  - H2: aon 형태는 random 포함 모든 신호가 "통과"(5/5)라 정보 아님. lin 형태는 모든 신호가 고정29보다 나쁨(+0.069 ~ +0.099). 오라클 K와 Spearman: ent 0.41~0.55, kd29 0.37~0.44, sal_last 0.09~0.19, spread 0.02~0.07, align 0.02~0.06, drift −0.04~0.00, random 0.00~0.05. align_lin − kd29_lin 5개 모두 CI가 0 포함 → 불확실; K=49에서는 CI 하한 > 0 (+0.054 ~ +0.072) (L481).
  - H4: 뒤집힌 U자 아님. 5분위 KD 이득 [0.83, 0.00, 2.29, 2.08, 1.67]%p, Spearman 0.08 (L482).
  - 기술: CUB screen seed 0·4·5 CE 80.83, maskedkd@29 79.67, rollout@29 80.94, lateroll@29 82.00, Full 82.17 (L483).

##### H-C23 — 전부/없음 집중(rand_dyn·dynkd)을 학습 정확도로 확인  [긍정]
(주 예측 P1·P3 참. P2(dynkd > rand_dyn)는 거짓이고, rand_dyn은 CE와 비슷한 수준이다.)
- 위치·시점: L485–L499, 라운드 138 등록(사람 지시 QUEUE 2026-11-01 22:40), 라운드 150(P1·P2), 153(P3), 154(P2 K=12), 156(기준선 보충) 판정.
- 데이터셋·설정: CUB screen, harness builtin 기준선 `dynkd`·`rand_dyn` (새 선택기 아님). batch 128에서 m = int(29·128 // 196) = 18장만 teacher 전체, 나머지 CE (L487).
- 주장(가설): 무작위로 소수 이미지에 teacher 전체를 몰아주는 것(rand_dyn)이 고정 K MaskedKD보다 낫다; 엔트로피로 고르면(dynkd) 더 낫다.
- 사전 등록 판정 규칙: P1 rand_dyn 3-seed 평균 > maskedkd@29 이고 짝 2/3 이상(예측 참). P2 dynkd > rand_dyn 같은 규칙(예측 참), 차이가 0.17~0.33 %p면 불확실. P3(P1 참일 때만) K=12에서 (rand_dyn − maskedkd) 평균 차이 > K=29의 차이. P1 틀리면 방향 닫음 (L489–L493).
- 계획한 run·분석: K=29 seed 0·4·5 × {dynkd, rand_dyn} 6 job; P3용 K=12 8 job (L495); 기준선 보충 rollout@12·lateroll@12 seed 4·5 4 job (L496).
- 결과:
  - P1 참: rand_dyn 81.00 (80.83·80.33·81.83) > maskedkd@29 79.67, 짝 +1.67·+0.67·+1.67 (L495).
  - P2 거짓: dynkd 80.78 (80.33·80.67·81.33) < rand_dyn, 짝 1/3, 불확실 (L495). K=12 기술값: dynkd@12 80.78 − rand_dyn@12 80.89 = −0.11 (screen_dynkd_k12_s5_1101_163746_4a1a = 81.50) (L498).
  - 기술값: rand_dyn − CE +0.17 → 이득은 "나쁜 가린 teacher를 뺀 것" (L495).
  - P3 참: K=12 rand_dyn 80.89 (screen_rand_dyn_k12_s0_1101_163714_2f8d 79.50, _s4_1101_163722_152f 81.33, _s5_1101_163737_06e0 81.83) − maskedkd@12 76.72 = +4.17 > +1.33 (짝 +3.50·+4.17·+4.83) (L497).
  - 기준선 보충: rollout@12 = 78.11, lateroll@12 = 78.56 (run id L499). 고정 K=12 셋은 모두 CE(80.83)보다 낮음 (L499).

##### H-C24 — 전부/없음 틀에서 어느 이미지에 몰아줄지: 해석 신호(align_dyn) vs 학습 상태 신호(kdhist_dyn)  [부정]
- 위치·시점: L500–L519, 라운드 154 등록, 라운드 157 중간, 라운드 158 판정.
- 데이터셋·설정 / 파일: CUB screen K=12. selectors/align_dyn.py(teacher 캐시 사용, m=6), selectors/kdhist_dyn.py(observe로 마지막 KD 손실, m=7), parent = rand_dyn (L500–L503).
- 주장(가설): 해석 신호(student rollout과 teacher rollout 순위 상관)나 학습 상태 신호(KD 손실 이력)로 teacher를 받을 이미지를 고르면 무작위보다 낫다.
- 사전 등록 판정 규칙: "A > B" = 3-seed 평균 높고 짝 2/3 양수, 평균 차이 ≤ 0.33 이면 불확실. Q1 align_dyn > rand_dyn (예측 불확실), Q2 kdhist_dyn > rand_dyn (예측 불확실), Q3 kdhist − align. Q1·Q2 둘 다 불확실/거짓이면 "이득은 집중 자체" (L505–L510).
- 계획한 run: seed 0·4·5 × 2 선택기 = 6 job, smoke tier 각 1개 (L504, L511).
- 결과 (라운드 158): align_dyn 80.50 (80.17·80.83·80.50), kdhist_dyn 80.22 (80.00·80.83·79.83), rand_dyn 80.89 (L513). Q1 거짓 −0.39 (짝 1/3), Q2 거짓 −0.67 (짝 1/3), Q3 −0.28 불확실 (L514–L516). 결론: 해석·학습 상태 신호 모두 K=12에서 무작위보다 선택을 개선하지 못함; K=29 확인은 내지 않음 (L519). run id: screen_align_dyn_k12_s0_1101_174726_2df8, _s4_1101_174735_5d50, _s5_1101_174743_56e0, screen_kdhist_dyn_k12_s0_1101_174730_0fb5, _s4_1101_174739_13a9, _s5_1101_174748_53c6 (L512–L513).

##### H-C25 — 전부/없음 집중의 효율 곡선 끝: 큰 예산(K=49·98)에서 rand_dyn vs 고정 K  [긍정]
(예측 R1·R2가 맞았다는 의미의 긍정. 방법으로서 rand_dyn은 큰 예산에서 고정 K보다 나쁨.)
- 위치·시점: L521–L535, 라운드 158 등록, 라운드 159 결과.
- 데이터셋·설정: CUB screen, rand_dyn@49 (m=32), rand_dyn@98 (m=64), seed 0·4·5, 6 job (L523).
- 주장(가설): 예산이 커지면 전부/없음 집중의 이점이 사라지고 K=98에서는 고정 K가 낫다.
- 사전 등록 판정 규칙: R1 K=49에서 rand_dyn − maskedkd@49 평균 < K=29의 +1.33 (예측 참). R2 rand_dyn@98 < maskedkd@98 (평균 + 짝 2/3, 예측 참) (L525–L526).
- 결과 (라운드 159): rand_dyn@49 = 80.00·81.33·81.33 (평균 80.89), rand_dyn@98 = 80.67·81.50·81.67 (평균 81.28) (L530). R1 참: 평균 +0.11 < +1.33 (L531). R2 참: 평균 −1.28, 3/3 (s5 maskedkd@98 84.67이 큰 몫) (L532). 곡선 모양: rand_dyn은 K=12·29·49·98에서 80.89·81.00·80.89·81.28로 평평, CE(80.83) 수준; "CE에서 Full로 선형"은 아님 (L534).

##### H-C26 — rand_dyn@98이 CE 수준인 이유: KD 가중치 희석 vs 이미지 덮기 (mk_halfkd 진단)  [중립]
(결과가 사전 등록상 "불확실"이라 중립.)
- 위치·시점: L536–L542, 라운드 160 등록, 라운드 162 결과.
- 설정 / 파일: CUB screen, selectors/mk_halfkd.py (maskedkd@98에 kd_weight 0.5 → 0.5·CE + 0.25·KD), seed 0·4·5, 3 job (L537–L538). 진단 ablation, 주장 대상 아님.
- 주장(가설): rand_dyn@98(0.75·CE + 0.25·KD)이 maskedkd@98(0.5·CE + 0.5·KD)보다 낮은 이유가 KD 비중 차이(희석)인지 모든 이미지 덮기인지 가른다.
- 사전 등록 판정 규칙: 중간점 M = 81.92. 평균 ≥ M + 0.33 이고 rand_dyn 대비 짝 2/3 양수 → D1 "덮기"; 평균 ≤ M − 0.33 이고 maskedkd@98 대비 짝 2/3 음수 → D2 "희석"; 그 사이면 불확실. 예측 D1, 확신 낮음 (L539).
- 결과 (라운드 162): screen_mk_halfkd_k98_s0_1101_203954_2f5c = 81.33, _s4_1101_203959_bb22 = 81.50, _s5_1101_204003_05ab = 82.67, 평균 81.83 → 불확실. 예측 D1 확인 안 됨 (L542).

##### H-C27 — 효율 곡선 교차점의 새 seed(6·7) 재현  [중립]
(C1 재현 불확실, C2 재현 → 혼재.)
- 위치·시점: L543–L556, 라운드 163 등록, 라운드 164~167 중간, 라운드 168 판정.
- 설정: CUB screen, seed 6·7 × {rand_dyn@29, maskedkd@29, rand_dyn@98, maskedkd@98} = 8 job, builtin만 (L545).
- 주장(가설): "K≤29에서는 소수 이미지에 통째로 > 고정 MaskedKD, K=98에서는 반대"가 판정에 쓰지 않은 seed에서도 재현된다.
- 사전 등록 판정 규칙: C1 = 두 seed 모두 rand_dyn@29 − maskedkd@29 > 0. C2 = 두 seed 모두 rand_dyn@98 − maskedkd@98 < 0. 부호 반대면 "재현 불확실". 예측 C1 참, C2 확신 낮음 (L546–L547).
- 결과 (라운드 168): C1 재현 불확실 — seed 6 +1.17, seed 7 81.50 − 81.67 = −0.17; 5-seed 평균 rand_dyn@29 81.23 − maskedkd@29 80.23 = +1.00, 4/5 양수 (L554). C2 재현 — seed 6 −0.83, seed 7 −0.67; 5-seed 평균 81.40 − 82.47 = −1.07, 5/5 음수 (L555). run id: screen_rand_dyn_k29_s6_1101_215056_3fe9 81.67, screen_maskedkd_k29_s6_1101_215100_14b0 80.50, screen_rand_dyn_k98_s6_1101_215105_a208 81.33, screen_maskedkd_k98_s6_1101_215109_4112 82.17, screen_rand_dyn_k29_s7_1101_215113_d43f 81.50, screen_maskedkd_k29_s7_1101_215118_b650 81.67, screen_rand_dyn_k98_s7_1101_215122_b95c 81.83, screen_maskedkd_k98_s7_1101_215126_017f 82.50 (L550–L555).

##### H-C28 — H-C27 seed 6·7의 CE·Full 기준점  [중립]
(E1 재현 안 됨, E2 재현 → 혼재.)
- 위치·시점: L557–L565, 라운드 168 등록, 라운드 169(E1)·170(E2) 판정.
- 설정: CUB screen, seed 6·7 × {ce, full}, 4 job, builtin. 주장 대상 아님 (L557–L559).
- 주장(가설): rand_dyn@29 ≈ CE 와 KD 이득(Full > CE)이 seed 6·7에서도 재현된다.
- 사전 등록 판정 규칙: E1 = seed 6·7 모두 |rand_dyn@29 − CE| ≤ 0.83. E2 = seed 6·7 모두 Full − CE > 0. 예측 둘 다 참 (L560).
- 결과: screen_ce_k0_s6_1101_230256_cb6e = 81.33, screen_ce_k0_s7_1101_230304_50d4 = 80.17; E1 재현 안 됨 (seed 6 +0.33, seed 7 +1.33) (L562). screen_full_k196_s6_1101_230309_8730 = 82.00, screen_full_k196_s7_1101_230313_4eff = 82.33; E2 재현 (+0.67, +2.17) (L564). 5-seed CE 80.80, Full 82.17 (KD 이득 +1.37); 5-seed 평균 − CE: rand_dyn@29 +0.43, maskedkd@29 −0.57, rand_dyn@98 +0.60, maskedkd@98 +1.67 (L564). Full > CE는 4/5 seed 양수(seed 4 −0.50) (L565).

##### H-C29 — 전부/없음 반 + 고정 K 반 혼합(mix_dyn)  [부정]
- 위치·시점: L571–L594, 라운드 171 등록, 라운드 172(K=29)·173(중간)·174(K=98) 판정.
- 설정 / 파일: CUB screen, selectors/mix_dyn.py. m = int(0.5·K·B // 196)장 무작위 full teacher, 나머지는 남은 토큰을 똑같이 나눠 MaskedKD 점수 상위. K=29: m=9, 나머지 약 16개; K=98: m=32, 나머지 65~66개 (L573). seed 0·4·5, 6 job. 진단, 주장 대상 아님.
- 주장(가설): 같은 예산을 반씩 나누면 두 이득(소수 이미지 full teacher + 모든 이미지 덮기)이 더해진다.
- 사전 등록 판정 규칙(H-C23과 같음): M1 mix@29 > maskedkd@29 (예측 참). M2 mix@29 vs rand_dyn@29 (예측 mix < rand_dyn, 확신 낮음). M3 mix@98 > rand_dyn@98 그리고 < maskedkd@98 (예측 둘 다 참). "더해진다" = 한 예산에서 두 끝 모두보다 높음 (예측: 두 예산 모두 아님) (L575–L579).
- 결과: K=29 mix_dyn = 79.17·78.00·78.67, 평균 78.61 (screen_mix_dyn_k29_s0_1102_002353_9d45, _s4_1102_002357_d2a8, _s5_1102_002401_a7c4) (L582). M1 거짓(예측과 반대, 평균 −1.06), M2 mix < rand_dyn(평균 −2.39, 예측대로) (L583–L584). K=98 mix_dyn = 81.33·80.50·82.00, 평균 81.28 (screen_mix_dyn_k98_s0_1102_002405_3354, _s4_1102_002410_a8ef, _s5_1102_002414_ad9e) (L589). M3 앞쪽 불확실(평균 0.00), M3 뒤쪽 참(평균 −1.28) (L590–L591). 두 예산 모두 "더해진다" 아님; 혼합은 두 끝 중 낮은 쪽 이하 (L594).

##### H-C30 — 고정 K 효율 곡선의 K=98 칸(rollout@98, lateroll@98)  [중립]
(F1·F3 예측대로, F2 거짓 → 혼재. 곡선 기술값.)
- 위치·시점: L595–L613, 라운드 175 등록, 라운드 176·177 중간, 라운드 178 최종 판정.
- 설정 / 파일: CUB screen, builtin `rollout`, selectors/lateroll.py, seed 0·4·5, 6 job (L595–L597).
- 주장(가설): 예산이 커지면(K=98) 선택 규칙 차이가 사라진다.
- 사전 등록 판정 규칙: F1 lateroll@98 평균 ≥ 81.50 (예측 참). F2 rollout@98 평균 ≥ 81.50 (예측 참). F3 lateroll·rollout@98 vs maskedkd@98: 불확실 또는 maskedkd가 높음 (확신 중간) (L599–L601).
- 결과: rollout@98 = 81.17·81.00·82.00, 평균 81.39 (screen_rollout_k98_s0_1102_020122_4467, _s4_1102_020129_44d7, _s5_1102_020133_2625) → F2 거짓 (L604–L606). F3 rollout: maskedkd@98 > rollout@98 (평균 −1.17) (L607). lateroll@98 = 82.17·82.83·82.50, 평균 82.50 (screen_lateroll_k98_s0_1102_020138_8a4c, _s4_1102_020142_9191, _s5_1102_020146_a022) → F1 참, Full 82.17보다 +0.33 (L609–L610). F3 lateroll: 불확실 (평균 −0.06) (L611). 기술값 lateroll@98 − rollout@98 평균 +1.11 (L612).

##### H-C31 — CUB 효율 곡선의 final 칸: lateroll@49 final seed 1·2·3  [부정]
- 위치·시점: L614–L625, 라운드 179 등록(QUEUE 2026-11-02 08:50 3번), 라운드 181~183 중간, 라운드 197 판정, 라운드 199~201 기록.
- 설정 / 파일: selectors/lateroll.py (sha 69541b, sel_args {}), `--tier final`, final_refs가 같은 seed maskedkd·rollout·tome·grid·center·random@49 동반 (L614–L615).
- 주장(가설): final에서도 K=49에서 lateroll이 maskedkd보다 낫고, lateroll@29가 같은 총비용 maskedkd@49 이상이며, lateroll 곡선이 K=29부터 평평하다.
- 사전 등록 판정 규칙: G1 lateroll@49 − maskedkd@49 짝 평균 > 0. G2 lateroll@29 (12.99 GFLOPs/img) − maskedkd@49 (16.44) 짝 평균 ≥ 0. G3 |lateroll@49 − lateroll@29| ≤ 0.5. G2 틀리면 FLOPs 주장 안 함 (L617, L625).
- 결과 (라운드 197): 3-seed 평균 lateroll@49 82.17, maskedkd@49 81.67, lateroll@29 81.39 (L619). G1 +0.50 [−2.73, +3.73] — 평균은 예측 방향이나 2/3 음수, 불확실 (L620). G2 −0.28 [−1.85, +1.29] — 예측 틀림, FLOPs 주장 안 함 (L621). G3 +0.78 [−2.33, +3.89] — 예측 틀림 (L622). run id 예: final_lateroll_k49_s1_1102_034050_9f5a 81.83, final_maskedkd_k49_s1_1102_034050_d0b8 82.17, final_lateroll_k49_s2_1102_043001_b758 82.33, final_lateroll_k49_s3_1102_153530_c96e 82.33, final_maskedkd_k49_s3_1102_153530_68ef 82.50 (L618–L619). 기준선 seed 1: rollout@49 82.50, tome@49 79.67, grid@49 77.83, center@49 80.00, random@49 77.33 (L618); seed 3: rollout 83.00, tome 80.50, grid 78.50, center 80.33, random 78.83 (L624).

##### H-A1 — Aircraft에서 CUB 대리 결과(H-C2c, lateroll TCKD 우위) 재현  [긍정]
- 위치·시점: L626–L637, 라운드 202 등록, 라운드 203 판정.
- 설정 / 파일: analysis/aircraft_lateroll_proxy.py (`--dataset aircraft`), Aircraft final seed 1 student 3개(ce0, full196, maskedkd98), val 700장, K = 29·12. roll6(lateroll)·roll0(rollout)·roll11(maskedkd)·random. bootstrap 2000회 (L628). 근거: CUB analysis_cub_lateroll_refs_1031_101436_7dce (L629).
- 주장(가설): 대리 지표(가린 teacher TCKD)가 Aircraft에서도 lateroll > maskedkd를 예측한다.
- 사전 등록 판정 규칙: P1 K=29·12, student 3개 모두 TCKD(roll6) − TCKD(roll11) CI 상한 < 0. P2 K=12에서 roll6 − roll0 CI 상한 < 0. P3 roll6 − random CI 상한 < 0. 하나라도 어기면 "대리 우위가 오지 않는다" (L630–L631).
- 결과: analysis_aircraft_lateroll_proxy_1102_173859_778c — P1·P2·P3 모두 참, 18칸 모두 CI 상한 < 0 (L632). roll6 − roll11 TCKD: K=29 −0.83·−0.61·−0.71, K=12 −0.86·−0.57·−0.57 (L633). roll6 − roll0: K=29 −0.13·−0.12·−0.15, K=12 −0.33·−0.32·−0.34 (L634). 단서: Aircraft seed 1에서 random@12 64.14가 maskedkd@12·rollout@12 62.43보다 높아 대리 지표와 정확도 연결은 미확인 → H-A2 (L637).

##### H-A2 — Aircraft에서 가린 teacher 충실도(TCKD·KL)가 같은 K 안 정확도 순위를 맞히는가  [중립]
(예측 Q1·Q2·Q3는 맞았으나 내용은 "K=12에서 대리 지표가 순위를 거꾸로 맞힘" — 대리 지표의 한계를 보인 결과.)
- 위치·시점: L638–L644, 라운드 203 등록, 라운드 204 판정.
- 설정 / 파일: analysis/aircraft_proxy_validation.py, Aircraft final seed 1의 maskedkd·rollout·random·tome × K=12·29 = 8점 (L640).
- 주장(가설): (CUB H-C4의 Aircraft판) 충실도가 정확도 순위로 이어지는지 본다.
- 사전 등록 판정 규칙: Q1 K=12 Spearman(TCKD, 정확도) > 0 (거꾸로 맞힘, 확신 중간). Q2 K=29 Spearman < 0 (확신 중간). Q3 K 평균 Spearman 순열 한쪽 p > 0.05 (L641).
- 결과: analysis_aircraft_proxy_validation_1102_174801_94bc — Q1·Q2·Q3 모두 참. K=12 ρ = +0.949, K=29 ρ = −0.800, 평균 +0.074, p = 0.567 (L644). 점별 TCKD(self) K=12 rollout 2.41 / maskedkd 2.54 / random 3.26 / tome 3.55 ↔ 정확도 62.43 / 62.43 / 64.14 / 65.57 (L644). 읽기: Aircraft K=12에서는 충실도가 정확도 순위로 이어지지 않음(seed 1); K=29 예측만 근거로 남김. seed 1에서 K=12 run 4개 모두 CE 66.00보다 낮음 (L644).

##### H-A3 — Aircraft K=12 순위를 "틀린 쪽 확신"(cwrong)이 맞히는가 (CUB H-C9의 Aircraft판)  [중립]
(R1·R2 참, R3 거짓; R1은 tome 한 점 덕분이라는 단서.)
- 위치·시점: L645–L652, 라운드 204 등록·판정.
- 설정 / 파일: analysis/aircraft_proxy_cwrong.py, H-A2와 같은 8점·마스크. cwrong = 가린 teacher 최대확률 × 1[argmax ≠ full teacher argmax], ent 보조 (L648).
- 주장(가설): 가린 teacher가 틀린 클래스를 확신하면 KD가 student를 끌어내린다.
- 사전 등록 판정 규칙: R1 K=12 Spearman(cwrong, 정확도) < 0 (확신 낮음). R2 K=29 < 0 (확신 중간). R3 K 평균 ρ ≤ −0.5. 보조 ent K=12 ρ > 0. R1 거짓이면 이 계열 분석 중단 (L649–L650).
- 결과: analysis_aircraft_proxy_cwrong_1102_175553_169e (사전 등록 bfbaf89) — R1 참(ρ −0.316), R2 참(−0.400), R3 거짓(평균 −0.358, p 0.200), 보조 참 (L652). 단서: R1의 음의 ρ는 tome 한 점(cwrong 0.077) 덕분; tome을 빼면 방향이 반대. 일관된 설명은 "엔트로피가 높을수록 해가 작다"(= 그 K에서는 KD를 안 하는 것이 낫다의 다른 표현일 수 있음). Aircraft 대리 분석 계열은 여기서 멈춤 (L652).

##### H-A4 — Aircraft K=29 기준선 seed 2·3 채우기(maskedkd·rollout·tome@29 final)  [중립]
- 위치·시점: L653–L656, 라운드 205 등록, 라운드 209 끝.
- 설정: harness builtin 기준선만, 6 job. 예측 없음, 판정 없음 (L653–L655).
- 주장(가설): 없음(Aircraft 이전 판정용 기준선 미리 채우기).
- 사전 등록 판정 규칙: 기록 없음(예측 없음).
- 결과 (라운드 209): 3-seed 평균 MaskedKD@29 65.28, rollout@29 66.43, ToMe@29 66.19 (CE 66.43, Full 68.05). MaskedKD@29 − CE = −1.15 [−5.24, +2.94] 불확실 (L656).

##### H-A5 — Aircraft 같은 총비용 기준점 maskedkd@49 final seed 1·2·3  [중립]
- 위치·시점: L657–L663, 라운드 210 등록·제출(등록 커밋 bc126e1 뒤), 라운드 212 결과.
- 설정: builtin maskedkd@49 final, run aircraft_final_maskedkd_k49_s1_1102_193509_429e, _s2_1102_193516_9d71, _s3_1102_193521_573d (L662).
- 주장(가설): 기술값(AUDIT_PROMPT 17항 같은 총비용 비교용).
- 사전 등록 판정 규칙: M1 maskedkd@49 평균이 @29(65.29)와 @98(67.43) 사이 (확신 중간). M2 maskedkd@49 − CE 짝 평균 ≥ 0 (확신 낮음) (L660).
- 결과 (라운드 212): 68.43·67.43·65.00, 평균 66.95 (16.4442 GFLOPs/img). M1 맞음. M2 +0.52 [−4.27, +5.32], 불확실 (L663).

##### H-A6 — Aircraft MaskedKD 가린 teacher의 soft label 충실도 대 K (CUB H-C1과 같은 K)  [긍정]
(예측 F1·F2 참. 기술 분석, 주장 대상 아님.)
- 위치·시점: L664–L671, 라운드 213 등록·제출(등록 커밋 f0da985 뒤)·결과.
- 설정 / 파일: analysis/aircraft_maskedkd_fidelity_k.py, Aircraft val 700장, final seed 1 게이트 student 2개(full@196, maskedkd@98). 점수 maskedkd·rollout·random, K = 98·49·29·25·12 (L666). 학습 run 없음.
- 주장(가설): 같은 K에서 Aircraft의 가린 teacher가 CUB보다 full teacher soft label을 덜 지킨다 (Aircraft MaskedKD@98 − Full −0.62 [−1.76, +0.52] 배경, L665).
- 사전 등록 판정 규칙: F1 Aircraft maskedkd@98 KL > 0.0706(CUB), F2 top-1 일치 < 94.83(CUB), 둘 다 확신 중간. 참이어도 MaskedKD@98 − Full 차이의 원인이라고 쓰지 않음 (L668).
- 결과: analysis_aircraft_maskedkd_fidelity_k_1102_204031_9f0e — F1 참, F2 참. maskedkd@98 KL 0.1818 (CUB 0.0706), top-1 일치 88.00 (CUB 94.83). @49 0.8275 / 70.29 (CUB 0.4038 / 82.83), @25 2.0914 / 42.29 (CUB 1.7461 / 51.17), @12 3.5803 / 17.43 (CUB 3.8017 / 17.17), @29 1.765 / 49.14. 같은 student rollout@98 0.0613 / 93.14 (L671). 읽기: "K ≥ 25에서 덜 지킨다; K=12는 차이 없음" (L671).

##### H-A7 — H-A6 충실도 차이가 teacher 확신 차이만으로 설명되는가 (확신 구간별 비교)  [긍정]
(예측 C1·C2 참: 확신 분포로는 설명되지 않음.)
- 위치·시점: L672–L681, 라운드 214 등록·제출(등록 커밋 c002e69 뒤)·결과.
- 설정 / 파일: analysis/fidelity_conf_matched.py, 각 데이터셋 final seed 1 maskedkd@98 student, val 전체(CUB 600, Aircraft 700), K = 98·49, full teacher 최대확률 구간 [0, 0.5), [0.5, 0.8), [0.8, 0.95), [0.95, 1] (L674).
- 주장(가설): Aircraft의 낮은 충실도는 teacher 확신 분포 차이만으로는 설명되지 않는다.
- 사전 등록 판정 규칙: 일관성 확인(전체 KL이 ±0.002 안). C1 n ≥ 30 구간마다 Aircraft KL > CUB. C2 CUB 구간 비율로 가중한 Aircraft KL − CUB 전체 > 0, CI가 0 미포함 (L676–L677).
- 결과: analysis_fidelity_conf_matched_1102_204859_bc28 (aircraft), analysis_fidelity_conf_matched_1102_204903_bc28 (cub). 일관성 통과. C1 참: 구간별 0.648/0.272, 0.537/0.195, 0.272/0.154, 0.045/0.008. C2 참: 가중 Aircraft KL 0.1815, 차이 +0.111 [+0.080, +0.142]. 최대확률 평균 0.891 / 0.894 (L681).

##### H-A8 — MaskedKD 점수가 Aircraft에서 더 퍼져 top-K 밖 attention 질량이 크고, 그것이 이미지별 KL을 따라가는가  [긍정]
(E1·E2 참. 단, 질량 차이가 KL 차이의 일부만 설명한다는 단서.)
- 위치·시점: L682–L691, 라운드 215 등록·제출(등록 커밋 f7f9eab 뒤)·결과.
- 설정 / 파일: analysis/attn_mass_fidelity.py, final seed 1 maskedkd@98 student, val 전체. out_mass@K(K=98·49), 유효 토큰 수 exp(엔트로피), kl@K. bootstrap 2000회 default_rng(0) (L684).
- 주장(가설): Aircraft에서 점수가 더 퍼져 같은 K가 점수 질량을 더 버리고, 버린 질량이 클수록 충실도가 낮다.
- 사전 등록 판정 규칙: 일관성 확인 ±0.002. E1 Aircraft out_mass@98 평균 > CUB, CI 0 미포함. E2 두 데이터셋 모두 Spearman(out_mass@98, kl@98) > 0, CI 0 미포함 (L686–L687).
- 결과: analysis_attn_mass_fidelity_1102_205746_826c (aircraft), analysis_attn_mass_fidelity_1102_205750_826c (cub). 일관성 통과(kl@98 0.1812 / 0.0711). E1 참: out_mass@98 0.1129 / 0.0992, 차이 +0.0137 [+0.0098, +0.0176]. E2 참: ρ Aircraft +0.257 [+0.185, +0.328], CUB +0.366 [+0.291, +0.433]. 보고값: out_mass@49 0.332 / 0.271, 유효 토큰 수 108.7 / 93.9. 단서: 질량 차이 상대 약 14%인데 KL 차이 약 2.5배 → 일부만 설명 (L691).

##### H-A9 — Aircraft 충실도 손실은 student 점수 탓인가, 데이터셋·teacher 탓인가 (점수 출처별 KL, Jaccard)  [중립]
(S1 거짓, S2 참 → 혼재. 등록 문구상 "겹침은 같지만 다른 토큰의 무게가 다르다".)
- 위치·시점: L692–L701, 라운드 216 등록·제출(등록 커밋 f3a6981 뒤)·결과.
- 설정 / 파일: analysis/score_source_fidelity.py, final seed 1 maskedkd@98 student, val 전체, K=98. 마스크: student 마지막 블록 CLS attention top-98, full teacher 마지막 블록 CLS attention top-98(분석 전용), random (L694).
- 주장(가설): (i) Aircraft에서 student·teacher attention 일치가 낮다(점수 문제) vs (ii) Aircraft teacher가 토큰 제거에 더 민감하다(데이터셋 문제)를 가른다.
- 사전 등록 판정 규칙: S1 Jaccard Aircraft < CUB, CI 0 미포함. S2 (kl_student_A − kl_student_C) − (kl_teacher_A − kl_teacher_C) > 0, CI 0 미포함 (L697).
- 결과: analysis_score_source_fidelity_1102_210713_e8d3 (aircraft), analysis_score_source_fidelity_1102_210717_e8d3 (cub). S1 거짓: Jaccard 0.4364 / 0.4321, 차이 +0.0043 [−0.0046, +0.0132]. S2 참: kl_student 0.1812 / 0.0711, kl_teacher 0.0818 / 0.0871, 이중차 +0.115 [+0.080, +0.151]. student − teacher KL Aircraft +0.099 [+0.071, +0.131], CUB −0.016 [−0.034, +0.001]. random KL 0.460 / 0.299 (L701). 읽기: teacher 자기 attention 마스크는 두 데이터셋에서 같은 충실도 → 차이는 student 점수 마스크에서 생김(seed 1, 기술) (L701).

##### H-A10 — H-A9 읽기가 Aircraft seed 2·3 MaskedKD student에서도 재현되는가  [긍정]
- 위치·시점: L702–L709, 라운드 217 등록·제출(등록 커밋 9644ceb 뒤)·결과.
- 설정 / 파일: analysis/score_source_fidelity_seeds.py, student aircraft_final_maskedkd_k98_s2_1102_132227_2f10, aircraft_final_maskedkd_k98_s3_1102_132227_c979 (L703).
- 주장(가설): student 점수 마스크 KL > teacher 자기 attention 마스크 KL 이 seed 1만의 일이 아니다.
- 사전 등록 판정 규칙: R1 seed 2·3 각각 kl_student − kl_teacher > 0, CI 0 미포함. R2 seed 2·3 각각 kl_student − 0.0711 > 0, CI 0 미포함 (L705).
- 결과: analysis_score_source_fidelity_seeds_1102_211628_e7e9 — R1 참: seed 2 +0.093 [+0.061, +0.127], seed 3 +0.127 [+0.094, +0.165]. R2 참: +0.104 [+0.068, +0.139], +0.138 [+0.098, +0.178]. kl_student 0.175 / 0.209, Jaccard 0.445 / 0.418 (L709). CUB 쪽은 seed 1 student 하나뿐 (L709).

##### H-A11 — H-A9·H-A10의 데이터셋 대비가 두 데이터셋 모두 maskedkd@29 student 3개에서 보이는가  [긍정]
(P1·P2·P3 참. 단 K=29 마스크에서는 대비가 없다는 단서.)
- 위치·시점: L710–L719, 라운드 218 등록·제출(등록 커밋 51c71ed 뒤)·결과.
- 설정 / 파일: analysis/score_source_fidelity_k29students.py. student: CUB final_maskedkd_k29_s1_1101_104303_b676, _s2_1101_125958_5b02, _s3_1101_140937_b00f; Aircraft aircraft_final_maskedkd_k29_s1_1102_132227_6542, _s2_1102_180321_52e2, _s3_1102_180336_347e (L711). K=98·29 (L712).
- 주장(가설): Aircraft에서만 student 점수 마스크 KL > teacher 마스크 KL 이라는 대비가 다른 학습 예산 student에서도 보인다.
- 사전 등록 판정 규칙: 일관성 확인(kl_teacher@98 Aircraft 0.0818, CUB 0.0871 ±0.002). P1 Aircraft seed 1·2·3 각각 student − teacher KL > 0, CI 0 미포함. P2 CUB 각 seed CI 상한 < 같은 seed Aircraft CI 하한. P3 CUB에서 CI가 0 위인 seed 없음 (L714–L715).
- 결과: analysis_score_source_fidelity_k29students_1102_212537_f655 (aircraft), _1102_212542_f655 (cub). 일관성 통과. P1 참: +0.084 [+0.057, +0.112], +0.062 [+0.039, +0.087], +0.057 [+0.035, +0.080]. P2 참: CUB −0.021 [−0.039, −0.003], −0.015 [−0.034, +0.003], −0.019 [−0.038, +0.000]. P3 참. 보고값 K=29 student − teacher: Aircraft +0.085 / +0.172 / −0.111, CUB +0.157 / +0.154 / +0.109 → K=29에서는 대비가 보이지 않음 (L719).

##### H-A12 — lateroll(roll6) 대리 우위가 K=29 학습 student 3개씩에서 두 데이터셋 모두 보이는가  [중립]
(Q1·Q3 참, Q2 거짓 → 혼재.)
- 위치·시점: L720–L727, 라운드 219 등록·제출(등록 커밋 d38e93f 뒤)·결과.
- 설정 / 파일: analysis/lateroll_proxy_k29students.py, H-A11과 같은 student 6개, K=29, random·bootstrap default_rng(0) (L720–L721).
- 주장(가설): 학습 예산 student에서도 lateroll 마스크가 maskedkd 순위(roll11)·rollout(roll0)보다 soft label을 잘 지킨다.
- 사전 등록 판정 규칙: Q1 두 데이터셋 seed 1·2·3 모두 KL(roll6) − KL(roll11) CI 상한 < 0 (확신 높음). Q2 KL(roll6) − KL(roll0) CI 상한 < 0 (확신 중간). Q3 평균 [KL(roll11) − KL(roll6)] Aircraft > CUB (확신 낮음) (L723).
- 결과: analysis_lateroll_proxy_k29students_1102_213546_aa9a (aircraft), _1102_213550_aa9a (cub). Q1 참: CI 상한 Aircraft −0.785·−0.859·−0.513, CUB −0.631·−0.629·−0.561. Q2 거짓: CUB seed 3 −0.060 [−0.131, +0.007]. Q3 참: Aircraft 0.719, CUB 0.607 (L727).

##### H-A13 — roll6 대리 우위가 예산 K가 커지면 줄어드는가 (K = 12·29·49)  [중립]
(B1·B3 참, B2 거짓 → 혼재.)
- 위치·시점: L728–L735, 라운드 220 등록·제출(등록 커밋 d5bb177 뒤)·결과.
- 설정 / 파일: analysis/lateroll_proxy_kcurve.py, H-A12와 같은 student 6개 (L728).
- 주장(가설): 대리 우위 크기가 CUB 정확도 우위의 예산 의존(K=29 있음, K=49 불확실)과 같은 방향으로 움직인다.
- 사전 등록 판정 규칙: B1 두 데이터셋 seed 1·2·3 모두 [KL(roll11) − KL(roll6)]의 K=49 − K=29 차이 CI 상한 < 0 (확신 높음). B2 roll0 대비로 같은 것 (확신 중간). B3 K=12에서 KL(roll11) − KL(roll6) CI 하한 > 0 (확신 높음) (L731).
- 결과: analysis_lateroll_proxy_kcurve_1102_214606_76f4 (aircraft), _1102_214610_76f4 (cub). B1 참: Aircraft −0.288·−0.364·−0.172, CUB −0.383·−0.338·−0.316. B2 거짓: CUB seed 2·3 +0.007·+0.026. B3 참: 가장 작은 하한 0.286. KL 비율 roll11/roll6은 K=29→49에서 CUB 감소(2.00→1.63 등), Aircraft 증가(1.96→2.27 등). 읽기: 절대 차이 감소는 KL 자체 감소와 구별 안 됨; 상대 크기로는 CUB만 정확도 예산 의존과 같은 방향 (L735).

##### H-A14 — 학습이 끝난 CUB lateroll@29 student가 maskedkd@29·rollout@29 student보다 full teacher에 더 가까운가  [긍정]
(T1·T2 참, T3 거짓; 주 예측은 참.)
- 위치·시점: L736–L744, 라운드 221 등록·제출(등록 커밋 48b63b4 뒤)·결과.
- 설정 / 파일: analysis/student_teacher_closeness.py, CUB final seed 1·2·3 lateroll@29·maskedkd@29·rollout@29·full·ce(있는 것), KL(full teacher ‖ student)와 TCKD·NCKD, top-1 일치 (L736).
- 주장(가설): 정확도 이득(lateroll@29 − maskedkd@29 +1.17, − rollout@29 +0.94)이 teacher soft label을 더 잘 옮긴 경로라면 student 출력이 teacher에 더 가깝다 (L737).
- 사전 등록 판정 규칙: 일관성(다시 잰 정확도 ±0.2%p). T1 seed 1·2·3 모두 KL(maskedkd) − KL(lateroll) CI 하한 > 0 (확신 중간). T2 rollout 대비 같은 것 (확신 낮음). T3 NCKD 차이 평균 > TCKD 차이 평균 (확신 낮음) (L739–L740).
- 결과: analysis_student_teacher_closeness_1102_215650_213e — 일관성 통과(13개). T1 참: +0.144 [+0.126, +0.163], +0.190 [+0.170, +0.209], +0.119 [+0.102, +0.138]. T2 참: +0.034 [+0.021, +0.049], +0.056 [+0.040, +0.073], +0.028 [+0.011, +0.045]. T3 거짓: TCKD 차이(+0.123·+0.155·+0.101) > NCKD 차이(+0.093·+0.129·+0.084). Spearman(KL, 정확도) 13개 −0.566, KD 12개 −0.587 (L744).

##### H-A15 — 학습 1스텝 실제 GPU 시간이 total GFLOPs 비율을 따라가는가  [중립]
(W1~W4 모두 예측대로 참이지만, 내용은 "GFLOPs 비율이 실제 속도 이득을 과대평가한다"와 "lateroll 선택기 시간 비용"이라 방법 관점에서 혼재 → 중립.)
- 위치·시점: L745–L751, 라운드 222 등록·제출(등록 커밋 f01820e 뒤)·결과.
- 설정 / 파일: analysis/step_walltime.py, GPU 단독(RTX A5000), batch 128, bf16, CUB val 첫 128장, CUDA event 구간 측정, 설정 13개, warmup 10 + 30 step × 3회, 중앙값 (L746, L750).
- 주장(가설): GFLOPs 절감이 실제 시간으로도 나타나는가.
- 사전 등록 판정 규칙: W1 teacher 구간 maskedkd@29/full ≤ 0.35. W2 step 전체 maskedkd@29/full > 0.304. W3 lateroll@29/maskedkd@29 ≥ 1.03, rollout@29/lateroll@29 > 1. W4 maskedkd step 시간 K=12 < 29 < 49 < 98 (L747).
- 결과: analysis_step_walltime_1102_220650_5dde (153.8 s). W1 참 0.239 (21.7 / 90.8 ms). W2 참 0.529 > 0.304. W3 참 1.144, 1.165. W4 참 71.2 < 78.0 < 85.8 < 106.1 ms. lateroll@29 / maskedkd@49 = 1.040 (GFLOPs 0.79). img/s ce 2260, full 867, maskedkd@29 1640, lateroll@29 1434, rollout@29 1230 (L751).

##### H-A16 — lateroll의 시간 비용은 선택 자체인가, 하네스 계산 방식인가 (clsrow·lite 경로)  [중립]
(L1 경로별 혼재, L2 거짓, L3 참, L4 거짓.)
- 위치·시점: L752–L759, 라운드 223 등록. 제출 1(등록 커밋 d1bdaaf 뒤) 실패, 제출 2(고침 커밋 869c2ac 뒤) 결과.
- 설정 / 파일: analysis/lateroll_cheap_path.py, H-A15와 같은 조건, 설정 6개(full, maskedkd@29, maskedkd@49, lateroll@29 하네스 경로, clsrow, lite), 마스크 겹침 |∩|/K (L753).
- 주장(가설): 같은 rollout 마스크를 더 싼 경로로 계산하면 maskedkd에 가까운 시간이 된다.
- 사전 등록 판정 규칙: L1 clsrow 겹침 ≥ 0.999, lite ≥ 0.95. L2 lite / maskedkd@29 ≤ 1.05. L3 lite / maskedkd@49 < 1. L4 clsrow selector 구간 / 하네스 ≤ 0.5 (L754).
- 결과: 제출 1 analysis_lateroll_cheap_path_1102_221813_eaa7 — 첫 timed step 실패(autocast cast 캐시 문제), 고쳐서 재제출 (L757). 제출 2 analysis_lateroll_cheap_path_1102_222047_f44d (72.8 s) (L758). L1: clsrow 0.99833 < 0.999 → 거짓, lite 0.99759 → 참. L2 거짓 1.080 (하네스 1.143). L3 참 0.986 (83.3 / 84.5 ms, 반복 잡음 수준). L4 거짓 0.81 (2.42 / 2.99 ms) (L759). 결론: H-A15 단서("lateroll은 GFLOPs에 안 보이는 시간 비용") 유지, 싼 경로로도 maskedkd@29보다 8% 느림 (L759).

##### H-A17 — lateroll의 학습 신호 우위와 학습 결과 우위가 같은 이미지에서 나타나는가  [긍정]
- 위치·시점: L760–L769, 라운드 224 등록·제출(등록 커밋 ed672e3 뒤)·결과.
- 설정 / 파일: analysis/signal_outcome_link.py, CUB final seed 1·2·3 lateroll@29·maskedkd@29. 이미지별 g(신호 우위) = KL(T‖maskedkd 마스크 T) − KL(T‖lateroll roll6 마스크 T), o(결과 우위) = KL(T‖maskedkd student) − KL(T‖lateroll student) (L760). 난이도 통제 부분상관 (L763).
- 주장(가설): 신호 우위(H-A12)와 결과 우위(H-A14)가 이미지 수준에서 이어진다.
- 사전 등록 판정 규칙: R1 Spearman(g, o) CI 하한 > 0 인 seed 2/3 이상 (확신 중간). R2 난이도 통제 부분 Spearman CI 하한 > 0 인 seed 2/3 이상 (확신 낮음) (L765).
- 결과: analysis_signal_outcome_link_1102_223139_feb4 — 일관성 통과. g 평균 +0.637 / +0.606 / +0.562, o 평균 +0.144 / +0.190 / +0.119. R1 참(3/3): +0.312 [+0.234, +0.386], +0.254 [+0.170, +0.331], +0.262 [+0.181, +0.344]. R2 참(3/3): +0.226 [+0.141, +0.313], +0.180 [+0.087, +0.266], +0.196 [+0.104, +0.287]. Spearman(g, 정답 차이) −0.017, +0.046, +0.029. seed 교차 상관 +0.19~+0.27 → run 안 결합보다 이미지 성질로 읽음 (L769).

##### H-A18 — H-A17 이미지별 고리가 rollout 대비와 귀무 대조(같은 방법·다른 seed 짝)에서도 보이는가  [긍정]
(A1·A2·N2 참, N1 거짓 → 등록 해석상 "H-A17 읽기 유지". 귀무 점추정이 모두 양수라는 단서.)
- 위치·시점: L771–L779, 라운드 225 등록·제출(등록 커밋 78b8815 뒤)·결과.
- 설정 / 파일: analysis/signal_outcome_null.py, CUB final seed 1·2·3 lateroll@29·maskedkd@29·rollout@29 (9개), 각자 자기 마스크. 통계량·통제·bootstrap은 H-A17과 같음 (L771).
- 주장(가설): H-A17 고리가 "방법 차이"에서 오는지, 어느 두 student 사이에나 있는 결합인지 가른다.
- 사전 등록 판정 규칙: 일관성(정확도 ±0.2%p, H-A17 Spearman 재현 ±0.01). A1 rollout 대비 Spearman(g, o) CI 하한 > 0 이 2/3 이상. A2 부분 Spearman 같은 조건. N1 귀무 짝 6개 중 부분 Spearman CI 하한 > 0 이 4개 이상. N2 귀무 평균 < +0.10. N1 거짓·N2 참이면 H-A17 읽기 유지 (L774–L776).
- 결과: analysis_signal_outcome_null_1102_224035_6eb6 — 일관성 통과. A1 참(3/3): +0.097 [+0.007, +0.184], +0.174 [+0.090, +0.264], +0.176 [+0.087, +0.269]. A2 참(2/3): +0.082 [−0.009, +0.170], +0.166, +0.173. N1 거짓(6개 중 1개). N2 참: 귀무 평균 +0.064 < +0.10 (H-A17 평균 +0.201). 단서: 귀무 점추정 6개 모두 양수 → 약한 일반 결합(약 1/3 크기) 가능 (L779).

##### H-C32 — CUB 효율 곡선의 낮은 끝: lateroll@12 final seed 1·2·3  [중립]
(E1 맞음, E2·E3 차이 불확실. 곡선 기록용.)
- 위치·시점: L781–L791, 라운드 226 등록(QUEUE 2026-11-02 08:50 3번), seed 1(라운드 226, 등록 커밋 0343e81 뒤)·seed 2(라운드 228)·seed 3(라운드 230) 제출, 라운드 234 판정.
- 설정 / 파일: selectors/lateroll.py (sha 69541b, sel_args {}), `--tier final --keep 12`, final_refs 동반 (L781, L785). H-C31이 "K=12는 screen으로 충분"이라 했던 것과의 관계를 명시: H-C31 판정에 들어가지 않음 (L783).
- 주장(가설): teacher 토큰 12개면 lateroll도 CE 아래다(쓸 만한 예산의 아래 경계).
- 사전 등록 판정 규칙: E1 lateroll@12 평균 < 81.00 (CE final seed 1, 확신 높음). E2 lateroll@12 − maskedkd@12 짝 평균 > 0 (확신 중간). E3 |lateroll@12 − rollout@12| ≤ 0.5 (확신 낮음). 짝지은 95% t CI df 2 (L786).
- 계획한 run: final_lateroll_k12_s1_1102_225104_b47e, final_lateroll_k12_s2_1102_232847_70cb, final_lateroll_k12_s3_1102_235618_322a + final_refs (tome·grid·center·random·maskedkd·rollout@12 일부) (L788–L790).
- 결과 (라운드 234): E1 맞음 (lateroll@12 평균 78.78 < 81.00). E2 +0.50 [−0.60, +1.60] 불확실. E3 +0.28 [−1.68, +2.23] 불확실. 세부는 RESULTS.md 라운드 234 (L791).

##### H-C33 — CUB CE final seed 2·3 (KD 이득·허용 오차 기준점)  [중립]
- 위치·시점: L792–L798, 라운드 235 등록·제출(등록 커밋 c7dbafc 뒤), 라운드 236 판정. run id 날짜 1103.
- 설정: builtin `ce`, final_ce_k0_s2_1103_013642_841b, final_ce_k0_s3_1103_013646_bb9a (L797). 기존 CE는 cub_final_ce_k0_s1_1030_153055_1256 (81.00) 하나뿐 (L793).
- 주장(가설): 기술값 채우기(표의 빈칸).
- 사전 등록 판정 규칙: C1 Full − CE 짝 평균 > 0 (확신 중간). C2 CE 3-seed 평균 > lateroll@12 78.78 (확신 중간) (L795).
- 결과 (라운드 236): CE seed 2 80.83, seed 3 81.83 → 3-seed 평균 81.22. C1 +0.50 [−3.04, +4.04] 불확실. C2 맞음. 부수: 하네스 허용 오차 0.36 → 0.25 %p, lateroll final Primary metric 최소 K 29 → 49 (L798).

##### H-A19 — CUB final val 600장이 KD 이득을 가를 수 있는가, Full student가 CE보다 teacher를 더 따르는가  [중립]
(R1·R4·R5 참, R2·R3 거짓; 등록 해석상 "CUB final에서 KD 신호 전달 자체가 불확실", KL 수준 전달은 뚜렷.)
- 위치·시점: L799–L807, 라운드 237 등록·제출(등록 커밋 b0914a1 뒤)·결과.
- 설정 / 파일: analysis/kd_gain_resolution.py, CUB final seed 1·2·3 ce·full 6개. McNemar, seed 짝 불일치율, 이미지 bootstrap 2000회 default_rng(0) (L799).
- 주장(가설): H-C33 C1의 불확실성이 val 측정 한계인지 seed 잡음인지, KD가 teacher 정보를 옮기는지 가린다 (L800).
- 사전 등록 판정 규칙: R1 Full − CE 이미지 bootstrap CI가 0 포함 (확신 중간). R2 불일치율 비 0.8~1.25 (확신 낮음). R3 teacher argmax 일치율 Full − CE CI 하한 > 0 세 seed 모두 (확신 높음). R4 KL(T‖S) Full − CE CI 상한 < 0 세 seed 모두 (확신 높음). R5 teacher 맞힌 이미지의 Full − CE > 틀린 이미지 (확신 중간) (L803).
- 결과: analysis_kd_gain_resolution_1103_022913_d9fe — R1 참 +0.50 [−0.56, +1.56]. R2 거짓 비 0.63. R3 거짓 +1.17 [−0.67, +3.00], +1.33 [−0.50, +3.17], +1.33 [−0.83, +3.50]. R4 참 −0.129 / −0.130 / −0.130. R5 참 +0.79 vs −1.09 %p (L807).

##### H-A20 — CUB에서 정한 lateroll@29가 Aircraft final로 이전되는가  [부정]
(maskedkd 대비 "경향은 같으나 불확실", rollout 대비 "CUB 특화" → 이전 확인 못 함.)
- 위치·시점: L808–L814, 라운드 238 등록(QUEUE 2026-11-03 12:10 사람 결정, `config.STAGE2_PREAUDIT`), 라운드 238 제출 거절, 라운드 245 재제출, 라운드 246 판정.
- 설정 / 파일: selectors/lateroll.py·sel_args·K는 CUB 그대로(`stage2_untouched`), Aircraft final seed 1·2·3 (L808).
- 주장(가설): CUB에서 고른 lateroll이 Aircraft로 이전된다.
- 사전 등록 판정 규칙(QUEUE 08:50 4번): lateroll − maskedkd@29, lateroll − rollout@29 짝 3개 평균과 t CI(df 2). 평균 > 0 이고 CI 0 미포함 → "이전된다"; 평균 > 0, CI 0 포함 → "경향은 같으나 불확실"; 평균 ≤ 0 → "CUB 특화". 예측: maskedkd 대비 > 0 (확신 중간), rollout 대비 > 0 (확신 낮음) (L809–L810).
- 계획한 run / 경과: 라운드 238 세 job 모두 `submit.stage2_rule`에서 거절(게이트 MaskedKD@98 67.43 vs Full 68.05 FAIL), 잠금 파일이라 고치지 않고 사람 조치 대기 (L812). 라운드 245 사람 수정 a5e2e91 뒤 재제출: aircraft_final_lateroll_k29_s1_1103_065756_f0d9, _s2_1103_065801_38e1, _s3_1103_065805_2130 (L813).
- 결과 (라운드 246): lateroll@29 66.86/67.71/64.29 (평균 66.29). lateroll − maskedkd@29 +1.00 [−3.97, +5.97] → "경향은 같으나 불확실". lateroll − rollout@29 −0.14 [−3.53, +3.24] → "CUB 특화", rollout 대비 주장 범위를 CUB로 줄임. 감사 전 결과 (L814).

##### H-A21 — Aircraft final val 700장이 KD 이득을 가를 수 있는가 (H-A19의 Aircraft판)  [중립]
(R1'·R2·R4·R5 참, R3 거짓.)
- 위치·시점: L815–L823, 라운드 238 등록·제출(등록 커밋 2e01a9c 뒤)·결과.
- 설정 / 파일: analysis/kd_gain_resolution.py 그대로, Aircraft final seed 1·2·3 ce·full 6개 (L815).
- 주장(가설): H-A20 판정 무대(Aircraft)의 측정력을 판정 전에 확인.
- 사전 등록 판정 규칙: R1' seed 평균 Full − CE 이미지 bootstrap CI 하한 > 0 (확신 중간). R2 불일치율 비 0.8~1.25 (확신 낮음). R3 teacher argmax 일치율 CI 하한 > 0 세 seed 모두 (확신 중간). R4 KL CI 상한 < 0 세 seed 모두 (확신 높음). R5 점추정 (확신 중간) (L819).
- 결과: analysis_kd_gain_resolution_1103_023915_d9fe — R1' 참 +1.62 [+0.29, +3.05]. R2 참 비 0.81. R3 거짓 +3.14 [+0.57, +5.72], +1.71 [−1.00, +4.29], +1.00 [−1.57, +3.43]. R4 참 −0.155·−0.126·−0.136. R5 참 +1.97 vs +0.42 %p. 읽기: Aircraft final은 seed 평균 KD 이득을 val 표본 잡음 밖에서 가른다(CUB와 다름) (L823).

##### H-A22 — Aircraft에서 teacher 토큰 K=12의 KD는 CE보다 나쁜가 (seed 3개 확인)  [긍정]
(가설 "K=12 가린 teacher KD < CE"가 지지됨. 방법 관점에서는 KD가 해로움을 보인 결과.)
- 위치·시점: L824–L831, 라운드 239 등록·제출(등록 커밋 cc72a20 뒤), 라운드 240 판정.
- 설정: 하네스 기준선 maskedkd·random·rollout@12, Aircraft final seed 2·3, 6 job: aircraft_final_maskedkd_k12_s2_1103_024925_555b, _s3_1103_024931_458c, aircraft_final_random_k12_s2_1103_024935_e173, _s3_1103_024939_6b93, aircraft_final_rollout_k12_s2_1103_024944_52f8, _s3_1103_024948_a6c2 (L830).
- 주장(가설): 작은 teacher 예산(K=12, 토큰 6%)의 KD는 KD를 안 하는 것(CE)보다 나쁘다.
- 사전 등록 판정 규칙: Q1 maskedkd@12 − CE 평균 < 0 이고 CI 상한 < 0. Q2 rollout@12 − CE 같은 조건. Q3 random@12 − CE 평균 < 0. Q4 random@12 − maskedkd@12 평균 > 0 (확신 낮음) (L827).
- 결과 (라운드 240): 3-seed 평균 CE 66.43, maskedkd@12 62.62, rollout@12 62.62, random@12 63.14. Q1 −3.81 [−4.35, −3.27] 참. Q2 −3.81 [−4.55, −3.07] 참. Q3 −3.29 [−6.67, +0.10] 평균 < 0 (CI 0 포함). Q4 +0.52 [−2.32, +3.37] 불확실 (L831).

##### H-A23 — Aircraft K=29에서 선택 규칙(maskedkd·rollout)이 무작위 토큰보다 나은가  [긍정]
(Q1 참. 단 rollout@29 = CE라 KD 이득은 없음.)
- 위치·시점: L832–L839, 라운드 241 등록·제출(등록 커밋 0776854 뒤), 라운드 242 판정.
- 설정: random@29 Aircraft final seed 2·3: aircraft_final_random_k29_s2_1103_042255_db43, aircraft_final_random_k29_s3_1103_042259_2272 (L838).
- 주장(가설): K=29에서 선택 규칙이 무작위보다 낫다.
- 사전 등록 판정 규칙: Q1 rollout@29 − random@29 평균 > 0 이고 CI 하한 > 0 (확신 중간). Q2 maskedkd@29 − random@29 평균 > 0 (확신 낮음). Q3 random@29 − CE 평균 < 0 (확신 중간) (L835).
- 결과 (라운드 242): random@29 = 64.29/62.71/62.71 (평균 63.24). Q1 +3.19 [+1.59, +4.79] 참. Q2 +2.05 [+1.15, +2.94] 참. Q3 −3.19 [−6.41, +0.03] 평균 < 0, CI 0 포함. 단서: rollout@29 평균 66.43 = CE 평균 66.43 (L839).

##### H-A24 — Aircraft Efficiency 곡선의 K=49 점: rollout@49·random@49 final  [중립]
(Q1 CE보다 높은 경향이나 불확실, Q2 참, Q3 점추정 참.)
- 위치·시점: L840–L847, 라운드 243 등록·제출(등록 커밋 5dc9c48 뒤), 라운드 244 판정.
- 설정: 하네스 기준선 rollout·random@49, Aircraft final seed 1·2·3, 6 job: aircraft_final_rollout_k49_s1_1103_051925_1dd0, _s2_1103_051932_f37d, _s3_1103_051937_47c7, aircraft_final_random_k49_s1_1103_051941_6b71, _s2_1103_051945_0e0b, _s3_1103_051949_322a (L846). K=29 rollout = CE 결과를 본 뒤 고른 K라는 점을 기록 (L841).
- 주장(가설): K=49에서 rollout 가린 teacher KD가 CE를 넘는다(KD 이득 최소 예산의 바닥값).
- 사전 등록 판정 규칙: Q1 rollout@49 − CE 평균 > 0 (확신 중간). Q2 rollout@49 − random@49 평균 > 0, CI 하한 > 0 (확신 낮음). Q3 rollout@49 − maskedkd@49 평균 > 0 (확신 낮음) (L843–L844).
- 결과 (라운드 244): rollout@49 68.57/68.71/67.14 (평균 68.14), random@49 66.57/65.57/64.43 (평균 65.52). Q1 +1.71 [−0.61, +4.04] → "CE보다 높은 경향, 차이는 불확실". Q2 +2.62 [+1.19, +4.05] 참. Q3 +1.19 [−1.30, +3.68] (L847).

#### 기타 메모
- L452–L462: "이미지별 teacher 토큰 예산 (QUEUE 2026-11-01 연구 질문 전환 후)" 절 제목과 선행연구 경계는 다른 작업 범위. 이 범위의 H-C22~H-C29가 그 국면에 속한다.
- L567–L570, L849–L852: "ideas from Codex (independent)" 절(2026-11-02, 2026-11-03)은 지시대로 건너뜀.
- L484, L520, L566, L770, L780, L848: 빈 줄. 가설 id가 없는 독립 메모는 이 범위에 없다. 운영 메모(제출 실패·재제출, smoke 검사 등)는 모두 해당 가설 블록 안에 있다(H-C24 L511, H-A16 L757, H-A20 L812).
- L853부터는 다음 절 "TrustMask 강화 (QUEUE 2026-11-03 16:50 사람 결정)"이라 이 범위 밖.

### 2.3 L853–L1149: TrustMask 강화·노벨티 확인·세 게이트(H-A25–A70)
#### 범위 개요
- L853–L976 "TrustMask 강화" (QUEUE 2026-11-03 16:50 KST 사람 결정, Aircraft `stage2_explore`): v0 trustfilt의 Aircraft 기준값 재현(H-A25) → 약점 진단 분석(H-A26·27) → v1(teacher 지도를 필터 대신 신뢰 가중치로) 학습·확장(H-A28~30) → v2 이미지별 토큰 수(H-A31), 신호 2 진단(H-A32) → 후보 동결·Caltech-256 규칙(H-A33) → 23:15 A·B·C(H-A34~36, 사람의 일시 정지로 철회). 결론적으로 v1은 MaskedKD보다 "높은 경향, 차이는 불확실"에 머물러 채택되지 못했다.
- L978–L1149 "세 게이트" (QUEUE 2026-11-04 01:40 KST 새 연구 틀, 라운드 277 등록): 게이트 1 Waterbirds(H-A37), 게이트 3 frozen(H-A38), 게이트 2 cub_lt(H-A39)와, 학습 없는 기제 분석 다수(H-A40~56, H-A61~65), 빠진 대조군·재현·분해 run(H-A57~60, H-A66~70). CelebA(H-A58)는 데이터 준비 실패로 결과가 이 범위에 없다.
- 라운드는 247(L854)부터 359(L1148)까지. run id·analysis id의 시각 부분은 UTC 기준이다(L975: 라운드 263이 "14:27 UTC에 제출", 같은 라운드 run id가 1103_1424xx). 날짜는 QUEUE 표기(KST)를 따른다.
- 이 범위에 없는 것: H-A31 CUB 결과, H-A58 CelebA 결과, H-A71 이후(L1150~).

#### 노벨티 확인 (L865–L881)
- QUEUE 16:50 할 일 1, 라운드 247, 웹 검색만 사용(alphaXiv 검색은 쓰지 못함, 인용 목록 직접 확인 안 함) (L866).
- 맨 위 결론: 본질적으로 같은 방법은 못 찾았지만, MaskedKD(Son et al., ECCV 2024, arXiv 2302.10494)가 이미 "teacher 입력 마스킹 + student attention 선택"을 다뤘고 teacher attention 마스크도 비교해 student 쪽보다 나쁘다고 보고 → "공짜 student 신호로 고른다"는 노벨티가 아니다 (L866).
- 2025–26년 MaskedKD 후속 연구는 검색에 나오지 않음 (L866).
- 비교표(L868–L879): MaskedKD, SBAM, AttMask, SemMAE/MILAN, MaskDistill/DMAE, FKD/ReLabel, Beyer et al. CVPR 2022(캐시된 teacher 신호 반론), Dynamic KD, DynamicViT/EViT/ToMe, AMD/DMKD. 각 연구는 student 입력 마스킹·MIM·loss 가중 등으로 teacher 입력 토큰 선택과 다르다고 정리.
- 남는 노벨티 후보 4개(모두 미입증, L881): (1) 캐시 teacher attribution을 증강에 맞게 warp해 teacher 입력 토큰 필터로 사용(캐시·warp 자체는 ReLabel·FKD에 있음), (2) "teacher 상위 1.5K 안에서 student late-rollout이 K 선택" 조합(CUB에서 lateroll보다 낮음, H-C16), (3) shared/gap/pruned 구분과 "gap이 해롭다" 관찰(독립 기여로 약함), (4) student attention 신뢰도에 따른 마스크 전환(Dynamic KD에 아이디어 선행).

#### 세 게이트 틀 (L978–L979)
- QUEUE 2026-11-04 01:40 KST 새 연구 틀, 라운드 277 등록, 결과 전·제출 전 (L978).
- 질문: student attention으로 teacher 입력을 고르면 student 편향이 teacher 신호로 되먹여 소수 그룹이 무너지는가, 캐시 teacher 지도를 "선택" 대신 "신뢰 가중치"로 쓰면(v1) 고리를 끊는가 (L979).
- 게이트 1 = Waterbirds final, 주 지표 WGA, "teacher가 고르면 더 나쁘다"(H-A37, L981). 게이트 2 = cub_lt final, 주 지표 tail 정확도, "다른 편향에서도 같다"(H-A39, L990). 게이트 3 = Waterbirds maskedkd_frozen, "되먹임 고리인가 물려받음인가"(H-A38, L988).
- 공통 규칙: 새 선택기는 만들지 않는다. 모든 판정은 harness.compare --tier final의 같은 seed 짝 차이 평균과 t 95% CI (df 2, seed 1·2·3). 결과를 보고 seed·K·방법을 더하지 않는다 (L979).
- 소스: selectors/trustmask_v1.py(H-A28 sha), selectors/trustfilt.py(v0), selectors/maskedkd_frozen.py(사람 작성), 나머지 하네스 기준선 (L979).

---

##### H-A25 — TrustMask 기준 재현: Aircraft final K=29 trustfilt(v0) vs teacher_topk  [부정]
- 위치·시점: PROPOSALS.md L854–L863, 2026-11-03 (QUEUE 16:50 할 일 2), 등록 라운드 247, 결과 라운드 248·249
- 데이터셋·설정 / selector·parent: Aircraft final K=29; trustfilt = selectors/trustfilt.py (H-C14 소스: START 6, WIDEN 1.5, ADAPTIVE False, EARLY_ONLY False, 커밋 5e6698a), teacher_topk = 하네스 기준선. `stage2_explore` 라벨(탐색) (L854)
- 주장(가설): 강화 시도의 비교 기준으로 v0의 Aircraft 값을 얻고, v0가 rollout·teacher_topk보다 나은지 본다 (L855).
- 사전 등록 판정 규칙: Q1 trustfilt − rollout 평균 > 0 (확신 낮음), Q2 trustfilt − teacher_topk 평균 > 0 이고 CI 하한 > 0 (확신 중간), Q3 trustfilt − lateroll 평균 > 0 (확신 낮음), Q4 teacher_topk − random 평균 > 0 (확신 중간). 해석은 평균·CI 세 칸(L857–L858).
- 계획한 run·분석: trustfilt·teacher_topk × seed 1·2·3, final, 6 run (L854). 제출 run: aircraft_final_trustfilt_k29_s1_1103_074527_357e, _s2_1103_074535_db76, _s3_1103_074540_2203, aircraft_final_teacher_topk_k29_s1_1103_074554_cd8b, _s2_1103_074559_69a5, _s3_1103_074603_470b (L861)
- 결과:
  - trustfilt@29 = 66.43/65.71/64.57 (평균 65.57), 13.35 GFLOPs/img. Q1 거짓 −0.86 [−1.92, +0.21]; Q3 거짓 −0.71 [−3.62, +2.19]. 맥락: − maskedkd +0.29 [−1.87, +2.44], − CE −0.86 [−3.76, +2.05] (L862)
  - teacher_topk@29 = 65.57/66.29/64.57 (평균 65.48, 13.36 GFLOPs/img). Q2 거짓 +0.10 [−1.69, +1.88] ("높은 경향, 차이는 불확실"). Q4 참(평균) +2.24 [−0.72, +5.19] (L863)

##### H-A26 — TrustMask 약점 진단: student 신뢰도 곡선과 gap의 해악 (분석)  [중립]
- 혼재 이유: A1·A2·A3(신뢰도 전환 근거) 모두 거짓, B1·B2(gap 해악) 참.
- 위치·시점: L883–L889, 2026-11-03 (QUEUE 16:50 할 일 3), 라운드 247
- 데이터셋·설정: Aircraft, analysis/aircraft_trust_gap.py. student = Aircraft final full@196 seed 1·2·3의 epoch 25·50·final; K=29; 마스크 6개 S(lateroll), F(trustfilt), T(teacher top-K), G50(gap 섞음), SW(배치 중앙값 기준 전환), R(무작위); 이미지 bootstrap 2000회 (L883)
- 주장(가설): 강화 후보(신뢰도 전환, 필터 폭 적응, 늦은 gap)를 근거로 고르기 위해 학습 진행에 따른 overlap 변화와 gap 해악의 원인을 본다 (L884).
- 사전 등록 판정 규칙: A1 overlap@29 e25<e50<final 단조 증가(낮음), A2 e25에서 fid(S)−fid(F) CI 하한 > 0이고 final에서 CI 상한 < 0(낮음), A3 final에서 Spearman(overlap, fid(S)−fid(F)) CI 상한 < 0(중간), B1 fid(G50)−fid(F) CI 하한 > 0(낮음), B2 follow(G50)−follow(F) CI 하한 > 0(중간). 해석 분기 L886.
- 계획한 run·분석: 분석 1개, 학습 없음. analysis_aircraft_trust_gap_1103_074928_b0d8 (L888)
- 결과 (L889): A1 거짓 overlap 0.552/0.550/0.555. A2 거짓 fid(S)−fid(F) −0.26/−0.24/−0.23, CI 모두 0 아래(세 시점 모두 student 단독이 더 충실). A3 거짓 Spearman +0.22 [+0.15, +0.29](반대 방향). B1 참 +0.19 [+0.13, +0.26]. B2 참 +0.15 [+0.09, +0.21]. fid final: S 0.80, SW 0.99, F 1.04, G50 1.23, T 1.40, R 2.96. → gap 방향 닫음, 전환 후보 근거 없음; epoch 0 student는 API에 없어 못 봄.

##### H-A27 — TrustMask v1 진단: 캐시 teacher 지도를 "신뢰 추정"에 쓸 수 있나 (분석)  [중립]
- 혼재 이유: P1·P3·P4 참(cov가 충실도 예측)이나 P2 거짓(엔트로피가 훨씬 강함).
- 위치·시점: L891–L897, 2026-11-03, 라운드 248
- 데이터셋·설정: Aircraft, analysis/aircraft_trust_weight.py. student = Aircraft final lateroll@29 seed 1·2·3 e25·50·final; 마스크 S = lateroll top-29; 신호 cov·ov·smass·ent; 목표 fid·agree (L891)
- 주장(가설): v0의 약점은 teacher 지도를 손해 보는 필터에 쓰는 것 → 이미지별 신뢰 가중치(kd_weight)로 바꾸기 전에 cov가 충실도를 예측하는지 확인 (L892).
- 사전 등록 판정 규칙: P1 final Spearman(cov, fid) CI 상한 < 0(중간), P2 |ρ(cov)|−|ρ(ent)| CI 하한 > 0(낮음), P3 cov 가중 wfid − 균등 CI 상한 < 0(중간), P4 세 시점 모두 P1(중간). P1·P3 참 → v1 제출, P2 거짓이면 ent_weight도 같이 낸다 (L893–L894).
- 계획한 run·분석: analysis_aircraft_trust_weight_1103_083603_2c5c (L896)
- 결과 (L897): P1 참 −0.18 [−0.25, −0.10]. P2 거짓 −0.50 [−0.58, −0.42], ρ(ent, fid) +0.68 [+0.64, +0.72]. P3 참 −0.040 [−0.059, −0.023] (1/ent 가중은 −0.285 [−0.326, −0.244]). P4 참. 기록 ρ(ov, fid) −0.14, ρ(smass, fid) −0.12. fid(S) 0.82, agree 0.70, student 정답률 0.67. → v1과 ent_weight 함께 제출.

##### H-A28 — TrustMask v1 학습: teacher 지도를 필터 → 신뢰 가중치로 (Aircraft K=29)  [중립]
- 혼재 이유: v1 − maskedkd 평균 +1.76이나 CI 0 포함("높은 경향, 차이는 불확실"), 잠정 기준.
- 위치·시점: L899–L906, 2026-11-03, 등록 라운드 248, 결과 라운드 249·250
- 데이터셋·설정 / selector·parent: Aircraft final K=29; selectors/trustmask_v1.py (lateroll 토큰, kd_weight = cov/배치 평균, parent trustfilt, `stage2_explore`), 대조 ent_weight(하네스: MaskedKD 토큰 + 엔트로피 가중) (L899)
- 주장(가설): 필터를 없애고 cov 가중을 쓰면 MaskedKD를 이긴다.
- 사전 등록 판정 규칙: R1(주) v1 − maskedkd 평균 > 0, CI 하한 > 0(낮음); R2 v1 − lateroll 평균 > 0(낮음); R3 v1 − trustfilt 평균 > 0(중간); R4 v1 − ent_weight 기록만(토큰 규칙 혼입) (L900). 해석 L901.
- 계획한 run·분석: trustmask_v1·ent_weight × seed 1·2·3 = 6 run
- 결과:
  - v1: aircraft_final_trustmask_v1_k29_s1_1103_083809_92a4 66.71, _s2_1103_083818_f341 67.86, _s3_1103_083822_5bcd 66.57 → 평균 67.05, 13.35 GFLOPs/img. R1 +1.76 [−2.50, +6.03] (CI 하한 > 0 예측 틀림). R2 참(평균) +0.76 [−2.54, +4.06] (seed별 −0.14/+0.14/+2.29). R3 참 +1.48 [−1.09, +4.04]. → v1을 잠정 기준 TrustMask로(확정 아님). 맥락 v1 − rollout +0.62 [−1.17, +2.41], Full(68.05)보다 −1.00 (L904)
  - R4: ent_weight aircraft_final_ent_weight_k29_s1_1103_083827_9ace 66.86, _s2_1103_083831_e884 67.71, _s3_1103_083836_6aea 64.86 → 평균 66.48, 12.99 GFLOPs/img. v1 − ent_weight +0.57 [−1.91, +3.06]. ent_weight − maskedkd +1.19 [−3.32, +5.70] (L905)
  - 18:40 QUEUE 채택 기준(Aircraft·CUB 둘 다)으로는 CUB 결과가 없어 기준 아님 (L906)

##### H-A29 — 잠정 기준 v1을 Aircraft K=12에서  [중립]
- 혼재 이유: T1 평균 > 0이나 CI 0 포함; T2(CE 아래) 참.
- 위치·시점: L908–L917, 2026-11-03 (QUEUE 17:15), 등록 라운드 249, 판정 라운드 262, T3 기록 라운드 266
- 데이터셋·설정: Aircraft final K=12, trustmask_v1 (H-A28 소스 그대로)
- 주장(가설): MaskedKD가 무너지는 낮은 K에서 v1의 cov 가중 이득이 더 커야 한다 (L909).
- 사전 등록 판정 규칙: T1(주) v1@12 − maskedkd@12 평균 > 0, CI 하한 > 0(낮음); T2 v1@12 − CE 평균 < 0(높음); T3 v1@12 − trustfilt@12 평균 > 0(중간); T4 기록 (L911). 해석 L912.
- 계획한 run·분석: v1@12 × s1·2·3 + final_refs. run: aircraft_final_trustmask_v1_k12_s1_1103_093013_330f, _s2_1103_093020_777f, _s3_1103_093025_7076; trustfilt@12 s1_1103_093013_2336, s2_1103_093020_1091, s3_1103_093025_5a85; tome@12 s2_1103_093020_84da, s3_1103_093025_0e5e (L915)
- 결과: v1@12 = 65.00/64.43/63.00 (64.14). T1 +1.52 [−0.97, +4.02] ("높은 경향, 차이는 불확실"; K=29 +1.76보다 작아 "K가 작을수록 이득" 예측과 안 맞음). T2 −2.29 [−5.32, +0.75] 참. T4 − rollout@12 +1.52 [−0.84, +3.89], − random@12 +1.00 [+0.65, +1.35] (L916). T3: trustfilt@12 64.86/64.57/62.29 → 63.90, 10.431 GFLOPs/img; v1@12 − trustfilt@12 +0.24 [−0.85, +1.32] (L917)

##### H-A30 — v1@29를 CUB final에서 (범용성 채택 판정)  [중립]
- 혼재 이유: C1 평균 > 0이나 CI 0 포함 → 채택 아님, 잠정 기준 유지.
- 위치·시점: L919–L925, 2026-11-03 (QUEUE 18:40), 등록 라운드 250, 결과 라운드 255
- 데이터셋·설정: CUB final K=29, trustmask_v1 (H-A28 sha)
- 주장(가설): v1이 CUB에서도 MaskedKD보다 낫다면 기준 TrustMask로 채택.
- 사전 등록 판정 규칙: C1(주) v1 − maskedkd 평균 > 0(높음), CI 하한 > 0(중간); C2 v1 − lateroll 평균 > 0(낮음); C3 v1 − trustfilt 평균 > 0(중간). 채택 = C1 평균 > 0이고 CI 하한 > 0 (L921–L922)
- 계획한 run·분석: v1 × s1·2·3 + final_refs trustfilt@29. run: final_trustmask_v1_k29_s1_1103_095834_2518, _s2_1103_095842_a161, _s3_1103_095847_3c94; final_trustfilt_k29_s1_1103_095835_0073, _s2_1103_095842_42fd, _s3_1103_095847_a7af (L935)
- 결과 (L925): v1 = 81.50/81.00/81.33 (81.28), 13.34 GFLOPs/img. C1 +1.06 [−1.03, +3.14]. C2 −0.11 [−1.98, +1.76]. C3 +0.39 [−0.57, +1.35]. → "두 데이터셋 모두 높은 경향, 차이는 불확실", 채택 아님. CUB 이득은 lateroll 토큰 규칙에서 오고 가중치 기여는 불확실(Aircraft +0.76, CUB −0.11).

##### H-A31 — TrustMask v2: 이미지별 토큰 수(teacher 지도 집중도, 세 그룹) + 대조 v2r  [중립]
- 중립 이유: Aircraft는 seed 3개가 끝나지 않아 "미실행", CUB 결과는 이 범위에 기록 없음.
- 위치·시점: L927–L936, 2026-11-03 (QUEUE 18:40 정정), 등록 라운드 250, 기록 라운드 267
- 데이터셋·설정 / selector: Aircraft·CUB final K=29; selectors/trustmask_v2.py (캐시 teacher 지도 엔트로피 순위로 셋 → 가중 2/3·1·4/3, allocate(kmin=1), 실제 약 19.7/29/38.3 토큰; 이미지 안 선택·kd 가중은 v1), 대조 selectors/trustmask_v2r.py (무작위 그룹), rand_alloc 기록만 (L928–L929)
- 주장(가설): 지도가 퍼진 이미지에 토큰을 더 주면 근거를 덜 잃는다(사람 노트 "얼마나?") (L930).
- 사전 등록 판정 규칙: V1(주) v2 − maskedkd 평균 > 0 (각 데이터셋, 중간); V2 v2 − v2r 평균 > 0(낮음); V3 v2 − v1 평균 > 0(낮음); V4 기록. 채택 = V1 두 데이터셋 평균 > 0 + 하나 이상 CI 하한 > 0 + V2 두 데이터셋 평균 > 0 (L931–L932)
- 계획한 run·분석: 18 run. Aircraft: aircraft_final_trustmask_v2_k29_s1_1103_095851_4cd0, _s2_1103_095900_c4a8, _s3_1103_095905_1e14; v2r s1_1103_095909_3cf5, s2_1103_095914_a769, s3_1103_095919_ebb9; rand_alloc s1_1103_100006_0690, s2_1103_100011_297e, s3_1103_100015_e216. CUB: final_trustmask_v2_k29_s1_1103_095927_e7db, _s2_1103_095932_58e7, _s3_1103_095936_ddb7; v2r s1_1103_095941_713b, s2_1103_095946_94d8, s3_1103_095950_3bf0; rand_alloc s1_1103_100019_837a, s2_1103_100027_fe35, s3_1103_100031_f4ab (L935)
- 결과: Aircraft는 v2 seed 1·2만 끝남(66.00, 67.71), 나머지 7개는 QUEUE 23:30에 사람이 지움. n=2 v2 − maskedkd +1.29 [−24.13, +26.70] → "미실행", 판정 안 함 (L936). CUB 결과는 PROPOSALS 이 범위에 기록 없음.

##### H-A32 — 신호 2(가린 teacher 오답 이력) 진단: 지속되나, 토큰을 더 주면 고쳐지나 (분석)  [부정]
- 위치·시점: L937–L945, 2026-11-03, 등록 라운드 251, 판정 라운드 261
- 데이터셋·설정: Aircraft, analysis/aircraft_signal2_fixable.py; student = Aircraft final trustmask_v1@29 seed 1·2·3; 이력 = e25·e50의 K=29 가린 teacher 오답 평균; 결과 = final student, K = 19/29/39; 배분 uniform·sig2·sig1·random (L937–L939)
- 주장(가설): 오답 이력이 높은 이미지에 토큰을 더 주면 가린 teacher가 고쳐진다(v3 후보 근거).
- 사전 등록 판정 규칙: P1 Spearman(이력, final 오답) CI 하한 > 0(높음); P2 sig2 − uniform (ok) CI 하한 > 0(중간); P3 sig2 − random CI 하한 > 0(중간); P4 sig2 − uniform (fid) CI 상한 < 0(낮음); P2b full_right 부분집합에서 P2(중간) (L940). 해석 L941.
- 계획한 run·분석: analysis_aircraft_signal2_fixable_1103_101502_53d0 (L944)
- 결과 (L945): P1 참 0.93 [0.91, 0.95]. P2 거짓 −0.042 [−0.063, −0.021]. P3 거짓 −0.013 [−0.027, +0.002]. P4 거짓 +0.052 [−0.010, +0.114]. P2b 거짓 −0.054 [−0.081, −0.029]. 기록: sig2 − sig1 −0.011 [−0.034, +0.011], 상위 ⅓ 이득 0.150, 하위 ⅓ 손실 0.276, 상위 ⅓ full teacher 오답 0.551. → 신호 2로 토큰을 옮기지 않는다(v3 후보에서 뺌).

##### H-A33 — 최종 후보 동결 규칙 + Caltech-256 held-out 판정 규칙 (규칙 항목)  [중립]
- 중립 이유: 방법이 아닌 규칙; 동결은 보류되어 실행 기록 없음.
- 위치·시점: L947–L954, 2026-11-03 (QUEUE 20:50 마감 계획), 등록 라운드 256, 추가 라운드 263
- 데이터셋·설정: 동결 시각 11/4 11:00 KST(늦어도 12:00 KST); 후보 = CUB·Aircraft 둘 다 K=29 final seed 1·2·3 끝난 TrustMask 버전 (L948)
- 주장(가설): 규칙 (1) 18:40 채택 기준 통과 버전 중 최신, (2) 없으면 min(Aircraft, CUB)(v − maskedkd@29)가 가장 큰 버전(0.10 %p 이내 동점 → 구성요소 적은 버전) (L948)
- 사전 등록 판정 규칙: Caltech-256 게이트 Full − CE 평균 +1.0 이하이면 "참고"(L950). H1(주) 후보 − maskedkd@29 평균 > 0(중간), CI 하한 > 0(낮음); H2 기록. 해석 "같은 방향"/"확인"/"같은 방향이 아니다"; 후보 − rollout ≤ 0이면 숨기지 않고 적음 (L951–L952)
- 계획한 run·분석: 동결 직후 Caltech-256 후보·maskedkd·rollout@29 s1·2·3 + CE·Full s2·3, priority 5, final 20 epoch (L949). 라운드 263 추가: 후보 집합에 trustmask_v1m(H-A34) 포함 (L954)
- 결과: PROPOSALS에 Caltech 결과 기록 없음. L975에 "H-A33 후보 집합의 v1m 추가도 동결이 보류되어 효력이 없다".

##### H-A34 — 신뢰 가중치를 MaskedKD 토큰에 꽂기: trustmask_v1m@29  [중립]
- 중립 이유: 철회(결과 없음).
- 위치·시점: L956–L961, 결과 L975, 2026-11-03 (QUEUE 23:15 A), 라운드 263, 철회 라운드 264
- 데이터셋·설정 / selector·parent: CUB·Aircraft final K=29; selectors/trustmask_v1m.py (MaskedKD 토큰, kd_weight = cov/배치 평균), parent maskedkd (L956)
- 주장(가설): 신뢰 가중치는 MaskedKD에 꽂는 부품으로도 개선한다.
- 사전 등록 판정 규칙: M1(주) v1m − maskedkd 평균 두 데이터셋 모두 > 0(낮음), CI 하한 > 0 하나 이상(낮음); M2 v1 − v1m 기록; M3 v1m − ent_weight(Aircraft) 기록. 해석 L959.
- 계획한 run·분석: 6 run: final_trustmask_v1m_k29_s1_1103_142436_f401, _s2_1103_142441_30be, _s3_1103_142445_76b9, aircraft_final_trustmask_v1m_k29_s1_1103_142452_6d4d, _s2_1103_142457_bec2, _s3_1103_142502_701a (L974)
- 결과: QUEUE 11-03 23:30 "일시 정지"(사람 커밋 225fd25)로 철회, 24 job 모두 시작 전 삭제, 판정 안 함 (L975).

##### H-A35 — 토큰 줄이기: trustmask_v1@20 vs maskedkd@20 (분석용)  [중립]
- 중립 이유: 철회(결과 없음).
- 위치·시점: L963–L968, 2026-11-03 (QUEUE 23:15 B), 라운드 263, 철회 라운드 264
- 데이터셋·설정: CUB·Aircraft final K=20, v1(H-A28 sha), maskedkd@20; final_refs는 내지 않음 (L963)
- 주장(가설): v1@20이 maskedkd@29와 같은 정확도를 더 적은 GFLOPs로 낸다.
- 사전 등록 판정 규칙: S1(주) v1@20 − maskedkd@29 평균 ≥ −0.5 %p("평균으로 같다"), 확인은 CI 하한 ≥ −0.5; S2 v1@20 − maskedkd@20 평균 > 0(중간). 예측 S1 CUB 낮음·Aircraft 중간 (L965–L966)
- 계획한 run·분석: 12 run (final_trustmask_v1_k20_s1_1103_142523_920d 등, L974)
- 결과: 철회, 판정 안 함 (L975). 보탬(L976): CUB screen seed 0 K=20 lateroll 82.00, rollout 79.83, maskedkd 78.00을 "이미 아는 것"에 빠뜨렸다고 기록.

##### H-A36 — 신호 대조군: trustmask_v1s@29 (가중치 섞기)  [중립]
- 중립 이유: 철회(결과 없음).
- 위치·시점: L970–L973, 2026-11-03 (QUEUE 23:15 C), 라운드 263, 철회 라운드 264
- 데이터셋·설정 / selector·parent: CUB·Aircraft final K=29; selectors/trustmask_v1s.py (v1 가중치를 배치 안 torch.randperm으로 섞음), parent trustmask_v1 (L970)
- 주장(가설): v1의 효과가 "어떤 이미지를 덜 믿는가(신호)"에서 온다.
- 사전 등록 판정 규칙: C1(주) v1 − v1s 평균 두 데이터셋 모두 > 0(낮음), CI 하한 > 0 하나 이상(낮음); C2 v1s − lateroll 기록 (L971–L972)
- 계획한 run·분석: 6 run: final_trustmask_v1s_k29_s1_1103_142615_95ad, _s2_1103_142620_4730, _s3_1103_142624_52c5, aircraft_final_trustmask_v1s_k29_s1_1103_142629_c1e8, _s2_1103_142634_c265, _s3_1103_142639_5be7 (L974)
- 결과: 철회, 판정 안 함 (L975).

##### H-A37 — 게이트 1 (Waterbirds): "teacher가 고르면 더 나쁘다"  [중립]
- 혼재 이유: P1(teacher 선택보다 나음) 불성립 → 노벨티 없음; P2(MaskedKD보다 나음) 성립.
- 위치·시점: L981–L987, 2026-11-04 (QUEUE 01:40 KST), 등록 라운드 277, 결과 라운드 281, 정정·보탬 라운드 282
- 데이터셋·설정: Waterbirds final K=29(판정)·K=12(기록); trustmask_v1, teacher_topk, maskedkd, rollout, trustfilt(K=29·12), maskedkd_frozen. 기존 run: waterbirds_final_maskedkd_k29_s1_1031_201502_4be8, waterbirds_final_rollout_k29_s1_1031_201502_e135 (L981)
- 주장(가설): v1이 teacher_topk와 maskedkd 모두보다 WGA가 높다.
- 사전 등록 판정 규칙: P1 v1 − teacher_topk WGA CI 하한 > 0 (평균 > 0 중간, CI 낮음); P2 v1 − maskedkd WGA CI 하한 > 0 (평균 > 0 높음, CI 중간). P1·P2 참 → 노벨티 근거 (L982–L985)
- 계획한 run·분석: priority 9(K=29 v1·teacher_topk s1–3, maskedkd·rollout s2·3) → 8(frozen) → 7(K=12) → 6(trustfilt) (L981)
- 결과 (L986): P1 −2.01 [−6.32, +2.31] 불성립(노벨티 없음). P2 +23.81 [+22.73, +24.89] 성립(라운드 282에 상한 반올림 +24.88→+24.89 정정). 기록 v1 − rollout +0.25 [−3.65, +4.14]. 보탬(L987): 등록은 "test WGA"였으나 판정은 val WGA(val_wga_last)로 함(test_eval은 사람 전용).

##### H-A38 — 게이트 3 (Waterbirds K=29): 되먹임 고리인가 물려받음인가  [긍정]
- 위치·시점: L988–L989, 2026-11-04, 결과 라운드 283
- 데이터셋·설정: Waterbirds final K=29, maskedkd_frozen@29 s1·2·3 (selectors/maskedkd_frozen.py, 사람 작성)
- 주장(가설): online maskedkd의 WGA 붕괴는 학습 중 student attention이 되먹이는 "고리" 때문이다.
- 사전 등록 판정 규칙: online − frozen WGA CI 상한 < 0 → "고리"; CI 0 포함 → "물려받음". 예측 평균 < 0 중간, CI 상한 < 0 낮음 (L988)
- 계획한 run·분석: frozen@29 s1·2·3 (H-A37 (2))
- 결과 (L989): online − frozen −22.81 [−26.69, −18.93] → "고리" 성립. 기록 frozen − rollout −0.75 [−9.30, +7.80], frozen 15.36 GFLOPs/img.

##### H-A39 — 게이트 2 (cub_lt K=29, tail 정확도): "다른 편향에서도 같다"  [긍정]
- 비고: 게이트 판정 P1·P2 성립; 라운드 304에 더한 P3(v0)는 불성립.
- 위치·시점: L990–L992, 2026-11-04, 등록 라운드 277, 추가 라운드 304 (QUEUE 11-04 08:50 KST), 결과 라운드 321
- 데이터셋·설정: cub_lt final K=29, 주 지표 tail 정확도(metrics wga, group 1); 게이트(KD>CE) 생략 (L990)
- 주장(가설): 클래스 빈도 편향에서도 tail에서 maskedkd < rollout ≈ teacher_topk < v1 ≤ full.
- 사전 등록 판정 규칙: P1 v1 − maskedkd tail CI 하한 > 0 (낮음); P2 v1 − teacher_topk tail 평균 > 0 (중간); P3(추가) v0 − maskedkd tail CI 하한 > 0 (낮음~중간); tome 기록만 (L990–L991)
- 계획한 run·분석: ce, full, maskedkd, rollout, teacher_topk, trustmask_v1 × s1·2·3 = 18, + trustfilt·tome × s1·2·3 = 24 job, priority 4
- 결과 (L992, tail = val_wga_last): P1 성립 +6.33 [+1.72, +10.94]. P2 성립(평균) +4.22 [−0.63, +9.08]. P3 불성립 +3.33 [−3.44, +10.11]. 기록 tome − maskedkd −14.67 [−16.86, −12.48]; Full − CE +8.11 [+4.66, +11.57].

##### H-A40 — 스냅샷별·그룹별 KD 목표 품질, MaskedKD vs v1 (Waterbirds 분석)  [중립]
- 혼재 이유: P1 참, P2·P3 거짓.
- 위치·시점: L993–L996, 2026-11-04 (QUEUE 01:40 "분석"), 라운드 286
- 데이터셋·설정: Waterbirds, analysis/wb_feedback_snapshots.py; maskedkd@29·trustmask_v1@29 s1·2·3의 e25·e50·final student, 증강 없는 val; bootstrap 2000회 (L993)
- 주장(가설): student 선택 → 소수 그룹에서 틀린 KD 목표가 WGA 붕괴의 기제이며 학습이 갈수록 심해진다.
- 사전 등록 판정 규칙: P1(주) final maskedkd − v1 t_acc 그룹 1·2 둘 다 CI 상한 < 0 (중간~높음); P2 coverage 같은 조건(중간); P3 소수 그룹 DiD t_acc CI 상한 < 0 (낮음) (L994)
- 계획한 run·분석: analysis_wb_feedback_snapshots_1103_202250_390b (L996)
- 결과 (L996): P1 참 그룹 1 −0.069 [−0.094, −0.044], 그룹 2 −0.281 [−0.353, −0.211]. P2 거짓 그룹 1 −0.0001 [−0.0013, +0.0011], 그룹 2 −0.0064 [−0.0093, −0.0036]. P3 거짓 DiD −0.005 [−0.026, +0.017]; e25 그룹 2 차이 이미 −0.261.

##### H-A41 — 다섯 방법의 KD 목표 품질이 게이트 1 WGA 순서를 설명하는가 (분석)  [부정]
- 위치·시점: L997–L1000, 2026-11-04, 라운드 288
- 데이터셋·설정: Waterbirds, analysis/wb_method_targets.py; maskedkd, rollout, teacher_topk, v1, v0 @29 s1·2·3의 e25·final student. 근거 WGA: v0 72.68 > teacher_topk 64.41 > v1 62.40 ≈ rollout 62.16 > maskedkd 38.59 (L997)
- 주장(가설): 가린 teacher의 소수 그룹 정확도가 방법별 WGA 순서를 설명한다; v0 우위는 목표 정확도 때문이 아니다.
- 사전 등록 판정 규칙: P1(주) 그룹 최소 t_acc와 WGA의 다섯 방법 Spearman ≥ 0.9 (중간); P2 v0 − teacher_topk t_acc 그룹 1·2 둘 다 CI 하한 ≤ 0 (중간) (L998)
- 계획한 run·분석: analysis_wb_method_targets_1103_210529_5746 (L1000)
- 결과 (L1000): P1 거짓 Spearman 0.30 (그룹 최소 정확도 rollout 0.582, v0 0.576, v1 0.494, teacher_topk 0.436, maskedkd 0.211). P2 거짓 그룹 1 +0.123 [+0.083, +0.164], 그룹 2 +0.140 [+0.065, +0.218] (v0 목표가 더 맞음). salign 차이 그룹 1 +0.102, 그룹 2 +0.125.

##### H-A42 — 고리가 student attention 자체를 바꾸는가 (게이트 3 기제 분석)  [부정]
- 위치·시점: L1001–L1004, 2026-11-04, 라운드 289
- 데이터셋·설정: Waterbirds, analysis/wb_frozen_attention.py; maskedkd@29·maskedkd_frozen@29 s1·2·3 e25·e50·final, 두 쪽 모두 자기 마지막 블록 CLS attention 상위 29 (L1001)
- 주장(가설): online 학습이 student attention을 소수 그룹에서 나쁜 teacher 입력으로 만든다.
- 사전 등록 판정 규칙: P1(주) final online − frozen t_acc 그룹 1·2 둘 다 CI 상한 < 0 (중간); P2 e25에서 같은 조건(중간) (L1002)
- 계획한 run·분석: analysis_wb_frozen_attention_1103_211510_4fc9 (L1004)
- 결과 (L1004): P1 거짓 그룹 1 −0.001 [−0.021, +0.020], 그룹 2 −0.198 [−0.261, −0.143]. P2 거짓 e25 그룹 1 +0.004 [−0.015, +0.024], 그룹 2 −0.193 [−0.256, −0.133]. 그룹 3 final −0.070 [−0.115, −0.025]. 차이는 그룹 2에만 크고 e25에 이미 있음.

##### H-A43 — 학습이 남긴 student 편향이 자기 attention에 보이는가 (일곱 방법 순위 분석)  [긍정]
- 비고: 두 예측 참이나 상관은 주로 maskedkd 한 방법이 만듦.
- 위치·시점: L1005–L1008, 2026-11-04, 라운드 290
- 데이터셋·설정: Waterbirds, analysis/wb_own_attention_rank.py; maskedkd·maskedkd_frozen·rollout·teacher_topk·v1·trustfilt @29, ce @0, s1·2·3 = 21 student, 공통 규칙(자기 마지막 블록 CLS attention 상위 29) (L1005)
- 주장(가설): student attention의 teacher-입력 품질이 그 student의 편향 지표다.
- 사전 등록 판정 규칙: P1(주) 최악 그룹 t_acc와 run WGA ρ ≥ 0.5 (낮음~중간); P2 maskedkd 최저(중간) (L1006)
- 계획한 run·분석: analysis_wb_own_attention_rank_1103_212511_cb38 (L1008)
- 결과 (L1008): P1 참(점 추정) ρ 0.514 [0.069, 0.838]. P2 참 maskedkd 0.213. coverage ρ 0.410 [−0.096, 0.735]; maskedkd 뺀 18 run ρ 0.228 [−0.305, 0.666] / 0.071 [−0.414, 0.521].

##### H-A44 — 소수 그룹에서 KD 신호가 student를 정답 쪽으로 끄는가 (pull 분석)  [부정]
- 위치·시점: L1009–L1012, 2026-11-04, 라운드 291
- 데이터셋·설정: Waterbirds, analysis/wb_kd_pull.py; 다섯 방법 @29 s1·2·3 = 15 run, e25·final; pull = p_T^mask(y) − p_S(y) (L1009)
- 주장(가설): student 상태까지 넣은 KD 신호 방향이 WGA 순위를 따른다.
- 사전 등록 판정 규칙: P1(주) e25 소수 그룹 pull과 WGA ρ ≥ 0.5 (낮음); P2 trustfilt에서 pull 최대(낮음) (L1010)
- 계획한 run·분석: analysis_wb_kd_pull_1103_213452_8fe8 (L1012)
- 결과 (L1012): P1 거짓 ρ −0.468 [−0.618, 0.000] (반대 방향). P2 거짓 최대 trustmask_v1 +0.106; trustfilt −0.043, teacher_topk −0.077. pt ρ −0.368, ps ρ +0.521, maskedkd 뺀 pull ρ −0.594 [−0.783, +0.021].

##### H-A45 — WGA 차이가 student 특징의 배경 정보에 있는가 (place 탐침)  [부정]
- 위치·시점: L1013–L1016, 2026-11-04, 라운드 292
- 데이터셋·설정: Waterbirds, analysis/wb_student_place_probe.py; H-A43과 같은 21 student; class-balanced ridge 탐침(lam 100, 2-fold) place_bacc (L1013)
- 주장(가설): 배경 정보를 많이 담은 student일수록 WGA가 낮다.
- 사전 등록 판정 규칙: P1(주) ρ ≤ −0.5 (중간); P2 maskedkd에서 place_bacc 최고(중간) (L1014)
- 계획한 run·분석: analysis_wb_student_place_probe_1103_214434_3809 (L1016)
- 결과 (L1016): P1 거짓 ρ −0.181 [−0.518, +0.260]; maskedkd 뺀 −0.164 [−0.538, +0.358]. P2 거짓 최대 teacher_topk 0.949 (maskedkd 0.944). 모든 student 0.92–0.95, teacher 0.953.

##### H-A46 — WGA 차이가 분류기(마지막 층)에 있는가 (머리 재학습)  [긍정]
- 위치·시점: L1017–L1020, 2026-11-04, 라운드 293
- 데이터셋·설정: Waterbirds, analysis/wb_head_refit.py; 같은 21 student의 pre-logit 특징에 마지막 선형층만 ridge(lam 100) 재학습, grp(DFR식)·cls 두 가중 (L1017)
- 주장(가설): 방법 사이 WGA 차이의 대부분이 머리에 있다.
- 사전 등록 판정 규칙: P1(주) grp refit WGA 방법 평균 sd ≤ 원래 sd의 절반(중간); P2 grp gain 최대 = maskedkd(중간-높음) (L1018)
- 계획한 run·분석: analysis_wb_head_refit_1103_215422_2d0d (L1020)
- 결과 (L1020): P1 참 sd 10.86 → grp 0.99 (cls 0.88). P2 참 maskedkd +47.62 (38.59 → 86.22). refit WGA 86.2–88.9, teacher 89.47. ρ(grp, val WGA) +0.118 [−0.442, +0.549]. caveat: val이 train보다 덜 치우침.

##### H-A47 — 머리 차이가 문턱(logit 치우침) 하나뿐인가  [긍정]
- 위치·시점: L1021–L1024, 2026-11-04, 라운드 294
- 데이터셋·설정: Waterbirds, analysis/wb_head_threshold.py; 같은 21 student, 원래 머리 logit 차 d에 2-fold 클래스 균형 문턱 (L1021)
- 주장(가설): 방향은 그대로 두고 문턱만 옮겨도 방법 사이 차이가 대부분 사라진다.
- 사전 등록 판정 규칙: P1(주) thr WGA sd ≤ orig sd 절반(낮음-중간); P2 thr gain 최대 = maskedkd(중간) (L1022)
- 계획한 run·분석: analysis_wb_head_threshold_1103_220306_9e71 (L1024)
- 결과 (L1024): P1 참 sd 10.86 → 1.64. P2 참 maskedkd +32.51 (38.59 → 71.10). 모든 run t < 0, maskedkd t/sd −0.62. thr WGA 71.1–75.8로 H-A46 전체 재학습(86–89)보다 13–15%p 낮음.

##### H-A48 — student 머리 치우침이 가린 teacher 목표의 클래스 쏠림에서 오는가  [긍정]
- 비고: 예측 참이나 maskedkd 목표는 안 가린 teacher와 거의 같음(아래).
- 위치·시점: L1026–L1029, 2026-11-04, 라운드 295
- 데이터셋·설정: Waterbirds, analysis/wb_target_prior.py; 다섯 방법 @29 s1·2·3 = 15 run, e25·final; qT_ep, qS, dS (L1026)
- 주장(가설): 가린 teacher가 waterbird 확률을 덜 주는 run일수록 student도 덜 준다.
- 사전 등록 판정 규칙: P1(주) ρ(qT_25, qS) ≥ 0.5 (낮음-중간); P2 qT_25 최저 = maskedkd(중간) (L1027)
- 계획한 run·분석: analysis_wb_target_prior_1103_221139_759f (L1029)
- 결과 (L1029): P1 참 +0.882 [+0.650, +0.979]. P2 참 maskedkd 0.198. 단 안 가린 teacher 0.202, teacher_topk 0.327, trustfilt 0.309; ρ는 사실상 방법 묶음 순위.

##### H-A49 — v1 KD 가중치가 목표의 클래스 쏠림을 소수 클래스 쪽으로 옮기는가  [부정]
- 위치·시점: L1030–L1033, 2026-11-04, 라운드 296
- 데이터셋·설정: Waterbirds, analysis/wb_v1_weight_prior.py; trustmask_v1@29 s1·2·3(주), maskedkd@29(기록); r = waterbird/landbird 평균 가중치 비, qTw (L1030)
- 주장(가설): waterbird 이미지가 더 큰 가중치를 받아 v1 목표가 소수 클래스로 재가중된다.
- 사전 등록 판정 규칙: P1(주) v1 e25 r CI 하한 > 1 세 seed 모두(낮음-중간); P2 qTw_25 ≥ 0.231(낮음) (L1031)
- 계획한 run·분석: analysis_wb_v1_weight_prior_1103_222054_e137 (L1033)
- 결과 (L1033): P1 거짓 r 0.991 [0.973, 1.010], 0.993 [0.975, 1.010], 0.992 [0.973, 1.012]. P2 거짓 qTw_25 0.205 < 0.231 (가중 전 0.208).

##### H-A50 — v1 KD 가중치가 가린 teacher가 틀린 이미지의 가중을 낮추는가  [중립]
- 혼재 이유: P1 참(작음), P2 거짓.
- 위치·시점: L1034–L1037, 2026-11-04, 라운드 297
- 데이터셋·설정: Waterbirds, analysis/wb_v1_weight_trust.py; v1@29(주)·maskedkd@29(기록) s1·2·3, e25·final; rho = Spearman(w, pt), dacc_m (L1034)
- 주장(가설): v1 가중치가 맞는 목표를 더 믿게 하고, 소수 그룹에서도 그렇다.
- 사전 등록 판정 규칙: P1(주) v1 e25 rho CI 하한 > 0 세 seed 모두(중간); P2 dacc_m_25 > 0(낮음-중간) (L1035)
- 계획한 run·분석: analysis_wb_v1_weight_trust_1103_223000_7c97 (L1037)
- 결과 (L1037): P1 참 +0.121 [+0.062, +0.177], +0.094 [+0.040, +0.148], +0.072 [+0.014, +0.129]. P2 거짓 −0.0036. → "전체로는 (아주 약하게) 더 믿지만 소수 그룹에서는 아니다". rmin_25 0.938.

##### H-A51 — 남긴 토큰 집합의 어떤 성질이 그룹 2 가린 teacher 정오를 가르는가  [중립]
- 혼재 이유: P1 참(작음), P2 거짓.
- 위치·시점: L1038–L1041, 2026-11-04, 라운드 298
- 데이터셋·설정: Waterbirds, analysis/wb_kept_set_shape.py; maskedkd@29·maskedkd_frozen@29 s1·2·3 final; jac, cov, disp (L1038)
- 주장(가설): online student attention은 teacher 지도와 집합으로 덜 겹치고, 집합 겹침이 질량 coverage보다 정오를 더 잘 가른다.
- 사전 등록 판정 규칙: P1(주) 그룹 2 online − frozen jac CI 상한 < 0 (중간); P2 Spearman(jac, pt) − Spearman(cov, pt) CI 하한 > 0 (낮음-중간) (L1039)
- 계획한 run·분석: analysis_wb_kept_set_shape_1103_223942_aae1 (L1041)
- 결과 (L1041): P1 참 −0.0128 [−0.0216, −0.0036]. P2 거짓 −0.023 [−0.094, +0.057]. 기록 disp 그룹 2 +0.373 [+0.292, +0.456], Spearman(disp, pt) −0.198 [−0.307, −0.084].

##### H-A52 — 그룹 2 하락은 "online만 고른 토큰이 해롭다"인가 "frozen 토큰이 빠졌다"인가 (토큰 교환)  [긍정]
- 위치·시점: L1042–L1045, 2026-11-04, 라운드 299
- 데이터셋·설정: Waterbirds, analysis/wb_token_swap.py; H-A51과 같은 student; 집합 O, F, I, D_O, D_F (L1042)
- 주장(가설): online만 고른 토큰이 frozen만 고른 토큰보다 y 증거가 약하고, 공통 핵에 더하면 p(y)를 떨어뜨린다.
- 사전 등록 판정 규칙: P1(주) 그룹 2 pt(D_O) − pt(D_F) CI 상한 < 0 (중간); P2 그룹 2 pt(O) − pt(I) CI 상한 < 0 (낮음-중간) (L1043)
- 계획한 run·분석: analysis_wb_token_swap_1103_224939_ca8c (L1045)
- 결과 (L1045): P1 참 −0.185 [−0.223, −0.152]. P2 참 −0.144 [−0.176, −0.110]. → "해로운 추가". 기록 pt(F) − pt(I) +0.012 [−0.016, +0.042], Spearman +0.61 [+0.48, +0.72], 평균 |D| 11.9.

##### H-A53 — online만 고른 토큰이 teacher를 student 자신의 예측 쪽으로 끄는가 (자기 확인)  [중립]
- 혼재 이유: P1은 규칙상 참이나 그룹별로 보면 클래스 비율 때문으로 재해석; P2 거짓.
- 위치·시점: L1046–L1049, 2026-11-04, 라운드 300
- 데이터셋·설정: Waterbirds, analysis/wb_self_confirm.py; H-A52와 같은 student·집합; conf_O, conf_F, d_pt (L1046)
- 주장(가설): online student는 자기 예측을 확인하는 토큰을 teacher에 보낸다.
- 사전 등록 판정 규칙: P1(주) val 전체 conf_O CI 하한 > 0 (중간); P2 그룹 2 (틀림 − 맞음) d_pt CI 상한 < 0 (낮음-중간) (L1047)
- 계획한 run·분석: analysis_wb_self_confirm_1103_225942_0b94 (L1049)
- 결과 (L1049): P1 참 conf_O +0.069 [+0.058, +0.080], conf_F −0.053 [−0.064, −0.041]. 그러나 conf_O 그룹 3 −0.065 [−0.095, −0.034], conf_F 그룹 2·3 +0.08 → 합산 +는 landbird 78% 비율 때문, 실제는 예측과 무관한 landbird 쏠림. P2 거짓 +0.048 [−0.021, +0.119].

##### H-A54 — online만 고른 토큰의 landbird 쏠림은 학습을 따라 자라는가  [중립]
- 혼재 이유: P1 거짓(자라지 않음), P2 참(e25에 이미 있음).
- 위치·시점: L1050–L1053, 2026-11-04, 라운드 301
- 데이터셋·설정: Waterbirds, analysis/wb_pull_growth.py; maskedkd@29·frozen@29 s1·2·3, 같은 epoch(e25·e50·final) 두 student; land (L1050)
- 주장(가설): 다수 클래스 쏠림이 학습 후반에 쌓인다(고리의 시간 순서).
- 사전 등록 판정 규칙: P1(주) land final − e25 CI 하한 > 0인 그룹이 4개 중 3개 이상(낮음-중간); P2 e25 그룹 2 land CI 하한 > 0 (중간) (L1051)
- 계획한 run·분석: analysis_wb_pull_growth_1103_230949_88eb (L1053)
- 결과 (L1053): P1 거짓 그룹 1만 +0.026 [+0.007, +0.045]; 그룹 2 −0.059 [−0.094, −0.025]. P2 참 +0.244 [+0.210, +0.278]. → "고리가 있다면 학습 초반(e25 전)에 생긴다".

##### H-A55 — landbird 쏠림은 토큰 규칙의 성질인가 maskedkd student의 성질인가 (2×2)  [긍정]
- 위치·시점: L1055–L1058, 2026-11-04, 라운드 302
- 데이터셋·설정: Waterbirds, analysis/wb_rule_vs_student.py; maskedkd@29·v1@29 s1·2·3 e25(판정)·final; 같은 student 안 L(마지막 블록 CLS) vs R(블록 6..11 rollout) (L1055)
- 주장(가설): 같은 student 안에서도 마지막 블록 규칙이 landbird 쪽 토큰을 고르며, 학습 방법과 무관하다.
- 사전 등록 판정 규칙: P1(주) maskedkd student e25 그룹 2 land CI 하한 > 0 (중간); P2 v1 student e25 같은 조건(낮음-중간) (L1056)
- 계획한 run·분석: analysis_wb_rule_vs_student_1103_231927_bae0 (L1058)
- 결과 (L1058): P1 참 +0.236 [+0.192, +0.278]. P2 참 +0.150 [+0.106, +0.195]. → 쏠림은 주로 마지막 블록 CLS attention 규칙의 성질. maskedkd student에서 더 큼(e25 +0.086 [+0.051, +0.122], final +0.175).

##### H-A56 — landbird 쏠림은 마지막 블록만의 성질인가 깊이를 따라 커지는가  [중립]
- 혼재 이유: P1·P2 판정은 참이나 블록별 값이 깊이에 단조가 아니어서 기록 해석을 "단일 블록 CLS attention 대부분"으로 고침.
- 위치·시점: L1059–L1062, 2026-11-04, 라운드 303
- 데이터셋·설정: Waterbirds, analysis/wb_block_depth_pull.py; H-A55와 같은 student, 블록 b = 6..11별 B_b vs R; last_vs_rest (L1059)
- 주장(가설): 마지막 블록이 앞 블록보다 더 landbird 쪽으로 끈다.
- 사전 등록 판정 규칙: P1(주) maskedkd e25 그룹 2 last_vs_rest CI 하한 > 0 (중간); P2 land_b 최대 블록 = 11 (낮음-중간) (L1060)
- 계획한 run·분석: analysis_wb_block_depth_pull_1103_232920_8f0a (L1062)
- 결과 (L1062): P1 참 +0.127 [+0.095, +0.158]. P2 참(점 추정) 블록 11 +0.236 (블록 10 +0.220과 CI 겹침). 블록 6·7·10 +0.18~+0.22, 블록 9 −0.090. v1 student 최대 블록 7.

##### H-A57 — 빠진 대조군 lateroll (Waterbirds final): v0 이득은 teacher 영역인가 lateroll인가  [긍정]
- 위치·시점: L1063–L1065, 2026-11-04 (QUEUE 09:10 KST), 등록 라운드 305, 철회 라운드 306, 재제출 라운드 322, 결과 라운드 324·325
- 데이터셋·설정 / selector: Waterbirds final, selectors/lateroll.py 기본 인자, K=29·12; 주 지표 val WGA (L1063)
- 주장(가설): v0(trustfilt) − lateroll WGA > 0 (teacher 영역이 lateroll 위에 더한다). 기록 항목(판정 아님).
- 사전 등록 판정 규칙: CI 하한 > 0 → "teacher 영역이 lateroll 위에 더한다"; CI 0 포함 → "v0 이득은 대부분 lateroll"; CI 상한 < 0 → "깎는다". 예측 평균 > 0 중간, CI 하한 > 0 낮음; lateroll − rollout 평균 > 0 낮음 (L1063)
- 계획한 run·분석: waterbirds_final_lateroll_k29_s1_1104_025003_b396, _s2_1104_025008_c94e, _s3_1104_025012_629b, waterbirds_final_lateroll_k12_s1_1104_025017_463f, _s2_1104_025021_d386, _s3_1104_025026_0de9 (L1063; CelebA boot STOPPED로 GPU가 놀아 재제출)
- 결과: K=29 v0 − lateroll +8.77 [+4.07, +13.47] → "teacher 영역이 lateroll 위에 더한다"; clean acc +0.22 [−0.41, +0.86]; lateroll − rollout +1.75 [−0.40, +3.90]; lateroll − maskedkd +25.31 [+19.92, +30.71] (L1064). K=12 v0 − lateroll +17.04 [+14.19, +19.89], clean +1.70 [+1.03, +2.36]; lateroll − rollout −4.51 [−17.60, +8.58]; lateroll − maskedkd +24.06 [+15.92, +32.21] (L1065)

##### H-A58 — CelebA(두 번째 강건성 데이터셋)에서 게이트 1 성립 여부  [중립]
- 중립 이유: 이 범위에 결과 없음(CelebA 데이터 준비 실패로 boot STOPPED, L1063·L1084 등에 언급).
- 위치·시점: L1067–L1072, 2026-11-04 (QUEUE 08:58·09:03·09:10·09:15 KST), 등록 라운드 307
- 데이터셋·설정: harness `celeba` (y = 금발, 지름길 = 남성, group = 2·y + male), final 30 epoch, seed 1·2·3 (L1067)
- 주장(가설): "student가 고르면 소수 그룹이 무너지고 v0가 고리를 끊는다"가 공간적으로 덜 분리된 지름길(성별)에서도 성립한다.
- 사전 등록 판정 규칙: P1 v0 − maskedkd CI 하한 > 0; P2 v0 − teacher_topk 평균 > 0 (CI 하한 > 0이면 "확인"); P3 maskedkd − maskedkd_frozen 평균 < 0 (L1068). 분해: attn − v0 CI가 [−3, +3] 안 → "영역이 전부", CI 상한 < 0 → "lateroll도 필요"; pure − v0 ≥ −2이고 GFLOPs < maskedkd@29 → "더 싸게" (L1069). 예측: Waterbirds보다 효과 작음, P1 평균 > 0 중간, CI 낮음, P2 낮음, P3 중간 (L1071)
- 계획한 run·분석: 37 job: K=29 trustfilt·teacher_topk·maskedkd·rollout·lateroll(15), trustfilt_attn·trustfilt_pure@29·trustfilt@20(9), maskedkd_frozen·trustmask_v1·tome(9), ce·full seed 2·3(4) (L1067)
- 결과: PROPOSALS 이 범위에 기록 없음.

##### H-A59 — 게이트 1의 v0 우위가 새 seed 4·5·6에서 나오는가  [부정]
- 위치·시점: L1074–L1082, 2026-11-04 (QUEUE 08:58 (4)), 등록 라운드 326, 판정 라운드 329
- 데이터셋·설정: Waterbirds tier screen(= final과 같은 100 epoch recipe, final은 seed 1·2·3만 받음), trustfilt@29 (selector_sha 27da286a…), teacher_topk@29; full@196 s4·5·6 기존 run screen_full_k196_s4_1031_071437_e327, s5_1031_073620_9291, s6_1031_073628_b37a (L1074, L1077)
- 주장(가설): v0 우위가 재현된다.
- 사전 등록 판정 규칙: v0 − teacher_topk CI 하한 > 0, v0 − full 평균 > 0 둘 다 성립해야 주장. 예측 v0 − teacher_topk 평균 > 0 중간, CI 하한 > 0 낮음; v0 − full 평균 > 0 중간 (L1075, L1079)
- 계획한 run·분석: waterbirds_screen_trustfilt_k29_s4_1104_041245_3797, s5_1104_041250_8224, s6_1104_041254_004f, waterbirds_screen_teacher_topk_k29_s4_1104_041258_c453, s5_1104_041303_2db2, s6_1104_041307_d108; full s4 제출은 duplicate로 막힘 (L1081)
- 결과 (L1082): v0 − teacher_topk +6.01 [−0.46, +12.48] 불성립; v0 − full +3.00 [−9.25, +15.26] 평균 > 0 성립 → "게이트 1의 v0 우위는 seed 4·5·6에서 재현되지 않았다"(방향은 세 seed 모두 같음).

##### H-A60 — Waterbirds v0 분해: trustfilt_attn·trustfilt_pure·trustfilt@20  [중립]
- 혼재 이유: (a) "lateroll도 필요", (b) "더 싸게 같은 강건성"은 아님; 기제 기록이지 방법 주장 아님.
- 위치·시점: L1084–L1089, 2026-11-04 (QUEUE 09:03), 등록 라운드 329, 판정 라운드 335
- 데이터셋·설정: Waterbirds screen seed 4·5·6, trustfilt_attn@29, trustfilt_pure@29, trustfilt@20 (기본 인자), 짝 v0@29 = H-A59 run (L1084)
- 주장(가설): v0의 어느 부품이 teacher_topk·maskedkd보다 높은 WGA를 만드는가.
- 사전 등록 판정 규칙: (a) attn − v0 CI가 [−3, +3] 안 → "영역이 전부", CI 상한 < 0 → "lateroll도 필요"; (b) pure − v0 평균 ≥ −2이고 pure GFLOPs < 12.99 → "같은 강건성을 더 싸게". 예측 attn − v0 < 0 중간, ±3 안 낮음, pure − v0 ≥ −2 낮음, pure GFLOPs < 12.99 높음 (L1085, L1087)
- 계획한 run·분석: 9 job (run id는 RESULTS.md로 미룸, L1089)
- 결과 (L1089): (a) attn − v0 −3.51 [−5.67, −1.35] → "lateroll도 필요". (b) pure − v0 −4.76 [−7.61, −1.91], GFLOPs 10.22 → "더 싸게"는 아님. 기록 v0@20 − v0@29 −1.50 [−3.36, +0.36], v0@20 − pure +3.26 [+1.11, +5.41].

##### H-A61 — v0 부품이 바꾸는 것은 소수 그룹 KD 목표의 정확도인가 (분석)  [중립]
- 혼재 이유: P1·P3 참, P2(주) 거짓.
- 위치·시점: L1090–L1093, 2026-11-04, 라운드 336
- 데이터셋·설정: Waterbirds, analysis/wb_decomp_targets.py; 15 run (screen s4·5·6의 trustfilt@29, teacher_topk@29, trustfilt_attn@29, trustfilt_pure@29, trustfilt@20) (L1090)
- 주장(가설): 같은 teacher 영역 안에서 마지막 블록 CLS 규칙이 최악 그룹 목표를 더 틀리게 만든다.
- 사전 등록 판정 규칙: P1 v0 − teacher_topk t_acc 그룹 1·2 CI 하한 > 0 (중간); P2(주) v0 − attn t_acc 그룹 2 CI 하한 > 0 (중간); P3 그룹 최소 t_acc와 WGA Spearman ≥ 0.5 (낮음) (L1091)
- 계획한 run·분석: analysis_wb_decomp_targets_1104_065923_a58a (L1093)
- 결과 (L1093): P1 참 그룹 1 +0.109 [+0.070, +0.149], 그룹 2 +0.143 [+0.070, +0.221]. P2 거짓 +0.053 [−0.005, +0.113]. P3 참 run 0.68 (arm 0.67).

##### H-A62 — cub_lt에서 MaskedKD 규칙의 가린 teacher 목표는 tail에서 덜 맞는가 (분석)  [긍정]
- 비고: head에서도 같은 크기라 tail 특이 기제는 아님.
- 위치·시점: L1094–L1097, 2026-11-04, 라운드 337
- 데이터셋·설정: cub_lt, analysis/cub_lt_tail_targets.py; 게이트 2 final K=29 s1·2·3의 15 run (maskedkd, rollout, teacher_topk, v0, v1), val 600장 (L1094)
- 주장(가설): 클래스 빈도 편향에서도 maskedkd 규칙 토큰이 tail 목표를 덜 맞게 한다.
- 사전 등록 판정 규칙: P1(주) v1 − maskedkd tail t_acc CI 하한 > 0 (중간); P2 run 수준 Spearman(tail t_acc, tail 정확도) ≥ 0.5 (낮음-중간) (L1095)
- 계획한 run·분석: analysis_cub_lt_tail_targets_1104_070927_c7e1 (L1097)
- 결과 (L1097): P1 참 tail +0.111 [+0.074, +0.147] (head +0.128 [+0.090, +0.166]). P2 참(경계) run 0.52 (arm 0.70).

##### H-A63 — H-A62의 목표 손실은 head 클래스 쪽으로 끌리는 방향성이 있는가  [긍정]
- 비고: 예측 참이나 대부분은 정답 질량 평탄화, head 쪽 방향성은 약함.
- 위치·시점: L1099–L1102, 2026-11-04, 라운드 338
- 데이터셋·설정: cub_lt, analysis/cub_lt_head_pull.py; H-A62와 같은 15 run; hpull, err_head, self (L1099)
- 주장(가설): maskedkd 규칙이 tail 이미지의 가린 teacher를 head 쪽으로 끈다.
- 사전 등록 판정 규칙: P1(주) maskedkd − v1 tail hpull CI 하한 > 0 (낮음-중간); P2 run Spearman(tail hpull, tail 정확도) ≤ −0.5 (낮음) (L1100)
- 계획한 run·분석: analysis_cub_lt_head_pull_1104_071941_5e0e (L1102)
- 결과 (L1102): P1 참 +0.039 [+0.022, +0.056]. P2 참 run −0.56 (arm −0.70). head 이미지 같은 차이 −0.078 [−0.095, −0.061].

##### H-A64 — cub_lt 목표 정확도 차이는 e25에 이미 있는가, 자라는가  [중립]
- 혼재 이유: P1 참, P2 거짓(자라지 않음).
- 위치·시점: L1103–L1106, 2026-11-04, 라운드 339
- 데이터셋·설정: cub_lt, analysis/cub_lt_target_timing.py; maskedkd·v1 6 run, e25·e50·final (L1103)
- 주장(가설): 목표 차이는 e25에 이미 있다(Waterbirds H-A54와 같은 시점 모양).
- 사전 등록 판정 규칙: P1(주) e25 v1 − maskedkd tail t_acc CI 하한 > 0 (중간); P2 tail final − e25 CI 하한 > 0 (낮음) (L1104)
- 계획한 run·분석: analysis_cub_lt_target_timing_1104_072913_cb08 (L1106)
- 결과 (L1106): P1 참 +0.110 [+0.072, +0.148]. P2 거짓 +0.001 [−0.031, +0.033]. student tail s_acc 차이 e25 +0.029 → final +0.067.

##### H-A65 — cub_lt e25 이미지별 목표 차이가 final student 차이를 예측하는가  [중립]
- 혼재 이유: P1 참(약함), P2 거짓.
- 위치·시점: L1107–L1110, 2026-11-04, 라운드 340
- 데이터셋·설정: cub_lt, analysis/cub_lt_target_to_student.py; H-A64와 같은 6 run, e25·final (L1107)
- 주장(가설): e25에 v1 목표가 더 나았던 이미지에서 v1 student가 끝에 더 맞는다.
- 사전 등록 판정 규칙: P1(주) tail Pearson r(e25 dpt, final ds_acc) CI 하한 > 0 (낮음); P2 tail split 차이 CI 하한 > 0 (낮음) (L1108)
- 계획한 run·분석: analysis_cub_lt_target_to_student_1104_073756_af4a (L1110)
- 결과 (L1110): P1 참(약함) +0.152 [+0.034, +0.262]. P2 거짓 −0.009 [−0.159, +0.122]. r(e25 dpt, ds_acc 증가분) tail −0.024 [−0.150, +0.102].

##### H-A66 — 게이트 3을 cub_lt에서: tail 손실은 고리인가 물려받음인가  [부정]
- 위치·시점: L1111–L1115, 2026-11-04, 등록 라운드 341, 결과 라운드 344
- 데이터셋·설정: cub_lt final maskedkd_frozen@29 s1·2·3; 비교 maskedkd@29 cub_lt_final_maskedkd_k29_s1_1103_234609_76d1, s2_1103_234647_0c6c, s3_1103_234704_b28b, rollout@29 (L1111)
- 주장(가설): cub_lt에서도 maskedkd − frozen tail < 0 (고리).
- 사전 등록 판정 규칙: P1(주) maskedkd − frozen tail CI 상한 < 0 → "고리"; CI 0 포함 → "불확실"; 평균 ≥ 0 → "물려받음에 가깝다". 예측 평균 < 0 낮음 (L1112–L1113)
- 계획한 run·분석: 3 job (run id 미기재)
- 결과 (L1115): maskedkd − frozen +2.22 [−1.22, +5.66] (seed +0.67/+3.33/+2.67) → 불성립, "물려받음에 가깝다"; 예측 틀림. frozen − rollout −7.00 [−10.00, −4.00], 전체 maskedkd − frozen +1.22 [+0.59, +1.85], frozen 15.36 vs maskedkd 12.99 GFLOPs/img.

##### H-A67 — 빠진 대조군 lateroll을 cub_lt에서: v0 tail 몫은 영역인가 lateroll인가  [중립]
- 혼재 이유: v0 − lateroll 불확실(예측 틀림), lateroll − maskedkd 양수(예측 맞음).
- 위치·시점: L1117–L1122, 2026-11-04, 등록·제출 라운드 345, 결과 라운드 348
- 데이터셋·설정: cub_lt final lateroll@29 s1·2·3 (selectors/lateroll.py); 짝 trustfilt@29 cub_lt_final_trustfilt_k29_s1_1103_234609_dbe3, s2_1103_234647_43e9, s3_1103_234704_8732, rollout@29 s1_1103_234609_8382, s2_1103_234647_9b4c, s3_1103_234704_0edf (L1117)
- 주장(가설): v0 − lateroll tail > 0. 기록 항목(판정 아님).
- 사전 등록 판정 규칙: H-A57과 같은 세 칸. 예측 v0 − lateroll 평균 > 0 낮음, lateroll − maskedkd 평균 > 0 중간 (L1118–L1119)
- 계획한 run·분석: cub_lt_final_lateroll_k29_s1_1104_084157_2b15, s2_1104_084204_9f09, s3_1104_084209_a3f8 (L1121)
- 결과 (L1122): v0 − lateroll −2.44 [−4.96, +0.07] (seed −1.34/−2.66/−3.33) → "차이는 불확실"; lateroll − rollout +1.00 [−4.05, +6.05]; lateroll − maskedkd +5.78 [+1.52, +10.04]; 전체 v0 − lateroll −0.61 [−3.52, +2.30].

##### H-A68 — Waterbirds v0 − lateroll을 새 seed 4·5·6에서  [긍정]
- 위치·시점: L1124–L1129 (결과 문장은 L1134에 잘못 붙음, L1135 메모로 정정), 2026-11-04, 등록 라운드 349, 결과 라운드 351
- 데이터셋·설정: Waterbirds screen lateroll@29 s4·5·6; 짝 v0 = H-A59 trustfilt run (WGA 69.92, 69.92, 68.42) (L1124)
- 주장(가설): H-A57 "teacher 영역이 lateroll 위에 더한다"가 새 seed에서도 나온다. 기록 항목.
- 사전 등록 판정 규칙: H-A57과 같은 세 칸; 예측 v0 − lateroll 평균 > 0 중간 (L1125–L1126)
- 계획한 run·분석: waterbirds_screen_lateroll_k29_s4_1104_093813_f1e8, s5_1104_093818_1d16, s6_1104_093822_07aa (L1128)
- 결과: lateroll WGA 60.15/62.41/62.41 (L1129). v0 − lateroll +7.76 [+3.06, +12.47] → "seed 4·5·6에서도 teacher 영역이 lateroll 위에 더한다"; 기록 lateroll − teacher_topk −1.75 [−10.18, +6.68], trustfilt_attn − lateroll +4.26 [−1.15, +9.66], clean acc −0.06 [−1.53, +1.41], GFLOPs v0 13.35 vs lateroll 12.99 (L1134, L1135 메모: H-A68 결과임).

##### H-A69 — v0 분해 trustfilt_attn을 cub_lt에서  [중립]
- 혼재 이유: R1 불확실, R2 "영역이 전부".
- 위치·시점: L1130–L1140, 2026-11-04, 등록·제출 라운드 352, 결과 라운드 355
- 데이터셋·설정: cub_lt final trustfilt_attn@29 s1·2·3 (사람이 쓴 기존 선택기); 비교 maskedkd@29·trustfilt@29 (H-A66·67과 같은 run id) (L1130)
- 주장(가설): teacher 영역 필터만으로 MaskedKD의 tail 손실이 줄어든다.
- 사전 등록 판정 규칙(기록 항목): R1 attn − maskedkd tail 세 칸; R2 attn − v0 tail CI ±3 안 → "영역이 전부". 예측 R1 평균 > 0 중간, R2 평균 < 0 낮음 (L1131–L1132)
- 계획한 run·분석: cub_lt_final_trustfilt_attn_k29_s1_1104_103757_81f3, s2_1104_103804_0d6e, s3_1104_103809_befb (L1134)
- 결과 (L1136–L1140): attn tail 50.00/47.33/44.33, 전체 65.17/63.17/62.33, head 80.33/79.00/80.33, 13.34 GFLOPs/img. R1 +3.22 [−3.83, +10.27] "차이는 불확실"(seed +6.00/+3.33/+0.33). R2 −0.11 [−1.83, +1.60] → "영역이 전부". 전체 attn − maskedkd +1.22 [−1.69, +4.13], attn − v0 −1.11 [−3.15, +0.93].

##### H-A70 — v0 분해 trustfilt_pure@29·trustfilt@20을 cub_lt에서  [부정]
- 위치·시점: L1142–L1148, 2026-11-04, 등록·제출 라운드 356, 기록 라운드 359
- 데이터셋·설정: cub_lt final trustfilt_pure@29, trustfilt@20 s1·2·3; 짝 v0@29 (H-A67과 같은 run id) (L1142)
- 주장(가설): teacher 영역 ∩ lateroll 교집합만 쓰면 v0의 tail을 더 싸게 얻는다.
- 사전 등록 판정 규칙: pure − v0 tail 평균 ≥ −2이고 pure GFLOPs < 12.99 → "같은 tail을 더 싸게". 예측 GFLOPs < 12.99 높음, pure − v0 ≥ −2 낮음 (L1143, L1145)
- 계획한 run·분석: cub_lt_final_trustfilt_pure_k29_s1_1104_113513_79a8, s2_1104_113520_6b99, s3_1104_113525_690f, cub_lt_final_trustfilt_k20_s1_1104_113537_fc0c, s2_1104_113550_3620, s3_1104_113600_d7c8 (L1147)
- 결과 (L1148): pure − v0 tail −5.11 [−10.63, +0.41], pure 10.54 GFLOPs/img (mean_kept 12.80) → "더 싸게"가 아님. v0@20 − pure +0.67 [−6.70, +8.03], v0@20 − v0@29 −4.44 [−9.44, +0.55]. 전체 pure − v0 −3.11 [−3.35, −2.87].

### 2.4 L1150–L1374: 세 게이트 분석 1(H-A71–A120)
개요:
- 이 범위는 "세 게이트"(PROPOSALS.md L978, QUEUE 2026-11-04 01:40 KST) 국면 안의 [claude] 가설 등록 50개(H-A71 ~ H-A120, 라운드 360 ~ 402)다. 모두 "학습 없음" 분석이며, 매 항목에 "새 선택기·학습 job은 내지 않는다(QUEUE 01:40·09:15)", "분석이라 방법 주장 아님"이 붙어 있다. analysis id 날짜는 모두 1104(2026-11-04)다.
- 흐름: (1) cub_lt 게이트 2의 기제(H-A71~78: 가린 teacher 목표, 머리 치우침·norm·정렬, 순도, dark knowledge, 학습 시야), (2) 학습 시야를 Waterbirds·Aircraft로 옮김(H-A79·80), (3) 되먹임 "고리"의 표현 수준 측정(H-A81~92: cov, 토큰 교환, 위치, 필터, 스냅샷), (4) Aircraft·CUB 이미지별 KD 이득·가림 손실의 위치(H-A93~101), (5) 특징 NCM·클래스 여백·teacher 혼동 구조(H-A102~116), (6) 출력 보정 NLL·ECE·온도(H-A117~120).
- 짝 등록: H-A107·108, 109·110, 111·112, 113·114, 115·116, 117·118, 119·120은 한 줄에 같이 등록됐다(CUB/Aircraft). 블록은 id마다 따로 쓰되 등록 내용은 같다.
- 판정 표시 규칙(이 파일): 주 예측(P1)이 맞아 가설이 지지되면 [긍정], 주 예측이 틀리거나 반대 방향이면 [부정], 결과가 "불확실(CI ∋ 0)"인 무효과·혼재는 [중립]. 보조 예측(P2 등)이 주 예측과 엇갈리면 블록 안에 적는다.
- 범위 밖: L1375부터 H-A121·H-A122(라운드 403) 등록이 시작된다(이 파일에서 다루지 않음). 범위 안의 H-A1·H-A14·H-A17·H-A38·H-A39 등은 앞선 가설을 근거로 인용한 것이다.

---

#### H-A71 — cub_lt 표본 밖 12 run에서 가린 teacher tail 목표 정확도가 run tail 순위를 따르는가  [긍정]
- 위치·시점: PROPOSALS.md L1150–L1153, 2026-11-04, 라운드 360
- 데이터셋·설정: cub_lt; 분석 `analysis/cub_lt_decomp_targets.py`. 고정 18 run = 새 12개(lateroll·trustfilt_attn·trustfilt_pure @29, trustfilt @20, 각 seed 1·2·3; 예: cub_lt_final_lateroll_k29_s1_1104_084157_2b15, cub_lt_final_trustfilt_pure_k29_s1_1104_113513_79a8, cub_lt_final_trustfilt_k20_s1_1104_113537_fc0c) + 기준 v0@29·maskedkd@29(H-A62와 같은 id). 증강 없는 val 600장, teacher 지도 = 전 블록 rollout.
- 주장(가설): H-A62의 run 수준 연결(Spearman 0.52, 15 run, 표본 안)이 그 뒤 학습된 12 run에서도 보이는가, 그리고 pure < v0(H-A70)를 설명하는가.
- 사전 등록 판정 규칙: P1(주) 새 12 run Spearman(가린 teacher tail t_acc, run val tail) ≥ 0.5, 확신 낮음. P2 pure − v0 tail t_acc CI 상한 < 0, 확신 높음. P1 거짓이면 "H-A62의 0.52는 표본 안 값으로만 적는다".
- 계획한 run·분석: 학습 없음. 이미지 부트스트랩 2000회, numpy default_rng 20261108.
- 결과: analysis_cub_lt_decomp_targets_1104_125901_660e — P1 참: 새 12 run Spearman 0.814 (18 run 0.571, arm 수준 0.83). P2 참: pure − v0 tail t_acc −0.260 [−0.309, −0.212]. 단서: 연결의 상당 부분은 남긴 토큰 수(pure 약 13, v0@20 20)에서 온다; K=29 arm끼리는 v0 − lateroll −0.138, attn − maskedkd −0.049(목표 정확도는 낮추나 tail 정확도는 안 낮춤), K=29 네 arm 순위 Spearman 0.40 (L1153).

#### H-A72 — cub_lt 방법 사이 tail 차이는 원래 머리의 tail logit 치우침(스칼라 하나)인가  [부정]
- 위치·시점: L1154–L1157, 2026-11-04, 라운드 361
- 데이터셋·설정: cub_lt; `analysis/cub_lt_head_offset.py`. cub_lt final seed 1·2·3의 maskedkd·maskedkd_frozen·rollout·teacher_topk·trustmask_v1·trustfilt·tome·lateroll@29, full@196, ce@0 (30 run). tail 클래스 100–199 logit에 스칼라 b 더하기(2-fold CV, 격자 −5..+5).
- 주장(가설): Waterbirds H-A47(문턱 이동으로 WGA sd 10.86 → 1.64)처럼 cub_lt tail 차이도 치우침 하나로 설명된다.
- 사전 등록 판정 규칙: P1(주) adj tail 방법 평균 sd ≤ orig tail sd의 절반, 확신 낮음. P2 adj gain 최대 = maskedkd, 확신 낮음-중간. P1 거짓 → "치우침만이 아니라 표현·결정 방향에도 있다(Waterbirds와 다름)".
- 계획한 run·분석: 학습 없음. run 부트스트랩 2000회, default_rng 20261112; 짝 t CI (df 2).
- 결과: analysis_cub_lt_head_offset_1104_130910_e961 — P1 거짓: tail sd 6.42 → 4.07 (비 0.63). P2 거짓: adj gain 최대 ToMe +19.33 (maskedkd +11.78). 모든 방법 b > 0. adj vs orig tail Spearman 0.91 [0.78, 0.97]. v1 − maskedkd orig +6.33 [+1.73, +10.94] → adj +5.33 [−2.56, +13.23] (L1157).

#### H-A73 — cub_lt tail 차이는 머리(클래스별 방향)에 있는가, 특징에 있는가  [부정]
- 위치·시점: L1158–L1161, 2026-11-04, 라운드 362
- 데이터셋·설정: cub_lt; `analysis/cub_lt_feature_ncm.py`. H-A72와 같은 30 run. pre-logit 특징 L2 정규화, val leave-one-out 평균 cosine 분류기(ncm).
- 주장(가설): 머리를 빼도(특징만 봐도) 방법 사이 tail 차이가 남는다.
- 사전 등록 판정 규칙: P1(주) ncm tail 방법 평균 sd ≥ orig tail sd의 절반, 확신 중간. P2 v1 − maskedkd ncm tail 짝 CI 하한 > 0, 확신 낮음. P1 거짓 → "차이는 머리의 클래스별 방향에 있다(Waterbirds H-A46과 같은 모양)".
- 계획한 run·분석: 학습 없음. run 부트스트랩 2000회, default_rng 20261113.
- 결과: analysis_cub_lt_feature_ncm_1104_131813_75ad — P1 거짓: ncm tail sd 3.04 vs orig 6.42 (비 0.47). P2 거짓: v1 − maskedkd ncm tail −1.56 [−8.98, +5.86]. 기록: Spearman 0.69 [0.36, 0.88], maskedkd ncm tail 57.56(최고) (L1161). 해석: 차이는 머리 쪽.

#### H-A74 — H-A73의 "머리 방향" 차이는 클래스별 가중치 크기(norm) 차이인가  [부정]
- 위치·시점: L1162–L1165, 2026-11-04, 라운드 363
- 데이터셋·설정: cub_lt; `analysis/cub_lt_head_norm.py`. 같은 30 run. τ-정규화(τ=1, Kang et al. ICLR 2020), norm_ratio, align = cos(W_c, μ_c − μ).
- 주장(가설): 머리 차이는 norm 차이다.
- 사전 등록 판정 규칙: P1(주) taun tail sd ≤ orig tail sd의 절반, 확신 낮음. P2 run Spearman(norm_ratio, orig tail) ≥ 0.5, 확신 낮음-중간. P1 거짓 → "머리 차이는 크기가 아니라 방향(정렬)에 있다".
- 계획한 run·분석: 학습 없음. run 부트스트랩 2000회, default_rng 20261114.
- 결과: analysis_cub_lt_head_norm_1104_132734_2add — P1 거짓: taun tail sd 6.08 vs orig 6.43. P2 참: Spearman(norm_ratio, orig tail) 0.57 [0.19, 0.81](ToMe가 끌어냄). 기록: Spearman(align_tail, orig tail) 0.90 [0.74, 0.97], v1 − maskedkd align_tail +0.020 [+0.014, +0.025] (L1165). 보조 P2는 맞음.

#### H-A75 — tail 머리 행 정렬 차이는 가린 teacher soft label의 클래스 열 순도와 같이 움직이는가  [긍정]
- 위치·시점: L1166–L1169, 2026-11-04, 라운드 364
- 데이터셋·설정: cub_lt; `analysis/cub_lt_target_purity.py`. K=29 seed 1·2·3의 maskedkd·rollout·teacher_topk·trustmask_v1·trustfilt(v0)·lateroll·trustfilt_attn 21 run + full@196 seed 1·2·3. purity_c, palign_c, align_c, prow_c.
- 주장(가설): 가린 teacher가 tail 클래스 질량을 그 클래스 이미지에 덜 모을수록 student tail 머리 행이 벗어난다.
- 사전 등록 판정 규칙: P1(주) run Spearman(purity_tail, align_tail) ≥ 0.5 (21 run), 확신 낮음. P2 v1 − maskedkd purity_tail 짝 CI 하한 > 0, 확신 중간.
- 계획한 run·분석: 학습 없음. run 부트스트랩 2000회, default_rng 20261115.
- 결과: analysis_cub_lt_target_purity_1104_133739_6b04 — P1 참: 0.78 [0.44, 0.94]. P2 참: +0.118 [+0.061, +0.174]. 단서 둘: t_acc_tail도 align_tail과 0.80이라 순도는 새 정보가 거의 없음; teacher 영역 규칙은 순도가 maskedkd보다 낮은데(v0 −0.025 [−0.047, −0.003], teacher_topk −0.100 [−0.136, −0.065]) tail은 낮지 않음; purity_tail vs val tail 0.45 [0.04, 0.79] (L1169).

#### H-A76 — teacher 영역 규칙의 tail이 낮지 않은 이유는 정답 밖 클래스 관계(dark knowledge) 보존인가  [부정]
- 위치·시점: L1171–L1174, 2026-11-04, 라운드 365
- 데이터셋·설정: cub_lt; `analysis/cub_lt_offtarget_fidelity.py`. H-A75와 같은 K=29 21 run. off_kl = KL(p_off ‖ q_off), off_top5.
- 주장(가설): 가린 teacher가 정답 밖 분포를 full teacher처럼 보존해서 tail이 유지된다.
- 사전 등록 판정 규칙: P1(주) teacher_topk − maskedkd off_kl_tail 짝 CI 상한 < 0, 확신 낮음. P2 run Spearman(−off_kl_tail, val tail) ≥ 0.5, 확신 낮음.
- 계획한 run·분석: 학습 없음. run 부트스트랩 2000회, default_rng 20261116.
- 결과: analysis_cub_lt_offtarget_fidelity_1104_134712_6b8a — P1 거짓(반대 방향): +0.452 [+0.279, +0.625] (teacher 영역이 정답 밖 관계를 덜 보존). P2 거짓: 0.46 [0.06, 0.79]. 기록: Spearman(−off_kl_tail, q_y_tail) 0.98 [0.91, 1.00] → 정답 밖 충실도는 정답 확률과 같은 정보 (L1174). "엇갈림은 열린 채로 둔다".

#### H-A77 — teacher 영역 규칙의 목표 결손이 학습 때 보는 crop+flip 시야에서는 줄어드는가  [긍정]
- 위치·시점: L1175–L1178, 2026-11-04, 라운드 366
- 데이터셋·설정: cub_lt; `analysis/cub_lt_aug_targets.py`. H-A76과 같은 21 run. val 이미지당 RandomResizedCrop(0.08–1)+flip 2 시야 고정 추첨(default_rng 20261117; RandAugment·erasing·Mixup 뺌, 한계).
- 주장(가설): 결손은 깨끗한 가운데 시야에서 커 보이고 학습 시야에서는 줄어든다.
- 사전 등록 판정 규칙: P1(주) (teacher_topk − maskedkd q_y_tail)의 aug − clean 짝 CI 하한 > 0, 확신 중간. P2 Spearman(q_y_tail_aug, val tail) ≥ 0.6이고 clean보다 큼, 확신 낮음.
- 계획한 run·분석: 학습 없음. run 부트스트랩 2000회, default_rng 20261116.
- 결과: analysis_cub_lt_aug_targets_1104_135628_0c83 — P1 참: +0.080 [+0.056, +0.104] (clean −0.105 → aug −0.025). P2 참: 0.69 [0.42, 0.89] > clean 0.44; 단 차이 +0.25 [−0.01, +0.59]는 불확실 (L1178).

#### H-A78 — 학습 시야 목표가 전체 val 정확도(주 지표) 순위도 더 잘 정렬하는가  [긍정]
- 위치·시점: L1179–L1182, 2026-11-04, 라운드 367
- 데이터셋·설정: cub_lt; `analysis/cub_lt_aug_targets_all.py`. H-A77과 같은 21 run·시야. 대상 = val_acc_last(전체).
- 주장(가설): 학습 시야 목표가 tail만이 아니라 평균 정확도 순위도 clean보다 잘 정하고, 결손 축소가 head에서도 보인다.
- 사전 등록 판정 규칙: P1(주) Spearman(q_y_all_aug, val_acc) ≥ 0.5이고 clean보다 큼, 확신 낮음. P2 (teacher_topk − maskedkd q_y_head) aug − clean CI 하한 > 0, 확신 중간.
- 계획한 run·분석: 학습 없음. run 부트스트랩 2000회, default_rng 20261118.
- 결과: analysis_cub_lt_aug_targets_all_1104_140518_2466 — P1 참: 0.70 [0.45, 0.89] > clean 0.56 [0.26, 0.84]; 차이 +0.13 [−0.02, +0.33]는 불확실. P2 참: +0.049 [+0.010, +0.088]. 한계: teacher_topk 가린 teacher는 seed마다 같아 짝 CI는 maskedkd 변동만 담음 (L1182).

#### H-A79 — 학습 시야 목표를 Waterbirds 게이트 1 run에 옮기면 최악 그룹 목표가 WGA를 더 잘 정렬하는가  [긍정]
- 위치·시점: L1184–L1187, 2026-11-04, 라운드 368
- 데이터셋·설정: waterbirds; `analysis/wb_aug_targets.py`. 게이트 1 final K=29 seed 1·2·3의 maskedkd·rollout·teacher_topk·trustmask_v1·trustfilt(v0)·lateroll 18 run(maskedkd_frozen은 step-0 스냅샷이 API에 없어 뺌). 시야 default_rng 20261119.
- 주장(가설): Waterbirds에서도 학습 시야 목표가 WGA 순위를 더 잘 정하고, v0의 최악 그룹 목표 우위가 남는다.
- 사전 등록 판정 규칙: P1(주) Spearman(q_y_wg_aug, val_wga) ≥ 0.5이고 clean보다 큼, 확신 낮음. P2 (trustfilt − teacher_topk) q_y_wg aug 짝 CI 하한 > 0, 확신 중간.
- 계획한 run·분석: 학습 없음. run 부트스트랩 2000회, default_rng 20261120.
- 결과: analysis_wb_aug_targets_1104_141452_e3d5 — P1 참: 0.65 [0.24, 0.94] > clean 0.44 [−0.09, 0.84]; 차이 +0.21 [−0.12, +0.71] 불확실. P2 참: +0.062 [+0.038, +0.086]. 기록: Spearman(q_y_all, val_acc) clean 0.38, aug 0.32(주 지표 쪽은 둘 다 약함) (L1187).

#### H-A80 — 편향 없는 Aircraft K=29에서도 학습 시야 목표가 val 정확도를 더 잘 정렬하는가  [부정]
- 위치·시점: L1189–L1192, 2026-11-04, 라운드 369
- 데이터셋·설정: aircraft; `analysis/aircraft_aug_targets.py`. final K=29 seed 1·2·3의 maskedkd·rollout·teacher_topk·trustmask_v1·trustfilt(v0)·lateroll 18 run. 시야 default_rng 20261121.
- 주장(가설): 학습 시야의 순위 이점이 cub_lt와 Aircraft에서 같다.
- 사전 등록 판정 규칙: P1(주) Spearman(q_y_all_aug, val_acc) ≥ 0.5이고 clean보다 큼, 확신 낮음. P2 (teacher_topk − maskedkd q_y_all) aug − clean CI 하한 > 0, 확신 중간. P1 거짓 → "순위 이점은 cub_lt에서만; 일반 규칙으로 쓰지 않는다".
- 계획한 run·분석: 학습 없음. run 부트스트랩 2000회, default_rng 20261122.
- 결과: analysis_aircraft_aug_targets_1104_142404_36f5 — P1 거짓: 0.51 [−0.02, 0.84] < clean 0.57 [0.01, 0.89]; 차이 −0.06 [−0.23, +0.07]. P2 참: +0.054 [+0.012, +0.097] → "teacher 영역 규칙의 결손 축소는 데이터셋을 넘는다". 팔별 val_acc − maskedkd는 모두 CI 0 포함(v1 +1.76, rollout +1.14, lateroll +1.00) (L1192). 보조 P2는 맞음.

#### H-A81 — Aircraft에서 자기 선택 maskedkd student의 CLS 상위 29가 teacher 근거를 덜 덮는가(표현 수준 고리)  [부정]
- 위치·시점: L1193–L1196, 2026-11-04, 라운드 370
- 데이터셋·설정: aircraft; `analysis/aircraft_feedback_snapshots.py`. final seed 1·2·3의 maskedkd@29, full@196, ce 9 run × e25·e50·final 스냅샷. cov = teacher rollout 질량 중 고른 29개 몫.
- 주장(가설): 고리라면 자기 선택 학습이 attention을 teacher 근거에서 떼어 놓고, 학습을 따라 커진다.
- 사전 등록 판정 규칙: P1(주) final maskedkd − full cov 짝 CI 상한 < 0, 확신 낮음. P2 (maskedkd − full cov) final − e25 CI 상한 < 0, 확신 낮음. P1 거짓 → "cub_lt의 물려받음과 같은 쪽".
- 계획한 run·분석: 학습 없음. 같은 seed 짝 t 95% CI (df 2).
- 결과: analysis_aircraft_feedback_snapshots_1104_143412_446a (val 700장) — P1 거짓(반대 방향 평균): +0.014 [−0.012, +0.039]. P2 거짓: −0.001 [−0.027, +0.024]. 기록: e25 maskedkd − full cov +0.015 [+0.008, +0.022]; 학습을 따라 근거에서 멀어지는 것은 ce뿐(cov final − e25 −0.019 [−0.033, −0.006]) (L1196). 등록 문구에 예측 맞음/틀림 줄은 기록 없음.

#### H-A82 — cub_lt에서 maskedkd@29 vs maskedkd_frozen@29의 cov 차이(표현 수준 고리)  [부정]
- 위치·시점: L1197–L1200, 2026-11-04, 라운드 371
- 데이터셋·설정: cub_lt; `analysis/cub_lt_feedback_snapshots.py`. final seed 1·2·3의 maskedkd@29, maskedkd_frozen@29, full@196, ce 12 run × e25·e50·final.
- 주장(가설): cub_lt에서도 자기 선택 학습이 attention을 teacher 근거에서 떼어 놓는다(행동 수준 H-A66 "물려받음"과 어긋나는지 확인).
- 사전 등록 판정 규칙: P1(주) final maskedkd − frozen cov CI 상한 < 0, 확신 낮음. P2 final − e25 CI 상한 < 0, 확신 낮음. P1 거짓 → "H-A66 물려받음과 같은 쪽(표현·행동 일치)".
- 계획한 run·분석: 학습 없음. 같은 seed 짝 t CI (df 2).
- 결과: analysis_cub_lt_feedback_snapshots_1104_144312_9be8 (val 600장) — P1 거짓: +0.0014 [−0.0022, +0.0049]. P2 거짓: −0.0023 [−0.0087, +0.0040]. 기록: maskedkd − frozen s_acc final +0.013 [+0.004, +0.021]; 모든 팔 cov 0.176~0.183 (균등 0.148) (L1200).

#### H-A83 — cov 측정의 양성 대조: 행동 고리가 있는 Waterbirds에서 online vs frozen 차이를 보는가  [긍정]
- 위치·시점: L1201–L1204, 2026-11-04, 라운드 372
- 데이터셋·설정: waterbirds; `analysis/wb_feedback_cov.py`. final seed 1·2·3의 maskedkd@29(waterbirds_final_maskedkd_k29_s1_1031_201502_4be8, s2_1103_170931_92bd, s3_1103_170935_907a), maskedkd_frozen@29, full@196, ce 12 run × e25·e50·final, 그룹 0~3.
- 주장(가설): cov 측정이 행동 수준 고리(H-A38 online − frozen WGA −22.81 [−26.69, −18.93])를 본다. 못 보면 H-A81·82의 "물려받음" 읽기가 약해진다.
- 사전 등록 판정 규칙: P1(주) final maskedkd − frozen cov(전체) CI 상한 < 0, 확신 중간. P2 final − e25 CI 상한 < 0, 확신 낮음. P3 그룹 2 CI 상한 < 0, 확신 중간. P1 또는 P3 참 → H-A81·82 읽기 유지.
- 계획한 run·분석: 학습 없음. 같은 seed 짝 t CI (df 2).
- 결과: analysis_wb_feedback_cov_1104_145250_e90f (val 1199장) — P1 참: −0.0052 [−0.0077, −0.0027]. P2 거짓: −0.0002 [−0.0090, +0.0085]. P3 참: 그룹 2 −0.0051 [−0.0075, −0.0027]. 기록: 그룹 2 가린 teacher t_acc maskedkd − frozen −0.198 [−0.237, −0.159] (L1204). 보조 P2는 틀림.

#### H-A84 — 그룹 2 가린 teacher 붕괴가 cov 분포 차이로 설명되는가(cov 보정 뒤에도 남는가)  [긍정]
- 위치·시점: L1205–L1208, 2026-11-04, 라운드 373
- 데이터셋·설정: waterbirds; `analysis/wb_cov_adjusted_gap.py`. H-A83과 같은 maskedkd@29·frozen@29 final run 6개. frozen cov 5분위로 재가중.
- 주장(가설): cov로 설명되지 않는 q_y 차이가 남는다 → 고리는 "teacher 근거의 양"이 아니라 "남긴 토큰의 내용"을 바꾼다.
- 사전 등록 판정 규칙: P1(주) 그룹 2 cov 보정 q_y 차이 CI 상한 < 0, 확신 중간. P2 그룹 2 maskedkd run 안 Spearman(cov, q_y) CI 하한 > 0, 확신 중간.
- 계획한 run·분석: 학습 없음. 같은 seed 짝 t CI (df 2).
- 결과: analysis_wb_cov_adjusted_gap_1104_150123_719c (그룹 2 133장) — P1 참: −0.152 [−0.207, −0.097] (원 −0.156). P2 참: 0.113 [0.032, 0.193]. 기록: Jaccard 그룹 0/1/2/3 = 0.36/0.52/0.43/0.49 (L1208). → H-A81·82 읽기에 단서("cov는 고리의 크기를 재는 측정이 아니다").

#### H-A85 — 고리가 바꾼 토큰은 해로운가, 도움 되는 토큰을 놓치는가  [긍정]
- 위치·시점: L1209–L1212, 2026-11-04, 라운드 374
- 데이터셋·설정: waterbirds; `analysis/wb_swap_marginal.py`. H-A84와 같은 run 6개. M = online 29개, F = frozen 29개, I = M∩F; d_M = q_y(M) − q_y(I), d_F = q_y(F) − q_y(I).
- 주장(가설): online만 남긴 토큰이 teacher를 라벨에서 밀어낸다(능동적 해).
- 사전 등록 판정 규칙: P1(주) 그룹 2 d_M CI 상한 < 0, 확신 낮음~중간. P2 그룹 2 d_F CI 하한 > 0, 확신 중간. 단서: 토큰 수 효과 섞임 → d_F − d_M 기록.
- 계획한 run·분석: 학습 없음. 같은 seed 짝 t CI (df 2).
- 결과: analysis_wb_swap_marginal_1104_151017_a32a — P1 참: −0.144 [−0.157, −0.131]. P2 거짓: +0.012 [−0.040, +0.064]. 기록: d_F − d_M 그룹 2 +0.156 [+0.095, +0.217]; |I| 17.1; d_M < 0 비율 그룹 2 0.77, 그룹 0 0.04 (L1212). 해석 "능동적 해". 보조 P2는 틀림.

#### H-A86 — online만 남긴 해로운 토큰은 가장자리(배경 대리) 쪽인가  [긍정]
- 위치·시점: L1213–L1216, 2026-11-04, 라운드 375
- 데이터셋·설정: waterbirds; `analysis/wb_swap_position.py`. H-A85와 같은 run 6개. 격자 중심 거리(0=중심, 1=모서리)와 바깥 2칸 고리 비율. 위치는 통계에만, 마스크에는 안 들어감.
- 주장(가설): 고리가 끌어들인 토큰은 바깥쪽이고, 바깥일수록 해롭다.
- 사전 등록 판정 규칙: P1(주) 그룹 2 dist(M∖F) − dist(F∖M) CI 하한 > 0, 확신 중간. P2 그룹 2 Spearman(dist(M∖F), d_M) CI 상한 < 0, 확신 낮음.
- 계획한 run·분석: 학습 없음. 같은 seed 짝 t CI (df 2).
- 결과: analysis_wb_swap_position_1104_151937_1606 — P1 참: +0.135 [+0.070, +0.201]. P2 참: −0.201 [−0.327, −0.076]. 기록: 바깥 이동은 그룹 0에서 더 큼 +0.229 [+0.099, +0.359](거기서는 d_M +0.124로 돕는다) → 지름길(배경) 읽기와 맞음 (L1216).

#### H-A87 — 음성 대조: 고리가 없던 cub_lt에서도 online만 남긴 토큰이 바깥쪽인가  [긍정]
- 위치·시점: L1217–L1220, 2026-11-04, 라운드 376
- 데이터셋·설정: cub_lt; `analysis/cub_lt_swap_position.py`. H-A82와 같은 maskedkd@29·maskedkd_frozen@29 run 6개, H-A86과 같은 통계. 그룹 all·0(head)·1(tail).
- 주장(가설): 바깥 이동은 고리가 있던 Waterbirds에서만 크다(예측이 맞으면 H-A86 읽기 유지).
- 사전 등록 판정 규칙: P1(주) 전체 dist(M∖F) − dist(F∖M)이 CI 0 포함이거나 평균 < +0.068, 확신 낮음. P2 tail 평균 < +0.068, 확신 낮음. P1 거짓이면 RESULTS의 H-A86 줄에 단서.
- 계획한 run·분석: 학습 없음. 같은 seed 짝 t CI (df 2).
- 결과: analysis_cub_lt_swap_position_1104_152849_2393 (val 600장) — P1 참: −0.020 [−0.057, +0.016]. P2 참: tail −0.050 [−0.117, +0.018]. 기록: |M∖F| 6.5; d_M 전체 +0.112 [+0.088, +0.135](cub_lt에서는 online만 남긴 토큰도 돕는다) (L1220).

#### H-A88 — 중심 거리 대리 지표가 게이트 1 선택기들의 WGA 순위와 맞는가  [부정]
- 위치·시점: L1221–L1224, 2026-11-04, 라운드 377
- 데이터셋·설정: waterbirds; `analysis/wb_selector_position.py`. H-A79와 같은 18 run(maskedkd·rollout·teacher_topk·trustmask_v1·trustfilt·lateroll @29).
- 주장(가설): 선택기 사이에서도 그룹 2에서 가운데 토큰을 남길수록 WGA가 높다.
- 사전 등록 판정 규칙: P1(주) Spearman(그룹 2 dist, val WGA) CI 상한 < 0, 확신 중간. P2 v0 − maskedkd 그룹 2 dist 짝 CI 상한 < 0, 확신 중간.
- 계획한 run·분석: 학습 없음. run 부트스트랩 2000회, default_rng 20261123.
- 결과: analysis_wb_selector_position_1104_153811_20e4 — P1 거짓: −0.311 [−0.697, +0.263]. P2 참: −0.094 [−0.140, −0.047]. 단 v0 − lateroll 그룹 2 dist +0.003 [−0.022, +0.028]이라 v0가 lateroll 위에 더하는 WGA(+8.77)는 위치가 아님. 기록: dist_all vs val acc −0.641 [−0.839, −0.236] (L1224). 보조 P2는 맞음.

#### H-A89 — teacher 영역 필터가 lateroll 선택에서 빼는 토큰은 해로운가  [부정]
- 위치·시점: L1225–L1228, 2026-11-04, 라운드 378
- 데이터셋·설정: waterbirds; `analysis/wb_filter_marginal.py`. 주 = v0@29 final student(waterbirds_final_trustfilt_k29_s1_1103_171121_24be, s2_1103_171126_b33d, s3_1103_171130_db65), 기록 = lateroll@29(waterbirds_final_lateroll_k29_s1_1104_025003_b396, s2_1104_025008_c94e, s3_1104_025012_629b). L, V, I = V∩L; d_V, d_L.
- 주장(가설): 필터는 소수 그룹에서 해로운 토큰을 막는다.
- 사전 등록 판정 규칙: P1(주) v0 student 그룹 2 d_L CI 상한 < 0, 확신 낮음~중간. P2 (d_V − d_L) 그룹 2 − 그룹 0 CI 하한 > 0, 확신 낮음. 측정은 순환적(d_V > 0은 기대값)이라 판정은 d_L 부호와 그룹 차이로만.
- 계획한 run·분석: 학습 없음. 같은 seed 짝 t CI (df 2).
- 결과: analysis_wb_filter_marginal_1104_154650_cd6f — P1 거짓(반대): d_L +0.128 [+0.096, +0.160]. P2 거짓(반대): −0.096 [−0.131, −0.060]. 등록 해석 세 경우 밖 → 등록 밖 사실: "필터는 가린 teacher q_y를 지키지 않고 낮춘다, 소수 그룹에서 더; v0의 WGA 이득은 q_y 보존으로 설명되지 않는다". 등록 밖 기록: 그룹 2 q_L v0 student − lateroll student +0.175 [+0.104, +0.246] (L1228).

#### H-A90 — v0 학습은 언제 student 자체 attention을 바꾸는가(스냅샷)  [긍정]
- 위치·시점: L1229–L1232, 2026-11-04, 라운드 379
- 데이터셋·설정: waterbirds; `analysis/wb_filter_snapshots.py`. H-A89와 같은 run 6개 × e25·e50·final. 각 student에 L 규칙, gap = v0 student − lateroll student.
- 주장(가설): q_L 차이가 e25에 이미 있고 뒤에서 자라지 않는다.
- 사전 등록 판정 규칙: P1(주) 그룹 2 q_L gap(e25) CI 하한 > 0, 확신 중간. P2 final − e25 CI ∋ 0, 확신 낮음. 모든 부호에 대한 문구 등록.
- 계획한 run·분석: 학습 없음. 같은 seed 짝 t CI (df 2).
- 결과: analysis_wb_filter_snapshots_1104_155628_6d71 — P1 참: +0.097 [+0.044, +0.150]. P2 거짓: final − e25 +0.078 [+0.052, +0.104] → "e25 이전에 바꾸고, 학습 후반에 자란다". 기록: gap e50 +0.169, final +0.175; s_acc gap 그룹 2 final +0.088 [+0.041, +0.135] (L1232). 보조 P2는 틀림.

#### H-A91 — H-A90의 대조: cub_lt에서도 v0 학습이 student attention을 바꾸는가  [부정]
- 위치·시점: L1233–L1236, 2026-11-04, 라운드 380
- 데이터셋·설정: cub_lt; `analysis/cub_lt_filter_snapshots.py`. v0@29(cub_lt_final_trustfilt_k29_s1_1103_234609_dbe3, s2_1103_234647_43e9, s3_1103_234704_8732), lateroll@29(cub_lt_final_lateroll_k29_s1_1104_084157_2b15 등) × e25·e50·final.
- 주장(가설): 행동 차이가 없는 곳(H-A67 v0 − lateroll tail −2.44 [−4.96, +0.07])에서는 attention 차이도 없다.
- 사전 등록 판정 규칙: P1(주) tail q_L gap(final) CI ∋ 0, 확신 낮음~중간. P2 cub_lt tail 평균 < +0.175, 확신 중간.
- 계획한 run·분석: 학습 없음. 같은 seed 짝 t CI (df 2).
- 결과: analysis_cub_lt_filter_snapshots_1104_160528_ffe5 — P1 거짓(CI 상한 < 0): −0.011 [−0.020, −0.003] → "cub_lt tail에서는 반대 방향; v0 학습의 attention 효과는 데이터에 따라 다르다"(크기는 Waterbirds의 1/15 수준). P2 참: −0.011 < +0.175. tail s_acc gap final −0.024 [−0.054, +0.005] (L1236).

#### H-A92 — 세 번째 무대 Aircraft(주 지표)에서 v0 학습이 student attention을 바꾸는가  [긍정]
- 위치·시점: L1237–L1240, 2026-11-04, 라운드 381
- 데이터셋·설정: aircraft; `analysis/aircraft_filter_snapshots.py`. v0@29(aircraft_final_trustfilt_k29_s1_1103_074527_357e, s2_1103_074535_db76, s3_1103_074540_2203), lateroll@29(aircraft_final_lateroll_k29_s1_1103_065756_f0d9, s2_1103_065801_38e1, s3_1103_065805_2130) × e25·e50·final.
- 주장(가설): Aircraft 전체 q_L gap은 불확실(Waterbirds 효과는 지름길 데이터에 묶인다).
- 사전 등록 판정 규칙: P1(주) 전체 q_L gap(final) CI ∋ 0, 확신 낮음~중간. P2 평균 < +0.0875, 확신 중간.
- 계획한 run·분석: 학습 없음. 같은 seed 짝 t CI (df 2).
- 결과: analysis_aircraft_filter_snapshots_1104_161434_157c (val 700장) — P1 참: +0.001 [−0.036, +0.038] → "H-A90의 차이는 Waterbirds에만 보인다". P2 참. s_acc gap final −0.005 [−0.031, +0.021] (L1240). 예측은 무효과(∋ 0)를 예측한 것이 맞았다.

#### H-A93 — 멘토의 뒤집힌 U자(attribution 일치도 vs KD 이득)를 Aircraft에서 다시 본다  [중립]
- 위치·시점: L1242–L1246, 2026-11-04, 라운드 382
- 데이터셋·설정: aircraft; `analysis/aircraft_inverted_u.py`. CE final seed 1·2·3(aircraft_final_ce_k0_s1_1102_123044_6d5f 등), Full@196 final seed 1·2·3(aircraft_final_full_k196_s1_1102_123044_ed5d 등), val 700장. g_i = Full − CE 정답, a_i = CE student rollout과 teacher rollout Spearman, 5분위.
- 주장(가설): 멘토 가설 "일치도가 너무 낮아도 높아도 KD 이득이 작다"(CUB H4 analysis_cub_budget_gonogo_1101_104255_4a16에서는 역U 아님)를 Aircraft에서 본다.
- 사전 등록 판정 규칙: P1(주) 뒤집힌 U자가 아니다(CUB와 같다), 확신 중간. C1·C5 CI 조합별 네 갈래 문구 등록.
- 계획한 run·분석: 학습 없음. 이미지 bootstrap 2000번, default_rng(20261104).
- 결과: analysis_aircraft_inverted_u_1104_162332_2b9a — P1 참: "뒤집힌 U자가 아니다; 끝 분위와의 차이는 불확실". 5분위 이득 [2.62, 0.71, 3.10, −0.48, 2.62]%p, C1 −1.51 [−5.48, +2.24], C5 −1.51 [−4.79, +1.82], Spearman(a, g) −0.008 (L1246). 중립 이유: 예측은 맞았으나 내용은 무효과(CI ∋ 0)이고 멘토 역U는 지지되지 않음.

#### H-A94 — Aircraft 이미지별 KD 이득은 teacher가 덜 확신하는 이미지에 몰리는가  [부정]
- 위치·시점: L1247–L1251, 2026-11-04, 라운드 383
- 데이터셋·설정: aircraft; `analysis/aircraft_gain_teacher_conf.py`. H-A93과 같은 run 6개. c_i = 깨끗한 teacher 최대 softmax, 5분위, C = Q1 − Q5.
- 주장(가설): KD 이득이 teacher 저확신(비정답 질량 큼) 이미지에 몰린다.
- 사전 등록 판정 규칙: P1(주) C CI 하한 > 0, 확신 낮음~중간. 세 갈래 문구 등록.
- 계획한 run·분석: 학습 없음. 이미지 bootstrap 2000번, default_rng(20261105).
- 결과: analysis_aircraft_gain_teacher_conf_1104_163219_24af — P1 거짓(CI ∋ 0): C −1.43 [−4.89, +1.95] → "양 끝 차이는 불확실". 5분위 이득 [−0.24, 3.81, 2.14, 1.19, 1.19]%p; Spearman(c, g) −0.037 [−0.064, +0.084]. val acc가 H-A93과 몇 장 다름(bf16 경로 차이로 보임, 기록만) (L1251).

#### H-A95 — Aircraft에서 MaskedKD@29의 이미지별 정확도 손실은 가린 teacher가 soft label을 잃는 이미지에 몰리는가  [긍정]
- 위치·시점: L1252–L1256, 2026-11-04, 라운드 384
- 데이터셋·설정: aircraft; `analysis/aircraft_mask_cost_fidelity.py`. maskedkd@29(aircraft_final_maskedkd_k29_s1_1102_132227_6542, s2_1102_180321_52e2, s3_1102_180336_347e), Full@196, CE(기록용). f = seed 평균 KL(p_T ‖ q_s), m = Full − maskedkd 정답, 5분위.
- 주장(가설): 손실이 가린 teacher KL 높은 이미지에 몰린다(토큰 예산을 이미지별로 나눌 근거 후보).
- 사전 등록 판정 규칙: P1(주) C = Q5 − Q1 CI 하한 > 0, 확신 낮음. 세 갈래 문구 등록.
- 계획한 run·분석: 학습 없음. 이미지 bootstrap 2000번, default_rng(20261106).
- 결과: analysis_aircraft_mask_cost_fidelity_1104_164143_f8c7 — P1 참: +6.19 [+1.72, +11.12]. 5분위 손실 [−1.43, 1.67, 5.00, 3.81, 4.76]%p. 단서: Spearman(f, m) +0.043 [−0.014, +0.128] 불확실, seed별 t C +7.38 [−7.71, +22.47] 불확실, Spearman(f, 확신) −0.330, 차이는 Q1 대 나머지이고 단조 아님 (L1256).

#### H-A96 — Aircraft 같은 비용 K=29에서 lateroll의 maskedkd 대비 이득은 maskedkd KL 높은 이미지에 몰리는가  [부정]
- 위치·시점: L1257–L1261, 2026-11-04, 라운드 385
- 데이터셋·설정: aircraft; `analysis/aircraft_lateroll_cost_fidelity.py`. maskedkd@29(H-A95 id), lateroll@29(aircraft_final_lateroll_k29_s1_1103_065756_f0d9 등), Full@196(기록용).
- 주장(가설): lateroll 이득(66.29 vs 65.29, 같은 12.99 GFLOPs)은 충실도 회복 때문이라 maskedkd KL 높은 이미지에 몰린다.
- 사전 등록 판정 규칙: P1(주) C = Q5 − Q1 평균 G CI 하한 > 0, 확신 낮음. 세 갈래 문구 등록.
- 계획한 run·분석: 학습 없음. 이미지 bootstrap 2000번, default_rng(20261107).
- 결과: analysis_aircraft_lateroll_cost_fidelity_1104_165052_3d58 — P1 거짓(CI ∋ 0): +1.43 [−2.95, +5.89] → "이미지별 충실도로는 lateroll 이득의 위치를 말하지 못한다". 5분위 G [−2.14, 3.10, −0.71, 5.00, −0.71]%p. 기록: lateroll 손실의 자기 kl_l 분위 Q5 − Q1 +5.00 [+0.40, +9.85] (L1261).

#### H-A97 — H-A95의 CUB 재현  [긍정]
- 위치·시점: L1262–L1266, 2026-11-04, 라운드 386
- 데이터셋·설정: cub; `analysis/cub_mask_cost_fidelity.py`(H-A95 코드, run id·RNG만 다름). maskedkd@29(final_maskedkd_k29_s1_1101_104303_b676, s2_1101_125958_5b02, s3_1101_140937_b00f), Full@196(cub_final_full_k196_s1_1030_153055_d87b, final_full_k196_s2_1101_125958_cc04, final_full_k196_s3_1101_140937_e8fa), CE(기록용), val 600장.
- 주장(가설): CUB에서도 MaskedKD 손실이 가린 teacher KL 높은 이미지에 몰린다.
- 사전 등록 판정 규칙: P1(주) C CI 하한 > 0, 확신 낮음. CI ∋ 0이면 "H-A95는 Aircraft 한 데이터의 관찰로 남는다".
- 계획한 run·분석: 학습 없음. 이미지 bootstrap 2000번, default_rng(20261108).
- 결과: analysis_cub_mask_cost_fidelity_1104_165915_959e — P1 참: +5.83 [+0.37, +11.62] → "H-A95가 CUB에서 재현됐다". 5분위 손실 [−0.83, −0.83, −0.28, 4.44, 5.00]%p. 단서: Spearman(f, m) +0.069 [−0.005, +0.160] 불확실, Spearman(f, 확신) −0.456, seed별 t +5.56 [−4.86, +15.98] 불확실 (L1266).

#### H-A98 — CUB에서 teacher 확신 층을 고정해도 MaskedKD 손실이 KL 높은 쪽에 남는가(난이도 혼입 떼기)  [긍정]
- 위치·시점: L1268–L1272, 2026-11-04, 라운드 387
- 데이터셋·설정: cub; `analysis/cub_mask_cost_fidelity_strat.py`. H-A97과 같은 run 9개. 층 = Full teacher 최대확률 3분위, 층 안 f 중앙값으로 반 나누기, D = 세 층 (높은 반 − 낮은 반) 평균.
- 주장(가설): H-A97의 결합은 난이도(teacher 확신)만으로 설명되지 않는다.
- 사전 등록 판정 규칙: P1(주) D CI 하한 > 0, 확신 낮음. 세 갈래 문구 등록.
- 계획한 run·분석: 학습 없음. 이미지 bootstrap 2000번, default_rng(20261109).
- 결과: analysis_cub_mask_cost_fidelity_strat_1104_170817_ab9d — P1 참: D +5.00 [+1.92, +8.14]%p. 층별 대비 [8.33, 5.67, 1.00]; 보조 D(CE 정답 seed 수 층) +7.23 [+0.68, +13.82]; 부분 Spearman(f, m | 확신) +0.077 [−0.008, +0.152] 불확실; seed별 D t +5.89 [+3.23, +8.55] (L1272).

#### H-A99 — H-A98의 Aircraft 재현  [부정]
- 위치·시점: L1273–L1277, 2026-11-04, 라운드 388
- 데이터셋·설정: aircraft; `analysis/aircraft_mask_cost_fidelity_strat.py`. H-A95와 같은 run 9개, val 700장, 층당 약 233장.
- 주장(가설): Aircraft에서도 확신 층 안에서 손실이 KL 높은 반에 남는다.
- 사전 등록 판정 규칙: P1(주) D CI 하한 > 0, 확신 중간. 세 갈래 문구 등록.
- 계획한 run·분석: 학습 없음. 이미지 bootstrap 2000번, default_rng(20261110).
- 결과: analysis_aircraft_mask_cost_fidelity_strat_1104_171636_5a44 — P1 거짓: D +3.26 [−0.19, +6.65]%p → "H-A98의 결과가 Aircraft에서 재현되는지 알 수 없다". 보조 D(CE 정답 층) +4.97 [+0.13, +9.67]; 부분 Spearman +0.025 [−0.025, +0.126]; seed별 D +8.87, +0.60, −1.98 → t +2.50 [−11.60, +16.59] (L1277).

#### H-A100 — H-A96의 CUB 재현: lateroll 이득은 maskedkd KL 높은 이미지에 몰리는가  [부정]
- 위치·시점: L1278–L1282, 2026-11-04, 라운드 389
- 데이터셋·설정: cub; `analysis/cub_lateroll_cost_fidelity.py`. maskedkd@29(H-A97 id), lateroll@29(final_lateroll_k29_s1_1101_104303_ef38, s2_1101_125958_6470, s3_1101_140937_ec98), Full@196(기록용).
- 주장(가설): CUB에서는 lateroll 이득이 maskedkd 가린 teacher가 soft label을 잃는 이미지에 몰린다.
- 사전 등록 판정 규칙: P1(주) C CI 하한 > 0, 확신 낮음. 세 갈래 문구 등록.
- 계획한 run·분석: 학습 없음. 이미지 bootstrap 2000번, default_rng(20261111).
- 결과: analysis_cub_lateroll_cost_fidelity_1104_172528_2a3c — P1 거짓(CI ∋ 0): +2.78 [−1.86, +7.72] → "두 데이터 모두 이미지별 충실도로는 lateroll 이득의 위치를 말하지 못한다". 5분위 G [−0.28, −0.56, 0.83, 2.78, 2.50]%p. 기록: seed별 t C +2.78 [+0.39, +5.17](0 위, 등록 밖 주장 아님); lateroll 자기 kl_l 분위 Q5 − Q1 +6.94 [+2.34, +11.56] (L1282).

#### H-A101 — cub_lt tail 판: lateroll의 tail 이득은 maskedkd가 soft label을 잃는 tail 이미지에 몰리는가  [부정]
- 위치·시점: L1283–L1287, 2026-11-04, 라운드 390
- 데이터셋·설정: cub_lt; `analysis/cub_lt_lateroll_cost_fidelity.py`. maskedkd@29(cub_lt_final_maskedkd_k29_s1_1103_234609_76d1, s2_1103_234647_0c6c, s3_1103_234704_b28b), lateroll@29(cub_lt_final_lateroll_k29_s1_1104_084157_2b15 등). 분위는 tail 안에서.
- 주장(가설): 꼬리 편향이 있을 때는 충실도 회복이 lateroll tail 이득의 위치를 말한다(H-A67 lateroll − maskedkd tail +5.78 [+1.52, +10.04]).
- 사전 등록 판정 규칙: P1(주) C_tail CI 하한 > 0, 확신 낮음. 세 갈래 문구 등록.
- 계획한 run·분석: 학습 없음. 이미지 bootstrap 2000번, default_rng(20261112).
- 결과: analysis_cub_lt_lateroll_cost_fidelity_1104_173507_2b0e — P1 거짓(CI ∋ 0): C_tail +5.00 [−3.12, +12.76] → "세 데이터 모두 이미지별 충실도로는 lateroll 이득의 위치를 말하지 못한다". tail 5분위 G [5.56, −2.22, 9.44, 5.56, 10.56]%p. 기록: tail − head 평균 G +5.67 [+2.33, +8.89]; seed별 tail C t +6.11 [+3.72, +8.50](등록 밖) (L1287).

#### H-A102 — cub_lt lateroll tail 이득은 student 특징에도 있는가, 선형 머리에만 있는가  [부정]
- 위치·시점: L1289–L1293, 2026-11-04, 라운드 391
- 데이터셋·설정: cub_lt; `analysis/cub_lt_lateroll_tail_feature.py`. H-A101과 같은 run 6개. pre-logit 특징 L2 정규화, val LOO cosine NCM. N_i = lateroll − maskedkd NCM 정답, G_i = logit.
- 주장(가설): tail 이득이 특징에도 있다.
- 사전 등록 판정 규칙: P1(주) tail 평균 N CI 하한 > 0, 확신 낮음~중간. 세 갈래 문구 등록.
- 계획한 run·분석: 학습 없음. 이미지 bootstrap 2000번, default_rng(20261113).
- 결과: analysis_cub_lt_lateroll_tail_feature_1104_174430_706d — P1 거짓(CI ∋ 0): tail N 0.00 [−2.33, +2.56]. 기록: tail G +5.78 [+3.22, +8.44], G − N +5.78 [+2.00, +9.33]; tail NCM 정확도 maskedkd 54.67, lateroll 54.67; tail logit 44.00 대 49.78 (L1293).

#### H-A103 — 균형 CUB에서도 lateroll − maskedkd의 logit 이득이 특징 NCM 이득보다 큰가  [부정]
- 위치·시점: L1294–L1298, 2026-11-04, 라운드 392
- 데이터셋·설정: cub; `analysis/cub_lateroll_feature_ncm.py`. H-A100과 같은 run 6개, val 600장.
- 주장(가설): cub_lt의 "머리 쪽" 읽기가 장꼬리 특유가 아니다(균형 데이터에서도 G − N > 0).
- 사전 등록 판정 규칙: P1(주) 평균 (G − N) CI 하한 > 0, 확신 낮음. 세 갈래 문구 등록.
- 계획한 run·분석: 학습 없음. 이미지 bootstrap 2000번, default_rng(20261114).
- 결과: analysis_cub_lateroll_feature_ncm_1104_175316_2b69 — P1 거짓(CI ∋ 0): G − N −1.44 [−3.22, +0.22]. 기록: 평균 N +2.61 [+1.22, +4.00], G +1.17 [−0.22, +2.44]; NCM maskedkd 66.95, lateroll 69.56. 정정 기록: 등록 근거의 "H-A100 logit 이득 +2.78"은 잘못 옮긴 값(실제 Q5 − Q1 seed별 t), 같은 run의 logit 이득은 +1.17 (L1298).

#### H-A104 — 세 번째 데이터 Aircraft에서 lateroll − maskedkd의 logit 이득이 NCM 이득보다 큰가  [부정]
- 위치·시점: L1299–L1303, 2026-11-04, 라운드 393
- 데이터셋·설정: aircraft; `analysis/aircraft_lateroll_feature_ncm.py`. H-A96과 같은 run 6개, val 700장.
- 주장(가설): Aircraft에서는 G − N > 0(균형 데이터 둘이 갈린다).
- 사전 등록 판정 규칙: P1(주) 평균 (G − N) CI 하한 > 0, 확신 낮음. 어느 경우든 H-A102~104 줄은 닫음.
- 계획한 run·분석: 학습 없음. 이미지 bootstrap 2000번, default_rng(20261114).
- 결과: analysis_aircraft_lateroll_feature_ncm_1104_180122_bdc4 — P1 거짓(CI ∋ 0): −1.52 [−3.52, +0.38]. 기록: 평균 N +2.52 [+1.05, +4.10], G +1.00 [−0.52, +2.43]; 방향은 균형 CUB와 같음 (L1303).

#### H-A105 — CUB에서 KD 이득(Full − CE)과 가림 손실(Full − MaskedKD@29)이 student 특징에 보이는가  [긍정]
- 위치·시점: L1304–L1308, 2026-11-04, 라운드 394
- 데이터셋·설정: cub; `analysis/cub_kd_gain_feature_ncm.py`. H-A97과 같은 run 9개(maskedkd@29, Full@196, CE 각 seed 1·2·3). LOO cosine NCM.
- 주장(가설): multi-view 가설(Allen-Zhu & Li ICLR 2023)대로 KD 이득은 특징 NCM에도 보인다; 가림 손실도 그렇다.
- 사전 등록 판정 규칙: P1(주) kd_gain 평균 N CI 하한 > 0, 확신 중간. P2(보조) mask_loss 평균 N CI 하한 > 0, 확신 낮음~중간.
- 계획한 run·분석: 학습 없음. 이미지 bootstrap 2000번, default_rng(20261115).
- 결과: analysis_cub_kd_gain_feature_ncm_1104_181011_af48 — P1 참: +1.78 [+0.39, +3.22]. P2 참: +2.83 [+1.17, +4.56]. 주의: seed t는 모두 0 포함 — kd_gain t +1.78 [−2.65, +6.21](seed별 +3.33, +2.17, −0.17), mask_loss t +2.83 [−3.35, +9.02]. NCM Full 69.78, maskedkd 66.95, CE 68.00 (L1308).

#### H-A106 — H-A105의 Aircraft 재현  [긍정]
- 위치·시점: L1309–L1313, 2026-11-04, 라운드 395
- 데이터셋·설정: aircraft; `analysis/aircraft_kd_gain_feature_ncm.py`. maskedkd@29·Full@196·CE final seed 1·2·3(Aircraft id), val 700장.
- 주장(가설): Aircraft에서도 KD 이득과 가림 손실이 특징 NCM에 있다.
- 사전 등록 판정 규칙: P1(주) kd_gain N CI 하한 > 0, 확신 중간. P2(보조) mask_loss N CI 하한 > 0, 확신 낮음~중간. 두 데이터 모두 하한 > 0일 때만 "두 데이터에서 같은 방향".
- 계획한 run·분석: 학습 없음. 이미지 bootstrap 2000번, default_rng(20261116).
- 결과: analysis_aircraft_kd_gain_feature_ncm_1104_181920_0135 — P1 참: +2.05 [+0.62, +3.52]. P2 참: +3.67 [+1.95, +5.53]. → "두 데이터에서 같은 방향". seed t: kd_gain +2.05 [−1.88, +5.97](0 포함), mask_loss +3.67 [+1.92, +5.42](0 제외). NCM Full 67.86, CE 65.81, maskedkd 64.19 (L1313).

#### H-A107 — CUB: 같은 비용 lateroll@29는 CE 위의 특징 이득을 지키는가  [부정]
- 위치·시점: L1314–L1319, L1321(종합), 2026-11-04, 라운드 396 (H-A108과 공동 등록)
- 데이터셋·설정: cub; `analysis/cub_lateroll_ce_feature_ncm.py`. lateroll@29(final_lateroll_k29_s1_1101_104303_ef38 등) + H-A105의 Full·CE 6개. 대비 late_gain = lateroll − CE, resid_loss = Full − lateroll. 미리 아는 것: seed 평균 NCM lateroll 69.56, CE 68.00, Full 69.78 (L1316).
- 주장(가설): lateroll은 CE 위의 특징 이득을 지킨다.
- 사전 등록 판정 규칙: P1(주) late_gain N CI 하한 > 0, CUB 확신 낮음~중간. P2(보조) resid_loss N CI 하한 > 0, CUB 확신 낮음(0 포함 예상).
- 계획한 run·분석: 학습 없음. 이미지 bootstrap 2000번, default_rng(20261117).
- 결과: analysis_cub_lateroll_ce_feature_ncm_1104_182901_6742 — P1 거짓(CI ∋ 0): late_gain N +1.56 [−0.06, +3.28]. P2 거짓(CI ∋ 0): +0.22 [−1.39, +1.84](0 포함 예상은 맞음). 기록: seed t late_gain +1.56 [+0.22, +2.89](0 제외) (L1319). 종합: "두 데이터에서 lateroll은 특징 이득을 지킨다"는 쓰지 않음, H-A105~108 줄 닫음 (L1321).

#### H-A108 — Aircraft: 같은 비용 lateroll@29는 CE 위의 특징 이득을 지키는가  [부정]
- 위치·시점: L1314–L1318, L1320–L1321, 2026-11-04, 라운드 396 (H-A107과 공동 등록)
- 데이터셋·설정: aircraft; `analysis/aircraft_lateroll_ce_feature_ncm.py`. lateroll@29(aircraft_final_lateroll_k29_s1_1103_065756_f0d9 등) + H-A106의 Full·CE 6개. 미리 아는 것: NCM 66.71, 65.81, 67.86 (L1316).
- 주장(가설): H-A107과 같음.
- 사전 등록 판정 규칙: P1(주) late_gain N CI 하한 > 0, Aircraft 확신 낮음. P2 resid_loss N CI 하한 > 0, 확신 낮음~중간.
- 계획한 run·분석: 학습 없음. 이미지 bootstrap 2000번, default_rng 20261118.
- 결과: analysis_aircraft_lateroll_ce_feature_ncm_1104_182905_5b28 — P1 거짓: +0.90 [−0.76, +2.62]. P2 거짓: +1.14 [−0.38, +2.71]. 기록: G resid_loss +1.76 [+0.24, +3.33] (L1320). 종합 읽기(추정): lateroll 특징 NCM은 CE와 Full 사이, 어느 쪽과의 차이도 불확실 (L1321).

#### H-A109 — CUB: 가림이 잃는 특징(NCM) 이득은 가린 teacher가 soft label을 잃는 이미지에 몰리는가  [부정]
- 위치·시점: L1322–L1327, L1329(종합), 2026-11-04, 라운드 397 (H-A110과 공동 등록)
- 데이터셋·설정: cub; `analysis/cub_mask_loss_ncm_fidelity.py`. H-A105와 같은 run 9개. f = 가린 teacher KL 분위, N = Full − maskedkd NCM 정답.
- 주장(가설): 특징 손실도 logit 손실(H-A97 Q5 − Q1 +5.83)처럼 KL 높은 이미지에 있다.
- 사전 등록 판정 규칙: P1 N Q5 − Q1 CI 하한 > 0, 확신 낮음~중간. 두 데이터 모두 하한 > 0일 때만 "두 데이터에서 같은 위치".
- 계획한 run·분석: 학습 없음. 이미지 bootstrap 2000번, default_rng(20261119).
- 결과: analysis_cub_mask_loss_ncm_fidelity_1104_183949_19d2 — P1 거짓(CI ∋ 0): +1.39 [−4.00, +7.25]. 분위별 N [1.94, 4.44, 0.56, 4.17, 3.33]; G Q5 − Q1 +5.83 [+0.44, +11.57](H-A97 재현). 평균 N +2.89(H-A105 +2.83과 0.06 차이, attention 명시 경로 때문) (L1327). 종합 읽기(추정): 특징 NCM 손실은 분위마다 +2~5%p로 평평 (L1329).

#### H-A110 — Aircraft: 가림이 잃는 특징 이득은 KL 높은 이미지에 몰리는가  [부정]
- 위치·시점: L1322–L1326, L1328–L1329, 2026-11-04, 라운드 397 (H-A109와 공동 등록)
- 데이터셋·설정: aircraft; `analysis/aircraft_mask_loss_ncm_fidelity.py`. H-A106과 같은 run 9개.
- 주장(가설): H-A109와 같음.
- 사전 등록 판정 규칙: H-A109와 같음(확신 낮음~중간).
- 계획한 run·분석: 학습 없음. 이미지 bootstrap 2000번, default_rng 20261120.
- 결과: analysis_aircraft_mask_loss_ncm_fidelity_1104_183953_bf51 — P1 거짓(CI ∋ 0): −0.24 [−5.67, +4.95]. G Q5 − Q1 +6.19 [+1.46, +10.96](H-A95 재현). 참고: summary의 verdict 라벨 문자열이 잘못 붙음(뜻은 "logit 손실 하한 > 0") (L1328). 종합: "두 데이터에서 같은 위치"는 쓰지 않음, H-A105~110 줄 닫음 (L1329).

#### H-A111 — CUB: 가림의 특징 손실은 전역 기하(클래스 여백) 변화인가  [긍정]
- 위치·시점: L1331–L1336, L1338(종합), 2026-11-04, 라운드 398 (H-A112와 공동 등록)
- 데이터셋·설정: cub; `analysis/cub_feature_class_margin.py`. H-A109와 같은 run 9개. 여백 m(i) = cos(자기 클래스 LOO 평균) − max 다른 클래스 cos; NC1 비 기록(Papyan et al. PNAS 2020).
- 주장(가설): 평평한 특징 손실은 특징 공간 전체의 클래스 기하 변화다.
- 사전 등록 판정 규칙: P1(주) Full − maskedkd 평균 M CI 하한 > 0, 확신 중간~높음. P2 maskedkd − CE CI 상한 < 0, 확신 낮음.
- 계획한 run·분석: 학습 없음. 이미지 bootstrap 2000번, default_rng(20261121).
- 결과: analysis_cub_feature_class_margin_1104_185131_3307 — P1 참: +2.93 [+2.36, +3.49]. P2 참: −1.45 [−2.00, −0.88] → "maskedkd@29 특징은 CE보다 여백이 작다". seed t P1 [+1.84, +4.01], P2 [−2.15, −0.74]. 평균 여백 maskedkd 8.02, CE 9.47, Full 10.95. NC1 maskedkd 0.369, CE 0.385, Full 0.366 (L1336).

#### H-A112 — Aircraft: 가림의 특징 손실은 클래스 여백 변화인가  [긍정]
- 위치·시점: L1331–L1335, L1337–L1338, 2026-11-04, 라운드 398 (H-A111과 공동 등록)
- 데이터셋·설정: aircraft; `analysis/aircraft_feature_class_margin.py`. H-A110과 같은 run 9개.
- 주장(가설): H-A111과 같음.
- 사전 등록 판정 규칙: H-A111과 같음.
- 계획한 run·분석: 학습 없음. 이미지 bootstrap 2000번, default_rng 20261122.
- 결과: analysis_aircraft_feature_class_margin_1104_185136_2f8a — P1 참: +3.94 [+3.36, +4.47]. P2 참: −3.02 [−3.56, −2.49]. 평균 여백 maskedkd 6.05, CE 9.07, Full 9.99. NC1 maskedkd 0.678, CE 0.622, Full 0.595 (L1337). 종합: "두 데이터에서 같은 방향"; NC1은 Aircraft에서만 같은 방향 (L1338).

#### H-A113 — CUB: student 특징의 가장 가까운 다른 클래스가 teacher 2위인가, 가림이 그 전달을 잃는가  [긍정]
- 위치·시점: L1340–L1345, L1347(종합), 2026-11-04, 라운드 399 (H-A114와 공동 등록)
- 데이터셋·설정: cub; `analysis/cub_feature_confuser_teacher.py`. H-A111과 같은 run 9개. t2 = full teacher 정답 제외 1위, 겹침 o = 1[n_s = t2].
- 주장(가설): Full KD는 teacher 클래스 관계(dark knowledge; Hinton 2015, Furlanello ICML 2018)를 특징에 넘기고, 가림은 이를 잃는다.
- 사전 등록 판정 규칙: P1(주) Full − maskedkd 평균 O CI 하한 > 0, 확신 중간~낮음. P2 Full − CE CI 하한 > 0, 확신 중간.
- 계획한 run·분석: 학습 없음. 이미지 bootstrap 2000번, default_rng(20261123).
- 결과: analysis_cub_feature_confuser_teacher_1104_190158_17f1 (teacher val 84.67) — P1 참: +2.67 [+0.61, +4.67](seed t [+1.17, +4.16]). P2 불확실: +1.06 [−0.50, +2.61]. 겹침 수준 maskedkd 39.2, CE 40.8, Full 41.9(우연 0.50). 가린 teacher 2위 = full teacher 2위: 29.3·27.8·31.5% (L1345). 보조 P2는 틀림.

#### H-A114 — Aircraft: teacher 2위 클래스 겹침과 가림  [긍정]
- 위치·시점: L1340–L1344, L1346–L1347, 2026-11-04, 라운드 399 (H-A113과 공동 등록)
- 데이터셋·설정: aircraft; `analysis/aircraft_feature_confuser_teacher.py`. H-A112와 같은 run 9개.
- 주장(가설): H-A113과 같음.
- 사전 등록 판정 규칙: H-A113과 같음.
- 계획한 run·분석: 학습 없음. 이미지 bootstrap 2000번, default_rng 20261124.
- 결과: analysis_aircraft_feature_confuser_teacher_1104_190202_3ec8 (teacher val 77.43) — P1 참: +3.52 [+1.67, +5.38]. P2 참: +2.38 [+0.86, +3.95]. 겹침 수준 maskedkd 48.8, CE 49.95, Full 52.3(우연 1.01) (L1346). 종합: P1 두 데이터 같은 방향; P2는 Aircraft만 참. 읽기(추정): maskedkd student는 가린 teacher 혼동 구조를 배우지 않고 CE 수준에 머문다 (L1347).

#### H-A115 — CUB: 같은 비용 lateroll@29는 teacher 혼동 구조의 특징 전달을 지키는가  [중립]
- 위치·시점: L1349–L1354, L1356(종합), 2026-11-04, 라운드 400 (H-A116과 공동 등록)
- 데이터셋·설정: cub; `analysis/cub_lateroll_confuser_teacher.py`. lateroll@29(final_lateroll_k29_s1_1101_104303_ef38 등) + H-A113의 maskedkd·Full 6개.
- 주장(가설): lateroll이 혼동 구조 전달을 되돌린다("lateroll은 전달을 지킨다"는 P1 ∋ 0 이면서 P2 하한 > 0일 때만).
- 사전 등록 판정 규칙: P1 Full − lateroll 평균 O; 예측 두 데이터 모두 CI ∋ 0(확신 중간). P2 lateroll − maskedkd; 예측 CUB CI ∋ 0(확신 낮음).
- 계획한 run·분석: 학습 없음. 이미지 bootstrap 2000번, default_rng(20261125).
- 결과: analysis_cub_lateroll_confuser_teacher_1104_191217_b588 — P1 불확실: +1.61 [−0.17, +3.50]. P2 불확실: +1.06 [−0.67, +2.83]. 예측 둘 다 맞음. 기록: logit 겹침 lateroll − maskedkd +4.22 [+2.06, +6.39] (L1354). 중립 이유: 예측은 맞았으나 둘 다 CI ∋ 0이라 "지킨다"를 쓰지 않음.

#### H-A116 — Aircraft: lateroll@29는 혼동 구조의 특징 전달을 지키는가  [부정]
- 위치·시점: L1349–L1353, L1355–L1356, 2026-11-04, 라운드 400 (H-A115와 공동 등록)
- 데이터셋·설정: aircraft; `analysis/aircraft_lateroll_confuser_teacher.py`. lateroll@29(aircraft_final_lateroll_k29_s1_1103_065756_f0d9 등) + H-A114의 maskedkd·Full 6개.
- 주장(가설): H-A115와 같음.
- 사전 등록 판정 규칙: P1 예측 CI ∋ 0(확신 중간). P2 예측 Aircraft 하한 > 0(확신 낮음).
- 계획한 run·분석: 학습 없음. 이미지 bootstrap 2000번, default_rng 20261126.
- 결과: analysis_aircraft_lateroll_confuser_teacher_1104_191222_cc64 — P1 참(하한 > 0): +2.19 [+0.48, +3.91] → "lateroll@29도 teacher 혼동 구조 전달의 일부를 잃는다". P2 불확실: +1.29 [−0.43, +2.91]. 예측 둘 다 틀림. 기록: logit 겹침 lateroll − maskedkd +4.14 [+2.29, +5.95] (L1355). 종합: "lateroll은 전달을 지킨다"는 두 데이터 모두 쓰지 않음, H-A113~116 줄 닫음 (L1356).

#### H-A117 — CUB: 가림은 student 출력 보정(NLL·ECE)을 잃는가, lateroll이 되돌리는가  [긍정]
- 위치·시점: L1358–L1363, L1365(종합), 2026-11-04, 라운드 401 (H-A118과 공동 등록; 등록 커밋 925c9e8, L1362)
- 데이터셋·설정: cub; `analysis/cub_mask_calibration.py`. maskedkd@29, lateroll@29, Full@196, CE 각 seed 1·2·3 (12 run, id는 L1358). 온도 1 NLL, ECE 15구간(Guo et al. ICML 2017).
- 주장(가설): 정확도 밖에서 가림이 잃는 것이 출력 분포(보정)에 있다(Müller et al. NeurIPS 2019; Yuan et al. CVPR 2020).
- 사전 등록 판정 규칙: P1(주) maskedkd − Full 평균 NLL CI 하한 > 0, 확신 중간. P2 ECE 차이 CI ∋ 0, 확신 낮음. "보정만의 손실"은 ECE 하한 > 0일 때만.
- 계획한 run·분석: 학습 없음. 이미지 bootstrap 2000번, default_rng 20261127.
- 결과: analysis_cub_mask_calibration_1104_192252_d0b4 (teacher NLL 0.664·ECE 6.19) — P1 참: +0.240 [+0.214, +0.267]. P2 하한 > 0: ECE ×100 +12.43 [+10.15, +13.72](예측 ∋ 0은 틀림). 기록: maskedkd − lateroll NLL +0.167 [+0.148, +0.184] → "lateroll이 NLL 손실 일부를 되돌린다(기록)"; CE − Full NLL +0.129; 12 run 모두 conf − acc 음수(확신 부족), maskedkd −24.7~−25.9 (L1363).

#### H-A118 — Aircraft: 가림의 출력 보정 손실  [긍정]
- 위치·시점: L1358–L1362, L1364–L1365, 2026-11-04, 라운드 401 (H-A117과 공동 등록)
- 데이터셋·설정: aircraft; `analysis/aircraft_mask_calibration.py`. 12 run(Aircraft maskedkd@29, lateroll@29, Full@196, CE).
- 주장(가설): H-A117과 같음.
- 사전 등록 판정 규칙: H-A117과 같음.
- 계획한 run·분석: 학습 없음. 이미지 bootstrap 2000번, default_rng 20261128.
- 결과: analysis_aircraft_mask_calibration_1104_192256_9dbb (teacher NLL 0.915·ECE 13.16) — P1 참: +0.280 [+0.251, +0.310]. P2 하한 > 0: +10.16 [+7.20, +11.33]. 기록: maskedkd − lateroll NLL +0.167 [+0.148, +0.187]; conf − acc 12개 모두 음수(maskedkd −17.3~−19.1, Full −5.5~−6.5) (L1364). 종합: "두 데이터에서 같은 방향", "보정만의 손실"이라 쓸 수 있으나 모양은 전역 확신 부족; maskedkd는 CE보다도 NLL·ECE가 나쁨(기록); 예측 P1 맞음, P2(∋ 0) 틀림 (L1365).

#### H-A119 — CUB: 가림의 보정 손실은 온도 하나로 사라지는가  [긍정]
- 위치·시점: L1367–L1372, L1374(종합), 2026-11-04, 라운드 402 (H-A120과 공동 등록; 등록 커밋 8603926, L1371)
- 데이터셋·설정: cub; `analysis/cub_mask_tempscale.py`. H-A117과 같은 12 run. 온도 T를 짝·홀 2-fold로 맞춤([0.1, 10] 로그 격자 400개).
- 주장(가설): 온도 보정 뒤에도 NLL 차이가 남는다(정확도 차이 때문); 남은 비율 0.3~0.6; ECE 차이는 사라진다; 모든 run T < 1, maskedkd T 가장 작음.
- 사전 등록 판정 규칙: P1(주) 온도 보정 뒤 maskedkd − Full NLL CI 하한 > 0, 확신 중간. P2 온도 ECE 차이 CI ∋ 0, 확신 중간. T 예측 확신 높음. "모양 손실"은 P2 하한 > 0일 때만.
- 계획한 run·분석: 학습 없음. 이미지 bootstrap 2000번(T 고정), default_rng 20261129.
- 결과: analysis_cub_mask_tempscale_1104_193308_c994 — P1 참: +0.075 [+0.037, +0.115], 남은 비율 0.31. P2 불확실: −0.82 [−1.86, +1.29]. 기록: lateroll − Full +0.005 [−0.021, +0.033](남은 비율 0.07); maskedkd − lateroll +0.070 [+0.044, +0.097]; T maskedkd 0.57~0.64, Full 0.67~0.74 (L1372).

#### H-A120 — Aircraft: 가림의 보정 손실은 온도 하나로 사라지는가  [긍정]
- 위치·시점: L1367–L1371, L1373–L1374, 2026-11-04, 라운드 402 (H-A119와 공동 등록)
- 데이터셋·설정: aircraft; `analysis/aircraft_mask_tempscale.py`. H-A118과 같은 12 run.
- 주장(가설): H-A119와 같음.
- 사전 등록 판정 규칙: H-A119와 같음.
- 계획한 run·분석: 학습 없음. 이미지 bootstrap 2000번, default_rng 20261130.
- 결과: analysis_aircraft_mask_tempscale_1104_193313_0d08 — P1 참: +0.142 [+0.106, +0.177], 남은 비율 0.51. P2 불확실: −0.78 [−2.09, +1.28]. 기록: lateroll − Full +0.063 [+0.033, +0.092](남은 비율 0.56); T maskedkd 0.64~0.67, Full 0.78~0.81 (L1373). 종합: "두 데이터에서 같은 방향", "모양 손실"이라 쓰지 않음; 읽기(추정) 온도 1 보정 손실은 대부분(CUB 약 70%, Aircraft 약 50%) 전역 확신 축소; 예측 P1·P2·T 모두 맞음; H-A117~120 줄 닫음 (L1374).

### 2.5 L1375–L1600: 세 게이트 분석 2(H-A121–A166)
개요:
- 이 범위(라운드 403~430)는 모두 **학습 없는 사후 분석**이다. H-A121~H-A156은 짝(CUB 또는 cub_lt = 홀수 id, Aircraft = 짝수 id)으로 등록되었고, 짝수 id는 별도 굵은 제목 없이 홀수 id 제목 안에 함께 있다(예: "H-A121·H-A122"). H-A157~H-A166은 id 하나가 한 줄이며, H-A159~H-A162는 한 id 안에서 CUB·Aircraft를 함께 다룬다. 각 항목은 등록(결과 전) → 결과 → "줄은 닫는다/닫음" 순서.
- 흐름: (1) 가림 KD student의 보정(NLL) 손실이 K·선택기·온도에 따라 어떻게 다른가(H-A121~126) → (2) 보정 뒤 남는 차이가 비정답 분포 "모양"에 있고 주로 teacher 혼동 상위 클래스에 있다(H-A127~130) → (3) 그 student 손실이 가린 teacher 신호 손실과 이미지 단위로 약하게(ρ ≈ 0.2) 이어지고, 학습 view·e25/e50 스냅샷에서도 그렇다(H-A131~136) → (4) 학습 후반 maskedkd 신호 악화 기전: attention 집중(CUB만), 선택 집합 변화, teacher 지도에서 멀어짐(H-A137~144) → (5) teacher_topk(teacher 자기 rollout 상위 29) 집합이 왜 덜 충실한가: 뭉침·sink 기전은 기각, patch 단위 손실의 합, 평평한 teacher 지도(H-A145~156) → (6) run 수준 충실도–정확도 순위(H-A157·158), trustfilt 필터의 추가 KL 분해(H-A159·160), 가린 teacher 정답 여부 차와 student 오답의 이미지 단위 연결(H-A161~166; cub_lt tail의 maskedkd 짝에서만 연결 확인).
- 모든 항목은 "분석이라 방법 주장 아님 / 새 선택기·학습 job 없음"으로 등록되었다.
- 날짜: analysis id 날짜 표기는 H-A121~H-A161이 1104(11-04), H-A162~H-A166이 1105(11-05)다. id 안의 시각이 어느 시간대인지는 원문에 기록 없음이라 KST로 변환하지 않았다.
- 범위 경계: L1601부터 H-A167이 시작하므로 이 파일에 포함하지 않았다.

---

#### H-A121 — 가림 KD의 NLL 손실은 K가 커지면 줄어드는가 (CUB)  [긍정]
- 위치·시점: PROPOSALS.md L1375–L1382 (H-A122와 공동 등록), 라운드 403 등록·결과, analysis id 날짜 1104
- 데이터셋·설정: CUB. 분석 `analysis/cub_mask_k_calibration.py`, 최종 가중치, val 전부, 증강 없음, 온도 1 (L1375). 학습 없음.
- 주장(가설): H-A117·118이 K=29에서 본 maskedkd − Full NLL 손실(+0.240·+0.280, L1375)이 K(12·29·49·98)를 따라 어떻게 변하는지, 큰 K에서도 남는지 본다.
- 사전 등록 판정 규칙: P1(주) = CUB maskedkd@49 − Full NLL(seed 1·2·3이 다 있는 가장 큰 K; @98은 seed 1만이라 기록), P2(주, 용량-반응) = maskedkd@12 − maskedkd@49 NLL (L1376). 각 갈래(하한>0 / 상한<0 / CI∋0)별 문구 사전 지정 (L1379). 예측: P1 하한>0(확신 중간), P2 하한>0(확신 높음) (L1378).
- 계획한 run·분석: maskedkd@12·29·49 (seed 1·2·3), @98 (seed 1만, cub_final_maskedkd_k98_s1_1030_153055_cdbc), Full@196 (cub_final_full_k196_s1_1030_153055_d87b 등 3개) (L1375). 이미지 bootstrap 2000번, default_rng(20261131), 95% 분위 CI (L1376).
- 결과 (analysis_cub_mask_k_calibration_1104_194351_020e, L1380): P1 참 — maskedkd@49 − Full NLL +0.039 [+0.020, +0.058]. P2 참 — @12 − @49 +0.633 [+0.606, +0.661]. 기록: K별 maskedkd − Full NLL @12 +0.672, @29 +0.240, @98 seed 1 −0.006 [−0.030, +0.018]; ECE×100 @12 +28.58 … @98 s1 +0.64. 예측 P1·P2 모두 CUB에서 맞음 (L1382).

#### H-A122 — 가림 KD의 NLL 손실은 K가 커지면 줄어드는가 (Aircraft)  [중립]
(혼재: P2는 지지, 주 P1은 CI ∋ 0으로 불확실)
- 위치·시점: PROPOSALS.md L1375–L1382 (H-A121 제목 안에 함께 등록), 라운드 403, analysis id 날짜 1104
- 데이터셋·설정: Aircraft. `analysis/aircraft_mask_k_calibration.py` (같은 코드, run·bootstrap seed·P1 K·문서만 다름) (L1375).
- 주장(가설): H-A121과 같음.
- 사전 등록 판정 규칙: P1(주) = Aircraft maskedkd@98 − Full NLL, P2 = @12 − @49 (L1376). 예측 P1 하한>0(중간), P2 하한>0(높음) (L1378).
- 계획한 run·분석: maskedkd@12·29·49·98, Full@196 각 seed 1·2·3 (L1375). bootstrap default_rng(20261132) (L1376).
- 결과 (analysis_aircraft_mask_k_calibration_1104_194355_c417, L1381): P1 거짓(CI ∋ 0) — @98 − Full NLL +0.004 [−0.011, +0.021] → "큰 예산에서 NLL 손실은 불확실하다". P2 참 — +0.580 [+0.548, +0.611]. 기록: @49 − Full +0.091 [+0.070, +0.109]. 종합: P2만 두 데이터 같은 방향, P1은 예측이 Aircraft에서 틀림 (L1382).

#### H-A123 — K=29 NLL 손실은 maskedkd 규칙에만 큰가, 다른 선택기에도 있는가 (CUB)  [긍정]
- 위치·시점: PROPOSALS.md L1383–L1390 (H-A124와 공동 등록), 라운드 404, analysis id 날짜 1104
- 데이터셋·설정: CUB, `analysis/cub_selector_calibration.py`, 온도 1, val 전부 (L1383). K=29 선택기: maskedkd, rollout, trustmask_v1, trustfilt, tome, random + Full@196, 각 seed 1·2·3 (21 run, id는 L1383).
- 주장(가설): 같은 teacher 비용에서 maskedkd(student 마지막 층 attention)의 NLL 손실이 teacher 쪽 신호를 쓰는 선택기보다 큰지 (L1383).
- 사전 등록 판정 규칙: P1(주) = maskedkd@29 − rollout@29 NLL, P2(주) = maskedkd@29 − trustmask_v1@29 NLL, 세 갈래 문구 (L1384, L1387). 예측 P1 하한>0(중간), P2 하한>0(중간~높음) (L1386).
- 계획한 run·분석: 위 21 run, bootstrap 2000, default_rng(20261133) (L1384).
- 결과 (analysis_cub_selector_calibration_1104_195453_bfaa, L1388): P1 참 — maskedkd − rollout NLL +0.123 [+0.105, +0.143]; P2 참 — maskedkd − v1 +0.167 [+0.149, +0.186]. 기록: 선택기 − Full NLL maskedkd +0.240, trustfilt +0.148, rollout +0.117, v1 +0.073, random +0.613, tome +0.860 (모두 하한>0). 예측 맞음 (L1390).

#### H-A124 — 같은 질문 (Aircraft)  [긍정]
- 위치·시점: PROPOSALS.md L1383–L1390, 라운드 404, analysis id 날짜 1104
- 데이터셋·설정: Aircraft, `analysis/aircraft_selector_calibration.py`, 21 run (id는 L1383).
- 주장·판정 규칙·예측: H-A123과 같음 (L1384–L1387). bootstrap default_rng(20261134).
- 결과 (analysis_aircraft_selector_calibration_1104_195457_64c2, L1389): P1 참 +0.122 [+0.100, +0.144]; P2 참 +0.185 [+0.164, +0.206]. 기록: 선택기 − Full NLL maskedkd +0.280, rollout +0.158, trustfilt +0.139, v1 +0.095, random +0.566, tome +0.764. 종합: 두 데이터에서 같은 방향; 손실 일부는 가림 일반, 일부(약 40~50%, rollout 기준, "읽기, 추정")는 student attention 규칙의 것 (L1390).

#### H-A125 — 선택기 사이 NLL 차이는 온도 보정으로 사라지는가 (CUB)  [긍정]
- 위치·시점: PROPOSALS.md L1391–L1398 (H-A126과 공동 등록), 라운드 405, analysis id 날짜 1104
- 데이터셋·설정: CUB, `analysis/cub_selector_tempscale.py` (H-A119 방식), run은 H-A123과 같은 21개 (L1391).
- 주장(가설): 온도 1의 maskedkd − rollout·v1 차이 중 얼마가 전역 온도로 사라지는가 (L1391).
- 사전 등록 판정 규칙: 홀짝 2-fold 온도 맞춤(격자 0.1~10, 로그 400점) 뒤 P1 = maskedkd − rollout, P2 = maskedkd − v1 보정 NLL, 세 갈래 문구 (L1392, L1395). 예측: P1 하한>0이지만 온도 1 차이의 절반 아래로 줄어듦(중간), P2 하한>0(중간~높음), tome 차이 크게 줄어듦(낮음) (L1394).
- 계획한 run·분석: bootstrap 2000, default_rng(20261135) (L1392).
- 결과 (analysis_cub_selector_tempscale_1104_200538_5777, L1396): P1 참 — 보정 뒤 +0.053 [+0.021, +0.083], 남은 비율 0.43; P2 참 — +0.068 [+0.044, +0.095], 남은 비율 0.41. 기록: maskedkd − tome −0.025 [−0.071, +0.020] (남은 비율 0.04). 보정 뒤 rollout − Full +0.022 [−0.010, +0.053], v1 − Full +0.007 [−0.024, +0.038]. 예측 모두 맞음 (L1398).

#### H-A126 — 같은 질문 (Aircraft)  [긍정]
- 위치·시점: PROPOSALS.md L1391–L1398, 라운드 405, analysis id 날짜 1104
- 데이터셋·설정: Aircraft, `analysis/aircraft_selector_tempscale.py`, 21 run. bootstrap default_rng(20261136) (L1391–L1392).
- 주장·판정 규칙·예측: H-A125와 같음.
- 결과 (analysis_aircraft_selector_tempscale_1104_200542_1624, L1397): P1 참 +0.056 [+0.026, +0.086] (남은 비율 0.46); P2 참 +0.096 [+0.067, +0.126] (남은 비율 0.52). 기록: maskedkd − tome −0.024 [−0.064, +0.020]. 종합: 두 데이터 같은 방향, 온도 1 차이 중 약 40~50%가 보정 뒤에도 남음; tome 손실은 거의 전역 온도 (L1398).

#### H-A127 — 보정 뒤 남는 차이는 비정답 클래스 분포 "모양"에 있는가 (CUB)  [긍정]
- 위치·시점: PROPOSALS.md L1399–L1405 (H-A128과 공동 등록), 라운드 406, analysis id 날짜 1104
- 데이터셋·설정: CUB, `analysis/cub_selector_nontarget_shape.py`, run은 H-A125와 같은 21개, 같은 2-fold 온도 (L1399–L1400).
- 주장(가설): 보정 뒤 student의 비정답 분포가 maskedkd에서 full teacher로부터 더 멀다 (L1399).
- 사전 등록 판정 규칙: nt_i = KL(teacher_nt ‖ student_nt at T). P1(주) = maskedkd − rollout 평균 D, P2 = maskedkd − v1, 세 갈래 문구 (L1400, L1402). 예측 P1 하한>0(중간), P2 하한>0(중간), tome − Full 하한>0이고 maskedkd보다 큼(낮음) (L1401).
- 계획한 run·분석: bootstrap 2000, default_rng(20261137) (L1400).
- 결과 (analysis_cub_selector_nontarget_shape_1104_201641_fa41, L1403): P1 참 — +0.120 [+0.093, +0.149] (온도 1 차이 +0.086보다 큼); P2 참 — +0.152 [+0.124, +0.181]. 기록: 보정 뒤 선택기 − Full 비정답 KL maskedkd +0.108, rollout −0.011 [−0.041, +0.019], v1 −0.044 [−0.073, −0.015], tome +0.488. top-5 겹침×100 maskedkd − rollout −2.59. 예측 모두 맞음 (L1405).

#### H-A128 — 같은 질문 (Aircraft)  [긍정]
- 위치·시점: PROPOSALS.md L1399–L1405, 라운드 406, analysis id 날짜 1104
- 데이터셋·설정: Aircraft, `analysis/aircraft_selector_nontarget_shape.py`, default_rng(20261138) (L1399–L1400).
- 주장·판정 규칙·예측: H-A127과 같음.
- 결과 (analysis_aircraft_selector_nontarget_shape_1104_201645_aeb1, L1404): P1 참 +0.132 [+0.106, +0.161]; P2 참 +0.127 [+0.102, +0.152]. 기록: 보정 뒤 rollout·v1·trustfilt − Full 은 CI ∋ 0, maskedkd +0.131. 종합: 같은 K=29에서 비정답 모양 손실이 보이는 선택기는 maskedkd(그리고 tome·random)뿐 (L1405).

#### H-A129 — 비정답 모양 손실은 teacher 혼동 상위 클래스에 있는가, 꼬리에 퍼져 있는가 (CUB)  [긍정]
- 위치·시점: PROPOSALS.md L1406–L1412 (H-A130과 공동 등록), 라운드 407, analysis id 날짜 1104
- 데이터셋·설정: CUB, `analysis/cub_selector_nontarget_split.py`, run·온도 방식은 H-A127과 같음 (L1406).
- 주장(가설): maskedkd − rollout 비정답 KL을 teacher 비정답 상위 5(H)와 나머지(R)로 연쇄 법칙 분해(nt = mass + head + tail) (L1407).
- 사전 등록 판정 규칙: P1(주) = maskedkd − rollout D(mass + head), P2 = D(tail); 둘 다 하한>0이면 (mass+head)/nt 비율 CI로 "주로 혼동 상위"(>0.5)/"주로 꼬리"(<0.5)/"양쪽 비슷" 판정 (L1407, L1409). 예측 P1 하한>0(중간), P2 하한>0(낮음), 비율>0.5(낮음) (L1408).
- 계획한 run·분석: bootstrap 2000, default_rng(20261139) (L1407).
- 결과 (analysis_cub_selector_nontarget_split_1104_202759_5a49, L1410): P1 참 +0.076 [+0.051, +0.102]; P2 참 tail +0.044 [+0.037, +0.051]; 비율 0.64 [0.55, 0.70] → "주로 혼동 상위 클래스". nt 합 +0.1196, 잔차 0. teacher p(H) 평균 0.81. 예측 모두 맞음 (L1412).

#### H-A130 — 같은 질문 (Aircraft)  [긍정]
- 위치·시점: PROPOSALS.md L1406–L1412, 라운드 407, analysis id 날짜 1104
- 데이터셋·설정: Aircraft, `analysis/aircraft_selector_nontarget_split.py`, default_rng(20261140).
- 주장·판정 규칙·예측: H-A129와 같음.
- 결과 (analysis_aircraft_selector_nontarget_split_1104_202803_57bc, L1411): P1 참 +0.120 [+0.094, +0.147]; P2 참 tail +0.011 [+0.009, +0.014]; 비율 0.91 [0.89, 0.93] → "주로 혼동 상위 클래스". teacher p(H) 평균 0.91. 종합: 두 데이터 같은 방향. 주의 기록: 비율은 teacher 질량이 상위 5에 몰린 것을 반영 (L1412).

#### H-A131 — student 비정답 모양 손실은 가린 teacher 신호 손실과 이미지 단위로 이어지는가 (CUB, clean view)  [긍정]
- 위치·시점: PROPOSALS.md L1414–L1421 (H-A132와 공동 등록), 라운드 408, analysis id 날짜 1104
- 데이터셋·설정: CUB, `analysis/cub_signal_student_nt_link.py`, maskedkd@29·rollout@29 seed 1·2·3 (6 run) (L1414).
- 주장(가설): maskedkd student가 rollout보다 비정답 모양을 더 잃는 이미지가, maskedkd 규칙으로 가린 teacher(KD 신호)가 모양을 더 잃는 이미지와 같은가 (L1414).
- 사전 등록 판정 규칙: P1(주) = 이미지 사이 Spearman(dS, dG), P2 = 평균 dG, 세 갈래 문구 (L1415, L1418). 한계: clean val view·final student (L1416). 예측 P1 하한>0(낮음), P2 하한>0(중간) (L1417).
- 계획한 run·분석: bootstrap 2000, default_rng(20261141) (L1415).
- 결과 (analysis_cub_signal_student_nt_link_1104_204037_8967, L1419): P1 참 — ρ +0.21 [+0.13, +0.29]; P2 참 — 평균 dG +0.496 [+0.408, +0.591] nats. 기록: 신호 차이(0.50)가 student 차이(0.12)의 약 4배; 가린 teacher 정확도 maskedkd 55.3·58.0·58.7 대 rollout 70.3·70.8·71.5. 재측정 정확도 rollout s3 80.83 대 metrics 80.67 (bf16 경로 차이로 추정). 예측 맞음; 상관은 약함(ρ ≈ 0.2) (L1421).

#### H-A132 — 같은 질문 (Aircraft, clean view)  [긍정]
- 위치·시점: PROPOSALS.md L1414–L1421, 라운드 408, analysis id 날짜 1104
- 데이터셋·설정: Aircraft, `analysis/aircraft_signal_student_nt_link.py`, default_rng(20261142).
- 주장·판정 규칙·예측: H-A131과 같음.
- 결과 (analysis_aircraft_signal_student_nt_link_1104_204042_2c89, L1420): P1 참 +0.24 [+0.16, +0.31]; P2 참 +0.479 [+0.376, +0.580]. 기록: 가린 teacher 정확도 maskedkd 49.6·48.0·52.4 대 rollout 56.9·59.7·56.3. 종합: 두 데이터 같은 방향 (L1421).

#### H-A133 — 같은 이미지별 연결이 학습 view(crop+flip)에서도 보이는가 (CUB)  [긍정]
- 위치·시점: PROPOSALS.md L1423–L1430 (H-A134와 공동 등록), 라운드 409, analysis id 날짜 1104
- 데이터셋·설정: CUB, `analysis/cub_signal_student_nt_link_aug.py`, H-A131과 같은 6 run; 고정 RandomResizedCrop+flip view 2개(default_rng 20261121, H-A77과 같은 draw) (L1423–L1424).
- 주장(가설): clean view에서 본 ρ ≈ 0.2가 학습 view에서도 보이는가, 더 강한가.
- 사전 등록 판정 규칙: P1(주) = Spearman(dS_aug, dG_aug), P2 = 평균 dG_aug, 기록 ρ_aug − ρ_clean (L1424); 각 세 갈래 문구 (L1427). 예측 P1 하한>0(중간), P2 하한>0(중간~높음), ρ 차이 CI∋0(낮음) (L1426).
- 계획한 run·분석: bootstrap 2000, default_rng(20261143) (L1424).
- 결과 (analysis_cub_signal_student_nt_link_aug_1104_205213_9fce, L1428): P1 참 +0.17 [+0.09, +0.25]; P2 참 +0.283 [+0.205, +0.363] nats; ρ_aug − ρ_clean −0.04 [−0.14, +0.06] (불확실). 예측 모두 맞음 (L1430).

#### H-A134 — 같은 질문 (Aircraft)  [긍정]
- 위치·시점: PROPOSALS.md L1423–L1430, 라운드 409, analysis id 날짜 1104
- 데이터셋·설정: Aircraft, `analysis/aircraft_signal_student_nt_link_aug.py`, default_rng(20261144).
- 주장·판정 규칙·예측: H-A133과 같음.
- 결과 (analysis_aircraft_signal_student_nt_link_aug_1104_205219_2cf0, L1429): P1 참 +0.26 [+0.18, +0.33]; P2 참 +0.427 [+0.339, +0.519]; ρ_aug − ρ_clean +0.02 [−0.08, +0.11] (불확실). 종합: 약한 ρ는 clean view 탓이 아님, 남은 한계 final student (L1430).

#### H-A135 — 학습 중간 student(e25·e50)가 고른 신호에서도 같은 연결이 있는가 (CUB)  [긍정]
- 위치·시점: PROPOSALS.md L1431–L1438 (H-A136과 공동 등록), 라운드 410, analysis id 날짜 1104
- 데이터셋·설정: CUB, `analysis/cub_signal_student_nt_link_snap.py`, maskedkd@29·rollout@29 seed 1·2·3, 스냅샷 e25·e50 (L1431). clean val view.
- 주장(가설): KD 신호는 그 step의 student가 골랐으므로, 중간 스냅샷 student의 선택에서도 연결이 있는가.
- 사전 등록 판정 규칙: P1(주) = Spearman(dS, dG_mid), dG_mid = (dG_25 + dG_50)/2; P2 = 평균 dG_25·dG_50 (둘 다 하한>0 → "신호 손실은 학습 중반에 이미 있다"); 기록 ρ_mid − ρ_final (L1432, L1435). 예측 P1 하한>0(중간), P2 둘 다 하한>0(중간~높음), ρ 차이 CI∋0(낮음) (L1434).
- 계획한 run·분석: bootstrap 2000, default_rng(20261145) (L1432). 한계: 스냅샷 간격 25 epoch (L1433).
- 결과 (analysis_cub_signal_student_nt_link_snap_1104_210244_7fef, L1436): P1 참 +0.22 [+0.14, +0.31]; P2 참 dG_25 +0.405, dG_50 +0.327 (둘 다 하한>0); ρ_mid − ρ_final +0.01 [−0.03, +0.06]. 기록: 가린 teacher 정확도 seed 평균 maskedkd 62.4 → 62.3 → 57.3, rollout 70.5 → 69.6 → 70.9. 예측 모두 맞음 (L1438).

#### H-A136 — 같은 질문 (Aircraft)  [긍정]
- 위치·시점: PROPOSALS.md L1431–L1438, 라운드 410, analysis id 날짜 1104
- 데이터셋·설정: Aircraft, `analysis/aircraft_signal_student_nt_link_snap.py`, default_rng(20261146).
- 주장·판정 규칙·예측: H-A135와 같음.
- 결과 (analysis_aircraft_signal_student_nt_link_snap_1104_210249_790b, L1437): P1 참 +0.25 [+0.17, +0.32]; P2 참 dG_25 +0.378, dG_50 +0.376; ρ_mid − ρ_final +0.01 [−0.04, +0.05]. 종합: 연결은 final 선택만의 산물이 아님, 신호 차이 대부분(0.33~0.41)이 e25에 이미 있음 (L1438).

#### H-A137 — maskedkd 신호의 학습 후반 악화는 CLS attention 집중 때문인가 (CUB)  [긍정]
- 위치·시점: PROPOSALS.md L1439–L1446 (H-A138과 공동 등록), 라운드 411, analysis id 날짜 1104
- 데이터셋·설정: CUB, `analysis/cub_mask_attn_concentration_snap.py`, H-A135와 같은 6 run, 스냅샷 e25·e50·final (L1439).
- 주장(가설): attention이 몇 patch로 몰리면 top-29의 나머지가 저-attention 채움 patch가 되어 신호가 나빠진다 (L1439).
- 사전 등록 판정 규칙: conc = 1 − H(p)/log 196. P1(주) = maskedkd Spearman(dconc, dG), P2 = maskedkd 평균 dconc (e25→final), 세 갈래 문구 (L1440, L1443). 예측 P2 하한>0(중간), P1 하한>0(낮음) (L1442). 한계: 상관이라 기전 증명 아님 (L1441).
- 계획한 run·분석: bootstrap 2000, default_rng(20261147) (L1440).
- 결과 (analysis_cub_mask_attn_concentration_snap_1104_211320_77d5, L1444): P2 참 — 평균 dconc +0.008 [+0.006, +0.010]; P1 참 — ρ +0.12 [+0.04, +0.20]. 기록: conc 0.154 → 0.166 → 0.162 (e50 최고); 평균 dG maskedkd +0.129, rollout −0.007; Jaccard(e25, final) maskedkd 0.59·0.57·0.59 대 rollout 0.79·0.79·0.80. 종합: CUB에서도 집중도와 신호 악화 시점이 맞지 않음 (L1446).

#### H-A138 — 같은 질문 (Aircraft)  [부정]
- 위치·시점: PROPOSALS.md L1439–L1446, 라운드 411, analysis id 날짜 1104
- 데이터셋·설정: Aircraft, `analysis/aircraft_mask_attn_concentration_snap.py`, default_rng(20261148).
- 주장·판정 규칙·예측: H-A137과 같음.
- 결과 (analysis_aircraft_mask_attn_concentration_snap_1104_211324_aabb, L1445): P2 거짓(반대) — 평균 dconc −0.0095 [−0.0111, −0.0079] → "학습 후반에 더 퍼진다" (seed t [−0.062, +0.043]); P1 CI ∋ 0 — −0.05 [−0.13, +0.02] → "집중 기전의 근거 없음". 종합: 두 데이터 다른 갈래; 예측은 Aircraft에서 틀림. 두 데이터 공통: maskedkd 가린 teacher KL이 e25 → final에서 커지고, maskedkd 선택 집합이 rollout보다 많이 바뀜(Jaccard 0.52~0.59 대 0.78~0.80) (L1446).

#### H-A139 — 선택 집합이 더 많이 바뀐 이미지에서 신호가 더 나빠지는가 (CUB)  [긍정]
- 위치·시점: PROPOSALS.md L1448–L1455 (H-A140과 공동 등록), 라운드 412, analysis id 날짜 1104
- 데이터셋·설정: CUB, `analysis/cub_mask_keep_churn_snap.py`, H-A137과 같은 6 run (L1448).
- 주장(가설): churn = 1 − Jaccard(keep_e25, keep_final)이 큰 이미지에서 dG가 크다.
- 사전 등록 판정 규칙: P1(주) = maskedkd Spearman(churn, dG); P2 = rank(G_e25)·rank(dconc)를 통제한 부분 Spearman; 세 갈래 문구 (L1449, L1452). 예측 P1 하한>0(중간), P2 하한>0(낮음) (L1451).
- 계획한 run·분석: bootstrap 2000, default_rng(20261149) (L1449).
- 결과 (analysis_cub_mask_keep_churn_snap_1104_212422_cdaf, L1453): P1 참 +0.12 [+0.04, +0.20]; P2 참 +0.11 [+0.03, +0.19]. 기록: 평균 churn maskedkd 0.41, rollout 0.20; rollout ρ −0.01 [−0.10, +0.07]; churn 삼분위별 평균 dG 0.022·0.102·0.264. 예측 맞음 (L1455).

#### H-A140 — 같은 질문 (Aircraft)  [긍정]
- 위치·시점: PROPOSALS.md L1448–L1455, 라운드 412, analysis id 날짜 1104
- 데이터셋·설정: Aircraft, `analysis/aircraft_mask_keep_churn_snap.py`, default_rng(20261150).
- 주장·판정 규칙·예측: H-A139와 같음.
- 결과 (analysis_aircraft_mask_keep_churn_snap_1104_212427_8640, L1454): P1 참 +0.10 [+0.02, +0.17]; P2 참 +0.13 [+0.05, +0.20]. 기록: 평균 churn maskedkd 0.47, rollout 0.21; seed별 ρ +0.12·+0.19·−0.11. 종합: 두 데이터 같은 방향, 상관 약함(ρ ≈ 0.1), 시점은 완전히 맞지 않음 (L1455).

#### H-A141 — maskedkd가 e25→final에서 버린 patch는 teacher가 높게 보는 patch인가 (CUB)  [긍정]
- 위치·시점: PROPOSALS.md L1457–L1464 (H-A142와 공동 등록), 라운드 413, analysis id 날짜 1104
- 데이터셋·설정: CUB, `analysis/cub_mask_churn_teacher_rank_snap.py`, H-A139와 같은 6 run; teacher 지도 = teacher 자신의 attention rollout CLS 행(harness/teacher_cache.py와 같은 식) (L1457–L1458).
- 주장(가설): maskedkd는 학습 후반에 teacher 순위가 높은 patch를 버리고 낮은 patch를 넣는다.
- 사전 등록 판정 규칙: d = 평균 r(dropped) − 평균 r(entered). P1(주) = maskedkd 이미지 평균 d, P2 = Spearman(d, dG), 세 갈래 문구 (L1458, L1461). 예측 P1 하한>0(중간), P2 하한>0(낮음) (L1460).
- 계획한 run·분석: bootstrap 2000, default_rng(20261151) (L1458).
- 결과 (analysis_cub_mask_churn_teacher_rank_snap_1104_213521_fe7b, L1462): P1 참 +0.040 [+0.027, +0.052]; P2 참 ρ +0.28 [+0.20, +0.35]. 기록: rollout d −0.027, ρ −0.06 [−0.15, +0.02]; maskedkd 남긴 집합의 teacher top-29 겹침 0.37·0.38·0.36. 예측 맞음 (L1464).

#### H-A142 — 같은 질문 (Aircraft)  [긍정]
- 위치·시점: PROPOSALS.md L1457–L1464, 라운드 413, analysis id 날짜 1104
- 데이터셋·설정: Aircraft, `analysis/aircraft_mask_churn_teacher_rank_snap.py`, default_rng(20261152).
- 주장·판정 규칙·예측: H-A141과 같음.
- 결과 (analysis_aircraft_mask_churn_teacher_rank_snap_1104_213525_29b4, L1463): P1 참 +0.099 [+0.084, +0.113]; P2 참 +0.26 [+0.19, +0.32]. 기록: seed별 d +0.137·+0.218·−0.059 (seed 3 반대). 종합: ρ ≈ 0.27로 churn 연결(≈ 0.1)보다 큼 → 신호 악화와 연결되는 것은 바뀐 양보다 teacher 지도에서 멀어지는 방향; seed 수준에서는 확인 안 됨 (L1464).

#### H-A143 — teacher 지도에서 멀어지는 움직임과 신호 악화의 연결이 학습 view에서도 보이는가 (CUB)  [긍정]
- 위치·시점: PROPOSALS.md L1466–L1473 (H-A144와 공동 등록), 라운드 414, analysis id 날짜 1104
- 데이터셋·설정: CUB, `analysis/cub_mask_churn_teacher_rank_aug.py`, H-A141과 같은 6 run, 스냅샷 e25·final, 고정 crop+flip view 2개(default_rng 20261121) (L1466–L1467).
- 주장(가설): H-A141의 clean 결과가 학습 view에서도 유지되는가.
- 사전 등록 판정 규칙: P1(주) = maskedkd 이미지 평균 d, P2 = Spearman(d, dG), 세 갈래 문구 (L1467, L1470). 예측 P1·P2 하한>0(중간), clean보다 작을 수 있음 (L1469).
- 계획한 run·분석: bootstrap 2000, default_rng(20261153) (L1467).
- 결과 (analysis_cub_mask_churn_teacher_rank_aug_1104_214633_4c99, L1471): P1 참 +0.011 [+0.001, +0.022] (clean +0.040보다 작고 하한이 0에 가까움); P2 참 +0.30 [+0.22, +0.37]. 기록: 가린 teacher 정확도 50.7 → 48.6 (rollout 55.6 → 56.7). 예측 맞음 (L1473).

#### H-A144 — 같은 질문 (Aircraft)  [긍정]
- 위치·시점: PROPOSALS.md L1466–L1473, 라운드 414, analysis id 날짜 1104
- 데이터셋·설정: Aircraft, `analysis/aircraft_mask_churn_teacher_rank_aug.py`, default_rng(20261154).
- 주장·판정 규칙·예측: H-A143과 같음.
- 결과 (analysis_aircraft_mask_churn_teacher_rank_aug_1104_214637_ac22, L1472): P1 참 +0.086 [+0.074, +0.098]; P2 참 +0.30 [+0.23, +0.36]. 기록: seed별 d +0.139·+0.151·−0.032 (seed 3 반대). 종합: 학습 view ρ ≈ 0.30으로 clean(≈ 0.27)과 비슷; seed 수준 확인은 여전히 없음 (L1473).

#### H-A145 — student 손실–신호 손실 연결이 teacher_topk(student 없이 고른 집합) 대비로도 보이는가 (cub_lt)  [중립]
(혼재: 주 P1은 지지, P2는 예측과 반대 방향 — maskedkd 가린 teacher가 teacher_topk보다 덜 잃음)
- 위치·시점: PROPOSALS.md L1474–L1482 (H-A146과 공동 등록), 라운드 415, analysis id 날짜 1104
- 데이터셋·설정: cub_lt (CUB에는 teacher_topk final run이 없어 같은 CUB val·teacher인 cub_lt 사용), `analysis/cub_lt_signal_student_nt_link_ttopk.py`; maskedkd@29·rollout@29·teacher_topk@29 seed 1·2·3 (9 run, 스크립트 RUNS) (L1474).
- 주장(가설): "teacher 지도 쪽 집합이 신호를 지키고, 그만큼 student도 지킨다"가 maskedkd − teacher_topk 짝에서도 맞는가 (L1474).
- 사전 등록 판정 규칙: dS·dG = seed 평균 (maskedkd − teacher_topk). P1(주) = Spearman(dS, dG), P2 = 평균 dG, 세 갈래 문구 (L1475, L1479). 미리 아는 것: H-A131·132 값, 게이트 2(H-A39) P2 tail 정확도 (L1477). 예측 P1 하한>0(낮음~중간), P2 하한>0(중간), rollout − teacher_topk dG > 0(낮음) (L1478).
- 계획한 run·분석: bootstrap 2000, default_rng(20261153) (L1475). 한계: teacher_topk의 G는 seed마다 같음 (L1476).
- 결과 (analysis_cub_lt_signal_student_nt_link_ttopk_1104_215908_9f20, L1480): P1 참 — ρ +0.14 [+0.06, +0.22]; P2 상한 < 0 — 평균 dG −0.195 [−0.316, −0.078] → "maskedkd 규칙으로 가린 teacher가 teacher_topk보다 비정답 모양을 덜 잃는다". 기록: 평균 dS +0.009 [−0.018, +0.036]; rollout − teacher_topk dG −0.62 [−0.72, −0.52]; 가린 teacher 정확도 teacher_topk 56.67, maskedkd 57.3·60.7·63.0, rollout 70.7·69.8·71.3. 예측: P1 맞음, P2 cub_lt에서 틀림, rollout − teacher_topk dG > 0 틀림 (L1482).

#### H-A146 — 같은 질문 (Aircraft)  [긍정]
- 위치·시점: PROPOSALS.md L1474–L1482, 라운드 415, analysis id 날짜 1104
- 데이터셋·설정: Aircraft, `analysis/aircraft_signal_student_nt_link_ttopk.py`, 9 run, default_rng(20261154) (L1474–L1475).
- 주장·판정 규칙·예측: H-A145와 같음.
- 결과 (analysis_aircraft_signal_student_nt_link_ttopk_1104_215913_f206, L1481): P1 참 +0.20 [+0.13, +0.27]; P2 참 +0.196 [+0.089, +0.307] (seed t [−0.036, +0.428]). 기록: rollout − teacher_topk dG −0.28 [−0.37, −0.19] (예측과 반대). 종합: P1은 두 데이터 같은 방향, P2는 갈림; 두 데이터 모두 teacher 자기 rollout 상위 29개의 가린 teacher 충실도가 student rollout 상위 29개보다 낮음 (L1482).

#### H-A147 — teacher 자기 rollout 상위 29개(T29)가 student rollout 상위 29개(R29)보다 충실도가 낮은 것은 공간적으로 더 뭉쳐서인가 (cub_lt)  [부정]
- 위치·시점: PROPOSALS.md L1484–L1492 (H-A148과 공동 등록), 라운드 416, analysis id 날짜 1104
- 데이터셋·설정: cub_lt, `analysis/cub_lt_ttopk_set_shape.py`; rollout@29 final seed 1·2·3 (3 run, H-A145의 rollout run) (L1484). clean val.
- 주장(가설): 뭉침 기전 — teacher 상위 29개가 한 덩어리로 뭉쳐 물체·맥락을 덜 본다 (L1484).
- 사전 등록 판정 규칙: spread = 고른 patch 쌍의 14×14 격자 평균 거리. P1(주) = 평균 dSpread (R29 − T29), P2 = Spearman(dSpread, dG), 세 갈래 문구 (L1485, L1489). 평균 dG는 이미 알아 판정에 안 씀 (L1487). 예측 P1 하한>0(중간), P2 하한>0(낮음) (L1488).
- 계획한 run·분석: bootstrap 2000, default_rng(20261155) (L1485). 한계: 상관, 선택기 만들지 않음 (L1486).
- 결과 (analysis_cub_lt_ttopk_set_shape_1104_221107_7f75, L1490): P1 상한 < 0 — dSpread −1.70 [−1.79, −1.61] → "teacher 상위 29개가 더 흩어져 있다"; P2 상한 < 0 — ρ −0.14 [−0.22, −0.06] → "뭉침 기전과 반대". 기록: spread T 6.19, R 4.45~4.53; 자기 top-29 질량 T 0.232, R 0.271; Spearman(1 − J, dG) +0.31. 예측 P1·P2 모두 틀림 (L1492).

#### H-A148 — 같은 질문 (Aircraft)  [부정]
- 위치·시점: PROPOSALS.md L1484–L1492, 라운드 416, analysis id 날짜 1104
- 데이터셋·설정: Aircraft, `analysis/aircraft_ttopk_set_shape.py`, default_rng(20261156).
- 주장·판정 규칙·예측: H-A147과 같음.
- 결과 (analysis_aircraft_ttopk_set_shape_1104_221111_a111, L1491): P1 상한 < 0 — dSpread −0.81 [−0.88, −0.76]; P2 상한 < 0 — ρ −0.09 [−0.17, −0.02]. 기록: top-29 질량 T 0.255, R 0.347; Spearman(1 − J, dG) +0.14. 종합: 두 데이터 같은 방향(뭉침 기전 반대); teacher 지도가 평평해 상위 29개가 흩어지고, 흩어진 이미지일수록 신호를 더 잃음 (L1492).

#### H-A149 — teacher 집합에만 있는 patch는 teacher 고노름 sink인가 / 집합 차이는 spread 통제 뒤에도 dG를 설명하는가 (cub_lt)  [중립]
(혼재: 주 P1(sink 기전)은 불확실, P2(spread 통제 뒤 연결)는 지지)
- 위치·시점: PROPOSALS.md L1494–L1502 (H-A150과 공동 등록), 라운드 417, analysis id 날짜 1104
- 데이터셋·설정: cub_lt, `analysis/cub_lt_ttopk_sink_diff.py`, run은 H-A147과 같음 (L1494). teacher sink = 블록 depth−2 출력 patch 노름 > median + 3×MAD (H-C10 규칙, 결과 전 고정) (L1495).
- 주장(가설): teacher rollout이 teacher 고노름 sink patch(Darcet et al. 2024)를 상위로 끌어와 신호를 잃는다 (L1494).
- 사전 등록 판정 규칙: P1(주) = 평균 dSink (sink_frac(D_T) − sink_frac(D_R)), P2 = 부분 Spearman(1 − J, dG | dSpread), 세 갈래 문구 (L1495, L1499). 예측 P1 하한>0(낮음), P2 하한>0(중간) (L1498).
- 계획한 run·분석: bootstrap 2000, default_rng(20261157) (L1495).
- 결과 (analysis_cub_lt_ttopk_sink_diff_1104_222123_3ad5, L1500): P1 CI ∋ 0 — dSink −0.015 [−0.032, +0.003] → "sink 비율 차이는 불확실하다"; P2 하한 > 0 — 부분 Spearman +0.28 [+0.20, +0.35]. 기록: 이미지당 teacher sink 22.2개, teacher 마지막 블록 CLS attention 중 sink 몫 0.50; sink 비율 T29 0.216, R29 0.219. 예측 P1 틀림, P2 맞음 (L1502).

#### H-A150 — 같은 질문 (Aircraft)  [중립]
(혼재: P1은 sink 기전과 반대 방향, P2는 지지)
- 위치·시점: PROPOSALS.md L1494–L1502, 라운드 417, analysis id 날짜 1104
- 데이터셋·설정: Aircraft, `analysis/aircraft_ttopk_sink_diff.py`, default_rng(20261158).
- 주장·판정 규칙·예측: H-A149와 같음.
- 결과 (analysis_aircraft_ttopk_sink_diff_1104_222128_cdca, L1501): P1 상한 < 0 — dSink −0.040 [−0.055, −0.024] → "더 적다(sink 기전과 반대)"; P2 하한 > 0 — +0.11 [+0.03, +0.18]. 기록: 이미지당 sink 20.0개, sink 몫 0.48. 종합: 어느 데이터에서도 sink 기전 지지 안 됨; P2는 두 데이터 같은 방향 (L1502).

#### H-A151 — teacher 집합에만 있는 patch는 하나씩 넣어도 신호를 덜 되돌리는가(add-one) (cub_lt)  [긍정]
- 위치·시점: PROPOSALS.md L1504–L1512 (H-A152와 공동 등록), 라운드 418, analysis id 날짜 1104
- 데이터셋·설정: cub_lt, `analysis/cub_lt_ttopk_addone.py`, run은 H-A147~150과 같음 (L1504).
- 주장(가설): 집합 손실이 patch 하나하나에 있는가, 집합 상호작용에만 있는가 (L1504).
- 사전 등록 판정 규칙: I = T29 ∩ R29, G(I + p). P1(주) = 평균 dM (D_T patch 추가 G − D_R patch 추가 G), P2 = Spearman(dM, dG), 세 갈래 문구 (L1505, L1509). 예측 P1 하한>0(중간), P2 하한>0(낮음; ρ 0.1~0.3) (L1508).
- 계획한 run·분석: bootstrap 2000, default_rng(20261159) (L1505).
- 결과 (analysis_cub_lt_ttopk_addone_1104_223206_71fc, L1510): P1 하한 > 0 — dM +0.048 [+0.028, +0.069] → "손실이 patch 수준에 있다"; P2 하한 > 0 — ρ +0.55 [+0.48, +0.62]. 기록: |I| 17.0, |D| 12.0; 차이 집합 안 rollout 점수 vs G Spearman +0.00·−0.02. 예측 맞음(P2는 예측보다 훨씬 강함) (L1512).

#### H-A152 — 같은 질문 (Aircraft)  [긍정]
- 위치·시점: PROPOSALS.md L1504–L1512, 라운드 418, analysis id 날짜 1104
- 데이터셋·설정: Aircraft, `analysis/aircraft_ttopk_addone.py`, default_rng(20261160).
- 주장·판정 규칙·예측: H-A151과 같음.
- 결과 (analysis_aircraft_ttopk_addone_1104_223210_648f, L1511): P1 하한 > 0 +0.042 [+0.023, +0.060]; P2 하한 > 0 +0.65 [+0.59, +0.70]. 기록: |I| 20.0, |D| 9.0. 종합: 두 데이터 같은 방향; |D| × dM(0.58·0.37)이 dG(0.62·0.28)와 비슷해 집합 손실은 대부분 patch 몫의 합으로 보임(판정 아님); 차이 집합 안 rollout 순위는 patch 가치와 무관 (L1512).

#### H-A153 — 차이 patch 하나의 가치는 teacher 특징 새로움·교집합 인접으로 설명되는가 (cub_lt)  [중립]
(혼재: P1은 예측 방향으로 지지되나 크기 매우 작음, P2는 예측과 반대 부호; |ρ| < 0.06)
- 위치·시점: PROPOSALS.md L1513–L1521 (H-A154와 공동 등록), 라운드 419, analysis id 날짜 1104
- 데이터셋·설정: cub_lt, `analysis/cub_lt_ttopk_addone_why.py`, run은 H-A147~152와 같음 (L1513).
- 주장(가설): nov_T(p) = 1 − max cos(teacher 마지막 블록 특징 h_p, 교집합 h_q), adj(p) = 4-이웃 중 교집합 개수가 G(I + p)를 설명하는가 (L1514).
- 사전 등록 판정 규칙: P1(주) = 평균 이미지 안 Spearman(nov_T, G), P2 = Spearman(adj, G), 세 갈래 문구 (L1514, L1518). 예측 P1 상한<0(낮음), P2 하한>0(낮음) (L1517).
- 계획한 run·분석: bootstrap 2000, default_rng(20261161) (L1514).
- 결과 (analysis_cub_lt_ttopk_addone_why_1104_224331_4fdc, L1519, 이미지 597장): P1 상한 < 0 — −0.029 [−0.051, −0.008] → "가치는 중복이 아닌 새로움"; P2 상한 < 0 — −0.032 [−0.052, −0.012] → "교집합에 붙은 patch일수록 더 되돌린다". 기록: adj D_T 0.34, D_R 0.95. 예측: P1 맞음(cub_lt), P2 틀림(부호 반대) (L1521).

#### H-A154 — 같은 질문 (Aircraft)  [중립]
(혼재: P1 불확실, P2는 예측과 반대 부호)
- 위치·시점: PROPOSALS.md L1513–L1521, 라운드 419, analysis id 날짜 1104
- 데이터셋·설정: Aircraft, `analysis/aircraft_ttopk_addone_why.py`, default_rng(20261162).
- 주장·판정 규칙·예측: H-A153과 같음.
- 결과 (analysis_aircraft_ttopk_addone_why_1104_224335_8339, L1520, 이미지 687장): P1 CI ∋ 0 — −0.021 [−0.043, +0.001]; P2 상한 < 0 — −0.045 [−0.065, −0.025]. 종합: P1 갈래 다름, P2 두 데이터 같은 방향; |ρ| < 0.06으로 patch 단위 성질은 add-one 가치를 거의 설명 못함 (L1521).

#### H-A155 — T29/R29 신호 손실 차이 dG가 큰 이미지는 teacher 확신이 낮은/teacher 지도가 평평한 이미지인가 (cub_lt)  [중립]
(혼재: P1(teacher 확신) 불확실, P2(지도 평평함) 지지)
- 위치·시점: PROPOSALS.md L1522–L1530 (H-A156과 공동 등록), 라운드 420, analysis id 날짜 1104
- 데이터셋·설정: cub_lt, `analysis/cub_lt_ttopk_image_why.py`; run cub_lt_final_rollout_k29_s1_1103_234609_8382, cub_lt_final_rollout_k29_s2_1103_234647_9b4c, cub_lt_final_rollout_k29_s3_1103_234704_0edf (L1522).
- 주장(가설): 이미지 단위로 conf_T(full teacher 최대 softmax), mass_T(teacher rollout 자기 top-29 질량)가 dG와 연결되는가 (L1522–L1523).
- 사전 등록 판정 규칙: P1(주) = Spearman(conf_T, dG), P2 = Spearman(mass_T, dG), 세 갈래 문구 (L1523, L1527). 예측 P1 상한<0(낮음), P2 상한<0(중간) (L1526).
- 계획한 run·분석: bootstrap 2000, default_rng(20261163) (L1523).
- 결과 (analysis_cub_lt_ttopk_image_why_1104_225439_be14, L1528): P1 CI ∋ 0 — −0.016 [−0.100, +0.062]; P2 상한 < 0 — −0.175 [−0.257, −0.100] → "teacher 지도가 평평한 이미지에서 더 잃는다". 기록: 부분 Spearman mass | conf −0.178. 예측 P1 틀림, P2 맞음 (L1530).

#### H-A156 — 같은 질문 (Aircraft)  [중립]
(혼재: P1 불확실, P2 지지)
- 위치·시점: PROPOSALS.md L1522–L1530, 라운드 420, analysis id 날짜 1104
- 데이터셋·설정: Aircraft, `analysis/aircraft_ttopk_image_why.py`; run aircraft_final_rollout_k29_s1_1102_132227_c3d7, aircraft_final_rollout_k29_s2_1102_180325_20b6, aircraft_final_rollout_k29_s3_1102_180341_8606 (L1522). default_rng(20261164).
- 주장·판정 규칙·예측: H-A155와 같음.
- 결과 (analysis_aircraft_ttopk_image_why_1104_225443_04dc, L1529): P1 CI ∋ 0 — −0.043 [−0.116, +0.031]; P2 상한 < 0 — −0.083 [−0.160, −0.012]. 종합: P2만 두 데이터 같은 방향; 크기 |ρ| ≤ 0.18로 작음 (L1530).

#### H-A157 — run 수준: 가린 teacher 충실도가 run val 정확도 순위를 따르는가 (Aircraft, K=29, 7 arm·21 run)  [긍정]
- 위치·시점: PROPOSALS.md L1531–L1536, 라운드 421, analysis id 날짜 1104
- 데이터셋·설정: Aircraft final K=29 seed 1·2·3; arm = maskedkd, rollout, lateroll, trustmask_v1(마스크 = lateroll, KD 가중치 없음), trustfilt, teacher_topk, random (고정 id 21개, 스크립트 RUNS). 분석 `analysis/aircraft_runlevel_fidelity.py` (L1531). 근거로 H-A2 (analysis_aircraft_proxy_validation_1102_174801_94bc, seed 1 4 arm ρ −0.800) 인용 (L1531).
- 주장(가설): 각 run 자기 규칙·자기 student로 잰 KL(full teacher ‖ 가린 teacher)이 run 정확도 순위를 따른다.
- 사전 등록 판정 규칙: P1 = Spearman(KL_run, val_acc_last) 21 run, 한쪽 순열 p (10000, default_rng(20261165)); P2 = 7 arm 평균 (L1533). p_lower < 0.05 → "충실도가 정확도 순위를 따른다(분석, 인과 아님)" 등 (L1534). 예측: P1 음수지만 불확실, P2 음수, random이 연결을 약하게 할 것 (L1535).
- 계획한 run·분석: 위 21 run, 증강 없는 val (L1531–L1532).
- 결과 (analysis_aircraft_runlevel_fidelity_1104_230650_162b, L1536): P1 ρ −0.739, p_lower 0.0001; P2 ρ −0.893, p_lower 0.0066 → "따른다". random 뺀 판 ρ −0.624 (p 0.003). arm 평균 KL/acc: lateroll 0.816/66.29, trustmask_v1 0.822/67.05, rollout 1.017/66.43, trustfilt 1.065/65.57, teacher_topk 1.401/65.48, maskedkd 1.553/65.29, random 2.982/63.24. 예측 P1 틀림(분명했음), P2 맞음, random 예측 틀림. 주의: 상위 넷의 정확도 차는 1.5%p 안(seed 잡음 수준)이라 상위끼리의 순서 근거는 아님 (L1536).

#### H-A158 — run 수준: 같은 질문 (CUB, K=29, 6 arm·18 run)  [긍정]
- 위치·시점: PROPOSALS.md L1537–L1540, 라운드 422, analysis id 날짜 1104
- 데이터셋·설정: CUB final K=29 seed 1·2·3; arm = maskedkd, rollout, lateroll, trustmask_v1(마스크 = lateroll), trustfilt, random (teacher_topk final run 없음). `analysis/cub_runlevel_fidelity.py` (L1537).
- 주장(가설): H-A157의 CUB 짝.
- 사전 등록 판정 규칙: H-A157과 같음(P1 18 run, P2 6 arm, 순열 default_rng(20261166)) (L1538). 예측: P1 음수, P2 음수, random 뺀 판은 불확실 (L1539; run 정확도는 이미 공개 metrics에 있음을 밝힘).
- 결과 (analysis_cub_runlevel_fidelity_1104_231615_11b3, L1540): P1 ρ −0.734, p_lower 0.0006; P2 ρ −0.886, p_lower 0.0186 → "따른다". random 뺀 판 ρ −0.539 (p 0.022)도 음수(예측 "불확실"과 다름). arm 평균 KL/acc: trustmask_v1 0.601/81.28, lateroll 0.624/81.39, rollout 0.740/80.44, trustfilt 1.150/80.89, maskedkd 1.225/80.22, random 2.612/74.94. 주의: trustfilt는 순서를 어기는 arm; random 밖 arm 정확도 차는 1.2%p 안 (L1540).

#### H-A159 — teacher 영역 필터(trustfilt)가 더하는 가린 teacher KL은 온도 차이인가 모양 손실인가 (CUB·Aircraft)  [긍정]
- 위치·시점: PROPOSALS.md L1541–L1546, 라운드 423, analysis id 날짜 1104
- 데이터셋·설정: CUB·Aircraft final K=29, lateroll·trustfilt·rollout·maskedkd × seed 1·2·3 (데이터마다 12 run, run id는 H-A158·H-A157과 같음). 스크립트 analysis/cub_filter_temp.py, analysis/aircraft_filter_temp.py (L1541). trustfilt와 lateroll의 차이는 teacher 상위 ceil(1.5K)=44 영역 필터뿐 (L1541).
- 주장(가설): H-A158에서 trustfilt KL 1.150 > lateroll 0.624인데 정확도는 rollout보다 높은 순서 어김이 있었다; 필터의 추가 KL이 온도 하나로 설명되는가 (L1541).
- 사전 등록 판정 규칙: τ* = argmin_τ KL(full ‖ softmax(masked/τ)) (격자 0.5–4.0, 0.05 간격) (L1542). P1 = trustfilt − lateroll KL_cal, 같은 seed 짝 t 95% CI (df 2); 하한>0 → "온도 하나로 설명되지 않는다(모양 손실이 남는다)" 등 (L1543). 기록: 보정 뒤 trustfilt가 rollout 아래면 "H-A158 순서 어김은 온도 차이 때문" (L1544). 예측: P1 두 데이터 하한>0, 남는 몫 절반 이상, trustfilt가 더 평평(τ* < 1 쪽), CUB 순서 어김 남음 (L1545).
- 계획한 run·분석: 위 12 run × 2 데이터, clean val, 이미지 bootstrap 2000 (기록) (L1544).
- 결과 (analysis_cub_filter_temp_1104_232744_95d3, analysis_aircraft_filter_temp_1104_232748_7aff, L1546): P1 CUB +0.519 [+0.440, +0.598], Aircraft +0.237 [+0.198, +0.275] → "모양 손실이 남는다". 남는 몫 0.986·0.952. trustfilt − rollout KL_cal +0.404·+0.043 (하한>0) → "H-A158의 순서 어김은 온도 차이 때문"이 아님. 필터가 지운 lateroll top-29 비율 0.38(CUB)·0.23(Aircraft). 예측: τ* < 1만 틀림(τ* > 1), 나머지 맞음 (L1546).

#### H-A160 — 필터의 추가 KL은 정답 확률 손실(TCKD)인가 비정답 모양 손실(NCKD)인가 (CUB·Aircraft)  [긍정]
- 위치·시점: PROPOSALS.md L1547–L1554, 라운드 424, analysis id 날짜 1104
- 데이터셋·설정: H-A159와 같은 12 run × 2 데이터. 스크립트 analysis/cub_filter_dkd.py, analysis/aircraft_filter_dkd.py (L1547). 분해 KL = TCKD + (1 − p_t)·NCKD (Zhao et al. CVPR 2022) (L1548).
- 주장(가설): 필터 추가 손실이 정답 확률 쪽인지 비정답 모양 쪽인지 (L1547).
- 사전 등록 판정 규칙: P1 = trustfilt − lateroll TCKD, P2 = trustfilt − lateroll wNCKD, 같은 seed 짝 t CI, 세 갈래 문구 (L1549–L1550). 종합: TCKD 몫 ≥ 0.5 → "절반 이상이 정답 확률" (L1551). 예측: P1·P2 하한>0, TCKD 몫 ≥ 0.5, CUB Spearman(TCKD, acc) 음수 (L1553).
- 계획한 run·분석: 이미지 bootstrap 2000 (기록) (L1552).
- 결과 (analysis_cub_filter_dkd_1104_233853_052e, analysis_aircraft_filter_dkd_1104_233857_ee17, L1554): P1 CUB +0.411 [+0.353, +0.470], Aircraft +0.176 [+0.161, +0.191] → "필터가 정답 확률을 잃게 한다". P2 CUB +0.115 [+0.082, +0.148], Aircraft +0.073 [+0.048, +0.098] → "비정답 모양도 잃게 한다". TCKD 몫 0.781·0.708. 분해 잔차 모든 run 0. Δ가린 teacher 정확도 −11.7·−5.5%p. arm 평균 p_true CUB lateroll 0.64, trustfilt 0.53, rollout 0.63, maskedkd 0.49. 예측 모두 맞음. 해석(판정 아님): 이 범위의 정답 확률 차이가 student 정확도를 크게 정하지 않는 것으로 보임 (L1554).

#### H-A161 — 필터가 가린 teacher를 틀리게 만든 이미지에서 trustfilt student도 더 틀리는가 (CUB·Aircraft, 이미지 단위)  [중립]
(판정 불확실 — 예측도 CI ∋ 0이었음)
- 위치·시점: PROPOSALS.md L1555–L1561, 라운드 425, analysis id 날짜 1104
- 데이터셋·설정: CUB·Aircraft final K=29, lateroll·trustfilt × seed 1·2·3 (데이터마다 6 run, H-A160과 같은 id). 스크립트 analysis/cub_filter_image_link.py, analysis/aircraft_filter_image_link.py (L1555).
- 주장(가설): run 수준에서 약한 연결(가린 teacher 정확도 −11.7%p인데 run 정확도 차는 잡음 수준)이 이미지 단위에서도 약한가 (L1555).
- 사전 등록 판정 규칙: dT = 가린 teacher 오답률 차, dS = student 오답률 차; 무리 G+/G0/G− (dT 부호). P1 = C = mean dS[G+] − mean dS[G0] (%p), bootstrap 2000, default_rng(20261171 CUB, 20261172 Aircraft); 세 갈래 문구 (L1556–L1557). 예측: P1 두 데이터 CI ∋ 0(낮음), Pearson 양수 < 0.15 (L1559).
- 계획한 run·분석: clean val, final student (L1560).
- 결과 (analysis_cub_filter_image_link_1104_235031_948b, analysis_aircraft_filter_image_link_1104_235036_2084, L1561): P1 CUB C +1.44 [−2.04, +5.10]%p, Aircraft +3.18 [−0.40, +6.84]%p → "이미지 단위 연결은 불확실하다". Pearson(dT, dS) +0.059·+0.084. full teacher 오답률 G+ 0.094·0.159 < G0 0.171·0.244. 예측 맞음. 해석(판정 아님): 필터가 더 만든 오답은 full teacher가 맞히는 이미지에 몰리고, student는 대부분 버팀 (L1561).

#### H-A162 — 다른 짝(maskedkd − lateroll)에서도 이미지 단위 연결이 약한가 (CUB·Aircraft)  [중립]
(판정 불확실 — 예측대로 CI ∋ 0)
- 위치·시점: PROPOSALS.md L1562–L1568, 라운드 426 등록, analysis id 날짜 1105
- 데이터셋·설정: CUB·Aircraft final K=29, lateroll·maskedkd × seed 1·2·3 (데이터마다 6 run; CUB lateroll final_lateroll_k29_s1_1101_104303_ef38 등, maskedkd final_maskedkd_k29_s1_1101_104303_b676 등; Aircraft lateroll aircraft_final_lateroll_k29_s1_1103_065756_f0d9 등, maskedkd aircraft_final_maskedkd_k29_s1_1102_132227_6542 등). 스크립트 analysis/cub_mkd_image_link.py, analysis/aircraft_mkd_image_link.py (L1562).
- 주장(가설): H-A161의 약한 연결이 필터 특유인지, 같은 비용 다른 짝에서도 그런지 (L1562).
- 사전 등록 판정 규칙: H-A161과 같은 C, bootstrap default_rng(20261173 CUB, 20261174 Aircraft); 하한>0 → "이 짝에서는 이미지 단위 연결이 있다(H-A161의 약한 연결은 필터 특유일 수 있다)" 등 (L1564). 예측: P1 두 데이터 CI ∋ 0(낮음), 평균 dT > 0, Pearson 양수 < 0.15 (L1566).
- 결과 (analysis_cub_mkd_image_link_1105_000057_51c6, analysis_aircraft_mkd_image_link_1105_000102_96a3, L1568): P1 CUB C +1.80 [−1.03, +4.80]%p, Aircraft +1.95 [−0.96, +4.89]%p → "이 짝에서도 … 불확실하다". 평균 dT +14.11·+12.81%p, 평균 dS +1.17·+1.00%p. 가린 teacher 정확도 CUB lateroll 73.0·71.2·70.2 대 maskedkd 55.3·58.0·58.7. 예측 셋 모두 맞음. 해석(판정 아님): 약한 이미지 단위 연결은 필터 특유가 아님 (L1568).

#### H-A163 — cub_lt tail에서 MaskedKD 규칙이 가린 teacher를 틀리게 만든 이미지에서 maskedkd student도 더 틀리는가  [긍정]
- 위치·시점: PROPOSALS.md L1570–L1576, 라운드 427, analysis id 날짜 1105
- 데이터셋·설정: cub_lt final K=29, lateroll(cub_lt_final_lateroll_k29_s1_1104_084157_2b15, _s2_1104_084204_9f09, _s3_1104_084209_a3f8)·maskedkd(cub_lt_final_maskedkd_k29_s1_1103_234609_76d1, _s2_1103_234647_0c6c, _s3_1103_234704_b28b), 6 run. 스크립트 analysis/cub_lt_mkd_tail_image_link.py; 무리·P1은 tail(val group 1) 안에서 (L1570).
- 주장(가설): 이 짝의 정확도 차가 가장 큰 무대(H-A67 lateroll − maskedkd tail +5.78 [+1.52, +10.04])에서는 이미지 단위 연결이 보일 것 (L1570).
- 사전 등록 판정 규칙: tail C, bootstrap 2000, default_rng(20261175); 세 갈래 문구 (L1572). 예측: P1 CI ∋ 0(낮음), tail 평균 dT > 0·dS > 0, tail Pearson 양수 < 0.15 (L1574).
- 결과 (analysis_cub_lt_mkd_tail_image_link_1105_001406_46a5, L1576; val 600 = tail 300 + head 300): P1 tail C +11.38 [+5.43, +18.04]%p → "이미지 단위 연결이 tail에서는 있다". tail seed별 C +10.89, +7.87, +13.00 → t +10.59 [+4.17, +17.00]. head C +0.53 [−3.67, +4.50] (불확실), 전체 C +5.04 [+1.24, +8.71]. tail Pearson +0.191. G+ tail full teacher 오답률 0.040. 예측: P1 CI ∋ 0 틀림, dT·dS > 0 맞음, Pearson < 0.15 틀림. 해석(판정 아님): tail에서는 KL 크기보다 정답 여부가 더 잘 가름(H-A101과 다른 답); 무대 하나·val 300장 (L1576).

#### H-A164 — 같은 tail 연결이 trustfilt 짝에서도 보이는가 (cub_lt)  [중립]
(판정 불확실 — H-A163 연결의 일반화 지지 안 됨)
- 위치·시점: PROPOSALS.md L1578–L1584, 라운드 428, analysis id 날짜 1105
- 데이터셋·설정: cub_lt final K=29, lateroll(H-A163과 같은 3개)·trustfilt(cub_lt_final_trustfilt_k29_s1_1103_234609_dbe3, _s2_1103_234647_43e9, _s3_1103_234704_8732). 스크립트 analysis/cub_lt_filter_tail_image_link.py (L1578).
- 주장(가설): tail 연결이 "적은 데이터로 배운 클래스는 가린 teacher의 틀린 신호를 버티지 못한다"는 일반 현상이면 다른 짝에서도 보여야 한다 (L1578).
- 사전 등록 판정 규칙: tail C, default_rng(20261177); 하한>0 → "tail 연결은 maskedkd 짝 특유가 아니다", CI ∋ 0 → "H-A163의 tail 연결이 다른 짝으로 옮겨진다고 말할 수 없다" (L1580). 예측: P1 하한>0(낮음), tail dT·dS > 0, head C CI ∋ 0 (L1582).
- 결과 (analysis_cub_lt_filter_tail_image_link_1105_002427_58e7, L1584): P1 tail C +0.04 [−5.63, +5.49]%p → "불확실하다". tail 평균 dT +14.33, dS +2.44%p. tail seed별 C t −1.40 [−13.36, +10.56]. 예측: P1 틀림, dT·dS > 0 맞음, head C CI ∋ 0 맞음. 해석(판정 아님): H-A163의 tail 연결은 maskedkd 짝 특유로 보임; "공통 원인"(student 자기 attention 마스크) 읽기를 제시했으나 시험 안 함 (L1584).

#### H-A165 — "공통 원인" 읽기의 시험: 학습 마스크를 고르지 않은 student(maskedkd_frozen)의 자기 attention 마스크에서도 tail 연결이 보이는가 (cub_lt)  [중립]
(주 판정 불확실; 기록에서 online − frozen 차이는 하한 > 0)
- 위치·시점: PROPOSALS.md L1586–L1592, 라운드 429, analysis id 날짜 1105
- 데이터셋·설정: cub_lt final K=29, lateroll·maskedkd_frozen(cub_lt_final_maskedkd_frozen_k29_s1_1104_074618_8245, _s2_1104_074622_647c, _s3_1104_074627_dd2d)·maskedkd × seed 1·2·3, 9 run. 스크립트 analysis/cub_lt_frozen_tail_image_link.py (L1586). step-0 student가 analysis API에 없어 frozen run의 final student에 MaskedKD 규칙을 적용하기로 [claude]가 결정 (L1586).
- 주장(가설): 되먹임 없는 자기 attention 마스크에서도 연결이 보이면 공통 원인 읽기와 맞는다 (L1586).
- 사전 등록 판정 규칙: P1 = tail C_frozen, default_rng(20261179); 세 갈래 문구 (L1588). 예측: P1 CI ∋ 0이고 평균 > 0(낮음), C_maskedkd − C_frozen 평균 > 0, tail dT_frozen > 0 (L1590). 한계: frozen의 실제 학습 마스크가 아님 (L1591).
- 결과 (analysis_cub_lt_frozen_tail_image_link_1105_003415_1fa2, L1592): P1 tail C_frozen +3.95 [−2.46, +10.31]%p → "공통 원인 읽기를 이 표본으로 지지한다고 말할 수 없다". 기록: C_maskedkd +11.38 [+5.46, +17.85] (H-A163 재현), C_maskedkd − C_frozen +7.44 [+0.28, +15.06]; frozen seed별 t +3.38 [+1.03, +5.73]. tail dT frozen +10.67·maskedkd +9.89. 예측 셋 모두 맞음. 해석(판정 아님): 큰 몫은 그 마스크의 틀린 신호로 학습한 데서 온다는 읽기와 맞음(시험 안 함) (L1592).

#### H-A166 — "학습 신호에서 온다" 읽기의 시험: online maskedkd의 tail 연결이 e25보다 final에서 큰가 (cub_lt)  [중립]
(주 판정 불확실; 기록에서 online·frozen 간격 변화는 하한 > 0)
- 위치·시점: PROPOSALS.md L1594–L1600, 라운드 430, analysis id 날짜 1105
- 데이터셋·설정: H-A165와 같은 9 run × 스냅샷 e25·final (student 18개). 스크립트 analysis/cub_lt_e25_tail_image_link.py (L1594).
- 주장(가설): 틀린 신호로 오래 학습할수록 연결이 커진다면 online C는 e25에서 final보다 작아야 한다 (L1594).
- 사전 등록 판정 규칙: P1 = tail C_maskedkd,final − C_maskedkd,e25, bootstrap 2000, default_rng(20261180); 세 갈래 문구 (L1596). 예측: P1 CI ∋ 0이고 평균 > 0(낮음), e25의 C_maskedkd − C_frozen 평균 > 0이지만 final보다 작음 (L1598). 한계: 스냅샷 두 개뿐 (L1599).
- 결과 (analysis_cub_lt_e25_tail_image_link_1105_004401_099d, L1600): P1 +7.65 [−0.51, +15.82]%p → "e25 → final 변화는 불확실하다". 기록: C_maskedkd e25 +3.73, final +11.38; C_frozen e25 +8.09, final +3.95; C_maskedkd − C_frozen e25 −4.36 [−9.11, +0.44], final +7.44; 간격 변화 +11.80 [+2.94, +20.88]. student tail 정확도 e25 lateroll 19.0·15.0·15.3 (final 40~52). 예측: P1 맞음, e25 간격 > 0 틀림(−4.36). 해석(판정 아님): e25 student는 tail을 거의 못 맞혀 C가 바닥 근처 값; 두 arm의 C 순서가 학습 중 뒤집힘; online C 증가 자체는 확인 안 됨 (L1600).

### 2.6 L1601–L1770: 세 게이트 분석 3(H-A167–A186)
- 범위: 라운드 431–450에 등록·판정된 분석 가설 20개(H-A167 ~ H-A186). 모두 "학습 없음" 분석이며 새 선택기·학습 job은 없다(각 블록의 "한계" 줄). analysis id의 날짜 표기는 모두 1105(PROPOSALS.md L1607~L1770).
- 줄기 1 (L1601–L1623): 이미지 단위 연결(가린 teacher 오답 ↔ student 오답) — cub_lt e50 스냅샷(H-A167), Waterbirds group 2(H-A168·169). 모두 CI ∋ 0으로 불확실.
- 줄기 2 (L1624–L1680): run 수준 충실도 KL과 정확도 순위(H-A170 Waterbirds, H-A171 cub_lt), 그리고 cub_lt에서 "trustfilt KL ≈ maskedkd인데 정확도 +2.3" 어긋남 추적(H-A172~176). 신호 쪽(중앙값·학습 시야·TCKD/wNCKD·스냅샷)으로는 설명되지 않았고, student 근접도(결과 쪽)에서만 차이가 났다(H-A176).
- 줄기 3 (L1681–L1725): student 근접도의 대조(H-A177 Aircraft, H-A178 Waterbirds group 2)와 Waterbirds 구제/해침(H-A179).
- 줄기 4 (L1706–L1770): Caltech-256 첫 분석들(H-A180~186) — seed 1 고정 student에서 lateroll·trustfilt 가린 teacher가 MaskedKD보다 soft label을 더 보존, K 곡선, DKD 분해, 스냅샷, sink 토큰. 주의: H-A179의 결과 줄은 L1724–L1725에 H-A181 뒤로 잘못 놓여 있다(L1724에 원문이 그렇게 밝힘).

---

#### H-A167 — cub_lt tail 이미지 단위 연결이 e50 → final에서 커지는가 (H-A166의 e50 판)  [중립]
(이유: 판정 CI ∋ 0, "불확실"로 줄기를 닫음)
- 위치·시점: PROPOSALS.md L1601–L1607, analysis id 1105, 라운드 431
- 데이터셋·설정: cub_lt final K=29, lateroll·maskedkd_frozen·maskedkd × seed 1·2·3, 9 run × 스냅샷 e50·final. 스크립트 analysis/cub_lt_e50_tail_image_link.py (H-A166 코드에서 epoch 25→50, bootstrap seed만 바꿈) (L1601)
- 주장(가설): e25 바닥 효과를 피해 e50에서 재면, online maskedkd의 tail 이미지 단위 연결 C가 e50보다 final에서 크다(학습 후반 누적 읽기). H-A166 결과를 본 뒤 epoch를 바꾼 시험이라 H-A166 판정은 고치지 않는 별도 기록이라고 밝힘 (L1601)
- 사전 등록 판정 규칙: P1 = tail C_maskedkd,final − C_maskedkd,e50, bootstrap 2000번, default_rng(20261181), 95% CI. 하한 > 0 → 연결이 커짐; 상한 < 0 → e50에서 더 컸음; ∋ 0 → 불확실, 줄기를 닫음 (L1603). 예측: P1 CI ∋ 0, 평균 > 0; e50 C_maskedkd − C_frozen은 e25(−4.36)와 final(+7.44) 사이 (L1605). e50 tail 정확도 30% 미만이면 바닥 주의 (L1604)
- 계획한 run·분석: H-A166과 같은 9 run, 학습 없음 (L1601)
- 결과: analysis_cub_lt_e50_tail_image_link_1105_005507_789c (첫 제출 _1105_005314_789c는 --dataset 누락 오류로 결과 없음). P1 +7.68 [−1.14, +16.79]%p → CI ∋ 0 → "e50 → final 변화도 불확실하다 … 이 줄기를 닫는다". tail C_maskedkd e50 +3.71 [−4.11, +11.50], final +11.38 [+5.52, +17.75](재현); C_maskedkd − C_frozen e50 −3.39, final +7.44, 간격 변화 +10.82 [+1.63, +20.24]. student tail 정확도 e50 모두 30% 이상 → 바닥 주의 없음. 예측 둘 다 맞음. 닫음 (L1607)

#### H-A168 — Waterbirds group 2에서 MaskedKD 규칙이 가린 teacher를 틀리게 만든 이미지에서 maskedkd student도 더 틀리는가  [중립]
(이유: P1 CI ∋ 0, 불확실)
- 위치·시점: PROPOSALS.md L1609–L1615, analysis id 1105, 라운드 432
- 데이터셋·설정: Waterbirds final K=29, lateroll·maskedkd × seed 1·2·3, 6 run (id L1609). 스크립트 analysis/wb_mkd_group_image_link.py (H-A163 코드 기반)
- 주장(가설): cub_lt tail에서 본 이미지 단위 연결(H-A163 C +11.38)이 Waterbirds 소수 그룹(group 2)에도 있다 (L1609)
- 사전 등록 판정 규칙: P1 = group 2에서 C = mean dS[G+] − mean dS[G0], bootstrap 2000번, default_rng(20261182). 하한 > 0 → 연결 있음; 상한 < 0 → 덜 틀림; ∋ 0 → 불확실. G+/G0가 비면 "측정 불가" (L1611). 예측: P1 하한 > 0 (확신 낮음), group 2 평균 dT>0·dS>0(약 +24), group 0·3 C는 ∋ 0 (L1613)
- 계획한 run·분석: 6 run, 학습 없음, group은 평가에만 씀 (L1609–L1610)
- 결과: analysis_wb_mkd_group_image_link_1105_010444_b6a5 (val 1199장, group 2 133장; student 정확도 metrics와 같음). P1 group 2 C +10.67 [−1.40, +23.65]%p → "group 2에서 이미지 단위 연결은 불확실하다". group 2 dS +25.31%p; 무리 n (G+, G0, G−) 62·65·6, mean dS +31.18·+20.51·+16.67. 전체 C +11.43 [+7.44, +15.72]; g3 +7.14 [+1.67, +13.93]. 예측: P1 틀림, dT·dS 양수 맞음, group 3 ∋ 0 틀림. 해석(판정 아님): 손실이 G0에도 커서 대비가 흐려짐. 닫음 (L1615)

#### H-A169 — Waterbirds group 2에서 teacher 영역 필터(trustfilt)가 가린 teacher를 틀리게 만든 이미지에서 trustfilt student도 더 틀리는가  [중립]
(이유: P1 CI ∋ 0, 불확실)
- 위치·시점: PROPOSALS.md L1617–L1623, analysis id 1105, 라운드 433
- 데이터셋·설정: Waterbirds final K=29, lateroll·trustfilt × seed 1·2·3, 6 run (id L1617). 스크립트 analysis/wb_filter_group_image_link.py
- 주장(가설): 필터가 group 2 가린 teacher를 바꾸는 것이 student 정답 변화와 이미지 단위로 맞물린다 (L1617)
- 사전 등록 판정 규칙: P1 = group 2 C, bootstrap 2000번, default_rng(20261183); 해석 규칙 H-A168과 같은 꼴 (L1619). 예측: P1 ∋ 0, group 2 평균 dT<0·dS<0, G− 대비 평균 < 0 (L1621)
- 계획한 run·분석: 6 run, 학습 없음 (L1617–L1618)
- 결과: analysis_wb_filter_group_image_link_1105_011405_8536. P1 group 2 C −0.46 [−11.47, +9.64]%p → "group 2에서 이 짝의 이미지 단위 연결은 불확실하다". group 2 dT −6.52·dS −8.77%p; G− 대비 −5.85 [−17.48, +6.62]; 전체 C +3.14 [+0.54, +5.90]. 가린 teacher group 2 정확도 lateroll 52.63·54.89·47.37 대 trustfilt 59.40·55.64·59.40. 예측 모두 맞음. 해석(판정 아님): student 이득이 무리마다 고르게 퍼짐. 닫음 (L1623)

#### H-A170 — Waterbirds run 수준: 가린 teacher 충실도 KL이 run WGA·정확도 순위를 따르는가  [중립]
(이유: WGA(P1) 불확실, 정확도(P2)는 따르지만 maskedkd를 빼면 사라짐 → 혼재)
- 위치·시점: PROPOSALS.md L1624–L1630, analysis id 1105, 라운드 434
- 데이터셋·설정: Waterbirds final K=29, 6 arm(maskedkd·rollout·lateroll·trustmask_v1·trustfilt·teacher_topk) × seed 1·2·3 = 18 run (id L1624). random은 seed 1뿐이라 뺌. 스크립트 analysis/wb_runlevel_fidelity.py
- 주장(가설): Aircraft(H-A157 ρ −0.739)·CUB(H-A158 −0.734)처럼 Waterbirds에서도 run 수준 KL이 순위를 따른다 (L1624)
- 사전 등록 판정 규칙: P1 Spearman(KL_run, val_wga_last), P2 Spearman(KL_run, val_acc_last), 한쪽 순열 p 10000, default_rng(20261170). p_lower<0.05 → 따른다; p_upper<0.05 → 거꾸로; 아니면 불확실. maskedkd 뺀 판이 다른 갈래면 "maskedkd 하나가 만든다" (L1626–L1627). 예측: P1·P2 음수, maskedkd 뺀 판은 둘 다 불확실 (L1628)
- 계획한 run·분석: 18 run, 학습 없음 (L1624–L1629)
- 결과: analysis_wb_runlevel_fidelity_1105_012428_a188. P1 ρ +0.135 (p_lower 0.678) → 불확실. P2 ρ −0.474 (p_lower 0.027) → 정확도 순위를 따름. maskedkd 뺀 판 KL–정확도 −0.382 (p_lower 0.073) → "정확도와의 연결은 maskedkd 하나가 만든다". group 2 KL–WGA −0.525 (p_lower 0.016, 기록). trustfilt 전체 KL 0.318 대 maskedkd 0.322, group 2 KL은 trustfilt 0.432로 가장 낮음. 예측: P1 틀림, P2 맞음, 뺀 판 불확실 맞음. 닫음 (L1630)

#### H-A171 — cub_lt run 수준: 가린 teacher 충실도 KL이 run 정확도·tail 정확도 순위를 따르는가  [긍정]
- 위치·시점: PROPOSALS.md L1632–L1638, analysis id 1105, 라운드 435
- 데이터셋·설정: cub_lt final K=29, H-A170과 같은 6 arm × seed 1·2·3 = 18 run (id L1632). 스크립트 analysis/cub_lt_runlevel_fidelity.py
- 주장(가설): 네 무대 중 빠진 cub_lt에서도 KL이 정확도(주)와 tail 정확도 순위를 따른다. H-A62·78과 비슷한 통계라 결과가 일부 예상된다고 밝힘 (L1632)
- 사전 등록 판정 규칙: P1 Spearman(KL, val_acc_last)(주), P2 Spearman(KL, tail 정확도), 순열 10000, default_rng(20261171). 해석 규칙 H-A170과 같은 꼴 (L1634–L1635). 예측: P1·P2 음수, maskedkd 뺀 판 둘 다 불확실 (L1636)
- 계획한 run·분석: 18 run, 학습 없음 (L1632–L1637)
- 결과: analysis_cub_lt_runlevel_fidelity_1105_013350_a195. P1 ρ −0.558 (p_lower 0.009) → 정확도 순위를 따름. P2 ρ −0.618 (p_lower 0.004) → tail 정확도 순위를 따름. maskedkd 뺀 판 −0.529 (0.024)·−0.575 (0.012) → "maskedkd 하나가 만든다"에 해당 안 함. arm 평균 KL/정확도: maskedkd 1.157/62.33, trustfilt 1.152/64.67, lateroll 0.610/65.28 등. 예측: P1·P2 맞음, 뺀 판 불확실은 틀림. 해석: trustfilt는 KL이 maskedkd와 같은데 정확도 +2.3 높음(어긋남). 닫음 (L1638)

#### H-A172 — cub_lt trustfilt 어긋남은 이미지별 KL 분포 모양(중앙값 대 꼬리) 차이인가  [중립]
(이유: P1(주) 불확실, P2는 지지 → 혼재; 어긋남은 설명되지 않음)
- 위치·시점: PROPOSALS.md L1639–L1646, analysis id 1105, 라운드 436
- 데이터셋·설정: H-A171과 같은 18 run·같은 마스크, clean val 600장. 스크립트 analysis/cub_lt_kl_shape.py
- 주장(가설): 전형적 이미지에서는 trustfilt가 full teacher에 더 가깝고, 소수 이미지의 큰 KL이 평균을 끌어올린다 (L1639)
- 사전 등록 판정 규칙: P1 trustfilt − maskedkd 중앙값 KL, seed 짝 t 95% CI (df 2): 상한<0 → 꼬리 때문; 하한>0 → 더 멂; ∋0 → 불확실 (L1641). P2 Spearman(중앙값 KL, val_acc_last), default_rng(20261185) (L1642). 예측: P1 음수, P2 음수·|ρ|>0.558, q90 양수 (L1644)
- 계획한 run·분석: 18 run, 학습 없음 (L1639–L1645)
- 결과: analysis_cub_lt_kl_shape_1105_014250_de8e (검산 통과). P1 −0.123 [−0.410, +0.164] → "중앙값 차이는 불확실하다; 모양으로 어긋남을 설명할 근거가 없다". P2 ρ −0.690 (p_lower 0.001) → 중앙값 충실도가 정확도 순위를 따름. q90 차 +0.097 [+0.090, +0.105]. 예측: P1 틀림, P2·q90 맞음. 닫음, trustfilt 어긋남은 열어 둠 (L1646)

#### H-A173 — cub_lt trustfilt 어긋남은 시야(clean val vs 학습 crop+flip) 탓인가  [중립]
(이유: P1(주) 불확실(상한 +0.001), P2는 지지 → 혼재)
- 위치·시점: PROPOSALS.md L1647–L1654, analysis id 1105, 라운드 437
- 데이터셋·설정: H-A171과 같은 18 run, val 600장 × 시야 2 (RandomResizedCrop+flip, default_rng 20261117). 스크립트 analysis/cub_lt_aug_kl.py
- 주장(가설): 학습 시야에서는 trustfilt 가린 teacher가 maskedkd보다 full teacher에 가깝다 (L1647)
- 사전 등록 판정 규칙: P1 trustfilt − maskedkd 시야 평균 KL, seed t CI: 상한<0 → 시야 탓; 하한>0 → 더 멂; ∋0 → 불확실 (L1649). P2 Spearman(시야 KL, 정확도), default_rng(20261186) (L1650). 예측: P1 음수, P2 음수·|ρ|>0.558, (aug − clean) 음수 (L1652)
- 계획한 run·분석: 18 run, 학습 없음 (L1647–L1653)
- 결과: analysis_cub_lt_aug_kl_1105_015210_1495 (검산 통과). P1 −0.187 [−0.375, +0.001] → "학습 시야에서도 차이는 불확실하다". P2 ρ −0.721 (p_lower 0.0005) → 따름. trustfilt − maskedkd aug − clean −0.183 [−0.271, −0.094]. 예측: P1 판정으로 틀림, P2·aug−clean 맞음. 닫음, 어긋남은 열어 둠 (L1654)

#### H-A174 — cub_lt trustfilt와 maskedkd의 같은 KL이 다른 성분(TCKD 대 wNCKD)으로 이루어졌는가  [중립]
(이유: P1·P2 모두 불확실, "성분 분해로도 설명할 근거가 없다")
- 위치·시점: PROPOSALS.md L1655–L1663, analysis id 1105, 라운드 438
- 데이터셋·설정: H-A171과 같은 18 run·같은 마스크, clean val 600장. 스크립트 analysis/cub_lt_filter_dkd.py (분해는 H-A160 그대로)
- 주장(가설): trustfilt는 정답 확률(TCKD)을 더 잃고 비정답 모양(wNCKD)은 덜 잃는다 (L1655)
- 사전 등록 판정 규칙: P1 ΔTCKD, P2 ΔwNCKD, seed t CI. P1 하한>0 이고 P2 상한<0일 때만 "다른 성분"; 그 밖은 "설명할 근거가 없다" (L1657–L1659). 예측: P1·P2 ∋ 0, Spearman(wNCKD, 정확도)가 TCKD보다 더 음수 (L1661)
- 계획한 run·분석: 18 run, bootstrap default_rng 20261187 (L1660)
- 결과: analysis_cub_lt_filter_dkd_1105_020133_58c9 (분해 잔차 0, 검산 통과). P1 TCKD −0.002 [−0.146, +0.142], P2 wNCKD −0.003 [−0.014, +0.008] → "성분 분해로도 trustfilt 어긋남을 설명할 근거가 없다". tail만: ΔTCKD +0.207 [+0.010, +0.404] (trustfilt가 더 멂). trustfilt − lateroll TCKD +0.429, wNCKD +0.113. 예측 모두 맞음(ρ 차이 0.015). 닫음, H-A171~174 줄기 닫음 (L1663)

#### H-A175 — cub_lt trustfilt 어긋남을 학습 중 스냅샷(e25·e50) 가린 teacher로 설명할 수 있는가  [중립]
(이유: P1·P2 모두 불확실, "설명할 근거가 없다")
- 위치·시점: PROPOSALS.md L1664–L1672, analysis id 1105, 라운드 439
- 데이터셋·설정: cub_lt K=29, trustfilt·maskedkd·lateroll × seed 1·2·3 = 9 run × e25·e50·final. 스크립트 analysis/cub_lt_filter_snapshot_kl.py
- 주장(가설): 학습 중 student에 자기 규칙을 쓰면 trustfilt 가린 teacher가 full teacher에 더 가까웠다 (L1664)
- 사전 등록 판정 규칙: P1 e25 trustfilt − maskedkd KL, P2 e50, seed t CI. 하나라도 상한<0이면 "학습 중 신호 차이가 후보 설명", 그 밖은 "설명할 근거가 없다" (L1666–L1668). 예측: P1 ∋ 0 평균 음수, P2 ∋ 0, 모든 스냅샷에서 lateroll KL 최저 (L1670)
- 계획한 run·분석: 9 run × 3 스냅샷, bootstrap default_rng 20261188 (L1669)
- 결과: analysis_cub_lt_filter_snapshot_kl_1105_021056_b5e3 (검산 통과). P1 e25 +0.060 [−0.066, +0.187], P2 e50 +0.107 [−0.004, +0.219] → "학습 중 스냅샷으로도 어긋남을 설명할 근거가 없다". tail KL 차 스냅샷 평균 +0.230 [+0.104, +0.356](trustfilt가 더 멂). student 정확도 차 e25 +2.00, final +2.28 (간격이 e25에 이미 있음). 예측: P1 음수 틀림, P2·lateroll 최저 맞음. 닫음 (L1672)

#### H-A176 — cub_lt: 학습이 끝난 trustfilt student 자체가 maskedkd student보다 full teacher에 더 가까운가  [긍정]
(단, 원문이 순환성(정확도 재진술)을 한계로 밝힘)
- 위치·시점: PROPOSALS.md L1673–L1680, analysis id 1105, 라운드 440 (등록 커밋 328a580)
- 데이터셋·설정: cub_lt final, H-A171의 6 arm 18 run + full@196·ce 각 seed 1·2·3 (id L1673), 24 run. 스크립트 analysis/cub_lt_student_closeness.py
- 주장(가설): 신호는 같았지만 trustfilt student가 full teacher를 더 잘 받아들였다 (L1673)
- 사전 등록 판정 규칙: P1 trustfilt − maskedkd student KL, P2 tail 판, seed t CI. 상한<0 → 더 잘 받아들임; 하한>0 → 더 멀면서 정확; ∋0 → 불확실 (L1675–L1676). 예측: P1 상한<0, 주로 TCKD, P2 음수, Spearman 음수, full이 모든 K=29 arm보다 가까움 (L1678)
- 계획한 run·분석: 24 run, default_rng(20261189) (L1677)
- 결과: analysis_cub_lt_student_closeness_1105_022034_33ab (검산 통과). P1 −0.074 [−0.099, −0.049], P2 tail −0.064 [−0.120, −0.007] → "trustfilt student가 full teacher를 더 잘 받아들였다(어긋남은 결과 쪽)". TCKD −0.066, wNCKD −0.008. Spearman(student KL, 정확도) −0.827. 예측: "full이 가장 가깝다"만 틀림. 해석: 순환성 때문에 정확도 우위의 재진술에 가까움, 원인은 시험 안 함. 닫음 (L1679–L1680)

#### H-A177 — Aircraft(정확도 거의 같음)에서도 trustfilt student가 maskedkd student보다 full teacher에 가까운가 (H-A176 순환성 대조)  [긍정]
- 위치·시점: PROPOSALS.md L1681–L1688, analysis id 1105, 라운드 441 (등록 커밋 b4a084b)
- 데이터셋·설정: Aircraft final, maskedkd·rollout·lateroll·trustmask_v1·trustfilt·teacher_topk @29, full@196, ce × seed 1·2·3 = 24 run (id는 스크립트에 고정), val 700장. 스크립트 analysis/aircraft_student_closeness.py
- 주장(가설): 정확도가 같은 데이터에서도 근접도 차이가 있으면 H-A176은 정확도 재진술만이 아니다 (L1681)
- 사전 등록 판정 규칙: P1 trustfilt − maskedkd student KL, P2 wNCKD, seed t CI; 상한<0 → 더 가깝다 / 비정답 모양을 더 잘 받아들임 (L1683–L1684). 예측: P1·P2 ∋ 0, Spearman 음수, lateroll·v1이 maskedkd보다 가까움 (L1686)
- 계획한 run·분석: 24 run, default_rng(20261190) (L1685)
- 결과: analysis_aircraft_student_closeness_1105_022942_c05d (검산 통과). P1 −0.144 [−0.196, −0.093] → "정확도가 같아도 trustfilt student가 full teacher에 더 가깝다". P2 wNCKD −0.043 [−0.061, −0.025] → "비정답 모양을 더 잘 받아들였다". 정확도 차 +0.29 [−1.87, +2.44]. maskedkd student는 ce student보다도 teacher에서 멂(ce − maskedkd −0.150). 예측: P1·P2 ∋ 0 틀림, 나머지 맞음. 해석: 근접도 차이가 정확도 차이로 이어지지 않음(Aircraft). 닫음 (L1687–L1688)

#### H-A178 — Waterbirds group 2에서 trustfilt student가 Full KD student보다 full teacher에 더 가까운가, 아니면 덜 모방하며 WGA를 얻었는가  [중립]
(이유: 두 갈래 질문 중 "덜 모방" 쪽으로 판정됨; 방법 우열 판정이 아닌 기술, 이미지 bootstrap으로는 0 포함)
- 위치·시점: PROPOSALS.md L1689–L1697, analysis id 1105, 라운드 442 (등록 커밋 b078a95)
- 데이터셋·설정: Waterbirds final K=29 6 arm + full@196(final_full_k196_s1_1030_201811_b764 등) + ce × seed 1·2·3 = 24 run. 스크립트 analysis/wb_student_closeness.py
- 주장(가설): trustfilt WGA 72.7 대 Full KD 67.4(게이트 1 사후 관찰)의 원인이 teacher 근접인지 덜 모방인지 (L1689)
- 사전 등록 판정 규칙: P1 trustfilt − full student KL (group 2), P2 trustfilt − maskedkd (group 2), seed t CI; P1 하한>0 → "더 멀면서 더 정확(WGA 이득은 모방이 아님)" (L1691–L1692). 예측: P1 ∋ 0, P2 상한<0, Spearman 음수, 전체 KL은 full이 가장 가까움 (L1694)
- 계획한 run·분석: 24 run, default_rng(20261200) (L1693)
- 결과: analysis_wb_student_closeness_1105_024018_47b0 (검산 통과). P1 +0.036 [+0.029, +0.043] → "teacher에서 더 멀면서 더 정확하다(WGA 이득은 teacher 모방이 아니다)". 단 이미지 bootstrap +0.036 [−0.004, +0.074]. P2 −0.157 [−0.210, −0.103] → "WGA 차의 재진술에 가깝다". teacher 오답 이미지 일치율 trustfilt 70.0, ce 71.3, full 79.3, maskedkd 82.3. 예측: P1 틀림, 나머지 맞음. 원인은 시험 안 함. 닫음 (L1696–L1697)

#### H-A179 — Waterbirds: trustfilt 가린 teacher가 full teacher 오답을 lateroll보다 더 자주 구제하고, 정답은 덜 해치는가  [부정]
(이유: 선택적 구제 근거 없음(P1 불확실), 해침은 오히려 늘어남(P2 하한>0); 예측 P1·P2 모두 틀림)
- 위치·시점: PROPOSALS.md L1698–L1705 (등록·제출), 결과는 L1724–L1725 (H-A181 뒤로 자리를 잘못 잡았다고 원문 L1724가 밝힘), analysis id 1105, 라운드 443 (등록 커밋 7dc8eb5)
- 데이터셋·설정: Waterbirds final K=29, maskedkd·lateroll·trustfilt·teacher_topk × seed 1·2·3 = 12 run (H-A170 id). 스크립트 analysis/wb_teacher_error_rescue.py
- 주장(가설): H-A178의 copy 차이가 신호 쪽에서 이미 나타난다 — 필터 가린 teacher가 teacher 오답에서 선택적으로 벗어난다 (L1698)
- 사전 등록 판정 규칙: P1 trustfilt − lateroll 구제(W), P2 해침(R), seed t CI. P1 하한>0 & P2 상한≤0 또는 ∋0 → 선택적 교정; P1 하한>0 & P2 하한>0 → 잡음일 수 있음; P1 상한<0 → 신호 쪽 설명 안 됨; P1 ∋0 → 불확실 (L1701). 예측: P1 하한>0, P2 ∋0, Spearman 음수 (L1703)
- 계획한 run·분석: 12 run, default_rng(20261201) (L1702)
- 결과: analysis_wb_teacher_error_rescue_1105_025031_4d23 (W 79장, 검산 통과). P1 구제 +5.91 [−3.70, +15.51]%p → "구제 차이는 불확실하다; 신호 쪽 설명의 근거가 없다". P2 해침 +9.08 [+8.74, +9.42]%p (필터는 정답 이미지도 더 자주 뒤집음). p(y) on W +0.057 [+0.043, +0.071]. Spearman(구제, copy_W) −0.664 (p_lower 0.011). 예측: P1·P2 틀림, Spearman 맞음. 닫음 (L1725)

#### H-A180 — Caltech-256에서도 K=29 lateroll·trustfilt 가린 teacher가 MaskedKD보다 soft label을 더 보존하는가  [긍정]
- 위치·시점: PROPOSALS.md L1706–L1714, analysis id 1105, 라운드 444 (등록 커밋 227086c)
- 데이터셋·설정: Caltech-256 clean val 전부, 고정 student = full@196 s1(주), maskedkd@98 s1, ce s1 (게이트 run). 규칙 maskedkd·lateroll·trustfilt·teacher_topk × K 29·98 (L1707)
- 주장(가설): 1단계 데이터셋(CUB·Aircraft·cub_lt)의 충실도 순서가 Caltech-256에서도 유지된다 (L1706)
- 사전 등록 판정 규칙: P1 lateroll − maskedkd 평균 KL, P2 trustfilt − maskedkd, K=29, 이미지 bootstrap 2000번 default_rng(20261202). 상한<0 → 같은 방향 (L1708–L1709). 예측: P1·P2 상한<0, K=98에서 차이 작아짐 (L1711)
- 계획한 run·분석: seed 1 run 3개, 학습 없음, Caltech 제출 보류 중 (L1712)
- 결과: analysis_caltech_mask_fidelity_1105_025943_3e04 (val 2971장, teacher 92.60%, 검산 통과). P1 −1.143 [−1.236, −1.051], P2 −0.447 [−0.549, −0.340] → "Caltech-256에서도 … 더 보존한다(1단계와 같은 방향)". K=29 KL maskedkd 3.101, trustfilt 2.654, lateroll 1.958. K=98 lateroll − maskedkd −0.047 [−0.063, −0.032]. 예측 모두 맞음 (L1714)

#### H-A181 — Caltech-256 학습 시야(crop+flip)에서도 같은 순서인가 (H-A180의 aug 판)  [긍정]
- 위치·시점: PROPOSALS.md L1715–L1723, analysis id 1105, 라운드 445 (등록 커밋 b174455)
- 데이터셋·설정: H-A180과 같은 student 3개·규칙 4개 × K 29·98, clean + crop+flip 시야 V=2 (default_rng 20261203) (L1716)
- 주장(가설): 학습 시야에서도 lateroll·trustfilt 가린 teacher가 MaskedKD보다 full teacher에 가깝다 (L1715)
- 사전 등록 판정 규칙: P1 lateroll − maskedkd aug KL, P2 trustfilt − maskedkd, bootstrap default_rng(20261204); 상한<0 → 같은 방향 (L1717–L1718). 예측: P1·P2 상한<0, lateroll − maskedkd 간격 변화 ≈0 또는 음수, K=98 작음 (L1720)
- 계획한 run·분석: 학습 없음 (L1721)
- 결과: analysis_caltech_aug_fidelity_1105_030940_4124 (검산 통과). P1 −1.013 [−1.080, −0.946], P2 −0.562 [−0.642, −0.484] → "학습 시야에서도 … 더 보존한다". 간격 변화 lateroll − maskedkd +0.131 [+0.039, +0.221] (학습 시야에서 lateroll 우위가 조금 줄어듦). teacher_topk − maskedkd 부호가 clean +0.183 → aug −0.158로 바뀜. 예측: 간격 변화만 틀림 (L1723)

#### H-A182 — Caltech-256 가린 teacher 충실도의 K 곡선(K=12·49)과 MaskedKD 대 무작위  [중립]
(이유: P1·P2는 지지, P3(MaskedKD가 무작위보다 나은가)는 불확실 → 혼재)
- 위치·시점: PROPOSALS.md L1727–L1734, analysis id 1105, 라운드 446
- 데이터셋·설정: Caltech-256 clean val, H-A180과 같은 student 3개, 규칙 5개(maskedkd·lateroll·trustfilt·teacher_topk·random) × K 12·29·49. 스크립트 analysis/caltech_kcurve_fidelity.py (L1728)
- 주장(가설): K에 따라 lateroll − maskedkd 간격이 어떻게 바뀌는지, MaskedKD가 무작위 keep보다 나은지 (L1727)
- 사전 등록 판정 규칙: bootstrap default_rng(20261205) 2000회, full student. P1 lateroll − maskedkd @K=12, P2 @K=49, P3 random − maskedkd @K=29 (L1729–L1730). 예측: P1 상한<0이고 K=12 간격이 K=29보다 작음(약 −0.6~−1.0), P2 상한<0(약 −0.3~−0.6), P3 하한>0 (L1732)
- 계획한 run·분석: 학습 없음 (L1733)
- 결과: analysis_caltech_kcurve_fidelity_1105_032022_dd15 (검산 통과). P1 −0.503 [−0.595, −0.419], P2 −0.487 [−0.549, −0.426] → 그 K에서도 lateroll이 더 보존. P3 −0.093 [−0.192, +0.006] → "MaskedKD와 무작위의 차이는 불확실하다". random − maskedkd K=12 −0.210 (MaskedKD가 무작위보다 덜 보존), K=49 +0.099. 예측: P1 크기 범위와 P3 틀림. 해석: 간격은 K=29에서 가장 큰 뒤집힌 U (L1734)

#### H-A183 — Caltech-256: MaskedKD@98 가린 teacher 충실도가 MaskedKD@98 student의 teacher 거리(Full KD 대비)를 이미지 단위로 따라가는가, 난이도보다 큰가  [중립]
(이유: P1 지지, P2는 난이도 대조와 구분되지 않음 → 혼재)
- 위치·시점: PROPOSALS.md L1735–L1743, analysis id 1105, 라운드 447 (등록 커밋 42f9cea)
- 데이터셋·설정: Caltech-256 clean val, student full@196·maskedkd@98·ce (seed 1). F_i = maskedkd@98 자기 마스크 가린 teacher KL, G_mk, G_ce 정의 (L1736). 스크립트 analysis/caltech_fidelity_student_gap.py
- 주장(가설): 게이트에서 좁게 FAIL한 MaskedKD@98(83.81 대 84.35)의 student 손실이 가린 teacher 충실도와 이미지 단위로 이어진다 (L1735)
- 사전 등록 판정 규칙: bootstrap default_rng(20261206). P1 Spearman(F, G_mk), P2 Spearman(F, G_mk) − Spearman(F, G_ce) (L1737–L1738). 예측: P1 하한>0·ρ 약 +0.05~+0.15, P2 ∋ 0 (L1740)
- 계획한 run·분석: 학습 없음 (L1741)
- 결과: analysis_caltech_fidelity_student_gap_1105_032955_9b59 (검산 통과). P1 +0.071 [+0.027, +0.111] → 먼 이미지일수록 MaskedKD@98 student가 더 멂. P2 −0.032 [−0.079, +0.013] → "난이도 대조와 구분되지 않는다". Spearman(F, G_ce) +0.103. 예측 모두 맞음 (L1743)

#### H-A184 — Caltech-256 K=29 lateroll − maskedkd KL 간격의 성분: TCKD인가 wNCKD인가  [긍정]
- 위치·시점: PROPOSALS.md L1744–L1752, analysis id 1105, 라운드 448 (등록 커밋 ef98411)
- 데이터셋·설정: Caltech-256 clean val, full@196(주)·maskedkd@98 seed 1, 규칙 maskedkd·lateroll·trustfilt × K 29·98. 스크립트 analysis/caltech_filter_dkd.py (L1745)
- 주장(가설): 간격을 DKD 연쇄 분해로 나눔 — lateroll은 정답 확률과 비정답 모양을 둘 다 덜 잃고, 간격 절반 이상이 정답 확률 (L1744, L1749)
- 사전 등록 판정 규칙: bootstrap default_rng(20261207). P1 ΔTCKD, P2 ΔwNCKD, 상한<0 → 덜 잃음; TCKD 몫 ≥0.5 → "절반 이상이 정답 확률" (L1746–L1747). 예측: P1·P2 상한<0, TCKD 몫 ≥0.5 (L1749)
- 계획한 run·분석: 학습 없음 (L1750)
- 결과: analysis_caltech_filter_dkd_1105_033847_67f1 (분해 잔차 최대 1e-7, 검산 통과). P1 TCKD −1.094 [−1.184, −1.003], P2 wNCKD −0.050 [−0.068, −0.030] → 둘 다 덜 잃음. TCKD 몫 0.957 → "간격의 절반 이상이 정답 확률". K=98 몫 0.68. 예측 모두 맞음 (L1752)

#### H-A185 — Caltech-256 K=29 lateroll − maskedkd 간격이 학습 초기 student 스냅샷(e5·e10)에도 있는가  [중립]
(이유: P1 지지, P2는 예측과 반대(간격이 학습하며 줄어듦) → 혼재)
- 위치·시점: PROPOSALS.md L1753–L1761, analysis id 1105, 라운드 449 (등록 커밋 ed12bd4)
- 데이터셋·설정: Caltech-256 clean val, seed 1 run 스냅샷 e5·e10·final(e20): full@196(주), maskedkd@98(기록). 규칙 maskedkd·lateroll·trustfilt, K=29. 스크립트 analysis/caltech_snapshot_fidelity.py (L1754)
- 주장(가설): 학습 대부분 step에서 마스크를 만드는 덜 학습된 student에서도 간격이 있다 (L1753)
- 사전 등록 판정 규칙: bootstrap default_rng(20261208). P1 e5 lateroll − maskedkd KL, P2 final 간격 − e5 간격 (L1755–L1756). 예측: P1 상한<0, P2 상한<0(간격이 커짐) (L1758)
- 계획한 run·분석: 학습 없음 (L1759)
- 결과: analysis_caltech_snapshot_fidelity_1105_034847_3135 (스냅샷 정확도 e5/e10 67.115/81.084 등 metrics와 같음, 검산 통과). P1 −1.438 [−1.532, −1.349] → 학습 초기에도 lateroll이 더 보존. P2 +0.294 [+0.200, +0.383] → "간격은 학습하면서 줄어든다" (maskedkd 규칙 KL final − e5 −0.259로 나아짐, lateroll은 거의 그대로). maskedkd98 student에서는 간격 final − e5 −0.098 [−0.191, −0.010]로 조금 커짐. 예측: P1 맞음, P2 틀림 (L1761)

#### H-A186 — Caltech-256 K=29 MaskedKD가 student 고노름 sink 토큰에 예산을 쓰는가, sink를 빼면 간격이 닫히는가 (CUB H-C10의 Caltech 판)  [긍정]
- 위치·시점: PROPOSALS.md L1762–L1770, analysis id 1105, 라운드 450 (등록 커밋 ffd0152)
- 데이터셋·설정: Caltech-256 clean val, full@196(주)·maskedkd@98 seed 1. sink = 블록 10 patch 토큰 L2 노름 > median + 3×MAD. 규칙 maskedkd·nosink·lateroll × K 12·29·49. 스크립트 analysis/caltech_sink_gap.py (L1763)
- 주장(가설): MaskedKD가 덜 보존하는 이유는 sink 토큰에 예산을 쓰기 때문이다 (L1762)
- 사전 등록 판정 규칙: bootstrap default_rng(20261209). P1 sink 비율 maskedkd − lateroll, 하한>0 → 더 씀. P2 closure, 하한 ≥0.5 → 절반 이상을 닫음; 이미지당 sink < 1이면 P2 판정 안 함 (L1764–L1765). 예측: P1 하한>0(확신 높음), P2 하한 ≥0.5(확신 중간) (L1767)
- 계획한 run·분석: 학습 없음, sink 정의 고정 (L1768)
- 결과: analysis_caltech_sink_gap_1105_035910_bf90. 검산: maskedkd KL 3.0984가 H-A180 3.1008과 0.0024 다르나 attn-path drift 수준으로 보고 통과 처리. P1 +0.369 [+0.360, +0.377] (0.485 대 0.116) → "MaskedKD는 lateroll보다 sink 토큰에 예산을 더 쓴다". P2 closure 0.652 [0.594, 0.711] → "sink 제외가 간격의 절반 이상을 닫는다(CUB H-C10과 같은 설명)". 이미지당 sink 20.83개, nosink − lateroll +0.398 [+0.318, +0.473]. K=12 closure 0.902, K=49 0.549. 예측 모두 맞음(CUB 0.79보다 작음) (L1770)

### 2.7 L1771–L1945: 세 게이트 분석 4, 마지막(H-A187–A204)
개요:
- 18개 가설(H-A187~H-A204)이 모두 2026-11-05(analysis id 날짜 `_1105_`) 라운드 451~468에 등록·제출·결과 기록됐다. 모두 "학습 없음" 분석 가설이며 새 selector·학습 job은 없다(각 항목 "새 선택기·학습 job 없음(QUEUE 01:40·09:15)").
- 흐름: Caltech-256에서 lateroll − MaskedKD 가린 teacher KL 간격을 위치(center)·sink·깊이 평균·rollout 곱·잔차 항등으로 분해(H-A187~191) → 간격을 "같은 충실도에 드는 teacher 토큰 수"(iso-KL 예산)로 환산(H-A192)하고 이미지별 토큰 배분 시도(H-A193~195) → iso-KL 예산을 CUB·Aircraft·Waterbirds 그룹·cub_lt 꼬리·학습 스냅샷·online/frozen으로 확장(H-A196~201) → teacher 점수 대조(H-A202~204).
- 판정 방식은 모두 이미지 bootstrap 95% CI(2000회) 부호 규칙이고, 각 항목에 "예측 (한 번만)"과 검산 항목이 있다.
- 마지막 가설 H-A204(라운드 468)는 결과가 L1944에 기록되어 있다(P1 CI ∋ 0, P2 상한 < 0, 예측 둘 다 맞음). L1945는 빈 줄이고 L1946부터는 Codex 아이디어 절이라, 이 범위 안에 결과 없이 끝난 가설은 없다.
- 이 범위에서 selector 파일·parent는 언급되지 않는다(모두 `analysis/*.py` 스크립트).

---

#### H-A187 — Caltech: lateroll − maskedkd 간격이 위치(center@K) 효과인가  [중립]
(혼재: P1 예측 반대 방향, P2 예측 맞음)
- 위치·시점: PROPOSALS.md L1771–L1779, 2026-11-05, 라운드 451 등록·결과 (등록 커밋 67299d7, L1778)
- 데이터셋·설정: Caltech-256 clean val 전부. student = seed 1 full@196(주), maskedkd@98(기록). 규칙 maskedkd / lateroll(블록 6–11 rollout) / center(14×14 가운데 K개, 대조값) / random. K 12·29·49. 스크립트 `analysis/caltech_center_fidelity.py` (L1772)
- 주장(가설): H-A180의 K=29 간격(−1.14)이 위치 효과인지, center@K가 lateroll만큼 teacher를 보존하는지, lateroll이 더 가운데에 쏠리는지 (L1771)
- 사전 등록 판정 규칙: P1 = KL_lateroll − KL_center (K=29), P2 = center@29 안 비율 lateroll − maskedkd(문턱 0.10) (L1773–1774). 예측: P1 상한 < 0(확신 중간), P2 CI ∋ 0.10 또는 상한 < 0.10(확신 낮음) (L1776)
- 계획한 run·분석: bootstrap seed 20261210, 2000회. 학습 없음. 제출 analysis_caltech_center_fidelity_1105_040932_ef9f (L1778)
- 결과 (L1779): 검산 통과(K=29 KL lateroll 1.9576, maskedkd 3.0984). P1 +0.138 [+0.037, +0.234] → 하한 > 0 → "center@29가 lateroll보다 더 보존한다 → 위치 설명을 배제할 수 없다". P2 +0.060 [+0.055, +0.065] → 상한 < 0.10 → "lateroll은 MaskedKD보다 0.10 이상 더 가운데로 쏠리지 않는다". K=29 KL maskedkd 3.098 / lateroll 1.958 / center 1.820 / random 2.978. K=49에서는 lateroll − center −0.227 [−0.293, −0.164]. 예측: P1 틀림(반대 방향), P2 맞음.

#### H-A188 — Caltech: H-A187의 학습(crop+flip) 시야판  [긍정]
- 위치·시점: L1781–L1789, 2026-11-05, 라운드 452 (등록 커밋 806aa0f, L1788)
- 데이터셋·설정: Caltech-256 val 전부, clean + 이미지당 고정 crop+flip 시야 V=2(추첨 20261203). student seed 1 full@196(주), maskedkd@98(기록). 규칙 maskedkd·lateroll·center·random, K 12·29·49. 스크립트 `analysis/caltech_center_aug_fidelity.py` (L1782)
- 주장(가설): crop 시야에서도 center@29가 lateroll보다 보존하는가, 간격이 clean→crop에서 lateroll 쪽으로 움직이는가 (L1781)
- 사전 등록 판정 규칙: P1 = aug KL_lateroll − KL_center, P2 = (aug 간격) − (clean 간격) (L1783–1784). 예측: P1 상한 < 0(중간), P2 상한 < 0(중간-높음) (L1786)
- 계획한 run·분석: bootstrap seed 20261212. 제출 analysis_caltech_center_aug_fidelity_1105_041900_ccc4 (L1788)
- 결과 (L1789): 검산 통과(aug lateroll 2.1409, maskedkd 3.1545는 H-A181 3.1534와 0.001 차). P1 −0.281 [−0.367, −0.193] → "학습 crop 시야에서는 lateroll이 고정 위치 사전보다 더 보존한다(H-A187의 center 우위는 clean 시야 효과)". P2 −0.419 [−0.510, −0.324] → 간격이 lateroll 쪽으로 움직인다. aug K=29 KL maskedkd 3.155 / lateroll 2.141 / center 2.422 / random 3.053. 예측 둘 다 맞음.

#### H-A189 — Caltech: crop 시야에서도 MaskedKD가 sink에 예산을 쓰고, sink 제외가 간격 절반 이상을 닫는가  [긍정]
- 위치·시점: L1791–L1799, 2026-11-05, 라운드 453 (등록 커밋 9a01d70, L1798)
- 데이터셋·설정: Caltech-256 val, clean + crop+flip V=2(추첨 20261203). sink = 블록 10 출력 patch 노름 > 중앙값 + 3·MAD. 규칙 maskedkd / nosink(sink −1) / lateroll. 스크립트 `analysis/caltech_sink_aug_gap.py` (L1792)
- 주장(가설): H-A186(clean: sink 비율 차 +0.369, closure 0.652)이 학습 시야에서도 유지되는가 (L1791)
- 사전 등록 판정 규칙: P1 = sink 비율 maskedkd − lateroll (K=29, aug), P2 = closure = mean(KL_mkd − KL_nosink)/mean(KL_mkd − KL_lateroll), 문턱 0.5 (L1793–1794). 예측: P1 하한 > 0(높음), P2 하한 > 0.5(중간) (L1796)
- 계획한 run·분석: bootstrap seed 20261213. 제출 analysis_caltech_sink_aug_gap_1105_042900_b9e3 (L1798)
- 결과 (L1799): 검산 통과. P1 +0.359 [+0.352, +0.365] → "crop 시야에서도 MaskedKD는 sink 토큰에 예산을 더 쓴다". P2 0.547 [0.501, 0.596] → "sink 제외가 간격 절반 이상을 닫는다"(하한 0.5007은 문턱에 아주 가깝다고 원문이 적음). aug K=29 KL maskedkd 3.155 / nosink 2.600 / lateroll 2.141. aug − clean closure 변화 K=29 −0.104 [−0.172, −0.038]. 예측 둘 다 맞음(P2는 "겨우").

#### H-A190 — Caltech: sink 뺀 뒤 남는 간격은 "여러 블록"에서 오나 "곱"에서 오나  [긍정]
- 위치·시점: L1801–L1809, 2026-11-05, 라운드 454 (등록 커밋 d190d21, L1808)
- 데이터셋·설정: Caltech-256 val, clean + crop+flip V=2. 규칙 maskedkd / nosink / avgnosink(블록 6–11 CLS attention 평균, sink −1) / blkB(B=6..10, 기록) / lateroll / rollnosink(기록). 스크립트 `analysis/caltech_sink_residual_depth.py` (L1802)
- 주장(가설): nosink − lateroll 잔여 간격(+0.459)의 출처를 깊이 평균 대 rollout 곱으로 나눈다 (L1801)
- 사전 등록 판정 규칙: P1 = KL_avgnosink − KL_nosink, P2 = 남은 간격 closure = mean(KL_nosink − KL_avgnosink)/mean(KL_nosink − KL_lateroll), 문턱 0.5 (L1803–1804). 예측: P1 상한 < 0(중간), P2 CI ∋ 0.5 또는 상한 < 0.5(낮음) (L1806)
- 계획한 run·분석: bootstrap seed 20261214. 제출 analysis_caltech_sink_residual_depth_1105_043830_4d02 (L1808)
- 결과 (L1809): 검산 통과. P1 −0.245 [−0.290, −0.198] → "sink를 뺀 뒤에도 블록 6–11 평균이 마지막 블록보다 더 보존한다". P2 0.533 [0.452, 0.614] → CI ∋ 0.5 → "불확실". 간격 1.014의 몫: sink 0.547, 깊이 평균 0.241, 곱 0.211. rollnosink − lateroll +0.114 [+0.083, +0.143](lateroll에서 sink를 빼면 나빠짐). 예측 둘 다 맞음.

#### H-A191 — Caltech: "곱" 몫은 잔차 항등 덕인가, 순수 attention 곱 덕인가  [중립]
(혼재: P1 예측 맞음, P2 예측 틀림)
- 위치·시점: L1811–L1819, 2026-11-05, 라운드 455 (등록 커밋 3985529, L1818)
- 데이터셋·설정: H-A190과 같음. 규칙 추가 avgall(sink 포함 평균), rawprod(블록 6–11 순수 곱, 항등 없음), rawprodnosink(기록). 스크립트 `analysis/caltech_rollout_identity.py` (L1812)
- 주장(가설): H-A190의 곱 몫 0.21의 출처, 그리고 깊이 평균에도 sink 제외가 필요한가 (L1811)
- 사전 등록 판정 규칙: P1 = KL_rawprod − KL_lateroll, P2 = KL_avgall − KL_avgnosink (K=29, aug) (L1813–1814). 예측: P1 하한 > 0(중간), P2 하한 > 0(중간) (L1816)
- 계획한 run·분석: bootstrap seed 20261215. 제출 analysis_caltech_rollout_identity_1105_045014_2410 (L1818)
- 결과 (L1819): 검산 통과. P1 +0.155 [+0.117, +0.194] → "순수 곱은 lateroll보다 덜 보존한다(잔차 항등의 낮은 차수 항이 필요)". P2 +0.014 [−0.027, +0.058] → CI ∋ 0 → "깊이 평균에서 sink 제외 효과는 불확실". 원문 읽기: lateroll − avgnosink 간격 0.214 중 순수 곱 0.059, 잔차 항등 0.155. 예측: P1 맞음, P2 틀림.

#### H-A192 — Caltech: 같은 K 간격을 teacher 토큰 수(iso-KL 예산)로 환산  [중립]
(혼재: P1 예측 반대 방향, P2 예측 맞음. 결과 자체는 "MaskedKD는 약 1.34배 토큰이면 lateroll@29 충실도에 닿는다")
- 위치·시점: L1821–L1829, 2026-11-05, 라운드 456 (등록 커밋 f145394, L1828)
- 데이터셋·설정: Caltech-256 val, clean + crop+flip V=2. maskedkd·nosink @K = 12·29·39·49·59·69·79·98, lateroll @12·29·49(목표). 스크립트 `analysis/caltech_isokl_budget.py` (L1822)
- 주장(가설): MaskedKD 규칙이 lateroll@29 가린 teacher 충실도를 맞추려면 teacher 토큰이 몇 개 필요한가 (L1821)
- 사전 등록 판정 규칙: P1 = KL_maskedkd@49 − KL_lateroll@29, P2 = KL_maskedkd@69 − KL_lateroll@29 (L1823–1824). 예측: P1 하한 > 0(중간), P2 CI ∋ 0 또는 상한 < 0(낮음) (L1826)
- 계획한 run·분석: bootstrap seed 20261216. 제출 analysis_caltech_isokl_budget_1105_050046_496d (L1828)
- 결과 (L1829): 검산 통과. P1 −0.774 [−0.833, −0.714], P2 −1.539 [−1.602, −1.478] → 둘 다 "N개면 lateroll@29보다 더 보존한다". iso-KL 예산(aug) maskedkd 대 lateroll@29 38.92 [38.30, 39.70] (1.34배), nosink 34.28 [33.60, 34.91] (1.18배). 원문 읽기: 간격 1.01 nats ≈ teacher 토큰 약 10개(+34%), 그중 sink 회피가 약 5개. 예측: P1 틀림(반대 방향), P2 맞음.

#### H-A193 — Caltech: 같은 평균 토큰 수에서 이미지별 질량 문턱 배분이 고정 K보다 충실한가  [중립]
(예측은 둘 다 맞았으나, 질량 배분은 고정 K를 이기지 못함 — P1 CI ∋ 0)
- 위치·시점: L1831–L1839, 2026-11-05, 라운드 457 (등록 커밋 93fde47, L1838)
- 데이터셋·설정: Caltech-256 val, clean + crop+flip V=2. 점수 = student 블록 6–11 rollout 정규화. arm uniform / mass(누적 질량 ≥ q, [4,196]) / shuffle(K_i 섞음, seed 20261217), M = 12·29·49. 스크립트 `analysis/caltech_mass_alloc.py` (L1832)
- 주장(가설): 시야마다 토큰 수를 다르게 주면 같은 평균 예산에서 더 충실한가 (L1831)
- 사전 등록 판정 규칙: P1 = KL_mass − KL_uniform, P2 = KL_mass − KL_shuffle (M=29, aug) (L1833–1834). 예측: P1 CI ∋ 0 또는 하한 > 0(낮음), P2 상한 < 0(중간) (L1836)
- 계획한 run·분석: bootstrap seed 20261218. 제출 analysis_caltech_mass_alloc_1105_051227_a85a (L1838)
- 결과 (L1839): 검산 통과. P1 +0.0075 [−0.0339, +0.0492] → "고정 K와의 차이는 불확실". P2 −0.1188 [−0.1661, −0.0669] → "질량 문턱은 이미지별 정보가 있다". shuffle − uniform +0.126 [+0.089, +0.162]. 원문 읽기: 정보 이득(−0.12)과 볼록성 손해(+0.13)가 상쇄. M=12에서는 mass − uniform +0.101 [+0.062, +0.141](나쁨). 예측 둘 다 맞음.

#### H-A194 — Caltech: 질량 배분을 고정 K 쪽으로 절반 수축(λ=0.5)하면 고정 K보다 나은가  [긍정]
- 위치·시점: L1841–L1849, 2026-11-05, 라운드 458 등록(커밋 b3280ef, L1848), 결과 줄에는 "라운드 459"로 적힘(L1849)
- 데이터셋·설정: H-A193과 같음. arm uniform / massλ / shufλ, λ = 0.25·0.5·0.75·1.0, M = 12·29·49. 스크립트 `analysis/caltech_mass_shrink.py` (L1842)
- 주장(가설): K_i(λ) = M + λ(K_i − M), λ=0.5에서 정보 이득(1차)이 볼록성 손해(2차)보다 커서 순이득 약 −0.03이 남는다 (L1841)
- 사전 등록 판정 규칙: P1 = KL_mass0.5 − KL_uniform, P2 = KL_mass0.5 − KL_mass1.0 (M=29, aug) (L1843–1844). 예측: P1 CI ∋ 0(중간, 평균 음수), P2 상한 < 0(낮음) (L1846)
- 계획한 run·분석: bootstrap seed 20261220. λ 격자는 결과 전에 고정, 가장 좋은 λ를 골라 주장하지 않음(L1847). 제출 analysis_caltech_mass_shrink_1105_052938_a01c (L1848)
- 결과 (L1849): 검산 통과. P1 −0.0332 [−0.0574, −0.0081] → "절반 수축한 질량 배분은 같은 평균 토큰 수에서 고정 K보다 더 보존한다". P2 −0.0406 [−0.0673, −0.0122] → "수축이 질량 배분을 낫게 한다". 효과 크기는 uniform KL의 1.5%. M=12는 모든 λ에서 나쁨(λ=0.5 +0.051). clean M=29 λ=0.5 −0.003 [−0.036, +0.030](불확실). 예측: P1 "CI ∋ 0" 틀림(평균 음수는 맞음), P2 맞음. 다음 단계로 CUB 재현(H-A195)을 지정.

#### H-A195 — CUB: H-A194(λ=0.5 수축 배분)가 재현되는가  [부정]
(주 판정 P1 재현 안 됨; P2만 지지되었고 원문은 이를 "손해를 줄인다"로 읽음)
- 위치·시점: L1851–L1859, 2026-11-05, 라운드 459 (등록 커밋 c351f8a, L1858)
- 데이터셋·설정: CUB val 약 600장, clean + crop+flip V=2. student = cub_final_full_k196_s1_1030_153055_d87b(주), cub_final_maskedkd_k98_s1_1030_153055_cdbc(기록). 스크립트 `analysis/cub_mass_shrink.py` (L1852)
- 주장(가설): 같은 규칙·λ 격자·M·시야 추첨·bootstrap seed로 CUB에서도 H-A194가 나오는가 (L1851)
- 사전 등록 판정 규칙: P1 = KL_mass0.5 − KL_uniform, P2 = KL_mass0.5 − KL_mass1.0 (L1853–1854). 예측: P1 평균 음수·CI ∋ 0(중간), P2 평균 음수(낮음) (L1856)
- 계획한 run·분석: bootstrap seed 20261220. 제출 analysis_cub_mass_shrink_1105_055717_e964 (L1858)
- 결과 (L1859): 검산 통과. P1 −0.0065 [−0.0404, +0.0291] → "CUB에서 고정 K와의 차이는 불확실하다(재현 확인 안 됨)". P2 −0.1310 [−0.1772, −0.0893] → "CUB에서도 수축이 질량 배분을 낫게 한다". mass1.0 − uniform +0.125 [+0.061, +0.192](수축 없는 배분은 고정 K보다 나쁨). 원문 결론: 질량 문턱 이미지별 예산은 두 데이터셋에서 고정 K를 확실히 넘지 못하고, 고정 K가 기본값으로 남는다. 예측 둘 다 맞음.

#### H-A196 — CUB: H-A192의 iso-KL 토큰 예산이 재현되는가  [긍정]
- 위치·시점: L1860–L1868, 2026-11-05, 라운드 460 (등록 커밋 02fe439, L1867)
- 데이터셋·설정: CUB val 약 600장, clean + crop+flip V=2. student d87b(주)·cdbc(기록). 스크립트 `analysis/cub_isokl_budget.py` (L1861)
- 주장(가설): MaskedKD 규칙이 lateroll@29 충실도에 드는 토큰 수가 CUB에서도 같은 방향인가 (L1860)
- 사전 등록 판정 규칙: P1 = KL_maskedkd@49 − KL_lateroll@29, P2 = KL_maskedkd@69 − KL_lateroll@29 (L1862–1863). 예측: P1 상한 < 0(중간), P2 상한 < 0(높음), 토큰 비율은 Caltech 1.34배 ±0.2 안 (L1865)
- 계획한 run·분석: bootstrap seed 20261221. 제출 analysis_cub_isokl_budget_1105_061104_7aeb (L1867)
- 결과 (L1868): 검산 통과. P1 −0.1723 [−0.2371, −0.1061] → "H-A192가 CUB에서 재현된다". P2 −0.5413 [−0.6043, −0.4791] → "69개면 더 보존". iso-KL 예산 maskedkd 대 lateroll@29 44.53 [42.68, 46.29] (1.54배), nosink 37.27 (1.29배). 예측: P1·P2 맞음, 비율 ±0.2는 "겨우 맞음"(1.536 − 1.34 = 0.196).

#### H-A197 — Aircraft: iso-KL 토큰 예산의 세 번째 데이터셋 재현  [중립]
(혼재: P1 CI ∋ 0(예측 틀림), P2·비율 예측 맞음)
- 위치·시점: L1869–L1877, 2026-11-05, 라운드 461 (등록 커밋 a4d38dd, L1876)
- 데이터셋·설정: Aircraft val 700장, clean + crop+flip V=2. student = aircraft_final_full_k196_s1_1102_123044_ed5d(주)·aircraft_final_maskedkd_k98_s1_1102_123044_bd9b(기록). 스크립트 `analysis/aircraft_isokl_budget.py` (L1870)
- 주장(가설): Caltech 1.34배·CUB 1.54배인 비율이 세 번째 데이터셋에서도 같은 방향인가. 학습 정확도 대조(seed 1·2·3)는 기록용 (L1869, L1873)
- 사전 등록 판정 규칙: P1 = KL_maskedkd@49 − KL_lateroll@29, P2 = @69 대 lateroll@29 (L1871–1872). 예측: P1 상한 < 0(중간), P2 상한 < 0(높음), 비율 1.2–1.7배 (L1874)
- 계획한 run·분석: bootstrap seed 20261222. 제출 analysis_aircraft_isokl_budget_1105_062032_1564 (L1876)
- 결과 (L1877): 검산 통과. P1 −0.0638 [−0.1486, +0.0244] → CI ∋ 0 → "49개와 lateroll@29의 차이는 불확실(예산 약 49 근처)". P2 −0.6224 [−0.7027, −0.5443] → "69개면 더 보존". 예산 maskedkd 대 lateroll@29 47.54 [45.60, 49.73] (1.64배), nosink 36.83 (1.27배). 학습 정확도(seed 1·2·3) maskedkd@49 − lateroll@29 +0.667 [−1.642, +2.976] 등 모두 불확실. 예측: P1 틀림, P2 맞음, 비율 맞음(1.64). 세 데이터셋 비율 1.34 / 1.54 / 1.64배.

#### H-A198 — Waterbirds: iso-KL 예산의 그룹(소수 대 다수) 차이  [긍정]
- 위치·시점: L1879–L1888, 2026-11-05, 라운드 462 (등록 커밋 e767f6d; 고침 커밋 f6e0ac2, L1886–1887)
- 데이터셋·설정: Waterbirds val 전부(1199장), group = 2·y + place. student = final_full_k196_s1_1030_201811_b764(주)·waterbirds_final_maskedkd_k98_s1_1031_130203_5bef(기록). 스크립트 `analysis/wb_isokl_group_budget.py` (L1880)
- 주장(가설): MaskedKD 규칙이 lateroll@29 충실도를 맞추는 데 드는 토큰이 소수 그룹에서 더 많은가 (L1879)
- 사전 등록 판정 규칙: 층화 bootstrap. P1 = B_2 − B_3(물새), P2 = B_1 − B_0(육지새). 그룹 합친 판정 없음 (L1881–1882). 예측: P1 하한 > 0(중간), P2 CI ∋ 0(낮음) (L1884)
- 계획한 run·분석: bootstrap seed 20261223. 제출 1 analysis_wb_isokl_group_budget_1105_063034_c1a0 → FAILED(KeyError 'val_group_acc_last'; 결과를 보지 않음), 학습 기록 항목만 val_acc_last·val_wga_last로 바꿈. 제출 2 analysis_wb_isokl_group_budget_1105_063238_cf23 (L1886–1887)
- 결과 (L1888): 검산 통과. P1 +16.70 [+4.54, +45.89] (B_2 48.03, B_3 31.33), P2 +11.74 [+6.66, +16.61] (B_1 50.05, B_0 38.31) → 둘 다 "소수 그룹에서 토큰이 더 든다". 학습 기록 lateroll@29 − maskedkd@29 WGA +25.31 [+19.92, +30.71]. 예측: P1 맞음, P2 틀림(하한 > 0). 한계: full teacher가 그룹 2 aug 시야에서 56.4%만 맞힘, 그룹 2 n=133이라 CI 넓음.

#### H-A199 — cub_lt: iso-KL 예산의 tail − head 차이  [부정]
- 위치·시점: L1889–L1897, 2026-11-05, 라운드 463 (등록 커밋 5bda0ee, L1896)
- 데이터셋·설정: cub_lt val 600장, group 0 head / 1 tail. student = cub_lt_final_full_k196_s1_1103_234609_88d5(주)·cub_lt_final_maskedkd_k29_s1_1103_234609_76d1(기록). 스크립트 `analysis/cub_lt_isokl_tail_budget.py` (L1890)
- 주장(가설): H-A198의 방향(소수에서 토큰이 더 든다)이 cub_lt 꼬리에서도 나오는가 (L1889)
- 사전 등록 판정 규칙: P1 = B_1 − B_0 (tail − head), 층화 bootstrap (L1891–1892). 예측: P1 하한 > 0(낮음~중간) (L1894)
- 계획한 run·분석: bootstrap seed 20261224. 제출 analysis_cub_lt_isokl_tail_budget_1105_064202_14f2 (L1896)
- 결과 (L1897): 검산 통과. P1 −1.56 [−4.96, +2.35] (B_tail 43.57, B_head 45.13) → CI ∋ 0 → "head·tail 예산 차이는 불확실". 학습 기록 lateroll@29 − maskedkd@29 tail +5.78 [+1.52, +10.04]. 예측 틀림.

#### H-A200 — Waterbirds: 소수 그룹 예산 간격이 MaskedKD@29 학습 중 커지는가(스냅샷)  [부정]
- 위치·시점: L1898–L1906, 2026-11-05, 라운드 464 (등록 커밋 d2eabdb, L1905)
- 데이터셋·설정: Waterbirds val. student = waterbirds_final_maskedkd_k29_s1_1031_201502_4be8("mk29", 주)·final_full_k196_s1_1030_201811_b764("full", 대조), e25·e50·final 스냅샷. 간격 G = B_1 − B_0. 스크립트 `analysis/wb_isokl_group_snapshots.py` (L1899)
- 주장(가설): 게이트 3의 "고리"라면 mk29 student에서 G가 학습 중 커져야 한다 (L1898)
- 사전 등록 판정 규칙: P1 = G(final) − G(e25) mk29, P2 = 같은 것 full; 결합 규칙 포함 (L1900–1901). 예측: P1 하한 > 0(낮음~중간), P2 CI ∋ 0(낮음) (L1903)
- 계획한 run·분석: bootstrap seed 20261225, 짝 색인. 제출 analysis_wb_isokl_group_snapshots_1105_065201_d016 (L1905)
- 결과 (L1906): 검산 통과. P1 −5.07 [−10.53, +0.71] (G 19.39 → 14.32), P2 −2.14 [−7.96, +3.01] → 둘 다 "간격 변화는 불확실". 결합 규칙 해당 없음. 원문 읽기: mk29 student의 그룹 2 붕괴와 큰 간격은 e25에 이미 있고, 상대 예산은 그 뒤 자라지 않는다. 예측: P1 틀림(점 추정 음수), P2 맞음.

#### H-A201 — Waterbirds: 그룹 2 iso-KL 예산, online MaskedKD@29 대 frozen step-0 선택기  [부정]
- 위치·시점: L1908–L1916, 2026-11-05, 라운드 465 (등록 커밋 250ccaf, L1915)
- 데이터셋·설정: Waterbirds val. online = waterbirds_final_maskedkd_k29_s1_1031_201502_4be8 · _s2_1103_170931_92bd · _s3_1103_170935_907a; frozen = waterbirds_final_maskedkd_frozen_k29_s1_1103_171021_f885 · _s2_1103_171026_2b13 · _s3_1103_171031_b65e. e25·final, seed 3개 평균. 스크립트 `analysis/wb_isokl_frozen_online.py` (L1909)
- 주장(가설): 게이트 3 online − frozen WGA −22.81을 비용 단위로: online student가 그룹 2에서 토큰이 더 드는가 (L1908)
- 사전 등록 판정 규칙: P1 = B_2(online) − B_2(frozen) final, P2 = e25 (L1910–1911). 예측: P1·P2 하한 > 0(중간) (L1913)
- 계획한 run·분석: bootstrap seed 20261226. 제출 analysis_wb_isokl_frozen_online_1105_070513_3a69 (L1915)
- 결과 (L1916): 검산 통과(그룹 KL은 seed 평균만 있어 직접 비교 못 함, 0.951 대 H-A200 0.949). P1 +5.82 [−1.75, +12.97], P2 +4.33 [−4.81, +17.93] → 둘 다 "불확실". seed별 B_2 차이 final +5.71/+12.37/+0.37. 원문 읽기: 같은 K의 절대 KL·정확도 차이는 크지만, 각 student의 lateroll@29 목표 기준 상대 예산 차이는 불확실. 예측 둘 다 틀림.

#### H-A202 — CUB: teacher rollout 점수(oracle tview, 캐시 tcache)의 여유(headroom)를 iso-KL 단위로  [중립]
(혼재: P1 예측 맞음, P2 예측 틀림. 원문은 등록 전제 "tview = 상한"이 틀렸다고 적음)
- 위치·시점: L1917–L1925, 2026-11-05, 라운드 466 (등록 커밋 134a06d, L1924)
- 데이터셋·설정: CUB val 600장, clean + crop+flip V=2. teacher 규칙 tview(시야 위 teacher 전 블록 rollout), tcache(깨끗한 teacher 지도를 시야로 옮김). student 규칙 maskedkd·lateroll. 격자 K = 6·12·16·20·24·29·39·49. student d87b(주)·cdbc(기록). 스크립트 `analysis/cub_isokl_teacher_headroom.py` (L1918)
- 주장(가설): 더 좋은 점수라면 29개보다 얼마나 적게 쓸 수 있는가(상한) (L1917)
- 사전 등록 판정 규칙: P1 = KL_tview@20 − KL_lateroll@29, P2 = KL_tcache@29 − KL_lateroll@29 (L1919–1920). 예측: P1 하한 > 0(낮음, oracle 예산 22~28개), P2 CI ∋ 0(낮음) (L1922)
- 계획한 run·분석: bootstrap seed 20261227. 제출 analysis_cub_isokl_teacher_headroom_1105_072030_8f71 (L1924)
- 결과 (L1925): 검산 통과. P1 +1.8369 [+1.6980, +1.9695] → "teacher 자신의 rollout으로도 20개로는 못 미친다(여유는 토큰 31% 미만)". P2 +0.7921 [+0.6821, +0.9069] → "캐시 teacher 지도는 같은 K lateroll보다 덜 보존". iso 예산 대 lateroll@29: tview 47.21 [45.08, inf], tcache 46.10, maskedkd 44.53. 원문 읽기: teacher 전 블록 rollout은 같은 K에서도 student lateroll보다 나쁘다. 점수 출처와 블록 범위가 섞여 있음. 예측: P1 맞음(예산 22~28개는 틀림), P2 틀림.

#### H-A203 — CUB: H-A202의 teacher 열세는 블록 범위 탓인가, 점수 출처 탓인가  [중립]
(혼재: P2 예측 맞음, P1 예측 틀림)
- 위치·시점: L1927–L1935, 2026-11-05, 라운드 467 (등록 커밋 b3c682a, L1934)
- 데이터셋·설정: H-A202와 같음. teacher 규칙 tlate(teacher 블록 6–11 rollout), tlast(teacher 마지막 블록 CLS attention), tview(검산). 스크립트 `analysis/cub_isokl_teacher_blockrange.py` (L1928)
- 주장(가설): 블록 범위를 6–11로 맞추면 teacher 점수가 student lateroll만큼 되는가 (L1927)
- 사전 등록 판정 규칙: P1 = KL_tlate@29 − KL_lateroll@29, P2 = KL_tlate@29 − KL_tview@29 (L1929–1930). 예측: P2 상한 < 0(중간), P1 CI ∋ 0(낮음) (L1932)
- 계획한 run·분석: bootstrap seed 20261227. 제출 analysis_cub_isokl_teacher_blockrange_1105_073039_d27c (L1934)
- 결과 (L1935): 검산 통과. P1 +0.0985 [+0.0530, +0.1496] → "블록 범위를 맞춰도 teacher 점수가 덜 보존한다: 점수 출처(student attention)가 중요하다". P2 −0.8623 [−0.9717, −0.7492] → "앞 블록(0–5)을 빼면 좋아진다". iso 예산 대 lateroll@29: tlate 31.50 [30.40, 32.64], tlast 41.01, tview 47.21, maskedkd 44.53. tlast − maskedkd @29 −0.3075 [−0.4248, −0.1836]. 원문 읽기: tview − lateroll 간격(+0.961)의 약 90%는 블록 범위. 예측: P2 맞음, P1 틀림.

#### H-A204 — CUB: student lateroll의 teacher tlate 대비 우위는 KD 학습 덕인가 (이 국면·루프의 마지막 가설)  [긍정]
- 위치·시점: L1936–L1944, 2026-11-05, 라운드 468 (등록 커밋 065613b, L1943). L1945는 빈 줄, L1946부터 Codex 아이디어 절.
- 데이터셋·설정: H-A203과 같음(CUB val 600장, clean + crop+flip V=2, 격자 K 6~49). student = cub_final_full_k196_s1_1030_153055_d87b(full final), cub_final_ce_k0_s1_1030_153055_1256(ce final), full@196 e25(기록). 규칙 maskedkd, lateroll, teacher tlate(검산). 스크립트 `analysis/cub_isokl_student_kdsource.py` (L1937)
- 주장(가설): student lateroll이 teacher 자신의 블록 6–11 rollout보다 더 보존하는 것이 KD 학습 때문인지, ViT attention 일반 성질인지 (L1936)
- 사전 등록 판정 규칙: P1 = KL_lateroll@29(ce) − KL_lateroll@29(full), P2 = KL_lateroll@29(ce) − KL_tlate@29 (L1938–1939). 예측: P1 CI ∋ 0(낮음), P2 상한 < 0(낮음) (L1941)
- 계획한 run·분석: bootstrap seed 20261228, 2000회, 공유 색인. 제출 analysis_cub_isokl_student_kdsource_1105_074004_0866 (L1943)
- 결과 (L1944, 결과 기록 있음): 검산 통과(student 정확도 82.833(full)·81.000(ce), e25 76.167; tlate @29 0.9572 대 H-A203 0.9561, 0.001 어긋남). P1 +0.0042 [−0.0315, +0.0410] → CI ∋ 0 → "KD 학습 유무의 차이는 불확실하다". P2 −0.0955 [−0.1476, −0.0450] → 상한 < 0 → "CE student lateroll도 teacher tlate보다 더 보존한다: student 우위는 KD 학습 없이도 있다". iso 예산 대 full lateroll@29: ce lateroll 29.14, full_e25 lateroll 30.72, tlate 31.55, maskedkd full 44.53·ce 43.15·e25 42.92. 원문 읽기: lateroll 점수의 가린 teacher 충실도는 KD 학습 유무와 거의 무관하고, student의 블록 6–11 attention이 teacher 자신의 같은 블록 rollout보다 조금 낫다. 예측 둘 다 맞음. 이 결과 뒤 PROPOSALS 안에 새 [claude] 가설 등록은 없다(L1945 이후는 Codex 아이디어 절).

## 3. RESULTS.md 1–383줄 전수

절 구성: 확정(감사 PASS) L3 · final(감사 전) L6 · TrustMask 버전 L105 · 잠정(screen) L122 · Teachability 정리(CUB) L157 · 실패한 방향 L185 · 분석에서 배운 것 L203–L383. 각 항목의 run id·숫자는 원문 그대로.

### 3.1 L1–L125: 확정·final·TrustMask·잠정 앞부분
**범위 개요**
- "확정 (감사 PASS)" 절(L3–L4): 확정 항목 **0개**. 감사 이력만 적혀 있다(라운드 38 NEEDS-MORE, 라운드 39 1/3부 FAIL, 라운드 40 문구 고쳐 재요청) (`RESULTS.md L4`).
- "final (감사 전, Significant only 옮김)" 절(L6–L103): 최상위 항목 **63개**(L7–L103, 하위 줄 포함). 날짜는 2026-10-31(라운드 38–55)부터 2026-11-04(라운드 359)까지이며 최신이 위에 있다. 모두 "감사 전"이다.
- "TrustMask 버전" 절(L105–L120): 표 3행(v0, v1, v2) + 문단 7개(H-A30, H-A31 CUB, rand_alloc, H-A32, H-A29, 두 데이터셋 방향, 동결 전 세 실험).
- "잠정 (screen)" 절(L122–): L123–L125 항목 3개(그리고 범위 바로 밖 L126 1개).
- 표시 규칙: 등록 예측(P/Q/G/E 등)이 모두 참이거나 방법이 기준선보다 나으면 [긍정], 모두 거짓·불성립이면 [부정], 섞이거나 기록·판정 없음이면 [중립](이유 한 줄). 숫자는 원문 그대로 옮겼다. 짝 차이 CI는 원문에 따라 대개 95% t CI (df 2, t 4.303)이다.

---

#### 확정 (감사 PASS) — L3

###### RESULTS.md L4 — 라운드 38–40 — (해당 없음) — 확정 항목 없음, 감사 이력  [중립]
- 데이터셋·tier·K·seed: 기록 없음
- run id·숫자: 기록 없음. 언급된 CI는 rollout 대비 정확도 [−2.52, +5.58].
- 판정/해석: 라운드 38 감사 요청 NEEDS-MORE(증거 누락), 라운드 39 1/3부 FAIL(rollout 대비 정확도 "지지 않는다"가 CI [−2.52, +5.58]로 입증되지 않음), 라운드 40에 "정확도 차이는 불확실"로 고쳐 1/3부 재요청. 확정(PASS) 항목은 없다.

---

#### final (감사 전, Significant only 옮김) — L6

###### RESULTS.md L7 — 2026-11-04 라운드 359 — H-A70 — cub_lt v0 분해: `trustfilt_pure`@29·`trustfilt`@20  [부정]
- cub_lt, final, K=29(pure)·K=20(v0), seed 1·2·3, 주 지표 val tail 정확도, 사전 등록 62fd0dc
- run·숫자:

| arm | s1 | s2 | s3 | 평균 | GFLOPs/img |
|---|---|---|---|---|---|
| trustfilt_pure@29 | cub_lt_final_trustfilt_pure_k29_s1_1104_113513_79a8 46.67 | cub_lt_final_trustfilt_pure_k29_s2_1104_113520_6b99 39.00 | cub_lt_final_trustfilt_pure_k29_s3_1104_113525_690f 41.00 | 42.22 (mean_kept 12.80) | 10.54 |
| trustfilt(v0)@20 | cub_lt_final_trustfilt_k20_s1_1104_113537_fc0c 44.00 | cub_lt_final_trustfilt_k20_s2_1104_113550_3620 42.00 | cub_lt_final_trustfilt_k20_s3_1104_113600_d7c8 42.67 | 42.89 | 11.80 |
| v0@29 (짝) | 기록 없음 | | | 47.33 | 13.34 |

  - tail 짝 차이: pure − v0 −5.11 [−10.63, +0.41] (세 짝 모두 음수, CI 0 포함); v0@20 − pure +0.67 [−6.70, +8.03]; v0@20 − v0@29 −4.44 [−9.44, +0.55]
  - 전체 정확도(harness.compare): pure − v0 −3.11 [−3.35, −2.87]; v0@20 − pure −0.22 [−3.04, +2.60]; v0@20 − v0@29 −3.33 [−6.23, −0.43]
  - head 정확도: pure 80.89, v0@20 79.78
- 판정/해석: 평균 < −2라 등록 규칙대로 "같은 tail을 더 싸게"가 아니다(GFLOPs 조건 10.54 < 12.99는 맞음). Waterbirds H-A60(pure − v0 −4.76)과 같은 방향. 판정 아닌 기록, 감사 전.

###### RESULTS.md L8 — 2026-11-04 라운드 355 — H-A69 — cub_lt v0 분해: `trustfilt_attn`@29  [중립]
- cub_lt, final, K=29, seed 1·2·3, 주 지표 val tail 정확도, 사전 등록 dcacb79
- run·숫자: trustfilt_attn = cub_lt_final_trustfilt_attn_k29_s1_1104_103757_81f3 50.00, cub_lt_final_trustfilt_attn_k29_s2_1104_103804_0d6e 47.33, cub_lt_final_trustfilt_attn_k29_s3_1104_103809_befb 44.33 → 47.22 (13.34 GFLOPs/img)
  - tail 짝 차이: attn − maskedkd +3.22 [−3.83, +10.27] (세 짝 모두 ≥ 0); attn − v0 −0.11 [−1.83, +1.60]
  - 전체 정확도(harness.compare): attn − maskedkd +1.22 [−1.69, +4.13]; attn − v0 −1.11 [−3.15, +0.93]
- 판정/해석: attn − v0 CI가 ±3 안이라 등록 규칙대로 "영역이 전부"(cub_lt에서 v0의 lateroll 몫이 tail에 보이지 않음; Waterbirds H-A60 −3.51과 다름). maskedkd 대비 차이는 불확실. 판정 아닌 기록, 감사 전. (중립 이유: 기록이며 maskedkd 대비 불확실)

###### RESULTS.md L9 — 2026-11-04 라운드 351 — H-A68 — Waterbirds lateroll 대조군 (seed 4·5·6)  [긍정]
- Waterbirds, screen, K=29, seed 4·5·6, 주 지표 val WGA, 사전 등록 093bd61
- run·숫자: lateroll = waterbirds_screen_lateroll_k29_s4_1104_093813_f1e8 60.15, waterbirds_screen_lateroll_k29_s5_1104_093818_1d16 62.41, waterbirds_screen_lateroll_k29_s6_1104_093822_07aa 62.41 → 61.66 (12.99 GFLOPs/img)
  - v0 − lateroll WGA = +9.77/+7.51/+6.01 → +7.76, sd 1.893, se 1.093 → [+3.06, +12.47]
  - lateroll − teacher_topk = −5.26/+1.51/−1.50 → −1.75 [−10.18, +6.68]
  - trustfilt_attn − lateroll = +6.77/+3.00/+3.00 → +4.26 [−1.15, +9.66]
  - 전체 정확도(harness.compare) v0 − lateroll −0.06 [−1.53, +1.41]
  - GFLOPs/img: v0 13.35, lateroll 12.99 (1.027배), teacher_topk 13.36, trustfilt_attn 13.34
- 판정/해석: CI 하한 > 0 → 등록 문구대로 "seed 4·5·6에서도 teacher 영역이 lateroll 위에 더한다"(H-A57 seed 1·2·3 +8.77 [+4.07, +13.47]과 같은 방향). cub_lt(H-A67 −2.44)와 다르다. 판정 아닌 기록, 감사 전.

###### RESULTS.md L10 — 2026-11-04 라운드 348 — H-A67 — cub_lt lateroll 대조군  [부정]
- cub_lt, final, K=29, seed 1·2·3, 주 지표 val tail 정확도, 사전 등록 603e950
- run·숫자: lateroll = cub_lt_final_lateroll_k29_s1_1104_084157_2b15 51.67, cub_lt_final_lateroll_k29_s2_1104_084204_9f09 49.33, cub_lt_final_lateroll_k29_s3_1104_084209_a3f8 48.33 → 49.78 (12.99 GFLOPs/img)
  - v0 − lateroll tail = −1.34/−2.66/−3.33 → −2.44, sd 1.013, se 0.585 → [−4.96, +0.07]
  - lateroll − rollout = +2.34/+2.00/−1.34 → +1.00 [−4.05, +6.05]
  - lateroll − maskedkd = +7.67/+5.33/+4.33 → +5.78 [+1.52, +10.04]
  - head v0 − lateroll +1.22 [−3.56, +6.01]
  - 전체 정확도(harness.compare): v0 − lateroll −0.61 [−3.52, +2.30]; lateroll − rollout +0.72 [−2.62, +4.07]; lateroll − maskedkd +2.94 [+0.90, +4.99]
  - GFLOPs/img: v0 13.34, lateroll 12.99, rollout 12.99, maskedkd 12.99
  - 등록 밖: cub_lt_final_center_k29_s1_1104_084157_57ad (seed 1만, acc 61.83, tail 43.33) — 비교에 쓰지 않음
- 판정/해석: CI 0 포함 → "cub_lt에서 v0와 lateroll 차이는 불확실"(예측 > 0과 반대로 세 seed 모두 음수). maskedkd 대비 tail 이득은 lateroll 단독으로 같은 비용에서 이미 나온다. 판정 아닌 기록, 감사 전.

###### RESULTS.md L11 — 2026-11-04 라운드 344 — H-A66 — cub_lt 게이트 3 (online vs frozen maskedkd)  [부정]
- cub_lt, final, K=29, seed 1·2·3, 주 지표 val tail 정확도, 사전 등록 5138a20
- run·숫자:

| arm | s1 | s2 | s3 | 평균 | GFLOPs/img |
|---|---|---|---|---|---|
| maskedkd_frozen | cub_lt_final_maskedkd_frozen_k29_s1_1104_074618_8245 43.33 | cub_lt_final_maskedkd_frozen_k29_s2_1104_074622_647c 40.67 | cub_lt_final_maskedkd_frozen_k29_s3_1104_074627_dd2d 41.33 | 41.78 | 15.36 (selector 2.36) |
| online maskedkd | cub_lt_final_maskedkd_k29_s1_1103_234609_76d1 44.00 | cub_lt_final_maskedkd_k29_s2_1103_234647_0c6c 44.00 | cub_lt_final_maskedkd_k29_s3_1103_234704_b28b 44.00 | 기록 없음(값은 모두 44.00) | 12.99 |

  - online − frozen tail = +0.67/+3.33/+2.67 → +2.22, sd 1.385, se 0.800 → [−1.22, +5.66]
  - 기록: frozen − rollout tail = −6.00/−6.66/−8.34 → −7.00 [−10.00, −4.00]; head online − frozen +0.23 [−2.17, +2.62]; 전체(harness.compare) online − frozen +1.22 [+0.59, +1.85], frozen − rollout −3.44 [−4.71, −2.18]
- 판정/해석: P1 불성립("고리인지 물려받음인지 cub_lt에서는 불확실"). 평균 ≥ 0이라 등록 문구대로 "tail 손실은 물려받음에 가깝다"(예측 방향 < 0과 반대). Waterbirds H-A38(−22.81)과 다르다. frozen은 비용 1.18배(기제 시험). 감사 전.

###### RESULTS.md L12–L15 — 2026-11-04 라운드 340 — H-A65 — 분석: e25 목표 차이 → final student 차이 (이미지 수준)  [중립]
- cub_lt, final K=29, seed 1·2·3의 maskedkd·trustmask_v1 6 run, 스냅샷 e25·final, val 600장(head 300 / tail 300), 학습 없음, 사전 등록 7164fce
- analysis id: analysis_cub_lt_target_to_student_1104_073756_af4a
- 숫자:
  - P1 참(약함): tail r(e25 dpt, final ds_acc) +0.152 [+0.034, +0.262]; head +0.100 [−0.053, +0.239]
  - P2 거짓: tail e25 dt_acc > 0 이미지(82장) − < 0 이미지(22장)의 final ds_acc −0.009 [−0.159, +0.122]
  - 기록: r(e25 dpt, ds_acc 증가분 final − e25) tail −0.024 [−0.150, +0.102], head −0.001; r(e25 dpt, e25 ds_acc) tail +0.209 [+0.087, +0.319]; r(final dpt, final ds_acc) tail +0.182 [+0.071, +0.289]
- 판정/해석: 이미지 수준 연결(r ≈ 0.15)은 있으나 같은 시점 상관과 같은 크기이고, H-A64의 student 차이 증가분(+0.038)을 설명하지 못한다. "목표 → 나중 학습" 기제 근거는 약하다. 분석(결과 표 숫자 아님). (중립 이유: P1 참·P2 거짓)

###### RESULTS.md L16–L20 — 2026-11-04 라운드 339 — H-A64 — 분석: cub_lt 목표 차이의 시점  [중립]
- cub_lt, 게이트 2 final K=29 seed 1·2·3 maskedkd·trustmask_v1 6 run, 스냅샷 e25·e50·final, val 600장, 학습 없음, 사전 등록 235c3a7
- analysis id: analysis_cub_lt_target_timing_1104_072913_cb08
- 숫자:
  - P1 참(주): e25 v1 − maskedkd tail t_acc +0.110 [+0.072, +0.148] (head +0.090 [+0.053, +0.127])
  - P2 거짓: tail 차이의 final − e25 +0.001 [−0.031, +0.033]
  - tail t_acc maskedkd e25 0.601 / e50 0.633 / final 0.608; v1 0.711 / 0.716 / 0.719
  - head 차이 final − e25 +0.038 [+0.003, +0.075]; maskedkd head t_acc 0.639 → 0.594
  - student tail s_acc 차이(v1 − maskedkd): e25 +0.029 [+0.004, +0.051] → final +0.067 [+0.041, +0.093] (final − e25 +0.038 [+0.003, +0.073])
- 판정/해석: "목표 차이는 e25에 이미 있고 더 자라지 않는다"(Waterbirds H-A54와 같은 모양). student 차이는 그 뒤에 벌어진다(시간 순서만, 인과 아님). step-0 스냅샷 없음. (중립 이유: P1 참·P2 거짓)

###### RESULTS.md L21–L25 — 2026-11-04 라운드 338 — H-A63 — 분석: cub_lt head 쪽 끌림(hpull)  [긍정]
- cub_lt, H-A62와 같은 15 run·같은 val, 학습 없음, 사전 등록 5d43ef6
- analysis id: analysis_cub_lt_head_pull_1104_071941_5e0e
- 숫자:
  - full teacher head 질량: head 이미지 0.960, tail 이미지 0.040
  - P1 참(주): maskedkd − v1 tail hpull +0.039 [+0.022, +0.056]
  - P2 참: 15 run Spearman(tail hpull, val tail 정확도) −0.56 (arm 수준 −0.70)
  - head 이미지에서 같은 차이 −0.078 [−0.095, −0.061]
  - arm별 tail hpull maskedkd 0.112 / rollout 0.082 / teacher_topk 0.171 / v0 0.133 / v1 0.073; tail err_head 0.106 / 0.087 / 0.153 / 0.140 / 0.078
  - maskedkd − teacher_topk tail hpull −0.059 [−0.082, −0.036]; self maskedkd − v1 tail −0.053 [−0.091, −0.019]
- 판정/해석: 등록 규칙대로 "MaskedKD 규칙은 tail 이미지의 가린 teacher를 v1보다 head 쪽으로 더 끈다". 다만 크기가 작아 방향 없는 평탄화로 설명되는 몫이 크고, Waterbirds식 "다수 쪽 되먹임"의 증거로는 약하다(원문). 분석.

###### RESULTS.md L26–L30 — 2026-11-04 라운드 337 — H-A62 — 분석: cub_lt tail 목표 정확도  [긍정]
- cub_lt val 600장(head 300 / tail 300), 게이트 2 final K=29 seed 1·2·3 15 run(maskedkd, rollout, teacher_topk, trustfilt(v0), trustmask_v1), 학습 없음, 사전 등록 9679d48
- analysis id: analysis_cub_lt_tail_targets_1104_070927_c7e1
- 숫자:
  - full teacher 정확도 head 0.843 / tail 0.850
  - P1 참(주): v1 − maskedkd 가린 teacher t_acc tail +0.111 [+0.074, +0.147]; head +0.128 [+0.090, +0.166]
  - P2 참(경계): Spearman(tail t_acc, run tail 정확도) 0.52 (arm 수준 0.70)
  - arm별 tail t_acc maskedkd 0.608 / rollout 0.683 / teacher_topk 0.523 / v0 0.573 / v1 0.719; tail 정확도 44.00 / 48.78 / 46.11 / 47.33 / 50.33
  - teacher_topk − maskedkd tail −0.084 [−0.138, −0.034]; rollout − maskedkd tail +0.076 [+0.040, +0.112]; v0 − maskedkd tail −0.034 [−0.078, +0.010]; v0 − v1 tail −0.146 [−0.191, −0.101], head −0.068 [−0.106, −0.030]; v1 − teacher_topk tail +0.196 [+0.139, +0.253]
- 판정/해석: MaskedKD 규칙 목표가 v1보다 덜 맞지만 head·tail에서 같은 크기라 "tail에서만 목표가 무너진다"는 기제는 보이지 않는다. teacher_topk는 순서가 어긋난다. 분석, 인과 아님.

###### RESULTS.md L31–L36 — 2026-11-04 라운드 336 — H-A61 — 분석: Waterbirds v0 분해 목표 정확도  [중립]
- Waterbirds val(그룹 n 467/466/133/133), H-A59·H-A60의 15 run(seed 4·5·6 v0@29, teacher_topk@29, trustfilt_attn@29, trustfilt_pure@29, v0@20), 학습 없음, 사전 등록 8f52216
- analysis id: analysis_wb_decomp_targets_1104_065923_a58a
- 숫자:
  - P1 참: v0 − teacher_topk t_acc 그룹 1 +0.109 [+0.070, +0.149], 그룹 2 +0.143 [+0.070, +0.221]; teacher_topk 그룹 최소 0.436(세 run 같음)
  - P2 거짓(주): v0 − attn t_acc 그룹 2 +0.053 [−0.005, +0.113]
  - P3 참: Spearman(그룹 최소 t_acc, run val WGA) 0.68 (H-A41은 0.30); arm 수준 0.67
  - 그룹 최소 t_acc v0@29 0.579 / attn 0.526 / pure 0.526 / v0@20 0.524 / teacher_topk 0.436; WGA 69.42 / 65.91 / 64.66 / 67.92 / 63.41
  - 기록: pure − v0 그룹 2 −0.053 [−0.138, +0.035], 그룹 3 −0.251 [−0.333, −0.165] (pure 평균 토큰 9.3–12.8개); v0@20 − v0@29 그룹 1 −0.075 [−0.116, −0.036], 그룹 2 −0.055 [−0.115, +0.005]
- 판정/해석: 목표 정확도와 WGA가 같이 움직이지만 attn 대 lateroll 차이는 목표 정확도로 분리되지 않았다. v0 자체가 H-A59에서 재현되지 않았다. (중립 이유: P1·P3 참, P2 거짓)

###### RESULTS.md L37–L41 — 2026-11-04 라운드 335 — H-A60 — Waterbirds v0 분해 (K=29·20)  [중립]
- Waterbirds, screen, K=29·20, seed 4·5·6, 9/9 끝, 사전 등록 f307515, 지표 WGA(val_wga_last) / clean acc / 총 GFLOPs/img
- run·숫자:

| arm | s4 | s5 | s6 | GFLOPs/img |
|---|---|---|---|---|
| v0@29 (H-A59 trustfilt) | 69.92 / 90.16 | 69.92 / 90.74 | 68.42 / 91.16 | 13.35 |
| trustfilt_attn@29 | waterbirds_screen_trustfilt_attn_k29_s4_1104_050310_43e0 66.92 / 90.66 | waterbirds_screen_trustfilt_attn_k29_s5_1104_050317_860f 65.41 / 89.74 | waterbirds_screen_trustfilt_attn_k29_s6_1104_050321_808a 65.41 / 90.16 | 13.34 |
| trustfilt_pure@29 | waterbirds_screen_trustfilt_pure_k29_s4_1104_050326_25d1 63.91 / 89.49 / 10.17 | waterbirds_screen_trustfilt_pure_k29_s5_1104_050330_15c1 65.41 / 89.99 / 10.29 | waterbirds_screen_trustfilt_pure_k29_s6_1104_050334_db07 64.66 / 90.16 / 10.21 | 평균 10.22 (mean_kept ≈ 11) |
| trustfilt@20 | waterbirds_screen_trustfilt_k20_s4_1104_050339_b2dd 67.67 / 90.41 | waterbirds_screen_trustfilt_k20_s5_1104_050343_9a6d 69.17 / 90.24 | waterbirds_screen_trustfilt_k20_s6_1104_050347_3cfa 66.92 / 90.16 | 11.80 |

  - (a) attn − v0 WGA −3.51 [−5.67, −1.35] (−3.00, −4.51, −3.01); clean acc −0.50 [−2.65, +1.65]
  - (b) pure − v0 WGA −4.76 [−7.61, −1.91] (−6.01, −4.51, −3.76); clean acc −0.81 [−1.23, −0.38]
  - 기록: v0@20 − v0@29 WGA −1.50 [−3.36, +0.36], acc −0.42 [−1.98, +1.15]; v0@20 − pure WGA +3.26 [+1.11, +5.41]
- 판정/해석: (a) "lateroll도 필요", (b) "같은 강건성을 더 싸게"는 성립 안 함. 예측은 모두 맞음. 다만 v0 자체가 H-A59에서 재현되지 않아 이 분해는 주장 아닌 기제 기록. (중립 이유: 예측은 맞았지만 기제 기록이며 pure 대체안은 실패)

###### RESULTS.md L42–L47 — 2026-11-04 라운드 329 — H-A59 — Waterbirds v0 확인 실험 (seed 4·5·6)  [부정]
- Waterbirds, screen, K=29, seed 4·5·6, 6/6 끝, 사전 등록 e2c7790, WGA(val_wga_last) / clean acc
- run·숫자:

| arm | s4 | s5 | s6 | 평균 | GFLOPs/img |
|---|---|---|---|---|---|
| trustfilt(v0) | waterbirds_screen_trustfilt_k29_s4_1104_041245_3797 69.92 / 90.16 | waterbirds_screen_trustfilt_k29_s5_1104_041250_8224 69.92 / 90.74 | waterbirds_screen_trustfilt_k29_s6_1104_041254_004f 68.42 / 91.16 | 69.42 / 90.69 | 13.35 |
| teacher_topk | waterbirds_screen_teacher_topk_k29_s4_1104_041258_c453 65.41 / 90.58 | waterbirds_screen_teacher_topk_k29_s5_1104_041303_2db2 60.90 / 89.41 | waterbirds_screen_teacher_topk_k29_s6_1104_041307_d108 63.91 / 89.41 | 63.41 / 89.80 | 13.36 |
| full@196 | screen_full_k196_s4_1031_071437_e327 71.43 / 91.16 | screen_full_k196_s5_1031_073620_9291 61.65 / 89.99 | screen_full_k196_s6_1031_073628_b37a 66.17 / 90.83 | 66.42 / 90.66 | 42.77 |

  - v0 − teacher_topk WGA +6.01 [−0.46, +12.48] (+4.51, +9.02, +4.51)
  - v0 − full WGA +3.00 [−9.25, +15.26] (−1.51, +8.27, +2.25)
  - 기록: clean acc v0 − teacher_topk +0.89 [−1.97, +3.75], v0 − full +0.03 [−2.25, +2.30]; v0 비용은 Full의 0.31배
- 판정/해석: 두 조건 중 하나 불성립 → "게이트 1의 v0 우위는 seed 4·5·6에서 재현되지 않았다." 세 seed 모두 v0 > teacher_topk(방향은 재현, 크기 불확실). 감사 요청 없음(첫 줄 STUCK).

###### RESULTS.md L48 — 2026-11-04 라운드 325 — H-A57 — Waterbirds final lateroll@12 기록  [긍정]
- Waterbirds, final, K=12, seed 1·2·3, WGA(val_wga_last) / clean acc
- run·숫자:
  - lateroll@12: waterbirds_final_lateroll_k12_s1_1104_025017_463f 43.61 / 88.16, waterbirds_final_lateroll_k12_s2_1104_025021_d386 45.11 / 88.07, waterbirds_final_lateroll_k12_s3_1104_025026_0de9 50.38 / 88.82 → 46.37 / 88.35, 10.07 GFLOPs/img (v0@12 10.43)
  - v0@12 짝: waterbirds_final_trustfilt_k12_s1_1103_171135_cb3a, waterbirds_final_trustfilt_k12_s2_1103_171139_aea5, waterbirds_final_trustfilt_k12_s3_1103_171144_fdb5
  - v0 − lateroll@12 WGA +17.04 [+14.19, +19.89] (+18.04, +17.30, +15.79); clean acc +1.70 [+1.03, +2.36]
  - lateroll − rollout@12 WGA −4.51 [−17.60, +8.58] (−8.27, −6.77, +1.51); clean acc +0.25 [−1.85, +2.35]
  - lateroll − maskedkd@12 WGA +24.06 [+15.92, +32.21]; clean acc +4.14 [+3.16, +5.12] (rollout·maskedkd는 10-30 final run, final_rollout_k12_s1_1030_201811_6293 등)
- 판정/해석: 등록 규칙(CI 하한 > 0)대로 "teacher 영역이 lateroll 위에 더한다", K=29(+8.77)보다 크다. 판정 아닌 기록, v0는 여전히 사후 관찰.

###### RESULTS.md L49 — 2026-11-04 라운드 324 — H-A57 — Waterbirds final lateroll@29 기록  [긍정]
- Waterbirds, final, K=29, seed 1·2·3
- run·숫자:
  - lateroll@29: waterbirds_final_lateroll_k29_s1_1104_025003_b396 65.41 / 90.99, waterbirds_final_lateroll_k29_s2_1104_025008_c94e 61.65 / 90.41, waterbirds_final_lateroll_k29_s3_1104_025012_629b 64.66 / 90.74 → 63.91 / 90.71, 12.99 GFLOPs/img (v0 13.35)
  - v0 − lateroll WGA +8.77 [+4.07, +13.47] (+6.77, +10.53, +9.02); clean acc +0.22 [−0.41, +0.86]
  - lateroll − rollout WGA +1.75 [−0.40, +3.90]; lateroll − maskedkd +25.31 [+19.92, +30.71]
- 판정/해석: "teacher 영역이 lateroll 위에 더한다." 예측(v0 − lateroll > 0, CI 하한 > 0) 맞음. 판정 아닌 기록, v0는 사후 관찰.

###### RESULTS.md L50–L55 — 2026-11-04 라운드 321 — H-A39 — 게이트 2 판정 (cub_lt)  [긍정]
- cub_lt, final, K=29, seed 1·2·3, 24/24 끝, 주 지표 tail 정확도(val_wga_last = group 1)
- 방법별 평균 tail / head / 전체 / 총 GFLOPs: ce 38.22 / 80.89 / 59.56 / 7.64; full@196 46.33 / 81.33 / 63.83 / 42.77; maskedkd 44.00 / 80.67 / 62.33 / 12.99; rollout 48.78 / 80.33 / 64.56 / 12.99; teacher_topk 46.11 / 80.67 / 63.39 / 13.35; trustmask_v1 50.33 / 81.34 / 65.83 / 13.34; trustfilt(v0) 47.33 / 82.00 / 64.67 / 13.34; tome 29.33 / 79.89 / 54.61 / 12.00
- run id:
  - v1: cub_lt_final_trustmask_v1_k29_s1_1103_234609_10df, cub_lt_final_trustmask_v1_k29_s2_1103_234647_4e79, cub_lt_final_trustmask_v1_k29_s3_1103_234704_d748
  - maskedkd: cub_lt_final_maskedkd_k29_s1_1103_234609_76d1, cub_lt_final_maskedkd_k29_s2_1103_234647_0c6c, cub_lt_final_maskedkd_k29_s3_1103_234704_b28b
  - teacher_topk: cub_lt_final_teacher_topk_k29_s1_1103_234627_9ef0, cub_lt_final_teacher_topk_k29_s2_1103_234655_cfa0, cub_lt_final_teacher_topk_k29_s3_1103_234716_6d91
  - v0: cub_lt_final_trustfilt_k29_s1_1103_234609_dbe3, cub_lt_final_trustfilt_k29_s2_1103_234647_43e9, cub_lt_final_trustfilt_k29_s3_1103_234704_8732
- 짝 차이:
  - P1 성립: v1 − maskedkd tail +6.33 [+1.72, +10.94] (+8.33, +6.00, +4.67); 전체 +3.50 [+0.60, +6.40]
  - P2 성립(평균 > 0 규칙): v1 − teacher_topk tail +4.22 [−0.63, +9.08] (+5.00, +2.00, +5.67)
  - P3 불성립: v0 − maskedkd tail +3.33 [−3.44, +10.11] (+6.33, +2.67, +1.00)
  - 기록: tome − maskedkd tail −14.67 [−16.86, −12.48], 전체 −7.72 [−8.36, −7.09]; v0 − teacher_topk +1.22 [−4.41, +6.86]; v0 − rollout −1.44 [−8.69, +5.80]; v0 − full +1.00 [−3.15, +5.15]; Full − CE tail +8.11 [+4.66, +11.57], 전체 +4.28 [+3.42, +5.14] (head +0.44); 등록 밖 v1 − rollout tail +1.56 [−3.96, +7.07], v1 − full tail +4.00 [−0.30, +8.30]
- 판정/해석: P1·P2 성립, P3 불성립. 관측 tail 순서 tome 29.3 < ce 38.2 < maskedkd 44.0 < teacher_topk 46.1 ≈ full 46.3 < v0 47.3 < rollout 48.8 < v1 50.3. "v1 ≤ full" 예측은 틀림. v0 사후 관찰은 cub_lt에서 재현되지 않음. 감사 전. (P3는 부정)

###### RESULTS.md L56 — 2026-11-04 라운드 306 — (등록 밖, QUEUE 08:50 지시) — 게이트 1 표에 ToMe@29 추가  [중립]
- Waterbirds, final, K=29, seed 1·2·3, WGA / clean acc
- run·숫자: tome@29 = waterbirds_final_tome_k29_s1_1031_201502_610a 48.87 / 89.74, waterbirds_final_tome_k29_s2_1103_234725_3539 54.89 / 90.91, waterbirds_final_tome_k29_s3_1103_234734_fbbf 50.38 / 89.99 → WGA 51.38, acc 90.21, 12.00 GFLOPs/img
  - v0 − tome WGA +21.30 [+12.67, +29.93], acc +0.72 [−2.11, +3.55]; maskedkd − tome WGA −12.79 [−22.68, −2.90]
  - WGA 순서: v0 72.68 > Full 67.42 > teacher_topk 64.41 > v1 62.40 > rollout 62.16 > tome 51.38 > maskedkd 38.59
- 판정/해석: ToMe도 최악 그룹에서 토큰 선택 계열(maskedkd 제외)보다 낮다. 기록, 판정 아님. (중립 이유: 등록 밖 기록)

###### RESULTS.md L57 — 2026-11-04 라운드 305 (라운드 324 고침) — 게이트 1 사후 관찰 — v0가 Waterbirds 최고  [중립]
- Waterbirds, final, K=29, val WGA, seed 1·2·3
- run·숫자: v0 72.68 (waterbirds_final_trustfilt_k29_s1_1103_171121_24be, waterbirds_final_trustfilt_k29_s2_1103_171126_b33d, waterbirds_final_trustfilt_k29_s3_1103_171130_db65; 13.35 GFLOPs/img)
  - WGA: v0 − teacher_topk +8.27 [+6.41, +10.13]; v0 − rollout +10.52 [+5.58, +15.47]; v0 − Full@196 +5.26 [+3.40, +7.12] (Full 42.77 GFLOPs/img, v0 0.31배)
  - clean acc: v0 − teacher_topk +1.22 [+0.08, +2.36]; v0 − rollout +1.36 [+0.41, +2.32]; v0 − Full −0.22 [−1.27, +0.82]
  - [라운드 324 고침] lateroll@29 WGA 63.91, rollout 62.16; v0 − lateroll +8.77 [+4.07, +13.47]
- 판정/해석: 등록 P1(v1 − teacher_topk) 불성립 그대로. 사람 결정으로 후보를 v0로 바꿈. 결과를 본 뒤의 관찰이라 확인 실험(seed 4·5·6) 필요. v0의 WGA 몫은 teacher 영역 필터에서 온다(H-A57). (중립 이유: 사후 관찰, 주장 아님)

###### RESULTS.md L58 — 2026-11-03 라운드 303 — H-A56 — 분석: 블록 깊이별 landbird 쏠림  [긍정]
- Waterbirds, final maskedkd@29·trustmask_v1@29 seed 1·2·3, e25(판정)·final(기록), 학습 없음, 사전 등록 f952a8e
- analysis id: analysis_wb_block_depth_pull_1103_232920_8f0a
- 숫자:
  - P1 참: maskedkd e25 그룹 2 last_vs_rest +0.127 [+0.095, +0.158]
  - P2 참(여유 작음): maskedkd e25 그룹 2 land_b 최대 블록 11 (+0.236; 블록 10 +0.220)
  - maskedkd e25 그룹 2 블록 6..11 land = +0.177, +0.194, +0.046, −0.090, +0.220, +0.236 (블록 9 CI [−0.132, −0.052])
  - v1 student: +0.151, +0.158, −0.062, −0.145, +0.047, +0.150; 최대 블록 7, last_vs_rest +0.121 [+0.086, +0.156]
  - 그룹 2 pt(B_b) − pt(R): 블록 11 −0.225, 10 −0.208, 7 −0.174, 9 +0.001 [−0.032, +0.035]; |B_b\R| 8.4(블록 9)–13.4(블록 11)
  - 그룹 1 last_vs_rest: −0.064, −0.098
- 판정/해석: "쏠림은 마지막 블록에서 가장 크다"이지만 깊이를 따라 커지지 않는다. 단일 블록 CLS attention 대부분이 landbird 쪽, 블록 9 예외. 기제 기록. (P1·P2 참이지만 해석은 단순 깊이 효과 아님)

###### RESULTS.md L59 — 2026-11-03 라운드 302 — H-A55 — 분석: 같은 student 안 규칙 비교 (L vs R)  [긍정]
- Waterbirds, final maskedkd@29·trustmask_v1@29 seed 1·2·3, e25·final, 학습 없음, 사전 등록 c66cdc1
- analysis id: analysis_wb_rule_vs_student_1103_231927_bae0
- 숫자:
  - 평균 |D_L| 11–16
  - P1 참: maskedkd student e25 그룹 2 land +0.236 [+0.192, +0.278]
  - P2 참: v1 student e25 그룹 2 land +0.150 [+0.106, +0.195]; seed별 maskedkd 0.258/0.250/0.201, v1 0.113/0.166/0.172
  - 기록: land(maskedkd student) − land(v1 student) e25 그룹 2 +0.086 [+0.051, +0.122], final +0.175 [+0.134, +0.213]; pt(L) − pt(R) 그룹 2 maskedkd student −0.225 [−0.271, −0.180], v1 student −0.151 [−0.195, −0.108] (e25); 그룹 1 land −0.084, −0.120; 그룹 3 maskedkd +0.114, v1 +0.008
- 판정/해석: landbird 쏠림은 주로 마지막 블록 CLS attention 규칙의 성질 → 게이트 1의 v1 > maskedkd는 규칙 차이와 맞음. 배경 쪽 클래스로 끈다는 것은 가설(FG/BG 라벨 없음). 감사 요청 없음.

###### RESULTS.md L60 — 2026-11-03 라운드 301 — H-A54 — 분석: 쏠림의 시간 성장 (online vs frozen)  [중립]
- Waterbirds, online maskedkd@29·maskedkd_frozen@29 seed 1·2·3, e25·e50·final, 학습 없음, 사전 등록 6c3d49d
- analysis id: analysis_wb_pull_growth_1103_230949_88eb
- 숫자:
  - P1 거짓: final − e25 land 그룹 1 +0.026 [+0.007, +0.045]; 그룹 0 −0.022 [−0.036, −0.007]; 그룹 2 −0.059 [−0.094, −0.025]; 그룹 3 +0.008 [−0.034, +0.046]; final − e50 네 그룹 |차이| ≤ 0.011
  - P2 참: e25 그룹 2 land +0.244 [+0.210, +0.278]; e25 네 그룹 0.168, 0.030, 0.244, 0.078; 합산 0.113 → final 0.109; |D_O| 약 10–14개
- 판정/해석: 쏠림은 e25에 이미 있고 그 뒤 자라지 않는다 → 고리가 있다면 e25 전에 생긴다. step-0 없음, 인과 아님. (중립 이유: P1 거짓·P2 참)

###### RESULTS.md L61 — 2026-11-03 라운드 300 — H-A53 — 분석: online student 자기 확인 여부  [중립]
- Waterbirds, H-A52와 같은 student 6개, 학습 없음, 사전 등록 ac79cbf
- analysis id: analysis_wb_self_confirm_1103_225942_0b94
- 숫자:
  - P1 참: conf_O +0.069 [+0.058, +0.080]; conf_F −0.053 [−0.064, −0.041]; conf_O − conf_F +0.122 [+0.100, +0.143]
  - 그룹별 conf_O: 0 +0.145, 1 +0.046, 2 +0.019 [−0.024, +0.063], 3 −0.065 [−0.095, −0.034]; conf_F 그룹 2·3 +0.08; 그룹 3 online student waterbird 예측 93%
  - P2 거짓: 그룹 2 d_pt(틀림) −0.167 vs (맞음) −0.215, 차이 +0.048 [−0.021, +0.119] (행 245 / 154)
  - student 정확도 그룹 2 online 0.386 / frozen 0.614; val의 78%가 landbird 그룹
- 판정/해석: 해로운 추가는 자기 확인이라기보다 다수 클래스(landbird) 쪽 쏠림에 가깝다. P1의 +는 클래스 비율에 좌우된 합산 값. (중립 이유: P1 참·P2 거짓, P1도 재해석됨)

###### RESULTS.md L62 — 2026-11-03 라운드 299 — H-A52 — 분석: 토큰 교환(D_O vs D_F)  [긍정]
- Waterbirds val 1199장(그룹 2 n 133), final maskedkd@29·maskedkd_frozen@29 seed 1·2·3, 학습 없음, 사전 등록 222bfdf
- analysis id: analysis_wb_token_swap_1103_224939_ca8c
- 숫자:
  - 그룹 2 평균 |D| 11.9개
  - P1 참: 그룹 2 pt(D_O) − pt(D_F) −0.185 [−0.223, −0.152] (D_O 0.112, D_F 0.297)
  - P2 참: 그룹 2 pt(O) − pt(I) −0.144 [−0.176, −0.110] (I 0.392)
  - 기록: pt(F) − pt(I) +0.012 [−0.016, +0.042]; pt(O) − pt(F) −0.156 [−0.199, −0.118]; Spearman +0.61 [+0.48, +0.72]; seed별 pt(D_O) 0.103 / 0.124 / 0.109, pt(D_F) 0.314 / 0.282 / 0.296; 다른 그룹 D_O − D_F: 0 +0.146, 1 +0.056, 3 −0.086
- 판정/해석: "online student는 teacher를 y 반대쪽(다수 클래스 landbird)으로 끄는 토큰을 고른다(해로운 추가)". H-A47과 같은 방향. teacher 입력 차원 인과일 뿐.

###### RESULTS.md L63 — 2026-11-03 라운드 298 — H-A51 — 분석: 남긴 집합 모양  [중립]
- Waterbirds val 1199장, final maskedkd@29·maskedkd_frozen@29 seed 1·2·3, 학습 없음, 사전 등록 8f201f9
- analysis id: analysis_wb_kept_set_shape_1103_223942_aae1
- 숫자:
  - P1 참(작음): 그룹 2 online − frozen jac −0.0128 [−0.0216, −0.0036] (0.180 vs 0.193)
  - P2 거짓: Spearman(jac, pt) − Spearman(cov, pt) −0.023 [−0.094, +0.057]; Spearman(jac, pt) +0.077 [−0.055, +0.205]; Spearman(cov, pt) +0.100 [−0.032, +0.224]
  - 기록: 그룹 2 pt −0.156 [−0.196, −0.120], cov −0.005 [−0.007, −0.003], disp +0.373 [+0.292, +0.456] (4.86 vs 4.48); Spearman(disp, pt) −0.198 [−0.307, −0.084] (maskedkd −0.177, frozen −0.100); disp 차이 그룹 0 +0.838, 1 +0.206, 3 +0.158; 그룹 0 pt +0.030
- 판정/해석: 겹침이 정확도를 coverage보다 잘 가르지 않는다. 그룹 2 붕괴는 겹침 차이에 비해 너무 크다 → 겹치지 않는 토큰의 내용이 남은 후보(검증 안 함). (중립 이유: P1 참·P2 거짓)

###### RESULTS.md L64 — 2026-11-03 라운드 297 — H-A50 — 분석: v1 가중치가 맞는 목표를 더 믿는가  [중립]
- Waterbirds val 1199장(소수 그룹 599), final trustmask_v1@29 seed 1·2·3 (+maskedkd@29 기록), e25·final, 학습 없음, 사전 등록 11b05de
- analysis id: analysis_wb_v1_weight_trust_1103_223000_7c97
- 숫자:
  - P1 참(작음): v1 e25 rho seed 1 +0.121 [+0.062, +0.177], seed 2 +0.094 [+0.040, +0.148], seed 3 +0.072 [+0.014, +0.129]
  - P2 거짓: dacc_m_25 −0.0036 (seed 3 CI [−0.0085, −0.0006]); 전체 dacc_25 +0.0009; rmin v1 e25 0.938
  - 기록(maskedkd 토큰): rho_25 +0.094, dacc_m_25 −0.0034, rmin_25 0.964
  - 가린 teacher 정확도(e25): v1 전체 0.884 / 소수 0.833, maskedkd 0.815 / 0.721
- 판정/해석: v1 가중치는 소수 그룹 목표 정확도를 올리지 못한다. v1과 maskedkd 차이(+11%p)는 토큰 규칙에서 온다. "v1 WGA 이점은 KD 가중치로 설명되지 않는다". (중립 이유: P1 참·P2 거짓)

###### RESULTS.md L65 — 2026-11-03 라운드 296 — H-A49 — 분석: v1 가중치의 클래스 사전확률  [부정]
- Waterbirds val 1199장(waterbird 266), final trustmask_v1@29 seed 1·2·3 (+maskedkd 기록), 학습 없음, 사전 등록 fbb503b
- analysis id: analysis_wb_v1_weight_prior_1103_222054_e137
- 숫자:
  - P1 거짓: r seed 1 0.991 [0.973, 1.010], seed 2 0.993 [0.975, 1.010], seed 3 0.992 [0.973, 1.012]
  - P2 거짓: qTw_25 0.205 (qT_25 0.208, rollout 0.231); qTw − qT v1 e25 −0.003 (seed 1 [−0.007, −0.002], seed 2 [−0.005, −0.001], seed 3 [−0.005, +0.000]), final −0.003
  - 기록(maskedkd 토큰): r_25 0.988, final 1.005, cov 0.17 (v1 0.175)
- 판정/해석: v1 coverage 가중치는 클래스에 거의 중립 → v1 vs maskedkd WGA 62 vs 39 차이는 클래스 재가중으로 설명되지 않는다.

###### RESULTS.md L66 — 2026-11-03 라운드 295 — H-A48 — 분석: 가린 teacher 목표의 클래스 쏠림  [긍정]
- Waterbirds val 1199장, 게이트 1 다섯 방법 @29 × seed 1·2·3 = 15 run, e25·final, 학습 없음, 사전 등록 33678ed
- analysis id: analysis_wb_target_prior_1103_221139_759f
- 숫자:
  - P1 참: ρ(qT_25, qS) +0.882 [+0.650, +0.979]
  - P2 참: qT_25 maskedkd 0.198 (v1 0.208, rollout 0.231, trustfilt 0.309, teacher_topk 0.327)
  - 기록: ρ(qT_25, dS) +0.839 [+0.504, +0.961]; ρ(qT_25, WGA) +0.704 [+0.386, +0.864]; ρ(qT_final, qS) +0.918 [+0.689, +0.979]; ρ(qS, WGA) +0.761 [+0.389, +0.971]; maskedkd 뺀 12 run +0.867 [+0.483, +0.993]
  - qS: maskedkd 0.240, v1 0.252, rollout 0.275, trustfilt 0.293, teacher_topk 0.294; 안 가린 teacher 0.202, val 라벨 비율 0.222
- 판정/해석: student 머리 치우침은 목표 쏠림과 같은 순서. "maskedkd가 목표를 망친다"보다 "teacher 지도 토큰 방법의 목표가 소수 클래스 쪽으로 기운다"에 가깝다. ρ는 사실상 다섯 방법 순위, 인과 아님.

###### RESULTS.md L67 — 2026-11-03 라운드 294 — H-A47 — 분석: 문턱만 옮긴 WGA  [긍정]
- Waterbirds val 1199장, H-A46과 같은 21 student, 학습 없음, 사전 등록 3fca53a
- analysis id: analysis_wb_head_threshold_1103_220306_9e71
- 숫자:
  - P1 참: 방법 평균 WGA sd 10.86 → thr 1.64
  - P2 참: thr gain 최대 maskedkd +32.51 (38.59 → 71.10); v1 +13.36, rollout +12.29, frozen +10.61, teacher_topk +7.46, ce +5.27, trustfilt +1.00; thr WGA 71.10–75.77
  - 기록: t/sd(d) maskedkd −0.62, trustfilt −0.10; thr 평균 정확도 1.2–2.6%p 하락 (maskedkd 87.74 → 85.13); cls gain 대비 비율 maskedkd 0.68, v1 0.51, rollout 0.46, frozen 0.41, teacher_topk 0.33, ce 0.29, trustfilt 0.07; ρ(thr WGA, orig WGA) +0.099 [−0.395, +0.490], 18 run −0.026 [−0.530, +0.393]
- 판정/해석: 방법 사이 WGA 차이는 대부분 원래 머리의 logit 치우침으로 설명되고 maskedkd가 가장 치우쳤다. 문턱 WGA(71–76)는 전체 재학습(86–89)보다 13–15%p 낮다. 인과 아님.

###### RESULTS.md L68 — 2026-11-03 라운드 293 — H-A46 — 분석: 마지막 선형 층 재적합(DFR)  [긍정]
- Waterbirds val 1199장(그룹 n 467/466/133/133), 21 student, ridge lam 100, 2-fold CV, 학습 없음, 사전 등록 e10da1d
- analysis id: analysis_wb_head_refit_1103_215422_2d0d
- 숫자:
  - P1 참: WGA sd 10.86 → grp 0.99
  - P2 참: gain 최대 maskedkd +47.62 (38.59 → 86.22); rollout +26.78, v1 +26.32, frozen +25.57, teacher_topk +22.81, ce +18.80, trustfilt +15.40; grp refit WGA 86.22–88.94 (teacher 특징 89.47)
  - 기록: cls 퍼짐 0.88; ρ(grp WGA, run WGA) +0.118 [−0.442, +0.549], 18 run −0.108 [−0.604, +0.470]
- 판정/해석: 방법 사이 WGA 차이는 특징이 아니라 원래 머리가 특징을 쓰는 방식에 있다. val 분포 덕일 수 있음, 인과 아님.

###### RESULTS.md L69 — 2026-11-03 라운드 292 — H-A45 — 분석: student 특징의 place 탐침  [부정]
- Waterbirds val 1199장, final 일곱 방법 × seed 1·2·3 = 21 run, 학습 없음, 사전 등록 15ccb99
- analysis id: analysis_wb_student_place_probe_1103_214434_3809
- 숫자:
  - P1 거짓: ρ(place_bacc, WGA) −0.181 [−0.518, +0.260]; 18 run −0.164 [−0.538, +0.358]
  - P2 거짓: place_bacc 최대 teacher_topk 0.949 (maskedkd 0.944)
  - 방법별 place_bacc / WGA: maskedkd 0.944 / 38.59, frozen 0.946 / 61.40, rollout 0.946 / 62.16, teacher_topk 0.949 / 64.41, v1 0.923 / 62.40, trustfilt 0.945 / 72.68, ce 0.923 / 68.42; full teacher 0.953
- 판정/해석: 모든 student가 배경을 0.92 이상 담고, 그 양이 WGA 순서와 같이 움직이지 않는다 → maskedkd 붕괴는 "배경 정보를 더 담은 특징"으로 설명되지 않는다. 탐침 천장 효과 가능.

###### RESULTS.md L70 — 2026-11-03 라운드 291 — H-A44 — 분석: KD 끌림(pull)과 WGA  [부정]
- Waterbirds val, 게이트 1 다섯 방법 @29 × seed 1·2·3 = 15 run, e25·final, 학습 없음, 사전 등록 2f2b09e
- analysis id: analysis_wb_kd_pull_1103_213452_8fe8
- 숫자:
  - P1 거짓: ρ(e25 pull, WGA) −0.468 [−0.618, 0.000]; 12 run −0.594 [−0.783, +0.021]
  - P2 거짓: e25 pull 최대 trustmask_v1 (+0.106), trustfilt −0.043
  - 방법별 e25 pull / harm / pt / ps: maskedkd +0.056 / 0.341 / 0.681 / 0.625; rollout +0.102 / 0.234 / 0.771 / 0.669; teacher_topk −0.077 / 0.577 / 0.561 / 0.638; v1 +0.106 / 0.198 / 0.807 / 0.702; trustfilt −0.043 / 0.462 / 0.658 / 0.701
  - 기록 ρ(e25): pt −0.368 [−0.604, +0.197], ps +0.521 [−0.050, +0.804], harm +0.407 [−0.093, +0.646]; final pull −0.443 [−0.696, +0.036]
- 판정/해석: WGA 최고 두 방법은 목표가 student보다 덜 확신하는 쪽. "KD가 세게 끌수록 WGA가 높다"는 보이지 않는다.

###### RESULTS.md L71 — 2026-11-03 라운드 290 — H-A43 — 분석: student 자신의 attention 규칙으로 가린 teacher  [긍정]
- Waterbirds val, final 21 run(일곱 방법 × seed 1·2·3), 학습 없음, 사전 등록 5d362f6
- analysis id: analysis_wb_own_attention_rank_1103_212511_cb38
- 숫자(최악 그룹 가린 teacher 정확도 / 소수 그룹 coverage / WGA): maskedkd 0.213 / 0.171 / 38.59, ce 0.353 / 0.174 / 68.42, v1 0.371 / 0.177 / 62.40, frozen 0.411 / 0.173 / 61.40, rollout 0.444 / 0.189 / 62.16, v0 0.511 / 0.186 / 72.68, teacher_topk 0.519 / 0.190 / 64.41
  - P1 참: ρ 0.514 [0.069, 0.838]; P2 참: maskedkd 최저
  - 기록: coverage ρ 0.410 [−0.096, 0.735]; maskedkd 뺀 18 run 정확도 ρ 0.228 [−0.305, 0.666], coverage ρ 0.071 [−0.414, 0.521]
- 판정/해석: 등록 문턱은 넘었지만 상관은 주로 maskedkd 한 방법이 만든다. 약한 증거(원문).

###### RESULTS.md L72 — 2026-11-03 라운드 289 — H-A42 — 분석: online vs frozen student attention  [부정]
- Waterbirds val, maskedkd@29·maskedkd_frozen@29 final seed 1·2·3, e25·e50·final, 학습 없음, 사전 등록 feed515
- analysis id: analysis_wb_frozen_attention_1103_211510_4fc9
- 숫자:
  - final online − frozen 가린 teacher 정확도: 그룹 0 +0.015 [+0.005, +0.025], 1 −0.001 [−0.021, +0.020], 2 −0.198 [−0.261, −0.143], 3 −0.070 [−0.115, −0.025]
  - P1 거짓, P2 거짓(e25 그룹 1 +0.004 [−0.015, +0.024], 그룹 2 −0.193 [−0.256, −0.133])
  - 그룹 최소(그룹 2) online/frozen: e25 0.281/0.474, e50 0.238/0.411, final 0.213/0.411; coverage 차이 ≤ 1.3%p; student 정확도 그룹 2 final −0.228 [−0.293, −0.168]
- 판정/해석: "두 소수 그룹 모두" 조건 불성립. 그룹 2에서만 online attention이 훨씬 나쁜 teacher 입력이고 e25에 이미 있다. 약한 증거.

###### RESULTS.md L73 — 2026-11-03 라운드 288 — H-A41 — 분석: 방법별 KD 목표 정확도  [부정]
- Waterbirds val, K=29 final 다섯 방법 × seed 1·2·3, 학습 없음, 사전 등록 eea5744
- analysis id: analysis_wb_method_targets_1103_210529_5746
- 숫자:
  - 그룹 최소 정확도(그룹 2): rollout 0.582, v0 0.576, v1 0.494, teacher_topk 0.436, maskedkd 0.211; student WGA v0 72.68 > teacher_topk 64.41 > v1 62.40 > rollout 62.16 > maskedkd 38.59
  - P1 거짓: Spearman 0.30 (< 0.9); teacher_topk 그룹 1 0.605; −(그룹 최대 KL) 순위 상관 0.60
  - P2 거짓: v0 − teacher_topk 그룹 1 +0.123 [+0.083, +0.164], 그룹 2 +0.140 [+0.065, +0.218]; coverage teacher_topk ≈0.23, v0 ≈0.22, rollout ≈0.20; salign 그룹 1 +0.102 [+0.095, +0.109], 그룹 2 +0.125 [+0.112, +0.137]
- 판정/해석: keep-only 가린 teacher 정확도만으로는 게이트 1 WGA 순서를 설명하지 못한다. 다섯 점, 약한 증거.

###### RESULTS.md L74 — 2026-11-03 라운드 287 — H-A37 (K=12 기록) — Waterbirds trustfilt(v0)@12  [긍정]
- Waterbirds, final, K=12, seed 1·2·3, val WGA / acc
- run·숫자: v0@12 = waterbirds_final_trustfilt_k12_s1_1103_171135_cb3a 61.65 / 90.16, waterbirds_final_trustfilt_k12_s2_1103_171139_aea5 62.41 / 89.57, waterbirds_final_trustfilt_k12_s3_1103_171144_fdb5 66.17 / 90.41 → WGA 63.41, 10.43 GFLOPs/img
  - WGA: v0 − rollout@12 +9.77/+10.53/+17.30 → +12.53 [+2.23, +22.83]; v0 − v1@12 +21.80/+13.54/+20.31 → +18.55 [+7.61, +29.49]; v0 − teacher_topk@12 +4.51/+7.52/+5.27 → +5.77 [+1.88, +9.66]; v0 − maskedkd@12 +40.60/+39.10/+43.61 → +41.10 [+35.40, +46.81]
  - clean acc: v0 − rollout +1.95 [−0.76, +4.65]; v0 − v1 +2.11 [+0.19, +4.04]; v0 − teacher_topk +1.25 [+0.89, +1.61]; v0 − maskedkd +5.84 [+4.74, +6.93]
  - 비용: v0 10.43, rollout·maskedkd 10.08·10.07 (1.035배), v1·teacher_topk 10.43·10.44
- 판정/해석: K=29와 같은 방향(v0가 같은 비용 teacher_topk·v1보다 WGA·acc 모두 높음). 판정 아닌 기록, 감사 전. lateroll 없어 필터 몫 분리 불가.

###### RESULTS.md L75 — 2026-11-03 라운드 285 — H-A37 (K=12 기록) — Waterbirds v1@12  [부정]
- Waterbirds, final, K=12, seed 1·2·3, val WGA / acc
- run·숫자:
  - v1@12: waterbirds_final_trustmask_v1_k12_s1_1103_171059_cd8d 39.85 / 87.41, waterbirds_final_trustmask_v1_k12_s2_1103_171104_150e 48.87 / 88.32, waterbirds_final_trustmask_v1_k12_s3_1103_171109_331a 45.86 / 88.07 → WGA 44.86, 10.43 GFLOPs/img
  - maskedkd@12: final_maskedkd_k12_s1_1030_201811_e49a 21.05, final_maskedkd_k12_s2_1030_212126_ad00 23.31, final_maskedkd_k12_s3_1030_220958_cc4e 22.56
  - rollout@12: final_rollout_k12_s1_1030_201811_6293 51.88, final_rollout_k12_s2_1030_212126_33d1 51.88, final_rollout_k12_s3_1030_220958_d961 48.87
  - WGA: v1 − teacher_topk@12 −17.29/−6.02/−15.04 → −12.78 [−27.60, +2.03]; v1 − maskedkd@12 +22.55 [+14.00, +31.10]; v1 − rollout@12 −6.02 [−18.95, +6.92]; teacher_topk − rollout@12 +6.77 [−4.90, +18.43]
  - clean acc: v1 − teacher_topk −0.86 [−2.55, +0.83]; v1 − maskedkd +3.73 [+2.66, +4.79]; v1 − rollout −0.17 [−2.50, +2.17]
- 판정/해석: K=12에서도 MaskedKD만 크게 무너지고(22.3), v1 신뢰 가중치가 rollout·teacher_topk 위에 더하는 것은 보이지 않는다. 기록, 판정 아님.

###### RESULTS.md L76 — 2026-11-03 라운드 286 — H-A40 — 분석: 되먹임 스냅샷 (maskedkd vs v1)  [중립]
- Waterbirds val(그룹 n 467/466/133/133), maskedkd@29·v1@29 seed 1·2·3, e25·e50·final, 학습 없음, 사전 등록 24e1b3c
- analysis id: analysis_wb_feedback_snapshots_1103_202250_390b
- 숫자:
  - P1 참: final maskedkd − v1 가린 teacher 정확도 그룹 1 −0.069 [−0.094, −0.044], 그룹 2 −0.281 [−0.353, −0.211], 그룹 3 −0.175 [−0.238, −0.113], 그룹 0 +0.007 [−0.004, +0.019]; 그룹 최소 maskedkd 0.213 vs v1 0.494 (e25 0.281 vs 0.541); KL 차이 그룹 2 +0.746 [+0.550, +0.953]
  - P2 거짓: coverage 차이 그룹 1 −0.0001 [−0.0013, +0.0011], 그룹 2 −0.0064 [−0.0093, −0.0036]; coverage ≈ 0.17~0.18
  - P3 거짓: −0.005 [−0.026, +0.017]; e25 그룹 2 차이 −0.261 [−0.328, −0.196]
  - student 그룹 2 정확도 maskedkd 0.386 vs v1 0.624
- 판정/해석: MaskedKD 목표는 그룹 2에서 대부분 틀리고(21%), 차이는 e25 전에 생겨 커지지 않는다. coverage가 아니라 "어떤 토큰을 덮나"의 차이. (중립 이유: P1 참·P2·P3 거짓)

###### RESULTS.md L77 — 2026-11-03 라운드 286 — H-A37 (기록) — Waterbirds trustfilt(v0)@29  [긍정]
- Waterbirds, final, K=29, seed 1·2·3, val WGA / acc
- run·숫자:
  - v0: waterbirds_final_trustfilt_k29_s1_1103_171121_24be 72.18 / 91.49, waterbirds_final_trustfilt_k29_s2_1103_171126_b33d 72.18 / 90.41, waterbirds_final_trustfilt_k29_s3_1103_171130_db65 73.68 / 90.91 → WGA 72.68, 13.35 GFLOPs/img
  - Full@196: final_full_k196_s1_1030_201811_b764 66.92, final_full_k196_s2_1030_212126_a1dc 67.67, final_full_k196_s3_1030_220958_8d7e 67.67, 42.77 GFLOPs/img (Full WGA 67.42)
  - WGA: v0 − rollout +9.02/+12.78/+9.77 → +10.52 [+5.58, +15.47]; v0 − v1 +10.53/+11.28/+9.02 → +10.28 [+7.42, +13.14]; v0 − teacher_topk +7.52/+8.27/+9.02 → +8.27 [+6.41, +10.13]; v0 − maskedkd +34.09 [+31.92, +36.25]; v0 − Full +5.26/+4.51/+6.01 → +5.26 [+3.40, +7.12]
  - clean acc: v0 − rollout +1.36 [+0.41, +2.32]; v0 − v1 +0.33 [−1.77, +2.44]; v0 − teacher_topk +1.22 [+0.08, +2.36]; v0 − maskedkd +3.20 [+0.91, +5.48]; v0 − Full −0.22 [−1.27, +0.82]; 비용 0.31배
- 판정/해석: v0가 같은 비용 rollout·teacher_topk·v1보다 WGA 높음. QUEUE 01:40 근거 문장과 반대 방향. H-A37 판정(P1)은 바뀌지 않음. Full WGA 67.42는 QUEUE 노트 74.0(5 seed)과 다름. 판정 아닌 기록, 감사 전.

###### RESULTS.md L78 — 2026-11-03 라운드 285 — H-A37 (기록) — v0@29 seed 1  [중립]
- Waterbirds, final, K=29, seed 1
- run·숫자: waterbirds_final_trustfilt_k29_s1_1103_171121_24be WGA 72.18 / acc 91.49 (13.35 GFLOPs/img); seed 1 짝: v0 − rollout +9.02, v0 − v1 +10.53, v0 − teacher_topk +7.52
- 판정/해석: 방향만, s2·s3 실행 중. (중립 이유: seed 1개 기록)

###### RESULTS.md L79 — 2026-11-03 라운드 284 — H-A37 (K=12 기록) — teacher_topk@12  [중립]
- Waterbirds, final, K=12, seed 1·2·3
- run·숫자: waterbirds_final_teacher_topk_k12_s1_1103_171046_0a7d 57.14 / 88.74, waterbirds_final_teacher_topk_k12_s2_1103_171051_3651 54.89 / 88.41, waterbirds_final_teacher_topk_k12_s3_1103_171055_5959 60.90 / 89.24 → WGA 57.64, 10.44 GFLOPs/img
- 판정/해석: v1@12와 짝 차이는 나중에 기록만. (중립 이유: 기록)

###### RESULTS.md L80 — 2026-11-03 라운드 283 — H-A38 — Waterbirds 게이트 3 (online vs frozen maskedkd)  [긍정]
- Waterbirds, final, K=29, seed 1·2·3, 주 지표 val WGA, 사전 등록 12c8069
- run·숫자:

| arm | s1 | s2 | s3 | 평균 | GFLOPs/img |
|---|---|---|---|---|---|
| maskedkd_frozen | waterbirds_final_maskedkd_frozen_k29_s1_1103_171021_f885 58.65 | waterbirds_final_maskedkd_frozen_k29_s2_1103_171026_2b13 61.65 | waterbirds_final_maskedkd_frozen_k29_s3_1103_171031_b65e 63.91 | 61.40 | 15.36 (selector 2.36) |
| online maskedkd | waterbirds_final_maskedkd_k29_s1_1031_201502_4be8 37.59 | waterbirds_final_maskedkd_k29_s2_1103_170931_92bd 37.59 | waterbirds_final_maskedkd_k29_s3_1103_170935_907a 40.60 | 기록 없음 (L81에 38.59) | 12.99 |

  - online − frozen WGA = −21.06/−24.06/−23.31 → −22.81, sd 1.561, se 0.901 → [−26.69, −18.93]
  - 기록: frozen − rollout WGA −4.51/+2.25/0.00 → −0.75 [−9.30, +7.80]; clean acc online − frozen −1.39 [−2.85, +0.07], frozen − rollout −0.44 [−0.92, +0.03]
- 판정/해석: CI 상한 < 0 → "고리" 성립(학습 중 student 마지막 층 attention을 따라가면 소수 그룹이 무너지고, step-0 고정이면 안 무너진다). frozen 비용 1.18배(기제 시험). 감사 전.

###### RESULTS.md L81 — 2026-11-03 라운드 281 — H-A37 — Waterbirds 게이트 1 판정  [부정]
- Waterbirds, final, K=29, seed 1·2·3, 주 지표 val WGA, 사전 등록 12c8069
- run·숫자:

| arm | s1 | s2 | s3 | 평균 | GFLOPs/img |
|---|---|---|---|---|---|
| trustmask_v1 | waterbirds_final_trustmask_v1_k29_s1_1103_170855_2e3c 61.65 | waterbirds_final_trustmask_v1_k29_s2_1103_170951_279c 60.90 | waterbirds_final_trustmask_v1_k29_s3_1103_170956_fdca 64.66 | 62.40 | 13.35 |
| teacher_topk | waterbirds_final_teacher_topk_k29_s1_1103_170914_f015 64.66 | waterbirds_final_teacher_topk_k29_s2_1103_170918_4535 63.91 | waterbirds_final_teacher_topk_k29_s3_1103_170923_d12a 64.66 | 64.41 | 13.36 |
| maskedkd | waterbirds_final_maskedkd_k29_s1_1031_201502_4be8 37.59 | waterbirds_final_maskedkd_k29_s2_1103_170931_92bd 37.59 | waterbirds_final_maskedkd_k29_s3_1103_170935_907a 40.60 | 38.59 | 12.99 |
| rollout | waterbirds_final_rollout_k29_s1_1031_201502_e135 63.16 | waterbirds_final_rollout_k29_s2_1103_170940_2b72 59.40 | waterbirds_final_rollout_k29_s3_1103_170944_dd2c 63.91 | 62.16 | 12.99 |

  - P1 v1 − teacher_topk = −3.01/−3.01/0.00 → −2.01 [−6.32, +2.31] → 불성립
  - P2 v1 − maskedkd = +24.06/+23.31/+24.06 → +23.81 [+22.73, +24.89] → 성립 (라운드 282 정정: 상한 +24.88 → +24.89)
  - 기록: v1 − rollout −1.51/+1.50/+0.75 → +0.25 [−3.65, +4.14]; teacher_topk − rollout +2.25 [−2.69, +7.20]
  - clean acc: v1 − teacher_topk +0.89 [−0.29, +2.07]; v1 − maskedkd +2.86 [+2.27, +3.46]; v1 − rollout +1.03 [−0.47, +2.53]
- 판정/해석: P1 불성립 → 등록 문구 "teacher가 고르는 뻔한 수정도 된다 → 노벨티 없음"(라운드 283 정정: 뜻은 "v1 우위가 보이지 않는다"뿐, 차이는 불확실). "처방은 rollout이지 신뢰 가중치가 아니다." MaskedKD 소수 그룹 붕괴(38.6)는 실재하지만 다른 선택이면 약 62~64로 회복. 감사 전(감사 11-03 18:49·18:56 지적 반영). (주 판정 P1 부정, P2는 긍정)

###### RESULTS.md L82 — 2026-11-03 라운드 249 — H-A28 (v1 쪽) — Aircraft trustmask_v1@29  [중립]
- Aircraft, final, K=29, seed 1·2·3, 사전 등록 640cbec, `stage2_explore`
- run·숫자: aircraft_final_trustmask_v1_k29_s1_1103_083809_92a4 66.71, aircraft_final_trustmask_v1_k29_s2_1103_083818_f341 67.86, aircraft_final_trustmask_v1_k29_s3_1103_083822_5bcd 66.57 → 67.05 (13.35 GFLOPs/img)
  - R1 v1 − maskedkd@29 +1.76 [−2.50, +6.03]; R2 v1 − lateroll@29 +0.76 [−2.54, +4.06]; R3 v1 − trustfilt@29 +1.48 [−1.09, +4.04]; 맥락 v1 − rollout@29 +0.62 [−1.17, +2.41]
- 판정/해석: "높은 경향, 차이는 불확실" → v1은 잠정 기준(확정 아님). R4는 ent_weight 뒤. 감사 전, 주장 아님. (중립 이유: 차이 불확실)

###### RESULTS.md L83 — 2026-11-03 라운드 249 — H-A25 (teacher_topk 쪽, Q2·Q4) — Aircraft teacher_topk@29  [부정]
- Aircraft, final, K=29, seed 1·2·3, 사전 등록 65bbc2f
- run·숫자: aircraft_final_teacher_topk_k29_s1_1103_074554_cd8b 65.57, aircraft_final_teacher_topk_k29_s2_1103_074559_69a5 66.29, aircraft_final_teacher_topk_k29_s3_1103_074603_470b 64.57 → 65.48 (13.36 GFLOPs/img)
  - Q2 trustfilt − teacher_topk@29 +0.10 [−1.69, +1.88]; Q4 teacher_topk − random@29 +2.24 [−0.72, +5.19]; 맥락 teacher_topk − maskedkd@29 +0.19 [−3.60, +3.99]
- 판정/해석: Q2 "높은 경향, 차이는 불확실"(예측 "CI 하한 > 0" 틀림). teacher_topk(65.48)·trustfilt(65.57)·MaskedKD(65.29) 구별 안 됨; rollout(66.43)·CE(66.43)가 점추정 높음. 감사 전.

###### RESULTS.md L84 — 2026-11-03 라운드 248 — H-A25 (trustfilt 쪽) — Aircraft trustfilt@29  [부정]
- Aircraft, final, K=29, seed 1·2·3, 사전 등록 65bbc2f, `stage2_explore`
- run·숫자: aircraft_final_trustfilt_k29_s1_1103_074527_357e 66.43, aircraft_final_trustfilt_k29_s2_1103_074535_db76 65.71, aircraft_final_trustfilt_k29_s3_1103_074540_2203 64.57 → 65.57 (13.35 GFLOPs/img; rollout 12.99의 ×1.027)
  - Q1 trustfilt − rollout@29 −0.86 [−1.92, +0.21]; Q3 trustfilt − lateroll@29 −0.71 [−3.62, +2.19]; trustfilt − maskedkd@29 +0.29 [−1.87, +2.44]; trustfilt − CE −0.86 [−3.76, +2.05]; teacher_topk s1 = 65.57
- 판정/해석: "Aircraft K=29에서 teacher 필터의 이득은 rollout 대비 보이지 않는다." 감사 전, 주장 아님.

###### RESULTS.md L85 — 2026-11-03 라운드 246 — H-A20 — Aircraft 이전 검증 (lateroll@29)  [부정]
- Aircraft, final, K=29, seed 1·2·3, 사전 등록 PROPOSALS H-A20 = QUEUE 08:50 4번 규칙
- run·숫자:
  - lateroll@29: aircraft_final_lateroll_k29_s1_1103_065756_f0d9 66.86, aircraft_final_lateroll_k29_s2_1103_065801_38e1 67.71, aircraft_final_lateroll_k29_s3_1103_065805_2130 64.29 → 66.29 (12.9898 GFLOPs/img, selector_sha 69541b27aca9, `stage2_untouched`)
  - maskedkd@29 66.71/64.43/64.71 → 65.29 (12.9878); rollout@29 66.86/66.57/65.86 → 66.43 (12.9921)
  - lateroll − maskedkd +0.14/+3.29/−0.43 → +1.00 [−3.97, +5.97]; lateroll − rollout 0.00/+1.14/−1.57 → −0.14 [−3.53, +3.24]
  - 등록 밖: lateroll − CE +0.86/+0.86/−2.14 → −0.14; lateroll − Full −1.43/−0.71/−3.14 → −1.76
- 판정/해석: rollout 대비 "CUB 특화" → lateroll의 rollout 대비 주장 범위를 CUB로 줄인다. maskedkd 대비 "경향은 같으나 불확실". 감사 전, 주장 아님.

###### RESULTS.md L86 — 2026-11-02 라운드 197 — H-C31 — CUB final K=49 판정  [부정]
- CUB, final, K=49(·29), seed 1·2·3
- 숫자: 평균 lateroll@49 82.17 (16.4464 GFLOPs/img), maskedkd@49 81.67 (16.4444), lateroll@29 81.39 (12.9900)
  - G1 lateroll@49 − maskedkd@49 +0.50 [−2.73, +3.73] (−0.33/+2.00/−0.17)
  - G2 lateroll@29 − maskedkd@49 −0.28 [−1.85, +1.29] (예측 ≥ 0 틀림)
  - G3 lateroll@49 − lateroll@29 +0.78 [−2.33, +3.89] (예측 |차이| ≤ 0.5 틀림)
  - seed 3 run: final_lateroll_k49_s3_1102_153530_c96e 82.33, final_maskedkd_k49_s3_1102_153530_68ef 82.50 (seed 1·2 run id 기록 없음)
- 판정/해석: "lateroll@29의 FLOPs 이득은 같은 비용의 maskedkd@49를 넘지 못한다", FLOPs 주장 없음. lateroll@29 대 maskedkd@29 +1.17은 같은 K에서만. 감사 전.

###### RESULTS.md L87 — 2026-11-02 라운드 199 — H-C31 기준선 seed 3 (기록)  [중립]
- CUB, final, K=49, seed 3
- run·숫자: rollout@49 83.00 (final_rollout_k49_s3_1102_153530_4395, 16.4487 GFLOPs/img); tome@49 80.50 (final_tome_k49_s3_1102_153530_f477, 14.4982, tome_r 46); seed 1·2·3 평균 rollout@49 82.11, tome@49 79.67; 같은 seed lateroll@49 82.33
- 판정/해석: 기록만. (중립 이유: 등록 밖 기록)

###### RESULTS.md L88 — 2026-11-02 라운드 200 — H-C31 기준선 seed 3 (기록)  [중립]
- CUB, final, K=49, seed 3
- run·숫자: grid@49 78.50 (final_grid_k49_s3_1102_153530_d0e5, 16.4594 GFLOPs/img); center@49 80.33 (final_center_k49_s3_1102_153530_7a3d, 16.4594); seed 1·2·3 평균 grid@49 78.06, center@49 79.67
- 판정/해석: 기록만.

###### RESULTS.md L89 — 2026-11-02 라운드 201 — H-C31 기준선 seed 3 마지막 (기록)  [중립]
- CUB, final, K=49, seed 3
- run·숫자: random@49 78.83 (final_random_k49_s3_1102_153530_ccb4, 16.4594 GFLOPs/img); seed 1·2·3 평균 78.33; lateroll@49 − random@49 +4.50·+3.50·+3.50 (평균 +3.83, [+2.40, +5.27])
- 판정/해석: 등록 G1~G3 밖 기술값. H-C31 run 21개 끝. K=12 lateroll final은 내지 않음(등록대로). (중립 이유: 등록 밖)

###### RESULTS.md L90 — 2026-11-03 라운드 234 — H-C32 — CUB final K=12 (곡선 기록)  [중립]
- CUB, final, K=12, seed 1·2·3
- run·숫자:
  - lateroll@12: final_lateroll_k12_s1_1102_225104_b47e 78.83, final_lateroll_k12_s2_1102_232847_70cb 78.67, final_lateroll_k12_s3_1102_235618_322a 78.83 → 78.78 (10.0753 GFLOPs/img, teacher 2.446)
  - maskedkd@12: final_maskedkd_k12_s1_1102_225104_7267 78.83, cub_final_maskedkd_k12_s2_1031_103004_2d8c 78.00, cub_final_maskedkd_k12_s3_1031_103017_3c57 78.00 → 78.28
  - rollout@12: final_rollout_k12_s1_1102_225104_31a8 78.83, cub_final_rollout_k12_s2_1031_102956_fadd 79.00, cub_final_rollout_k12_s3_1031_103013_2dcf 77.67 → 78.50
  - random@12: final_random_k12_s1_1102_225104_c1a9 76.83, cub_final_random_k12_s2_1031_103009_1917 76.00, final_random_k12_s3_1102_235618_869b 77.17 → 76.67; tome@12 79.83 (11.999, teacher 4.3568); center@12 76.17, grid@12 76.06 (10.0883)
  - E1 lateroll@12 78.78 < CE seed 1 81.00 맞음; E2 lateroll − maskedkd 0.00/+0.67/+0.83 → +0.50 [−0.60, +1.60]; E3 lateroll − rollout 0.00/−0.33/+1.17 → +0.28 [−1.68, +2.23]
- 판정/해석: "K=12면 lateroll도 CE 아래, 쓸 만한 예산 아래 경계는 K=12와 29 사이". E2·E3 차이는 불확실. 감사 전. (중립 이유: E1 참, E2·E3 불확실)

###### RESULTS.md L91 — 2026-11-03 라운드 236 — H-C33 — CUB CE final seed 1·2·3  [중립]
- CUB, final, CE(K=0), seed 1·2·3, 사전 등록 c7dbafc
- run·숫자: CE 81.00 (cub_final_ce_k0_s1_1030_153055_1256), 80.83 (final_ce_k0_s2_1103_013642_841b), 81.83 (final_ce_k0_s3_1103_013646_bb9a) → 81.22 (7.64 GFLOPs/img); Full KD 82.83/79.83/82.50 → 81.72
  - C1 Full − CE +1.83/−1.00/+0.67 → +0.50 [−3.04, +4.04] (screen seed 0·4·5·6·7은 +1.37)
  - C2 CE 81.22 > lateroll@12 78.78 맞음; lateroll@12 − CE −2.17/−2.17/−3.00 → −2.44 [−3.64, −1.25]
- 판정/해석: CUB final KD 이득은 seed 3개로 확인되지 않는다. 하네스 KD 이득 +0.72 → +0.50, 허용 오차 0.36 → 0.25 %p로 바뀌어 lateroll "허용 오차 안 최소 K"가 29 → 49(lateroll@29 81.39는 Full 81.72보다 0.33 낮음). maskedkd·rollout도 49. (중립 이유: 기술값, C1 불확실·C2 참)

###### RESULTS.md L92 — 2026-11-02 라운드 188–212 — Aircraft 게이트·H-A4·H-A5 (기록)  [중립]
- Aircraft, final, K=0·196·98·29·12·49, seed 1·2·3 (점진 기록)
- 게이트(라운드 188·191·192):

| arm | s1 | s2 | s3 | 평균 | GFLOPs/img |
|---|---|---|---|---|---|
| CE | aircraft_final_ce_k0_s1_1102_123044_6d5f 66.00 | aircraft_final_ce_k0_s2_1102_132227_80b7 66.86 | aircraft_final_ce_k0_s3_1102_132227_55cb 66.43 | 66.43 | 7.64 / 7.6421 |
| Full KD | aircraft_final_full_k196_s1_1102_123044_ed5d 68.29 | aircraft_final_full_k196_s2_1102_132227_123b 68.43 | aircraft_final_full_k196_s3_1102_132227_69cc 67.43 | 68.05 | 42.77 / 42.7684 |
| MaskedKD@98 | aircraft_final_maskedkd_k98_s1_1102_123044_bd9b 67.14 | aircraft_final_maskedkd_k98_s2_1102_132227_2f10 68.14 | aircraft_final_maskedkd_k98_s3_1102_132227_c979 67.00 | 67.43 | 25.0369 |

  - seed 1: Full − CE +2.29, MaskedKD@98 − Full −1.15 (Waterbirds 게이트 90.33 vs 91.33, −1.00과 같은 방향); seed 1·2 평균 CE 66.43, Full 68.36, MaskedKD@98 67.64
  - 3-seed: Full − CE +2.29/+1.57/+1.00 → +1.62 [+0.02, +3.22]; MaskedKD@98 − Full −1.14/−0.29/−0.43 → −0.62 [−1.76, +0.52]; MaskedKD@98 − CE +1.14/+1.29/+0.57 → +1.00 [+0.06, +1.94]; 허용 오차 0.81 %p
- K=29·12 기준선 seed 1(라운드 191·193–198):
  - MaskedKD@29 aircraft_final_maskedkd_k29_s1_1102_132227_6542 66.71 (12.9878); rollout@29 aircraft_final_rollout_k29_s1_1102_132227_c3d7 66.86 (12.9921); ToMe@29 aircraft_final_tome_k29_s1_1102_132227_ccc7 66.00 (11.9988); random@29 aircraft_final_random_k29_s1_1102_132227_7454 64.29 (13.0027)
  - MaskedKD@12 aircraft_final_maskedkd_k12_s1_1102_132227_f01c 62.43 (10.0731, teacher 2.4459); random@12 aircraft_final_random_k12_s1_1102_132227_c818 64.14 (10.0880); rollout@12 aircraft_final_rollout_k12_s1_1102_132227_d6d1 62.43 (10.0774, selector 0.1682); ToMe@12 aircraft_final_tome_k12_s1_1102_132227_991f 65.57 (11.9988, teacher 4.3567, tome_r 98); oracle@12 aircraft_final_oracle_k12_s1_1102_132227_86cd 63.71 (총 45.2143, selector 35.1263)
- H-A4(라운드 206–209): MaskedKD@29 s2 aircraft_final_maskedkd_k29_s2_1102_180321_52e2 64.43, s3 aircraft_final_maskedkd_k29_s3_1102_180336_347e 64.71; ToMe@29 s2 aircraft_final_tome_k29_s2_1102_180330_3c69 66.57, s3 aircraft_final_tome_k29_s3_1102_180345_552f 66.00; rollout@29 s2 aircraft_final_rollout_k29_s2_1102_180325_20b6 66.57, s3 aircraft_final_rollout_k29_s3_1102_180341_8606 65.86
  - 3-seed 평균: CE 66.43, Full 68.05, MaskedKD@29 65.28, rollout@29 66.43, ToMe@29 66.19; MaskedKD@29 − CE +0.71/−2.43/−1.72 → −1.15 [−5.24, +2.94]
- H-A5(라운드 212): MaskedKD@49 s1 aircraft_final_maskedkd_k49_s1_1102_193509_429e 68.43, s2 aircraft_final_maskedkd_k49_s2_1102_193516_9d71 67.43, s3 aircraft_final_maskedkd_k49_s3_1102_193521_573d 65.00 → 66.95 (16.4442, teacher 8.817)
  - M1 맞음(65.29와 67.43 사이); M2 MaskedKD@49 − CE +2.43/+0.57/−1.43 → +0.52 [−4.27, +5.32]; 참고 − Full −1.10 [−4.30, +2.11], − MaskedKD@29 +1.67 [−1.71, +5.04], − MaskedKD@98 −0.48 [−4.59, +3.64]
- 판정/해석: KD 이득(+1.62)은 KD 조건(+1.0)을 넘음. MaskedKD@98은 Full − 0.5 조건 평균 미달이나 차이 불확실. H-A4·H-A5 판정 없음. (중립 이유: 기록·기술값)

###### RESULTS.md L93 — 2026-10-31 라운드 47 — (주의) — seed 독립성  [중립]
- 숫자 없음.
- 내용: suffdisc@12 final seed 1·2·3은 승격에 쓴 screen seed 1·2·3과 같은 seed(harness/train.py가 tier 무관 같은 seed) → 선택과 독립 재현 아님(03:57 감사 지적). 독립 재현은 seed 4·5·6 screen(H-W30)으로. 그 전까지 이 절 숫자는 주장에 쓰지 않음.

###### RESULTS.md L94 — 2026-11-03 라운드 240 — H-A22 — Aircraft final K=12 하네스 기준선  [중립]
- Aircraft, final, K=12, seed 1·2·3, 사전 등록 cc72a20
- run·숫자:
  - CE 66.43 (7.64)
  - maskedkd@12: aircraft_final_maskedkd_k12_s1_1102_132227_f01c 62.43, aircraft_final_maskedkd_k12_s2_1103_024925_555b 63.00, aircraft_final_maskedkd_k12_s3_1103_024931_458c 62.43 → 62.62 (10.0731)
  - rollout@12: aircraft_final_rollout_k12_s1_1102_132227_d6d1 62.43, aircraft_final_rollout_k12_s2_1103_024944_52f8 63.14, aircraft_final_rollout_k12_s3_1103_024948_a6c2 62.29 → 62.62 (10.0774)
  - random@12: aircraft_final_random_k12_s1_1102_132227_c818 64.14, aircraft_final_random_k12_s2_1103_024935_e173 63.43, aircraft_final_random_k12_s3_1103_024939_6b93 61.86 → 63.14 (10.0880)
  - Q1 maskedkd@12 − CE −3.57/−3.86/−4.00 → −3.81 [−4.35, −3.27] 참; Q2 rollout@12 − CE −3.57/−3.71/−4.14 → −3.81 [−4.55, −3.07] 참; Q3 random@12 − CE −1.86/−3.43/−4.57 → −3.29 [−6.67, +0.10] 참(CI 0 포함); Q4 random@12 − maskedkd@12 +1.71/+0.43/−0.57 → +0.52 [−2.32, +3.37]
- 판정/해석: "Aircraft K=12의 가린 teacher KD는 CE보다 나쁘다"(약 3.8 %p 낮고 2.4 GFLOPs/img 더 듦). 감사 전. (중립 이유: 예측은 참이지만 내용은 KD가 CE보다 나쁘다는 하네스 기준선 기술)

###### RESULTS.md L95 — 2026-11-03 라운드 242 — H-A23 — Aircraft final K=29 하네스 기준선  [긍정]
- Aircraft, final, K=29, seed 1·2·3, 사전 등록 0776854
- run·숫자:
  - random@29: aircraft_final_random_k29_s1_1102_132227_7454 64.29, aircraft_final_random_k29_s2_1103_042255_db43 62.71, aircraft_final_random_k29_s3_1103_042259_2272 62.71 → 63.24 (13.0027)
  - rollout@29: aircraft_final_rollout_k29_s1_1102_132227_c3d7 66.86, aircraft_final_rollout_k29_s2_1102_180325_20b6 66.57, aircraft_final_rollout_k29_s3_1102_180341_8606 65.86 → 66.43 (12.9921)
  - maskedkd@29: aircraft_final_maskedkd_k29_s1_1102_132227_6542 66.71, aircraft_final_maskedkd_k29_s2_1102_180321_52e2 64.43, aircraft_final_maskedkd_k29_s3_1102_180336_347e 64.71 → 65.29 (12.9878); CE 66.43 (7.6421)
  - Q1 rollout − random +2.57/+3.86/+3.14 → +3.19 [+1.59, +4.79] 참; Q2 maskedkd − random +2.43/+1.71/+2.00 → +2.05 [+1.15, +2.94] 참; Q3 random − CE −1.71/−4.14/−3.71 → −3.19 [−6.41, +0.03] 참(CI 0 포함)
- 판정/해석: "rollout 선택은 무작위보다 낫다." 단서: 같은 총비용에서 rollout@29 = CE 66.43, KD 이득은 보이지 않는다. 감사 전, 주장 아님.

###### RESULTS.md L96 — 2026-11-03 라운드 244 — H-A24 — Aircraft final K=49 하네스 기준선  [중립]
- Aircraft, final, K=49, seed 1·2·3, 사전 등록 5dc9c48
- run·숫자:
  - rollout@49: aircraft_final_rollout_k49_s1_1103_051925_1dd0 68.57, aircraft_final_rollout_k49_s2_1103_051932_f37d 68.71, aircraft_final_rollout_k49_s3_1103_051937_47c7 67.14 → 68.14 (16.4484)
  - random@49: aircraft_final_random_k49_s1_1103_051941_6b71 66.57, aircraft_final_random_k49_s2_1103_051945_0e0b 65.57, aircraft_final_random_k49_s3_1103_051949_322a 64.43 → 65.52 (16.4591)
  - maskedkd@49: aircraft_final_maskedkd_k49_s1_1102_193509_429e 68.43, aircraft_final_maskedkd_k49_s2_1102_193516_9d71 67.43, aircraft_final_maskedkd_k49_s3_1102_193521_573d 65.00 → 66.95 (16.4442); CE 66.43 (7.6421); Full 68.05 (42.7684)
  - Q1 rollout − CE +2.57/+1.86/+0.71 → +1.71 [−0.61, +4.04]; Q2 rollout − random +2.00/+3.14/+2.71 → +2.62 [+1.19, +4.05] 참; Q3 rollout − maskedkd +0.14/+1.29/+2.14 → +1.19 [−1.30, +3.68]; 등록 밖 random − CE −0.90 [−4.20, +2.39]
- 판정/해석: "rollout KD는 CE보다 높은 경향, 차이는 불확실." rollout@49(68.14) ≈ Full(68.05) 점추정(비용 16.45 vs 42.77, 등록 안 함). (중립 이유: Q1 불확실·Q2 참)

###### RESULTS.md L97 — 2026-10-31 라운드 49 — H-W30 — suffdisc@12 재현 (seed 4·5·6)  [긍정]
- Waterbirds, screen, K=12, seed 4·5·6, acc / WGA
- run·숫자:

| seed | suffdisc@12 | maskedkd@12 | 차이 acc / WGA |
|---|---|---|---|
| s4 | screen_suffdisc_k12_s4_1031_040422_fa2a 89.99/57.89 | screen_maskedkd_k12_s4_1031_040431_c049 84.49/20.30 | +5.50 / +37.59 |
| s5 | screen_suffdisc_k12_s5_1031_040435_4e00 90.16/64.66 | screen_maskedkd_k12_s5_1031_040439_3cc2 84.74/18.80 | +5.42 / +45.86 |
| s6 | screen_suffdisc_k12_s6_1031_040444_bb51 88.91/58.65 | screen_maskedkd_k12_s6_1031_040448_eb48 84.74/23.31 | +4.17 / +35.34 |

  - 평균 +5.03 / +39.60
- 판정/해석: 미리 정한 규칙 통과 → maskedkd 대비 우위가 선택과 독립인 seed에서도 재현(감사 전).

###### RESULTS.md L98 — 2026-10-31 라운드 50 — H-W31 (rollout 쪽)  [긍정]
- Waterbirds, screen, K=12, seed 4·5·6
- run·숫자: rollout@12 s4 screen_rollout_k12_s4_1031_051050_86f8 88.66/48.12 (차이 +1.33 / +9.77), s5 screen_rollout_k12_s5_1031_051059_49f9 87.16/54.89 (+3.00 / +9.77), s6 screen_rollout_k12_s6_1031_051103_40bf 88.07/46.62 (+0.83 / +12.03) → 평균 +1.72 / +10.52; center s4 screen_center_k12_s4_1031_051107_b568 88.41/54.14 (+1.58 / +3.75)
- 판정/해석: H-W31 규칙(3 seed WGA 양수, WGA 평균 ≥ +2.45, acc 평균 ≥ −0.76) 통과 → "rollout 대비 재현"(감사 전). acc +1.72는 작고 s6 +0.83은 threshold 근처.

###### RESULTS.md L99 — 2026-10-31 라운드 51 — H-W31 (center 쪽)  [긍정]
- Waterbirds, screen, K=12, seed 4·5·6
- run·숫자: center@12 s4 screen_center_k12_s4_1031_051107_b568 88.41/54.14 (+1.58 / +3.75), s5 screen_center_k12_s5_1031_051111_594a 89.16/56.39 (+1.00 / +8.27), s6 screen_center_k12_s6_1031_051116_3b33 88.16/54.89 (+0.75 / +3.76) → 평균 +1.11 / +5.26; tome s4 screen_tome_k12_s4_1031_051120_5c90 89.41/48.87 (+0.58 / +9.02), s5 screen_tome_k12_s5_1031_051124_f881 90.58/51.88 (−0.42 / +12.78)
- 판정/해석: "center 대비 재현"(감사 전). s4·s6 WGA 차이는 threshold 2.45를 조금 넘음. tome은 s6 대기.

###### RESULTS.md L100 — 2026-10-31 라운드 52 — H-W31 (tome·grid 쪽)  [긍정]
- Waterbirds, screen, K=12, seed 4·5·6
- run·숫자: tome s6 screen_tome_k12_s6_1031_054505_d130 89.32/48.87 (−0.42 / +9.78) → tome 3 seed 평균 acc −0.08, WGA +10.53; 비용 tome 11.9985, suffdisc 15.0222 GFLOPs/img
  - grid s4 screen_grid_k12_s4_1031_054509_b45f 84.07/36.84 (+5.92 / +21.05), s5 screen_grid_k12_s5_1031_060856_ae60 85.07/36.09 (+5.09 / +28.57), s6 screen_grid_k12_s6_1031_060900_c468 84.49/34.59 (+4.42 / +24.06) → 평균 +5.14 / +24.56
- 판정/해석: "tome 대비 재현"(WGA만; acc 차이 불확실), "grid 대비 재현"(감사 전).

###### RESULTS.md L101 — 2026-10-31 라운드 53 — H-W31 (random 쪽, H-W31 끝)  [긍정]
- Waterbirds, screen, K=12, seed 4·5·6
- run·숫자: random@12 s4 screen_random_k12_s4_1031_060904_b8db 83.24/32.33 (+6.76 / +25.56), s5 screen_random_k12_s5_1031_061741_3967 85.82/35.34 (+4.34 / +29.32), s6 screen_random_k12_s6_1031_061745_8dca 83.90/31.58 (+5.00 / +27.07) → 평균 +5.37 / +27.32; 비용 suffdisc 15.02, random 10.09 GFLOPs/img
- 판정/해석: "random 대비 재현". 새 seed 4~6에서 CLAIM_REFS 6개(maskedkd·rollout·tome·grid·center·random) 모두 재현(감사 전). 정확도 불확실은 tome(−0.08), rollout(+1.72)·center(+1.11)는 작음.

###### RESULTS.md L102 — 2026-10-31 라운드 55–57 — H-W32 — 같은 비용 비교  [중립]
- Waterbirds, screen, suffdisc@12 (15.0222 GFLOPs/img) vs maskedkd@49 (16.4439)·center@49 (16.4588), seed 4·5·6
- run·숫자:
  - maskedkd@49: s4 screen_maskedkd_k49_s4_1031_064030_4c7b 87.99/48.12 (+2.00 / +9.77), s5 screen_maskedkd_k49_s5_1031_064034_443d 89.07/51.88 (+1.09 / +12.78), s6 screen_maskedkd_k49_s6_1031_064039_1864 89.24/50.38 (−0.33 / +8.27) → 평균 +0.92 / +10.27
  - center@49: s4 screen_center_k49_s4_1031_064043_463c 90.91/64.66 (suffdisc s4 89.99/57.89 대비 −0.92 / −6.77), s5 screen_center_k49_s5_1031_064047_c731 90.91/69.92 (suffdisc s5 screen_suffdisc_k12_s5_1031_040435_4e00 90.16/64.66 대비 −0.75 / −5.26), s6 screen_center_k49_s6_1031_064052_a909 90.49/62.41 (suffdisc s6 screen_suffdisc_k12_s6_1031_040444_bb51 88.91/58.65 대비 −1.58 / −3.76) → center 쪽 평균 −1.08 / −5.26
- 판정/해석: maskedkd 대비 "같은 비용 이하에서 우위", center 대비 "같은 비용 우위 없음"(3 seed 모두 center@49가 앞섬). "비용 ×1.49" caveat 유지. 감사 전. (중립 이유: maskedkd 대비 긍정, center 대비 부정)

###### RESULTS.md L103 — 2026-10-31 라운드 38 — suffdisc@12 final seed 1·2·3  [긍정]
- Waterbirds, final, K=12, seed 1·2·3, acc / WGA
- run·숫자: final_suffdisc_k12_s1_1031_002441_5d86 90.08/65.41, final_suffdisc_k12_s2_1031_002448_664e 89.66/60.90, final_suffdisc_k12_s3_1031_002453_9ebe 89.16/60.90 → 89.63±0.46 / 62.40±2.60
  - Core comparison WGA: maskedkd +40.10, rollout +11.53, tome +11.53, grid +27.06, center +8.77, random +25.06 (모두 CI 0 밖, WIN)
  - 정확도: maskedkd +5.42, grid +6.53, random +5.78 WIN; rollout +1.53, tome −0.33, center +0.95 n.s.
  - full@196 대비 −1.53/−5.02 n.s.(평균이 허용 오차 밖); 비용 15.02 GFLOPs/img(maskedkd 1.49배)
  - gradroll@12 final 3-seed 87.99/59.15 (center·rollout·tome 대비 n.s., full 대비 정확도 −3.17 LOSS)
- 판정/해석: 같은 K에서 CLAIM_REFS를 모두 채운 첫 방법(WGA 기준). 정확도 비열등성은 입증 안 됨(감사 01:27 지적). L93 주의: seed가 선택과 독립 아님. 감사 이력은 L4 참조(확정 안 됨).

---

#### TrustMask 버전 — L105 (QUEUE 2026-11-03 17:25, Aircraft final K=29 seed 1·2·3, `stage2_explore`, 감사 전)
- 기준: 같은 seed maskedkd@29 (65.29, 12.99 GFLOPs/img). 맥락: rollout@29 66.43, lateroll@29 66.29, CE 66.43, Full@196 68.05 (`RESULTS.md L106`).

###### RESULTS.md L110 — 2026-11-03 — H-A25 (H-C14 소스) — v0 = trustfilt (표 행)  [중립]
- Aircraft, final, K=29, seed 1·2·3
- 숫자: 66.43/65.71/64.57 → 65.57, 13.35 GFLOPs/img (run id는 L84 참조); − maskedkd@29 +0.29 [−1.87, +2.44]; 부모 lateroll 대비 −0.71 [−3.62, +2.19]; rollout 대비 −0.86 [−1.92, +0.21]
- 판정: 차이는 불확실, rollout에 지는 쪽. 기준점. (중립 이유: 차이 불확실)

###### RESULTS.md L111 — 2026-11-03 — H-A27 → H-A28 (+H-A30) — v1 = trustmask_v1 (표 행)  [중립]
- Aircraft, final, K=29, seed 1·2·3
- 바꾼 것: teacher 지도를 토큰 필터 → 이미지별 신뢰 가중치 kd_weight(남긴 토큰 안 teacher 지도 질량 / 배치 평균), 토큰은 lateroll. 근거 H-A26(필터가 충실도↓), H-A27(cov가 충실도를 약하게 예측, ρ −0.18)
- 숫자: 66.71/67.86/66.57 → 67.05, 13.35 GFLOPs/img (run id는 L82 참조); − maskedkd@29 +1.76 [−2.50, +6.03]; v0 대비 +1.48 [−1.09, +4.04]; lateroll 대비 +0.76 [−2.54, +4.06] (seed 3이 대부분); rollout 대비 +0.62 [−1.17, +2.41]; R4 vs ent_weight@29(66.48) +0.57 [−1.91, +3.06]
- 판정: 높은 경향, 차이는 불확실 → 잠정 기준(확정 아님). CUB(H-A30)도 CI 0 포함 → QUEUE 18:40 채택 기준 미충족, 채택 아님. (중립 이유: 잠정 기준 유지, 채택 아님)

###### RESULTS.md L112 — 2026-11-03 — H-A31 — v2 = trustmask_v2 (표 행, Aircraft 미완료)  [중립]
- Aircraft, final, K=29, seed 1·2만 (s3·v2r·rand_alloc은 사람이 대기열에서 지움)
- 바꾼 것: v1 + 이미지별 토큰 수(캐시 teacher 지도 엔트로피 배치 순위 셋 → 2/3·1·4/3 K, `allocate`, kmin 1). 대조 v2r(무작위 셋), rand_alloc
- 숫자: aircraft_final_trustmask_v2_k29_s1_1103_095851_4cd0 66.00, aircraft_final_trustmask_v2_k29_s2_1103_095900_c4a8 67.71; 13.35 GFLOPs/img; − maskedkd n=2 +1.29 [−24.13, +26.70]; v1 대비 n=2 −0.43 [−4.06, +3.20]
- 판정: Aircraft 쪽 "미실행"(QUEUE 23:30) → 판정 안 함, 기록용. (중립 이유: 미실행)

###### RESULTS.md L114 — 2026-11-03 — H-A30 — CUB final K=29 v1  [부정]
- CUB, final, K=29, seed 1·2·3, harness.compare
- run·숫자:
  - v1: final_trustmask_v1_k29_s1_1103_095834_2518 81.50, final_trustmask_v1_k29_s2_1103_095842_a161 81.00, final_trustmask_v1_k29_s3_1103_095847_3c94 81.33 → 81.28, 13.34 GFLOPs/img (maskedkd 12.99, 비율 1.027)
  - v0(trustfilt@29): final_trustfilt_k29_s1_1103_095835_0073 80.67, final_trustfilt_k29_s2_1103_095842_42fd 80.83, final_trustfilt_k29_s3_1103_095847_a7af 81.17
  - v1 − maskedkd@29 +1.06 [−1.03, +3.14]; v1 − v0 +0.39 [−0.57, +1.35]; v1 − lateroll@29 −0.11 [−1.98, +1.76]
- 판정/해석: C1 "높은 경향, 차이는 불확실", 채택 아님. C2 평균 ≤ 0 → CUB에서 maskedkd 대비 이득은 토큰 규칙(lateroll)에서 오고 cov 가중치에서 오지 않는다. 감사 전.

###### RESULTS.md L115 — 2026-11-03 — H-A31 (CUB 쪽) — CUB v2 vs v2r  [부정]
- CUB, final, K=29, seed 1·2·3, harness.compare, 판정은 Aircraft 대기
- run·숫자:
  - v2: final_trustmask_v2_k29_s1_1103_095927_e7db 81.00, final_trustmask_v2_k29_s2_1103_095932_58e7 80.33, final_trustmask_v2_k29_s3_1103_095936_ddb7 82.17 → 81.17, 13.3445 GFLOPs/img
  - v2r: final_trustmask_v2r_k29_s1_1103_095941_713b 82.50, final_trustmask_v2r_k29_s2_1103_095946_94d8 79.33, final_trustmask_v2r_k29_s3_1103_095950_3bf0 82.00 → 81.28
  - v2 − maskedkd@29 +0.94 [−1.99, +3.88]; v2 − v2r −0.11 [−3.27, +3.05]; v2r − maskedkd@29 +1.06 [−1.03, +3.14]; v2 − v1 −0.11 [−2.15, +1.93]
- 판정/해석: 엔트로피 순위 배분이 무작위 배분보다 나은 점이 보이지 않는다. 감사 전.

###### RESULTS.md L116 — 2026-11-03 라운드 263 — H-A31 (기록용 대조) — CUB rand_alloc@29  [중립]
- CUB, final, K=29, seed 1·2·3
- run·숫자: final_rand_alloc_k29_s1_1103_100019_837a 80.33, final_rand_alloc_k29_s2_1103_100027_fe35 81.33, final_rand_alloc_k29_s3_1103_100031_f4ab 80.00 → 80.56, 12.99 GFLOPs/img; rand_alloc − maskedkd@29 +0.33 [−3.74, +4.41]; rand_alloc − v2r −0.72 [−6.58, +5.14]
- 판정/해석: 둘 다 차이는 불확실, v2 판정에 쓰지 않는다. (중립 이유: 기록용)

###### RESULTS.md L117 — 2026-11-03 — H-A32 — 진단: Aircraft 신호 2(가린 teacher 오답 이력)  [부정]
- Aircraft, v1 student seed 1·2·3, val 700장, 이미지 bootstrap, 대리 지표(학습 결과 아님)
- analysis id: analysis_aircraft_signal2_fixable_1103_101502_53d0
- 숫자:
  - P1 참: Spearman(이력, final K=29 오답) 0.93/0.91/0.95
  - P2 거짓: sig2 배분(상위 ⅓ → 39, 하위 ⅓ → 19) − uniform 29 −0.042 [−0.063, −0.021]
  - P3 거짓: sig2 − random 셋 −0.013 [−0.027, +0.002]
  - P4 거짓: KL sig2 − uniform +0.052 [−0.010, +0.114]
  - P2b 거짓: full teacher 정답 542장에서 −0.054 [−0.081, −0.029]
  - 기록: 상위 ⅓ 39−29 이득 0.150 < 하위 ⅓ 29−19 손실 0.276; 상위 ⅓의 55%는 full teacher도 틀림; random − uniform −0.030 [−0.042, −0.018]; sig1 − uniform −0.031 [−0.054, −0.010]
- 판정/해석: 오답은 지속되지만 토큰을 더 줘도 고쳐지지 않는다 → 신호 2로 토큰을 옮기지 않는다. 셋 배분은 모두 고정 K보다 낮다(토큰 수에 대해 오목).

###### RESULTS.md L118 — 2026-11-03 라운드 265–266 — H-A29 — Aircraft final K=12 v1  [중립]
- Aircraft, final, K=12, seed 1·2·3, harness.compare
- run·숫자:
  - v1@12: aircraft_final_trustmask_v1_k12_s1_1103_093013_330f 65.00, aircraft_final_trustmask_v1_k12_s2_1103_093020_777f 64.43, aircraft_final_trustmask_v1_k12_s3_1103_093025_7076 63.00 → 64.14, 10.43 GFLOPs/img (maskedkd@12 10.07, 비율 1.036)
  - T1 v1@12 − maskedkd@12 +1.52 [−0.97, +4.02]; T2 v1@12 − CE −2.29 [−5.32, +0.75] (평균 < 0 참); T4 v1@12 − rollout@12 +1.52 [−0.84, +3.89], v1@12 − random@12 +1.00 [+0.65, +1.35]
  - ToMe@12 s3 aircraft_final_tome_k12_s3_1103_093025_0e5e 65.86 (11.9988); ToMe@12 s1·s2·s3 65.57/64.86/65.86 (65.43); v1@12 − tome@12 −1.29 [−4.67, +2.10]
  - trustfilt@12: aircraft_final_trustfilt_k12_s1_1103_093013_2336 64.86, aircraft_final_trustfilt_k12_s2_1103_093020_1091 64.57, aircraft_final_trustfilt_k12_s3_1103_093025_5a85 62.29 → 63.90 (10.431); T3 v1@12 − trustfilt@12 +0.24 [−0.85, +1.32]
- 판정/해석: T1 "높은 경향, 차이는 불확실"; K=12 이득(+1.52)이 K=29(+1.76)보다 작아 "K가 작을수록 크다" 예측과 맞지 않음. T2 K=12 KD는 v1로도 CE 아래(FLOPs 효율 주장 불가). 감사 전. (중립 이유: T1·T3 불확실, T2 참이나 부정적 내용)

###### RESULTS.md L119 — 2026-11-03 — (요약) — 두 데이터셋 방향  [중립]
- 숫자: v1 − maskedkd@29 Aircraft +1.76, CUB +1.06 (두 CI 모두 0 포함); v1 − lateroll Aircraft +0.76, CUB −0.11
- 해석: maskedkd 대비 방향은 같지만 불확실, 가중치 기여는 방향이 같지 않다.

###### RESULTS.md L120 — 2026-11-03 라운드 263 — H-A34·H-A35·H-A36 — 동결 전 세 실험 (등록·제출, 결과 대기)  [중립]
- 두 데이터셋 × seed 1·2·3, 24 job: A = H-A34 v1m@29(MaskedKD 토큰 + v1 가중치), B = H-A35 v1@20·maskedkd@20(분석용), C = H-A36 v1s@29(가중치 배치 안 섞은 대조)
- 숫자: 기록 없음(결과 대기). (중립 이유: 미실행·대기)

---

#### 잠정 (screen) — L122

###### RESULTS.md L123 — 라운드 128 (날짜 기록 없음) — H-C21 — CUB screen seed 0, K=20 lateroll  [중립]
- CUB, screen, K=20, seed 0
- run·숫자: lateroll screen_lateroll_k20_s0_1101_100242_f95e 82.00 (허용 오차 문턱 81.50 위); rollout screen_rollout_k20_s0_1101_100255_f59b 79.83; maskedkd screen_maskedkd_k20_s0_1101_100251_336a 78.00; random screen_random_k20_s0_1101_100259_6430 73.33
- 판정/해석: H-C21 판정 P1 틀림. seed 1개라 주장 안 함. 사람 지시(QUEUE 2026-11-01)로 lateroll은 고정 K 기준선이 됐고 seed 4·5는 내지 않음. (중립 이유: seed 1개 관찰)

###### RESULTS.md L124 — 라운드 99 (날짜 기록 없음) — H-C12 (·H-C13) — CUB screen lateroll@49  [중립]
- CUB, screen, K=49, seed 0·4·5
- run·숫자: screen_lateroll_k49_s0_1031_130352_adc5 82.67, screen_lateroll_k49_s4_1031_184753_4b41 81.67, screen_lateroll_k49_s5_1031_184758_5d9f 82.00 → 82.11 ± 0.51 (문턱 81.50 안); 같은 총비용 16.45 GFLOPs/img rollout@49 81.28, maskedkd@49 80.78 (밖)
  - H-C12(421b782) 판정은 seed 4·5만: 평균 81.83, 같은 seed rollout보다 +0.50·+1.00
  - Parent check(부모 rollout보다 2.69 이상) 실패: seed 0 +1.00, seed 3개 짝 평균 +0.83
  - H-C13 기각: analysis_cub_rollout_fixed_1031_193620_442e
- 판정/해석: 허용 오차 안이지만 parent check 실패·노벨티 약함 → 승격하지 않음. 감사 전, 주장 아님. (중립 이유: 허용 오차 통과, parent check 실패)

###### RESULTS.md L125 — (라운드·날짜 기록 없음) — (가설 id 없음) — Waterbirds screen seed 0, K=49 MaskedKD WGA 하락  [중립]
- Waterbirds, screen, K=49, seed 0 (관찰, 비교 아님)
- run·숫자(acc / WGA): maskedkd@49 screen_maskedkd_k49_s0_1030_135953_3e16 89.24 / 51.88; rollout@49 screen_rollout_k49_s0_1030_135953_a1a9 89.66 / 64.66; Full seed0 screen_full_k196_s0_1030_123806_2c89 90.66 / 65.41
- 판정/해석: MaskedKD는 student WGA가 51.88로 떨어진다(그룹 2 = 육지 배경 물새). 관찰.

###### RESULTS.md L126 (지정 범위 바로 밖, 같은 절) — (기록 없음) — Waterbirds screen seed 0, K=49 center 등  [중립]
- run·숫자(acc / WGA): center@49 screen_center_k49_s0_1030_135953_4476 90.16 / 60.15; maskedkd@29 screen_maskedkd_k29_s0_1030_135953_764a 87.65 / 43.61; tome@49 screen_tome_k49_s0_1030_135953_1e32 89.66 / 51.13
- 해석: 신호 없는 공간 규칙(center)도 MaskedKD(89.24/51.88)보다 높다. 관찰.

### 3.2 L126–L275: 잠정 나머지·Teachability·실패한 방향·분석 앞부분
#### 개요
- 범위: `RESULTS.md L126–L275`. 절은 "잠정 (screen)"의 나머지(L126–L155), "Teachability 정리 (CUB)"(L157–L183), "실패한 방향"(L185–L201), "분석에서 배운 것"(L203–L275)이다.
- 잠정 절: 대부분 Waterbirds 형식(acc / WGA)이고 2026-10-30~31 screen·final run이다. center·rollout·gradroll·suffdisc·priorroll·jitdisc를 seed별로 비교했다. 이 절의 run id에는 데이터셋 접두어가 없다. L125의 "그룹 2 = 육지 배경의 물새" 설명으로 보아 Waterbirds다. gradroll@12는 3-seed final에서 seed 3이 무너져 주장할 수 없게 됐다(L150, L189–L194). suffdisc@12는 4-seed screen 뒤 승격됐다(L152).
- Teachability 절: CUB screen seed 0·4·5(일부 6·7)로 "이미지별 teacher 토큰 예산"(rand_dyn·dynkd·align_dyn·kdhist_dyn·mix_dyn)을 고정 K와 비교했다. 결론은 "이미지별로 몰아주기는 고정 K(lateroll@29, maskedkd@98)보다 낫지 않다"이다. 이 방향은 사람 결정으로 닫혔다(L160–L168).
- 분석 절: 2026-11-04~05, 라운드 399~468이다. 가린 teacher 충실도(KL·TCKD·NCKD·보정·iso-KL 토큰 예산·sink)와 student 결과(정확도·NLL·ECE)를 CUB·Aircraft·cub_lt·Waterbirds·Caltech-256에서 잰 오프라인 분석이다. 모두 "분석이지 방법 주장 아님"으로 표기돼 있다.

---

#### 1. 잠정 (screen) — 나머지 (L126–L155)
표기: 숫자 쌍은 "정확도 / WGA"다. run id 접미어(예: …4476)는 원문 run id 끝부분이다.

###### RESULTS.md L126 — 날짜 표기 없음(run id 1030) — 가설 id 없음 — K=49 center가 MaskedKD보다 높음  [중립]
- Waterbirds, screen, seed 0, K=49·29
- center@49 90.16 / 60.15 (screen_center_k49_s0_1030_135953_4476). MaskedKD@49 89.24 / 51.88. maskedkd@29 87.65 / 43.61 (screen_maskedkd_k29_s0_1030_135953_764a). tome@49 89.66 / 51.13 (screen_tome_k49_s0_1030_135953_1e32).
- 판정: 관찰이다. 신호가 없는 공간 규칙(center)도 MaskedKD보다 높다. seed가 1개라 [중립].

###### RESULTS.md L128 — 날짜 표기 없음(run id 1030) — 없음 — K=29 비교군 관찰  [중립]
- Waterbirds, screen, seed 0, K=29
- rollout 89.82 / 65.41 (screen_rollout_k29_s0_1030_135953_7320), center 88.99 / 62.41 (screen_center_k29_s0_1030_135953_2878), grid 81.65 / 36.84 (screen_grid_k29_s0_1030_135953_a69e), random 82.49 / 27.82 (screen_random_k29_s0_1030_135953_8780).
- 판정: MaskedKD@29(원문 이 줄에서는 87.66/43.61)는 center와 rollout 둘 다에게 진다. 관찰.

###### RESULTS.md L130 — 날짜 표기 없음(run id 1030) — 없음 — midattn@49, 승격 기준 미달  [부정]
- Waterbirds, screen, seed 0, K=49·12
- midattn@49 89.91 / 57.89 (screen_midattn_k49_s0_1030_153152_3b79). MaskedKD@49보다 WGA +6.01이다. 그러나 rollout@49(64.66)와 center@49(60.15)보다 낮다. val WGA는 epoch 45에 70.68까지 올랐다가 마지막 20 epoch 동안 57~59에 머문다. MaskedKD@12 85.15 / 23.31 (screen_maskedkd_k12_s0_1030_135953_ba8e).
- 판정: 승격 기준에 못 미친다.

###### RESULTS.md L132 — 날짜 표기 없음(run id 1030) — 없음 — K=12 비교군 관찰  [중립]
- Waterbirds, screen, seed 0, K=12
- center 88.74 / 56.39 (screen_center_k12_s0_1030_135953_c64e), rollout 87.24 / 45.11 (screen_rollout_k12_s0_1030_135953_489a), grid 83.90 / 35.34 (screen_grid_k12_s0_1030_135953_1e84), random 83.49 / 33.83 (screen_random_k12_s0_1030_135953_bc03), maskedkd 85.15 / 23.31 (screen_maskedkd_k12_s0_1030_135953_ba8e).
- 판정: K=12에서 MaskedKD는 WGA가 random보다 낮다. center는 WGA가 rollout보다 11.3 높다. 관찰.

###### RESULTS.md L134 — 날짜 표기 없음(run id 1030) — 없음 — midattn@12는 random보다 낮고, oracle@12도 center보다 낮음  [부정]
- Waterbirds, screen, seed 0, K=12
- midattn@12 87.66 / 30.08 (screen_midattn_k12_s0_1030_170938_9fc6). random@12는 WGA 33.83. 분석 전용 oracle@12 87.49 / 50.38 (screen_oracle_k12_s0_1030_135953_d16c).
- 판정: midattn은 random보다 WGA가 낮다. teacher 자신의 attention top-12도 center@12(56.39)보다 WGA가 낮다.

###### RESULTS.md L136 — 날짜 표기 없음(run id 1030) — 없음 — suffdisc@12 s0, Parent check UNPROVEN  [중립]
- Waterbirds, screen, seed 0, K=12
- suffdisc@12 89.32 / 58.65 (screen_suffdisc_k12_s0_1030_173118_504a). parent center@12(88.74/56.39) 대비 +0.58 / +2.26이다. threshold(0.76 / 2.45) 미만이다. selector 비용이 4.93 GFLOPs/img 더 든다.
- 판정: Parent check UNPROVEN. 방향은 양수지만 threshold 미만이라 [중립].

###### RESULTS.md L137 — 날짜 표기 없음(run id 1030) — 없음 — priorroll@12·@29가 center·rollout을 넘지 못함  [부정]
- Waterbirds, screen, seed 0, K=12·29
- priorroll@12 89.07 / 54.89 (screen_priorroll_k12_s0_1030_175140_405f). priorroll@29 89.82 / 60.15 (screen_priorroll_k29_s0_1030_175144_018d).
- K=12: parent rollout보다 WGA +9.78이지만 center(56.39)보다 1.50 낮다. K=29: rollout(65.41)보다 5.26, center(62.41)보다 2.26 낮다.
- K=29의 val WGA는 epoch 85/90/95/100에서 63.16/59.40/58.65/60.15다. 마지막 값만 튄 것이 아니다.

###### RESULTS.md L138 — 날짜 표기 없음(run id 1030) — 없음 — K=29 seed 1 재현  [중립]
- Waterbirds, screen, seed 1, K=29
- rollout 88.99 / 63.16 (screen_rollout_k29_s1_1030_182725_2086), priorroll 89.41 / 60.90 (screen_priorroll_k29_s1_1030_182720_dbfd), center 89.07 / 57.89 (screen_center_k29_s1_1030_182732_85c3).
- 2-seed WGA 평균: rollout 64.28 > priorroll 60.52 > center 60.15.
- 판정: rollout은 두 seed 모두 1위다. priorroll과 center의 순서는 seed마다 뒤집힌다.

###### RESULTS.md L139 — 날짜 표기 없음(run id 1030) — 없음 — gradroll@29가 parent rollout보다 낮음  [부정]
- Waterbirds, screen, seed 0, K=29
- gradroll@29 89.49 / 63.91 (screen_gradroll_k29_s0_1030_184255_9017). parent rollout@29 s0(89.82/65.41) 대비 −0.33 / −1.50 (Parent check: UNPROVEN).
- center@29 s0(62.41)보다 1.50 높지만 threshold 안이다. selector 비용이 2.90 GFLOPs/img 더 든다(total 15.73 대 12.99).

###### RESULTS.md L140 — 날짜 표기 없음(run id 1030) — 없음 — gradroll@12 승격 후보 (Parent check helps)  [긍정]
- Waterbirds, screen, seed 0, K=12
- gradroll@12 88.16 / 60.90 (screen_gradroll_k12_s0_1030_184259_e2cd, total 12.81 GFLOPs/img).
- 대비: parent rollout@12(87.24/45.11) +0.92 / +15.79 (Parent check: helps). center@12 s0(88.74/56.39) −0.58 / +4.51. maskedkd@12(85.15/23.31) +3.01 / +37.59. tome@12(88.99/48.12, not matched, total 12.00) 대비 정확도 −0.83으로 threshold 0.76보다 크게 낮다.
- 판정: K=29에서는 rollout을 넘지 못했다. 분해(analysis_gradroll_decomp_1030_193812_07ca, screen_gradrep_k12_s0_1030_193817_c83d) 전이라 승격하지 않았다. tome 대비 정확도 손실이 caveat로 남는다.

###### RESULTS.md L141 — 날짜 표기 없음(run id 1030) — 없음 — gradrep@12 분해 대체 screen  [중립]
- Waterbirds, screen, seed 0, K=12
- gradrep@12 87.99 / 54.89 (screen_gradrep_k12_s0_1030_193817_c83d). gradroll∩maskedkd만 남기고 나머지 토큰(K=12 기준 약 57%)을 random으로 바꾼 것이다.
- 대비: parent gradroll@12(88.16/60.90) −0.17 / −6.01이다. WGA 하락은 threshold 2.45를 넘는다. center@12 s0(56.39)보다 1.50 낮고, rollout@12(45.11)·random@12(33.83)보다는 높다.
- 해석: gradroll이 center보다 앞선 몫(+4.51)은 gradroll 고유 토큰을 빼면 사라진다. rollout 대비 이득(+15.79) 가운데 약 9.8은 교집합+random 변형에서도 남는다. 미리 정한 읽기('random 근처로 떨어지면')는 절반만 맞았다. 이 결과로 final seed 1(final_gradroll_k12_s1_1030_201811_faf0, 비교군 자동)을 제출했다. 결과가 혼재해 [중립].

###### RESULTS.md L142 — 날짜 표기 없음(run id 1030) — 없음 — center@12 seed 1  [중립]
- Waterbirds, screen, seed 1, K=12
- center@12 87.99 / 51.88 (screen_center_k12_s1_1030_185949_1766). 2-seed 평균 88.37 / 54.14.

###### RESULTS.md L143 — 날짜 표기 없음(run id 1030) — 없음 — suffdisc@12 seed 1, 두 seed 모두 center 우위  [긍정]
- Waterbirds, screen, seed 1, K=12
- suffdisc@12 89.91 / 63.91 (screen_suffdisc_k12_s1_1030_185953_9455). 같은 seed center(87.99/51.88) 대비 +1.92 / +12.03이다.
- 2-seed 평균 89.62±0.41 / 61.28±3.72다. center 2-seed(88.37/54.14) 대비 +1.25 / +7.14다.
- harness Parent check는 seed 0만 보므로 여전히 UNPROVEN(+0.58/+2.26)이다. selector 비용은 +4.93 GFLOPs/img다(total 15.02 대 10.09). 분해 대체 screen jitdisc@12(seed 0·1)를 넣었다.

###### RESULTS.md L144 — 날짜 표기 없음(run id 1030) — 없음 — jitdisc@12: 무작위 위치는 center 수준  [긍정]
- Waterbirds, screen, seed 0·1, K=12
- jitdisc@12 s0 88.16 / 52.63 (screen_jitdisc_k12_s0_1030_195912_ead1), s1 88.91 / 53.38 (screen_jitdisc_k12_s1_1030_195921_48c7). 2-seed 평균 88.53±0.53 / 53.01±0.53이다.
- jitdisc는 suffdisc와 같은 25개 원판 후보에서 위치를 무작위로 고른다. suffdisc 2-seed 대비 −1.09 / −8.27이고 center 2-seed 수준이다. Parent check(seed 0, jitdisc vs suffdisc)는 −1.17 / −6.02다.
- 판정: 미리 정한 읽기(≤ 56.6이면 신호)에 따라, suffdisc의 이득은 위치 지터가 아니라 student sufficiency로 고른 위치에서 온다. suffdisc 가설을 지지한다.

###### RESULTS.md L145 — 날짜 표기 없음(run id 1031) — H-W27 — jitdisc seed 2·3 보강, 4-seed 유지  [긍정]
- Waterbirds, screen, seed 2·3, K=12
- jitdisc@12 s2 88.49 / 54.89 (screen_jitdisc_k12_s2_1031_020851_1187), s3 89.41 / 56.39 (screen_jitdisc_k12_s3_1031_020901_8cd5). 4-seed 평균 88.74±0.54 / 54.32±1.67 (RESULTS_TABLE jitdisc 행).
- 같은 seed suffdisc 대비 WGA 차이: s0 −6.02, s1 −10.53, s2 −7.52, s3 −12.03. 4개 모두 음수이고 평균은 −9.03이다. 정확도 차이: s2 −1.75, s3 −0.58.
- 판정: 기준(평균 ≤ −2.45, 4 seed 모두 음수)을 넘는다. "이득은 sufficiency 순위에서 온다"를 4-seed로 유지한다. screen 결과라 잠정이다.

###### RESULTS.md L146 — 날짜 표기 없음(run id 1030) — 없음 — priorroll@12 seed 1, center와 같음  [부정]
- Waterbirds, screen, seed 1, K=12
- priorroll@12 88.74 / 53.38 (screen_priorroll_k12_s1_1030_185957_7cf9). 2-seed 평균 88.91 / 54.14로 center 2-seed와 같다.
- 판정: priorroll은 K=12에서도 center를 넘지 못한다.

###### RESULTS.md L147 — 날짜 표기 없음(run id 1030) — 없음 — gradroll@12 final seed 1 (진행 중)  [중립]
- Waterbirds, final, seed 1, K=12
- gradroll@12 87.99 / 63.16 (final_gradroll_k12_s1_1030_201811_faf0).
- 같은 seed 비교군 대비(정확도 / WGA):
  - maskedkd 84.15 / 21.05 (final_maskedkd_k12_s1_1030_201811_e49a): +3.84 / +42.11
  - rollout 86.99 / 51.88 (final_rollout_k12_s1_1030_201811_6293): +1.00 / +11.28
  - tome 89.66 / 48.87 (final_tome_k12_s1_1030_201811_9fb4, not matched): −1.67 / +14.29
  - center 88.32 / 54.89 (final_center_k12_s1_1030_201811_341b): −0.33 / +8.27 (정확도는 threshold 안, WGA는 threshold를 넘음)
  - grid 83.74 / 35.34 (final_grid_k12_s1_1030_201811_dc71): +4.25 / +27.82
  - random 84.57 / 37.59 (final_random_k12_s1_1030_201811_19bf): +3.42 / +25.57
- tome 대비 정확도 손실은 seed 0(−0.83)과 seed 1 모두 threshold 0.76을 넘는다. full@196 s1은 학습 중이었다. final seed가 1개라 Core comparison은 아직 없다. seed 2(final_gradroll_k12_s2_1030_212126_da50)를 제출했다.
- WGA는 우위지만 tome 대비 정확도가 손실이라 [중립].

###### RESULTS.md L148 — 날짜 표기 없음(run id 1030), 라운드 28·29 추가 — 없음 — gradroll@12 final seed 2, Core comparison(seeds 1,2)  [긍정]
- Waterbirds, final, seed 2, K=12
- gradroll@12 88.41 / 62.41 (final_gradroll_k12_s2_1030_212126_da50). val WGA e85~100은 59.40/60.90/62.41/62.41이다. 2-seed 평균 88.20 / 62.79.
- 같은 seed 대비: maskedkd 84.24 / 23.31 (final_maskedkd_k12_s2_1030_212126_ad00)에 +4.17 / +39.10. rollout 87.99 / 51.88 (final_rollout_k12_s2_1030_212126_33d1)에 +0.42 / +10.53.
- RESULTS_TABLE "Significant only"(seeds 1,2, paired 95% CI):
  - maskedkd 대비: 정확도 +4.00 [+1.88, +6.12], WGA +40.60 [+21.48, +59.73] WIN
  - rollout 대비: WGA +10.90 [+6.14, +15.67] WIN, 정확도 +0.71 [−3.00, +4.42] 차이 없음
  - GFLOPs 비율 1.27
- 라운드 28 추가: grid s2 83.40 / 35.34 (final_grid_k12_s2_1030_212126_9336) 대비 +5.01 / +27.07. Core(seeds 1,2): grid 대비 WGA +27.44 [+22.68, +32.21] WIN, 정확도 +4.63 [−0.14, +9.40] 차이 없음.
- 라운드 29 추가: center s2 89.16 / 54.14 (final_center_k12_s2_1030_212126_5486) 대비 −0.75 / +8.27. random s2 82.82 / 35.34 (final_random_k12_s2_1030_212126_b5bc) 대비 +5.59 / +27.07.
  - Core: center 대비 WGA +8.27 [+8.27, +8.27] WIN이다. 두 seed의 차이가 우연히 같아 CI 폭이 0이고, 원문도 과신하지 않는다고 적었다. 정확도는 −0.54 [−3.19, +2.11]로 차이 없음.
  - random 대비 WGA +26.32 [+16.79, +35.85] WIN, 정확도 +4.50 [−9.27, +18.28] 차이 없음.
- center 대비 정확도 손실은 −0.33·−0.75로 둘 다 threshold 0.76 안이다. 다만 seed 2는 경계에 가깝다.

###### RESULTS.md L149 — 날짜 표기 없음(run id 1030) — 없음 — tome@12 final seed 2  [중립]
- Waterbirds, final, seed 2, K=12
- tome@12 89.74 / 51.13 (final_tome_k12_s2_1030_212126_9500, not matched). gradroll s2 대비 −1.33 / +11.28이다.
- 정확도 손실은 seed 0·1·2 모두 threshold 0.76을 넘는다. Core(seeds 1,2): 정확도 −1.50 [−3.62, +0.62], WGA +12.78 [−6.34, +31.91], 둘 다 차이 없음. tome 대비 정확도 caveat은 남는다.
- seed 3(final_gradroll_k12_s3_1030_220958_176b, 비교군 7개 자동)을 제출했다.

###### RESULTS.md L150 — 2026-10-30 — 없음 — gradroll@12 final seed 3 나쁜 결과  [부정]
- Waterbirds, final, seed 3, K=12
- gradroll@12 s3 87.57 / 51.88 (final_gradroll_k12_s3_1030_220958_176b, 최악 그룹 2). s1 63.16, s2 62.41보다 WGA가 10 이상 낮다. 후반 val WGA(e65~e100)는 42~59 사이에서 흔들린다. 3-seed 평균 87.99 / 59.15.
- maskedkd 대비 3-seed: 정확도 +3.78 [+2.74, +4.82], WGA +36.84 [+20.23, +53.46] WIN 유지.
- 판정: s3 WGA가 center s1·s2(54.89, 54.14)보다 낮다. 그래서 center(+8.27)·rollout·tome 대비 우위는 비교군 s3 전에는 유지된다고 말할 수 없다. gradroll의 WGA는 seed에 민감하다.

###### RESULTS.md L151 — 날짜 표기 없음(analysis id 1030) — 없음 — suffdisc 분해 분석  [긍정]
- Waterbirds, K=12, analysis_suffdisc_decomp_1030_202612_878c
- centre_frac 0.03: suffdisc는 원판을 거의 항상 중앙에서 옮긴다.
- MaskedKD 토큰과의 겹침 0.11~0.14. drop-path 픽과 eval 픽의 일치율 0.34~0.43.
- masked teacher WGA는 suffdisc student에서 48.12로 center 41.35보다 높다. 다른 student(jitdisc, center)에서 읽으면 39.10~45.11로 center 수준이다.
- 판정: 미리 정한 읽기 (a)·(b)를 모두 통과했다.

###### RESULTS.md L152 — 2026-10-31 — H-W22 — suffdisc@12 seed 2·3 재현 통과, 승격  [긍정]
- Waterbirds, screen, seed 2·3, K=12
- suffdisc s2 90.24 / 62.41 (screen_suffdisc_k12_s2_1030_233019_98dd), s3 89.99 / 68.42 (screen_suffdisc_k12_s3_1030_233028_39ad).
- 같은 seed center: s2 88.41 / 49.62 (screen_center_k12_s2_1030_233024_3dcf), s3 88.91 / 54.89 (screen_center_k12_s3_1030_233032_bf21).
- 4 seed 짝 차이 평균은 정확도 +1.35, WGA +10.15다. 4 seed 모두 두 지표에서 suffdisc가 높다. screen 4-seed 평균 89.87±0.39 / 63.35±4.04.
- 공식 Parent check(seed 0)는 UNPROVEN이다. final s1~s3를 제출했다: final_suffdisc_k12_s1_1031_002441_5d86, final_suffdisc_k12_s2_1031_002448_664e, final_suffdisc_k12_s3_1031_002453_9ebe.

###### RESULTS.md L154 — 날짜 표기 없음(run id 1031) — H-W26 — suffdisc@49·@29 seed 0, 큰 K에서 이득 없음  [부정]
- Waterbirds, screen, seed 0, K=49·29
- suffdisc@49 90.24 / 60.90 (screen_suffdisc_k49_s0_1031_012539_2b13, 31.75 GFLOPs/img). rollout@49(64.66)보다 WGA가 3.76 낮고, center@49(60.15)보다 0.75 높다. suffdisc@29 90.16 / 61.65 (screen_suffdisc_k29_s0_1031_011608_3604).
- 판정: suffdisc의 WGA 이득은 K=12에서만 나타난다. 이 문장은 L155에서 고쳐졌다.

###### RESULTS.md L155 — 날짜 표기 없음, 라운드 44 갱신 — H-W28 — suffdisc@29 seed 1은 반대 방향  [중립]
- Waterbirds, screen, seed 1, K=29
- suffdisc@29 s1 91.74 / 71.43 (screen_suffdisc_k29_s1_1031_022639_643b). center@29 s1(89.07/57.89, screen_center_k29_s1_1030_182732_85c3) 대비 WGA +13.54, rollout@29 s1(88.99/63.16, screen_rollout_k29_s1_1030_182725_2086) 대비 +8.27이다.
- 판정: seed 0과 방향이 반대다. 'K=12에서만'을 다음처럼 고쳤다. K=29는 seed마다 엇갈려 미정이다(seed 2·3 진행 중, H-W29). K=49는 seed 0 기준 미달이다.

---

#### 2. Teachability 정리 (CUB) (L157–L183)
- L157–L158: QUEUE 2026-11-01의 '종료 시' 지시에 따른 정리다. [claude] 라운드 130, 기술 정리이고 감사 전이다. 모두 CUB screen seed 0·4·5 평균(100 epoch) 또는 val 600장 오프라인 분석이며, 주장이 아니라 다음 결정을 위한 정리다.

###### RESULTS.md L160–L168 — 라운드 179, QUEUE 2026-11-02 08:50 1번 — H-C22~H-C29 — 멘토 질문 "이미지당 teacher 토큰은 몇 개가 필요한가"에 대한 결론  [부정]
- CUB, screen, seed 0·4·5(+6·7). 감사 전이고 screen 판정 그대로다. 이 방향(이미지별 예산)은 사람 결정으로 닫았다.
- L161 (H-C22): 오프라인으로 보면 필요량이 "대부분 0, 일부는 많이"로 치우친다. 고정 K=29 가린 teacher는 이미지의 61~64%에서 라벨보다 full teacher에서 멀다. 그래서 같은 평균 예산이면 전부/없음 배분이 오차가 가장 작아 보였다.
- L162 (H-C23·H-C25·H-C28): 학습으로 확인하면 전부/없음은 CE 수준이다.
  - rand_dyn은 K=12·29·49·98에서 80.89~81.28로 예산에 거의 평평하다.
  - 5-seed(0·4·5·6·7) 기준 CE보다 +0.4~0.6이다. KD 이득 +1.37의 절반 이하이고 차이는 불확실하다.
  - K≤29에서는 maskedkd보다 높지만 KD 이득을 되찾지는 못한다.
- L163 (H-C23 P2, H-C24): 어떤 이미지에 몰아줄지 고르는 신호(dynkd, align_dyn, kdhist_dyn)는 모두 rand_dyn과 차이가 불확실하거나 낮다. 평균 −0.11~−0.67로 val 1~4장 수준이다.
- L164 (H-C25 R2, H-C27 C2): K=98에서는 고정 K가 높다. 5-seed 짝 5/5, 평균 −1.07이다. 다만 손실 안 KD 비중의 차이가 섞여 있고, mk_halfkd@98(H-C26)로 덮기와 희석의 몫을 나누지 못했다.
- L165 (H-C27 C1): K≤29에서 전부/없음 > maskedkd는 새 seed로 재현하는지 불확실하다. seed 6 +1.17, seed 7 −0.17이다. 5-seed 평균 +1.00(짝 4/5)이다.
- L166 (H-C29): 둘을 섞은 mix_dyn은 K=29 78.61, K=98 81.28로, 두 끝 중 낮은 쪽 이하다.
- L167 (H-C28): seed 6·7에서 Full > CE는 재현됐다(+0.67·+2.17). "rand_dyn@29 ≈ CE"는 재현되지 않았다(+0.33·+1.33).
- L168 (답): 이미지별로 몰아주기는 어떤 선택 신호로도 고정 K(lateroll@29 82.00, maskedkd@98 82.56)보다 낫지 않았다. 실용적 답은 고정 K 곡선이다. lateroll은 K=29(teacher 토큰 15%)부터 허용 오차 안이다(screen 82.00, final 81.39). maskedkd는 K=98에서야 허용 오차 안이다. 모두 screen seed 3~5개이고 감사 전이다.

###### RESULTS.md L169 — 라운드 156 보충 포함 — 없음 — 고정 K 곡선 (평균 정확도)  [긍정]
- CUB, screen, seed 0·4·5
- CE 80.83, Full KD 82.17 (KD 이득 +1.33, 허용 오차 문턱 81.50)
- K=29: maskedkd 79.67, center 79.61, teacher_topk 80.00, rollout 80.94, trustfilt 81.33, lateroll 82.00
- K=49: center 80.44, maskedkd 80.78, rollout 81.28, lateroll 82.11
- K=98: maskedkd 82.56
- K=12(라운드 156에 seed 4·5 보충): maskedkd 76.72, rollout 78.11 (78.33·77.67·78.33), lateroll 78.56 (78.33·78.50·78.83). 셋 다 CE보다 2.3~4.1 낮다. 더 싼 rand_dyn@12(80.89)가 lateroll@12보다 짝 +1.17·+2.83·+3.00 높다(기술값).
- 판정: K≤49에서 maskedkd·center는 CE보다 낮다. 허용 오차 안에 드는 것은 lateroll뿐이다(K=20 seed 0 하나도 82.00). lateroll이 같은 K의 MaskedKD보다 낫지만 감사 전이다.

###### RESULTS.md L170 — 날짜 표기 없음 — H-C14 — teacher가 중요하게 보는 것 ≠ student가 배울 수 있는 것  [부정]
- CUB, screen, K=29
- teacher_topk@29 80.00 < student 기반 rollout 80.94·lateroll 82.00 (평균).
- 오프라인으로도 teacher 지도로 고르거나 거르면 student lateroll보다 가린 teacher의 TCKD를 더 잃는다(analysis_cub_teacher_filter_1031_202037_032d).
- TrustMask식 teacher 거르기 trustfilt@29 81.33은 lateroll(82.00)을 넘지 못했다(재현 실패).

###### RESULTS.md L171 — 날짜 표기 없음 — H-C5~7, H-C18, H-C13·15·19 — "어느 토큰" 신호는 토큰 단위 회복을 설명 못함  [부정]
- CUB
- student 신호와 토큰 단위 회복의 상관은 |ρ| < 0.1이다(H-C5~7).
- 이득은 rollout 계열이 MaskedKD와 겹치지 않게 고르는 토큰에서 온다(H-C18). 그러나 그 토큰의 어떤 성질 때문인지는 찾지 못했다(H-C13·H-C15·H-C19 기각).

###### RESULTS.md L172 — 날짜 표기 없음 — H-C22 — 이미지마다 몇 개 (오프라인)  [중립]
- CUB, analysis_cub_budget_gonogo_1101_104255_4a16
- K=29 가린 teacher는 이미지의 61~64%에서 라벨보다 full teacher에서 멀다(K=98에서도 9~11%). 필요량은 "대부분 0, 일부는 49 이상"으로 치우친다.
- 평균 K=29에서 오차를 가장 크게 줄이는 것은 "teacher를 아예 안 쓰는 이미지를 늘리는 것"이다. 무작위 전부/없음도 고정 K=29보다 오차가 작다.
- 필요량과의 순위 상관: 예측 엔트로피 0.41~0.55, KD 손실 0.37~0.44, student–teacher attribution 일치도 0.02~0.06, attribution 퍼짐 0.02~0.07.

###### RESULTS.md L173 — 라운드 150 — H-C23 — 전부/없음 집중의 학습 확인 (K=29)  [중립]
- CUB, screen, seed 0·4·5, K=29. 사전 등록 판정, 감사 전.
- 같은 평균 예산: 이미지당 27.6 토큰, 총 12.58 GFLOPs/img(고정 K=29보다 약 3% 쌈).
- rand_dyn(무작위 18/128장에 teacher 전체) 81.00 (80.83·80.33·81.83) > maskedkd@29 79.67. 짝 +1.67·+0.67·+1.67(3/3) → P1 참.
- dynkd 80.78 (80.33·80.67·81.33). dynkd − rand_dyn 짝 −0.50·+0.33·−0.50(평균 −0.22, 1/3) → P2 거짓. 차이는 val 1~2장 수준이다.
- 기술값: rand_dyn − CE(80.83) 짝 +2.17·−2.17·+0.50(평균 +0.17). − rollout@29 평균 +0.06, − lateroll@29 평균 −1.00.
- 해석: rand_dyn ≈ CE이므로, 이득은 주로 "라벨보다 나쁜 가린 teacher를 뺀 것"이다. 엔트로피 선택은 무작위와 구별되지 않는다. K=12 비교(P3)를 냈다. P1은 참이고 P2는 거짓이라 [중립].

###### RESULTS.md L174 — 라운드 158 — H-C24 — 어떤 이미지에 몰아줄지 (K=12)  [부정]
- CUB, screen, seed 0·4·5, K=12. 사전 등록 판정, 감사 전.
- align_dyn(student–teacher rollout 일치도가 낮은 6/128장, 총 9.63) 80.50. kdhist_dyn(마지막 KD 손실이 큰 7/128장, 총 9.56) 80.22. dynkd 80.78. rand_dyn 80.89.
- Q1(align > rand)·Q2(kdhist > rand)는 둘 다 성립하지 않는다. 짝 1/3씩, 평균 −0.39·−0.67이다. 두 갈래의 직접 차이 −0.28은 불확실하다.
- 판정: 이득은 집중 자체에서 온다. 해석 신호도 학습 상태 신호도 선택을 개선하지 못했다(seed 3개, val 2~4장 수준).

###### RESULTS.md L175 — 라운드 153·154 — H-C23 P3 — K=12 전부/없음 집중  [긍정]
- CUB, screen, seed 0·4·5, K=12. 사전 등록 판정, 감사 전.
- 이미지당 10.72 토큰, 총 9.56 GFLOPs/img(고정 K=12 10.07보다 약 5% 쌈).
- rand_dyn(7/128장) 80.89 (79.50·81.33·81.83) − maskedkd@12 76.72 (76.00·77.17·77.00) = +4.17. 짝 +3.50·+4.17·+4.83(3/3)이다. K=29의 +1.33보다 커서 P3 참이다.
- rand_dyn@12 − CE(78.67·82.50·81.33) 짝 +0.83·−1.17·+0.50(평균 +0.06). maskedkd − CE는 K=12 −4.11, K=29 −1.16이다.
- 라운드 154: dynkd@12 79.83·81.00·81.50 = 80.78. rand_dyn과 짝 +0.33·−0.33·−0.33(평균 −0.11)이다.
- 판정: P3는 참이다. 그러나 이득은 "나쁜 가린 teacher를 뺀 것"이고, full teacher는 CE 대비 이득이 보이지 않는다.

###### RESULTS.md L176 — 라운드 159·178 — H-C25, H-C30 — 효율 곡선: 전부/없음 vs 고정 K  [중립]
- CUB, screen, seed 0·4·5 평균(괄호는 총 GFLOPs/img)
- CE 80.83 (7.64), Full 82.17 (42.77).
- rand_dyn: K=12 80.89 (9.56), K=29 81.00 (12.58), K=49 80.89 (16.42), K=98 81.28 (25.21).
- maskedkd: 76.72 (10.07), 79.67, 80.78 (16.44), 82.56 (25.04).
- lateroll: 78.56, 82.00, 82.11, 82.50 (K=98, 25.04). rollout K=98 81.39 (25.04).
- H-C30(라운드 178):
  - lateroll@98은 허용 오차 안이다(F1 참). rollout@98은 문턱 바로 밖이다(F2 거짓).
  - K=98 lateroll − maskedkd는 평균 −0.06(짝 +1.17·+0.83·−2.17)으로 불확실하다. rollout − maskedkd는 −1.17이다.
  - K=29의 lateroll − maskedkd 약 +2.3은 K=98에서 사라진다. lateroll 곡선은 K=29부터 82.0~82.5로 평평하다.
- 교차: K≤29 rand_dyn > maskedkd(+4.17, +1.33). K=49 +0.11(R1 참). K=98은 maskedkd가 높다(−1.28, 짝 3/3, R2 참). rand_dyn@98은 CE 대비 +0.44로 Full KD 이득의 약 1/3이다.
- 해석: 같은 총비용에서 CE를 의미 있게 넘는 것은 모든 이미지에 teacher를 주는 고정 K(lateroll@29·49, maskedkd@98)뿐이다. 결과가 혼재해 [중립].

###### RESULTS.md L177 — 라운드 162 — H-C26 — KD 비중 희석 vs 이미지 덮기 (진단 ablation)  [중립]
- CUB, screen, seed 0·4·5, K=98. 사전 등록 판정, 감사 전, 주장 대상 아님.
- mk_halfkd@98: 0.5·CE + 0.25·KD, 총 25.04 GFLOPs/img. 결과 81.33·81.50·82.67, 평균 81.83.
- 사전 등록 중간점 M = 81.92 ± 0.33 안이므로 판정은 불확실하다(덮기와 희석이 둘 다 일부).
- 기술값: − rand_dyn@98 짝 +0.67·0.00·+1.00(평균 +0.56). − maskedkd@98 짝 +0.33·−0.50·−2.00(평균 −0.72, 가장 큰 차이는 maskedkd s5 84.67). − CE 짝 +2.67·−1.00·+1.33(평균 +1.00).
- 정정: "K=98에서 maskedkd > rand_dyn"을 덮기만의 효과로 읽으면 안 된다. 같은 KD 비중에서는 +0.56으로 줄고 불확실하다.
- run: screen_mk_halfkd_k98_s0_1101_203954_2f5c, screen_mk_halfkd_k98_s4_1101_203959_bb22, screen_mk_halfkd_k98_s5_1101_204003_05ab.

###### RESULTS.md L178 — 라운드 168 — H-C27 — 효율 곡선 교차점의 새 seed 재현  [중립]
- CUB, screen, seed 6·7. 사전 등록 판정, 감사 전, 주장 대상 아님.
- K=29: seed 6 +1.17 (81.67 − 80.50), seed 7 −0.17 (81.50 − 81.67) → C1 재현 불확실. 5-seed(0·4·5·6·7)는 짝 4/5 양수, 평균 rand_dyn@29 81.23 − maskedkd@29 80.23 = +1.00.
- K=98: seed 6 −0.83 (81.33 − 82.17), seed 7 −0.67 (81.83 − 82.50) → C2 재현. 5-seed는 짝 5/5 음수, 평균 81.40 − 82.47 = −1.07.
- 정정: seed 7 maskedkd@29 81.67은 seed 0·4·5 평균보다 2.0 높다. seed 간 분산이 짝 차이와 같은 크기다. K=98 쪽은 KD 비중 차이(H-C26)가 섞여 있다.
- run: screen_rand_dyn_k29_s6_1101_215056_3fe9, screen_maskedkd_k29_s6_1101_215100_14b0, screen_rand_dyn_k29_s7_1101_215113_d43f, screen_maskedkd_k29_s7_1101_215118_b650, screen_rand_dyn_k98_s6_1101_215105_a208, screen_maskedkd_k98_s6_1101_215109_4112, screen_rand_dyn_k98_s7_1101_215122_b95c, screen_maskedkd_k98_s7_1101_215126_017f.

###### RESULTS.md L179 — 라운드 170 — H-C28 — seed 6·7의 CE·Full 기준점  [중립]
- CUB, screen, seed 6·7. 사전 등록 판정, 감사 전.
- CE 81.33·80.17, Full 82.00·82.33.
- E1 "rand_dyn@29 ≈ CE (|차이| ≤ 0.83)": seed 6 +0.33, seed 7 +1.33 → 재현되지 않음(방향은 rand_dyn > CE).
- E2 "Full > CE": +0.67·+2.17 → 재현.
- 5-seed 평균: CE 80.80, Full 82.17(KD 이득 +1.37, Full 짝 4/5 양수, seed 4는 −0.50), 허용 오차 문턱 81.48.
- CE 대비 5-seed 평균: rand_dyn@29 +0.43(짝 4/5 양수), maskedkd@29 −0.57, rand_dyn@98 +0.60, maskedkd@98 +1.67(Full보다 +0.30).
- Full은 seed 간 82.00~82.33으로 좁고, CE는 78.67~82.50으로 넓다.
- run: screen_ce_k0_s6_1101_230256_cb6e, screen_ce_k0_s7_1101_230304_50d4, screen_full_k196_s6_1101_230309_8730, screen_full_k196_s7_1101_230313_4eff.
- E1은 재현되지 않고 E2는 재현돼 [중립].

###### RESULTS.md L180 — 라운드 172 — H-C29 — 전부/없음 반 + 고정 K 반 혼합 (K=29)  [부정]
- CUB, screen, seed 0·4·5, K=29. 사전 등록 판정, 진단.
- mix_dyn@29: 무작위 9/128장에 teacher 전체, 나머지 119장은 약 16개씩 MaskedKD top-K. 총 12.99 GFLOPs/img로 maskedkd@29와 같다. 결과 79.17·78.00·78.67, 평균 78.61.
- 차이: − maskedkd@29 짝 0.00·−1.67·−1.50(평균 −1.06, M1 거짓). − rand_dyn@29 짝 −1.67·−2.33·−3.17(평균 −2.39, 3/3). − CE 평균 −2.22.
- 판정: 두 이득은 더해지지 않고, 혼합은 두 끝보다 모두 낮다.
- run: screen_mix_dyn_k29_s0_1102_002353_9d45, screen_mix_dyn_k29_s4_1102_002357_d2a8, screen_mix_dyn_k29_s5_1102_002401_a7c4.

###### RESULTS.md L181 — 라운드 174 — H-C29 M3 — 혼합 K=98  [부정]
- CUB, screen, seed 0·4·5, K=98
- mix_dyn@98: 무작위 32/128장에 teacher 전체, 나머지 96장은 65~66개씩 MaskedKD top-K. 총 25.16 GFLOPs/img. 결과 81.33·80.50·82.00, 평균 81.28.
- 차이: − rand_dyn@98 짝 +0.67·−1.00·+0.33(평균 0.00, 불확실). − maskedkd@98 짝 +0.33·−1.50·−2.67(평균 −1.28, 음수 2/3; maskedkd s5 84.67이 큰 몫). − CE 평균 +0.44.
- 판정: 예측한 "중간"이 아니라 혼합 ≈ 낮은 끝(rand_dyn)이다. 두 이득은 더해지지 않는다.
- run: screen_mix_dyn_k98_s0_1102_002405_3354, screen_mix_dyn_k98_s4_1102_002410_a8ef, screen_mix_dyn_k98_s5_1102_002414_ad9e.

###### RESULTS.md L182 — 날짜 표기 없음 — 없음 — 멘토의 뒤집힌 U자 가설은 보이지 않음  [부정]
- CUB
- CE student의 attribution 일치도 5분위별 이미지 KD 이득은 [0.83, 0.00, 2.29, 2.08, 1.67]%p다. 두 대비 모두 CI가 0을 포함한다. 일치도와 KD 이득의 Spearman은 0.08이다.

###### RESULTS.md L183 — 날짜 표기 없음 — 없음 — 한 줄 요약  [중립]
- 원문 표기 "CUB·ViT-S 증류"에서, teachability는 해석 신호(attention 일치도)보다 student의 학습 상태 신호로 더 잘 잡힌다. 토큰을 줄인 teacher의 가치는 "어느 토큰"보다 먼저 "그 이미지에서 가린 teacher가 라벨보다 나은가"에 달려 있다. 숫자 없음.

---

#### 3. 실패한 방향 (L185–L201)

###### RESULTS.md L186 — 2026-11-01 라운드 130 — H-C22 (0단계) — 이미지별 teacher 토큰 예산 방향 종료  [부정]
- CUB, 오프라인. analysis_cub_budget_gonogo_1101_104255_4a16, 사전 등록 a2be4f3.
- 무엇이 실패했나: H1("이미지마다 필요량 분위 q25 ≤ 12, q75 ≥ 49")이 student 5개 모두에서 거짓이다. K* 분위는 [0, 0, 0, 0, 49~64]다.
- 왜 실패했나:
  - 필요량이 비슷해서가 아니라, 76%가 0(라벨만으로 고정 K=29 수준)이어서다.
  - H3(오라클 여유)는 5/5 참이다. 그러나 무작위 전부/없음도 고정 K=29보다 낫다. 즉 여유 대부분은 Dynamic KD식 전부/없음(기준선 dynkd)이 이미 가진 것이다.
  - 연속 오라클의 추가 여유는 −0.045다(G 척도, 고정 K=29 오차 0.30 대비).
  - rank-선형 배분(6~52)은 모든 신호에서 고정 K보다 나쁘다.
- 사전 등록 규칙대로 종료했고, 1단계 선택기는 내지 않았다.

###### RESULTS.md L187 — 2026-10-31 라운드 94 — H-C11 — sinkfree가 maskedkd를 일관되게 넘지 못함  [부정]
- CUB, screen, seed 0, K=12·29·49
- sinkfree: MaskedKD 점수에서 student 블록 10의 고노름 토큰을 뺀 top-K. parent는 maskedkd다.
- K=12 77.50 (screen_sinkfree_k12_s0_1031_180704_f0b3) 대 maskedkd 76.00 (+1.50). K=29 78.83 (screen_sinkfree_k29_s0_1031_180708_1cb6) 대 79.17 (−0.34). K=49 80.83 (screen_sinkfree_k49_s0_1031_180713_dba8) 대 80.50 (+0.33).
- 모두 문턱 2.69 아래다. 세 K 모두 rollout(78.33/80.83/81.67)보다 낮다. P1·P2 틀림, 승격 안 함, 계열을 멈췄다.
- 왜 실패했나:
  - 고노름 토큰 제외는 가린 teacher TCKD 차이의 0.79~0.90을 닫았다(analysis_cub_sink_check_1031_174301_0b30, K=12·29). 그러나 student 정확도 차이는 K=29에서 닫히지 않았다(seed 하나).
  - 공간 분해(analysis_cub_sink_spatial_1031_180748_f303)로 보면 위치 쏠림은 아니다.
  - 같은 생각을 Waterbirds H-W6에서 분석 단계로 기각한 적이 있다. sink를 피하는 attention 가지치기는 VLM 문헌에 이미 있어 노벨티도 약하다.

###### RESULTS.md L188 — 2026-10-31 라운드 91 — H-C3 — lateroll이 parent rollout을 넘지 못함 (seed 0)  [부정]
- CUB, screen, seed 0, K=12·29·49
- lateroll: 블록 6~11 rollout, parent rollout.
- 사전 등록 주 비교 K=12: lateroll 78.33 (screen_lateroll_k12_s0_1031_130339_f599) = rollout 78.33 (screen_rollout_k12_s0_1031_130151_9b9e), 차이 0.00%p.
- K=29 +0.50 (screen_lateroll_k29_s0_1031_130348_fd19, 81.33). K=49 +1.00 (screen_lateroll_k49_s0_1031_130352_adc5, 82.67). 둘 다 문턱 2.69 아래다. maskedkd 대비도 +2.16~+2.33으로 문턱 아래다.
- 왜 실패했나: teacher 쪽 TCKD 우위(H-C2c)가 student 정확도 우위로 이어진다는 근거가 이 seed에서 보이지 않았다. 기각, 승격 안 함.
- 참고: 이후 Teachability 절(L169, L176)에서 lateroll은 고정 K 기준선 가운데 가장 좋은 쪽으로 쓰였다.

###### RESULTS.md L189–L194 — 2026-10-30, 라운드 35 — H-W21 — gradroll@12 final 3-seed, 주장 불가  [부정]
- Waterbirds, final, seed 1·2·3, K=12
- gradroll 정확도 / WGA: s1 87.99/63.16 (final_gradroll_k12_s1_1030_201811_faf0), s2 88.41/62.41 (final_gradroll_k12_s2_1030_212126_da50), s3 87.57/51.88 (final_gradroll_k12_s3_1030_220958_176b).
- RESULTS_TABLE Core comparison(seeds 1,2,3):
  - WIN: maskedkd 대비 정확도 +3.78 [+2.74, +4.82], WGA +36.84 [+20.23, +53.46]. grid 대비 정확도 +4.89 [+3.42, +6.36], WGA +23.81 [+8.14, +39.48].
  - 차이 없음: center 대비 정확도 −0.70 [−1.53, +0.14], WGA +5.51 [−6.35, +17.38]. rollout 대비 정확도 −0.11 [−3.71, +3.49], WGA +8.27 [−3.09, +19.64]. tome 대비 정확도 −1.97 [−4.05, +0.10], WGA +8.27 [−11.50, +28.04].
  - 라운드 35(seeds 1,2,3 완결): random 대비 정확도 +4.14 [+1.03, +7.25], WGA +21.81 [+2.30, +41.32] WIN (random s3 84.15/39.10, final_random_k12_s3_1030_220958_e1db). full@196 대비 정확도 −3.17 [−5.48, −0.86] LOSS, WGA −8.27 [−24.56, +8.02] n.s. (full s3 91.58/67.67, final_full_k196_s3_1030_220958_8d7e).
- 왜 실패했나: seeds 1,2에서 있던 rollout·center 대비 WGA WIN이 seed 3에서 사라졌다. 그래서 CLAIM_REFS(같은 K의 모든 기준선을 이김)를 채우지 못한다.
- H-W21(analysis_gradroll_seeds_1030_232303_4bd3): seed 3은 rollout·center에서도 WGA가 가장 낮은 seed다. gradroll 고유의 붕괴라는 증거는 없다.

###### RESULTS.md L195 — 2026-10-30 — 없음 — priorroll, 분석 예측이 학습으로 옮겨지지 않음  [부정]
- Waterbirds, screen, K=12·29
- priorroll = log rollout − d²/2σ², σ=√(K/π), parent rollout.
- 분석(analysis_prior_rollout_1030_174424_16a6)은 rollout-trained student 기준으로 모든 K에서 center·rollout보다 낮은 kl_worst를 예측했다.
- 왜 실패했나: 실제 student는 K=12에서 center와 비기고(54.89 대 56.39), K=29에서 rollout·center 둘 다에게 진다(60.15 대 65.41/62.41). 오프라인 대리 지표(kl_worst)의 예측이 학습 결과와 맞지 않았다. 원인 점검은 analysis_proxy_holdout_1030_182326_7254. 승격 안 함.

###### RESULTS.md L196 — 2026-10-30, 라운드 18·20 갱신 — 없음 — suffdisc 초기 실패 판정 → 보류  [중립]
- Waterbirds, screen, K=12
- 처음 실패로 본 이유: K=12에서 center 대비 이득이 threshold 미만이고, 비용이 1.5배다.
- 라운드 18: 실패 판정을 보류했다. seed 1에서 center보다 +12.03 높아 2-seed 평균으로는 threshold를 넘는다.
- 라운드 20: jitdisc 2-seed 53.01로, 무작위 위치는 center 수준이다. suffdisc의 2-seed 이득은 위치 지터가 아니다. 공식 Parent check(seed 0)는 여전히 UNPROVEN이다.
- 실패 판정이 뒤집혀 [중립]. 최종 승격은 L152.

###### RESULTS.md L197 — 2026-10-31 — H-W23 (Codex IDEA 1) — conceptcov 계열 닫음  [부정]
- Waterbirds, screen, seed 0, K=12
- conceptcov: student block-6 feature의 rank-6 NMF 개념 커버리지로 K개를 고른다. parent none.
- 결과 81.82 / 27.07 (screen_conceptcov_k12_s0_1031_000621_b88e, total 10.12 GFLOPs/img).
- 같은 seed maskedkd(85.15/23.31)보다 WGA가 +3.76 높을 뿐이다. random(83.49/33.83)·grid(83.90/35.34)·rollout(87.24/45.11)·center(88.74/56.39)보다 두 지표 모두 낮다. 마지막 6번 평가(e75~e100)의 WGA는 25.56~29.32다.
- 왜 실패했나: 미리 정한 읽기(WGA ≤ rollout s0 45.11이면 닫음)에 걸렸다. K=12에서 '퍼뜨리는' 규칙(grid·random·nms)이 WGA를 잃는다는 기존 관찰과 같은 방향이다.

###### RESULTS.md L198 — 2026-10-31 — H-W24 — suffdisc r=1(비용 맞춘 변형) 불성립  [부정]
- Waterbirds, screen, seed 0·1, K=12
- suffdisc r=1: 후보 원판 9개, total 11.86 GFLOPs/img로 tome@12(12.00)보다 싸다.
- s0 88.57/55.64 (screen_suffdisc_k12_s0_1031_011600_6b15), s1 88.99/56.39 (screen_suffdisc_k12_s1_1031_011604_6add).
- 같은 seed center(screen_center_k12_s0_1030_135953_c64e 88.74/56.39, screen_center_k12_s1_1030_185949_1766 87.99/51.88) 대비 2-seed 평균은 정확도 +0.42, WGA +1.88이다. 기준 2.45에 못 미친다.
- 같은 seed의 r=2(screen_suffdisc_k12_s0_1030_173118_504a 89.32/58.65, screen_suffdisc_k12_s1_1030_185953_9455 89.91/63.91)보다 −0.83/−5.26 낮다.
- 왜 실패했나: 이득에는 ±2 탐색 범위가 필요하다. 비용을 맞춘 변형은 성립하지 않는다. 비용 caveat(1.49배)은 그대로 남는다.

###### RESULTS.md L199 — 2026-10-30 — H-W17 — adaroll(이미지별 k_i) 계열 닫음  [부정]
- Waterbirds, screen, seed 0, K=49
- adaroll: student rollout 엔트로피 exp(H)에 비례해 이미지별 k_i를 [K/2, 2K]에서 정한다. parent rollout.
- 결과 90.08 / 63.91 (screen_adaroll_k49_s0_1030_192757_7edc, mean_kept 48.5, total 16.36 GFLOPs/img).
- parent rollout@49(89.66/64.66) 대비 +0.42 / −0.75로 Parent check UNPROVEN이다. 주 지표 조건(WGA ≥ 64.22)에 0.31 모자란다.
- 왜 실패했나: 이미지별 배분이 효과가 없다고 보고 계열을 닫았다. 다른 K에는 넣지 않았다.

###### RESULTS.md L200 — 2026-10-30 — 없음 — midattn 계열 닫음  [부정]
- Waterbirds, screen, seed 0, K=49·12
- midattn(student block-9 CLS attention top-K): K=49 89.91/57.89 (screen_midattn_k49_s0_1030_153152_3b79), K=12 87.66/30.08 (screen_midattn_k12_s0_1030_170938_9fc6).
- 무엇이 실패했나: 두 K 모두 center와 rollout보다 WGA가 낮다.
- 왜: 선택기 → student attention 되먹임 때문이다(analysis_train_condition_gap_1030_162956_067e).

###### RESULTS.md L201 — 2026-10-30 — H-W6 — MaskedKD top-K에서 고노름(register성) 토큰 빼기, 분석 단계 기각  [부정]
- Waterbirds, 오프라인. analysis_register_tokens_1030_153157_efbe.
- 무엇이 실패했나: 고노름 토큰을 빼도 masked teacher WGA가 회복되지 않는다.
  - full student 기준 K=49 48.87→49.62, K=29 40.60→40.60.
  - mkd49 student 기준 K=49 42.86→42.11.
- 평균 정확도만 1.4~5%p 오른다. 선택기는 제출하지 않았다.

---

#### 4. 분석에서 배운 것 (L203–L275)
모든 항목은 [claude]가 쓴 오프라인 분석이다. 원문은 각 항목을 "분석이지 방법 주장 아님"으로 적었다. CI는 별도 표기가 없으면 이미지 bootstrap이다. 등록한 예측이 맞았는지에 따라 [긍정]/[부정]을 붙였다. 예측이 없거나 결과가 혼재하면 [중립]이다.

###### RESULTS.md L205 — 2026-11-04 라운드 399 — H-A113·H-A114 — MaskedKD@29가 특징의 "가장 가까운 다른 클래스" 겹침을 낮춤  [중립]
- CUB val 600장(analysis_cub_feature_confuser_teacher_1104_190158_17f1), Aircraft val 700장(analysis_aircraft_feature_confuser_teacher_1104_190202_3ec8). run은 H-A111·112와 같은 9개씩이다.
- 겹침(×100) 차이:
  - Full − maskedkd: CUB +2.67 [+0.61, +4.67], Aircraft +3.52 [+1.67, +5.38]
  - Full − CE: CUB +1.06 [−0.50, +2.61](불확실), Aircraft +2.38 [+0.86, +3.95]
  - maskedkd − CE: CUB −1.61 [−3.61, +0.39], Aircraft −1.14 [−3.00, +0.76](둘 다 불확실)
- 겹침 수준은 CE도 40–50%다(우연 수준 0.5·1.0%). 가린 teacher의 2위 클래스는 full teacher의 2위와 약 30%만 같다. tm2 − t2 겹침: CUB −14.78 [−18.34, −11.44], Aircraft −20.90 [−24.10, −17.71].
- 읽기(추정): 겹침 대부분은 데이터의 클래스 유사성이다. KD가 더하는 몫은 1~2%p다. 가린 soft label의 클래스 관계가 흩어져 있어 student는 CE 수준에 머문다.

###### RESULTS.md L206 — 2026-11-04 라운드 400 — H-A115·H-A116 — lateroll@29도 특징 혼동 구조 전달을 지킨다고 말할 수 없음  [부정]
- CUB(analysis_cub_lateroll_confuser_teacher_1104_191217_b588), Aircraft(analysis_aircraft_lateroll_confuser_teacher_1104_191222_cc64)
- Full − lateroll 겹침(×100): CUB +1.61 [−0.17, +3.50](불확실), Aircraft +2.19 [+0.48, +3.91].
- lateroll − maskedkd: CUB +1.06 [−0.67, +2.83], Aircraft +1.29 [−0.43, +2.91]. 둘 다 불확실하다.
- logit 수준의 lateroll − maskedkd 겹침은 CUB +4.22 [+2.06, +6.39], Aircraft +4.14 [+2.29, +5.95]다. 같은 run의 Full − maskedkd 특징 겹침은 +2.67·+3.48이다.
- 판정: 등록 규칙 "lateroll은 전달을 지킨다"(P1 ∋ 0이고 P2 하한 > 0)는 두 데이터 모두 성립하지 않는다. 특징 수준에서 lateroll은 maskedkd와 Full 사이에 있다.

###### RESULTS.md L207 — 2026-11-04 라운드 401 — H-A117·H-A118 — MaskedKD@29가 student 출력 보정을 크게 나쁘게 함  [중립]
- CUB(analysis_cub_mask_calibration_1104_192252_d0b4), Aircraft(analysis_aircraft_mask_calibration_1104_192256_9dbb)
- maskedkd − Full:
  - val NLL: CUB +0.240 [+0.214, +0.267], Aircraft +0.280 [+0.251, +0.310] nats
  - ECE(×100): CUB +12.43 [+10.15, +13.72], Aircraft +10.16 [+7.20, +11.33]
  - seed t CI도 모두 0을 제외한다.
- seed 평균 NLL(maskedkd / CE / Full): CUB 0.990 / 0.879 / 0.750, Aircraft 1.324 / 1.163 / 1.044. 가림 student는 CE보다도 나쁘다.
- lateroll@29는 손실의 약 2/3를 되돌린다. maskedkd − lateroll NLL: CUB +0.167 [+0.148, +0.184], Aircraft +0.167 [+0.148, +0.187]. 그래도 lateroll − Full은 +0.074·+0.113으로 하한 > 0이다.
- 12개 run 모두 conf − acc < 0이다. maskedkd가 가장 낮다(CUB −25, Aircraft −18; Full −13, −6).
- 읽기(추정): 가린 soft label이 흐려서 student가 덜 확신하도록 배운다. 온도 하나로 줄어들 수 있으며, 이 분석은 그것을 재지 않았다.

###### RESULTS.md L208 — 2026-11-04 라운드 402 — H-A119·H-A120 — 보정 손실은 대부분 전역 온도로 사라지지만 전부는 아님  [중립]
- CUB(analysis_cub_mask_tempscale_1104_193308_c994), Aircraft(analysis_aircraft_mask_tempscale_1104_193313_0d08), held-out 2-fold 온도 보정
- 보정 뒤 NLL maskedkd − Full: CUB +0.075 [+0.037, +0.115], Aircraft +0.142 [+0.106, +0.177]. 온도 1일 때 차이의 31%·51%가 남는다.
- 보정 뒤 ECE(×100): CUB −0.82 [−1.86, +1.29], Aircraft −0.78 [−2.09, +1.28]. 불확실하다.
- 맞춘 온도는 24개 run 모두 1보다 작다. maskedkd가 가장 작다(CUB 0.57~0.64, Aircraft 0.64~0.67; Full 0.67~0.74, 0.78~0.81).
- 보정 뒤 lateroll − Full: CUB +0.005 [−0.021, +0.033](불확실), Aircraft +0.063 [+0.033, +0.092]. maskedkd − lateroll: CUB +0.070, Aircraft +0.079(하한 > 0). seed 평균 정확도 차이는 CUB −1.5, Aircraft −2.8%p다.
- 읽기(추정): ECE 손실은 확신 축소라 사후 온도로 고쳐진다. 고칠 수 없는 몫은 확률의 모양보다 순위·정확도 쪽이다.

###### RESULTS.md L209 — 2026-11-04 라운드 403 — H-A121·H-A122 — NLL 손실은 K를 따라 줄어듦 (K=49 남음, K=98 불확실)  [중립]
- CUB(analysis_cub_mask_k_calibration_1104_194351_020e), Aircraft(analysis_aircraft_mask_k_calibration_1104_194355_c417)
- maskedkd@K − Full NLL(nats):
  - CUB: K=12 +0.672, K=29 +0.240, K=49 +0.039 [+0.020, +0.058], K=98(seed 1만) −0.006 [−0.030, +0.018]
  - Aircraft: K=12 +0.670, K=29 +0.280, K=49 +0.091 [+0.070, +0.109], K=98 +0.004 [−0.011, +0.021]
- 용량-반응 maskedkd@12 − @49: CUB +0.633 [+0.606, +0.661], Aircraft +0.580 [+0.548, +0.611].
- ECE(×100): K=49 CUB +3.81 [+2.22, +4.71], Aircraft +2.56 [+0.42, +3.80]. K=98 CUB +0.64 [−1.84, +2.22], Aircraft −0.63 [−2.22, +0.81].
- CUB K=49는 정확도 차이가 seed 평균 −0.06%p(t CI [−1.51, +1.40])인데, NLL·ECE 손실은 하한 > 0이다.
- conf − acc는 CUB K=12 −42, Full −13이다.
- 읽기(추정): 손실이 student 출력에 보이는 경계는 K=49와 98 사이다(teacher GFLOPs 8.82 대 17.41). top-1만 보면 이 경계를 놓친다.

###### RESULTS.md L210 — 2026-11-04 라운드 404 — H-A123·H-A124 — 같은 K=29에서 maskedkd의 NLL 손실이 다른 선택기보다 큼  [중립]
- CUB(analysis_cub_selector_calibration_1104_195453_bfaa), Aircraft(analysis_aircraft_selector_calibration_1104_195457_64c2)
- maskedkd − rollout NLL: CUB +0.123 [+0.105, +0.143], Aircraft +0.122 [+0.100, +0.144]
- maskedkd − trustmask_v1 NLL: CUB +0.167 [+0.149, +0.186], Aircraft +0.185 [+0.164, +0.206]
- 두 줄 모두 seed t CI도 0을 제외한다.
- CUB maskedkd − rollout 정확도는 seed t −0.22 [−0.85, +0.41]로 불확실하다. 그래서 NLL 차이는 정확도 섞임이 아니다.
- 선택기 − Full NLL 순서는 두 데이터에서 같다. v1(+0.073·+0.095) < rollout·trustfilt(+0.12~0.16) < maskedkd(+0.240·+0.280) < random(+0.61·+0.57) < tome(+0.86·+0.76). 모두 하한 > 0이다.
- tome의 conf − acc는 CUB 약 −50, Aircraft 약 −39다.
- 읽기(추정): K=29 가림 손실의 약 절반은 student 마지막 층 attention 규칙에서 추가로 생긴다(H-A6~14와 같은 방향).

###### RESULTS.md L211 — 2026-11-04 라운드 405 — H-A125·H-A126 — 선택기 사이 NLL 차이의 40~50%는 온도 보정 뒤에도 남음  [중립]
- CUB(analysis_cub_selector_tempscale_1104_200538_5777), Aircraft(analysis_aircraft_selector_tempscale_1104_200542_1624). 온도는 val 홀짝 두 fold에서 서로 맞췄다.
- 보정 뒤 차이:
  - maskedkd − rollout: CUB +0.053 [+0.021, +0.083], Aircraft +0.056 [+0.026, +0.086]
  - maskedkd − trustmask_v1: CUB +0.068 [+0.044, +0.095], Aircraft +0.096 [+0.067, +0.126]
  - 남은 비율: rollout 기준 0.43·0.46, v1 기준 0.41·0.52. 보정 ECE 차이는 ±2(×100) 안이다.
- maskedkd − tome은 CUB −0.025 [−0.071, +0.020], Aircraft −0.024 [−0.064, +0.020]로 불확실하다(남은 비율 0.04·0.05, 맞춘 T 0.45~0.51). tome의 손실은 거의 전역 온도다.
- CUB 보정 뒤 rollout − Full +0.022 [−0.010, +0.053], v1 − Full +0.007 [−0.024, +0.038]로 불확실하다. Aircraft에서는 모든 선택기 − Full이 하한 > 0이다.
- v1의 정확도는 seed t로 CUB +1.06, Aircraft +1.76%p 높지만 둘 다 불확실하다.
- 읽기(추정): student 마지막 층 attention 규칙의 추가 손실은 클래스 확률의 모양에도 있다.

###### RESULTS.md L213 — 2026-11-04 라운드 406 — H-A127·H-A128 — 보정 뒤 남는 차이는 비정답 분포 모양에 있음  [중립]
- CUB(analysis_cub_selector_nontarget_shape_1104_201641_fa41), Aircraft(analysis_aircraft_selector_nontarget_shape_1104_201645_aeb1). run과 온도 방식은 H-A125·126과 같다.
- 비정답 재정규화 KL(full teacher ‖ 보정 student):
  - maskedkd − rollout: CUB +0.120 [+0.093, +0.149], Aircraft +0.132 [+0.106, +0.161]
  - maskedkd − trustmask_v1: CUB +0.152 [+0.124, +0.181], Aircraft +0.127 [+0.102, +0.152]
  - 두 줄 모두 seed t CI도 0을 제외한다.
- Full 대비로는 maskedkd만 크다: CUB +0.108 [+0.070, +0.149], Aircraft +0.131 [+0.098, +0.166]. rollout·trustfilt는 불확실하다. v1은 Aircraft에서 불확실하고, CUB에서는 −0.044 [−0.073, −0.015]로 teacher에 더 가깝다.
- 비정답 top-5 겹침(×100) maskedkd − rollout: CUB −2.59 [−3.39, −1.83], Aircraft −3.26 [−4.12, −2.46].
- tome은 보정 뒤에도 비정답 모양 손실이 가장 크다(− Full +0.49, 두 데이터). 정답 확률은 맞지만 dark knowledge 모양이 틀렸다.
- 읽기(추정): student 마지막 층 CLS attention으로 고른 입력은 teacher의 비정답 관계를 덜 넘긴다. rollout·v1·trustfilt는 Full 수준까지 지킨다.

###### RESULTS.md L215 — 2026-11-04 라운드 408 — H-A131·H-A132 — student 비정답 손실과 가린 teacher 신호 손실이 이미지 단위로 약하게 겹침  [중립]
- CUB(analysis_cub_signal_student_nt_link_1104_204037_8967), Aircraft(analysis_aircraft_signal_student_nt_link_1104_204042_2c89). 사전 등록.
- Spearman(student 차이, 신호 차이): CUB +0.21 [+0.13, +0.29], Aircraft +0.24 [+0.16, +0.31].
- 신호 쪽 평균 차이는 CUB +0.50 [+0.41, +0.59], Aircraft +0.48 [+0.38, +0.58] nats다. student 쪽(+0.12·+0.13)의 약 4배다.
- 가린 teacher 정확도는 maskedkd 48~59, rollout 56~72다.
- 읽기: student 손실의 일부가 이미지 단위로 추적된다. 상관은 약하고, clean val view와 final student로 잰 값이다.

###### RESULTS.md L217 — 2026-11-04 라운드 409 — H-A133·H-A134 — 학습 view에서도 같은 크기의 연결  [중립]
- CUB(analysis_cub_signal_student_nt_link_aug_1104_205213_9fce), Aircraft(analysis_aircraft_signal_student_nt_link_aug_1104_205219_2cf0). view는 RandomResizedCrop+flip 고정 2개다.
- Spearman(dS, dG): CUB +0.17 [+0.09, +0.25], Aircraft +0.26 [+0.18, +0.33].
- 학습 view ρ − clean ρ: CUB −0.04 [−0.14, +0.06], Aircraft +0.02 [−0.08, +0.11]로 불확실하다.
- 신호 차이: CUB +0.28 [+0.20, +0.36], Aircraft +0.43 [+0.34, +0.52] nats. CUB는 clean +0.50보다 작다. student 차이는 +0.09·+0.12다.
- 판정: 약한 ρ(≈ 0.2)는 clean view 탓이 아니다. 남은 한계는 final student다.

###### RESULTS.md L219 — 2026-11-04 라운드 410 — H-A135·H-A136 — 학습 중간 student(e25·e50)가 고른 신호에서도 같은 연결  [중립]
- CUB(analysis_cub_signal_student_nt_link_snap_1104_210244_7fef), Aircraft(analysis_aircraft_signal_student_nt_link_snap_1104_210249_790b)
- Spearman(dS, dG_mid): CUB +0.22 [+0.14, +0.31], Aircraft +0.25 [+0.17, +0.32].
- ρ_mid − ρ_final: CUB +0.01 [−0.03, +0.06], Aircraft +0.01 [−0.04, +0.05]로 불확실하다. 그래서 "final 선택이라서 연결이 보인다"는 설명은 지지되지 않는다.
- 신호 차이: e25 CUB +0.41, Aircraft +0.38. e50 CUB +0.33, Aircraft +0.38 nats. 모두 하한 > 0이다.
- CUB maskedkd 가린 teacher 정확도는 e25·e50·final 62.4 → 62.3 → 57.3이다(seed 평균). rollout은 70.5 → 69.6 → 70.9다.

###### RESULTS.md L220 — 2026-11-04 라운드 411 — H-A137·H-A138 — 후반 신호 악화는 attention 집중이 아니라 선택 집합 변화  [중립]
- CUB(analysis_cub_mask_attn_concentration_snap_1104_211320_77d5), Aircraft(analysis_aircraft_mask_attn_concentration_snap_1104_211324_aabb)
- 이미지별 KL(Full teacher ‖ 가린 teacher)의 e25 → final 변화:
  - maskedkd: CUB +0.13 [+0.07, +0.19], Aircraft +0.17 [+0.10, +0.23] nats
  - rollout: −0.01·−0.02(불확실)
- 집중도(1 − 정규화 엔트로피) 변화는 두 데이터에서 방향이 반대다. CUB +0.008 [+0.006, +0.010], Aircraft −0.010 [−0.011, −0.008](Aircraft seed t [−0.06, +0.04]).
- Spearman(집중도 변화, 신호 변화): CUB +0.12 [+0.04, +0.20], Aircraft −0.05 [−0.13, +0.02]. 단면에서는 ρ −0.16 ~ −0.34다.
- e25–final top-29 Jaccard: maskedkd 0.52~0.59, rollout 0.78~0.80.
- 판정: "attention이 몇 patch로 몰려서"로는 설명되지 않는다. 대신 maskedkd의 선택 집합이 학습 중 크게 바뀐다.

###### RESULTS.md L221 — 2026-11-04 라운드 412 — H-A139·H-A140 — 선택 집합이 더 바뀐 이미지일수록 신호가 더 나빠짐 (약함)  [중립]
- CUB(analysis_cub_mask_keep_churn_snap_1104_212422_cdaf), Aircraft(analysis_aircraft_mask_keep_churn_snap_1104_212427_8640)
- Spearman(churn, 신호 KL 변화): CUB +0.12 [+0.04, +0.20], Aircraft +0.10 [+0.02, +0.17]. 부분 Spearman: CUB +0.11 [+0.03, +0.19], Aircraft +0.13 [+0.05, +0.20].
- rollout에서는 −0.01·−0.04로 불확실하다.
- 평균 churn: maskedkd 0.41·0.47, rollout 0.20·0.21.
- maskedkd churn 상위 삼분위의 신호 KL 증가는 0.26·0.31, 하위 삼분위는 0.02·0.08 nats다.
- 집합 변화는 e25 → e50에서 더 크고, CUB 신호 악화는 e50 → final에 몰려 있어 시점이 완전히 맞지는 않는다. Aircraft seed 3의 ρ는 −0.11이다.

###### RESULTS.md L222 — 2026-11-04 라운드 413 — H-A141·H-A142 — maskedkd는 학습 중 teacher가 높게 보는 patch를 버림  [중립]
- CUB(analysis_cub_mask_churn_teacher_rank_snap_1104_213521_fe7b), Aircraft(analysis_aircraft_mask_churn_teacher_rank_snap_1104_213525_29b4)
- d = 버린 patch의 평균 teacher 순위 − 넣은 patch의 평균 순위.
- 이미지 평균 d: maskedkd CUB +0.040 [+0.027, +0.052], Aircraft +0.099 [+0.084, +0.113]. rollout −0.027·−0.008.
- Spearman(d, 신호 KL 변화): maskedkd CUB +0.28 [+0.20, +0.35], Aircraft +0.26 [+0.19, +0.32]. churn 연결(≈ 0.1)보다 크다. rollout은 −0.06·−0.02로 불확실하다.
- maskedkd 집합과 teacher top-29의 겹침(e25·e50·final): CUB 0.37·0.38·0.36, Aircraft 0.42·0.40·0.38. rollout은 0.59·0.69 근처에서 그대로다.
- seed별 평균 d: CUB +0.05·+0.04·+0.03, Aircraft +0.14·+0.22·−0.06(Aircraft seed 3은 예외적인 run이다).

###### RESULTS.md L223 — 2026-11-04 라운드 416 — H-A147·H-A148 — teacher top-29는 student보다 흩어져 있고, 흩어질수록 신호 손실이 큼 (예측과 반대)  [부정]
- cub_lt(analysis_cub_lt_ttopk_set_shape_1104_221107_7f75), Aircraft(analysis_aircraft_ttopk_set_shape_1104_221111_a111)
- dSpread(rollout student 집합 − teacher 집합): cub_lt −1.70 [−1.79, −1.61], Aircraft −0.81 [−0.88, −0.76].
- 4-연결 성분 수: teacher 8.5·5.5, student 4.5·2.9.
- Spearman(dSpread, dG): −0.14 [−0.22, −0.06]·−0.09 [−0.17, −0.02]. teacher 집합 안의 Spearman(spread_T, G_T)는 +0.29·+0.20이다.
- teacher 지도의 top-29 질량은 student보다 낮다(0.23 대 0.27, 0.25 대 0.35). 1 − Jaccard와 dG의 상관은 +0.31·+0.14다.
- 판정: 예측(뭉침)과 반대다. H-C15 "흩어 덮기는 충실도에 해롭다"와 같은 방향이다. 선택기는 만들지 않았다.

###### RESULTS.md L224 — 2026-11-04 라운드 417 — H-A149·H-A150 — teacher 집합 차이는 sink로 설명되지 않음  [중립]
- cub_lt(analysis_cub_lt_ttopk_sink_diff_1104_222123_3ad5), Aircraft(analysis_aircraft_ttopk_sink_diff_1104_222128_cdca)
- teacher sink(H-C10 규칙, median + 3×MAD): 이미지당 22.2·20.0개. teacher 마지막 블록 CLS attention의 0.50·0.48이 여기에 간다.
- sink 비율: T29 0.22·0.13, R29 0.22·0.14, 기저율 0.11·0.10.
- teacher 전용 − student 전용 sink 비율: cub_lt −0.015 [−0.032, +0.003], Aircraft −0.040 [−0.055, −0.024]. sink 차이와 dG의 Spearman은 +0.06·−0.07로 불확실하다.
- 부분 Spearman(1 − J, dG | dSpread): +0.28 [+0.20, +0.35]·+0.11 [+0.03, +0.18](원래 +0.31·+0.14).
- 판정: teacher_topk의 낮은 충실도는 sink 탓이 아니다. 두 집합이 다른 patch를 고른다는 것 자체가 손실과 연결되지만, 무엇이 다른지는 모른다.

###### RESULTS.md L225 — 2026-11-05 라운드 466 — H-A202 — teacher 전 블록 rollout은 student lateroll보다 덜 보존함 (상한 아님)  [중립]
- CUB val 600장, seed 1 full student, aug 시야 2개. analysis_cub_isokl_teacher_headroom_1105_072030_8f71
- P1 KL_tview@20 − KL_lateroll@29 +1.837 [+1.698, +1.970]. 다만 tview는 같은 29개에서도 lateroll보다 나쁘다(KL 1.818 대 0.858). 그래서 "여유" 상한 역할은 성립하지 않는다.
- P2 KL_tcache@29 − KL_lateroll@29 +0.792 [+0.682, +0.907]. tcache − tview @29는 −0.169 [−0.277, −0.060]이다.
- iso 예산(대 lateroll@29): tview 47.2 [45.1, inf](95.7%만 49 안에서 닿음), tcache 46.1 [43.7, 48.4], maskedkd 44.5 [42.7, 46.3].
- 가린 teacher 정확도 @29: lateroll 60.5, tcache 47.1, maskedkd 42.9, tview 43.1.
- 검산: lateroll KL 2.5129/0.8575/0.3739, maskedkd 예산 44.53, student 정확도 82.833·83.500.
- 예측: P1 하한 > 0은 맞았다. 예산 22~28개는 틀렸고, P2 CI ∋ 0도 틀렸다. 한계: 블록 범위(0–11 대 6–11)가 섞여 있다.

###### RESULTS.md L226 — 2026-11-05 라운드 468 — H-A204 — lateroll 충실도는 KD 학습 유무와 거의 무관  [긍정]
- CUB val 600장, seed 1, aug 시야 2개. analysis_cub_isokl_student_kdsource_1105_074004_0866
- P1 KL_lateroll@29(ce) − KL_lateroll@29(full) +0.004 [−0.032, +0.041]. KD 학습 유무의 차이는 불확실하다.
- P2 KL_lateroll@29(ce) − KL_tlate@29 −0.096 [−0.148, −0.045]. CE student의 lateroll도 teacher tlate보다 더 보존한다.
- iso 예산(대 full lateroll@29): ce lateroll 29.1, full e25 lateroll 30.7, tlate 31.6, maskedkd 42.9~44.5(세 student). e25 − final @29 +0.056 [+0.019, +0.091].
- 가린 teacher 정확도 @29: lateroll 60.4~61.0, tlate 59.3, maskedkd 42.9~47.3.
- 검산: full lateroll 0.8575, maskedkd 1.7313, tlate 0.9572(H-A203 0.9561과 0.001 차이). CE와 full의 최종 정확도는 81.0 대 82.8이다.
- 예측 두 개가 모두 맞았다. 읽기: 이 성질은 학습된 ViT 뒤 블록 attention 일반의 것으로 보인다.

###### RESULTS.md L227 — 2026-11-05 라운드 467 — H-A203 — teacher rollout의 열세는 대부분 블록 범위 탓  [중립]
- CUB val 600장, seed 1 full student, aug 시야 2개. analysis_cub_isokl_teacher_blockrange_1105_073039_d27c
- P1 KL_tlate@29 − KL_lateroll@29 +0.099 [+0.053, +0.150]. 블록 범위를 맞춰도 teacher 점수가 덜 보존한다. 다만 tview − lateroll 간격(+0.961)의 약 90%는 블록 범위로 설명된다.
- P2 KL_tlate@29 − KL_tview@29 −0.862 [−0.972, −0.749]. 앞 블록(0–5)을 빼면 좋아진다.
- iso 예산(대 lateroll@29): tlate 31.5 [30.4, 32.6](1.09배), tlast 41.0 [38.7, 43.3], tview 47.2, maskedkd 44.5. 대 lateroll@12는 tlate 15.0이다.
- @12 KL은 3.111 대 2.513이다. tlast − maskedkd @29는 −0.308 [−0.425, −0.184]다.
- 가린 teacher 정확도 @29: lateroll 60.5, tlate 59.3, tlast 49.6, tview 43.1, maskedkd 42.9.
- clean 시야 tlate 0.638 대 lateroll 0.624. maskedkd98 student의 tlate 예산은 32.0이다.
- 예측: P2는 맞았고, P1 CI ∋ 0은 틀렸다. 읽기: student lateroll은 teacher oracle과 거의 같은 충실도를 student 비용으로 얻는다.

###### RESULTS.md L228 — 2026-11-05 라운드 465 — H-A201 — Waterbirds online 대 frozen, 상대 예산 차이 불확실  [부정]
- Waterbirds val 1199장, seed 1·2·3. analysis_wb_isokl_frozen_online_1105_070513_3a69
- 그룹 2 iso 예산 online − frozen:
  - P1 final +5.82 [−1.75, +12.97] (52.39 대 46.57)
  - P2 e25 +4.33 [−4.81, +17.93] (51.73 대 47.40)
  - 둘 다 불확실하다. seed별 e25 +12.1/+21.4/−8.3, final +5.7/+12.4/+0.4.
- 그룹 2 aug K=29 KL(maskedkd/lateroll): online final 0.951/0.578, frozen final 0.634/0.432.
- 가린 teacher 정확도(maskedkd@29): online 19.0%, frozen 36.2%. clean 그룹 2 student 정확도: online 37.6~40.6, frozen 58.6~63.9.
- 기록: B_0 online − frozen final −4.26 [−6.91, −0.28], B_3 +5.04 [+0.75, +9.77], clean B_2 e25 +16.56 [+1.73, +27.42].
- 예측(P1·P2 하한 > 0)은 둘 다 틀렸다. 게이트 3의 "고리"는 상대 예산보다 절대 충실도에서 더 분명하다.

###### RESULTS.md L229 — 2026-11-05 라운드 464 — H-A200 — Waterbirds 소수 그룹 예산 간격이 학습 후반에 커지지 않음  [중립]
- Waterbirds val 1199장, seed 1 maskedkd@29·full@196 run의 e25·e50·final 스냅샷. analysis_wb_isokl_group_snapshots_1105_065201_d016
- 육지새 간격 G = B_1 − B_0의 final − e25:
  - P1 mk29: −5.07 [−10.53, +0.71] (19.39 → 14.32)
  - P2 full: −2.14 [−7.96, +3.01] (13.88 → 11.74)
  - P1 − P2: −2.93 [−10.13, +5.56]
- mk29의 e25→e50 −6.43 [−12.63, −0.48], e50→final +1.36 [−3.83, +7.01]. 물새 g2−g3는 e25→e50 −16.2 [−29.1, −3.8], e50→final +11.2 [+1.5, +22.2]다.
- mk29 clean 그룹 2 정확도: e25 39.9, e50 35.3, final 37.6(full 67.7/66.9/66.9). 붕괴는 e25 전에 이미 일어났다.
- aug K=29 maskedkd KL(그룹 2): mk29 0.885/0.886/0.949, full 0.506/0.576/0.550.
- 검산: final 정확도 87.239·91.326, full final B_1·B_0 50.05·38.31.
- 예측: P1 하한 > 0은 틀렸고, P2 CI ∋ 0은 맞았다.

###### RESULTS.md L230 — 2026-11-05 라운드 463 — H-A199 — cub_lt tail − head 예산 차이 불확실  [부정]
- cub_lt val 600장(head 300/tail 300), seed 1 full student. analysis_cub_lt_isokl_tail_budget_1105_064202_14f2
- P1 B_tail − B_head −1.56 [−4.96, +2.35] (43.57 대 45.13). nosink −1.16 [−4.41, +2.06], clean +0.04 [−4.89, +5.45], maskedkd29 student aug −3.65 [−6.38, +0.22].
- K=29 KL(aug, head/tail): maskedkd 1.70/1.81, lateroll 0.83/0.95, 차이 +0.88/+0.87. full teacher aug 정확도 77.7/76.0.
- 검산: student 정확도 65.333·62.833.
- 예측(하한 > 0)은 틀렸다. MaskedKD@29의 꼬리 손실(lateroll − maskedkd tail +5.78)은 이 예산 차이로 설명되지 않는다.

###### RESULTS.md L231 — 2026-11-05 라운드 462 — H-A198 — Waterbirds 소수 그룹에서 MaskedKD 규칙은 토큰이 더 듦  [긍정]
- Waterbirds val 1199장, seed 1 full student. analysis_wb_isokl_group_budget_1105_063238_cf23
- P1 B_2 − B_3(물새) +16.7 [+4.5, +45.9] (48.0개 대 31.3개). P2 B_1 − B_0(육지새) +11.7 [+6.7, +16.6] (50.1개 대 38.3개). 둘 다 하한 > 0이다.
- K=29 maskedkd − lateroll KL(그룹 0/1/2/3): +0.066/+0.204/+0.181/+0.024.
- 가린 teacher 정확도(aug): maskedkd@29 91.0/68.7/44.4/74.8, lateroll@29 95.3/84.7/55.6/76.3.
- nosink: P1 +20.1 [−2.9, +44.0](불확실), P2 +6.1 [+1.2, +12.2]. clean(+30.2, +18.9)과 maskedkd98 student(+19.7, +10.7)도 같은 방향이다.
- 주의: full teacher도 그룹 2 aug에서 56.4%만 맞힌다.
- 학습 기록(seed 1·2·3): lateroll@29 − maskedkd@29 WGA +25.3 [+19.9, +30.7], 정확도 +2.98 [+1.25, +4.70].

###### RESULTS.md L232 — 2026-11-05 라운드 461 — H-A197 — Aircraft에서도 iso-KL 예산이 같은 방향  [중립]
- Aircraft val 700장, seed 1 full student. analysis_aircraft_isokl_budget_1105_062032_1564
- P1 maskedkd@49 − lateroll@29 −0.064 [−0.149, +0.024]로 불확실하다. P2 maskedkd@69 − lateroll@29 −0.622 [−0.703, −0.544].
- iso-KL 예산(aug): maskedkd 대 lateroll@12 18.2 (1.52배), @29 47.5 [45.6, 49.7] (1.64배), @49 76.1 [72.7, 79.6] (1.55배). nosink 15.3 / 36.8 [35.6, 38.1] / 62.6(모두 약 1.27배). clean 48.4, maskedkd98 student 47.8.
- 학습 정확도(seed 1·2·3 짝): maskedkd@49 − lateroll@29 +0.67 [−1.64, +2.98], lateroll@29 − maskedkd@29 +1.00 [−3.97, +5.97]. 모두 불확실하다.
- 읽기: 같은 충실도의 토큰 비율은 세 데이터셋에서 1.34–1.64배다. sink를 뺀 비율은 CUB 1.29배, Aircraft 1.27배다. 49개 판정 자체는 불확실해 [중립].

###### RESULTS.md L233 — 2026-11-05 라운드 460 — H-A196 — CUB에서 iso-KL 예산 재현 (1.54배)  [긍정]
- CUB val 600장, seed 1 full student. analysis_cub_isokl_budget_1105_061104_7aeb
- P1 maskedkd@49 − lateroll@29 −0.172 [−0.237, −0.106]. P2 maskedkd@69 − lateroll@29 −0.541 [−0.604, −0.479]. 재현됐다.
- iso-KL 예산(aug): 대 lateroll@12 22.8 [21.9, 23.7] (1.90배), @29 44.5 [42.7, 46.3] (1.54배), @49 65.2 [62.8, 67.4] (1.33배). nosink 16.5 / 37.3 [35.7, 38.8] / 60.2 (1.38 / 1.29 / 1.23배). clean 42.7, maskedkd98 student 44.7.
- 읽기: lateroll@29는 MaskedKD 규칙보다 teacher 토큰을 Caltech 25%, CUB 35% 덜 쓴다. sink 회피가 약 7개를 맡는다. KL 충실도는 정확도가 아니다(CUB lateroll − maskedkd@29 val +1.2%p, H-A100).

###### RESULTS.md L234 — 2026-11-05 라운드 459 — H-A195 — CUB에서 절반 수축 이득 재현 안 됨  [부정]
- CUB val 600장, seed 1 student. analysis_cub_mass_shrink_1105_055717_e964
- P1 M=29 KL mass0.5 − uniform −0.007 [−0.040, +0.029]로 불확실하다(재현 안 됨).
- P2 mass0.5 − mass1.0 −0.131 [−0.177, −0.089].
- 수축 없는 배분은 고정 K보다 나쁘다(+0.125 [+0.061, +0.192]). 정보 이득 mass − shuffle은 −0.048 [−0.124, +0.024]다.
- M=12·49, clean, maskedkd98 student 판은 모두 불확실하다.
- 판정: 질량 문턱 이미지별 예산은 두 데이터셋 모두에서 고정 K를 확실히 넘지 못한다. 고정 K가 기본값이다.

###### RESULTS.md L235 — 2026-11-05 라운드 459 — H-A194 — Caltech에서 절반 수축(λ=0.5) 질량 배분이 고정 K보다 조금 나음  [긍정]
- Caltech val 2971장, seed 1 student. analysis_caltech_mass_shrink_1105_052938_a01c
- P1 M=29 mass0.5 − uniform −0.033 [−0.057, −0.008]. P2 mass0.5 − mass1.0 −0.041 [−0.067, −0.012]. 효과는 KL의 1.5%다.
- 볼록성 손해 shuffle − uniform: λ=0.5 +0.046, λ=1 +0.126. 정보 이득 mass − shuffle: −0.080, −0.119.
- M=49 −0.027 [−0.044, −0.010]. M=12는 모든 λ에서 나쁘다(λ=0.5 +0.051).
- clean −0.003, maskedkd98 student −0.024 [−0.049, +0.001]은 불확실하다. 가린 teacher 정확도 차 +0.35 [−0.42, +1.09]도 불확실하다. 평균 K²/M²는 1.018이다.
- CUB 재현(H-A195)은 실패했다(L234).

###### RESULTS.md L236 — 2026-11-05 라운드 457 — H-A193 — 질량 문턱 배분은 고정 K보다 더 보존하지 않음  [부정]
- Caltech val 2971장. analysis_caltech_mass_alloc_1105_051227_a85a
- P1 M=29 mass − uniform +0.008 [−0.034, +0.049]로 불확실하다. P2 mass − shuffle −0.119 [−0.166, −0.067]로, 이미지별 정보는 있다.
- shuffle − uniform +0.126(볼록성 손해). M=49: mass − uniform +0.009 [−0.020, +0.038], mass − shuffle −0.141.
- M=12: mass가 나쁘다(+0.101 [+0.062, +0.141], 가린 teacher 정확도 −2.1%p). clean M=29 +0.06 [+0.009, +0.120], M=49 +0.05.
- 배분 범위는 M=29에서 K 5–95 분위 15–40이다. 평균 K²/M²는 1.07이다.
- 판정: 이 질량 신호로는 FLOPs 효율이 높아지지 않는다. 고정 K가 기본값이다.

###### RESULTS.md L237 — 2026-11-05 라운드 456 — H-A192 — Caltech iso-KL 예산: MaskedKD는 약 39개(1.34배)면 lateroll@29 수준  [중립]
- Caltech val 2971장. analysis_caltech_isokl_budget_1105_050046_496d
- P1 maskedkd@49 − lateroll@29 −0.774 [−0.833, −0.714]. P2 maskedkd@69 − lateroll@29 −1.539 [−1.602, −1.478].
- 검산 aug K=29 KL: maskedkd 3.1545, nosink 2.5998, lateroll 2.1409. clean은 3.0984, 2.3551, 1.9576.
- iso-KL 예산(aug), 대 lateroll@12/29/49:
  - maskedkd 18.3 / 38.9 [38.3, 39.7] / 59.9 (1.52 / 1.34 / 1.22배)
  - nosink 14.0 / 34.3 / 57.0 (1.17 / 1.18 / 1.16배)
  - clean 38.9, maskedkd98 student 38.6
- maskedkd aug KL은 K 29→39에서 3.15→2.13이다.
- 예측: P1 하한 > 0은 틀렸고(반대 방향), P2 상한 < 0은 맞았다. 읽기: lateroll 이득은 teacher 토큰 약 10개(+34%)의 가치이고, 그 절반 남짓은 sink 회피다.

###### RESULTS.md L238 — 2026-11-05 라운드 455 — H-A191 — rollout "곱"의 몫은 대부분 잔차 항등에서 옴  [중립]
- Caltech val 2971장. analysis_caltech_rollout_identity_1105_045014_2410
- P1 rawprod − lateroll(K=29) +0.155 [+0.117, +0.194]. P2 avgall − avgnosink(K=29) +0.014 [−0.027, +0.058]으로 불확실하다.
- rawprod − avgnosink −0.059 [−0.113, −0.007]. rawprod에서 sink를 빼면 +0.090 나빠진다.
- top-29 sink 비율: maskedkd 0.47, avgall 0.25, lateroll 0.12, rawprod 0.05.
- P2를 K별로 보면 K=12 +0.091, K=49 −0.043이다.
- lateroll − avgnosink 간격 0.214 가운데 순수 곱이 0.06, 항등이 0.15를 맡는다. 선택기는 만들지 않았다(새 선택기 금지).

###### RESULTS.md L239 — 2026-11-05 라운드 454 — H-A190 — sink 제외 뒤 남는 간격의 약 절반은 블록 6–11 평균으로 닫힘  [중립]
- Caltech val 2971장, crop+flip 시야 2개, seed 1 full@196 student. analysis_caltech_sink_residual_depth_1105_043830_4d02
- P1 avgnosink − nosink(K=29) −0.245 [−0.290, −0.198]. P2 closure 0.533 [0.452, 0.614].
- crop K=29: KL은 MaskedKD 3.15, nosink 2.60, avgnosink 2.36, lateroll 2.14다. 가린 teacher 정확도는 30.8 / 38.5 / 42.8 / 46.6이다.
- 단일 블록: 블록 8·9·10(sink 제외)이 블록 11보다 낫고(−0.13 ~ −0.18), 블록 7은 +0.15다. rollnosink − lateroll은 +0.114 [+0.083, +0.143]이다.
- closure: clean 0.499, K=12·49 crop 0.63·0.52, maskedkd98 student 0.56.
- 간격 분해(crop, K=29, KL): sink 회피 0.55, 앞 블록 함께 쓰기 약 0.24, rollout 곱 약 0.21.

###### RESULTS.md L240 — 2026-11-05 라운드 453 — H-A189 — 학습 crop+flip 시야에서도 sink 회피가 가장 큰 몫  [긍정]
- Caltech val 2971장, seed 1 full@196 student. analysis_caltech_sink_aug_gap_1105_042900_b9e3
- P1 sink 비율 maskedkd − lateroll(K=29) +0.359 [+0.352, +0.365]. P2 closure 0.547 [0.501, 0.596]로, 하한이 0.5를 겨우 넘는다.
- aug − clean closure 변화: K=29 −0.104 [−0.172, −0.038], K=12 −0.24, K=49 −0.14.
- crop K=29 KL: MaskedKD 3.15, nosink 2.60, lateroll 2.14. 가린 teacher 정확도 30.8 / 38.5 / 46.6.
- sink 질량은 0.42 → 0.40이다. maskedkd98 student의 crop closure는 0.49 [0.44, 0.54]다. nosink − lateroll은 crop +0.46, clean +0.40이다.

###### RESULTS.md L241 — 2026-11-05 라운드 452 — H-A188 — crop 시야에서는 center 우위가 K=29에서 뒤집힘  [중립]
- Caltech val 2971장, seed 1 full@196 student. analysis_caltech_center_aug_fidelity_1105_041900_ccc4
- P1 aug KL lateroll − center(K=29) −0.281 [−0.367, −0.193]. P2 aug − clean 간격 변화 −0.419 [−0.510, −0.324].
- center KL은 1.82 → 2.42, lateroll은 1.96 → 2.14로 바뀐다.
- crop 가린 teacher 정확도(K=29): MaskedKD 30.8, center 42.0, lateroll 46.6.
- K=12 lateroll − center는 crop +0.30 [+0.21, +0.38], clean +0.84다. K=49는 −0.55다. crop K=49에서 center − MaskedKD는 +0.05 [−0.02, +0.12]다. maskedkd98 student는 −0.33, 변화 −0.48이다.
- 판정: K≥29 학습 시야에서 lateroll 우위는 위치 사전으로 설명되지 않는다. K=12에서는 center가 낫다.

###### RESULTS.md L242 — 2026-11-05 라운드 451 — H-A187 — clean 시야에서 center@K가 작은 K에서 가장 충실  [중립]
- Caltech val 2971장, clean, seed 1 full@196 student. analysis_caltech_center_fidelity_1105_040932_ef9f
- P1 KL lateroll − center(K=29) +0.138 [+0.037, +0.234]. P2 center 안 비율 lateroll − maskedkd +0.060 [+0.055, +0.065].
- K=12 +0.84, K=49 −0.23이다. MaskedKD 규칙은 K=29에서 무작위보다 조금 나쁘다(+0.12 [+0.02, +0.22]).
- lateroll − MaskedKD 간격 −1.14는 주로 sink 회피(closure 0.65)다. 위치 쏠림 차이는 작다.
- 사람 지시(10-31 17:30)대로, center 우위는 데이터 위치 편향이지 방법이 아니다.

###### RESULTS.md L243 — 2026-11-05 라운드 450 — H-A186 — Caltech에서 MaskedKD K=29는 예산의 0.48을 sink에 씀  [긍정]
- Caltech val 2971장, clean, seed 1 full@196 student, sink = 블록 10 출력 노름 > median + 3 MAD. analysis_caltech_sink_gap_1105_035910_bf90
- P1 sink 비율 maskedkd − lateroll +0.369 [+0.360, +0.377]. P2 closure 0.652 [0.594, 0.711].
- 이미지당 sink는 20.8개이고, 마지막 층 CLS attention의 0.42가 sink에 간다.
- closure는 K=12 0.90, K=49 0.55다. nosink − lateroll(K=29)은 +0.40 [+0.32, +0.47]이다. MaskedKD@98 student의 closure는 0.65다.
- 판정: CUB H-C10(0.79)과 같은 설명이 Caltech에서도 성립한다. nosink는 선택기가 아니다(CUB sinkfree는 정확도로 이어지지 않았다, H-C11).

###### RESULTS.md L244 — 2026-11-05 라운드 449 — H-A185 — lateroll − MaskedKD 간격은 학습 초기(e5)에 이미 있음  [긍정]
- Caltech val 2971장, seed 1 student 스냅샷 e5·e10·e20. analysis_caltech_snapshot_fidelity_1105_034847_3135
- 간격(e5 / e10 / final): −1.44 / −1.06 / −1.14.
- P1 full student e5 −1.438 [−1.532, −1.349]. P2 final − e5 +0.294 [+0.200, +0.383].
- full student에서 maskedkd 규칙 KL은 e5 → final −0.26 [−0.34, −0.18], lateroll은 +0.04 [−0.02, +0.09]다.
- maskedkd98 student에서는 maskedkd 규칙 KL이 +0.16 [+0.09, +0.24] 늘고, 간격 변화는 −0.10 [−0.19, −0.01]이다.
- 가린 teacher 정확도: lateroll 약 54%로 안정, maskedkd 32~39%.
- 판정: lateroll 우위는 학습 끝 student만의 성질이 아니다. seed 1 하나다.

###### RESULTS.md L245 — 2026-11-05 라운드 448 — H-A184 — Caltech K=29 간격의 96%는 TCKD  [중립]
- Caltech val 2971장, clean, seed 1 full@196 student. analysis_caltech_filter_dkd_1105_033847_67f1
- P1 lateroll − maskedkd TCKD −1.094 [−1.184, −1.003]. P2 wNCKD −0.050 [−0.068, −0.030].
- 가린 teacher p_true: maskedkd 0.296, lateroll 0.462, trustfilt 0.352. 가린 teacher 정확도: 35.9 / 54.5 / 42.7%(full teacher 92.6%).
- trustfilt − lateroll KL +0.696 가운데 TCKD가 +0.667이다.
- maskedkd@98 student 마스크: TCKD −0.984, wNCKD −0.044. K=98 간격은 −0.047이고, 그 가운데 비정답 몫이 32%다.

###### RESULTS.md L246 — 2026-11-05 라운드 447 — H-A183 — 마스크 충실도와 student 간격의 이미지 연관은 CE 대조와 구분 안 됨  [부정]
- Caltech val 2971장, seed 1 student. analysis_caltech_fidelity_student_gap_1105_032955_9b59
- P1 Spearman(F, G_mk) +0.071 [+0.027, +0.111]. P2 Spearman(F, G_mk) − Spearman(F, G_ce) −0.032 [−0.079, +0.013].
- F 평균 0.138, G_mk +0.010, G_ce +0.119 nats.
- F 상위/하위 삼분위의 정확도 차: full − maskedkd98 +1.72 / −0.10%p, full − ce +1.62 / +0.30.
- 다른 마스크로 바꾸면 ρ +0.06~+0.07이고, CE 대조 ρ는 +0.09~+0.11이다.
- 판정: 게이트의 좁은 FAIL(83.81 대 84.35)을 이미지별 충실도 손실로 설명할 근거가 없다.

###### RESULTS.md L247 — 2026-11-05 라운드 446 — H-A182 — Caltech K 곡선: 간격은 K=29에서 가장 큼  [중립]
- Caltech val 2971장, clean, seed 1 full@196 student. analysis_caltech_kcurve_fidelity_1105_032022_dd15
- lateroll − maskedkd KL(K 12 / 29 / 49 / 98): −0.50 / −1.14 / −0.49 / −0.05.
- P1 K=12 −0.503 [−0.595, −0.419]. P2 K=49 −0.487 [−0.549, −0.426]. P3 random − maskedkd K=29 −0.093 [−0.192, +0.006].
- random − maskedkd: K=12 −0.21 [−0.29, −0.13], K=49 +0.10 [+0.03, +0.17]. teacher_topk − maskedkd는 K=49에서 +0.42다.
- 가린 teacher 정확도(K 12/29/49): lateroll 15.2/54.5/78.9, maskedkd 9.2/35.9/69.6, random 11.3/36.1/66.7.
- 판정: Caltech에서 MaskedKD 규칙은 K ≤ 29에서 무작위보다 낫다는 근거가 없다.

###### RESULTS.md L248 — 2026-11-05 라운드 445 — H-A181 — 학습 시야에서도 lateroll·trustfilt가 MaskedKD보다 충실  [긍정]
- Caltech val 2971장 × crop+flip 시야 2개, seed 1 student. analysis_caltech_aug_fidelity_1105_030940_4124
- full@196 student aug KL: lateroll − maskedkd −1.013 [−1.080, −0.946], trustfilt − maskedkd −0.562 [−0.642, −0.484].
- 간격 변화: lateroll +0.131 [+0.039, +0.221], trustfilt −0.115 [−0.222, −0.007].
- teacher_topk − maskedkd: clean +0.183에서 aug −0.158 [−0.239, −0.082]로 부호가 바뀐다.
- K=98 aug: lateroll − maskedkd KL −0.068, 가린 teacher 정확도 +1.50 [+0.84, +2.19].

###### RESULTS.md L249 — 2026-11-05 라운드 444 — H-A180 — Caltech에서도 lateroll이 MaskedKD보다 soft label을 더 보존  [긍정]
- Caltech val 2971장, teacher 92.60%, seed 1 full@196 student. analysis_caltech_mask_fidelity_1105_025943_3e04
- K=29 KL 차이: lateroll − maskedkd −1.14 [−1.24, −1.05], trustfilt − maskedkd −0.45 [−0.55, −0.34].
- K=29 KL: maskedkd 3.10, trustfilt 2.65, lateroll 1.96, teacher_topk 3.28. 가린 teacher 정확도: 35.9, 42.7, 54.5, 32.8.
- student를 maskedkd@98이나 ce로 바꿔도 lateroll − maskedkd는 −1.03·−1.15다.
- K=98: −0.047 [−0.063, −0.032]. 가린 teacher 정확도 차이 +0.37 [−0.34, +1.11]은 불확실하다.
- 1단계 데이터셋(CUB·Aircraft·cub_lt)과 같은 방향이다. Caltech 제출 보류(QUEUE 11-03)는 그대로다.

###### RESULTS.md L250 — 2026-11-05 라운드 443 — H-A179 — trustfilt의 teacher 오답 구제 차이는 불확실  [부정]
- Waterbirds K=29, 12 run. analysis_wb_teacher_error_rescue_1105_025031_4d23
- 구제율 trustfilt − lateroll: +5.9 [−3.7, +15.5]%p로 불확실하다. 해침(teacher가 맞힌 이미지를 틀리게 함)은 +9.08 [+8.74, +9.42]%p로 확실히 높다.
- full teacher 오답은 79장이고, 그 가운데 47장이 group 2다.
- teacher 오답 이미지의 가린 teacher 정답 확률: trustfilt − lateroll +0.057 [+0.043, +0.071], group 2 +0.088 [+0.067, +0.108].
- group 2 해침: trustfilt 27.1%, lateroll 33.7%, maskedkd 72.5%. trustfilt − lateroll −6.6 [−25.8, +12.6].
- 12 run에서 구제율과 teacher 오답 따라 하기의 Spearman은 −0.664(p_lower 0.011)다. 전체 t_acc는 −8.1이다.
- 판정: "teacher 오답을 덜 물려받음"을 선택적 교정 신호로 설명할 근거가 없다.

###### RESULTS.md L251 — 2026-11-05 라운드 442 — H-A178 — Waterbirds trustfilt student는 WGA가 높지만 teacher에서는 더 멂  [중립]
- Waterbirds K=29, 24 run. analysis_wb_student_closeness_1105_024018_47b0
- trustfilt − Full KD WGA +5.26 [+3.40, +7.13].
- group 2 KL 차이 +0.036 [+0.029, +0.043]. group 2 이미지(133장) bootstrap으로는 [−0.004, +0.074]다.
- teacher의 group 2 정확도는 64.7%다.
- teacher 오답 따라 하기: trustfilt 70.0%, CE 71.3%, Full 79.3%(−9.3 [−12.9, −5.7]%p), maskedkd 82.3%.
- trustfilt − maskedkd(group 2) −0.157 [−0.210, −0.103].
- 해석(판정 아님): trustfilt의 WGA 이득은 teacher 오답을 덜 물려받는 쪽과 함께 간다.

###### RESULTS.md L252 — 2026-11-05 라운드 441 — H-A177 — Aircraft: 정확도가 같아도 trustfilt student가 teacher에 더 가까움  [중립]
- Aircraft K=29, 6 arm 18 run + full·ce 6 run. analysis_aircraft_student_closeness_1105_022942_c05d
- 정확도 차이 +0.29 [−1.87, +2.44].
- KL 차이 −0.144 [−0.196, −0.093], wNCKD −0.043 [−0.061, −0.025], TCKD −0.101 [−0.138, −0.065], top-1 일치율 +0.8 [−1.4, +3.0]%p.
- ce − maskedkd KL −0.150 [−0.234, −0.066]. 다른 규칙 − maskedkd는 −0.09 ~ −0.19다. trustfilt − lateroll은 +0.034 [+0.018, +0.050]이다.
- Spearman(student KL, 정확도) 18 run −0.554(p_lower 0.010).
- 예측(P1·P2 CI ∋ 0)은 틀렸다. 근접도는 진단값이다.

###### RESULTS.md L253 — 2026-11-05 라운드 440 — H-A176 — cub_lt: trustfilt student가 maskedkd student보다 teacher에 가까움  [중립]
- cub_lt K=29, 6 arm 18 run + full·ce 6 run. analysis_cub_lt_student_closeness_1105_022034_33ab
- KL 차이 −0.074 [−0.099, −0.049], tail −0.064 [−0.120, −0.007]. TCKD 몫 −0.066, wNCKD −0.008 [−0.014, −0.002].
- top-1 일치율 +1.6 [−3.2, +6.4]%p. teacher 오답 92장 일치율 −1.4 [−17.0, +14.1].
- Spearman(student KL, 정확도) −0.827(p_lower < 0.0001). 원문은 이것이 정확도 우위의 재진술에 가깝다고 적었다.
- arm 평균 student KL: full 1.067, v1 1.068, lateroll 1.070, rollout 1.132, trustfilt 1.153, maskedkd 1.227, teacher_topk 1.229, ce 1.342.
- full − lateroll −0.004 [−0.020, +0.013]. tail에서는 +0.042 [+0.014, +0.071]이다.
- 예측 "full이 모든 K=29 arm보다 가깝다"는 틀렸다. 나머지는 맞았다.

###### RESULTS.md L254 — 2026-11-05 라운드 439 — H-A175 — 학습 시점 스냅샷으로도 trustfilt 우위를 설명 못함  [부정]
- cub_lt K=29, trustfilt·maskedkd·lateroll seed 1·2·3 × e25·e50·final. analysis_cub_lt_filter_snapshot_kl_1105_021056_b5e3
- trustfilt − maskedkd: e25 +0.060 [−0.066, +0.187], e50 +0.107 [−0.004, +0.219].
- tail KL(세 스냅샷 평균) +0.230 [+0.104, +0.356]이다.
- student 정확도 간격: e25 +2.0, final +2.3.
- arm 평균 KL: trustfilt 1.148→1.145→1.152, maskedkd 1.088→1.037→1.157, lateroll 0.61~0.64.
- 예측 "P1 평균 음수"는 틀렸다. H-A171~175 전체로 보아도 설명되지 않는다.

###### RESULTS.md L255 — 2026-11-05 라운드 438 — H-A174 — trustfilt와 maskedkd는 KL 성분도 같음  [중립]
- cub_lt K=29, H-A171과 같은 18 run. analysis_cub_lt_filter_dkd_1105_020133_58c9
- 원 KL 차 −0.005, 분해 잔차 0.
- P1 TCKD −0.002 [−0.146, +0.142](t df 2). P2 wNCKD −0.003 [−0.014, +0.008].
- tail 300장: ΔTCKD +0.207 [+0.010, +0.404], ΔwNCKD +0.038 [+0.018, +0.058]. tail 정확도 trustfilt 47.33, maskedkd 44.00.
- trustfilt − lateroll: TCKD +0.429, wNCKD +0.113. CUB H-A160은 +0.411·+0.115로 약 4:1 비율이다.
- Spearman: TCKD–정확도 −0.558, wNCKD–정확도 −0.573, tail wNCKD–tail −0.622.
- 예측은 모두 맞았지만, 정확도 우위를 설명하지 못해 이 줄기를 닫는다.

###### RESULTS.md L256 — 2026-11-05 라운드 437 — H-A173 — 학습 crop+flip 시야 KL도 차이 불확실  [중립]
- cub_lt K=29, 18 run, val 600 × 시야 2개. analysis_cub_lt_aug_kl_1105_015210_1495
- 검산 clean 평균 KL: maskedkd 1.157, trustfilt 1.152.
- P1 trustfilt − maskedkd −0.187 [−0.375, +0.001]. seed별 −0.259, −0.195, −0.108.
- P2 Spearman(시야 평균 KL, 정확도) −0.721(p_lower 0.0005). clean은 −0.558이고, maskedkd를 빼면 −0.657(p_lower 0.005)이다.
- aug − clean (trustfilt − maskedkd) −0.183 [−0.271, −0.094]. teacher_topk − maskedkd −0.185 [−0.274, −0.097].
- arm aug − clean: teacher 영역 0.165~0.168, student 규칙 0.32~0.46.
- trustfilt − lateroll: aug +0.356 [+0.320, +0.391], clean +0.542.
- tail ρ −0.761. 시야 중앙값–정확도 ρ −0.699.
- 예측: P1 판정은 틀렸고, P2와 aug − clean 음수는 맞았다.

###### RESULTS.md L257 — 2026-11-05 라운드 436 — H-A172 — KL 분포 모양(중앙값)으로도 어긋남 설명 근거 없음  [중립]
- cub_lt K=29, 18 run. analysis_cub_lt_kl_shape_1105_014250_de8e
- P1 중앙값 KL trustfilt − maskedkd −0.123 [−0.410, +0.164]. seed별 −0.253, −0.081, −0.034.
- P2 Spearman(중앙값 KL, 정확도) −0.690(p_lower 0.001). maskedkd를 빼면 −0.604(p_lower 0.009)다.
- 다른 지표와 정확도의 상관: 중앙값 대 tail −0.728, KL > 1 비율 −0.655, 상위 10% 뺀 평균 −0.629, q90 −0.587.
- trustfilt − maskedkd q90 +0.097 [+0.090, +0.105]. tail 중앙값 +0.034 [−0.166, +0.234].
- trustfilt − lateroll: 중앙값 +0.213 [+0.199, +0.227], KL > 1 비율 +0.147 [+0.107, +0.187].
- seed 1은 중앙값 차가 −0.25로 가장 크고, 정확도 차도 +4.0으로 가장 크다.

###### RESULTS.md L258 — 2026-11-05 라운드 435 — H-A171 — cub_lt final K=29에서 충실도 KL이 run 정확도·tail 순위를 따름  [긍정]
- cub_lt K=29, 6 arm·18 run, random 없음. analysis_cub_lt_runlevel_fidelity_1105_013350_a195
- P1 Spearman(KL, 정확도) −0.558(p_lower 0.009). P2 Spearman(KL, tail) −0.618(p_lower 0.004).
- arm 판: KL–정확도 −0.829(p_lower 0.029), KL–tail −0.886(p_lower 0.016).
- 기타 상관: tail KL–tail −0.604, t_acc–정확도 +0.587, tail t_acc–tail +0.612.
- maskedkd를 뺀 판: −0.529(p_lower 0.024), −0.575(p_lower 0.012).
- arm 평균(KL / 정확도 / tail):

  | arm | KL | 정확도 | tail |
  |---|---|---|---|
  | lateroll | 0.610 | 65.28 | 49.78 |
  | trustmask_v1 | 0.627 | 65.83 | 50.33 |
  | rollout | 0.757 | 64.56 | 48.78 |
  | trustfilt | 1.152 | 64.67 | 47.33 |
  | maskedkd | 1.157 | 62.33 | 44.00 |
  | teacher_topk | 1.502 | 63.39 | 46.11 |

- random이 없고 maskedkd를 빼도 연결이 남은 첫 판이다. 남는 어긋남은 trustfilt다(KL은 maskedkd와 같은데 정확도는 +2.3).

###### RESULTS.md L259 — 2026-11-05 라운드 434 — H-A170 — Waterbirds: 전체 KL은 정확도를 따르지만 WGA와는 불확실, group 2 KL은 WGA를 따름  [중립]
- Waterbirds K=29, 6 arm·18 run. analysis_wb_runlevel_fidelity_1105_012428_a188
- P1 Spearman(KL, WGA) +0.135(p_lower 0.68, p_upper 0.33). P2 Spearman(KL, 정확도) −0.474(p_lower 0.027).
- group 2 KL–WGA −0.525(p_lower 0.016). group 2 가린 teacher 정확도–WGA +0.556(p_upper 0.011).
- maskedkd를 뺀 판: KL–WGA +0.461(p_upper 0.064), KL–정확도 −0.382(p_lower 0.073).
- arm 평균(KL / group 2 KL / WGA):

  | arm | KL | group 2 KL | WGA |
  |---|---|---|---|
  | trustfilt | 0.318 | 0.432 | 72.7 |
  | teacher_topk | 0.380 | 0.661 | 64.4 |
  | maskedkd | 0.322 | 1.250 | 38.6 |
  | lateroll | 0.169 | 0.522 | 63.9 |

- 판정: 평균 충실도는 WGA의 대리 지표가 되지 못한다. group별로 재야 한다.

###### RESULTS.md L260 — 2026-11-05 라운드 433 — H-A169 — Waterbirds group 2 필터 이미지 연결 불확실  [부정]
- Waterbirds K=29, lateroll·trustfilt seed 1·2·3. analysis_wb_filter_group_image_link_1105_011405_8536
- group 2 C −0.46 [−11.47, +9.64]%p. seed별 −7.07, −7.28, 0.00(t −4.78 [−15.07, +5.51]).
- group 2 평균 dT −6.52, dS −8.77%p.
- G+(22장) dS −7.6, G0(75장) −7.1, G−(36장) −13.0. G− 대비 −5.85 [−17.48, +6.62].
- 다른 group C: g0 +3.86 [0.00, +9.53], g1 +2.96 [−0.62, +6.77], g3 +3.16 [+0.35, +7.27], 전체 +3.14 [+0.54, +5.90].
- group 1에서 dT +18.53인데 student 손실은 +2.15%p다.
- 판정: 차이가 그룹 전체에 퍼져 있다.

###### RESULTS.md L261 — 2026-11-05 라운드 432 — H-A168 — Waterbirds group 2 MaskedKD 이미지 연결 불확실  [부정]
- Waterbirds K=29, lateroll·maskedkd seed 1·2·3. analysis_wb_mkd_group_image_link_1105_010444_b6a5
- group 2 C +10.67 [−1.40, +23.65]%p. seed별 +4.55, +5.08, +9.11(t +6.25 [+0.06, +12.43]).
- group 2 평균 dT +30.33, dS +25.31%p. G+(62장) dS +31.2, G0(65장) +20.5. G0의 full teacher 오답률은 0.51이다.
- 다른 group C: g3 +7.14 [+1.67, +13.93], g1 +3.72 [−0.30, +7.82], g0 +4.17 [0.00, +13.33](G+ 8장), 전체 +11.43 [+7.44, +15.72].
- 판정: group 2 붕괴는 그룹 전체에 퍼져 있다. cub_lt tail처럼 이미지 단위로 깔끔하게 갈리지 않는다.

###### RESULTS.md L262 — 2026-11-05 라운드 431 — H-A167 — e50 스냅샷에서도 연결 증가 불확실, 줄기(H-A163~167) 닫음  [중립]
- cub_lt tail, analysis_cub_lt_e50_tail_image_link_1105_005507_789c
- C_maskedkd final − e50 +7.68 [−1.14, +16.79]%p.
- e50: C_maskedkd +3.71 [−4.11, +11.50], C_frozen +7.09 [+0.07, +14.16]. final: +11.38, +3.95.
- e50 tail 정확도 30.7~42.3%(e25 12~19%).
- online − frozen: e50 −3.39 [−11.63, +4.80], final +7.44 [+0.22, +14.76]. 간격 변화 +10.82 [+1.63, +20.24](e25 판 +11.80).
- maskedkd seed별 e50 C: +12.17, −1.00, +0.29. 변화 t CI +6.77 [−11.18, +24.72]. head는 ±1.3 안이다.

###### RESULTS.md L263 — 2026-11-05 라운드 430 — H-A166 — e25 → final 연결 증가 불확실  [부정]
- cub_lt tail 300장. analysis_cub_lt_e25_tail_image_link_1105_004401_099d
- C_maskedkd final − e25 +7.65 [−0.51, +15.82]%p.
- e25: C_maskedkd +3.73 [−1.01, +8.74], C_frozen +8.09 [+2.97, +13.23]. final: +11.38, +3.95.
- online − frozen: e25 −4.36 [−9.11, +0.44], final +7.44 [+0.28, +15.60]. 간격 변화 +11.80 [+2.94, +20.88].
- frozen C 변화 −4.14 [−11.64, +3.64](seed t −6.50 [−10.94, −2.07]). maskedkd seed별 변화 +3.64 [−8.66, +15.94].
- e25 tail 정확도는 12~19%(final 40~52)이고, e25 dS는 +1.8·+2.0%p다.
- 판정: "학습 후반에 쌓인다" 읽기를 지지한다고 말할 수 없다.

###### RESULTS.md L264 — 2026-11-05 라운드 429 — H-A165 — frozen student 자기 마스크에서는 연결 불확실  [중립]
- cub_lt tail 300장. analysis_cub_lt_frozen_tail_image_link_1105_003415_1fa2
- frozen − lateroll tail C +3.95 [−2.46, +10.31]%p. maskedkd 짝 C +11.38 [+5.46, +17.85](H-A163 재현).
- C_maskedkd − C_frozen +7.44 [+0.28, +15.06], seed t +7.21 [+1.89, +12.53].
- frozen seed별 C: +2.59, +3.13, +4.42(t +3.38 [+1.03, +5.73]).
- tail 평균 dT: frozen +10.67, maskedkd +9.89%p.
- 읽기(시험 안 함): 연결의 큰 몫은 "그 마스크가 준 틀린 신호로 학습했다"에서 온다. "공통 원인" 읽기는 지지되지 않는다.

###### RESULTS.md L265 — 2026-11-05 라운드 428 — H-A164 — 필터 짝(trustfilt − lateroll)에서는 tail 연결 불확실  [부정]
- cub_lt tail 300장. analysis_cub_lt_filter_tail_image_link_1105_002427_58e7
- tail C +0.04 [−5.63, +5.49]%p. seed별 +1.76, +0.97, −6.94. head C −0.35 [−5.15, +3.96].
- Pearson(dT, dS) tail +0.034 [−0.081, +0.142].
- 필터는 tail 가린 teacher를 평균 14.3%p 더 틀리게 한다(maskedkd 짝은 9.9%p).
- dS: dT > 0(70장) +2.86, dT = 0(213장) +2.82%p. trustfilt tail 손실은 +2.44%p다.
- 판정: tail 연결은 maskedkd 짝 특유로 보인다.

###### RESULTS.md L266 — 2026-11-05 라운드 427 — H-A163 — cub_lt tail에서는 이미지 단위 연결이 있음  [긍정]
- cub_lt, tail 300장. analysis_cub_lt_mkd_tail_image_link_1105_001406_46a5
- tail C = mean dS[dT > 0] − mean dS[dT = 0] = +11.38 [+5.43, +18.04]%p. seed별 +10.89, +7.87, +13.00(t [+4.17, +17.00]).
- head C +0.53 [−3.67, +4.50].
- Pearson(dT, dS): tail +0.191 [+0.091, +0.295], head +0.038 [−0.099, +0.179].
- 평균 dT: tail 9.9, head 13.9%p. student 오답률 차: tail +5.8, head +0.1%p.
- dT > 0 tail 이미지(76장)의 full 오답률은 0.04다. student 오답률은 maskedkd 0.65, lateroll 0.51이다.
- 읽기: 데이터가 적은 tail 클래스에서는 가린 teacher의 틀린 신호가 student 오답으로 옮겨진다. KL 크기(H-A101에서 불확실)보다 argmax 변화가 더 잘 가른다.

###### RESULTS.md L267 — 2026-11-05 라운드 426 — H-A162 — maskedkd − lateroll 짝에서도 이미지 연결 불확실  [부정]
- CUB(analysis_cub_mkd_image_link_1105_000057_51c6), Aircraft(analysis_aircraft_mkd_image_link_1105_000102_96a3), K=29
- C: CUB +1.80 [−1.03, +4.80], Aircraft +1.95 [−0.96, +4.89]%p. dT > 0 이미지는 CUB 191장, Aircraft 239장이다.
- 가린 teacher를 평균 14.1·12.8%p 더 틀리게 하지만, student 오답률 차는 1.2·1.0%p다.
- Pearson(dT, dS): CUB +0.089 [−0.020, +0.194], Aircraft +0.120 [+0.040, +0.197].
- full 오답률: CUB 0.04 대 G0 0.21, Aircraft 0.10 대 0.30. 가린 teacher가 틀린 이미지에서 student 오답: CUB maskedkd 0.36~0.42 대 0.48~0.53.

###### RESULTS.md L268 — 2026-11-04 라운드 425 — H-A161 — 필터가 만든 가린 teacher 오답과 student 오답의 연결 불확실  [부정]
- CUB(analysis_cub_filter_image_link_1104_235031_948b), Aircraft(analysis_aircraft_filter_image_link_1104_235036_2084)
- C: CUB +1.44 [−2.04, +5.10], Aircraft +3.18 [−0.40, +6.84]%p. dT > 0 이미지는 CUB 128장, Aircraft 126장이다.
- Pearson(dT, dS): +0.059 [−0.028, +0.146]·+0.084 [−0.010, +0.170].
- 필터는 가린 teacher를 평균 11.7·5.5%p 더 틀리게 하지만, student 오답률 차는 0.5·0.7%p다.
- 가린 teacher가 틀린 이미지에서 student 오답: trustfilt 0.40 대 lateroll 0.50(CUB), 0.63 대 0.65(Aircraft).

###### RESULTS.md L269 — 2026-11-04 라운드 424 — H-A160 — 필터가 더하는 KL의 70~80%는 TCKD  [중립]
- CUB(analysis_cub_filter_dkd_1104_233853_052e), Aircraft(analysis_aircraft_filter_dkd_1104_233857_ee17). KL = TCKD + (1 − p_t)·NCKD (Zhao et al. 2022), 잔차 0.
- trustfilt − lateroll(같은 seed 짝 t, df 2):
  - TCKD: CUB +0.411 [+0.353, +0.470], Aircraft +0.176 [+0.161, +0.191]
  - wNCKD: +0.115 [+0.082, +0.148], +0.073 [+0.048, +0.098]
  - TCKD 몫: 0.78·0.71
- p_true −0.113·−0.051. 가린 teacher 정확도 −11.7·−5.5%p(Aircraft는 CI가 0을 조금 넘는다).
- CUB arm TCKD: trustfilt 0.78, maskedkd 0.86, rollout 0.45, lateroll 0.37. 그런데 run 정확도는 trustfilt 80.89, rollout 80.44다.
- 읽기: 이 범위에서 가린 teacher의 정답 확률은 student 정확도를 크게 정하지 않는 것으로 보인다(seed 잡음 수준이라 단정하지 않음).

###### RESULTS.md L270 — 2026-11-04 라운드 423 — H-A159 — 필터의 KL 손실은 온도로 줄지 않음 (모양 손실)  [중립]
- CUB(analysis_cub_filter_temp_1104_232744_95d3), Aircraft(analysis_aircraft_filter_temp_1104_232748_7aff)
- trustfilt − lateroll KL_cal: CUB +0.519 [+0.440, +0.598], Aircraft +0.237 [+0.198, +0.275]. 원 차이의 99%·95%가 남는다.
- τ*는 모든 arm에서 1.0–1.2다. 가린 teacher 엔트로피는 full보다 +0.59~+1.11 높다.
- 필터는 lateroll top-29의 38%(CUB)·23%(Aircraft)를 지운다. 보정 뒤 trustfilt − rollout은 +0.404·+0.043이다. arm 정확도 차는 1.2%p 안이다.
- 판정: H-A158의 CUB 순서 어김은 온도 보정으로 설명되지 않는다.

###### RESULTS.md L271 — 2026-11-04 라운드 422 — H-A158 — CUB K=29 final 18 run에서 충실도가 run 정확도 순위를 따름  [긍정]
- CUB K=29, 6 arm × seed 1·2·3. analysis_cub_runlevel_fidelity_1104_231615_11b3
- Spearman(KL, val acc): run −0.734(순열 p 0.0006), arm 평균 −0.886(p 0.019). random을 빼면 −0.539(p 0.022).
- 비정답 KL −0.746, 가린 teacher 정확도 +0.676.
- arm 평균 KL / 정확도: trustmask_v1 0.60 / 81.28, lateroll 0.62 / 81.39, rollout 0.74 / 80.44, trustfilt 1.15 / 80.89, maskedkd 1.22 / 80.22, random 2.61 / 74.94.
- 예외: trustfilt는 KL이 maskedkd 수준인데 정확도는 상위권이다. 상위 arm끼리의 순서는 seed 잡음(1.2%p 안) 수준이라 근거가 아니다.

###### RESULTS.md L272 — 2026-11-04 라운드 421 — H-A157 — Aircraft K=29 final 21 run에서 충실도가 run 정확도 순위를 따름  [긍정]
- Aircraft K=29, 7 arm × seed 1·2·3. analysis_aircraft_runlevel_fidelity_1104_230650_162b
- Spearman(KL, val acc): run −0.739(순열 p 0.0001), arm 평균 −0.893(p 0.0066). random을 빼면 −0.624(p 0.003).
- 비정답 KL −0.707, 가린 teacher 정확도 +0.703.
- arm 평균 KL / 정확도: lateroll 0.82 / 66.29, trustmask_v1 0.82 / 67.05, rollout 1.02 / 66.43, trustfilt 1.06 / 65.57, teacher_topk 1.40 / 65.48, maskedkd 1.55 / 65.29, random 2.98 / 63.24.
- KL 상위 넷의 정확도 차는 1.5%p 안이다. H-A2(seed 1, K=29 ρ −0.80)와 H-C4(CUB screen seed 0)를 3-seed final에서 재현했다.

###### RESULTS.md L273 — 2026-11-04 라운드 420 — H-A155·H-A156 — dG는 teacher 지도가 평평한 이미지에서 큼, 확신과는 무관  [중립]
- cub_lt(analysis_cub_lt_ttopk_image_why_1104_225439_be14), Aircraft(analysis_aircraft_ttopk_image_why_1104_225443_04dc)
- Spearman(mass_T, dG): cub_lt −0.175 [−0.257, −0.100], Aircraft −0.083 [−0.160, −0.012]. 부분 상관 −0.178·−0.081.
- Spearman(conf_T, dG): −0.016 [−0.100, +0.062]·−0.043 [−0.116, +0.031]. 비정답 엔트로피 −0.065·−0.020.
- cub_lt Spearman(conf, G) −0.12·−0.14. 평균 dG +0.62·+0.28(H-A147·148 재현).
- 예측: P1은 틀렸고(불확실), P2는 맞았다. |ρ| ≤ 0.18이라 dG의 작은 부분만 설명한다.

###### RESULTS.md L274 — 2026-11-04 라운드 419 — H-A153·H-A154 — 차이 patch의 가치는 특징 새로움·인접으로 설명되지 않음  [부정]
- cub_lt(analysis_cub_lt_ttopk_addone_why_1104_224331_4fdc), Aircraft(analysis_aircraft_ttopk_addone_why_1104_224335_8339)
- Spearman(nov_T, G): cub_lt −0.029 [−0.051, −0.008], Aircraft −0.021 [−0.043, +0.001].
- Spearman(adj, G): −0.032 [−0.052, −0.012]·−0.045 [−0.065, −0.025].
- teacher 집합 patch는 nov_T +0.086·+0.080, adj −0.69·−0.60이다(평균 0.34 대 0.95, 0.59 대 1.17). teacher cos_cls는 −0.056·+0.018이다.
- 예측: P1은 반만 맞았고(cub_lt만), P2는 틀렸다(부호 반대). 이미지 안 |ρ| < 0.05다.

###### RESULTS.md L275 — 2026-11-04 라운드 418 — H-A151·H-A152 — teacher 전용 patch는 하나씩 넣어도 덜 되돌림; 집합 손실은 patch 몫의 합  [중립]
- cub_lt(analysis_cub_lt_ttopk_addone_1104_223206_71fc), Aircraft(analysis_aircraft_ttopk_addone_1104_223210_648f)
- I = T29 ∩ R29(평균 17.0·20.0개)에 차이 patch를 하나씩 더해 비정답 KL G(I + p)를 쟀다.
- dM: cub_lt +0.048 [+0.028, +0.069], Aircraft +0.042 [+0.023, +0.060]. seed t 하한도 > 0이다. dM > 0인 이미지는 55%다.
- Spearman(dM, dG): +0.55 [+0.48, +0.62]·+0.65 [+0.59, +0.70]. 1 − J(+0.31·+0.14)보다 훨씬 강하다.
- |D| × dM은 약 0.58·0.37이고 dG는 0.62·0.28이다(대략적 비교, 판정 아님).
- 차이 집합 안에서 rollout 점수는 patch 가치를 예측하지 못한다(Spearman ≈ 0). 등록 예측의 맞고 틀림이 기록돼 있지 않아 [중립].

### 3.3 L276–L383: 분석에서 배운 것 후반
#### 개요
- 이 범위는 [claude]의 분석 기록 88항목이다(하위 줄은 상위 항목에 합침). 위쪽이 최신(2026-11-04 라운드 415)이고 아래로 갈수록 오래된 기록(2026-10-30, 라운드 번호 없음)이다. 학습 run이 아니라 대부분 학습 없이 val에서 잰 분석(analysis id)이고, 원문은 거의 모든 항목에 "분석이지 방법 주장 아님"을 붙인다.
- 11-04 기록(L276–L320, H-A60~H-A146대): MaskedKD@29의 손실이 가린 teacher가 soft label을 잃는 이미지에 몰리는지(H-A95~101), 손실이 특징(NCM)·여백에도 보이는지(H-A102~112), 비정답 모양 손실의 위치(H-A129·130), Waterbirds/cub_lt/Aircraft에서 online 되먹임 고리(H-A81~90), 학습 시야(crop+flip) 가린 teacher 목표(H-A77~80), cub_lt tail 손실이 머리 방향(정렬) 쪽이라는 분석(H-A71~76).
- 11-02~11-03 기록(L321–L340, H-A1~H-A27): lateroll(roll6) 마스크 대리 지표, Aircraft와 CUB의 충실도 차이 원인, KD 이득 측정력(H-A19·21), 학습 1스텝 실제 GPU 시간(H-A15·16).
- 10-30~11-01 기록(L341–L383, H-C·H-W): CUB 토큰 점수·rollout 깊이·필터 분석(H-C1a~H-C20), Waterbirds 대리 지표(최악 그룹 KL 등)와 그 실패(H-W13·14·15).
- 숫자는 원문 그대로 옮겼다. 출처 줄은 모든 항목 제목의 `RESULTS.md L번호`이다.

---

###### RESULTS.md L276 — 2026-11-04 라운드 415 — H-A145·146 — 비교 대상을 teacher_topk@29로 바꿔도 이미지 단위 연결(student 손실 ↔ 가린 teacher 손실)은 남는다  [긍정]
- 데이터셋: cub_lt, Aircraft. K=29. seed별 값 기록.
- analysis_cub_lt_signal_student_nt_link_ttopk_1104_215908_9f20, analysis_aircraft_signal_student_nt_link_ttopk_1104_215913_f206 (사전 등록 H-A145·146).
- 이미지별 Spearman(dS, dG) (maskedkd − teacher_topk): cub_lt +0.14 [+0.06, +0.22], Aircraft +0.20 [+0.13, +0.27]. seed별 +0.11~+0.15.
- 신호 차이 dG(maskedkd − teacher_topk): cub_lt −0.195 [−0.316, −0.078](teacher_topk가 비정답 모양을 더 잃음), Aircraft +0.196 [+0.089, +0.307].
- rollout − teacher_topk dG: cub_lt −0.62, Aircraft −0.28 (둘 다 상한 < 0).
- 가린 teacher 정확도(cub_lt·Aircraft): teacher_topk 56.7·49.9, rollout 70~71·56~60, maskedkd 57~63·48~52.
- student 쪽 dS: rollout − teacher_topk −0.043 [−0.065, −0.020]·−0.010 [−0.030, +0.008]; maskedkd − teacher_topk cub_lt +0.009 [−0.018, +0.036](불확실), Aircraft +0.122 [+0.093, +0.149].
- maskedkd − rollout 짝은 H-A131·132와 비슷(cub_lt +0.20, Aircraft +0.24).
- 판정: 이미지 단위 연결(ρ ≈ 0.1~0.2)만 확인. teacher 자기 rollout 상위 29개는 가린 teacher 충실도가 가장 높은 집합이 아니고, 신호 충실도의 run 평균 순서는 student 결과를 다 설명하지 못한다(추정). 분석이라 방법 주장 아님.

###### RESULTS.md L278 — 2026-11-04 라운드 414 — H-A143·144 — 같은 연결이 학습 view(crop+flip 고정 2개)에서도 보인다  [긍정]
- 데이터셋: CUB, Aircraft. K=29(top-29). e25·final student. seed 1·2·3.
- analysis_cub_mask_churn_teacher_rank_aug_1104_214633_4c99, analysis_aircraft_mask_churn_teacher_rank_aug_1104_214637_ac22.
- maskedkd 이미지 평균 d: CUB +0.011 [+0.001, +0.022](clean +0.040보다 작음), Aircraft +0.086 [+0.074, +0.098]. rollout −0.042·−0.012.
- 이미지별 Spearman(d, 신호 KL 변화) maskedkd: CUB +0.30 [+0.22, +0.37], Aircraft +0.30 [+0.23, +0.36](clean과 비슷). rollout −0.09·−0.04(불확실).
- 학습 view의 maskedkd 가린 teacher 정확도: CUB 50.7 → 48.6, Aircraft 39.0 → 36.0. rollout 55.6 → 56.7, 45.2 → 46.2.
- seed별 d: CUB +0.010·+0.017·+0.006, Aircraft +0.14·+0.15·−0.03.
- 판정: teacher 지도에서 더 멀어진 이미지일수록 가린 teacher 신호가 나빠진다, 두 데이터 같은 방향. 분석이라 방법 주장 아님.

###### RESULTS.md L280 — 2026-11-04 라운드 407 — H-A129·130 — 보정 뒤 maskedkd − rollout 비정답 모양 손실은 주로 teacher 혼동 상위 5 클래스 쪽  [중립]
- 데이터셋: CUB val 600장, Aircraft val 700장. run·온도 방식은 H-A127·128과 같음.
- analysis_cub_selector_nontarget_split_1104_202759_5a49, analysis_aircraft_selector_nontarget_split_1104_202803_57bc.
- 연쇄 법칙 분해: (상위 5 질량 + 상위 5 안의 모양) CUB +0.076 [+0.051, +0.102], Aircraft +0.120 [+0.094, +0.147]. 나머지 클래스 쪽 CUB +0.044 [+0.037, +0.051], Aircraft +0.011 [+0.009, +0.014]. 앞쪽 비율 CUB 0.64 [0.55, 0.70], Aircraft 0.91 [0.89, 0.93].
- 분해 합은 H-A127·128 값과 같음(+0.120, +0.132; 잔차 0). seed t CI도 모든 부분에서 0 제외.
- maskedkd − v1·trustfilt도 같은 모양(앞쪽 비율 CUB 0.61~0.62, Aircraft 0.90~0.92).
- 주의: 평균 p(H) CUB 0.81, Aircraft 0.91. CUB에서 나머지 쪽 몫(0.36)이 나머지 질량(0.19)보다 큼.
- Full 대비: rollout·trustfilt가 CUB 나머지 쪽만 조금 큼(+0.016·+0.025, 하한 > 0), 상위 5 쪽은 불확실. Aircraft는 두 부분 모두 불확실.
- 판정: 기술적 분해(판정 문구 기록 없음). 읽기(추정): student 마지막 층 attention 선택은 teacher가 헷갈리는 이웃 클래스 사이 비율과 그 질량을 덜 넘긴다. H-A113·114와 같은 방향. 분석이지 방법 주장 아님.

###### RESULTS.md L282 — 2026-11-04 라운드 398 — H-A111·112 — MaskedKD@29는 student 특징의 이미지별 클래스 여백을 Full@196보다 줄이고 CE보다도 낮춘다  [긍정]
- 데이터셋: CUB val 600장, Aircraft val 700장. run은 H-A109·110과 같은 9개씩.
- analysis_cub_feature_class_margin_1104_185131_3307, analysis_aircraft_feature_class_margin_1104_185136_2f8a.
- 여백(×100) Full − maskedkd: CUB +2.93 [+2.36, +3.49], Aircraft +3.94 [+3.36, +4.47]. maskedkd − CE: CUB −1.45 [−2.00, −0.88], Aircraft −3.02 [−3.56, −2.49] (이미지 bootstrap).
- seed t CI: CUB [+1.84, +4.01]·[−2.15, −0.74], Aircraft [+2.65, +5.23]·[−4.28, −1.76].
- Full − CE 여백 +1.48 [+1.13, +1.84], +0.92 [+0.61, +1.22].
- NC1 비(기록만): Aircraft Full − maskedkd −0.083 [−0.102, −0.063], maskedkd − CE +0.056 [+0.036, +0.075](seed t). CUB maskedkd − CE −0.016 [−0.027, −0.005], Full과의 차이 −0.003 [−0.012, +0.006](불확실).
- 판정: P1·P2 두 데이터 같은 방향(가설 지지; 내용은 MaskedKD에 불리). 가림 KD가 이미지를 가까운 다른 클래스 쪽으로 민다(추정). 분석이지 방법 주장 아님.

###### RESULTS.md L284 — 2026-11-04 라운드 397 — H-A109·110 — 가림 손실의 특징 NCM 부분이 가린 teacher KL 높은 이미지에 몰리는지 불확실  [부정]
- 데이터셋: CUB val 600장, Aircraft val 700장. run은 H-A105·106과 같은 9개씩.
- analysis_cub_mask_loss_ncm_fidelity_1104_183949_19d2, analysis_aircraft_mask_loss_ncm_fidelity_1104_183953_bf51.
- NCM 손실 Q5 − Q1: CUB +1.39 [−4.00, +7.25]%p, Aircraft −0.24 [−5.67, +4.95]%p.
- 같은 run logit 손실 Q5 − Q1 +5.83 [+0.44, +11.57], +6.19 [+1.46, +10.96](H-A97·95와 같음).
- 분위별 NCM 손실: CUB [1.94, 4.44, 0.56, 4.17, 3.33], Aircraft [3.33, 2.14, 4.52, 5.24, 3.10]. logit 손실 [−0.83, −0.83, −0.28, 4.44, 5.00], [−1.43, 1.67, 5.00, 3.81, 4.76].
- Spearman(KL, NCM 손실) +0.01 [−0.07, +0.09], −0.04 [−0.06, +0.08]. seed t도 둘 다 0 포함.
- 판정: P1 둘 다 거짓. 특징 손실은 분위마다 +2~5%p로 비슷 → 전역 표현 쪽 손실이라는 읽기와 맞음(추정, 주장 안 함).

###### RESULTS.md L285 — 2026-11-04 라운드 395 — H-A106 — Aircraft에서도 KD 이득과 가림 손실이 student 특징(NCM)에 보인다  [긍정]
- 데이터셋: Aircraft val 700장, final seed 1·2·3 run 9개(maskedkd@29는 H-A104와 같은 run).
- analysis_aircraft_kd_gain_feature_ncm_1104_181920_0135.
- NCM 차이: KD 이득(Full@196 − CE) +2.05 [+0.62, +3.52]%p, 가림 손실(Full@196 − MaskedKD@29) +3.67 [+1.95, +5.53]%p (이미지 bootstrap).
- seed t: 가림 손실 +3.67 [+1.92, +5.42](seed별 +4.14, +4.00, +2.86, 0 제외), KD 이득 +2.05 [−1.88, +5.97](+3.71, +1.86, +0.57, 0 포함).
- 등록 밖 기록: logit 차이 KD 이득 +1.62 [+0.29, +3.00], 가림 손실 +2.76 [+1.05, +4.52]; G − N 둘 다 불확실(−0.43 [−2.14, +1.43], −0.91 [−3.05, +1.24]).
- NCM 정확도 seed 평균 Full 67.86, CE 65.81, maskedkd 64.19 (logit 68.05, 66.43, 65.28). 다시 잰 val acc는 metrics와 9개 모두 같음.
- 판정: P1·P2 참. CUB·Aircraft 모두 maskedkd@29 NCM이 CE보다 낮은 방향(maskedkd − CE CI는 재지 않음).

###### RESULTS.md L286 — 2026-11-04 라운드 394 — H-A105 — CUB에서 KD 이득과 가림 손실이 student 특징(NCM)에도 보인다  [긍정]
- 데이터셋: CUB val 600장, H-A97과 같은 run 9개(final seed 1·2·3 같은 seed 짝).
- analysis_cub_kd_gain_feature_ncm_1104_181011_af48.
- NCM 차이: KD 이득 +1.78 [+0.39, +3.22]%p, 가림 손실 +2.83 [+1.17, +4.56]%p (이미지 bootstrap).
- 주의: seed t CI는 둘 다 0 포함(seed 3에서 NCM 차이 −0.17, 0.00).
- 등록 밖 기록: logit 차이 +0.50 [−0.56, +1.61], +1.50 [−0.06, +3.17]; logit − NCM 둘 다 불확실.
- NCM 정확도 seed 평균 Full 69.78, CE 68.00, maskedkd 66.95(maskedkd가 CE보다 낮음).
- 판정: P1·P2 참(seed 수준은 불확실). Full KD는 특징에 무언가를 옮기고 MaskedKD@29는 그것을 잃는다(추정, 인과 아님).

###### RESULTS.md L287 — 2026-11-04 라운드 392 — H-A103 — 균형 CUB에서 lateroll@29 − maskedkd@29 logit 이득과 특징 이득이 다른지 불확실  [부정]
- 데이터셋: CUB val 600장, K=29, H-A100과 같은 run 6개(final seed 1·2·3).
- analysis_cub_lateroll_feature_ncm_1104_175316_2b69.
- 평균 logit 이득 − NCM 이득 = −1.44 [−3.22, +0.22]%p.
- 등록 밖: NCM 이득 +2.61 [+1.22, +4.00](seed별 +2.67, +3.67, +1.50, t +2.61 [−0.08, +5.31]), logit 이득 +1.17 [−0.22, +2.44](seed t +1.17 [+0.75, +1.58]). NCM 정확도 66.95 대 69.56, logit 80.22 대 81.39.
- 판정: P1 거짓. 방향은 cub_lt tail(H-A102: logit +5.78, NCM 0.00)과 반대. 균형 CUB에서 lateroll 특징이 NCM으로 조금 낫다(일반 주장 안 함).

###### RESULTS.md L288 — 2026-11-04 라운드 393 — H-A104 — Aircraft에서 lateroll@29 − maskedkd@29 logit 이득과 특징 이득이 다른지 불확실  [부정]
- 데이터셋: Aircraft val 700장, K=29, H-A96과 같은 run 6개(final seed 1·2·3).
- analysis_aircraft_lateroll_feature_ncm_1104_180122_bdc4.
- 평균 logit 이득 − NCM 이득 = −1.52 [−3.52, +0.38]%p.
- 등록 밖: NCM 이득 +2.52 [+1.05, +4.10](seed별 +3.14, +4.00, +0.43, t +2.52 [−2.11, +7.16]), logit 이득 +1.00 [−0.52, +2.43](seed t +1.00 [−3.97, +5.97]). NCM 정확도 seed 평균 64.19 대 66.71, logit 65.28 대 66.29. 다시 잰 val acc는 6개 모두 metrics와 같음.
- 판정: P1 거짓. 균형 데이터 둘(CUB·Aircraft)은 NCM 이득 > logit 이득 방향(둘 다 CI ∋ 0), cub_lt tail만 반대. 주 대비가 세 번 모두 불확실 → 주장 안 함, H-A102~104 줄 닫음.

###### RESULTS.md L289 — 2026-11-04 라운드 391 — H-A102 — cub_lt lateroll@29의 tail 이득이 특징(NCM)에도 있는지 불확실  [부정]
- 데이터셋: cub_lt tail 300장, K=29, H-A101과 같은 run 6개(final seed 1·2·3).
- analysis_cub_lt_lateroll_tail_feature_1104_174430_706d.
- tail 평균 NCM 이득 = 0.00 [−2.33, +2.56]%p.
- 등록 밖: logit tail 이득 +5.78 [+3.22, +8.44], logit − NCM +5.78 [+2.00, +9.33]. seed별 tail NCM 이득 −2.67, +1.67, +1.00(t 0.00 [−5.80, +5.80]). tail NCM 정확도 두 방법 모두 54.67, tail logit 정확도 44.00 대 49.78. tail 이미지 예측이 tail 클래스에 떨어지는 비율 68.2% 대 71.3%. head NCM 이득 +1.67 [−0.11, +3.56], head logit 이득 +0.11.
- 판정: P1 거짓. lateroll tail 이득은 특징 차이보다 선형 머리의 tail 편향 차이와 더 맞음(추정; NCM은 클래스당 val 3장이라 거침).

###### RESULTS.md L290 — 2026-11-04 라운드 390 — H-A101 — cub_lt tail에서 lateroll 이득이 maskedkd 가린 teacher KL 분위 양 끝에서 다른지 불확실  [부정]
- 데이터셋: cub_lt tail 300장, K=29, final seed 1·2·3 같은 seed 짝, H-A100과 같은 코드.
- analysis_cub_lt_lateroll_cost_fidelity_1104_173507_2b0e.
- Q5 − Q1 = +5.00 [−3.12, +12.76]%p. tail 5분위 이득 [+5.56, −2.22, +9.44, +5.56, +10.56]%p(평균 +5.78, H-A67과 같음). Q1(maskedkd 가린 teacher 정확도 98.3%)에서도 +5.56.
- 등록 밖: seed별 tail C +6.67, +6.67, +5.00 → t +6.11 [+3.72, +8.50](df 2); head C +2.22 [−2.83, +7.35], 전체 C +4.17 [−0.61, +9.09]; tail − head 평균 이득 +5.67 [+2.33, +8.89](head +0.11). Q5 가린 teacher 정확도 lateroll 35.0% 대 maskedkd 7.2%. 다시 잰 val acc·tail acc 6개 모두 metrics와 같음.
- 판정: P1 거짓. lateroll cub_lt 이득은 거의 전부 tail이지만 이미지별 충실도 분위로는 위치가 갈리지 않는다(세 데이터 모두).

###### RESULTS.md L291 — 2026-11-04 라운드 389 — H-A100 — CUB에서 lateroll@29 이미지별 이득이 KL 분위 양 끝에서 다른지 불확실  [부정]
- 데이터셋: CUB val 600장, K=29, final seed 1·2·3, H-A96과 같은 코드.
- analysis_cub_lateroll_cost_fidelity_1104_172528_2a3c.
- Q5 − Q1 = +2.78 [−1.86, +7.72]%p. 5분위 이득 [−0.28, −0.56, +0.83, +2.78, +2.50]%p(평균 +1.06).
- 기록: seed별 C +3.33, +1.67, +3.33 → t +2.78 [+0.39, +5.17](df 2, 등록 밖). Spearman(KL 감소, 이득) +0.038 [−0.078, +0.090]. Q5 가린 teacher 정확도 lateroll 43.06% 대 maskedkd 8.89%. 손실 분위 maskedkd [−0.83, −0.83, −0.28, 4.44, 5.00], lateroll [−0.56, −0.28, −1.11, 1.67, 2.50]. lateroll 손실의 자기 KL 분위 Q5 − Q1 +6.94 [+2.34, +11.56].
- 판정: P1 거짓. Aircraft(H-A96 +1.43 [−2.95, +5.89])보다 KL 높은 쪽으로 기울었지만 두 데이터 모두 0 포함.

###### RESULTS.md L292 — 2026-11-04 라운드 388 — H-A99 — H-A98(CUB) 층화 대비가 Aircraft에서는 불확실  [부정]
- 데이터셋: Aircraft val 700장, H-A95와 같은 run 9개, final seed 1·2·3.
- analysis_aircraft_mask_cost_fidelity_strat_1104_171636_5a44.
- 확신 3분위 안 KL 높은 반 − 낮은 반 손실 층 평균 D = +3.26 [−0.19, +6.65]%p. 층별 +0.60, +6.61, +2.56%p. 층 안 확신 0.709 대 0.667, 0.989 대 0.983, 0.9998 대 0.9997.
- seed별 D +8.87, +0.60, −1.98 → t +2.50 [−11.60, +16.59]. 부분 Spearman(KL, 손실 | 확신) +0.025 [−0.025, +0.126]. 보조 D(CE 정답 seed 수 층, n 166·138·396) +4.97 [+0.13, +9.67](등록 밖).
- 판정: P1 거짓. Aircraft에서는 같은 방향이지만 난이도와 분리됐다고 말할 수 없음.

###### RESULTS.md L293 — 2026-11-04 라운드 387 — H-A98 — CUB에서 teacher 확신을 고정해도 MaskedKD@29 손실은 가린 teacher KL 높은 반에 많다  [긍정]
- 데이터셋: CUB val 600장, H-A97과 같은 run 9개, final seed 1·2·3.
- analysis_cub_mask_cost_fidelity_strat_1104_170817_ab9d.
- 층 평균 D = +5.00 [+1.92, +8.14]%p. 층별(확신 낮음→높음) +8.33, +5.67, +1.00%p. 층 안 확신 0.72 대 0.68, 0.986 대 0.981, 0.999 대 0.999.
- seed별 D +6.67, +4.67, +6.33 → t +5.89 [+3.23, +8.55](df 2). 보조(CE 정답 seed 수 층) D +7.23 [+0.68, +13.82].
- 단서: 부분 Spearman(KL, 손실 | 확신) +0.077 [−0.008, +0.152] 불확실. 확신 높은 층(≥0.997)에서는 +1.00으로 작음.
- 판정: P1 참. H-A97 결합은 난이도만으로 설명되지 않음(추정, 인과 아님). 학습 중에는 Full teacher KL을 볼 수 없다는 점은 그대로.

###### RESULTS.md L294 — 2026-11-04 라운드 386 — H-A97 — H-A95가 CUB에서 재현: MaskedKD@29 손실은 가린 teacher가 soft label을 잃는 이미지에 많다  [긍정]
- 데이터셋: CUB val 600장, final seed 1·2·3, H-A95와 같은 코드.
- analysis_cub_mask_cost_fidelity_1104_165915_959e.
- 이미지 평균 손실 +1.50%p. KL 5분위별 손실 [−0.83, −0.83, −0.28, 4.44, 5.00]%p, Q5 − Q1 +5.83 [+0.37, +11.62].
- Q4·Q5 가린 teacher 정확도 29.4%·8.9%.
- 단서: Spearman(KL, 손실) +0.069 [−0.005, +0.160], seed별 t +5.56 [−4.86, +15.98] 둘 다 불확실(seed별 Q5 − Q1 +10.0, +1.7, +5.0). KL과 teacher 확신 Spearman −0.46.
- 기록: 분위별 KD 이득(Full − CE) [−0.83, 0.56, 1.39, 1.94, −0.56]%p(평균 +0.50) → Q4·Q5에서 maskedkd@29가 CE보다 낮음(방향만). 다시 잰 val acc는 maskedkd s3만 1장 다름(80.33 대 80.17).
- 판정: P1 참. 결합은 선택 규칙 결함보다 이미지 난이도와 섞인 성질일 수 있음(추정).

###### RESULTS.md L295 — 2026-11-04 라운드 385 — H-A96 — Aircraft 같은 비용(K=29, 12.99 GFLOPs)에서 lateroll 이득은 maskedkd가 soft label을 잃는 이미지에 몰리지 않는다  [부정]
- 데이터셋: Aircraft val 700장, final seed 1·2·3 같은 seed 짝.
- analysis_aircraft_lateroll_cost_fidelity_1104_165052_3d58.
- 이미지 평균 이득 +0.90%p. 5분위별 이득 [−2.14, 3.10, −0.71, 5.00, −0.71]%p, Q5 − Q1 +1.43 [−2.95, +5.89].
- 기록: maskedkd KL Q5 이미지에서 lateroll 가린 teacher 정답률 39.5% 대 maskedkd 9.8%(평균 KL 0.82 대 1.55), 그 이미지 student 이득 −0.71%p. Spearman(KL 감소, 이득) +0.015 [−0.037, +0.112]. lateroll 자기 KL 분위 손실(Full − lateroll) Q5 − Q1 +5.00 [+0.40, +9.85]. lateroll s1·s2 다시 잰 val acc는 val_acc_last와 1장씩 다름.
- 판정: P1 거짓. 이미지별 teacher 신호 회복이 같은 이미지 student 정확도로 그대로 옮겨지지 않음(방향만).

###### RESULTS.md L296 — 2026-11-04 라운드 384 — H-A95 — Aircraft에서 MaskedKD@29 손실은 가린 teacher가 soft label을 잃는 이미지에 많다  [긍정]
- 데이터셋: Aircraft val 700장, final seed 1·2·3 같은 seed 짝.
- analysis_aircraft_mask_cost_fidelity_1104_164143_f8c7.
- 이미지 평균 손실 +2.76%p. KL(p_T ‖ q_K) 5분위별 손실 [−1.43, 1.67, 5.00, 3.81, 4.76]%p, Q5 − Q1 +6.19 [+1.72, +11.12].
- 단서: (1) Q1(KL 0.09, 가린 teacher 정확도 93%)과 나머지 차이, Spearman(KL, 손실) +0.043 [−0.014, +0.128]. (2) seed별 t +7.38 [−7.71, +22.47](seed 1 +13.6, seed 2 +7.1, seed 3 +1.4). (3) KL과 teacher 확신 Spearman −0.33.
- 기록: 분위별 KD 이득 [1.90, 1.90, 1.90, 0.48, 1.90]%p. Q3~Q5 손실(3.8~5.0%p) > KD 이득(약 1.9%p). 평균 maskedkd 65.29 대 CE 66.43. 다시 잰 val acc 9개 모두 val_acc_last와 같음.
- 판정: P1 참. 가린 teacher의 이미지별 충실도는 토큰 예산을 나눌 근거 후보(teacher 확신과 섞여 있음).

###### RESULTS.md L297 — 2026-11-04 라운드 383 — H-A94 — Aircraft 이미지별 KD 이득은 teacher가 덜 확신하는 이미지에 몰리지 않는다  [부정]
- 데이터셋: Aircraft val 700장, final seed 1·2·3 같은 seed 짝.
- analysis_aircraft_gain_teacher_conf_1104_163219_24af.
- 이미지 평균 KD 이득 +1.62%p. teacher 최대확률 5분위별 이득 [−0.24, 3.81, 2.14, 1.19, 1.19]%p, Q1 − Q5 −1.43 [−4.89, +1.95]. Spearman(확신, 이득) −0.037 [−0.064, +0.084]. seed별 t −1.43 [−10.82, +7.96].
- 기록: teacher가 맞힌 이미지 이득 +1.97%p, 틀린 158장 +0.42%p. Q1 teacher 정확도 41%, CE 26%. Q2 teacher 정확도 63%. 이 분석의 val acc(CE s1 66.00, Full s3 67.43)는 H-A93(65.57, 67.14)과 몇 장 다름(bf16 경로 차이로 보임).
- 판정: P1 거짓. H-A93과 합치면 이미지 한 장의 값만으로 Aircraft KD 이득 위치를 예측 못 함.

###### RESULTS.md L298 — 2026-11-04 라운드 377 — H-A88 — 중심 거리 대리 지표는 게이트 1 선택기들의 WGA 순위를 정하지 못한다  [중립]
- 데이터셋: Waterbirds K=29 final 18 run(6 선택기 × seed 1·2·3).
- analysis_wb_selector_position_1104_153811_20e4.
- 그룹 2 남긴 29개의 평균 중심 거리 vs val WGA Spearman −0.31 [−0.70, +0.26]. v0(trustfilt) − maskedkd 그룹 2 dist −0.094 [−0.140, −0.047].
- teacher_topk 그룹 2 dist 0.547 vs maskedkd 0.574(차이 −0.027 [−0.068, +0.015]), WGA 64.4 vs 38.6. v0 − lateroll dist +0.003 [−0.022, +0.028], WGA +8.77 [+4.07, +13.47]. lateroll − maskedkd −0.097.
- 기록: 전체 dist와 val 정확도 Spearman −0.64 [−0.84, −0.24](student 규칙 dist 0.45~0.48, maskedkd 0.57, teacher_topk 0.58).
- 판정: P1 거짓, P2 참(혼재). 중심 거리는 online·frozen 짝 안에서만 WGA와 맞고, v0가 lateroll 위에 더하는 몫(H-A57)은 위치로 설명되지 않음.

###### RESULTS.md L299 — 2026-11-04 라운드 382 — H-A93 — 멘토의 뒤집힌 U자는 Aircraft에서도 보이지 않는다  [부정]
- 데이터셋: Aircraft val 700장, CE student final seed 1·2·3, 같은 seed 짝.
- analysis_aircraft_inverted_u_1104_162332_2b9a.
- 이미지 평균 KD 이득 +1.71%p. CE rollout–teacher rollout Spearman 일치도 5분위별 이득 [2.62, 0.71, 3.10, −0.48, 2.62]%p. 가운데 3분위 − Q1 −1.51 [−5.48, +2.24], 가운데 − Q5 −1.51 [−4.79, +1.82]. Spearman(일치도, 이득) −0.008.
- 기록: seed별 t로는 가운데 − Q5 −1.51 [−2.74, −0.28](가운데가 오히려 낮음, df 2).
- 판정: 두 데이터(CUB H4, Aircraft)에서 attribution 일치도는 이미지별 KD 이득을 예측하지 않는다.

###### RESULTS.md L300 — 2026-11-04 라운드 381 — H-A92 — Aircraft에도 H-A90의 attention 차이가 없다  [긍정]
- 데이터셋: Aircraft, v0@29·lateroll@29 student final seed 1·2·3, e25·e50·final.
- analysis_aircraft_filter_snapshots_1104_161434_157c.
- 전체 val q_L 차이(v0 − lateroll) final +0.001 [−0.036, +0.038], e25 −0.008, e50 −0.002. (Waterbirds 그룹 2는 +0.175.) student 정확도 차이 final −0.005 [−0.031, +0.021](metrics val acc 차이 −0.71과 같은 쪽).
- 판정: P1 참(CI ∋ 0), P2 참 — 등록 예측(차이 없음)이 지지됨. 내용은 음성: v0의 attention 이동은 v0가 WGA를 올린 Waterbirds에서만 보이고, 평균 정확도·FLOPs 주 질문에서는 v0가 lateroll에 더하는 것이 없다.

###### RESULTS.md L301 — 2026-11-04 라운드 380 — H-A91 — cub_lt에는 H-A90의 attention 차이가 없고 남은 차이는 반대 방향  [중립]
- 데이터셋: cub_lt, v0@29·lateroll@29 student final seed 1·2·3.
- analysis_cub_lt_filter_snapshots_1104_160528_ffe5.
- tail 가린 teacher q_L 차이(v0 − lateroll) final −0.011 [−0.020, −0.003], e25 −0.010 [−0.030, +0.010]. student tail 정확도 차이 final −0.024 [−0.054, +0.005]. H-A67 v0 − lateroll tail −2.44(불확실).
- 판정: P1 거짓(CI 상한 < 0), P2 참(혼재). v0 학습의 attention 효과는 데이터에 따라 다름. 인과 아님.

###### RESULTS.md L302 — 2026-11-04 라운드 379 — H-A90 — v0 학습이 student late-block attention을 바꾸는 일은 e25에 시작해 e50까지 자란다  [중립]
- 데이터셋: Waterbirds, v0@29·lateroll@29 student final seed 1·2·3, e25·e50·final.
- analysis_wb_filter_snapshots_1104_155628_6d71.
- 그룹 2 q_L 차이: e25 +0.097 [+0.044, +0.150], e50 +0.169 [+0.102, +0.235], final +0.175 [+0.104, +0.246]. final − e25 +0.078 [+0.052, +0.104].
- lateroll student 그룹 2 q_L 0.559 → 0.523 → 0.510, v0 student 0.656 → 0.692 → 0.685. 그룹 0 final −0.036.
- student 그룹 2 정확도 차이 e25 −0.028 [−0.276, +0.221], final +0.088 [+0.041, +0.135].
- 판정: P1 참, P2 거짓(혼재). attention 차이가 정확도 차이보다 먼저 보인다(방향만). 측정이 teacher q_y 쪽으로 기울어 있음(순환).

###### RESULTS.md L303 — 2026-11-04 라운드 378 — H-A89 — teacher 영역 필터는 가린 teacher의 정답 확률을 지키지 않고 오히려 낮춘다  [부정]
- 데이터셋: Waterbirds v0@29 final student 3개.
- analysis_wb_filter_marginal_1104_154650_cd6f.
- 그룹 2: d_L +0.128 [+0.096, +0.160], d_V +0.000 [−0.061, +0.061], d_V − d_L −0.128 [−0.163, −0.093]. 그룹 2 − 그룹 0 차이 −0.096 [−0.131, −0.060].
- 그룹 2 q_V 0.557 vs q_L 0.685, Full 0.636. 기록: lateroll student 그룹 2 d_V − d_L +0.013 [−0.043, +0.070]. 필터 없는 lateroll 규칙 그룹 2 q_L v0 student 0.685, lateroll student 0.510, 같은 seed 차이 +0.175 [+0.104, +0.246].
- 판정: P1·P2 거짓(반대 방향), 등록 해석 규칙 밖. v0의 WGA 이득(+8.77, H-A57)은 q_y 보존에서 오지 않음; 필터가 학습 중 student attention을 바꾼 것으로 보임(추정).

###### RESULTS.md L304 — 2026-11-04 라운드 376 — H-A87 — H-A86의 바깥 쪽 이동은 cub_lt에서는 보이지 않는다(음성 대조)  [긍정]
- 데이터셋: cub_lt final seed 1·2·3.
- analysis_cub_lt_swap_position_1104_152849_2393.
- M∖F − F∖M 정규화 중심 거리: 전체 −0.020 [−0.057, +0.016], tail −0.050 [−0.117, +0.018]. (Waterbirds 그룹 2 +0.135, 그룹 0 +0.229.)
- 기록: d_M 전체 +0.112 [+0.088, +0.135], d_F − d_M −0.005 [−0.054, +0.044]. |M∖F| 6.5개(Waterbirds 그룹 2 11.9개).
- 판정: P1·P2 참. 바깥 쪽 이동은 고리가 있던 Waterbirds에서만 크다 → H-A86의 배경 읽기 유지.

###### RESULTS.md L305 — 2026-11-04 라운드 373 — H-A84 — Waterbirds 그룹 2 가린 teacher 붕괴는 teacher rollout 근거 질량(cov)으로 설명되지 않는다  [긍정]
- 데이터셋: Waterbirds.
- analysis_wb_cov_adjusted_gap_1104_150123_719c.
- cov 5분위 재가중 q_y 차이 −0.152 [−0.207, −0.097], 원 차이 −0.156 [−0.217, −0.095], 보정 − 원 +0.004 [−0.002, +0.011].
- Spearman(cov, q_y) 그룹 2 maskedkd 0.113 [0.032, 0.193]. Jaccard 그룹 2 0.43 [0.38, 0.47], 그룹 0 0.36, 그룹 1 0.52, 그룹 3 0.49. t_acc 보정 차이 그룹 2 −0.196 [−0.216, −0.175](원 −0.198), 그룹 3 −0.060 [−0.101, −0.020]. 그룹 0 q_y +0.030 [+0.028, +0.033].
- 판정: P1·P2 참. 고리는 근거의 양이 아니라 남긴 토큰 내용을 바꾼다; H-A81·82의 "물려받음" 읽기에 단서.

###### RESULTS.md L306 — 2026-11-04 라운드 375 — H-A86 — online maskedkd@29만 남긴 해로운 토큰(M∖F)은 가장자리 쪽이다  [긍정]
- 데이터셋: Waterbirds.
- analysis_wb_swap_position_1104_151937_1606.
- 그룹 2 중심 거리 차이 +0.135 [+0.070, +0.201](M∖F 0.667, F∖M 0.532). 그룹 2 안 Spearman(바깥, d_M) −0.201 [−0.327, −0.076].
- 그룹 0 +0.229 [+0.099, +0.359](H-A85 d_M +0.124), 그룹 1 +0.075, 그룹 3 +0.072(둘 다 CI 0 포함). 바깥 2칸 고리 비율 차이 그룹 2 +0.258 [+0.121, +0.395].
- 판정: P1·P2 참. 고리는 student attention을 배경 쪽으로 끈다(위치는 대리 지표, FG/BG 라벨 아님).

###### RESULTS.md L307 — 2026-11-04 라운드 374 — H-A85 — Waterbirds 그룹 2에서 M∖F 토큰은 가린 teacher를 라벨에서 밀어낸다  [중립]
- 데이터셋: Waterbirds.
- analysis_wb_swap_marginal_1104_151017_a32a.
- 공통 토큰 I(평균 17.1개)에 M∖F 추가 시 그룹 2 q_y −0.144 [−0.157, −0.131], F∖M 추가 +0.012 [−0.040, +0.064].
- d_M 그룹 0 +0.124, 그룹 1 +0.058, 그룹 3 +0.040 [−0.043, +0.124]. d_M < 0 이미지 비율 그룹 2 77%, 그룹 0 4%. 그룹 0 d_F − d_M −0.030 [−0.033, −0.028]. 그룹 2 d_F − d_M +0.156 [+0.095, +0.217].
- 판정: P1 참, P2 거짓(혼재). 등록 해석 "고리가 끌어들인 토큰은 반대 클래스 근거를 싣는다(능동적 해)". FG/BG 내용 확인 못 함.

###### RESULTS.md L308 — 2026-11-04 라운드 372 — H-A83 — cov 측정은 Waterbirds에서 게이트 3 행동 고리와 같은 쪽 차이를 본다(양성 대조)  [중립]
- 데이터셋: Waterbirds final seed 1·2·3, maskedkd@29 vs maskedkd_frozen@29.
- analysis_wb_feedback_cov_1104_145250_e90f.
- final cov 전체 −0.0052 [−0.0077, −0.0027], 그룹 2 −0.0051 [−0.0075, −0.0027]. (final − e25) −0.0002 [−0.0090, +0.0085]. cub_lt 차이 +0.0014 [−0.0022, +0.0049]. 균등 선택 0.148 대비 0.169 vs 0.174.
- 가린 teacher 그룹 2 t_acc −0.198 [−0.237, −0.159], q_y −0.156 [−0.217, −0.095]. 전체 t_acc −0.024 [−0.030, −0.019].
- 기록: maskedkd − full cov −0.0080 [−0.0096, −0.0064], maskedkd − ce −0.0068 [−0.0100, −0.0036], full − ce +0.0012 [−0.0036, +0.0060]. e25 전체 cov −0.0050 [−0.0135, +0.0035], 그룹 2 t_acc −0.193 [−0.326, −0.060].
- 판정: P1·P3 참, P2 거짓(혼재). 측정은 고리를 본다 → H-A81·82 "물려받음" 유지. 고리는 e25 이전에 생김.

###### RESULTS.md L309 — 2026-11-04 라운드 371 — H-A82 — cub_lt에서 자기 선택 학습 maskedkd@29는 frozen보다 teacher 근거를 덜 덮지 않는다  [부정]
- 데이터셋: cub_lt final seed 1·2·3, val 600장.
- analysis_cub_lt_feedback_snapshots_1104_144312_9be8.
- final cov 차이 +0.0014 [−0.0022, +0.0049], (final − e25) −0.0023 [−0.0087, +0.0040].
- 기록: maskedkd − full final cov +0.0038 [+0.0032, +0.0043], q_y +0.049 [+0.022, +0.075], t_acc +0.043 [+0.007, +0.079]; student 정확도 maskedkd − frozen +0.013 [+0.004, +0.021]. 모든 student cov 0.176~0.183(균등 29/196 = 0.148).
- 판정: P1·P2 거짓 → "표현 수준에서도 물려받음 쪽". 게이트 3 행동 결과(H-A66 online − frozen tail +2.22, 불확실)와 같은 방향, Aircraft(H-A81)와 같은 답.

###### RESULTS.md L310 — 2026-11-04 라운드 370 — H-A81 — Aircraft에서 maskedkd@29 student 선택은 full@196 student보다 teacher 근거를 덜 덮지 않는다  [부정]
- 데이터셋: Aircraft final seed 1·2·3, 9 run × e25·e50·final, val 700장. 사전 등록 664e808.
- analysis_aircraft_feedback_snapshots_1104_143412_446a.
- final cov 차이 +0.014 [−0.012, +0.039], (final − e25) −0.001 [−0.027, +0.024].
- 기록: e25 cov +0.015 [+0.008, +0.022], 가린 teacher t_acc +0.071 [+0.036, +0.106]. ce만 cov final − e25 −0.019 [−0.033, −0.006].
- 판정: 고리 없음 → cub_lt(H-A66)의 "물려받음"과 같은 쪽. 분석이라 주장 아님.

###### RESULTS.md L311 — 2026-11-04 라운드 369 — H-A80 — Aircraft에서는 학습 시야 가린 teacher 정답 확률이 val 정확도 순위를 clean보다 잘 따르지 않는다  [중립]
- 데이터셋: Aircraft K=29, seed 1·2·3, 6 팔 18 run, val 700장 × 2 시야. 사전 등록 3de1535.
- analysis_aircraft_aug_targets_1104_142404_36f5.
- Spearman aug 0.51 [−0.02, 0.84] vs clean 0.57 [0.01, 0.89], 차이 −0.06 [−0.23, +0.07].
- (teacher_topk − maskedkd q_y_all) aug − clean +0.054 [+0.012, +0.097](clean +0.017 → aug +0.072). 다른 팔 − maskedkd의 aug − clean +0.010~+0.015(불확실).
- q_y_all clean → aug: maskedkd 0.418 → 0.292, teacher_topk 0.436 → 0.363, rollout 0.512 → 0.400, v0 0.511 → 0.400, v1 0.562 → 0.446, lateroll 0.562 → 0.446; full teacher 0.748 → 0.715. v0 − teacher_topk clean +0.076 → aug +0.036(aug − clean −0.039 [−0.047, −0.032]).
- val_acc − maskedkd(모두 CI 0 포함): v1 +1.76, rollout +1.14, lateroll +1.00, v0 +0.29, teacher_topk +0.19.
- 판정: P1 거짓, P2 참(혼재). 학습 시야의 순위 이점은 cub_lt(H-A78)에서만 → 일반 규칙으로 쓰지 않음.

###### RESULTS.md L312 — 2026-11-04 라운드 368 — H-A79 — Waterbirds에서도 학습 시야 최악 그룹 정답 확률이 WGA 순위를 clean보다 잘 따른다  [긍정]
- 데이터셋: Waterbirds K=29, seed 1·2·3, 6 팔 18 run, val 1199장 × 2 시야. 사전 등록 870ce4f.
- analysis_wb_aug_targets_1104_141452_e3d5.
- Spearman aug 0.65 [0.24, 0.94] vs clean 0.44 [−0.09, 0.84], 차이 +0.21 [−0.12, +0.71](불확실).
- q_y_wg clean → aug: teacher_topk 0.426 → 0.580, v0 0.557 → 0.642, maskedkd 0.247 → 0.246, rollout 0.570 → 0.513, v1 0.508 → 0.411, lateroll 0.513 → 0.411; full teacher 0.636 → 0.565.
- P2: v0 − teacher_topk q_y_wg aug +0.062 [+0.038, +0.086](clean +0.131). 기록: v0 − lateroll q_y_wg clean +0.044 [−0.035, +0.123] → aug +0.231 [+0.167, +0.295]. Spearman(q_y_all, val_acc) clean 0.38 [−0.13, 0.80], aug 0.32 [−0.18, 0.77].
- 판정: P1·P2 참(순위 차이 자체 CI는 0 포함). 학습 시야에서 student 쪽 규칙은 소수 그룹 목표가 더 무너지고 warp한 teacher 지도 규칙은 덜 무너짐.

###### RESULTS.md L313 — 2026-11-04 라운드 367 — H-A78 — cub_lt 학습 시야 결과는 주 지표(전체 정확도) 쪽에도 같은 방향  [긍정]
- 데이터셋: cub_lt K=29, 21 run, val 600장 × 2 시야. 사전 등록 54350b6.
- analysis_cub_lt_aug_targets_all_1104_140518_2466.
- Spearman(전체 q_y, val 정확도) aug 0.70 [0.45, 0.89] vs clean 0.56 [0.26, 0.84], 차이 +0.13 [−0.02, +0.33](불확실).
- (teacher_topk − maskedkd q_y_head) aug − clean +0.049 [+0.010, +0.088](clean −0.007 → aug +0.042); q_y_all −0.056 → +0.008(aug − clean +0.064 [+0.033, +0.095]). v0 − maskedkd q_y_all aug +0.060 [+0.014, +0.105]. rollout aug − clean −0.038 [−0.064, −0.013]; v1·lateroll −0.006, −0.009.
- val_acc − maskedkd: v1 +3.50 [+0.60, +6.40], lateroll +2.94 [+0.90, +4.99], rollout +2.22 [+0.89, +3.55], v0 +2.33 [−1.25, +5.92], teacher_topk +1.06 [−2.70, +4.81].
- 판정: P1·P2 참. 앞으로 가린 teacher 목표 분석은 학습 시야로도 잰다.

###### RESULTS.md L314 — 2026-11-04 라운드 366 — H-A77 — cub_lt teacher 영역 규칙의 목표 결손은 clean 시야에서만 커 보이고 학습 시야에서는 거의 사라진다  [긍정]
- 데이터셋: cub_lt K=29, 21 run, val 600장(tail 300) × 2 시야. 사전 등록 2586f64.
- analysis_cub_lt_aug_targets_1104_135628_0c83.
- P1: (teacher_topk − maskedkd q_y_tail) aug − clean +0.080 [+0.056, +0.104]; clean −0.105 [−0.148, −0.062] → aug −0.025 [−0.045, −0.006]. v0 − maskedkd clean −0.030 [−0.066, +0.006] → aug +0.028 [+0.002, +0.054]; attn −0.033 → +0.008 [−0.009, +0.024]. rollout aug − clean −0.044 [−0.064, −0.024], lateroll −0.020 [−0.052, +0.013], v1 −0.010 [−0.049, +0.028].
- P2: Spearman(q_y_tail_aug, val tail) 0.69 [0.42, 0.89] vs clean 0.44 [0.01, 0.78]; 차이 +0.25 [−0.01, +0.59].
- 기록: t_acc_tail aug 0.63 vs clean 0.48. full teacher p_y_tail clean 0.80, aug 0.71. q_y_tail clean → aug: maskedkd 0.528 → 0.400(−0.128), teacher_topk 0.423 → 0.374(−0.048), v0 0.498 → 0.428, v1 0.631 → 0.493, lateroll 0.634 → 0.486.
- 판정: P1·P2 참. H-A76이 열어 둔 엇갈림의 상당 부분은 시야 차이. 학습 시야에서 maskedkd 선택이 가장 크게 무너짐.

###### RESULTS.md L315 — 2026-11-04 라운드 365 — H-A76 — teacher 영역 규칙의 tail이 낮지 않은 이유는 dark knowledge 보존이 아니다  [부정]
- 데이터셋: cub_lt K=29, 21 run, val 600장(tail 300). 사전 등록 8992bbf.
- analysis_cub_lt_offtarget_fidelity_1104_134712_6b8a.
- P1: teacher_topk − maskedkd off_kl_tail +0.452 [+0.279, +0.625](반대 방향). P2: Spearman(−off_kl_tail, val tail) 0.46 [0.06, 0.79].
- 기록: Spearman(−off_kl_tail, q_y_tail) 0.98 [0.91, 1.00]; (off_top5_tail, val tail) 0.49 [0.11, 0.79]; (q_y_tail, val tail) 0.44 [0.02, 0.78]; (−kl_tail, val tail) 0.45 [0.06, 0.77].
- 팔별 off_kl_tail / val tail: lateroll 1.13 / 49.8, v1 1.14 / 50.3, rollout 1.27 / 48.8, maskedkd 1.56 / 44.0, v0 1.70 / 47.3, attn 1.72 / 47.2, teacher_topk 2.01 / 46.1. 짝 차이 off_kl_tail − maskedkd: v0 +0.141 [−0.009, +0.292], attn +0.165 [+0.001, +0.328], v1 −0.420 [−0.601, −0.238], lateroll −0.423 [−0.575, −0.271], rollout −0.291 [−0.498, −0.083]. maskedkd head off_kl 1.78 > tail 1.56; teacher_topk head 1.72.
- 판정: P1·P2 거짓. val 요약 어느 것도 teacher 영역 규칙과 student 쪽 규칙을 한 줄에 놓지 못함.

###### RESULTS.md L316 — 2026-11-04 라운드 364 — H-A75 — 가린 teacher tail 열 순도는 student tail 머리 행 정렬과 같이 움직인다  [긍정]
- 데이터셋: cub_lt K=29 21 run + full 3 run, val 600장(tail 300). 사전 등록 777858f.
- analysis_cub_lt_target_purity_1104_133739_6b04.
- P1: Spearman(purity_tail, align_tail) 0.78 [0.44, 0.94]. P2: v1 − maskedkd purity_tail +0.118 [+0.061, +0.174].
- 기록: Spearman(t_acc_tail, align_tail) 0.80 [0.50, 0.94], (palign_tail, align_tail) 0.78 [0.43, 0.94], (purity_tail, val tail) 0.45 [0.04, 0.79], (align_tail, val tail) 0.83 [0.61, 0.96].
- 팔별 purity_tail / align_tail / val tail: full 0.81 / 0.581 / 46.3, v1 0.66 / 0.586 / 50.3, lateroll 0.66 / 0.584 / 49.8, rollout 0.62 / 0.575 / 48.8, maskedkd 0.54 / 0.566 / 44.0, v0 0.51 / 0.573 / 47.3, attn 0.50 / 0.572 / 47.2, teacher_topk 0.44 / 0.563 / 46.1. 짝 차이 purity_tail: lateroll − maskedkd +0.117 [+0.089, +0.146], v0 − maskedkd −0.025 [−0.047, −0.003], teacher_topk − maskedkd −0.100 [−0.136, −0.065], full − maskedkd +0.274 [+0.238, +0.309].
- 판정: P1·P2 참. 다만 순도는 t_acc와 거의 같은 정보이고 teacher 영역 규칙은 이 줄에서 벗어나 run tail 정확도와의 연결은 약함.

###### RESULTS.md L317 — 2026-11-04 라운드 363 — H-A74 — cub_lt 머리 차이는 클래스별 가중치 norm이 아니라 방향(정렬)에 있다  [중립]
- 데이터셋: cub_lt, val 600장(tail 300), 30 run. 사전 등록 54861ae.
- analysis_cub_lt_head_norm_1104_132734_2add.
- P1: tail 방법 평균 sd 6.43 → taun 6.08(기준 ≤ 절반). P2: Spearman(norm_ratio, orig tail) 0.57 [0.19, 0.81](norm_ratio ToMe 0.86, CE·Full 0.91~0.92, 다른 KD 0.927~0.932).
- 기록: Spearman(align_tail, orig tail) 0.90 [0.74, 0.97]. v1 − maskedkd: orig tail +6.66 [+1.22, +12.10], taun tail +4.78 [−4.15, +13.72], norm_ratio −0.003 [−0.015, +0.010], align_tail +0.020 [+0.014, +0.025]. Full − CE: align_tail +0.062 [+0.057, +0.066], taun tail +9.67 [+5.87, +13.46]. maskedkd align_tail 0.566(frozen 0.553, teacher_topk 0.563). τ-정규화로 모든 방법 tail +2~+6. 등록 표 값 v1 − maskedkd +6.33.
- 판정: P1 거짓, P2 참(혼재). H-A72·73·74를 합치면 MaskedKD의 낮은 cub_lt tail은 tail 머리 행이 그 클래스 특징 쪽을 덜 가리키는 데 있다.

###### RESULTS.md L318 — 2026-11-04 라운드 362 — H-A73 — cub_lt에서 머리를 빼고 특징만 보면(NCM) 방법 사이 tail 차이가 대부분 사라진다  [부정]
- 데이터셋: cub_lt val 600장(tail 300), 30 run. 사전 등록 71d782b.
- analysis_cub_lt_feature_ncm_1104_131813_75ad.
- P1: tail sd 6.42 → ncm 3.04(비 0.47; ToMe 빼면 3.95 → 1.82, 비 0.46). P2: v1 − maskedkd orig tail +6.33 [+1.73, +10.94] → ncm −1.56 [−8.98, +5.86]. v0 − maskedkd orig +3.33 → ncm −0.22 [−2.15, +1.70]; Full − CE orig +8.11 [+4.65, +11.57] → ncm +3.22 [−6.90, +13.34]. ncm tail vs orig tail Spearman 0.69 [0.36, 0.88].
- 방법별 ncm tail / orig tail: maskedkd 57.56 / 44.00, v0 57.33 / 47.33, lateroll 57.22 / 49.78, rollout 56.33 / 48.78, v1 56.00 / 50.33, teacher_topk 55.33 / 46.11, frozen 54.89 / 41.78, full 54.89 / 46.33, ce 51.67 / 38.22, tome 47.78 / 29.33. ncm head 66~68(orig 80~82).
- 판정: P1·P2 거짓. MaskedKD의 cub_lt tail 손실은 표현 손상이 아니라 머리 쪽(인과 아님).

###### RESULTS.md L319 — 2026-11-04 라운드 361 — H-A72 — cub_lt 방법 사이 tail 차이는 머리의 tail logit 치우침 하나로 설명되지 않는다  [부정]
- 데이터셋: cub_lt val 600장(tail 300), 30 run. 사전 등록 169e191.
- analysis_cub_lt_head_offset_1104_130910_e961.
- 치우침 b +1.2~+1.9. P1: tail sd 6.42 → adj 4.07(비 0.63; ToMe 29.33 → 48.67 빼면 3.95 → 3.10, 비 0.79). P2: adj gain 최대 ToMe +19.33, maskedkd +11.78(전체 +9.67~+13.67). adj vs orig tail Spearman 0.91 [0.78, 0.97](maskedkd 빼면 0.90).
- orig → adj tail: v1 50.33 → 61.11, lateroll 49.78 → 61.22, rollout 48.78 → 58.44, v0 47.33 → 59.00, full 46.33 → 59.11, teacher_topk 46.11 → 57.44, maskedkd 44.00 → 55.78, frozen 41.78 → 54.33, ce 38.22 → 51.89.
- 같은 seed 짝(df 2): v1 − maskedkd orig +6.33 [+1.73, +10.94] → adj +5.33 [−2.56, +13.23]; v0 − maskedkd +3.33 → +3.22; Full − CE +8.11 [+4.65, +11.57] → +7.22 [+3.13, +11.32]. adj는 head 약 2~4 낮추고 평균 3~7 올림.
- 판정: P1·P2 거짓. Waterbirds MaskedKD 붕괴(문턱 하나로 회복, H-A47)와 기제가 다르다.

###### RESULTS.md L320 — 2026-11-04 라운드 360 — H-A71 — cub_lt 가린 teacher tail 목표 정확도와 run tail 정확도의 연결은 새 12 run에서도 보이지만 상당 부분 토큰 수에서 온다  [긍정]
- 데이터셋: cub_lt val 600장. 새 12 run(lateroll, trustfilt_attn, trustfilt_pure, trustfilt@20 × seed 1·2·3). 사전 등록 ebc3673.
- analysis_cub_lt_decomp_targets_1104_125901_660e.
- P1: 새 12 run Spearman 0.814, 18 run 0.571, arm 수준 0.83(H-A62 표본 안 0.52). P2: pure − v0 tail t_acc −0.260 [−0.309, −0.212](pure 남긴 토큰 수 tail 13.1, head 14.4).
- arm별 tail t_acc / tail 정확도: lateroll 0.711 / 49.78, maskedkd 0.608 / 44.00, v0 0.573 / 47.33, attn 0.559 / 47.22, v0@20 0.418 / 42.89, pure 0.313 / 42.22.
- 기록: v0 − lateroll −0.138 [−0.186, −0.090], attn − maskedkd −0.049 [−0.092, −0.004], lateroll − maskedkd +0.103 [+0.069, +0.138](H-A62 v1 − maskedkd +0.111), v0@20 − v0 −0.156 [−0.194, −0.119], v0@20 − pure +0.104 [+0.067, +0.144]. K=29 네 arm arm 수준 Spearman 0.40.
- 판정: P1·P2 참. 같은 토큰 수에서는 목표 정확도만으로 MaskedKD tail 손실이 설명되지 않는다.

###### RESULTS.md L321 — 2026-11-03 라운드 248 — H-A27 — Aircraft K=29 lateroll student에서 가린 teacher 오답 여부는 student 엔트로피가 잘 알려 준다  [중립]
- 데이터셋: Aircraft final lateroll@29 seed 1·2·3, val 700장. 사전 등록 f68a97d.
- analysis_aircraft_trust_weight_1103_083603_2c5c.
- Spearman(신호, fid): cov −0.18 [−0.25, −0.10], overlap −0.14, student 질량 −0.12, 엔트로피 +0.68 [+0.64, +0.72]. |ρ(cov)| − |ρ(ent)| = −0.50 [−0.58, −0.42].
- 가중 fid − 균등 fid: cov −0.040 [−0.059, −0.023], 1/엔트로피 −0.285 [−0.326, −0.244]. 가린 teacher top-1과 full teacher 일치 0.70, student 정답률 0.67.
- 판정: P1 참, P2 거짓, P3·P4 참(혼재). 해석 기반 신뢰 신호는 학습 상태 신호보다 약함(H-C22와 같은 모양). 등록대로 v1(cov 가중)·ent_weight@29를 같은 seed로 냄(H-A28).

###### RESULTS.md L322 — 2026-11-03 라운드 247 — H-A26 — Aircraft K=29에서 cached teacher 지도를 쓰면 가린 teacher가 덜 충실; 신뢰도 전환점 없음  [부정]
- 데이터셋: Aircraft final full@196 seed 1·2·3의 epoch 25·50·final, val 700장, K=29. 사전 등록 715a431.
- analysis_aircraft_trust_gap_1103_074928_b0d8.
- fid(final): S(lateroll) 0.80, F(trustfilt) 1.04, SW 0.99, G50 1.23, T(teacher_topk) 1.40, 무작위 2.96.
- A1: overlap@29 0.55·0.55·0.56(Spearman 0.63·0.64·0.64). A2: fid(S) − fid(F) −0.26 [−0.32, −0.19], −0.24 [−0.31, −0.18], −0.23 [−0.30, −0.17]. A3: Spearman(overlap, fid(S) − fid(F)) +0.22 [+0.15, +0.29](예측 반대). B1: fid(G50) − fid(F) +0.19 [+0.13, +0.26]. B2: follow(G50) − follow(F) +0.15 [+0.09, +0.21].
- 판정: A1·A2·A3 거짓(A3 반대 방향), B1·B2 참. student 단독(lateroll)이 세 시점 모두 가장 충실; gap 방향은 닫음. 단서: lateroll은 rollout보다 충실했지만 정확도는 같았음(H-A20 −0.14).

###### RESULTS.md L323 — 2026-11-03 라운드 238 — H-A21 — Aircraft final의 seed 평균 KD 이득(+1.62%p)은 val 표본 잡음 밖이다  [중립]
- 데이터셋: Aircraft final CE·Full seed 1·2·3 6개, val 700장. teacher val 77.43. 사전 등록 2e01a9c.
- analysis_kd_gain_resolution_1103_023915_d9fe.
- R1': Full − CE +1.62 [+0.29, +3.05]. R2: 불일치율 비 0.81(같은 seed 9.6~12.3%, 같은 방법 다른 seed 12.0~14.1%), McNemar p 0.11·0.23·0.46. R3: argmax 일치 Full − CE +3.14 [+0.57, +5.72], +1.71 [−1.00, +4.29], +1.00 [−1.57, +3.43]. R4: KL(T‖S) −0.155 [−0.179, −0.132], −0.126 [−0.149, −0.103], −0.136 [−0.160, −0.113](CE 약 0.71 → Full 약 0.57, 약 20% 감소). R5: teacher 맞힌 542장 +1.97%p, 틀린 158장 +0.42%p, 차이 +1.55 [−1.60, +4.58].
- 판정: R1'·R2·R4·R5 참, R3 거짓(혼재). Aircraft final은 CUB보다 KD 이득을 가를 측정력이 있지만 lateroll − maskedkd 같은 작은 차이를 가른다는 뜻은 아님.

###### RESULTS.md L324 — 2026-11-03 라운드 237 — H-A19 — CUB final에서 Full KD student는 KL로는 teacher에 가깝지만 정확도·argmax 차이는 val 600장으로 가려지지 않는다  [중립]
- 데이터셋: CUB final CE·Full seed 1·2·3 6개(H-C33과 같음), val 600장. teacher val 84.67. 사전 등록 b0914a1.
- analysis_kd_gain_resolution_1103_022913_d9fe.
- R1: Full − CE +0.50 [−0.56, +1.56]. 같은 seed 불일치 27·36·36장(4.5~6.0%), b/c 19/8, 15/21, 20/16, McNemar p 0.052·0.41·0.62. seed별 +1.83/−1.00/+0.67.
- R2: 불일치율 비 0.63(같은 seed 4.5~6.0%, 다른 seed 7.5~9.7%). R3: argmax 일치 +1.17 / +1.33 / +1.33%p(CI 하한 −0.67, −0.50, −0.83). R4: KL −0.129 [−0.146, −0.111], −0.130 [−0.148, −0.112], −0.130 [−0.152, −0.109](CE 약 0.56 → Full 약 0.43, 23% 감소). R5: 맞힌 508장 +0.79%p, 틀린 92장 −1.09%p, 차이 +1.87 [−2.13, +5.56].
- 판정: R1·R4·R5 참, R2·R3 거짓(혼재). "CUB final에서 KD 신호 전달 자체가 불확실"로 기록(분포 수준 전달은 뚜렷). 이미지별 결과는 KD 여부보다 seed에 더 좌우됨.

###### RESULTS.md L325 — 2026-11-02 라운드 225 — H-A18 — H-A17 이미지별 고리는 방법 차이가 있을 때 더 크고 귀무 짝에서는 작게 남는다  [중립]
- 데이터셋: CUB final seed 1·2·3, K=29 student 9개. 사전 등록 78b8815.
- analysis_signal_outcome_null_1102_224035_6eb6.
- rollout 대비 Spearman(g, o) +0.10 [+0.01, +0.18], +0.17 [+0.09, +0.26], +0.18 [+0.09, +0.27]; 부분 +0.08 [−0.01, +0.17], +0.17 [+0.08, +0.26], +0.17 [+0.08, +0.26](평균 +0.14).
- 귀무 짝 6개 부분 Spearman +0.01~+0.10(평균 +0.064), CI 하한 0 위는 1개(maskedkd s2 대 s3 +0.10 [+0.01, +0.19]). H-A17 부분 평균 +0.20.
- 판정: A1 참, A2 참(2/3), N1 거짓, N2 참(혼재). 어느 두 student 사이에도 약한 결합(H-A17의 약 1/3)이 있을 수 있음; 인과 주장 안 함.

###### RESULTS.md L326 — 2026-11-02 라운드 224 — H-A17 — CUB에서 lateroll 마스크가 soft label을 더 지키는 이미지일수록 lateroll@29 student도 그 이미지에서 teacher에 더 가깝다  [긍정]
- 데이터셋: CUB, lateroll@29·maskedkd@29 seed 1·2·3 student 6개. 사전 등록 ed672e3.
- analysis_signal_outcome_link_1102_223139_feb4.
- Spearman(g, o) +0.31 [+0.23, +0.39], +0.25 [+0.17, +0.33], +0.26 [+0.18, +0.34]. 부분 Spearman +0.23 [+0.14, +0.31], +0.18 [+0.09, +0.27], +0.20 [+0.10, +0.29].
- g 상위 1/3 vs 하위 1/3 o 평균: 0.246 대 0.085, 0.267 대 0.135, 0.186 대 0.065(1.4~2.9배).
- 단서: 정답 차이 상관 −0.02·+0.05·+0.03. seed 엇갈림 짝 +0.19~+0.27(부분 +0.12~+0.23) → 이미지 성질로 읽힘.
- 판정: R1·R2 참. H-A12 신호 우위와 H-A14 결과 우위가 이미지 수준에서도 이어짐(기술, 인과 주장 안 함).

###### RESULTS.md L327 — 2026-11-02 라운드 223 — H-A16 — lateroll 시간 비용은 계산 방식을 바꿔도 일부만 준다  [중립]
- 데이터셋: CUB 조건(H-A15와 같음). 사전 등록 d1bdaaf.
- analysis_lateroll_cheap_path_1102_222047_f44d.
- 마스크 93% 완전히 같음, 평균 겹침 0.998. 하네스 경로 lateroll@29 / maskedkd@29 = 1.143(H-A15 1.144).
- lite 경로: student forward 17.9 ms, gradient 37.2 ms, selector 6.9 ms, 합계 83.3 ms = maskedkd@29(77.1)의 1.080배, maskedkd@49(84.5)의 0.986배(잡음 약 2~3%보다 작음). clsrow는 selector 0.81배, 마스크 4.7%가 1~2개 토큰 달라 사용 안 함.
- H-C31 G2 정확도 차이 −0.28 [−1.85, +1.29].
- 판정: L1 경로별(clsrow 거짓, lite 참), L2 거짓, L3 참, L4 거짓(혼재). 결론은 CUB lateroll@29가 같은 시간의 maskedkd@49보다 효율적이라고 말할 수 없음. 측정값, 정확도 주장 아님.

###### RESULTS.md L328 — 2026-11-02 라운드 222 — H-A15 — 학습 1스텝 실제 GPU 시간은 GFLOPs만큼 줄지 않는다  [긍정]
- 조건: RTX A5000 단독 job, batch 128, bf16, 30 step × 3회 중앙값(반복 간 약 3~6%). 사전 등록 f01820e.
- analysis_step_walltime_1102_220650_5dde.
- step ms = full 대비 비율 (GFLOPs 비율): ce 56.6 = 0.38 (0.18), full 147.6 = 1.00, maskedkd@12·29·49·98 71.2·78.0·85.8·106.1 = 0.48·0.53·0.58·0.72 (0.24·0.30·0.38·0.59), random@29 76.4, lateroll@12·29·49·98 83.2·89.3·98.9·118.4 = 0.56·0.60·0.67·0.80, rollout@29·98 104.0·133.5 = 0.70·0.90.
- W1: teacher 구간 maskedkd@29 0.239배(21.7 대 90.8 ms). W2: step 전체 0.529배(GFLOPs 0.304; student fwd+grad 약 56 ms 고정). W3: lateroll@29 = maskedkd@29의 1.144배, rollout@29 = lateroll@29의 1.165배(GFLOPs 차이 0.015%); 추가 11.2 ms = forward +4.1, selector +2.9, gradient +4.4. W4: maskedkd 시간 K와 단조 증가.
- lateroll@29 / maskedkd@49 = 1.04(GFLOPs로는 0.79배). H-C31 G2 −0.28 [−1.85, +1.29].
- 판정: W1~W4 참(등록 예측 지지; 내용은 lateroll 효율 주장에 불리). 효율 주장에 시간 비율 단서를 붙임.

###### RESULTS.md L329 — 2026-11-02 라운드 221 — H-A14 — CUB lateroll@29 student는 같은 seed maskedkd@29·rollout@29보다 full teacher 출력에 가깝다  [중립]
- 데이터셋: CUB, student 13개(seed 1·2·3). 사전 등록 48b63b4.
- analysis_student_teacher_closeness_1102_215650_213e.
- KL(teacher‖student): lateroll 0.475·0.466·0.491, maskedkd 0.619·0.656·0.611, rollout 0.510·0.522·0.519, full 0.433·0.439·0.429, ce(seed 1) 0.561.
- T1: maskedkd − lateroll +0.144 [+0.126, +0.163], +0.190 [+0.170, +0.209], +0.119 [+0.102, +0.138]. T2: rollout − lateroll +0.034 [+0.021, +0.049], +0.056 [+0.040, +0.073], +0.028 [+0.011, +0.045]. 분해 TCKD +0.123·+0.155·+0.101, NCKD +0.093·+0.129·+0.084.
- 기록: full − lateroll −0.042, −0.027, −0.062; NCKD seed 2 +0.036 [+0.009, +0.064]. top-1 일치 maskedkd 대비 +1.8·+3.5·+1.0%p(seed 2만 CI 0 밖). Spearman(KL, 정확도) −0.566(KD 12개 −0.587).
- 판정: T1·T2 참, T3 거짓(혼재). lateroll 정확도 이득(+1.17)은 teacher 출력에 더 가까워짐과 같이 나타남(인과 아님).

###### RESULTS.md L330 — 2026-11-02 라운드 220 — H-A13 — lateroll(roll6) 대 maskedkd(roll11) KL 차이는 K=29 → 49로 줄어든다  [중립]
- 데이터셋: Aircraft·CUB final maskedkd@29 seed 1·2·3 student 6개. 사전 등록 d5bb177.
- analysis_lateroll_proxy_kcurve_1102_214606_76f4(Aircraft), analysis_lateroll_proxy_kcurve_1102_214610_76f4(CUB).
- [KL(roll11) − KL(roll6)] K=49 − K=29: Aircraft −0.394 [−0.506, −0.288], −0.473 [−0.580, −0.364], −0.278 [−0.381, −0.172]; CUB −0.479 [−0.579, −0.383], −0.433 [−0.530, −0.338], −0.410 [−0.498, −0.316].
- roll0 대비: Aircraft −0.140 [−0.216, −0.063], −0.145 [−0.218, −0.072], −0.081 [−0.150, −0.005]; CUB −0.068 [−0.135, −0.007], −0.058 [−0.129, +0.007], −0.042 [−0.113, +0.026].
- K=12 KL(roll11) − KL(roll6) CI 하한: Aircraft 0.640·0.521·0.286, CUB 1.013·1.071·0.863.
- 비율 roll11/roll6 K=29 → 49: CUB 2.00→1.63, 2.01→1.89, 1.89→1.66; Aircraft 1.96→2.27, 2.05→2.27, 1.59→1.74. roll6 KL 약 0.63→0.23(CUB), 0.82→0.31(Aircraft).
- 판정: B1 참, B2 거짓, B3 참(혼재). 대리 지표가 정확도의 예산 의존을 예측한다고 쓰지 않음.

###### RESULTS.md L331 — 2026-11-02 라운드 219 — H-A12 — K=29에서 lateroll 마스크는 maskedkd 순위보다 가린 teacher soft label을 덜 잃는다  [중립]
- 데이터셋: Aircraft·CUB maskedkd@29 student seed 1·2·3. 사전 등록 d38e93f.
- analysis_lateroll_proxy_k29students_1102_213546_aa9a(Aircraft), analysis_lateroll_proxy_k29students_1102_213550_aa9a(CUB).
- KL(roll6) − KL(roll11): Aircraft −0.785 [−0.916, −0.664], −0.859 [−0.981, −0.745], −0.513 [−0.620, −0.409]; CUB −0.631 [−0.735, −0.529], −0.629 [−0.736, −0.531], −0.561 [−0.658, −0.461].
- KL(roll6) − KL(roll0): Aircraft −0.194 [−0.268, −0.121], −0.209 [−0.280, −0.139], −0.108 [−0.180, −0.031]; CUB −0.091 [−0.159, −0.027], −0.094 [−0.170, −0.027], −0.060 [−0.131, +0.007].
- 3-seed 평균 KL(roll11) − KL(roll6) Aircraft 0.719, CUB 0.607. 평균 KL roll6 0.82·0.82·0.87 / 0.63·0.62·0.63, roll0 1.01·1.02·0.98 / 0.72·0.72·0.69, roll11 1.60·1.67·1.39 / 1.26·1.25·1.19, random 3.00 / 2.59. teacher 자기 마지막 블록 마스크 KL@29 1.504 / 1.085(H-A11).
- 판정: Q1 참, Q2 거짓, Q3 참(혼재). rollout 대비 대리 우위는 student·데이터셋에 따라 다름. CUB lateroll@29는 rollout@29보다 정확도 +0.95였지만 대리 차이는 CUB가 더 작음.

###### RESULTS.md L332 — 2026-11-02 라운드 218 — H-A11 — K=98 student 점수 마스크 대 teacher 자기 attention 마스크 대비가 maskedkd@29 student에서도 보인다  [긍정]
- 데이터셋: Aircraft·CUB. student: aircraft_final_maskedkd_k29_s1_1102_132227_6542, aircraft_final_maskedkd_k29_s2_1102_180321_52e2, aircraft_final_maskedkd_k29_s3_1102_180336_347e; final_maskedkd_k29_s1_1101_104303_b676, final_maskedkd_k29_s2_1101_125958_5b02, final_maskedkd_k29_s3_1101_140937_b00f. 사전 등록 51c71ed.
- analysis_score_source_fidelity_k29students_1102_212537_f655(Aircraft), analysis_score_source_fidelity_k29students_1102_212542_f655(CUB).
- 일관성: kl_teacher@98 0.0818 / 0.0871.
- K=98 student − teacher KL: Aircraft +0.084 [+0.057, +0.112], +0.062 [+0.039, +0.087], +0.057 [+0.035, +0.080]; CUB −0.021 [−0.039, −0.003], −0.015 [−0.034, +0.003], −0.019 [−0.038, +0.000].
- 단서(K=29): Aircraft +0.085 [−0.060, +0.238], +0.172 [+0.030, +0.314], −0.111 [−0.248, +0.023]; CUB +0.157 [+0.036, +0.279], +0.154 [+0.036, +0.271], +0.109 [−0.008, +0.220] → K=29에서는 대비 안 보임. teacher 마스크 KL@29 Aircraft 1.504, CUB 1.085. K=98 Jaccard Aircraft 0.440·0.461·0.467, CUB 0.424·0.407·0.422.
- 판정: P1·P2·P3 참. 대비는 K=98에서만 기술. 정확도 원인으로 쓰지 않음.

###### RESULTS.md L333 — 2026-11-02 라운드 217 — H-A10 — H-A9 Aircraft 결과가 seed 2·3 MaskedKD@98 student에서도 재현  [긍정]
- 데이터셋: Aircraft. student aircraft_final_maskedkd_k98_s2_1102_132227_2f10, aircraft_final_maskedkd_k98_s3_1102_132227_c979. 사전 등록 9644ceb.
- analysis_score_source_fidelity_seeds_1102_211628_e7e9.
- teacher·random 마스크 KL 0.0818 / 0.4603(seed 1과 같음). kl_student seed 2 0.175, seed 3 0.209(seed 1 0.181).
- R1: student − teacher KL +0.093 [+0.061, +0.127], +0.127 [+0.094, +0.165]. R2: CUB seed 1 kl_student 0.0711과의 차이 +0.104 [+0.068, +0.139], +0.138 [+0.098, +0.178].
- 기록: Jaccard 0.445 / 0.418(seed 1 0.436, CUB 0.432). Spearman(1−Jaccard, kl_student) +0.213 [+0.144, +0.285] / +0.150 [+0.080, +0.221].
- 판정: R1·R2 두 seed 모두 참. CUB 쪽은 여전히 seed 1 student 하나.

###### RESULTS.md L334 — 2026-11-02 라운드 215 — H-A8 — MaskedKD 점수는 Aircraft에서 더 퍼져 같은 K가 점수 질량을 더 버리고, 버린 질량이 클수록 KL이 높다  [긍정]
- 데이터셋: Aircraft·CUB. student aircraft_final_maskedkd_k98_s1_1102_123044_bd9b, cub_final_maskedkd_k98_s1_1030_153055_cdbc. 사전 등록 f7f9eab.
- analysis_attn_mass_fidelity_1102_205746_826c(Aircraft), analysis_attn_mass_fidelity_1102_205750_826c(CUB).
- 일관성 kl@98 Aircraft 0.1812, CUB 0.0711.
- top-98 밖 질량 0.113 / 0.099, 차이 +0.0137 [+0.0098, +0.0176]. top-49 밖 0.332 / 0.271. 유효 토큰 수 108.7 / 93.9.
- Spearman(밖 질량, kl@98) Aircraft +0.257 [+0.185, +0.328], CUB +0.366 [+0.291, +0.433].
- 판정: E1·E2 참. 질량 차이 상대 약 14%, KL 차이 약 2.5배 → 점수 퍼짐은 H-A6 차이의 일부만 설명할 가능성.

###### RESULTS.md L335 — 2026-11-02 라운드 216 — H-A9 — K=98 teacher 자기 attention 마스크면 두 데이터 KL이 같다; Aircraft 높은 KL은 student 점수 마스크에서만  [중립]
- 데이터셋: Aircraft·CUB, H-A7·H-A8과 같은 student. 사전 등록 f3a6981.
- analysis_score_source_fidelity_1102_210713_e8d3(Aircraft), analysis_score_source_fidelity_1102_210717_e8d3(CUB).
- teacher 마스크 KL Aircraft 0.082, CUB 0.087. Jaccard 0.436 / 0.432, 차이 +0.004 [−0.005, +0.013].
- 데이터셋 차이 student 마스크 KL +0.110, teacher 마스크 KL −0.005, 이중차 +0.115 [+0.080, +0.151](짝 무시 SE [+0.071, +0.160]). student − teacher KL Aircraft +0.099 [+0.071, +0.131], CUB −0.016 [−0.034, +0.001].
- 기록: random@98 KL 0.460 / 0.299. Spearman(1−Jaccard, kl_student) +0.218 [+0.145, +0.290], +0.078 [+0.002, +0.162].
- 판정: S1 거짓, S2 참(혼재). "겹침은 같지만 다른 토큰의 무게가 다르다". teacher attention 마스크는 비용상 방법 후보 아님.

###### RESULTS.md L336 — 2026-11-02 라운드 214 — H-A7 — H-A6 충실도 차이는 teacher 확신 분포 차이로 설명되지 않는다  [긍정]
- 데이터셋: Aircraft·CUB final seed 1 maskedkd@98 student(aircraft_final_maskedkd_k98_s1_1102_123044_bd9b, cub_final_maskedkd_k98_s1_1030_153055_cdbc). 사전 등록 c002e69.
- analysis_fidelity_conf_matched_1102_204859_bc28(Aircraft), analysis_fidelity_conf_matched_1102_204903_bc28(CUB).
- 전체 KL 0.1818 / 0.0706. 최대확률 평균 0.891 / 0.894. 구간 비율 Aircraft 6.7·12.4·15.6·65.3%, CUB 6.3·13.3·14.5·65.8%.
- 구간별 KL(Aircraft / CUB, n): 0.648 / 0.272 (47 / 38), 0.537 / 0.195 (87 / 80), 0.272 / 0.154 (109 / 87), 0.045 / 0.008 (457 / 395).
- 가중 Aircraft 0.1815, CUB와 차이 +0.111 [+0.080, +0.142]. teacher 정확도 77.4 vs 84.7. rollout@98 KL 0.061 / 0.052.
- 판정: C1·C2 참. 확신 분포 차이만으로는 Aircraft의 낮은 충실도를 설명 못 함(seed 1 student).

###### RESULTS.md L337 — 2026-11-02 라운드 213 — H-A6 — 같은 K에서 MaskedKD 가린 teacher는 Aircraft에서 CUB보다 soft label을 덜 지킨다(K ≥ 25)  [긍정]
- 데이터셋: Aircraft final seed 1 student maskedkd@98(aircraft_final_maskedkd_k98_s1_1102_123044_bd9b)와 full@196, val 700장. 사전 등록 f0da985.
- analysis_aircraft_maskedkd_fidelity_k_1102_204031_9f0e; CUB 비교 analysis_cub_softlabel_fidelity_1031_082711_df82(H-C1).
- Aircraft / CUB: K=98 KL 0.182 / 0.071, top-1 일치 88.0 / 94.8. K=49 0.828 / 0.404, 70.3 / 82.8. K=25 2.09 / 1.75, 42.3 / 51.2. K=12 3.58 / 3.80, 17.4 / 17.2.
- rollout@98 Aircraft KL 0.061, top-1 93.1(CUB 0.052, 94.8). teacher val 77.43 vs 84.67, 목표 확률 0.748 vs 0.801. Aircraft MaskedKD@98 − Full = −0.62 [−1.76, +0.52].
- 판정: F1·F2 참. 데이터셋 차이는 rollout보다 MaskedKD 순위에서 큼. student 1개라 원인이라고 쓰지 않음.

###### RESULTS.md L338 — 2026-11-02 라운드 203 — H-A1 — Aircraft에서도 lateroll(roll6) 마스크가 TCKD·KL을 roll11·roll0·random보다 잘 지킨다  [긍정]
- 데이터셋: Aircraft final seed 1 student 3개(ce·full·maskedkd@98), val 700장. 사전 등록 9cb3fef.
- analysis_aircraft_lateroll_proxy_1102_173859_778c.
- 18칸(student 3 × K 29·12 × 기준 3) 모두 CI 상한 < 0. roll6 − roll11: K=29 −0.61 ~ −0.83, K=12 −0.57 ~ −0.86. roll6 − roll0: K=29 −0.12 ~ −0.15(CI 상한 −0.06 ~ −0.08), K=12 −0.32 ~ −0.34. roll6 − random: K=29 약 −1.68, K=12 약 −1.18.
- 한계: Aircraft seed 1 random@12 64.14 > maskedkd@12·rollout@12 62.43인데 대리 지표는 random을 가장 나쁘게 봄.
- 판정: P1~P3 참. CUB H-C2c 재현.

###### RESULTS.md L339 — 2026-11-02 라운드 204 — H-A2 — Aircraft K=12에서는 가린 teacher 충실도가 정확도 순위를 거꾸로 맞히고 K=29에서는 맞힌다  [긍정]
- 데이터셋: Aircraft final seed 1, maskedkd·rollout·random·tome × K=12·29, 8점, val 700장. 사전 등록 62a3ebc.
- analysis_aircraft_proxy_validation_1102_174801_94bc.
- Spearman(TCKD_self, 정확도): K=12 +0.949, K=29 −0.800, 평균 +0.074(순열 한쪽 p 0.567).
- K=12 TCKD rollout 2.41 / maskedkd 2.54 / random 3.26 / tome 3.55 ↔ 정확도 62.43 / 62.43 / 64.14 / 65.57; 같은 seed CE 66.00. tome_r 두 K에서 98.
- 판정: Q1~Q3 예측대로(등록 예측 지지). 대리 예측은 K=29에서만 정확도 근거로 씀; K=12에서는 KD 항이 해가 되는 모양.

###### RESULTS.md L340 — 2026-11-02 라운드 204 — H-A3 — Aircraft K=12 "틀린 쪽 확신"(cwrong)은 tome 한 점에 기대고, K=12 순위를 맞히는 것은 엔트로피  [중립]
- 데이터셋: H-A2와 같은 8점. 사전 등록 bfbaf89.
- analysis_aircraft_proxy_cwrong_1102_175553_169e.
- Spearman(cwrong_self, 정확도): K=12 −0.316, K=29 −0.400, 평균 −0.358(순열 p 0.200). tome 빼면 K=12 cwrong maskedkd 0.264 < rollout 0.272 < random 0.281(정확도 순서와 반대). 엔트로피 ρ K=12 +0.949, K=29 −0.800.
- 판정: R1·R2 참, R3 거짓(혼재). KD가 해로운 K=12에서는 soft label이 퍼질수록 student가 덜 다침(4점, 불확실). Aircraft 대리 분석 계열 여기서 멈춤.

###### RESULTS.md L341 — 2026-11-01 라운드 123 — H-C20 — CUB에서 NMF 개념을 CLS 가중으로 덮어 고른 토큰(CC)은 lateroll보다 TCKD를 크게 나쁘게 하고 random보다도 나쁘다  [부정]
- 데이터셋: CUB lateroll@29 screen student 3개, val 600장. 사전 등록 b922462.
- analysis_cub_concept_cover_1101_085134_5a45.
- K=29 TCKD(CC) − TCKD(L): +3.372 [3.190, 3.557]·+3.359 [3.151, 3.551]·+3.345 [3.141, 3.532](L 0.35~0.36, U 2.06, CC 3.69~3.73). P3: U − L +1.70~+1.71. P2: CC − CW −0.084~−0.116. CC–lateroll 겹침 K의 4%(우연 15%).
- common student(cub_final_full_k196_s1_1030_153055_d87b) K=49 CC 2.88, U 0.90, L 0.11.
- 판정: P1 기각. 개념 덮기 선택기는 만들지 않음(Waterbirds H-W23과 함께 계열 끝).

###### RESULTS.md L342 — 2026-11-01 라운드 118 — H-C19 — rollout만 고르는 토큰(이미지당 약 7.6개)을 random으로 바꿔도 TCKD 차이 불확실  [부정]
- 데이터셋: CUB lateroll screen student 3개, K=29. 사전 등록 6603dc5.
- analysis_cub_rollout_only_1101_071727_7bcc.
- swapRL_rand − R: −0.012 [−0.062, 0.040], −0.015 [−0.062, 0.036], −0.022 [−0.076, 0.032]. R − L +0.066~+0.080(CI > 0).
- 판정: P1 기각. rollout–lateroll TCKD 차이는 조합 효과이거나 잡음으로 기록.

###### RESULTS.md L343 — 2026-11-01 라운드 116 — H-C18 — CUB lateroll 분해: MaskedKD 겹침 41~48%, rollout 겹침 74%  [중립]
- 데이터셋: CUB lateroll@29 student 3개(seed 0·4·5), val 600장. 사전 등록 717e29e.
- analysis_cub_lateroll_decomp_1101_070348_b793.
- swapM_rand − L TCKD: +0.521 [0.418, 0.624]·+0.481 [0.386, 0.579]·+0.309 [0.235, 0.389]. R − L: +0.080 [0.031, 0.128]·+0.074 [0.025, 0.128]·+0.066 [0.013, 0.125]. swapR_rand − L: +0.030 [−0.019, 0.081]·+0.033 [−0.017, 0.085]·+0.015 [−0.032, 0.063]. lateroll이 rollout보다 가운데서 0.05~0.09 패치 더 멂.
- 판정: P1·P2·P4 맞음, P3 기각(혼재). MaskedKD 대비 이득은 다른 토큰에서 오지만 rollout 대비 이득은 토큰 수준에서 확인 안 됨.

###### RESULTS.md L344 — 2026-11-01 라운드 115 — H-C17 — lateroll 지도 Gumbel top-K 평균은 K=49·29에서 조금 낫고 K=12에서 더 나쁘다  [부정]
- 데이터셋: CUB common student cub_final_full_k196_s1_1030_153055_d87b, val 600장. 사전 등록 92ea1b1.
- analysis_cub_mask_average_1101_064019_340d.
- bias_kl(g1) − KL(det): K=49 −0.088 [−0.116, −0.061], K=29 −0.082 [−0.146, −0.022], K=12 +0.139 [0.018, 0.263]. 균등 random 평균 K=29 +1.129 [1.019, 1.252]. screen 정확도 random@29 74.00, lateroll@29 81.33. τ=0.5는 사후 선택이라 근거로 안 씀.
- 판정: P1·P2 기각. 확률적 추출로 편향을 줄이는 방향은 작은 K에서 성립 안 함.

###### RESULTS.md L345 — 2026-11-01 라운드 110 — H-C15 — full rollout의 뭉침은 TCKD 손해를 설명 못 하고, 흩기(4-이웃 억제)는 TCKD를 크게 나쁘게 한다  [부정]
- 데이터셋: CUB common student cub_final_full_k196_s1_1030_153055_d87b, val 600장. 사전 등록 6059daf.
- analysis_cub_rollout_cluster_1101_052312_4f10.
- 이웃 자기상관 +0.065. Spearman(d_tckd, d_comps) K=29 −0.020 [−0.100, 0.069], K=49 0.013 [−0.063, 0.102]. 이웃 억제 TCKD 변화 roll0 기준 K=29 +0.386 [0.293, 0.485], K=49 +0.213 [0.149, 0.285]; roll6 기준 K=29 +0.406, K=49 +0.243.
- 판정: P2·P3 기각. lateroll 이득 원인은 고정 성분(H-C13)도 뭉침(H-C15)도 아님, 미해결.

###### RESULTS.md L346 — 2026-11-01 라운드 109 — H-C14 — teacher rollout 지도로 고르거나 거르면 student lateroll만 쓸 때보다 TCKD를 더 잃는다  [부정]
- 데이터셋: CUB common student cub_final_full_k196_s1_1030_153055_d87b, val 600장. 사전 등록 a7900dc.
- analysis_cub_teacher_filter_1031_202037_032d.
- K=29 TCKD: lateroll 0.363, 거르기 0.767, teacher 상위 K 1.071, random 2.033. 거르기 − lateroll: K=98 0.0005 [−0.0044, 0.0061], 49 0.109 [0.066, 0.157], 29 0.404 [0.309, 0.506], 12 0.869 [0.720, 1.025]; epoch 25 K=29 0.367 [0.277, 0.458]. fa − 거르기 K=29 0.063 [−0.007, 0.130]. 겹침 K=98 0.65 → K=12 0.29.
- 판정: P1·P2·P3 기각. TrustMask 가설("teacher 지도로 거르기가 작은 K에서 낫다") 근거 없음.

###### RESULTS.md L347 — 2026-10-31 라운드 99 — H-C13 — full rollout이 lateroll보다 충실도가 낮은 이유는 앞쪽 블록의 고정 패턴이 아니다  [부정]
- 데이터셋: CUB. 사전 등록 a48b7f3.
- analysis_cub_rollout_fixed_1031_193620_442e.
- 고정 마스크 겹침 roll0이 roll6보다 0.02~0.05만 높음. Spearman K=29 0.076 [−0.008, 0.159], K=49 −0.004 [−0.087, 0.080]. TCKD 이득(roll0 − roll6) K=12·29·49 0.379·0.067·0.039(CI 0 위).
- 판정: 기각.

###### RESULTS.md L348 — 2026-10-31 라운드 91 — H-C5·H-C6·H-C7 — CUB K=12에서 "어느 토큰"·"이미지마다 몇 개"를 student 신호로 정하는 축은 가린 teacher 회복을 거의 설명 못 함  [부정]
- 데이터셋: CUB common student cub_final_full_k196_s1_1030_153055_d87b, val 600장.
- analysis_cub_token_marginal_1031_165359_d18b, analysis_cub_token_novelty_1031_165711_d835, analysis_cub_adaptive_budget_1031_170029_c9ac, analysis_cub_proxy_nckd_1031_170245_2933.
- (1) 토큰 추가 TCKD 회복과 student 점수의 |ρ| < 0.1; 최고 lateroll 0.084 [0.068, 0.099], logit lens −0.091. (2) 평균 K 29를 12/49로 나누는 배분: oracle TCKD −0.120 [−0.180, −0.060], student 신호 +0.53~+0.69, random +0.61. (3) NCKD 평균 ρ −0.694(TCKD와 같음).
- 판정: 모두 기각. ToMe 예외도 설명 못 함.

###### RESULTS.md L349 — 2026-10-31 라운드 91 — H-C4 — CUB에서 같은 K 안 가린 teacher 충실도(TCKD·KL)는 student 정확도 순위를 맞힌다  [긍정]
- 데이터셋: CUB seed 0 screen 21점. 사전 등록 d436b6a.
- analysis_cub_proxy_validation_1031_165024_bc29.
- tckd_self Spearman K=12 −0.618, K=29 −0.607, K=49 −0.857, 평균 −0.694, 순열 한쪽 p 0.0011.
- 예외: tome TCKD 가장 나쁨(4.17~4.29)인데 정확도 중간 이상. lateroll K=12 TCKD 1.71 대 rollout 2.05, 정확도 같음(78.33).
- 판정: 큰 충실도 차이는 정확도 순위로 이어지지만 상위 방법끼리 작은 차이는 불확실. seed 하나(σ 1.35%p), K마다 7점.

###### RESULTS.md L350 — 2026-10-31 라운드 66 — H-C2c — CUB에서 roll6은 같은 K의 maskedkd·grid·center·random·tome보다 TCKD를 지킨다  [긍정]
- 데이터셋: CUB seed 1 student 3개, K=49·25·12.
- analysis_cub_lateroll_refs_1031_101436_7dce(bootstrap 버그 정정 후).
- full196_s1 K=25: center 대비 −0.548 [−0.668, −0.425], rollout 대비 −0.066 [−0.143, +0.003]. K=12 rollout 대비 −0.379 [−0.504, −0.254]. teacher 자신 마지막 블록 attention(oracle)은 K=25·12에서 rollout보다도 나쁨.
- 판정: 모든 K·student에서 기준 대비 CI가 0을 넘지 않음; rollout 대비는 K=12에서만 3개 모두. TCKD–정확도 연결은 미검증.

###### RESULTS.md L351 — 2026-10-31 라운드 65 — H-C2b — CUB에서 student 블록 6~11 rollout이 전체 rollout·center·maskedkd보다 TCKD를 지킨다  [긍정]
- 데이터셋: CUB seed 1 student 3개 × 체크포인트 3개. 사전 등록 79fd73c.
- analysis_cub_rollout_depth_1031_100143_a4b6.
- K=25·12 TCKD 평균 roll0 1.309, roll3 1.126, roll6 1.092. 시작 블록 9~11로 늦을수록 나빠지고 roll11(= maskedkd)이 최악. roll6–center@K 겹침 rollout보다 −0.03~−0.07.
- 판정: snapshot에서도 유지, 가운데 편향으로 설명 안 됨. 방법 주장은 H-C3 뒤에만.

###### RESULTS.md L352 — 2026-10-31 라운드 65 — H-C2a — student head 기반 patch logit lens(CAM 유사)는 random보다 나쁘다; roll6가 전체 rollout보다 낫다(사후)  [부정]
- 데이터셋: CUB student 3개, seed 1.
- analysis_cub_tckd_scores_1031_095253_a64e.
- full196_s1 KL K=25: patchcam 4.83, rollcam 4.45, random 3.03, maskedkd 1.82, rollout 0.89, roll6 0.81. K=12: roll6 2.22, rollout 2.68, maskedkd 3.81. ce0_s1·maskedkd98_s1 student도 같은 순서.
- 판정: 사전 등록 예측(rollcam < rollout) 틀림. roll6 결과는 사후라 H-C2b로 다시 봄.

###### RESULTS.md L353 — 2026-10-31 라운드 62 — H-C1a — CUB 가린 teacher soft label 손실은 주로 TCKD 쪽; rollout·grad×input이 maskedkd보다 KL이 낮다  [긍정]
- 데이터셋: CUB student 2개(full196_s1, maskedkd98_s1), seed 1.
- analysis_cub_softlabel_fidelity_1031_082711_df82.
- maskedkd KL 중 NCKD 비율 K=49·25·12: 43·25·20%(full196_s1), 41·25·19%(maskedkd98_s1).
- 순서 rollout ≈ gxi_dark ≈ gxi_top1 < attnvnorm < maskedkd. full196 K=49 0.276 / 0.246 / 0.263 / 0.339 / 0.445, K=12 2.680 / 2.647 / 2.695 / 3.064 / 3.813. oracle K=49 0.375.
- 판정: 기술 분석(대리 지표 수준에서 해석 점수가 maskedkd보다 충실). grad×input이 rollout보다 낫다는 근거는 없음. 정확도 상관 미측정.

###### RESULTS.md L354–L358 — 2026-10-31 라운드 57 (+라운드 63 기록) — H-W30·H-W32·H-W33·H-W34 — Waterbirds 1단계 정리  [중립]
- WGA 기반이라 새 주 지표(평균 정확도 + FLOPs) 근거 아님(QUEUE 17:30 지시 2번).
- (a) L355: maskedkd@12 screen s4·s5·s6 WGA 20.30 / 18.80 / 23.31 (screen_maskedkd_k12_s4_1031_040431_c049, screen_maskedkd_k12_s5_1031_040439_3cc2, screen_maskedkd_k12_s6_1031_040448_eb48). maskedkd@49 48.12 / 51.88 / 50.38 (screen_maskedkd_k49_s4_1031_064030_4c7b, screen_maskedkd_k49_s5_1031_064034_443d, screen_maskedkd_k49_s6_1031_064039_1864). K=12 suffdisc와 WGA 차이 평균 +39.60(H-W30). maskedkd@49 student L11 top-12 masked teacher WGA 27.07(analysis_group_fidelity_1030_144455_654a), full teacher val WGA 64.66(reference.json).
- (b) L356: 최악 그룹 KL 대리 지표 Spearman 0.937, 16 run(analysis_proxy_validation_1030_170914_4668, self/kl_worst). 표본 밖 K=29에서는 틀림(H-W13).
- (c) L357: 위치 고정 규칙(center, suffdisc 계열)이 강한 이유는 위치 편향으로 보임(사람 판단). center@49가 세 seed 모두 suffdisc@12보다 앞섬(H-W32, 평균 −1.08 / −5.26) → suffdisc 계열 주장 대상에서 뺌.
- L358 라운드 63 기록(주장 아님): H-W33 s6 suffdisc@29 90.24 / 62.41 (screen_suffdisc_k29_s6_1031_073624_f04c, 22.6175 GFLOPs/img), full@196 90.83 / 66.17 (screen_full_k196_s6_1031_073628_b37a, 42.7681), 차이 −0.59 / −3.76. s4~s6 평균 차이 acc −0.22, WGA −3.01 → 미리 정한 읽기(acc ≥ −0.75 그리고 WGA ≥ −2.45)로 '재현 실패'. H-W34 suffstride@12 s0 89.24 / 60.90 (screen_suffstride_k12_s0_1031_074452_d5ef, 11.8641): center@12 s0 대비 +0.50 / +4.51, suffdisc@12 s0(89.32 / 58.65) 대비 −0.08 / +2.25 → '비용 축소 후보' 조건이지만 suffdisc 계열이라 후속 등록 안 함.
- 판정: 정리 항목(MaskedKD 작은 K 붕괴는 확인, suffdisc 계열은 위치 편향 때문에 제외).

###### RESULTS.md L359 — 2026-10-31 — H-W20 — student sufficiency 순위는 최악 그룹에서 teacher 충실도 순위와 맞아 가고 suffdisc 학습이 이를 키운다  [긍정]
- 데이터셋: Waterbirds screen s0~s3, 25개 원판.
- analysis_suff_teacher_align_1031_003305_e9b8.
- 최악 그룹(2) 이미지별 Spearman suffdisc final 0.299/0.317/0.304/0.341, center 0.269/0.265/0.212/0.275. suffdisc 평균 e25 0.235 → final 0.315. 전체 그룹 rho 모든 student 0.25~0.30. suffdisc pick teacher 최악 그룹 KL 0.46~0.56, 고정 centre 0.694, teacher-best 0.043.
- 판정: 방향은 지지하지만 효과 작고 jitdisc student도 일부 정렬.

###### RESULTS.md L360 — 2026-10-30 — H-W13 — self kl_worst 대리 지표는 표본 밖에서 K=29 순위를 틀린다  [부정]
- 데이터셋: Waterbirds screen seed 0.
- analysis_proxy_holdout_1030_182326_7254.
- K=29 kl_worst priorroll 0.391 < rollout 0.443 < center 0.517; WGA rollout 65.41 > center 62.41 > priorroll 60.15. K=12 suffdisc 0.533 < priorroll 0.605 < center 0.694 < rollout 0.700; WGA 58.65 > 56.39 > 54.89 > 45.11. 바뀐 쌍 차이 1.50(threshold 안).
- 판정: H-W10 결론('이 지표로 선택기를 거른다') 철회.

###### RESULTS.md L361 — 2026-10-30 — H-W14 — cutmix/mixup 입력 teacher 충실도와 student place 탐침도 K=29 순위를 설명 못 함  [부정]
- 데이터셋: Waterbirds, seed 1개.
- analysis_prior_failure_1030_182537_611c.
- K=29 cutmix kl_worst priorroll 0.370 < center 0.405 < rollout 0.510; mixup priorroll 0.481 < rollout 0.553 < center 0.590. place 탐침 균형 정확도 rollout 94.80 > center 93.08 > priorroll 92.52.
- 판정: K=29에서는 'full teacher에 충실한 입력 = 좋은 입력' 전제가 성립 안 함. seed 1 재현을 큐에 넣음.

###### RESULTS.md L362 — 2026-10-30 — 라벨 없음 — masked teacher WGA와 student WGA 순위가 K=29·K=49에서 5개 방법 모두 같다  [긍정]
- 데이터셋: Waterbirds screen seed 0, 시드 1개.
- analysis_group_fidelity_1030_143842_1ea0; run screen_*_k29_s0_1030_135953_*.
- K=29 대리: random 14.29 < grid 25.56 < L11 41.35 < center 52.63 < rollout 62.41. student: random 27.82 < grid 36.84 < maskedkd 43.61 < center 62.41 < rollout 65.41.
- 판정: 순위 일치(시드 1개).

###### RESULTS.md L363–L369 — 2026-10-30 — H-W1·H-W2 — 마지막 블록 CLS attention은 teacher에게 나쁜 입력을 주고, 소수 그룹에서 특히 나쁘다  [중립]
- 데이터셋: Waterbirds val. analysis_group_fidelity_1030_143842_1ea0(full-KD student), analysis_group_fidelity_1030_144455_654a(maskedkd@49 student). 값은 masked teacher 정확도 평균 / 최악 그룹.
- L364 full student K=49: L11 86.91/47.37, L9 92.99/72.18, rollout 91.66/72.93, center 91.24/63.91, oracle 91.83/66.17, random 79.23/24.81, grid 74.81/21.80, anti 65.22/3.01.
- L365 mkd49 student K=49: L11 87.32/41.35, L9 92.66/69.17, rollout 92.24/72.18. K=12: L11 75.15/27.07, L9 80.07/58.65, rollout 76.40/47.37. K=29: L11 81.40/27.82, L9 88.57/59.40, rollout 87.66/61.65.
- L366 해석: anti WGA 3(H-W1과 맞음); L9가 L11보다 훨씬 정확; K=12에서 L9 > rollout; nms·half_grid는 L11보다 나쁨(full K=49 WGA 24.81, 38.35) → H-W2(퍼뜨리기) 기각.
- L367 mkd98 student(e25 / e50 / final) WGA: K=49 L9 72.18/70.68/72.93, L11 53.38/51.88/49.62, rollout 66.92/66.17/72.93. K=12 L9 49.62/55.64/57.90, L11 40.60/33.84/29.32, rollout 43.61/48.87/47.37. student 5개 전부 L9 > L11, K=12 L9 > rollout.
- L368 full teacher val 그룹 정확도 [100.0, 94.85, 64.66, 93.98](reference.json). L9 top-49 teacher(WGA 69~73)는 소수 그룹에서 full teacher보다 나음(133장 기준 6~11장 차이).
- L369 주의: teacher 쪽 신호 품질이고 student 결과는 screen으로 따로 확인; 그룹 2·3 val 133장, 1장 0.75%p.
- 판정: H-W1 쪽 지지, H-W2 기각(혼재).

###### RESULTS.md L370 — 2026-10-30 — H-W7 — 마지막 블록 top-K를 받은 teacher는 배경(장소) 정보를 가장 많이 가진다  [중립]
- 데이터셋: Waterbirds.
- analysis_shortcut_probe_1030_160112_bfc0.
- place 선형 탐침 균형 정확도(full student, K=49): L11 86.10, L8 84.09, center 82.89, L10 82.02, rollout 78.38, L9 71.35; full teacher 95.28. K=29·mkd49 student에서도 L11 최고, L9 최저.
- 판정: 기술값. masked teacher WGA와 거의 역순.

###### RESULTS.md L371 — 2026-10-30 — 라벨 없음 — clean 이미지 대리 지표가 처음으로 student 순위를 틀렸다  [부정]
- 데이터셋: Waterbirds.
- analysis_group_fidelity_1030_143842_1ea0, 확인 분석 analysis_train_condition_gap_1030_162956_067e.
- L9@49 대리 72.18 vs rollout 72.93, center 63.91. student WGA midattn 57.89 < center 60.15 < rollout 64.66.
- 판정: 대리 지표 실패(학습 조건 미반영 가설 제기).

###### RESULTS.md L372 — 2026-10-30 — H-W8 — 대리 지표는 그 선택기로 학습한 student로 재야 한다  [긍정]
- 데이터셋: Waterbirds.
- analysis_group_fidelity_1030_143842_1ea0, analysis_train_condition_gap_1030_162956_067e.
- midattn student 자신의 L9@49 WGA e25/e50/final 66.92/59.40/60.90; rollout student 자신 65.41/69.17/68.42. self proxy K=49 순위 L11 41.35 < L9 60.90 < center 63.91 < rollout 68.42 = student WGA 순위 51.88 < 57.89 < 60.15 < 64.66.
- 판정: self 측정으로 순위 일치. mixup/cutmix·drop path는 원인 아님.

###### RESULTS.md L373 — 2026-10-30 — 라벨 없음 — K=12에서는 clean masked-teacher WGA가 student 순위를 예측 못 함  [부정]
- 데이터셋: Waterbirds.
- analysis_window_fidelity_1030_165418_e276; 검증 analysis_proxy_validation_1030_170914_4668.
- center@12 대리 41.35, top_rollout@12 48.12~53.38. student WGA center 56.39 > rollout 45.11.
- 판정: 대리 지표 실패.

###### RESULTS.md L374–L379 — 2026-10-30 — 라벨 없음 — 가장 좋은 대리 지표는 self masked teacher 최악 그룹 KL  [긍정]
- 데이터셋: Waterbirds 16 run.
- analysis_proxy_validation_1030_170914_4668.
- L375 |Spearman|: self kl_worst 0.937(K=12 1.0, K=29 1.0, K=49 0.886), self p_true_worst 0.946, self t_acc_worst 0.935.
- L376 common student 0.85~0.88. self ent_worst 0.693(K=12에서 -0.1).
- L377 스크립트 부호 보정 버그(`key.split("_")[0]`) → t_acc·p_true 상관이 음수로 찍힘, 크기만 읽음.
- L378 K=12 self kl_worst: maskedkd 1.555 > random 1.302 > grid 1.191 > rollout 0.700 > center 0.694(student WGA 순위와 같음).
- L379 K=12 accuracy 기반 지표는 argmax 경계 차이를 과장.
- 판정: 당시 지지. 이후 H-W13(L360)에서 표본 밖 K=29 순위를 틀려 선택기 거르기 용도는 철회됨.

###### RESULTS.md L380 — 2026-10-30 — H-W12 — rollout에 중앙 가우시안 사전을 더하면 최악 그룹 KL이 center·rollout보다 낮아진다  [긍정]
- 데이터셋: Waterbirds.
- analysis_prior_rollout_1030_174424_16a6.
- rollout-trained student kl_worst: K=12 prior_s2 0.637(center 0.694, top_rollout 0.700), K=29 prior_s4 0.390(0.517, 0.443), K=49 prior_s4 0.227(0.300, 0.320). 예외 center12 student K=12 top_rollout 0.603 < prior_s3 0.614. rollout12 student K=29 WGA top_rollout 46.62, prior_s2~s4 60.15~61.65.
- 판정: teacher 쪽 대리 지표 지지(student 결과 아님). 이후 H-W13에서 priorroll student WGA는 rollout보다 낮음.

###### RESULTS.md L381–L382 — 2026-10-30 (라운드 14 갱신) — H-W15 — '지름길 오류를 고치는 teacher 입력'도 student WGA 순위를 설명 못 함  [부정]
- 데이터셋: Waterbirds seed 0 run 20개; 갱신은 seed 1(screen_*_k29_s1_*).
- analysis_shortcut_inherit_1030_183518_f5cf.
- full teacher 오답 79장 중 fix_fw vs student WGA Spearman 0.64. K=29 fix_fw priorroll 40.51 > rollout 37.97 > center 36.71; WGA rollout 65.41 > center 62.41 > priorroll 60.15. 빈도 엔트로피 상관 −0.27. kl_worst 0.94.
- L382 라운드 14 갱신: seed 1에서도 rollout K=29 1위(63.16 대 priorroll 60.90, center 57.89) → teacher 충실도 계열 대리 지표 실패는 잡음 탓이 아님. priorroll–center 순서만 잡음 범위.
- 판정: 대리 지표 실패.

###### RESULTS.md L383 — 2026-10-30 — 라벨 없음 — gradroll@12의 teacher 수준 이득은 MaskedKD 밖 gradroll 고유 토큰에서 온다  [중립]
- 데이터셋: Waterbirds, gradroll12 student final, K=12.
- analysis_gradroll_decomp_1030_193812_07ca.
- masked teacher WGA gradroll 51.88 > rollout 49.62 > center 41.35 > maskedkd 36.09. gradroll∩maskedkd(K의 43%)만 남기고 random·grid로 채우면 25.56·27.07. rollout12·center12 student 50.38→26.32, 48.87→22.56. cdist 4.68(center 1.29). 고노름 비율 0.057 대 0.058. K=29 teacher 수준 gradroll 63.16 vs rollout 60.15(student는 이기지 못함).
- 판정: teacher 수준 분해 기술. student 판정은 screen gradrep@12에 맡김.

## 4. analysis_out/ — 분석 작업 231개 (학습 없는 분석)

출처: `analysis_out/<analysis id>/meta.json`(name·status·meta.question/method/paper) 과 `summary.json`. 날짜는 id 안의 MMDD_HHMMSS. 스크립트 이름(name)별로 묶었다.

### 4.0 개요

- 작업 수 231개: done 225, error 6. 스크립트 이름 217종. 제출 범위 `1030_143842`(analysis_group_fidelity_1030_143842_1ea0) ~ `1105_074004`.
- 날짜별 작업 수: 10-30 15, 10-31 19, 11-01 7, 11-02 23, 11-03 22, **11-04 99, 11-05 46**. 학습 run은 11-04 11:36이 마지막이므로(6절), 루프 마지막 하루 반은 분석만 돌았다.
- 이름 접두어별: cub 57, aircraft 49, cub_lt 36, wb(Waterbirds) 35, caltech 15, 나머지(lateroll 6, score 5, 기타 1–2개씩) 33.
- error 6건 (각 meta.json status; 원인은 4.1–4.4의 해당 항목):
  - analysis_group_fidelity_1030_143842_1ea0
  - analysis_cub_token_marginal_1031_165316_c489
  - analysis_cub_mask_average_1101_061802_efa4
  - analysis_lateroll_cheap_path_1102_221813_eaa7
  - analysis_cub_lt_e50_tail_image_link_1105_005314_789c (`AttributeError: 'NoneType' object has no attribute 'cpu'`; 같은 source_sha로 다시 낸 _1105_005507_789c는 done)
  - analysis_wb_isokl_group_budget_1105_063034_c1a0 (`KeyError: 'val_group_acc_last'`; 재실행 analysis_wb_isokl_group_budget_1105_063238_cf23은 done)
- summary.json이 없는 작업 9개: error 6건 전부 + done 3건(analysis_group_fidelity_1030_144455_654a, analysis_register_tokens_1030_153157_efbe, analysis_shortcut_probe_1030_160112_bfc0). done 3건은 결과가 별도 json 파일에 있다(4.3·4.4 해당 항목).

**출력이 없는 analysis 스크립트** (`analysis/*.py` 221개 중 analysis_out에 같은 name이 없는 것 4개) [중립]:

| 스크립트 | 문서 첫 줄(요약) | 비고 |
|---|---|---|
| `analysis/masked_teacher_dissection.py` | "Dissection of the masked-teacher signal (human, 2026-11-13). No training." KL(T(x)‖T(x_S)) 크기·구성·보정 가능성 측정 | 루프 종료(11-05) 뒤 사람이 쓴 스크립트. 루프 범위 밖 |
| `analysis/surgical_layer_sweep.py` | "Surgical study, offline sweep (human, 2026-11-12)". 블록·헤드별 rollout 순위로 가린 teacher 충실도 측정 | 루프 범위 밖. `surgical/autorun.py`, `surgical/README.md`가 참조 |
| `analysis/object_window.py` | center가 좋은 이유가 "조밀한 연속 영역"인지, 학생 attention이 그 영역을 더 잘 놓을 수 있는지 (H6) | 이전 설정(Waterbirds 전) 작업. `archive/20261030_0235/queue/running/analysis_object_window_1030_022311_43fc.json`에 job만 남음 |
| `analysis/signal_fidelity.py` | 어떤 학생 쪽 해석 신호가 가린 teacher를 full teacher에 가장 가깝게 두는가 (K=12·25·49) | 이전 설정 작업. id analysis_signal_fidelity_1030_014040_eb3d는 `selectors/toknorm.py` META와 archive/20261030_0235의 PROGRESS·RESULTS·PROPOSALS에서만 언급 |

(분석 작업 231개 각각의 요약은 아래 4.1–4.4. 범위를 넷으로 나눠 정리했으므로 각 소절 머리의 "판정 기준" 설명이 조금씩 다르다. 공통: verdict 문자열이 아니라 질문의 효과로 표시.)

### 4.1 aircraft_aug_targets ~ caltech_rollout_identity (62개)
읽는 법
- 날짜는 id 안의 MMDD_HHMMSS를 그대로 옮긴 것이다. 62개 작업 모두 status done이고, error 작업은 없다.
- CI는 `[평균, 하한, 상한(, n)]` 형식이다. 숫자 뒤의 키 이름이 해당 작업 summary.json에서의 출처다.
- 태그 기준: 질문이 묻는 효과(가설)가 지지되면 [긍정], 지지되지 않으면 [부정], 갈리거나 질문이 기술형이면 [중립]이다.
- 주의: 많은 스크립트에서 summary의 verdict 값 "positive"/"negative"/"uncertain"은 CI 부호(하한 > 0 / 상한 < 0 / 0 포함)일 뿐이고, 가설 지지 여부를 뜻하지 않는다(예: analysis/aircraft_runlevel_fidelity.py L180, aircraft_student_closeness.py L146). 그래서 사전 등록 결과 판정(참/거짓)은 PROPOSALS.md 결과 줄을 함께 적었다.
- 축약본에서 가려진 값(`<dict>`, `<list>`, TRUNC)은 원본 summary.json에서 필요한 키만 열어 확인했다.

#### aircraft_aug_targets
- `analysis_aircraft_aug_targets_1104_142404_36f5` (11-04 14:24:04, aircraft final K=29, done) [중립]: crop+flip 시야의 가린 teacher target이 clean 시야보다 run 정확도 순위를 더 잘 따르는지, 그리고 teacher_topk의 maskedkd 대비 target 부족이 학습 시야에서 줄어드는지 물었다. 결과는 갈렸다(P1 거짓, P2 참).
  - P1 `verdict.P1_rho_q_y_all_aug_vs_val_acc_ge_0.5_and_gt_clean` = false: `rho.q_y_all_aug_vs_val_acc` [0.5108, -0.0217, 0.837, 18], clean [0.5728, 0.0133, 0.8948, 18], `aug_minus_clean_rho_q_y_all` [-0.0619, -0.2332, 0.066, 18].
  - P2 `verdict.P2_..._ci_low_gt0` = true: `paired_t95.teacher_topk-maskedkd:q_y_all_aug_minus_clean` [0.0542, 0.0115, 0.0968, 3] (PROPOSALS.md L1192).

#### aircraft_feature_class_margin
- `analysis_aircraft_feature_class_margin_1104_185136_2f8a` (11-04 18:51:36, aircraft final, done) [긍정]: MaskedKD@29로 가리면 student 특징의 이미지별 클래스 여백이 Full@196보다 줄어드는지 물었다. 줄어들었고, CE보다도 낮았다.
  - P1 `subsets.mask_loss.margin_x100_boot` (Full − MaskedKD) [3.937, 3.361, 4.471]
  - P2 `subsets.mask_vs_ce.margin_x100_boot` (MaskedKD − CE) [-3.019, -3.562, -2.49]. verdict의 "negative"는 부호이고, PROPOSALS.md L1337은 이를 "P2 참(상한 < 0)"으로 판정했다.
  - 기록 `kd_gain.margin_x100_boot` [0.917, 0.61, 1.224]

#### aircraft_feature_confuser_teacher
- `analysis_aircraft_feature_confuser_teacher_1104_190202_3ec8` (11-04 19:02:02, aircraft final, done) [긍정]: 특징 공간에서 가장 가까운 다른 클래스가 full teacher의 2순위 클래스와 같은 비율이 Full@196에서 MaskedKD@29보다(그리고 CE보다) 높은지 물었다.
  - P1 `subsets.mask_loss.feat_overlap_x100_boot` [3.524, 1.665, 5.381]; P2 `kd_gain.feat_overlap_x100_boot` [2.381, 0.857, 3.952]
  - 기록 `mask_vs_ce.feat_overlap_x100_boot` [-1.143, -3.0, 0.762] (uncertain), `chance_x100` 1.01

#### aircraft_feedback_snapshots
- `analysis_aircraft_feedback_snapshots_1104_143412_446a` (11-04 14:34:12, aircraft final K=29, e25/e50/final, done) [부정]: maskedkd student의 CLS top-29가 full·ce student보다 teacher rollout 질량을 덜 덮는지, 그리고 그 차이가 학습할수록 커지는지 물었다. 덜 덮지 않았고, 커지지도 않았다.
  - P1 = false: `paired_t95.maskedkd-full:cov_final` [0.0137, -0.0121, 0.0394, 3]
  - P2 = false: `maskedkd-full:cov_final_minus_e25` [-0.0012, -0.0265, 0.0242, 3]

#### aircraft_filter_dkd
- `analysis_aircraft_filter_dkd_1104_233857_ee17` (11-04 23:38:57, aircraft final K=29, 12 run, done) [긍정]: teacher-영역 필터(trustfilt − lateroll)가 더하는 가린 teacher KL이 정답 확률(TCKD) 손실인지, 비정답 모양(NCKD) 손실인지 물었다. 둘 다 잃었고, 70% 남짓이 TCKD였다.
  - P1 `P1_trustfilt_minus_lateroll_tckd_seed_t` [0.1762, 0.161, 0.1914]; P2 `P2_..._wnckd_seed_t` [0.0727, 0.0478, 0.0976]; verdict P1·P2 positive
  - 기록 `record.trustfilt_minus_lateroll_kl_seed_t` [0.2488, 0.2133, 0.2843], `tckd_share_of_kl_gap` 0.7082

#### aircraft_filter_image_link
- `analysis_aircraft_filter_image_link_1104_235036_2084` (11-04 23:50:36, aircraft final K=29, 6 run, done) [부정]: 필터 때문에 가린 teacher가 틀리게 되는 이미지에서 trustfilt student도 더 자주 틀리는지 물었다. 이미지 단위 연결은 불확실하다.
  - P1 `P1_contrast_dS_Gplus_minus_Gzero_pp_boot` [3.1808, -0.4035, 6.8351], verdict P1 uncertain
  - 기록 `record.pearson_dT_dS_boot` [0.084, -0.0096, 0.1698], `mean_dT_pp` 5.5238, `mean_dS_pp` 0.7143

#### aircraft_filter_snapshots
- `analysis_aircraft_filter_snapshots_1104_161434_157c` (11-04 16:14:34, aircraft final K=29, done) [부정]: Waterbirds group 2(H-A90)에서 본 v0 − lateroll student의 masked teacher q_y 차이가 Aircraft에도 있는지 물었다. 차이는 없었다. 다만 사전 예측은 "차이 없음"이었고 그대로 맞았다(PROPOSALS.md L1240, P1·P2 참).
  - `gap_v0_minus_lateroll.final.q_L` [0.001, -0.0363, 0.0383, 3]
  - `verdict.P1_all_qL_gap_final_ci_contains0` true, `P2_..._mean_lt_half_wb_group2` true

#### aircraft_filter_temp
- `analysis_aircraft_filter_temp_1104_232748_7aff` (11-04 23:27:48, aircraft final K=29, 12 run, done) [긍정]: 필터가 더하는 KL이 온도 하나로 지워지는 이동인지, 보정 뒤에도 남는 모양 손실인지 물었다. 모양 손실이 남았다.
  - P1 `P1_trustfilt_minus_lateroll_kl_cal_seed_t` [0.2368, 0.1984, 0.2752], verdict P1 positive
  - 기록 `record.share_of_raw_gap_left_after_cal` 0.9518, `trustfilt_minus_lateroll_kl_raw_seed_t` [0.2488, 0.2133, 0.2843]

#### aircraft_gain_teacher_conf
- `analysis_aircraft_gain_teacher_conf_1104_163219_24af` (11-04 16:32:19, aircraft final, done) [부정]: 이미지별 KD 이득(Full − CE)이 teacher 확신이 낮은 이미지에서 더 큰지 물었다. 차이는 불확실하다.
  - `q1_minus_q5_pct_boot` [-1.429, -4.889, 1.948]; `verdict.P1_low_conf_gain` false
  - 기록 `kd_gain_mean_pct` 1.619, `spearman_conf_gain_boot` [-0.0368, -0.0637, 0.0835]

#### aircraft_inverted_u
- `analysis_aircraft_inverted_u_1104_162332_2b9a` (11-04 16:23:32, aircraft final, done) [부정]: KD 이득이 CE student와 teacher의 attribution 일치도가 중간인 이미지에서 가장 큰지(mentor의 뒤집힌 U) 물었다. 뒤집힌 U자가 아니었다. 다만 사전 예측도 "뒤집힌 U자 아님"이었다(PROPOSALS.md L1244·L1246, P1 참).
  - `verdict.P1_inverted_u` false, `shape` "not_inverted_u_uncertain"
  - `mid_minus_q1_pct_boot` [-1.508, -5.478, 2.242], `mid_minus_q5_pct_boot` [-1.508, -4.786, 1.817], `spearman_agreement_gain` -0.0084

#### aircraft_isokl_budget
- `analysis_aircraft_isokl_budget_1105_062032_1564` (11-05 06:20:32, aircraft crop+flip val, seed 1, done) [중립]: block 6–11 rollout(lateroll)이 29개로 내는 가린 teacher KL을 MaskedKD 규칙이 맞추려면 토큰이 몇 개 필요한지 물었다. 기술형 질문이라 summary에 verdict 키가 없다.
  - P1 `P1_kl_maskedkd49_minus_lateroll29_aug_full` mean -0.0638, ci [-0.1486, 0.0244]; P2 `P2_kl_maskedkd69_minus_lateroll29_aug_full` mean -0.6224, ci [-0.7027, -0.5443]
  - `record.full.aug.iso_budget.maskedkd_vs_lateroll@29` point 47.54, ci [45.6, 49.73], token_ratio_point 1.639
  - 학습 기록 `trained_record.paired_diff.maskedkd@49-lateroll@29` mean 0.667, t95_ci [-1.642, 2.976]

#### aircraft_kd_gain_feature_ncm
- `analysis_aircraft_kd_gain_feature_ncm_1104_181920_0135` (11-04 18:19:20, aircraft final, done) [긍정]: KD 이득(Full − CE)과 가림 손실(Full − MaskedKD@29)이 logit에만 있는지, 특징의 LOO NCM probe에도 보이는지 물었다. 둘 다 특징에도 보였다.
  - P1 `subsets.kd_gain.ncm_pct_boot` [2.048, 0.619, 3.524]; P2 `subsets.mask_loss.ncm_pct_boot` [3.667, 1.952, 5.525]; `P1_kd_gain_in_features`·`P2_mask_loss_in_features` true

#### aircraft_lateroll_ce_feature_ncm
- `analysis_aircraft_lateroll_ce_feature_ncm_1104_182905_5b28` (11-04 18:29:05, aircraft final, done) [부정]: 같은 비용의 lateroll@29가 CE 대비 특징(NCM) 이득을 지키는지, 그리고 Full@196 대비 얼마가 남는지 물었다. 둘 다 불확실하다.
  - P1 `subsets.late_gain.ncm_pct_boot` [0.905, -0.762, 2.619] (false); P2 `subsets.resid_loss.ncm_pct_boot` [1.143, -0.381, 2.714] (false)

#### aircraft_lateroll_confuser_teacher
- `analysis_aircraft_lateroll_confuser_teacher_1104_191222_cc64` (11-04 19:12:22, aircraft final, done) [중립]: lateroll@29 student가 full teacher의 2순위 클래스를 특징 공간에서 지키는지 물었다. 결과가 갈렸다: Full 대비로는 일부를 잃었고(P1 positive), MaskedKD 대비 우위는 불확실했다(P2 uncertain).
  - P1 `subsets.resid_loss.feat_overlap_x100_boot` [2.19, 0.476, 3.905]; P2 `subsets.late_gain.feat_overlap_x100_boot` [1.286, -0.429, 2.905]
  - 기록 `late_gain.logit_overlap_x100_boot` [4.143, 2.286, 5.952]

#### aircraft_lateroll_cost_fidelity
- `analysis_aircraft_lateroll_cost_fidelity_1104_165052_3d58` (11-04 16:50:52, aircraft final K=29, done) [부정]: lateroll의 MaskedKD 대비 정확도 이득이 MaskedKD 가린 teacher가 full teacher에서 가장 먼 이미지에 몰리는지 물었다. 불확실하다.
  - `q5_minus_q1_gain_pct_boot` [1.429, -2.951, 5.887]; `verdict.P1_gain_in_low_fidelity` false
  - 기록 `gain_mean_pct` 0.905, `lateroll_cost_own_kl_q5_minus_q1_pct_boot` [5.0, 0.401, 9.847]

#### aircraft_lateroll_feature_ncm
- `analysis_aircraft_lateroll_feature_ncm_1104_180122_bdc4` (11-04 18:01:22, aircraft final K=29, done) [부정]: lateroll의 MaskedKD 대비 logit 정확도 이득이 특징 NCM 이득보다 큰지 물었다. 차이는 불확실하다.
  - `subsets.logit_minus_ncm_gain_pct_boot` [-1.524, -3.524, 0.381]; `verdict.P1_logit_gain_exceeds_ncm_gain` false
  - 기록 `ncm_gain_pct_boot` [2.524, 1.048, 4.095], `logit_gain_pct_boot` [1.0, -0.524, 2.429]

#### aircraft_lateroll_proxy
- `analysis_aircraft_lateroll_proxy_1102_173859_778c` (11-02 17:38:59, aircraft, seed 1 student 3개, done) [긍정]: roll6(late-block rollout, lateroll)이 maskedkd 순위(roll11)·full rollout(roll0)·random보다 K=29·12에서 가린 teacher TCKD/KL을 낮게 유지하는지 물었다(CUB H-C2c의 Aircraft 판).
  - 원본 `verdict`: student 3개(ce0_s1, full196_s1, maskedkd98_s1) × K(29, 12) × 기준(roll0, roll11, random) 18칸 모두 true. PROPOSALS.md L632에 "P1·P2·P3 모두 참"으로 적혀 있다.
  - summary에는 칸별 수치 키가 없다(기록 없음).

#### aircraft_mask_attn_concentration_snap
- `analysis_aircraft_mask_attn_concentration_snap_1104_211324_aabb` (11-04 21:13:24, aircraft final K=29, done) [부정]: MaskedKD student의 CLS attention이 e25 → final 사이에 몰리는지, 그리고 더 몰린 이미지에서 신호를 더 잃는지 물었다. 몰리지 않고 오히려 퍼졌고, 연결도 불확실했다.
  - P1 `P1_spearman_dconc_dG_maskedkd` [-0.0538, -0.1269, 0.0227] (uncertain); P2 `P2_mean_dconc_maskedkd` [-0.0095, -0.0111, -0.0079] (예측의 반대 방향, PROPOSALS.md L1445)
  - 기록 `mean_dG.maskedkd` [0.1655, 0.1007, 0.2314], `jaccard_e25_final_per_seed.maskedkd` [0.5391, 0.5155, 0.5364]

#### aircraft_mask_calibration
- `analysis_aircraft_mask_calibration_1104_192256_9dbb` (11-04 19:22:56, aircraft final, done) [긍정]: MaskedKD@29가 Full@196보다 student val NLL과 ECE를 올리는지, 그리고 lateroll@29가 이를 되찾는지 물었다. 둘 다 올렸고, lateroll은 일부를 되찾았다.
  - P1 `subsets.mask_cost.nll_boot` [0.2799, 0.2512, 0.3101]; P2 `mask_cost.ece_x100_boot` [10.159, 7.199, 11.327]
  - 기록 `late_save.nll_boot` [0.1672, 0.1478, 0.1868], `late_resid.nll_boot` [0.1128, 0.0904, 0.1347]

#### aircraft_mask_churn_teacher_rank_aug
- `analysis_aircraft_mask_churn_teacher_rank_aug_1104_214637_ac22` (11-04 21:46:37, aircraft final K=29, crop+flip 2시야, done) [긍정]: MaskedKD가 e25 → final 사이에 버린 patch가 새로 들인 patch보다 teacher rollout 순위가 높은지, 그리고 이것이 신호 손실과 함께 가는지 물었다. 둘 다 그랬다.
  - P1 `P1_mean_d_dropped_minus_entered_maskedkd` [0.0864, 0.0742, 0.0977]; P2 `P2_spearman_d_dG_maskedkd` [0.2955, 0.2252, 0.3577]
  - 기록 `per_seed_mean_d.maskedkd` [0.1393, 0.1514, -0.0316] (seed 3은 반대 방향)

#### aircraft_mask_churn_teacher_rank_snap
- `analysis_aircraft_mask_churn_teacher_rank_snap_1104_213525_29b4` (11-04 21:35:25, aircraft final K=29, clean, done) [긍정]: 위 aug 판과 같은 질문을 clean 시야에서 물었다.
  - P1 `P1_mean_d_dropped_minus_entered_maskedkd` [0.0985, 0.084, 0.1131]; P2 `P2_spearman_d_dG_maskedkd` [0.2555, 0.185, 0.3227]
  - 기록 rollout `mean_d.rollout` [-0.0079, -0.0134, -0.0024]

#### aircraft_mask_cost_fidelity
- `analysis_aircraft_mask_cost_fidelity_1104_164143_f8c7` (11-04 16:41:43, aircraft final, done) [긍정]: MaskedKD@29의 Full@196 대비 이미지별 정확도 손실이 가린 teacher soft label이 더 먼 이미지에서 큰지 물었다. 컸다.
  - `q5_minus_q1_pct_boot` [6.19, 1.715, 11.122]; `verdict.P1_cost_in_low_fidelity` true
  - 기록 `per_seed_q5_minus_q1_t` [7.381, -7.7112, 22.4731, 3], `spearman_kl_teacher_conf` -0.3304 (teacher 확신과 섞여 있음)

#### aircraft_mask_cost_fidelity_strat
- `analysis_aircraft_mask_cost_fidelity_strat_1104_171636_5a44` (11-04 17:16:36, aircraft final, done) [부정]: 위 효과가 full teacher 확신 3분위 안에서도(난이도 고정) 남는지 물었다(CUB H-A98 재현). 불확실하다.
  - `D_conf_strata_pct_boot` [3.2575, -0.1914, 6.6503]; `verdict.P1_survives` false
  - 기록 `D_ce_strata_pct_boot` [4.9688, 0.1308, 9.6653]

#### aircraft_mask_k_calibration
- `analysis_aircraft_mask_k_calibration_1104_194355_c417` (11-04 19:43:55, aircraft final, done) [중립]: MaskedKD의 NLL 손실이 K가 커지면 줄어드는지, K=98에서도 남는지 물었다. K가 커지면 줄었지만(P2 positive), K=98에서 남는지는 불확실했다(P1 uncertain).
  - P1 `subsets.k98_cost.nll_boot` [0.0044, -0.0113, 0.0207]; P2 `subsets.dose_12_vs_49.nll_boot` [0.5796, 0.5481, 0.6106]
  - 기록 `k12_cost.nll_boot` [0.6703, 0.627, 0.7099], `k29_cost` [0.2799, 0.2511, 0.3094], `k49_cost` [0.0907, 0.0704, 0.1092]

#### aircraft_mask_keep_churn_snap
- `analysis_aircraft_mask_keep_churn_snap_1104_212427_8640` (11-04 21:24:27, aircraft final K=29, done) [긍정]: MaskedKD의 남긴 집합이 e25 → final 사이에 많이 바뀐 이미지일수록 가린 teacher 신호를 더 잃는지 물었다. 그랬다.
  - P1 `P1_spearman_churn_dG_maskedkd` [0.0961, 0.0213, 0.1745]; P2 `P2_partial_spearman_churn_dG_maskedkd` [0.1294, 0.0539, 0.2046]
  - 기록 `mean_churn` maskedkd [0.4696, 0.463, 0.4765], rollout [0.2095, 0.203, 0.2162]

#### aircraft_mask_loss_ncm_fidelity
- `analysis_aircraft_mask_loss_ncm_fidelity_1104_183953_bf51` (11-04 18:39:53, aircraft final, done) [부정]: MaskedKD@29의 특징(NCM) 손실이 가린 teacher가 먼 이미지에 몰리는지 물었다. 불확실하다. logit 손실은 몰렸다.
  - P1 `P1_ncm_loss_q5_minus_q1_pct_boot` [-0.2381, -5.6713, 4.9464], `P1_ncm_loss_in_low_fidelity` false
  - 기록 `logit_loss_q5_minus_q1_pct_boot` [6.1905, 1.4601, 10.9605]

#### aircraft_mask_tempscale
- `analysis_aircraft_mask_tempscale_1104_193313_0d08` (11-04 19:33:13, aircraft final, done) [중립]: MaskedKD@29 − Full@196의 NLL/ECE 차이가 held-out 온도 보정 뒤에도 남는지 물었다. 결과가 갈렸다: NLL 차이는 남았고(P1 positive), ECE 차이는 불확실했다(P2 uncertain).
  - P1 `subsets.mask_cost.tnll_boot` [0.1416, 0.1058, 0.1774], `frac_raw_gap_left` 0.5059; P2 `mask_cost.tece_x100_boot` [-0.779, -2.089, 1.282]

#### aircraft_maskedkd_fidelity_k
- `analysis_aircraft_maskedkd_fidelity_k_1102_204031_9f0e` (11-02 20:40:31, aircraft, seed 1 student, done) [긍정]: MaskedKD 가린 teacher가 K=98/49/29/25/12에서 얼마나 충실한지, 같은 K의 CUB와 비교해 물었다. Aircraft가 덜 충실했다(F1·F2 참, PROPOSALS.md L671).
  - `verdict.F1_kl98_above_cub` true, `F2_top1_98_below_cub` true
  - `maskedkd98_s1.maskedkd@98` kl 0.1818, top1_agree 88.0; `maskedkd@29` kl 1.765, top1_agree 49.14; `maskedkd@12` kl 3.5803

#### aircraft_mkd_image_link
- `analysis_aircraft_mkd_image_link_1105_000102_96a3` (11-05 00:01:02, aircraft final K=29, 6 run, done) [부정]: maskedkd 마스크 때문에 가린 teacher가 틀리는 이미지(maskedkd vs lateroll)에서 maskedkd student도 더 자주 틀리는지 물었다. 불확실하다.
  - P1 `P1_contrast_dS_Gplus_minus_Gzero_pp_boot` [1.9511, -0.9586, 4.8904], verdict uncertain
  - 기록 `record.mean_dT_pp` 12.8095, `mean_dS_pp` 1.0, `pearson_dT_dS_boot` [0.12, 0.0401, 0.1974]

#### aircraft_proxy_cwrong
- `analysis_aircraft_proxy_cwrong_1102_175553_169e` (11-02 17:55:53, aircraft final seed 1, K=12·29, 8점, done) [부정]: 가린 teacher의 확신 오답 질량(cwrong)이 selector 간 student 정확도 순위를 맞히는지 물었다. 유의하지 않다. summary에는 verdict 키가 없고, PROPOSALS.md L652에 "R1 참, R2 참, R3 거짓"으로 적혀 있다.
  - `cwrong_self.mean_within_k_rho` -0.3581, `perm_p_one_sided_neg` 0.20028, `pooled_rho` -0.5783
  - 원본 `cwrong_self.within_k` K=12 rho -0.3162, K=29 rho -0.4 (각 n 4)

#### aircraft_proxy_validation
- `analysis_aircraft_proxy_validation_1102_174801_94bc` (11-02 17:48:01, aircraft final seed 1, K=12·29, done) [부정]: 가린 teacher의 KL/TCKD가 같은 K 안 selector 정확도 순위를 맞히는지 물었다. K=12에서는 순위가 거꾸로였고, K 평균으로는 맞히지 못했다. summary에는 verdict 키가 없다. PROPOSALS.md L644는 "Q1·Q2·Q3 모두 참"으로 판정했는데, 사전 예측에 K=12의 역전이 들어 있었기 때문이다.
  - `kl_self.mean_within_k_rho` 0.0743, `perm_p_one_sided_neg` 0.58324
  - 원본 `kl_self.within_k` K=12 rho 0.9487, K=29 rho -0.8 (각 n 4)

#### aircraft_runlevel_fidelity
- `analysis_aircraft_runlevel_fidelity_1104_230650_162b` (11-04 23:06:50, aircraft final K=29, 7 arm·21 run, done) [긍정]: 각 run 자기 규칙으로 잰 가린 teacher 충실도가 run 정확도 순위를 따르는지 물었다. 따른다(KL이 낮을수록 정확도가 높음). verdict의 "negative"는 ρ의 부호다(PROPOSALS.md L1536).
  - P1 `P1_spearman_kl_acc_runs` [-0.739, 0.0001, 0.9999]; P2 `P2_spearman_kl_acc_arms` [-0.8929, 0.0066, 0.9966] (형식 [rho, p_lower, p_upper])
  - 기록 `record.spearman_kl_acc_runs_no_random` [-0.6244, 0.003, 0.9971]

#### aircraft_selector_calibration
- `analysis_aircraft_selector_calibration_1104_195457_64c2` (11-04 19:54:57, aircraft final K=29, done) [긍정]: MaskedKD의 NLL 손실이 student-attention 규칙에만 있는 것인지, 다른 K=29 selector도 같이 겪는 것인지 물었다. MaskedKD가 rollout·trustmask_v1보다 손실이 컸다.
  - P1 원본 `subsets.maskedkd_vs_rollout.nll_boot` [0.1221, 0.1002, 0.1437]; P2 `subsets.maskedkd_vs_trustmask_v1.nll_boot` [0.1846, 0.1637, 0.2055]; 둘 다 positive
  - 기록 `subsets.maskedkd_cost.nll_boot` [0.2799, 0.2505, 0.3087]

#### aircraft_selector_nontarget_shape
- `analysis_aircraft_selector_nontarget_shape_1104_201645_aeb1` (11-04 20:16:45, aircraft final K=29, done) [긍정]: 온도 보정 뒤 student의 비정답 분포가 MaskedKD에서 Rollout/TrustMask_v1보다 full teacher와 더 먼지 물었다. 더 멀었다.
  - P1 원본 `subsets.P1_mask_minus_rollout.nt_tempered_boot` [0.1317, 0.1063, 0.1606]; P2 `subsets.P2_mask_minus_v1.nt_tempered_boot` [0.1268, 0.1024, 0.1522]
  - 기록 verdict `mask_minus_tome`·`mask_minus_random` "negative": MaskedKD가 tome·random보다는 가깝다(PROPOSALS.md L1404: −0.359, −0.147).

#### aircraft_selector_nontarget_split
- `analysis_aircraft_selector_nontarget_split_1104_202803_57bc` (11-04 20:28:03, aircraft final K=29, done) [긍정]: MaskedKD − Rollout의 비정답 모양 손실이 teacher의 혼동 상위 5개 클래스에 있는지, 나머지 클래스에 있는지 물었다. 두 부분 모두 양수였고, 대부분은 상위 5개에 있었다.
  - P1 원본 `subsets.P_mask_minus_rollout.mass_head_boot` [0.1203, 0.0935, 0.1465]; P2 `tail_boot` [0.0114, 0.0092, 0.0135]
  - `share_mass_head_of_nt` [0.9136, 0.888, 0.9337]

#### aircraft_selector_tempscale
- `analysis_aircraft_selector_tempscale_1104_200542_1624` (11-04 20:05:42, aircraft final K=29, done) [긍정]: MaskedKD − Rollout과 MaskedKD − TrustMask_v1의 NLL 차이가 held-out 온도 보정 뒤에도 남는지 물었다. 남았다. ECE 차이는 불확실했다.
  - P1 원본 `subsets.P1_mask_minus_rollout.tnll_boot` [0.056, 0.0258, 0.0864], `frac_raw_gap_left` 0.4589; P2 `P2_mask_minus_v1.tnll_boot` [0.0964, 0.0673, 0.1255], `frac_raw_gap_left` 0.5222

#### aircraft_signal2_fixable
- `analysis_aircraft_signal2_fixable_1103_101502_53d0` (11-03 10:15:02, aircraft, trustmask_v1 student seed 1–3, done) [부정]: 가린 teacher의 오답 이력이 최종 오답을 예측하는지, 그리고 오답이 많은 이미지에 토큰을 옮기면(평균 K 고정) 균등·무작위 배분보다 나은지 물었다. 이력은 예측했지만, 재배분은 나아지지 않았다(PROPOSALS.md L945).
  - P1 true: `all.spearman_hist_vs_final_err` [0.9294, 0.9118, 0.9482]
  - P2 false: `all.sig2_minus_uniform_ok` [-0.0424, -0.0629, -0.021]; P3 false: `sig2_minus_random_ok` [-0.0126, -0.0272, 0.0019]; P4 false: `sig2_minus_uniform_fid` [0.0524, -0.01, 0.1142]

#### aircraft_signal_student_nt_link
- `analysis_aircraft_signal_student_nt_link_1104_204042_2c89` (11-04 20:40:42, aircraft final K=29, done) [긍정]: MaskedKD student가 Rollout보다 비정답 모양을 더 잃는 이미지가, MaskedKD 가린 teacher가 비정답 모양을 더 잃는 이미지와 같은지 물었다. 같았다.
  - P1 `P1_spearman_dS_dG` [0.2385, 0.1645, 0.3081]; P2 `P2_mean_dG_signal` [0.4787, 0.3763, 0.5802]

#### aircraft_signal_student_nt_link_aug
- `analysis_aircraft_signal_student_nt_link_aug_1104_205219_2cf0` (11-04 20:52:19, aircraft final K=29, crop+flip 2시야, done) [긍정]: 같은 질문을 학습식 crop+flip 시야에서 물었다.
  - P1 `P1_spearman_dS_dG_aug` [0.2572, 0.1811, 0.3273]; P2 `P2_mean_dG_signal_aug` [0.4272, 0.339, 0.519]
  - 기록 `rho_aug_minus_clean` [0.0187, -0.0765, 0.1081] (uncertain)

#### aircraft_signal_student_nt_link_snap
- `analysis_aircraft_signal_student_nt_link_snap_1104_210249_790b` (11-04 21:02:49, aircraft final K=29, done) [긍정]: patch를 학습 중 KD 신호를 만든 e25·e50 snapshot student가 골라도 같은 이미지 단위 연결이 있는지 물었다. 있었다.
  - P1 `P1_spearman_dS_final_dG_mid` [0.2479, 0.1718, 0.3219]; P2 `P2_mean_dG.e25` [0.3776, 0.286, 0.4635], `e50` [0.3764, 0.2808, 0.469]
  - 기록 `rho_mid_minus_final` [0.0094, -0.0357, 0.0534]

#### aircraft_signal_student_nt_link_ttopk
- `analysis_aircraft_signal_student_nt_link_ttopk_1104_215913_f206` (11-04 21:59:13, aircraft final K=29, done) [긍정]: 같은 연결이 MaskedKD − teacher_topk 짝에서도 있는지 물었다. 있었다.
  - P1 `P1_spearman_dS_dG_maskedkd_minus_teacher_topk` [0.2036, 0.1311, 0.2733]; P2 `P2_mean_dG_signal_maskedkd_minus_teacher_topk` [0.1959, 0.0888, 0.307]
  - 기록 `pairs.rollout-teacher_topk.mean_dG_signal` [-0.2828, -0.3726, -0.1878]

#### aircraft_student_closeness
- `analysis_aircraft_student_closeness_1105_022942_c05d` (11-05 02:29:42, aircraft K=29, 24 run, done) [긍정]: 정확도가 비슷한 trustfilt와 maskedkd student 가운데, trustfilt student가 여전히 full teacher에 더 가까운지 물었다. 더 가까웠다. verdict의 "negative"는 차이의 부호다(PROPOSALS.md L1688). 축약본의 TRUNC 부분은 원본에서 확인했다.
  - P1 원본 `P1_trustfilt_minus_maskedkd_student_kl_seed_t` [-0.1443, -0.1956, -0.0931, [-0.1363, -0.1677, -0.1289]]; P2 `P2_..._wnckd_seed_t` [-0.0429, -0.0605, -0.0253, ...]
  - 기록 `record.trustfilt_minus_maskedkd_acc_seed_t` [0.2857, -1.8729, 2.4443, ...], `spearman_kl_vs_acc_18runs` [-0.5542, 0.0103, 0.9897]

#### aircraft_trust_gap
- `analysis_aircraft_trust_gap_1103_074928_b0d8` (11-03 07:49:28, aircraft K=29, full student seed 1–3, done) [중립]: 두 가지를 물었다. (A) 학습할수록 student와 teacher 지도의 일치가 오르고, student 단독 선택이 teacher 필터를 따라잡는 전환점이 있는가. (B) gap 토큰은 가린 teacher 충실도와 student 거리 중 어느 경로로 해를 주는가. 결과가 갈렸다: A1–A3는 거짓, B1·B2는 참.
  - `verdict.A1_overlap_rises`·`A2_switch_point`·`A3_overlap_flags_filter_images` false; `B1_gap_hurts_fidelity`·`B2_gap_farther_from_student` true
  - `final.spearman_overlap_vs_fidSminusF` [0.2226, 0.1454, 0.293] (예측과 반대 방향); PROPOSALS.md L889의 B1 fid(G50) − fid(F)는 +0.19 [+0.13, +0.26]

#### aircraft_trust_weight
- `analysis_aircraft_trust_weight_1103_083603_2c5c` (11-03 08:36:03, aircraft K=29, lateroll student seed 1–3, done) [중립]: 남긴 토큰 안의 teacher 지도 질량(cov)이 이미지별 가린 teacher 충실도를 teacher forward 전에 예측하는지 물었다. 결과가 갈렸다: cov는 예측했지만, student 엔트로피가 훨씬 강했다(P2 거짓).
  - P1 true: `final.spearman_vs_fid.cov` [-0.1774, -0.2493, -0.1023]; P2 false: `final.absdiff_cov_minus_ent_vs_fid` [-0.4991, -0.5822, -0.4189], `spearman_vs_fid.ent` [0.6765, 0.6355, 0.7164]
  - P3 true: `final.wfid_minus_uniform.cov` [-0.0401, -0.0589, -0.0227] (ent 가중 [-0.2852, -0.3259, -0.2441]); P4 true

#### aircraft_ttopk_addone
- `analysis_aircraft_ttopk_addone_1104_223210_648f` (11-04 22:32:10, aircraft final Rollout@29, done) [긍정]: teacher 자기 rollout top-29에만 있는 patch를 하나씩 교집합에 더하면, student top-29에만 있는 patch보다 비정답 신호를 덜 되돌리는지, 그리고 이 차이가 이미지 단위 집합 손실을 따라가는지 물었다. 둘 다 그랬다.
  - P1 `P1_mean_dM_singlepatch_DT_minus_DR` [0.0416, 0.0227, 0.0603]; P2 `P2_spearman_dM_dG` [0.6492, 0.5936, 0.7002]

#### aircraft_ttopk_addone_why
- `analysis_aircraft_ttopk_addone_why_1104_224335_8339` (11-04 22:43:35, aircraft final Rollout@29, done) [중립]: 차이 집합 patch의 단일 가치가 teacher 특징의 새로움으로 설명되는지, 교집합과의 인접성으로 설명되는지 물었다. 새로움과의 연결은 불확실했고, 인접할수록 더 되돌리는 약한 연관이 있었다(PROPOSALS.md L1520).
  - P1 `P1_mean_within_image_spearman_novT_G` [-0.0206, -0.0429, 0.0013, 687] (uncertain); P2 `P2_mean_within_image_spearman_adj_G` [-0.0449, -0.0649, -0.0252, 687] (상한 < 0)

#### aircraft_ttopk_image_why
- `analysis_aircraft_ttopk_image_why_1104_225443_04dc` (11-04 22:54:43, aircraft final Rollout@29, done) [중립]: teacher top-29와 student top-29의 신호 차이가 teacher 확신이 낮은 이미지에서 큰지, teacher 지도가 평평한 이미지에서 큰지 물었다. 확신 쪽은 불확실했고, 평평한(자기 top-29 질량이 낮은) 이미지에서 약하게 컸다.
  - P1 `P1_spearman_conf_T_dG` [-0.0429, -0.1158, 0.031]; P2 `P2_spearman_mass_T_dG` [-0.0833, -0.16, -0.0117]

#### aircraft_ttopk_set_shape
- `analysis_aircraft_ttopk_set_shape_1104_221111_a111` (11-04 22:11:11, aircraft final Rollout@29, done) [부정]: teacher 자기 rollout top-29가 student top-29보다 공간적으로 더 뭉쳐 있는지, 그리고 더 뭉친 이미지에서 신호를 더 잃는지 물었다. 반대였다: teacher 집합이 더 흩어져 있었다(RESULTS.md L223, "예측(뭉침)과 반대").
  - P1 `P1_mean_dSpread_rollout_minus_teacher_top29` [-0.8136, -0.8772, -0.7556]; P2 `P2_spearman_dSpread_dG` [-0.0941, -0.1689, -0.0174]

#### aircraft_ttopk_sink_diff
- `analysis_aircraft_ttopk_sink_diff_1104_222128_cdca` (11-04 22:21:28, aircraft final Rollout@29, done) [중립]: teacher 집합에만 있는 patch가 teacher의 고노름 sink 토큰인지, 그리고 집합 차이가 spread를 통제해도 신호 손실을 설명하는지 물었다. 결과가 갈렸다: sink 기전은 반대로 나왔고(sink가 더 적음), 집합 차이와 손실의 연결은 남았다.
  - P1 `P1_mean_dSink_teacher_only_minus_student_only` [-0.0402, -0.0552, -0.0244]; P2 `P2_partial_spearman_1mJaccard_dG_given_dSpread` [0.1051, 0.034, 0.1782]
  - 기록 `record.teacher_last_block_cls_attn_mass_on_sinks` 0.4842

#### attn_mass_fidelity
- `analysis_attn_mass_fidelity_1102_205746_826c` (11-02 20:57:46, aircraft, maskedkd98 seed 1, done) [긍정]: MaskedKD의 CLS attention이 CUB보다 Aircraft에서 더 퍼져 있는지(top-K 밖 질량이 큰지), 그리고 남은 질량이 이미지별 가린 teacher KL을 따라가는지 물었다. 둘 다 그랬다. summary에는 verdict 키가 없고, PROPOSALS.md L691에 "E1 참, E2 참"으로 적혀 있다.
  - `out_mass@98_mean` 0.11286, `spearman_outmass_kl@98_ci` [0.1851, 0.3276] (점추정 0.2569), `eff_tokens_mean` 108.684
- `analysis_attn_mass_fidelity_1102_205750_826c` (11-02 20:57:50, cub, maskedkd98 seed 1, done) [긍정]: 같은 질문의 CUB 판이다.
  - `out_mass@98_mean` 0.09915, `spearman_outmass_kl@98` 0.3656 [0.2913, 0.4333], `eff_tokens_mean` 93.936

#### caltech_aug_fidelity
- `analysis_caltech_aug_fidelity_1105_030940_4124` (11-05 03:09:40, caltech crop+flip val, seed 1, done) [긍정]: crop+flip 시야에서도 lateroll·trustfilt 가린 teacher가 K=29에서 MaskedKD보다 full teacher에 가까운지 물었다. 가까웠다. summary에는 verdict 키가 없어 PROPOSALS.md L1723을 근거로 판정했다.
  - P1 `P1_lateroll_minus_maskedkd_aug_kl_full_K29` mean -1.0125, ci [-1.0798, -0.9461]; P2 `P2_trustfilt_minus_maskedkd_aug_kl_full_K29` mean -0.5619, ci [-0.6422, -0.4838]

#### caltech_center_aug_fidelity
- `analysis_caltech_center_aug_fidelity_1105_041900_ccc4` (11-05 04:19:00, caltech crop+flip val, done) [부정]: crop 시야에서도 고정 centre@K 마스크가 K=29에서 lateroll보다 teacher를 잘 보존하는지 물었다. 그렇지 않았다. 이 crop 시야에서는 lateroll이 더 보존했다(centre 가설에는 [부정], lateroll에는 유리한 결과; PROPOSALS.md L1789).
  - P1 `P1_kl_lateroll_minus_center_aug_full_K29` mean -0.2807, ci [-0.3674, -0.1931]; P2 `P2_aug_minus_clean_lateroll_center_gap_full_K29` mean -0.4187, ci [-0.51, -0.3238]

#### caltech_center_fidelity
- `analysis_caltech_center_fidelity_1105_040932_ef9f` (11-05 04:09:32, caltech clean val, done) [중립]: 두 가지를 물었다. clean val에서 centre@29가 lateroll만큼 teacher를 보존하는가, 그리고 lateroll이 MaskedKD보다 가운데에 쏠려 고르는가. 결과가 갈렸다: centre가 lateroll보다 더 보존했지만, lateroll의 가운데 쏠림은 등록 기준(0.10)보다 작았다(PROPOSALS.md L1779).
  - P1 `P1_kl_lateroll_minus_center_full_K29` mean 0.138, ci [0.0371, 0.2342]; P2 `P2_in_center_share_lateroll_minus_maskedkd_full_K29` mean 0.06, ci [0.0551, 0.0651]

#### caltech_fidelity_student_gap
- `analysis_caltech_fidelity_student_gap_1105_032955_9b59` (11-05 03:29:55, caltech val, K=98, seed 1, done) [부정]: MaskedKD@98 가린 teacher가 먼 이미지일수록 MaskedKD@98 student가 Full student보다 teacher에서 먼지, 그리고 이것이 이미지 난이도(CE 대조)를 넘어서는지 물었다. 연관은 있었지만 난이도와 구분되지 않았다(PROPOSALS.md L1743).
  - P1 `P1_spearman_F_maskedkd98own_vs_Gmk` mean 0.0705, ci [0.0268, 0.1106]; P2 `P2_spearman_Gmk_minus_Gce` mean -0.0323, ci [-0.079, 0.0131]

#### caltech_filter_dkd
- `analysis_caltech_filter_dkd_1105_033847_67f1` (11-05 03:38:47, caltech val, seed 1, done) [긍정]: lateroll − MaskedKD 가린 teacher KL 차이가 TCKD 손실인지 wNCKD 손실인지 물었다. lateroll은 둘 다 덜 잃었고, 차이의 대부분이 TCKD였다(PROPOSALS.md L1752).
  - P1 `P1_lateroll_minus_maskedkd_tckd_full_K29` mean -1.0935, ci [-1.1843, -1.0031]; P2 `P2_..._wnckd_full_K29` mean -0.0497, ci [-0.0681, -0.0304]
  - `tckd_share_of_kl_gap` 0.9565

#### caltech_isokl_budget
- `analysis_caltech_isokl_budget_1105_050046_496d` (11-05 05:00:46, caltech crop+flip val, seed 1, done) [중립]: lateroll@29와 같은 가린 teacher KL을 MaskedKD 규칙으로 내려면 토큰이 몇 개 필요한지 물었다. 기술형 질문이라 verdict 키가 없다.
  - P1 `P1_kl_maskedkd49_minus_lateroll29_aug_full` mean -0.7744, ci [-0.8327, -0.7144]; P2 `P2_kl_maskedkd69_minus_lateroll29_aug_full` mean -1.5387, ci [-1.6019, -1.4779]
  - 원본 `record.full.aug.iso_budget.maskedkd_vs_lateroll@29` point 38.92, ci [38.3, 39.7], token_ratio_point 1.342

#### caltech_kcurve_fidelity
- `analysis_caltech_kcurve_fidelity_1105_032022_dd15` (11-05 03:20:22, caltech val, seed 1, done) [중립]: lateroll − MaskedKD의 KL 차이가 K(12, 29, 49)에 따라 어떻게 바뀌는지, 그리고 MaskedKD가 무작위 선택보다 나은지 물었다. 결과가 갈렸다: lateroll 우위는 K=12·49에서도 유지됐지만, MaskedKD와 무작위의 차이는 불확실했다(PROPOSALS.md L1734).
  - P1 `P1_lateroll_minus_maskedkd_kl_full_K12` mean -0.5025, ci [-0.595, -0.4185]; P2 `..._K49` mean -0.4873, ci [-0.5485, -0.426]
  - P3 `P3_random_minus_maskedkd_kl_full_K29` mean -0.0932, ci [-0.1922, 0.0061]

#### caltech_mask_fidelity
- `analysis_caltech_mask_fidelity_1105_025943_3e04` (11-05 02:59:43, caltech val, seed 1, done) [긍정]: Caltech-256에서도 lateroll·trustfilt 가린 teacher가 K=29에서 MaskedKD보다 full teacher에 가까운지 물었다(1단계 데이터셋과 같은 방향인지). 가까웠다(PROPOSALS.md L1714).
  - P1 `P1_lateroll_minus_maskedkd_kl_full_K29` mean -1.1432, ci [-1.2363, -1.051]; P2 `P2_trustfilt_minus_maskedkd_kl_full_K29` mean -0.4472, ci [-0.5488, -0.34]

#### caltech_mass_alloc
- `analysis_caltech_mass_alloc_1105_051227_a85a` (11-05 05:12:27, caltech crop+flip val, done) [중립]: 평균 토큰 수를 맞춘 상태에서, student-rollout 질량 문턱으로 시야마다 토큰 수를 정하는 방식이 고정 K보다 나은지, 같은 수를 이미지 사이에 섞은 것보다 나은지 물었다. 결과가 갈렸다: 고정 K와의 차이는 불확실했고, 섞은 것보다는 나았다(PROPOSALS.md L1839).
  - P1 `P1_kl_mass_minus_uniform_M29_aug_full` mean 0.0075, ci [-0.0339, 0.0492]; P2 `P2_kl_mass_minus_shuffle_M29_aug_full` mean -0.1188, ci [-0.1661, -0.0669]

#### caltech_mass_shrink
- `analysis_caltech_mass_shrink_1105_052938_a01c` (11-05 05:29:38, caltech crop+flip val, done) [긍정]: 질량 문턱 토큰 수를 고정 K 쪽으로 절반 수축하면, 고정 K보다 그리고 수축하지 않은 판보다 soft label을 더 보존하는지 물었다. 둘 다 그랬다(PROPOSALS.md L1849).
  - P1 `P1_kl_mass0.5_minus_uniform_M29_aug_full` mean -0.0332, ci [-0.0574, -0.0081]; P2 `P2_kl_mass0.5_minus_mass1.0_M29_aug_full` mean -0.0406, ci [-0.0673, -0.0122]

#### caltech_rollout_identity
- `analysis_caltech_rollout_identity_1105_045014_2410` (11-05 04:50:14, caltech crop+flip val K=29, done) [중립]: 잔차 항등을 뺀 순수 attention 곱(블록 6–11)이 lateroll보다 덜 보존하는지, 그리고 고노름 sink를 빼면 깊이 평균 CLS attention이 나아지는지 물었다. 결과가 갈렸다: 순수 곱은 덜 보존했고, sink 제외의 효과는 불확실했다(PROPOSALS.md L1819).
  - P1 `P1_kl_rawprod_minus_lateroll_aug_full_K29` mean 0.1549, ci [0.1165, 0.1944]; P2 `P2_kl_avgall_minus_avgnosink_aug_full_K29` mean 0.0139, ci [-0.0268, 0.0582]

### 4.2 caltech_sink_aug_gap ~ cub_lt_target_purity (53개)
판정 기준: summary.json에는 사전 등록 예측의 맞음/틀림이 직접 적혀 있지 않은 경우가 많다(summary의 `verdict` 값 "positive/negative/uncertain"은 대부분 CI의 **부호**이지 가설 채택 여부가 아니다). 그래서 [긍정]/[부정]은 PROPOSALS.md의 해당 H-번호 "결과" 줄에 적힌 "예측: … 맞음/틀림"을 근거로 했고, 줄 번호를 함께 적었다. 주 예측(P1·P2)이 서로 갈리면 [중립](혼재), 예측 자체가 "차이 불확실(CI ∋ 0)"이었고 그대로 맞은 경우도 방법 우열 판정이 없으므로 [중립]으로 두었다.

#### caltech_sink_aug_gap
- `analysis_caltech_sink_aug_gap_1105_042900_b9e3` (11-05 04:29:00, Caltech-256, done) [긍정]: crop+flip 학습 시야에서도 MaskedKD K=29가 student 고노름 sink 토큰에 예산을 쓰고, sink를 빼면 lateroll − MaskedKD 가린 teacher KL 간격이 닫히는가 (H-A189).
  - `P1_sink_share_maskedkd_minus_lateroll_aug_full_K29` mean 0.3585, ci [0.352, 0.3654]; `P2_closure_kl_aug_full_K29` mean 0.5473, ci [0.5007, 0.5962].
  - PROPOSALS.md L1799: "P1 하한 > 0 맞음, P2 하한 > 0.5 맞음(겨우)".

#### caltech_sink_gap
- `analysis_caltech_sink_gap_1105_035910_bf90` (11-05 03:59:10, Caltech-256, done) [긍정]: clean val에서 MaskedKD K=29가 sink 토큰을 고르고, sink 제외가 lateroll − MaskedKD KL 간격을 닫는가 (H-A186).
  - `P1_sink_share_maskedkd_minus_lateroll_full_K29` mean 0.3686, ci [0.3599, 0.3769]; `P2_closure_kl_full_K29` mean 0.6516, ci [0.5942, 0.7106].
  - record: full student `last_attn_mass_on_sinks` 0.4227, `sink_count_mean` 20.83. PROPOSALS.md L1770: "P1 하한 > 0 맞음; P2 하한 ≥ 0.5 맞음(CUB 0.79보다 작다)".

#### caltech_sink_residual_depth
- `analysis_caltech_sink_residual_depth_1105_043830_4d02` (11-05 04:38:30, Caltech-256, done) [긍정]: sink를 뺀 뒤 블록 6–11 CLS attention 평균(곱 없음)이 남은 nosink − lateroll 간격을 닫는가, rollout 곱이 필요한가 (H-A190).
  - `P1_kl_avgnosink_minus_nosink_aug_full_K29` mean −0.2445, ci [−0.2901, −0.198]; `P2_residual_closure_avgnosink_aug_full_K29` mean 0.5329, ci [0.4521, 0.6144].
  - PROPOSALS.md L1809: "P1 상한 < 0 맞음, P2 CI ∋ 0.5 맞음".

#### caltech_snapshot_fidelity
- `analysis_caltech_snapshot_fidelity_1105_034847_3135` (11-05 03:48:47, Caltech-256, done) [중립]: K=29 lateroll − MaskedKD 가린 teacher KL 간격이 초기 스냅샷(e5, e10)에 이미 있는가, 학습 중 커지는가 (H-A185). 혼재: P1 맞음, P2 틀림.
  - `P1_lateroll_minus_maskedkd_kl_full_e5_K29` mean −1.4375, ci [−1.5317, −1.3489]; `P2_gap_final_minus_gap_e5_full_K29` mean 0.2943, ci [0.2, 0.3833].
  - PROPOSALS.md L1761: "P1 상한 < 0 맞음; P2 상한 < 0 틀림(full student에서는 줄어든다…)".

#### cub_adaptive_budget
- `analysis_cub_adaptive_budget_1031_170029_c9ac` (10-31 17:00:29, CUB, done) [부정]: 평균 K=29에서 이미지마다 K∈{12,49}를 student 신호로 나누면 균일 K=29보다 가린 teacher TCKD가 낮아지는가 (H-C7). oracle만 이득, student 신호는 모두 실패.
  - `uniform.tckd29` 0.3642; `two_level_vs_uniform29.oracle.tckd.minus_uniform29` [−0.1201, −0.1796, −0.0601]; `two_level_vs_uniform29.ent.tckd.minus_uniform29` [0.6459, 0.5281, 0.7579]; `random` [0.6106, 0.4913, 0.7252].
  - PROPOSALS.md L317: "P1은 맞고 P2는 틀렸다 … 샘플별 예산은 student 신호로는 쓸 수 있는 레버가 아니다".

#### cub_budget_gonogo
- `analysis_cub_budget_gonogo_1101_104255_4a16` (11-01 10:42:55, CUB, done) [부정]: 이미지별 teacher 토큰 예산 0단계 생사 판정(필요량 퍼짐 H1, 신호 H2, oracle 여유 H3, 뒤집힌 U H4) (H-C22).
  - `verdict.H1` false (`H1_students_pass` 0), `verdict.H3` true (`H3_students_pass` 5), `verdict.H2_any_signal` true, `verdict.branch` "uncertain"; `H4.inverted_u` false.
  - PROPOSALS.md L478: "H1 거짓(0/5), H3 참(5/5) → 사전 등록 규칙에 따라 방향 종료".

#### cub_concept_cover
- `analysis_cub_concept_cover_1101_085134_5a45` (11-01 08:51:34, CUB, done) [부정]: student 블록 8 NMF 개념을 CLS 가중 체감 덮기로 고르면(CC) lateroll top-K보다 가린 teacher TCKD가 낮은가 (H-C20).
  - `cover.lateroll29_s0_k29.d_tckd_CC_minus_L` [3.3724, 3.1904, 3.557] (s4 [3.3594, 3.1512, 3.5511], s5 [3.3448, 3.1409, 3.5324]); `d_tckd_U_minus_L`(random) s0 [1.6976, 1.5308, 1.8675].
  - PROPOSALS.md L438: "P1 틀림, P2 맞음, P3 맞음 → 기각".

#### cub_feature_class_margin
- `analysis_cub_feature_class_margin_1104_185131_3307` (11-04 18:51:31, CUB, done) [긍정]: 가림(MaskedKD@29 vs Full@196)이 student 특징의 클래스 여백을 줄이는가 (H-A111).
  - `subsets.mask_loss.margin_x100_boot` [2.928, 2.362, 3.493]; `subsets.mask_vs_ce.margin_x100_boot` [−1.447, −2.004, −0.881].
  - `verdict.P1_full_minus_maskedkd_margin` "positive", `P2_maskedkd_minus_ce_margin` "negative"; PROPOSALS.md L1336: "예측 P1(중간~높음)·P2(낮음) 맞음".

#### cub_feature_confuser_teacher
- `analysis_cub_feature_confuser_teacher_1104_190158_17f1` (11-04 19:01:58, CUB, done) [중립]: KD student 특징의 가장 가까운 다른 클래스가 full teacher 2위 클래스인 비율이 Full@196에서 MaskedKD@29·CE보다 높은가 (H-A113). 혼재: P1 맞음, P2 틀림.
  - `subsets.mask_loss.feat_overlap_x100_boot` [2.667, 0.611, 4.667]; `subsets.kd_gain.feat_overlap_x100_boot` [1.056, −0.5, 2.612].
  - `verdict.P1_full_minus_maskedkd_overlap` "positive", `P2_full_minus_ce_overlap` "uncertain"; PROPOSALS.md L1345: "예측: P1 맞음, P2(하한 > 0) 틀림".

#### cub_filter_dkd
- `analysis_cub_filter_dkd_1104_233853_052e` (11-04 23:38:53, CUB, done) [긍정]: teacher 영역 필터(trustfilt)가 lateroll보다 더 만든 가린 teacher KL이 정답 확률 손실(TCKD)인가, 비정답 모양(NCKD)인가 (H-A160).
  - `P1_trustfilt_minus_lateroll_tckd_seed_t` [0.4112, 0.3527, 0.4698]; `P2_trustfilt_minus_lateroll_wnckd_seed_t` [0.1151, 0.0823, 0.1479]; `record.tckd_share_of_kl_gap` 0.7813.
  - PROPOSALS.md L1554: "예측은 P1 맞음, P2 맞음, 몫 ≥ 0.5 맞음, Spearman 음수 맞음".

#### cub_filter_image_link
- `analysis_cub_filter_image_link_1104_235031_948b` (11-04 23:50:31, CUB, done) [중립]: 필터가 가린 teacher를 틀리게 만든 이미지에서 trustfilt student도 더 자주 틀리는가 (H-A161). 예측("연결 불확실")이 맞음, 방법 판정 없음.
  - `P1_contrast_dS_Gplus_minus_Gzero_pp_boot` [1.4424, −2.0418, 5.0986]; `record.pearson_dT_dS_boot` [0.0586, −0.0283, 0.146]; `verdict.P1` "uncertain".
  - PROPOSALS.md L1561: "예측은 P1 두 데이터 맞음, Pearson 양수 < 0.15 맞음".

#### cub_filter_temp
- `analysis_cub_filter_temp_1104_232744_95d3` (11-04 23:27:44, CUB, done) [긍정]: trustfilt의 추가 KL이 온도 하나로 없어지는 이동인가, 보정 뒤에도 남는 모양 손실인가 (H-A159). 주 예측 맞음, 부수 예측(τ* < 1) 하나만 틀림.
  - `P1_trustfilt_minus_lateroll_kl_cal_seed_t` [0.5189, 0.4395, 0.5983]; `record.share_of_raw_gap_left_after_cal` 0.9859.
  - PROPOSALS.md L1546: "예측은 P1 맞음, 남는 몫 맞음, 더 평평함 맞음, τ* < 1 틀림 …, CUB 순서 어김이 남음 맞음".

#### cub_isokl_budget
- `analysis_cub_isokl_budget_1105_061104_7aeb` (11-05 06:11:04, CUB, done) [긍정]: crop+flip 시야에서 MaskedKD 규칙이 lateroll@29와 같은 가린 teacher KL에 닿으려면 토큰이 몇 개 필요한가 (H-A196).
  - `P1_kl_maskedkd49_minus_lateroll29_aug_full` mean −0.1723, ci [−0.2371, −0.1061]; `P2_kl_maskedkd69_minus_lateroll29_aug_full` mean −0.5413, ci [−0.6043, −0.4791].
  - PROPOSALS.md L1868: iso-KL 예산 maskedkd @29 44.53 [42.68, 46.29] (1.54배); "예측: P1·P2 상한 < 0 맞음, 비율 ±0.2 안은 겨우 맞음".

#### cub_isokl_student_kdsource
- `analysis_cub_isokl_student_kdsource_1105_074004_0866` (11-05 07:40:04, CUB, done) [긍정]: student 블록 6–11 rollout이 teacher 자신의 같은 블록 rollout보다 KL을 잘 지키는 것이 student가 KD로 학습됐기 때문인가 (H-A204).
  - `P1_kl_lateroll29_ce_minus_full_aug` mean 0.0042, ci [−0.0315, 0.041]; `P2_kl_lateroll29_ce_minus_tlate29_aug` mean −0.0955, ci [−0.1476, −0.045].
  - PROPOSALS.md L1944: "예측: P1·P2 둘 다 맞음".

#### cub_isokl_teacher_blockrange
- `analysis_cub_isokl_teacher_blockrange_1105_073039_d27c` (11-05 07:30:39, CUB, done) [중립]: teacher 전 블록 rollout의 열세(H-A202)가 블록 범위 때문인가, 점수 출처 때문인가 (H-A203). 혼재: P2 맞음, P1 틀림.
  - `P1_kl_tlate29_minus_lateroll29_aug_full` mean 0.0985, ci [0.053, 0.1496]; `P2_kl_tlate29_minus_tview29_aug` mean −0.8623, ci [−0.9717, −0.7492].
  - PROPOSALS.md L1935: "예측: P2 맞음, P1 CI ∋ 0 틀림".

#### cub_isokl_teacher_headroom
- `analysis_cub_isokl_teacher_headroom_1105_072030_8f71` (11-05 07:20:30, CUB, done) [중립]: teacher 쪽 rollout 점수(시야 위 oracle tview, 캐시 지도 tcache)가 lateroll@29 KL에 닿으려면 토큰이 몇 개 필요한가 (H-A202). 혼재: P1 맞음(예산 범위는 틀림), P2 틀림; 등록 전제("tview = 상한")가 틀렸다고 기록.
  - `P1_kl_tview20_minus_lateroll29_aug_full` mean 1.8369, ci [1.698, 1.9695]; `P2_kl_tcache29_minus_lateroll29_aug_full` mean 0.7921, ci [0.6821, 0.9069].
  - PROPOSALS.md L1925: "예측: P1 하한 > 0 맞음(예산 22~28개는 틀림), P2 CI ∋ 0 틀림".

#### cub_kd_gain_feature_ncm
- `analysis_cub_kd_gain_feature_ncm_1104_181011_af48` (11-04 18:10:11, CUB, done) [긍정]: KD 이득(Full − CE)과 가림 손실(Full − MaskedKD@29)이 특징 NCM probe에도 보이는가 (H-A105). 단, seed t CI는 0을 포함.
  - `subsets.kd_gain.ncm_pct_boot` [1.778, 0.389, 3.222]; `subsets.mask_loss.ncm_pct_boot` [2.833, 1.167, 4.557]; `per_seed_t.mask_loss.ncm` [2.8333, −3.35, 9.0167, 3].
  - `verdict.P1_kd_gain_in_features` true, `P2_mask_loss_in_features` true; PROPOSALS.md L1308: "예측 맞음".

#### cub_lateroll_ce_feature_ncm
- `analysis_cub_lateroll_ce_feature_ncm_1104_182901_6742` (11-04 18:29:01, CUB, done) [중립]: 같은 비용 lateroll@29가 CE 위의 특징 NCM 이득을 지키는가, Full과의 남은 차이는 (H-A107). 혼재: P1 틀림, P2(0 포함 예상) 맞음.
  - `subsets.late_gain.ncm_pct_boot` [1.556, −0.056, 3.278]; `subsets.resid_loss.ncm_pct_boot` [0.222, −1.389, 1.835].
  - `verdict.P1_late_gain_in_features` false, `P2_resid_loss_in_features` false; PROPOSALS.md L1319: "예측: P1(낮음~중간) 틀림(하한 −0.06), P2 0 포함 예상 맞음".

#### cub_lateroll_confuser_teacher
- `analysis_cub_lateroll_confuser_teacher_1104_191217_b588` (11-04 19:12:17, CUB, done) [중립]: lateroll@29 student 특징이 teacher 2위 클래스 구조를 지키는가 (Full − lateroll, lateroll − MaskedKD) (H-A115). 예측("둘 다 CI ∋ 0") 맞음, 차이 불확실.
  - `subsets.resid_loss.feat_overlap_x100_boot` [1.611, −0.167, 3.5]; `subsets.late_gain.feat_overlap_x100_boot` [1.056, −0.667, 2.833].
  - `verdict.P1_full_minus_lateroll_overlap` "uncertain", `P2_lateroll_minus_maskedkd_overlap` "uncertain"; PROPOSALS.md L1354: "예측: P1 ∋ 0 맞음, P2 ∋ 0 맞음".

#### cub_lateroll_cost_fidelity
- `analysis_cub_lateroll_cost_fidelity_1104_172528_2a3c` (11-04 17:25:28, CUB, done) [부정]: lateroll의 MaskedKD 대비 이미지별 정확도 이득이 MaskedKD 가린 teacher가 full teacher에서 가장 먼 이미지에 몰리는가 (H-A100).
  - `q5_minus_q1_gain_pct_boot` [2.778, −1.858, 7.723]; `spearman_klreduction_gain_boot` [0.0376, −0.0779, 0.0904]; `gain_mean_pct` 1.056.
  - `verdict.P1_gain_in_low_fidelity` false; PROPOSALS.md L1282: "예측(낮음) 틀림".

#### cub_lateroll_decomp
- `analysis_cub_lateroll_decomp_1101_070348_b793` (11-01 07:03:48, CUB, done) [중립]: lateroll 토큰이 MaskedKD·rollout과 얼마나 겹치고, 겹치지 않는 토큰이 충실도를 만드는가, 더 가운데로 쏠리는가 (H-C18). 혼재: P1·P2·P4 맞음, P3 틀림.
  - `verdict`: `P1_overlap_LM_le_0.6_k29_all` true, `P2_swapM_rand_tckd_ci_lo_gt_0_k29_all` true, `P3_swapR_rand_and_R_tckd_ci_lo_gt_0_k29_all` false, `P4_centre_dist_L_ge_R_k29_all` true.
  - PROPOSALS.md L423: |L∩M|/K 0.413·0.424·0.481, swapM_rand − L TCKD +0.521 [0.418, 0.624](s0), swapR_rand − L +0.030 [−0.019, 0.081](s0).

#### cub_lateroll_feature_ncm
- `analysis_cub_lateroll_feature_ncm_1104_175316_2b69` (11-04 17:53:16, CUB, done) [부정]: 균형 CUB에서 lateroll의 MaskedKD 대비 logit 이득이 특징 NCM 이득보다 큰가(cub_lt tail처럼) (H-A103).
  - `subsets.logit_minus_ncm_gain_pct_boot` [−1.444, −3.222, 0.222]; `ncm_gain_pct_boot` [2.611, 1.222, 4.0]; `logit_gain_pct_boot` [1.167, −0.222, 2.444].
  - `verdict.P1_logit_gain_exceeds_ncm_gain` false; PROPOSALS.md L1298: "P1 거짓(CI ∋ 0) … 예측(낮음) 틀림".

#### cub_lateroll_refs
- `analysis_cub_lateroll_refs_1031_101304_5f82` (10-31 10:13:04, CUB, done) [중립]: roll6(블록 6–11 rollout)이 같은 K의 maskedkd·rollout·grid·center·random·tome보다 가린 teacher TCKD/KL을 낮게 지키는가 (H-C2c v1). CI·verdict 무효로 철회.
  - summary의 `verdict`는 `<dict>`로만 남음; PROPOSALS.md L264: "v1 … 의 CI와 verdict는 무효다. bootstrap index를 sin hash로 뽑았는데 고르게 퍼지지 않았다 … 평균값(means.json)은 … 유효하다".
- `analysis_cub_lateroll_refs_1031_101436_7dce` (10-31 10:14:36, CUB, done) [중립]: 같은 질문의 v2(bootstrap 버그 정정). 혼재: P1 18칸 중 1칸 틀림, P2 맞음.
  - `verdict.full196_s1`: K=49 모든 기준 true, K=25 `roll0` false(나머지 true), K=12 모든 기준 true.
  - PROPOSALS.md L265: full196_s1 K=25 rollout 대비 −0.066 [−0.143, +0.003], K=12 rollout 대비 −0.379 [−0.504, −0.254]; "P1은 엄밀히는 틀렸다 … P2(K=49 tome 대비)는 맞았다".

#### cub_lt_aug_kl
- `analysis_cub_lt_aug_kl_1105_015210_1495` (11-05 01:52:10, cub_lt, done) [중립]: 학습형 crop+flip 시야에서 trustfilt의 가린 teacher가 maskedkd보다 full teacher에 가깝고, 시야 KL이 run 정확도 순위를 따르는가 (H-A173). 혼재: P1 틀림, P2 맞음.
  - `P1_trustfilt_minus_maskedkd_aug_mean_kl` [−0.1874, −0.3754, 0.0007, seed별 −0.259, −0.1949, −0.1082] (원본 summary.json에서 확인); `P2_spearman_aug_mean_kl_acc_runs` [−0.7214, 0.0005, 0.9995].
  - `verdict.P1` "uncertain", `P2` "negative"(부호); PROPOSALS.md L1654: "P1 음수는 판정으로 틀림(평균 음수, CI 상한 +0.001). P2 음수·|ρ| > 0.558 맞음".

#### cub_lt_aug_targets
- `analysis_cub_lt_aug_targets_1104_135628_0c83` (11-04 13:56:28, cub_lt, done) [긍정]: clean val에서 보인 teacher 영역 규칙의 tail 정답 확률 결손이 crop+flip 시야에서 줄어드는가, 시야 목표가 run tail 정확도 순위를 더 잘 정하는가 (H-A77).
  - `paired_t95["teacher_topk-maskedkd:q_y_tail_aug_minus_clean"]` [0.0798, 0.0561, 0.1035, 3]; `rho.q_y_tail_aug_vs_val_tail` [0.6883, 0.4169, 0.8857, 21] vs `q_y_tail_clean_vs_val_tail` [0.4351, 0.0143, 0.7792, 21].
  - PROPOSALS.md L1178: "예측: P1(확신 중간)·P2(확신 낮음) 맞음" (단 rho 차이 [−0.013, 0.5935]는 불확실).

#### cub_lt_aug_targets_all
- `analysis_cub_lt_aug_targets_all_1104_140518_2466` (11-04 14:05:18, cub_lt, done) [긍정]: 전체 클래스 시야 목표가 run 전체 정확도 순위를 clean보다 잘 정하고, teacher 영역 결손이 head에서도 줄어드는가 (H-A78).
  - `rho.q_y_all_aug_vs_val_acc` [0.6987, 0.4467, 0.8896, 21] vs clean [0.5649, 0.2597, 0.839, 21]; `paired_t95["teacher_topk-maskedkd:q_y_head_aug_minus_clean"]` [0.0489, 0.0104, 0.0875, 3].
  - PROPOSALS.md L1182: "예측: P1(확신 낮음)·P2(확신 중간) 맞음".

#### cub_lt_decomp_targets
- `analysis_cub_lt_decomp_targets_1104_125901_660e` (11-04 12:59:01, cub_lt, done) [긍정]: 표본 밖 12 run에서도 가린 teacher tail 목표 정확도가 run tail 정확도 순위를 따르고(H-A62), pure < v0를 설명하는가 (H-A71).
  - `verdict.P1_run_level_spearman_new12` 0.814 (`P1_holds_ge_0.5` true); `verdict.P2_pure_minus_v0_tail_tacc` [−0.26, −0.3089, −0.2122, 300] (`P2_holds_ci_high_lt0` true).
  - PROPOSALS.md L1153: "예측: P1(확신 낮음) 맞음, P2(확신 높음) 맞음" (연결의 상당 부분은 남긴 토큰 수에서 온다는 단서).

#### cub_lt_e25_tail_image_link
- `analysis_cub_lt_e25_tail_image_link_1105_004401_099d` (11-05 00:44:01, cub_lt, done) [중립]: maskedkd 가린 teacher 오답과 student 오답의 tail 이미지 연결(H-A163)이 final에서 e25보다 큰가 (H-A166). 예측(CI ∋ 0) 맞음, 부수 예측 하나 틀림.
  - `P1_tail_C_maskedkd_final_minus_e25_pp_boot` [7.6546, −0.5061, 15.8166]; `verdict.P1` "uncertain", `gap_change_tail` "positive".
  - PROPOSALS.md L1600: "예측: P1 CI ∋ 0·평균 > 0 맞음; 'e25 C_maskedkd − C_frozen 평균 > 0' 틀림(−4.36)".

#### cub_lt_e50_tail_image_link
- `analysis_cub_lt_e50_tail_image_link_1105_005314_789c` (11-05 00:53:14, cub_lt, error) [중립]: 같은 질문의 e50판 첫 제출. 오류: `AttributeError: 'NoneType' object has no attribute 'cpu'` (3.8초 만에 종료, summary 없음). 같은 source_sha(789c…) 재제출이 아래 작업으로 done.
- `analysis_cub_lt_e50_tail_image_link_1105_005507_789c` (11-05 00:55:07, cub_lt, done) [중립]: 연결이 final에서 e50보다 큰가 (H-A167). 예측(CI ∋ 0) 맞음, 판정 없음.
  - `P1_tail_C_maskedkd_final_minus_e50_pp_boot` [7.6783, −1.1407, 16.79]; `verdict.P1` "uncertain", `gap_change_tail` "positive".
  - PROPOSALS.md L1607: "예측: P1 CI ∋ 0·평균 > 0 맞음; e50 간격(−3.39)이 e25(−4.36)와 final(+7.44) 사이 맞음".

#### cub_lt_feature_ncm
- `analysis_cub_lt_feature_ncm_1104_131813_75ad` (11-04 13:18:13, cub_lt, done) [부정]: 방법 사이 tail 정확도 차이가 head 없는 특징 NCM 분류기에서도 남는가 (H-A73).
  - `spread_sd_over_methods.ncm_tail` 3.036 vs `orig_tail` 6.415; `paired_t95["trustmask_v1-maskedkd:ncm_tail"]` [−1.56, −8.98, 5.86, 3] (orig_tail [6.33, 1.73, 10.94, 3]).
  - PROPOSALS.md L1161: "P1 거짓 … P2 거짓 … 예측: P1(확신 중간) 틀림, P2(확신 낮음) 틀림" (차이는 머리의 클래스별 방향에 있다는 해석).

#### cub_lt_feedback_snapshots
- `analysis_cub_lt_feedback_snapshots_1104_144312_9be8` (11-04 14:43:12, cub_lt, done) [부정]: maskedkd@29 student의 top-29가 frozen·full·ce student보다 teacher rollout 질량을 덜 덮고, 그 간격이 학습 중 커지는가 (H-A82).
  - `paired_t95["maskedkd-frozen:cov_final"]` [0.0014, −0.0022, 0.0049, 3]; `["maskedkd-frozen:cov_final_minus_e25"]` [−0.0023, −0.0087, 0.004, 3].
  - `verdict.P1_…_ci_high_lt0` false, `P2_…_ci_high_lt0` false (원본 summary.json); PROPOSALS.md L1200: "예측: P1·P2(둘 다 확신 낮음) 틀림".

#### cub_lt_filter_dkd
- `analysis_cub_lt_filter_dkd_1105_020133_58c9` (11-05 02:01:33, cub_lt, done) [중립]: trustfilt와 maskedkd의 같은 KL이 서로 다른 성분(TCKD vs NCKD)으로 이루어졌는가 (H-A174). 예측(둘 다 ∋ 0) 맞음 → trustfilt 우위를 설명하지 못함.
  - `P1_trustfilt_minus_maskedkd_tckd_seed_t` [−0.0019, −0.1459, 0.1421, …]; `P2_trustfilt_minus_maskedkd_wnckd_seed_t` [−0.0029, −0.0135, 0.0078, …] (원본 summary.json에서 확인).
  - `verdict.P1/P2` "uncertain"; PROPOSALS.md L1663: "예측: P1 ∋ 0 맞음, P2 ∋ 0 맞음, wNCKD ρ가 TCKD ρ보다 더 음수 맞음(차이 0.015로 작다)".

#### cub_lt_filter_snapshot_kl
- `analysis_cub_lt_filter_snapshot_kl_1105_021056_b5e3` (11-05 02:10:56, cub_lt, done) [중립]: final에서는 같았던 trustfilt·maskedkd 가린 teacher KL이 e25·e50 스냅샷에서는 trustfilt 쪽이 더 가까웠는가 (H-A175). 혼재: P1 틀림, P2 맞음.
  - `P1_e25_trustfilt_minus_maskedkd_kl_seed_t` [0.0604, −0.0659, 0.1868, …]; `P2_e50_trustfilt_minus_maskedkd_kl_seed_t` [0.1073, −0.004, 0.2186, …] (원본 summary.json에서 확인).
  - `verdict.P1/P2` "uncertain"; PROPOSALS.md L1672: "예측: P1 음수 틀림(평균 양수, CI ∋ 0), P2 ∋ 0 맞음, lateroll 가장 낮음 맞음".

#### cub_lt_filter_snapshots
- `analysis_cub_lt_filter_snapshots_1104_160528_ffe5` (11-04 16:05:28, cub_lt, done) [중립]: Waterbirds 그룹 2(H-A90)처럼 cub_lt tail에서도 v0 student − lateroll student의 q_L 간격이 있는가 (H-A91). 혼재: P1 틀림(반대 방향), P2 맞음.
  - `verdict.P1_tail_qL_gap_final_ci_high_lt0` true, `P1_tail_qL_gap_final_ci_low_gt0` false, `P2_tail_qL_gap_final_mean_lt_wb_group2` true.
  - PROPOSALS.md L1236: tail q_L gap(final) −0.011 [−0.020, −0.003]; "예측: P1(낮음~중간) 틀림(반대 방향, 작음), P2(중간) 맞음".

#### cub_lt_filter_tail_image_link
- `analysis_cub_lt_filter_tail_image_link_1105_002427_58e7` (11-05 00:24:27, cub_lt, done) [중립]: tail에서 필터가 가린 teacher를 틀리게 만든 이미지에서 trustfilt student도 더 틀리는가 (H-A164). 혼재: 주 예측 P1(하한 > 0) 틀림, 부수 예측 맞음.
  - `P1_tail_contrast_dS_Gplus_minus_Gzero_pp_boot` [0.0402, −5.6314, 5.4906]; `record.tail_mean_dT_pp` 14.3333, `tail_mean_dS_pp` 2.4444.
  - `verdict.P1` "uncertain"; PROPOSALS.md L1584: "예측: P1 CI 하한 > 0 틀림(불확실), tail 평균 dT > 0·dS > 0 맞음, head C CI ∋ 0 맞음".

#### cub_lt_frozen_tail_image_link
- `analysis_cub_lt_frozen_tail_image_link_1105_003415_1fa2` (11-05 00:34:15, cub_lt, done) [중립]: 자기 attention이 마스크를 고른 적 없는 maskedkd_frozen student에서도 같은 이미지 연결(H-A163)이 보이는가 (H-A165). 예측(CI ∋ 0) 맞음.
  - `P1_tail_C_frozen_pp_boot` [3.9469, −2.4588, 10.3077]; `record.tail_seedwise_C_maskedkd_minus_frozen_t` [7.2088, 1.8888, 12.5288].
  - `verdict.P1` "uncertain", `maskedkd_minus_frozen_tail` "positive"; PROPOSALS.md L1592: "예측: P1 CI ∋ 0·평균 > 0 맞음, C_maskedkd − C_frozen 평균 > 0 맞음, tail dT_frozen > 0 맞음".

#### cub_lt_head_norm
- `analysis_cub_lt_head_norm_1104_132734_2add` (11-04 13:27:34, cub_lt, done) [중립]: head 클래스 행을 단위 노름으로 바꾸면(τ-정규화) 방법 사이 tail 차이가 사라지는가(=무게 노름 차이인가) (H-A74). 혼재: P1 틀림, P2 맞음.
  - `spread_sd_over_methods.taun_tail` 6.077 vs `orig_tail` 6.427; `rho.norm_ratio_vs_orig_tail` [0.5671, 0.1857, 0.806, 30]; `rho.align_tail_vs_orig_tail` [0.8963, 0.7415, 0.9715, 30].
  - PROPOSALS.md L1165: "예측: P1(확신 낮음) 틀림, P2(확신 낮음-중간) 맞음".

#### cub_lt_head_offset
- `analysis_cub_lt_head_offset_1104_130910_e961` (11-04 13:09:10, cub_lt, done) [부정]: tail logit에 스칼라 오프셋 하나(2-fold CV)를 더하면 Waterbirds처럼 방법 사이 tail 차이가 사라지는가 (H-A72).
  - `spread_sd_over_methods.adj_tail` 4.065 vs `orig_tail` 6.415; `paired_t95["trustmask_v1-maskedkd:adj_tail"]` [5.33, −2.56, 13.23, 3]; `rho.adj_tail_vs_orig_tail` [0.9097, 0.7753, 0.9662, 30].
  - PROPOSALS.md L1157: "P1 거짓 … P2 거짓 … 예측: P1(확신 낮음) 틀림, P2(확신 낮음-중간) 틀림".

#### cub_lt_head_pull
- `analysis_cub_lt_head_pull_1104_071941_5e0e` (11-04 07:19:41, cub_lt, done) [긍정]: MaskedKD 규칙이 tail 이미지에서 가린 teacher soft label을 v1보다 head 클래스 쪽으로 끄는가 (H-A63). 단, head 이미지에서도 같은 차이라 방향성은 약하다고 기록.
  - `verdict.P1_maskedkd_minus_v1_tail_hpull` [0.0387, 0.0222, 0.0559, 300] (`P1_holds_ci_low_gt0` true); `verdict.P2_run_level_spearman_hpull_tailacc` −0.5617 (`P2_holds_le_-0.5` true).
  - PROPOSALS.md L1102: "P1 참 … P2 참 … 단 head 이미지에서 같은 차이 −0.078 [−0.095, −0.061]: … 평탄화가 대부분".

#### cub_lt_isokl_tail_budget
- `analysis_cub_lt_isokl_tail_budget_1105_064202_14f2` (11-05 06:42:02, cub_lt, done) [부정]: crop+flip 시야에서 MaskedKD 규칙이 lateroll@29 KL에 닿으려면 tail 이미지에서 head보다 토큰이 더 필요한가 (H-A199).
  - `P1_iso_budget_tail_minus_head_aug_full` point −1.56, ci [−4.9601, 2.3542] (B_a 43.57, B_b 45.13).
  - PROPOSALS.md L1897: "예측 P1 하한 > 0은 틀렸다".

#### cub_lt_kl_shape
- `analysis_cub_lt_kl_shape_1105_014250_de8e` (11-05 01:42:50, cub_lt, done) [중립]: trustfilt의 평균 KL(maskedkd와 같음)이 무거운 꼬리 이미지 때문이고 중앙값은 낮은가, 중앙값 KL이 run 정확도 순위를 따르는가 (H-A172). 혼재: P1 틀림, P2 맞음.
  - `P1_trustfilt_minus_maskedkd_median_kl` [−0.1227, −0.4097, 0.1643, seed별 −0.2532, −0.0814, −0.0335] (원본 summary.json에서 확인); `P2_spearman_median_kl_acc_runs` [−0.6904, 0.0014, 0.9988].
  - `verdict.P1` "uncertain", `P2` "negative"(부호); PROPOSALS.md L1646: "예측: P1 음수 틀림(평균은 음수, CI ∋ 0), P2 음수·|ρ| > 0.558 맞음, q90 양수 맞음".

#### cub_lt_lateroll_cost_fidelity
- `analysis_cub_lt_lateroll_cost_fidelity_1104_173507_2b0e` (11-04 17:35:07, cub_lt, done) [부정]: lateroll의 tail 정확도 이득이 MaskedKD 가린 teacher가 가장 먼 tail 이미지에 몰리는가 (H-A101).
  - `subsets.tail.q5_minus_q1_gain_pct_boot` [5.0, −3.118, 12.763]; `subsets.tail.gain_mean_pct` 5.778; `tail_minus_head_gain_pct_boot` [5.667, 2.333, 8.889].
  - PROPOSALS.md L1287: "예측(낮음) 틀림".

#### cub_lt_lateroll_tail_feature
- `analysis_cub_lt_lateroll_tail_feature_1104_174430_706d` (11-04 17:44:30, cub_lt, done) [부정]: lateroll의 tail 정확도 이득이 특징 NCM probe에도 있는가, 선형 head에만 있는가 (H-A102).
  - `subsets.tail.ncm_gain_pct_boot` [−0.0, −2.333, 2.556]; `subsets.tail.logit_gain_pct_boot` [5.778, 3.222, 8.444]; `logit_minus_ncm_gain_pct_boot` [5.778, 2.0, 9.333].
  - `verdict.P1_tail_gain_in_features` false; PROPOSALS.md L1293: "예측(낮음~중간) 틀림".

#### cub_lt_mkd_tail_image_link
- `analysis_cub_lt_mkd_tail_image_link_1105_001406_46a5` (11-05 00:14:06, cub_lt, done) [중립]: tail에서 maskedkd 마스크가 가린 teacher를 틀리게 만든 이미지에서 maskedkd student도 더 자주 틀리는가 (H-A163). 혼재: 예측했던 P1 "CI ∋ 0"이 틀리고 양의 연결이 나옴.
  - `P1_tail_contrast_dS_Gplus_minus_Gzero_pp_boot` [11.3843, 5.425, 18.0399]; `record.pearson_dT_dS_tail_boot` [0.1908, 0.0907, 0.2951]; `record.head_contrast_pp_boot` [0.5294, −3.6682, 4.497].
  - `verdict.P1` "positive"; PROPOSALS.md L1576: "예측: P1 CI ∋ 0 틀림(양수), tail 평균 dT > 0·dS > 0 맞음, tail Pearson < 0.15 틀림(+0.19)".

#### cub_lt_offtarget_fidelity
- `analysis_cub_lt_offtarget_fidelity_1104_134712_6b8a` (11-04 13:47:12, cub_lt, done) [부정]: teacher 영역 규칙이 tail 이미지에서 full teacher의 정답 밖 soft label 구조를 더 잘 지키고, 그것이 순도(H-A75)보다 run tail 정확도 순위를 잘 정하는가 (H-A76).
  - `paired_t95["teacher_topk-maskedkd:off_kl_tail"]` [0.452, 0.2794, 0.6247, 3] (반대 방향); `rho.neg_off_kl_tail_vs_val_tail` [0.4571, 0.0597, 0.7922, 21].
  - PROPOSALS.md L1174: "P1 거짓 … P2 거짓 … 예측: P1·P2(둘 다 확신 낮음) 틀림".

#### cub_lt_runlevel_fidelity
- `analysis_cub_lt_runlevel_fidelity_1105_013350_a195` (11-05 01:33:50, cub_lt, done) [긍정]: 6개 토큰 규칙 18 run에서 각 run 자기 규칙의 가린 teacher 충실도(KL)가 run 정확도·tail 정확도 순위를 따르는가 (H-A171). 주 예측 맞음, 부수 예측 하나 틀림.
  - `P1_spearman_kl_acc_runs` [−0.5583, 0.0092, 0.9909]; `P2_spearman_kl_tail_runs` [−0.6182, 0.0044, 0.9958]; `record.spearman_kl_acc_runs_no_maskedkd` [−0.5286, 0.0236, 0.9772].
  - `verdict.P1/P2` "negative"(부호); PROPOSALS.md L1638: "예측: P1·P2 음수는 맞음. maskedkd를 뺀 판 불확실은 틀림".

#### cub_lt_signal_student_nt_link_ttopk
- `analysis_cub_lt_signal_student_nt_link_ttopk_1104_215908_9f20` (11-04 21:59:08, cub_lt, done) [중립]: MaskedKD student가 teacher_topk student보다 비정답 모양을 더 잃는 이미지가 가린 teacher가 모양을 더 잃는 이미지와 같은가 (H-A145). 혼재: P1 참, P2는 등록 예측(하한 > 0)과 반대(상한 < 0).
  - `P1_spearman_dS_dG_maskedkd_minus_teacher_topk` [0.1437, 0.062, 0.2248]; `P2_mean_dG_signal_maskedkd_minus_teacher_topk` [−0.1954, −0.3164, −0.078].
  - PROPOSALS.md L1480: "P1 참 … P2 상한 < 0 … maskedkd 규칙으로 가린 teacher가 teacher_topk보다 비정답 모양을 덜 잃는다"; 등록 예측 "P2 하한 > 0 (확신 중간)" (PROPOSALS.md L1476–1479).

#### cub_lt_student_closeness
- `analysis_cub_lt_student_closeness_1105_022034_33ab` (11-05 02:20:34, cub_lt, done) [긍정]: 가린 teacher 신호는 같았는데 학습이 끝난 trustfilt student가 같은 seed maskedkd student보다 full teacher에 더 가까운가 (H-A176). 입력 줄이 TRUNC라 원본 summary.json에서 확인.
  - `P1_trustfilt_minus_maskedkd_student_kl_seed_t` [−0.0735, −0.0985, −0.0485, seed별 −0.0845, −0.0711, −0.0648]; `P2_trustfilt_minus_maskedkd_tail_student_kl_seed_t` [−0.0636, −0.1204, −0.0067, …].
  - `verdict.P1/P2` "negative"(부호); PROPOSALS.md L1680: "예측: P1 음수·상한 < 0 맞음, 주로 TCKD 맞음, P2 음수 맞음, Spearman 음수 맞음, 'full이 모든 K=29 arm보다 가깝다' 틀림" (정확도 우위의 재진술에 가깝다는 단서).

#### cub_lt_swap_position
- `analysis_cub_lt_swap_position_1104_152849_2393` (11-04 15:28:49, cub_lt, done) [긍정]: 행동 고리가 없던 cub_lt에서 online maskedkd만 남긴 토큰이 frozen만 남긴 토큰보다 바깥쪽인가 (H-A86의 음성 대조, H-A87). 음성 대조 통과.
  - `by_group.all.t95.dist_MnF_minus_FnM` [−0.0203, −0.0567, 0.016, 3]; `by_group.1.t95.dist_MnF_minus_FnM` [−0.0498, −0.1174, 0.0178, 3] (원본 summary.json에서 확인).
  - `verdict.P1_all_dist_diff_ci_includes0_or_mean_lt_0.068` true, `P2_tail_dist_diff_mean_lt_0.068` true; PROPOSALS.md L1220: "예측: P1(낮음)·P2(낮음) 맞음".

#### cub_lt_tail_targets
- `analysis_cub_lt_tail_targets_1104_070927_c7e1` (11-04 07:09:27, cub_lt, done) [긍정]: MaskedKD 가린 teacher의 KD 목표가 v1보다 tail 클래스에서 덜 맞고, run 수준 tail 목표 정확도가 run tail 정확도를 따르는가 (H-A62). 단, head에서도 같은 크기라 tail 특이 기제는 아님.
  - `verdict.P1_v1_minus_maskedkd_tail_tacc` [0.1111, 0.0744, 0.1467, 300] (`P1_holds_ci_low_gt0` true); `verdict.P2_run_level_spearman` 0.5216 (`P2_holds_ge_0.5` true) (원본 summary.json에서 확인).
  - `diff["trustmask_v1-maskedkd"].t_acc` head("0") [0.1278, 0.09, 0.1656, 300]; PROPOSALS.md L1097: "P1 참 … P2 참(경계)".

#### cub_lt_target_purity
- `analysis_cub_lt_target_purity_1104_133739_6b04` (11-04 13:37:39, cub_lt, done) [긍정]: 가린 teacher가 tail 클래스 soft label 질량을 그 클래스 이미지에 모으는 정도(열 순도)가 student tail head 행 정렬(H-A74)과 같이 움직이는가 (H-A75). 단서: 행 쪽 t_acc와 거의 같은 정보.
  - `rho.purity_tail_vs_align_tail_k29` [0.7805, 0.4388, 0.9351, 21]; `paired_t95["trustmask_v1-maskedkd:purity_tail"]` [0.1178, 0.0614, 0.1742, 3]; `rho.purity_tail_vs_val_tail_k29` [0.4468, 0.0415, 0.7883, 21].
  - PROPOSALS.md L1169: "예측: P1(확신 낮음) 맞음, P2(확신 중간) 맞음".

### 4.3 cub_lt_target_timing ~ run_ledger (64개)
출처: 각 항목의 analysis id = `Loop-Research-for-MaskedKD/analysis_out/<id>/summary.json`. 숫자 표기 [평균, CI 하한, CI 상한(, n)]는 원문 그대로.
주의: 일부 스크립트(cub_lt_ttopk_*, cub_runlevel_fidelity 등)의 verdict 값 "positive"/"negative"는 "가설 지지/기각"이 아니라 CI 또는 permutation p의 **부호**를 뜻한다(스크립트 코드에서 확인: 예 `analysis/cub_runlevel_fidelity.py` L173 `"negative" if p[1] < 0.05`). 아래 [긍정]/[부정]은 질문의 가설 방향과 대조해서 붙였다.

#### cub_lt_target_timing
- `analysis_cub_lt_target_timing_1104_072913_cb08` (11-04 07:29:13, cub_lt, done) [중립]: K=29에서 trustmask_v1 − maskedkd의 masked-teacher 정답률 차가 e25에 이미 있는지(P1), final까지 커지는지(P2). 혼재: P1 성립, P2 불성립.
  - verdict.P1_e25_v1_minus_maskedkd_tail_tacc [0.11, 0.0722, 0.1478, 300], P1_holds_ci_low_gt0 true
  - verdict.P2_tail_growth_final_minus_e25 [0.0011, -0.0311, 0.0333, 300], P2_holds_ci_low_gt0 false

#### cub_lt_target_to_student
- `analysis_cub_lt_target_to_student_1104_073756_af4a` (11-04 07:37:56, cub_lt, done) [중립]: e25의 이미지별 v1 − maskedkd masked-teacher 차가 final student 정답률 차를 예측하는지. 혼재: P1(상관) 성립, P2(분할 대비) 불성립.
  - verdict.P1_tail_r_e25_dpt_vs_final_ds [0.1515, 0.0342, 0.2621, 300], P1_holds_ci_low_gt0 true
  - verdict.P2_tail_split_e25_dtacc_final_ds [-0.0085, -0.1593, 0.122, 82, 22] (원본 summary.json), P2_holds_ci_low_gt0 false

#### cub_lt_ttopk_addone
- `analysis_cub_lt_ttopk_addone_1104_223206_71fc` (11-04 22:32:06, cub_lt, done) [긍정]: teacher 자신의 rollout top-29에만 있는 패치가 student rollout top-29에만 있는 패치보다 non-target 신호를 덜 복원하는지(P1), 그 차가 집합 수준 손실과 같이 가는지(P2).
  - P1_mean_dM_singlepatch_DT_minus_DR [0.0484, 0.0284, 0.0691]; P2_spearman_dM_dG [0.5501, 0.4803, 0.6175]
  - verdict P1 "positive", P2 "positive"; record.per_seed_t_dM [0.0485, 0.0365, 0.0605, 3]

#### cub_lt_ttopk_addone_why
- `analysis_cub_lt_ttopk_addone_why_1104_224331_4fdc` (11-04 22:43:31, cub_lt, done) [부정]: 차집합 패치의 단일 패치 가치가 teacher feature novelty(P1)나 공간 인접도(P2)로 설명되는지. 두 상관 모두 CI가 0 아래이나 크기가 매우 작음(후속 스크립트 cub_lt_ttopk_image_why docstring이 "|rho| < 0.06, barely explain"으로 정리).
  - P1_mean_within_image_spearman_novT_G [-0.0291, -0.0505, -0.0078, 597]; P2_mean_within_image_spearman_adj_G [-0.0319, -0.0515, -0.0119, 597]
  - verdict P1 "negative", P2 "negative" (CI 부호 표기)

#### cub_lt_ttopk_image_why
- `analysis_cub_lt_ttopk_image_why_1104_225439_be14` (11-04 22:54:39, cub_lt, done) [중립]: 이미지 수준 dG(T29 − R29 신호 손실 차)가 teacher 확신도가 낮거나(P1) teacher rollout map이 평평할수록(P2) 큰지. 혼재: 확신도 연관 없음, top-29 mass와는 음의 상관(평평할수록 dG 큼).
  - P1_spearman_conf_T_dG [-0.0163, -0.1, 0.062] (verdict "uncertain")
  - P2_spearman_mass_T_dG [-0.1753, -0.2568, -0.1] (verdict "negative" = CI 부호); record.partial_spearman_mass_dG_given_conf [-0.1777, -0.2608, -0.1013]

#### cub_lt_ttopk_set_shape
- `analysis_cub_lt_ttopk_set_shape_1104_221107_7f75` (11-04 22:11:07, cub_lt, done) [부정]: teacher top-29가 student top-29보다 공간적으로 뭉쳐 있어서 신호를 더 잃는지. 결과는 반대로 teacher 집합이 더 흩어져 있음.
  - P1_mean_dSpread_rollout_minus_teacher_top29 [-1.7028, -1.7927, -1.6068]; P2_spearman_dSpread_dG [-0.1356, -0.2176, -0.0554]; verdict P1/P2 "negative"
  - record.spearman_1mJaccard_dG [0.3078, 0.2323, 0.376]

#### cub_lt_ttopk_sink_diff
- `analysis_cub_lt_ttopk_sink_diff_1104_222123_3ad5` (11-04 22:21:23, cub_lt, done) [중립]: teacher-only 패치가 teacher의 high-norm sink 토큰인지(P1), spread를 통제해도 집합 차이가 dG를 설명하는지(P2). 혼재: P1 불확실, P2 성립.
  - P1_mean_dSink_teacher_only_minus_student_only [-0.0146, -0.0324, 0.0025] (verdict "uncertain")
  - P2_partial_spearman_1mJaccard_dG_given_dSpread [0.2794, 0.2006, 0.352] (verdict "positive")

#### cub_mask_attn_concentration_snap
- `analysis_cub_mask_attn_concentration_snap_1104_211320_77d5` (11-04 21:13:20, cub, done) [긍정]: MaskedKD student의 마지막 블록 CLS attention이 e25→final로 집중되는지(P2), 더 집중되는 이미지가 신호를 더 잃는지(P1).
  - P1_spearman_dconc_dG_maskedkd [0.1206, 0.0415, 0.1965]; P2_mean_dconc_maskedkd [0.008, 0.0062, 0.0098]; verdict P1/P2 "positive"
  - 대조 rollout: spearman_dconc_dG.rollout [0.0309, -0.0447, 0.1087]

#### cub_mask_average
- `analysis_cub_mask_average_1101_061802_efa4` (11-01 06:18:02, cub, error) [중립]: Gumbel top-K 확률적 마스크 평균이 결정적 top-K보다 full teacher에 가까운지. 오류: `AttributeError: 'NoneType' object has no attribute 'float'`.
- `analysis_cub_mask_average_1101_064019_340d` (11-01 06:40:19, cub, done) [부정]: 같은 질문 재실행. 사전 예측 P1·P2 불성립(무작위 마스크 sanity P3만 성립).
  - verdict.P1_g1_bias_kl_ci_hi_lt_0_at_29_and_12 false; P2_g1_gain_at_12_larger_than_at_49 false; P3_random_bias_kl_ci_lo_gt_0_at_29 true
  - D_best_bias_kl_at_each_k {"49": "g1.0", "29": "g0.5", "12": "g0.5"}; (원본) average.final.29.d_bias_kl_g0.5_minus_det [-0.2019, -0.2544, -0.1539]

#### cub_mask_calibration
- `analysis_cub_mask_calibration_1104_192252_d0b4` (11-04 19:22:52, cub, done) [긍정]: MaskedKD@29가 Full@196보다 student val NLL·ECE를 높이는지, 같은 비용 lateroll@29가 회복하는지.
  - subsets.mask_cost.nll_boot [0.2403, 0.2135, 0.2672], ece_x100_boot [12.426, 10.145, 13.723]; verdict P1/P2 "positive"
  - subsets.late_save.nll_boot [0.1667, 0.148, 0.1844]; late_resid.nll_boot [0.0736, 0.0527, 0.0946]

#### cub_mask_churn_teacher_rank_aug
- `analysis_cub_mask_churn_teacher_rank_aug_1104_214633_4c99` (11-04 21:46:33, cub, done) [긍정]: crop+flip 뷰에서 MaskedKD가 e25→final에 버린 패치가 들여온 패치보다 teacher rollout 순위가 높은지(P1), 그것이 신호 손실과 같이 가는지(P2).
  - P1_mean_d_dropped_minus_entered_maskedkd [0.0113, 0.0012, 0.0218]; P2_spearman_d_dG_maskedkd [0.2954, 0.2186, 0.368]; verdict P1/P2 "positive"

#### cub_mask_churn_teacher_rank_snap
- `analysis_cub_mask_churn_teacher_rank_snap_1104_213521_fe7b` (11-04 21:35:21, cub, done) [긍정]: 위와 같은 질문, clean val.
  - P1_mean_d_dropped_minus_entered_maskedkd [0.0396, 0.027, 0.0517]; P2_spearman_d_dG_maskedkd [0.2811, 0.2046, 0.3546]; verdict P1/P2 "positive"
  - 대조 rollout mean_d [-0.0272, -0.0361, -0.0182]

#### cub_mask_cost_fidelity
- `analysis_cub_mask_cost_fidelity_1104_165915_959e` (11-04 16:59:15, cub, done) [긍정]: MaskedKD@29의 이미지별 정답률 손실이 masked teacher soft label이 full teacher에서 많이 벗어난 이미지(KL 상위 분위)에 몰리는지(Aircraft H-A95 재현).
  - q5_minus_q1_pct_boot [5.833, 0.368, 11.621]; verdict.P1_cost_in_low_fidelity true
  - 단 per_seed_q5_minus_q1_t [5.5556, -4.8646, 15.9757, 3] (seed t CI는 0 포함)

#### cub_mask_cost_fidelity_strat
- `analysis_cub_mask_cost_fidelity_strat_1104_170817_ab9d` (11-04 17:08:17, cub, done) [긍정]: 위 효과가 full-teacher 확신도 3분위 안에서도 남는지.
  - D_conf_strata_pct_boot [5.0, 1.9187, 8.1436]; per_seed_D_t [5.8889, 3.2269, 8.5509, 3]; verdict.P1_survives true

#### cub_mask_k_calibration
- `analysis_cub_mask_k_calibration_1104_194351_020e` (11-04 19:43:51, cub, done) [긍정]: MaskedKD의 NLL 비용이 K가 커질수록 줄어드는지, K=49에도 남는지.
  - subsets.k49_cost.nll_boot [0.0386, 0.0203, 0.0575] (P1_k49_minus_full_nll "positive"); dose_12_vs_49.nll_boot [0.6329, 0.606, 0.6605] (P2 "positive")
  - k12_cost.nll_boot [0.6715, 0.6402, 0.7049]; k98_cost(seed 1만) nll -0.0061 "uncertain"

#### cub_mask_keep_churn_snap
- `analysis_cub_mask_keep_churn_snap_1104_212422_cdaf` (11-04 21:24:22, cub, done) [긍정]: MaskedKD kept set이 e25→final에 더 많이 바뀐 이미지가 신호를 더 잃는지.
  - P1_spearman_churn_dG_maskedkd [0.1197, 0.0406, 0.1985]; P2_partial_spearman_churn_dG_maskedkd [0.1104, 0.03, 0.1887]; verdict P1/P2 "positive"
  - mean_churn maskedkd [0.4146, 0.4074, 0.4215] vs rollout [0.2036, 0.1967, 0.2104]

#### cub_mask_loss_ncm_fidelity
- `analysis_cub_mask_loss_ncm_fidelity_1104_183949_19d2` (11-04 18:39:49, cub, done) [부정]: feature(leave-one-out NCM) 손실도 저충실도 이미지에 몰리는지.
  - P1_ncm_loss_q5_minus_q1_pct_boot [1.3889, -4.0033, 7.245]; verdict.P1_ncm_loss_in_low_fidelity false
  - 대조 logit_loss_q5_minus_q1_pct_boot [5.8333, 0.4359, 11.5737]

#### cub_mask_tempscale
- `analysis_cub_mask_tempscale_1104_193308_c994` (11-04 19:33:08, cub, done) [중립]: MaskedKD@29 − Full@196의 NLL/ECE 차가 held-out temperature scaling 뒤에도 남는지. 혼재: NLL은 남고 ECE는 불확실.
  - subsets.mask_cost.tnll_boot [0.075, 0.0365, 0.1152] (P1 "positive"), frac_raw_gap_left 0.3123
  - tece_x100_boot [-0.819, -1.856, 1.289] (P2 "uncertain")

#### cub_mass_shrink
- `analysis_cub_mass_shrink_1105_055717_e964` (11-05 05:57:17, cub, done) [중립]: Caltech-256 H-A194 결과가 CUB crop+flip에서 재현되는지 — 같은 평균 토큰 수에서 mass-threshold 토큰 수를 고정 K 쪽으로 반쯤 줄인 것이 고정 K(P1)와 비축소(P2)보다 KL이 낮은지. 혼재(verdict 키 없음): P1 CI 0 포함, P2 CI 0 미만.
  - P1_kl_mass0.5_minus_uniform_M29_aug_full mean -0.0065, ci [-0.0404, 0.0291]
  - P2_kl_mass0.5_minus_mass1.0_M29_aug_full mean -0.131, ci [-0.1772, -0.0893]

#### cub_mkd_image_link
- `analysis_cub_mkd_image_link_1105_000057_51c6` (11-05 00:00:57, cub, done) [중립]: maskedkd 마스크가 masked teacher를 틀리게 만드는 이미지에서 maskedkd student도 더 자주 틀리는지. verdict P1 "uncertain".
  - P1_contrast_dS_Gplus_minus_Gzero_pp_boot [1.7981, -1.0341, 4.8044]; record.pearson_dT_dS_boot [0.0888, -0.02, 0.194]

#### cub_proxy_cwrong
- `analysis_cub_proxy_cwrong_1031_172236_1141` (10-31 17:22:36, cub, done) [긍정]: masked teacher의 "자신 있게 틀림" 정도가 K=12/29/49 selector별 student 정답률 순위를 예측하는지(ToMe 포함). verdict 키 없음, permutation p 기준.
  - cwrong_self.mean_within_k_rho -0.4751, perm_p_one_sided_neg 0.0203; ent_self.mean_within_k_rho -0.6578, perm_p 0.0012

#### cub_proxy_nckd
- `analysis_cub_proxy_nckd_1031_170245_2933` (10-31 17:02:45, cub, done) [긍정]: masked teacher의 non-target 충실도(NCKD, top-5 miss)가 student 정답률 순위를 예측하는지. verdict 키 없음, permutation p 기준.
  - nckd_self.mean_within_k_rho -0.6942, perm_p_one_sided_neg 0.0016; top5miss_self -0.6459, perm_p 0.0017

#### cub_proxy_validation
- `analysis_cub_proxy_validation_1031_165024_bc29` (10-31 16:50:24, cub, done) [긍정]: masked teacher KL/TCKD가 7개 selector × K=12/29/49에서 student 정답률 순위를 예측하는지. verdict 키 없음, permutation p 기준.
  - kl_self.mean_within_k_rho -0.6942, perm_p_one_sided_neg 0.0015, pooled_rho -0.6617; tckd_self perm_p 0.0011

#### cub_rollout_cluster
- `analysis_cub_rollout_cluster_1101_052312_4f10` (11-01 05:23:12, cub, done) [중립]: full rollout이 초기 블록의 공간 평활 때문에 더 뭉친 토큰을 고르는지(P1), 그 뭉침이 TCKD 충실도를 해치는지(P2/P3). 혼재: P1 성립, P2·P3 불성립.
  - measure.final.autocorr_roll0_minus_roll6 [0.0654, 0.0607, 0.0703]; P1_comps_roll6_gt_roll0_ci_lo_gt_0@29 true
  - P2_spearman_dtckd_dcomps_rho_ge_0.1_ci_lo_gt_0@29 false; P3_roll0nms_better_..._@29 false

#### cub_rollout_depth
- `analysis_cub_rollout_depth_1031_100143_a4b6` (10-31 10:01:43, cub, done) [긍정]: 후반 블록만의 rollout(roll6)이 full rollout보다 같은 K에서 TCKD/KL을 더 잘 지키는지, 중앙 편향 없이.
  - (원본 verdict) 9개 student×{K=25, 12} 모두 P1_tckd_roll6_lt_roll0 true, P2_kl_roll6_lt_center true
  - centre_overlap_roll6_minus_roll0 음수(예: full196_s1_final K=25 -0.0402); 단 best_start_by_tckd는 K=25에서 대부분 "roll3"

#### cub_rollout_fixed
- `analysis_cub_rollout_fixed_1031_193620_442e` (10-31 19:36:20, cub, done) [부정]: full rollout이 초기 블록에서 온 이미지 무관 고정 순위를 담고, 그것이 TCKD 충실도를 해치는지.
  - (원본 verdict) K=12/29/49 모두 P1_overlap_roll0_minus_roll6_ge_0.05 false, P2_spearman_ci_lo_gt_0_and_rho_ge_0.1 false
  - fidelity_common.29.d_overlap_roll0_minus_roll6 [0.0314, 0.0242, 0.0393]; d_tckd_roll0_minus_roll6 [0.0665, 0.0123, 0.1232]

#### cub_rollout_only
- `analysis_cub_rollout_only_1101_071727_7bcc` (11-01 07:17:27, cub, done) [중립]: full rollout만 고르고 lateroll은 안 고른 토큰이 무작위 미선택 토큰보다 나쁜지. 혼재: P1 불성립, P2 성립.
  - verdict.P1_swapRL_rand_minus_R_tckd_ci_hi_lt_0_k29_all false (예: k29_s0 d_tckd_swapRL_rand_minus_R [-0.012, -0.0622, 0.04])
  - P2_rank_early_lt_rank_late_k29_all true (k29_s0 R_minus_L_rank_early 19.79 vs late 48.93)

#### cub_runlevel_fidelity
- `analysis_cub_runlevel_fidelity_1104_231615_11b3` (11-04 23:16:15, cub, done) [긍정]: 각 run 자신의 규칙·student로 잰 masked-teacher 충실도(KL)가 18개 K=29 run(6규칙×3 seed)의 val 정답률 순위를 맞히는지. verdict "negative" = 유의한 음의 순위상관(KL 높을수록 정답률 낮음, 코드 L173).
  - P1_spearman_kl_acc_runs [-0.7337, 0.0006, 0.9994] (형식 [rho, p_lower, p_upper]); P2_spearman_kl_acc_arms [-0.8857, 0.0186, 0.9917]
  - record.spearman_kl_acc_runs_no_random [-0.5393, 0.0224, 0.9784]

#### cub_selector_calibration
- `analysis_cub_selector_calibration_1104_195453_bfaa` (11-04 19:54:53, cub, done) [긍정]: MaskedKD의 NLL 비용이 student-attention 선택 규칙 고유인지, 다른 K=29 selector도 공유하는지.
  - (원본) maskedkd_vs_rollout.nll_boot [0.1234, 0.1046, 0.1434] (P1 "positive"); maskedkd_vs_trustmask_v1.nll_boot [0.1673, 0.1494, 0.1857] (P2 "positive")
  - maskedkd_vs_tome.nll_boot [-0.6196, -0.6496, -0.5889], maskedkd_vs_random [-0.3725, -0.4107, -0.3379] (tome·random이 더 나쁨)

#### cub_selector_nontarget_shape
- `analysis_cub_selector_nontarget_shape_1104_201641_fa41` (11-04 20:16:41, cub, done) [긍정]: temperature scaling 뒤에도 MaskedKD student의 non-target 분포가 Rollout/TrustMask_v1보다 teacher에서 더 먼지.
  - (원본) P1_mask_minus_rollout.nt_tempered_boot [0.1196, 0.0931, 0.1491]; P2_mask_minus_v1.nt_tempered_boot [0.1524, 0.1235, 0.1811]; verdict P1/P2 "positive"
  - mask_minus_tome, mask_minus_random verdict "negative"

#### cub_selector_nontarget_split
- `analysis_cub_selector_nontarget_split_1104_202759_5a49` (11-04 20:27:59, cub, done) [긍정]: MaskedKD − Rollout non-target 손실이 teacher top-5 혼동 클래스 쪽인지 나머지 쪽인지. 둘 다에서 양수.
  - (원본) P_mask_minus_rollout.mass_head_boot [0.0761, 0.0513, 0.1018], tail_boot [0.0435, 0.0367, 0.0507], share_mass_head_of_nt [0.6365, 0.5473, 0.7042]
  - verdict P1_..._top5_part "positive", P2_..._rest_part "positive"

#### cub_selector_tempscale
- `analysis_cub_selector_tempscale_1104_200538_5777` (11-04 20:05:38, cub, done) [긍정]: MaskedKD − Rollout / − TrustMask_v1 NLL 차가 held-out temperature scaling 뒤에도 남는지(NLL 기준; ECE는 불확실).
  - (원본) P1_mask_minus_rollout.tnll_boot [0.0527, 0.021, 0.0829], frac_raw_gap_left 0.4274; P2_mask_minus_v1.tnll_boot [0.068, 0.044, 0.0946]
  - verdict P1/P2 tempered_nll "positive"; tece 둘 다 "uncertain"

#### cub_signal_student_nt_link
- `analysis_cub_signal_student_nt_link_1104_204037_8967` (11-04 20:40:37, cub, done) [긍정]: MaskedKD student가 Rollout보다 non-target 모양을 더 잃는 이미지가 MaskedKD masked teacher가 더 잃는 이미지와 같은지.
  - P1_spearman_dS_dG [0.2095, 0.1306, 0.2888]; P2_mean_dG_signal [0.4959, 0.4084, 0.5909]; verdict P1/P2 "positive"

#### cub_signal_student_nt_link_aug
- `analysis_cub_signal_student_nt_link_aug_1104_205213_9fce` (11-04 20:52:13, cub, done) [긍정]: 위 연결이 학습식 crop+flip 뷰에서도 있는지.
  - P1_spearman_dS_dG_aug [0.1726, 0.0887, 0.2525]; P2_mean_dG_signal_aug [0.283, 0.2047, 0.3628]; verdict P1/P2 "positive"
  - rho_aug_minus_clean [-0.0369, -0.135, 0.0591] ("uncertain")

#### cub_signal_student_nt_link_snap
- `analysis_cub_signal_student_nt_link_snap_1104_210244_7fef` (11-04 21:02:44, cub, done) [긍정]: 학습 중 실제 KD 신호를 만든 e25/e50 snapshot student의 패치로도 같은 연결이 있는지.
  - P1_spearman_dS_final_dG_mid [0.2224, 0.1415, 0.3053]; P2_mean_dG e25 [0.4054, 0.3284, 0.485], e50 [0.3265, 0.2465, 0.4081]; verdict 모두 "positive"

#### cub_sink_check
- `analysis_cub_sink_check_1031_174301_0b30` (10-31 17:43:01, cub, done) [긍정]: MaskedKD CLS attention top-K가 student의 high-norm sink 토큰에 몰리는지, 빼면 rollout과의 TCKD 차가 닫히는지. verdict 키 없음, CI 기준.
  - common.29: share_sink_mkd 0.4712 vs share_sink_roll 0.0495; closure 0.7896, closure_ci95 [0.6884, 0.8917]
  - common.12 closure 0.9023 [0.7746, 1.0624]; common.49 closure 0.5995 [0.2157, 0.9802]

#### cub_sink_spatial
- `analysis_cub_sink_spatial_1031_180748_f303` (10-31 18:07:48, cub, done) [중립]: student high-norm 토큰이 가장자리에 있어서 sinkfree 선택이 단지 더 중앙적인 것인지. 판정 키 없음.
  - sink_mean_dist 0.6312 vs all_mean_dist 0.5816; K=29 dist_maskedkd 0.5048, dist_sinkfree 0.4218, dist_rollout 0.3942

#### cub_softlabel_fidelity
- `analysis_cub_softlabel_fidelity_1031_082711_df82` (10-31 08:27:11, cub, done) [중립]: 위치 무관 student 토큰 점수(CLS attention, rollout, attention×value norm, grad×input) 중 어느 것이 soft label을 가장 잘 지키는지. 판정 키 없음.
  - (원본 kl_rank) full196_s1 K=25 1위 rollout 0.8888, K=12 1위 gxi_dark 2.6471; maskedkd98_s1 K=25 1위 gxi_top1 0.8728, K=12 1위 rollout 2.5907

#### cub_tckd_scores
- `analysis_cub_tckd_scores_1031_095253_a64e` (10-31 09:52:53, cub, done) [부정]: student head의 클래스별 패치 증거(logit lens/CAM), 단독 또는 rollout과 곱한 것이 rollout보다 TCKD를 잘 지키는지.
  - (원본 verdict) 3개 student × K=25/12 모두 tckd_rollcam_lt_rollout false; 예 full196_s1 K=25 tckd [3.6878, 0.5645] (rollcam, rollout)

#### cub_teacher_filter
- `analysis_cub_teacher_filter_1031_202037_032d` (10-31 20:20:37, cub, done) [부정]: 캐시된 teacher rollout map을 고르기(teacher top-K)에 쓰는 것과 거르기(teacher 허용 영역 안에서 student가 고름)에 쓰는 것 중 무엇이 나은지. 주 예측 불성립(P2만 성립).
  - verdict.P1_f_roll6_beats_s_roll6_ci_hi_lt_0_at_12_and_29 false; P3_fa_roll6_beats_f_roll6_... false; P2_e25_gain_larger_than_final_at_29 true
  - D_t_pick_best_tckd_at_each_k: K=98/49/29/12 모두 "s_roll6"

#### cub_token_marginal
- `analysis_cub_token_marginal_1031_165316_c489` (10-31 16:53:16, cub, error) [중립]: 12토큰 기반 집합에 한 토큰을 더할 때 TCKD 복원을 가장 잘 예측하는 student 토큰 점수는? 오류: `TypeError: Got unsupported ScalarType BFloat16`.
- `analysis_cub_token_marginal_1031_165359_d18b` (10-31 16:53:59, cub, done) [중립]: 같은 질문 재실행. 판정 키 없음; 모든 점수의 image Spearman이 0 근처.
  - lateroll 기반: rollout.rho [0.0172, -0.0011, 0.037], gradxin.rho [0.018, 0.0055, 0.031], lens_pred.rho [-0.0505, -0.0659, -0.0343]
  - random 기반: lateroll.rho [0.0838, 0.0681, 0.0987]

#### cub_token_novelty
- `analysis_cub_token_novelty_1031_165711_d835` (10-31 16:57:11, cub, done) [중립]: kept set 대비 토큰 novelty(student feature cosine)가 attention 점수보다 add-one TCKD 복원을 잘 예측하는지. 판정 키 없음.
  - lateroll 기반 nov_last.rho [-0.0195, -0.0362, -0.0037]; random 기반 nov_last.rho [0.072, 0.0572, 0.0861], lr_x_nov.rho [0.0849, 0.0687, 0.1003] vs lateroll.rho [0.0838, 0.0681, 0.0987]

#### fidelity_conf_matched
- `analysis_fidelity_conf_matched_1102_204859_bc28` (11-02 20:48:59, aircraft, done) [중립]: full-teacher 확신도 구간 안에서 Aircraft의 MaskedKD masked teacher(K=98/49)가 CUB보다 덜 충실한지 — Aircraft 쪽 기록. 판정 키 없음.
  - overall maskedkd@98/kl 0.1818, maskedkd@49/kl 0.8275; (원본 bins) pmax≥0.95 구간 maskedkd@98/kl 0.0448 (n 457)
- `analysis_fidelity_conf_matched_1102_204903_bc28` (11-02 20:49:03, cub, done) [중립]: 같은 분석의 CUB 쪽. 판정 키 없음.
  - overall maskedkd@98/kl 0.0706, maskedkd@49/kl 0.4038; (원본 bins) pmax≥0.95 구간 maskedkd@98/kl 0.0077 (n 395)

#### gradroll_decomp
- `analysis_gradroll_decomp_1030_193812_07ca` (10-30 19:38:12, wb, done) [중립]: gradient-weighted rollout이 고르는 토큰은 무엇이며 K=12 이득이 그 토큰/공간 배치/high-norm 회피 중 어디서 오는지. 판정 키 없음(표 기록).
  - table.gradroll12_final (cols t_wga, kl_worst, cdist, hn_frac): gradroll [51.88, 0.5549, 4.678, 0.0574], maskedkd [36.09, 0.5184, 5.297, 0.4018], grad_rep_rand [25.56, 0.7745, 5.161, 0.0744]

#### gradroll_seeds
- `analysis_gradroll_seeds_1030_232303_4bd3` (10-30 23:23:03, wb, done) [중립]: gradroll@12의 seed 3 WGA 하락이 선택 붕괴인지 student 쪽 차이인지. 판정 키 없음.
  - (원본 table; cols student_wga, grad_t_wga, grad_kl_worst, …) gradroll_s3_final [51.88, 45.86, 0.7757, …] vs s1 [63.16, 54.89, 0.6007, …], s2 [62.41, 55.64, 0.5114, …]
  - cross_seed.s1_s3.mean 0.5268, s1_s2.mean 0.5508

#### group_fidelity
- `analysis_group_fidelity_1030_143842_1ea0` (10-30 14:38:42, wb, error) [중립]: Waterbirds 소수 그룹에서 masked teacher를 맞게 유지하는 student 신호는? 오류: CUDA out of memory(23.55 GiB 중 7.12 MiB 남음, 다른 프로세스들이 GPU 점유).
- `analysis_group_fidelity_1030_144455_654a` (10-30 14:44:55, wb, done) [중립]: 같은 질문 재실행. summary.json 없음(결과는 grp_*.json, ranking_by_teacher_wga.json 별도 파일) — 판정 키 없음.

#### kd_gain_resolution
- `analysis_kd_gain_resolution_1103_022913_d9fe` (11-03 02:29:13, cub, done) [중립]: Full KD − CE 정답률 차가 600장 val에서 seed 잡음과 구분되는지. 판정 키 없음; 차 CI가 0 포함.
  - seedavg_full_minus_ce_acc_image_boot [0.5, -0.556, 1.556]; discordance_ratio_fullce_over_samemethod 0.6266
- `analysis_kd_gain_resolution_1103_023915_d9fe` (11-03 02:39:15, aircraft, done) [중립]: 같은 질문, Aircraft. 판정 키 없음; 차 CI가 0 위.
  - seedavg_full_minus_ce_acc_image_boot [1.619, 0.286, 3.048]; discordance_ratio 0.8102

#### lateroll_cheap_path
- `analysis_lateroll_cheap_path_1102_221813_eaa7` (11-02 22:18:13, cub, error) [중립]: non-fused attention·행렬곱 없이 계산한 lateroll이 maskedkd 대비 step-time 오버헤드를 없애는지. 오류: `RuntimeError: One of the differentiated Tensors appears to not have been used in the graph`.
- `analysis_lateroll_cheap_path_1102_222047_f44d` (11-02 22:20:47, cub, done) [중립]: 같은 질문 재실행. 판정 키 없음; 마스크는 거의 같고 lite 경로도 maskedkd_29보다 느림.
  - checks.L1_lite_mean_overlap 0.99759; L2_lite_over_maskedkd29 1.0804; L3_lite_over_maskedkd49 0.9864
  - report_harness_lateroll29_over_maskedkd29 1.1427 (RTX A5000)

#### lateroll_proxy_k29students
- `analysis_lateroll_proxy_k29students_1102_213546_aa9a` (11-02 21:35:46, aircraft, done) [긍정]: maskedkd@29 student(seed 1–3)에서 roll6(lateroll)이 roll11(maskedkd 순위)·roll0·random보다 masked-teacher KL/TCKD가 낮은지. verdict 키 없음, paired CI 기준(모두 상한 < 0).
  - seed1 d_kl_roll6_minus_roll11 [-0.78523, -0.91572, -0.66441]; seed3 d_kl_roll6_minus_roll0 [-0.10834, -0.18026, -0.03064]
- `analysis_lateroll_proxy_k29students_1102_213550_aa9a` (11-02 21:35:50, cub, done) [중립]: 같은 질문, CUB. 혼재: roll11·random 대비는 전 seed CI < 0, roll0 대비는 seed3에서 CI가 0 포함.
  - seed1 d_kl_roll6_minus_roll11 [-0.63061, -0.73521, -0.52901]; seed3 d_kl_roll6_minus_roll0 [-0.06039, -0.13115, 0.00748]

#### lateroll_proxy_kcurve
- `analysis_lateroll_proxy_kcurve_1102_214606_76f4` (11-02 21:46:06, aircraft, done) [긍정]: roll11 − roll6, roll0 − roll6 KL 차가 K=29→49에서 줄어드는지. verdict 키 없음, CI 기준(전 seed 축소 CI < 0). 입력 줄 TRUNC → 원본 확인.
  - (원본) shrink_kl_roll11_k49_minus_k29 seed1 [-0.39394, -0.50649, -0.28832], seed3 [-0.27833, -0.38121, -0.17187]; shrink_kl_roll0 seed3 [-0.08109, -0.15017, -0.00521]
- `analysis_lateroll_proxy_kcurve_1102_214610_76f4` (11-02 21:46:10, cub, done) [중립]: 같은 질문, CUB. 혼재: roll11 차는 전 seed에서 줄어듦, roll0 차는 seed2·3에서 CI가 0 포함. 입력 줄 TRUNC → 원본 확인.
  - (원본) shrink_kl_roll11_k49_minus_k29 seed1 [-0.47913, -0.57919, -0.38328]; shrink_kl_roll0 seed2 [-0.05801, -0.12896, 0.00694], seed3 [-0.04175, -0.11337, 0.0264]
  - K=12 gap_kl_roll11_minus_roll6 seed1 [1.17885, 1.01264, 1.35449]

#### prior_failure
- `analysis_prior_failure_1030_182537_611c` (10-30 18:25:37, wb, done) [중립]: 중앙 prior 선택에서 clean masked-teacher KL proxy가 빗나간 이유가 학습 중 cutmix/mixup 입력인지, student feature의 배경 정보인지. 판정 키 없음.
  - (원본 table; cols student_wga, clean kl_worst, cutmix kl_worst, mixup kl_worst, box_share, place probe bacc) priorroll@29 [60.15, 0.3907, 0.3695, 0.4811, 0.9192, 92.52]; rollout@29 [65.41, 0.4427, 0.5101, 0.5526, 0.6217, 94.8]

#### prior_rollout
- `analysis_prior_rollout_1030_174424_16a6` (10-30 17:44:24, wb, done) [중립]: student rollout에 Gaussian 중앙 prior를 얹으면 worst group에서 center disc와 plain rollout 둘 다보다 충실한지(K 12/29/49). 판정 키 없음.
  - (원본, full196 student; cols t_acc_mean, t_wga, kl_mean, kl_worst, …) K=12 center [76.48, 41.35, 0.3828, 0.694, …], top_rollout [74.9, 48.12, 0.4288, 0.7214, …], prior_s2 [77.9, 49.62, 0.372, 0.5517, …]

#### proxy_holdout
- `analysis_proxy_holdout_1030_182326_7254` (10-30 18:23:26, wb, done) [부정]: self worst-group KL proxy가 held-out selector(priorroll@12/29, suffdisc@12)에서도 순위를 맞히는지.
  - per_K.K12.same_order false (proxy 순서 suffdisc, priorroll, center, rollout / WGA 순서 suffdisc, center, priorroll, rollout)
  - per_K.K29.same_order false (proxy 1위 priorroll@29, WGA 1위 rollout@29)

#### proxy_validation
- `analysis_proxy_validation_1030_170914_4668` (10-30 17:09:14, wb, done) [중립]: 어떤 masked-teacher 통계가 selector×K에 걸쳐 student worst-group accuracy 순위를 예측하는지. 판정 키 없음(p값·CI 없음, Spearman만).
  - corr.self/kl_worst all 0.937 (n_all 16; K12 1.0, K29 1.0, K49 0.886); self/p_true_worst all -0.946; self/ent_worst all 0.693 (K12 -0.1)

#### register_tokens
- `analysis_register_tokens_1030_153157_efbe` (10-30 15:31:57, wb, done) [중립]: MaskedKD CLS attention 정점이 register 같은 high-norm 토큰에 떨어지는지, 제거하면 worst-group 정확도가 회복되는지. summary.json 없음(reg_*.json 별도 파일) — 판정 키 없음.

#### run_ledger
- `analysis_run_ledger_1031_035326_a927` (10-31 03:53:26, wb, done) [중립]: suffdisc run이 어느 tier/K/seed로 있는지 장부 정리(해석 방법 없음).
  - waterbirds_done_runs 97, suffdisc_done 14 (suffdisc/final 3, suffdisc/screen 11), other_agent_done 18

### 4.4 score_source_fidelity ~ window_fidelity (52개)
입력: analysis_out 작업 52개(49개 스크립트)의 meta.json·summary.json. 축약으로 가려진 값은 원본 `analysis_out/<id>/summary.json`(또는 별도 결과 파일)에서 필요한 키만 확인했다. CI 표기는 원문 그대로 [평균, 하한, 상한(, n)] 형식이다. 숫자 출처는 모두 해당 줄의 analysis id다.

#### score_source_fidelity
- `analysis_score_source_fidelity_1102_210713_e8d3` (11-02 21:07:13, aircraft, done) [중립]: K=98에서 student CLS top-K가 teacher top-K와 덜 겹치는지, teacher 마스크가 masked-teacher KL 격차를 닫는지 확인. 혼재: Jaccard는 CUB보다 낮지 않음, KL 격차는 CI>0.
  - jaccard_mean 0.43635, kl_student_mean 0.18117, kl_teacher_mean 0.0818, kl_random_mean 0.46027
  - kl_student_minus_teacher_ci [0.0707, 0.13124]; spearman_disagree_kl_student 0.2178 (ci [0.1453, 0.2903])
- `analysis_score_source_fidelity_1102_210717_e8d3` (11-02 21:07:17, cub, done) [중립]: 같은 질문의 CUB 대조. 판정 키 없음.
  - jaccard_mean 0.43209, kl_student_mean 0.0711, kl_teacher_mean 0.08714
  - kl_student_minus_teacher_ci [-0.03436, 0.00087] (0 포함, CUB에서는 격차 없음)

#### score_source_fidelity_k29students
- `analysis_score_source_fidelity_k29students_1102_212537_f655` (11-02 21:25:37, aircraft, done) [중립]: maskedkd@29 student(seed 1–3)에서 student-score 마스크가 teacher 마스크보다 KL을 더 잃는지 확인(H-A9/H-A10 대조). 혼재: K=98은 세 seed 모두 CI>0, K=29는 seed2만 CI>0.
  - k98 kl_student_minus_teacher_ci: seed1 [0.05677, 0.11151], seed2 [0.03863, 0.08679], seed3 [0.03466, 0.08035]
  - k29 kl_student_minus_teacher_ci: seed1 [-0.05964, 0.23825], seed2 [0.03014, 0.31378], seed3 [-0.24808, 0.02285]
- `analysis_score_source_fidelity_k29students_1102_212542_f655` (11-02 21:25:42, cub, done) [중립]: 같은 질문의 CUB 대조. 혼재: K=98에서는 격차 없음(예측대로), K=29에서는 seed1·2에서 CI>0(예측과 반대).
  - k98 kl_student_minus_teacher_ci: seed1 [-0.03905, -0.00327], seed2 [-0.03378, 0.00303], seed3 [-0.03781, 0.00041]
  - k29 kl_student_minus_teacher_ci: seed1 [0.03553, 0.27945], seed2 [0.03647, 0.27095], seed3 [-0.00834, 0.2195]

#### score_source_fidelity_seeds
- `analysis_score_source_fidelity_seeds_1102_211628_e7e9` (11-02 21:16:28, aircraft, done) [긍정]: Aircraft maskedkd@98 student seed 2·3에서도 seed 1처럼 student-score 마스크가 KL을 더 잃는지(H-A9) 확인.
  - seed2 kl_student_minus_teacher_ci [0.06131, 0.12715]; seed3 [0.09372, 0.16462]
  - jaccard_mean seed2 0.44485, seed3 0.41813

#### seed_ledger
- `analysis_seed_ledger_1031_054457_4e01` (10-31 05:44:57, waterbirds, done) [중립]: H-W30 재현 전에 seed 4–6을 쓴 run이 있었는지, 그 run들이 모두 보고됐는지 점검(장부 정리). 판정 키 없음.
  - waterbirds_done_runs 110; methods_with_seed_ge4 [center, maskedkd, rollout, suffdisc]
  - first_seed_ge4_submit screen_suffdisc_k12_s4_1031_040422_fa2a

#### shortcut_inherit
- `analysis_shortcut_inherit_1030_183518_f5cf` (10-30 18:35:18, waterbirds, done) [부정]: teacher 입력 selector가 WGA를 높이는 이유가 full teacher의 shortcut 오류를 고치는 것인지, 공간 다양성인지 확인.
  - 기준(note): Spearman 전부 ≥0.8이고 K=29 순서 rollout > center > priorroll. 모든 통계에서 criterion_pass false, k29_order_ok false
  - corr kl_worst all 0.941, fix_fw all 0.64, div_ent all -0.267

#### shortcut_probe
- `analysis_shortcut_probe_1030_160112_bfc0` (10-30 16:01:12, waterbirds, done) [중립]: 마지막 블록 CLS attention top-K가 mid-block top-K나 rollout보다 masked teacher에 배경(place) 정보를 더 주는지 확인. summary.json 없음, 판정 키 없음. 값은 별도 파일 probe_*.json에서 확인.
  - probe_full_final.json place_bacc: L11@29 77.6, L9@29 60.81, rollout@29 67.62 (full teacher 95.28)
  - probe_mkd49_final.json t_wga: L11@29 27.82, rollout@29 61.65

#### signal_outcome_link
- `analysis_signal_outcome_link_1102_223139_feb4` (11-02 22:31:39, cub, done) [긍정]: CUB K=29 lateroll vs maskedkd에서 이미지별 마스크 KL 이점(signal)이 student-teacher KL 이점(outcome)과 순위상관되는지, 난이도를 통제해도 그런지 확인. 판정 키는 없지만 CI 하한이 모두 >0.
  - spearman_g_o: seed1 [0.3116, 0.2336, 0.3857], seed2 [0.2538, 0.1699, 0.3311], seed3 [0.2617, 0.181, 0.3444]
  - partial_g_o_given_difficulty: seed1 [0.2264, 0.1406, 0.3128], seed2 [0.1799, 0.087, 0.2657], seed3 [0.1961, 0.1038, 0.2871]

#### signal_outcome_null
- `analysis_signal_outcome_null_1102_224035_6eb6` (11-02 22:40:35, cub, done) [중립]: 위 연결이 lateroll vs rollout에서도 성립하는지, 같은 방법·다른 seed 쌍(null)에서도 나타나는지 확인. 혼재: rollout 쌍은 대체로 CI>0이지만 null 쌍 하나도 CI>0.
  - A_rollout_vs_lateroll spearman_g_o: seed1 [0.0971, 0.0073, 0.1839], seed2 [0.1737, 0.0895, 0.2637], seed3 [0.1764, 0.0873, 0.2685]; seed1 partial [0.0822, -0.0087, 0.1696]
  - N_same_method_pairs maskedkd_s2_vs_s3 spearman_g_o [0.0951, 0.0095, 0.1797] (나머지 5개 null 쌍은 0 포함)

#### step_walltime
- `analysis_step_walltime_1102_220650_5dde` (11-02 22:06:50, cub, done) [중립]: RTX A5000 단독에서 방법·예산별 CUB step 시간을 재고, full KD 대비 비율이 GFLOPs 비율을 따르는지 확인. 판정 키 없음(checks만 있음).
  - W2_step_ratio_mk29 0.5287 vs W2_gflops_ratio_mk29 0.3037; W1_teacher_ms_mk29_over_full 0.239
  - W3_lateroll29_over_maskedkd29 1.1439; W4_maskedkd_total_ms_by_k [71.162, 78.049, 85.807, 106.098]

#### student_sufficiency
- `analysis_student_sufficiency_1030_173025_6f96` (10-30 17:30:25, waterbirds, done) [중립]: student 자신의 예측을 가장 잘 보존하는 disc(student sufficiency)가 worst group에서 고정 중앙 disc보다 masked teacher를 더 충실하게 유지하는지 확인. 판정 키 없음. student에 따라 결과가 다름.
  - cols [t_acc_mean, t_wga, kl_mean, kl_worst, …]; fixed clean/center@29 t_wga 52.63, kl_worst 0.5171
  - center12 clean/suff_disc@29 t_wga 57.89, kl_worst 0.3903; maskedkd12 clean/suff_disc@29 t_wga 47.37, kl_worst 0.5226

#### student_teacher_closeness
- `analysis_student_teacher_closeness_1102_215650_213e` (11-02 21:56:50, cub, done) [긍정]: CUB seed 1–3에서 lateroll@29 student의 KL(full teacher‖student)이 maskedkd@29·rollout@29보다 낮은지, teacher와의 근접도가 val acc를 따라가는지 확인.
  - kl_maskedkd_minus_lateroll: seed1 [0.14395, 0.1263, 0.16313], seed2 [0.18968, 0.16958, 0.20949], seed3 [0.11924, 0.10164, 0.13768]
  - kl_rollout_minus_lateroll CI 하한 seed1 0.02056 / seed2 0.03981 / seed3 0.0105; spearman_kl_vs_acc_all -0.5659 (n_students 13)

#### suff_teacher_align
- `analysis_suff_teacher_align_1031_003305_e9b8` (10-31 00:33:05, waterbirds, done) [중립]: 후보 disc의 student-sufficiency 순위가 teacher 충실도 순위를 따라가는지, suffdisc 학습으로 정렬이 커지는지(co-adaptation) 확인. 판정 키 없음.
  - table_cols [rho_all, rho_worst, top1_worst, t_kl_pick_worst, t_kl_pick_train_worst, t_wga_pick]; top-1 chance 0.04 (note)
  - suffdisc_s0_e25 rho_worst 0.2077 → suffdisc_s0_final 0.2985; center_s0_final rho_worst 0.2687

#### suffdisc_decomp
- `analysis_suffdisc_decomp_1030_202612_878c` (10-30 20:26:12, waterbirds, done) [중립]: sufficiency disc가 teacher 창을 어디로 옮기는지, 중앙 비율과 MaskedKD/rollout 토큰과의 겹침, drop-path 잡음 비중을 기술. 판정 키 없음.
  - table suffdisc_s0_final [t_acc, t_wga, kl_worst, cdist] = suffdisc [84.57, 48.12, 0.5455, 2.341], center [76.48, 41.35, 0.694, 1.29]
  - pick suffdisc_s0_final centre_frac 0.0317, train_eval_agree 0.3803; overlap suff_mkd 0.1372, suff_roll 0.2433

#### train_condition_gap
- `analysis_train_condition_gap_1030_162956_067e` (10-30 16:29:56, waterbirds, done) [중립]: 깨끗한 이미지·eval 모드 proxy가 block-9 CLS attention 순위를 잘못 매기는 이유가 학습 중 mixup/cutmix 입력과 drop-path 때문인지 확인. 판정 키 없음. mixup/cutmix에서도 L11이 rollout보다 kl_worst가 큼.
  - cols [t_wga, kl_worst, agree_worst, box_share]; mkd49_final kl_worst: clean_eval L11@49 0.6881 vs rollout@49 0.3595
  - mkd49_final mixup L11@49 0.6625 vs rollout@49 0.4058; cutmix L11@49 0.816 vs rollout@49 0.3427

#### wb_aug_targets
- `analysis_wb_aug_targets_1104_141452_e3d5` (11-04 14:14:52, waterbirds, done) [긍정]: K=29에서 증강 view(crop+flip) masked-teacher target이 깨끗한 view보다 run WGA 순위를 더 잘 맞추는지, v0의 worst-group target이 teacher_topk보다 높은지 확인.
  - verdict P1_rho_q_y_wg_aug_vs_val_wga_ge_0.5_and_gt_clean true, P2_trustfilt_minus_teacher_topk_q_y_wg_aug_ci_low_gt0 true
  - q_y_wg_aug_vs_val_wga [0.6533, 0.2404, 0.9381, 18]; trustfilt-teacher_topk:q_y_wg_aug [0.0619, 0.0382, 0.0856, 3]

#### wb_block_depth_pull
- `analysis_wb_block_depth_pull_1103_232920_8f0a` (11-03 23:29:20, waterbirds, done) [긍정]: 같은 student 안에서 단일 블록 CLS attention 선택의 landbird 쪽 끌림이 마지막 블록에만 있는지, 깊이에 따라 점진적인지 확인.
  - verdict P1_maskedkd_e25_group2_last_vs_rest_lower_gt0 true, P2_maskedkd_e25_group2_argmax_is_last true
  - R_maskedkd_e25_group2_last_vs_rest [0.1272, 0.0952, 0.1575, 133]; group2_e25_argmax_block maskedkd 11, trustmask_v1 7

#### wb_cov_adjusted_gap
- `analysis_wb_cov_adjusted_gap_1104_150123_719c` (11-04 15:01:23, waterbirds, done) [긍정]: group 2의 maskedkd@29 − maskedkd_frozen@29 q_y 격차가 teacher 근거 coverage를 같게 맞춘 뒤에도 남는지 확인.
  - verdict P1_group2_cov_adjusted_q_gap_ci_high_lt0 true, P2_group2_maskedkd_within_run_spearman_cov_q_ci_low_gt0 true
  - group2 t95 adj_q [-0.152, -0.2069, -0.097, 3], raw_q [-0.1561, -0.2173, -0.0949, 3]; spear_mk [0.1126, 0.032, 0.1931, 3]

#### wb_decomp_targets
- `analysis_wb_decomp_targets_1104_065923_a58a` (11-04 06:59:23, waterbirds, done) [중립]: seed 4–6에서 v0의 KD target이 소수 그룹에서 teacher_topk·trustfilt_attn보다 더 정확한지, run 수준 worst-group target 정확도가 WGA를 따라가는지 확인. 혼재: P1·P3 성립, P2 불성립.
  - P1_v0_minus_topk_tacc_minor group1 [0.1094, 0.0701, 0.1488, 466], group2 [0.1429, 0.0702, 0.2206, 133]; P1_holds true
  - P2_v0_minus_attn_tacc_group2 [0.0526, -0.005, 0.1128, 133], P2_holds false; P3_run_level_spearman 0.6779, P3_holds true

#### wb_feedback_cov
- `analysis_wb_feedback_cov_1104_145250_e90f` (11-04 14:52:50, waterbirds, done) [중립]: maskedkd@29 student의 마지막 블록 CLS top-29가 frozen·full·ce student보다 teacher rollout 질량을 덜 덮는지, 그 격차가 커지는지 확인. 혼재: 격차는 있지만 커지지 않음.
  - verdict P1 true, P2(growth) false, P3(group2) true, measure_sees_loop_P1_or_P3 true
  - maskedkd-frozen:cov_gall_final [-0.0052, -0.0077, -0.0027, 3]; cov_gall_final_minus_e25 [-0.0002, -0.009, 0.0085, 3]

#### wb_feedback_snapshots
- `analysis_wb_feedback_snapshots_1103_202250_390b` (11-03 20:22:50, waterbirds, done) [중립]: 학습 중(e25/e50/final) MaskedKD 토큰을 받은 masked teacher가 v1 토큰보다 소수 그룹에서 덜 정확하고 coverage가 낮은지, 격차가 커지는지 확인. 혼재: 정확도 격차만 성립.
  - verdict P1_tacc_lower_both_minor_groups true, P2_cov_lower_both_minor_groups false, P3_tacc_gap_grows_minor false
  - final mkd_minus_v1 t_acc group2 [-0.2807, -0.3534, -0.2105, 133]; masked_teacher_wga final maskedkd 0.213 vs trustmask_v1 0.4937

#### wb_filter_group_image_link
- `analysis_wb_filter_group_image_link_1105_011405_8536` (11-05 01:14:05, waterbirds, done) [중립]: group 2에서 teacher 영역 필터가 masked teacher를 틀리게 만드는 이미지(trustfilt vs lateroll)가 trustfilt student도 더 자주 틀리는 이미지인지 확인.
  - verdict P1 "uncertain"; P1_group2_contrast_dS_Gplus_minus_Gzero_pp_boot [-0.4646, -11.4745, 9.6375]
  - record all_contrast_pp_boot [3.1361, 0.5407, 5.9023]

#### wb_filter_marginal
- `analysis_wb_filter_marginal_1104_154650_cd6f` (11-04 15:46:50, waterbirds, done) [부정]: 필터가 lateroll 선택에서 제거한 토큰이 group 2에서 masked teacher q_y를 낮추는지, 필터 margin이 group 0보다 group 2에서 큰지 확인.
  - verdict P1_trustfilt_group2_dL_ci_high_lt0 false, P2_trustfilt_margin_2_minus_0_ci_low_gt0 false
  - trustfilt group2 t95 d_L [0.1278, 0.0961, 0.1596, 3]; trustfilt margin_2_minus_0 [-0.0956, -0.131, -0.0602, 3]

#### wb_filter_snapshots
- `analysis_wb_filter_snapshots_1104_155628_6d71` (11-04 15:56:28, waterbirds, done) [중립]: group 2에서 v0 student − lateroll student의 q_y 격차(lateroll 규칙)가 e25에 이미 있는지, final까지 커지는지 확인. 혼재: e25 격차는 있음(P1), "커지지 않는다"는 예측(P2)은 실패.
  - verdict P1_group2_qL_gap_e25_ci_low_gt0 true, P2_group2_qL_gap_growth_final_minus_e25_ci_contains0 false
  - e25 group2 q_L [0.0971, 0.0438, 0.1504, 3]; gap_final_minus_e25 group2 q_L [0.0778, 0.0518, 0.1037, 3]

#### wb_frozen_attention
- `analysis_wb_frozen_attention_1103_211510_4fc9` (11-03 21:15:10, waterbirds, done) [부정]: 자기 마지막 블록 CLS top-K를 받은 masked teacher가 online MaskedKD student에서 frozen step-0 selector student보다 소수 그룹(1·2) 모두에서 덜 정확한지, e25부터 그런지 확인.
  - verdict P1_final_tacc_lower_both_minor_groups false, P2_e25_tacc_lower_both_minor_groups false
  - final online_minus_frozen t_acc group1 [-0.0007, -0.0208, 0.02, 466], group2 [-0.198, -0.2607, -0.1429, 133] (group 2에서만 낮음); masked_teacher_wga final maskedkd 0.213 vs frozen 0.411

#### wb_head_refit
- `analysis_wb_head_refit_1103_215422_2d0d` (11-03 21:54:22, waterbirds, done) [긍정]: 그룹 균형 가중치로 마지막 선형층만 다시 학습(DFR)하면 방법 간 WGA 격차가 사라지는지 확인.
  - verdict P1_grp_spread_le_half_val_spread true, P2_maskedkd_largest_grp_gain true
  - spread_sd_over_methods val_wga 10.859 → grp_wga 0.989; maskedkd val_wga 38.59 → grp_wga 86.22 (grp_gain 47.62)

#### wb_head_threshold
- `analysis_wb_head_threshold_1103_220306_9e71` (11-03 22:03:06, waterbirds, done) [긍정]: 그룹 정보 없이 원래 head의 logit 차이 threshold만 옮겨도 WGA 격차가 사라지는지 확인.
  - verdict P1_thr_spread_le_half_orig_spread true, P2_maskedkd_largest_thr_gain true
  - spread_sd_over_methods orig_wga 10.857 → thr_wga 1.643; maskedkd thr_wga 71.1 (thr_gain 32.507)

#### wb_isokl_frozen_online
- `analysis_wb_isokl_frozen_online_1105_070513_3a69` (11-05 07:05:13, waterbirds, done) [부정]: 증강 view에서 group 2가 rollout@29와 같은 KL에 도달하는 데 필요한 토큰 예산이 online MaskedKD student에서 frozen student보다 큰지 확인. verdict 키는 없고, P1·P2 CI가 0을 포함.
  - P1_B2_online_minus_frozen_final_aug point 5.82, ci [-1.7484, 12.9669] (B_online 52.39, B_frozen 46.57)
  - P2_B2_online_minus_frozen_e25_aug point 4.33, ci [-4.8063, 17.9314]

#### wb_isokl_group_budget
- `analysis_wb_isokl_group_budget_1105_063034_c1a0` (11-05 06:30:34, waterbirds, error) [중립]: MaskedKD 규칙이 rollout@29와 같은 KL을 내려면 소수 그룹 이미지에서 토큰이 더 필요한지 확인하려 함. 오류: `KeyError: 'val_group_acc_last'`.
- `analysis_wb_isokl_group_budget_1105_063238_cf23` (11-05 06:32:38, waterbirds, done) [긍정]: 같은 질문의 재실행.
  - P1_iso_budget_g2_minus_g3_aug_full point 16.7, ci [4.5411, 45.8877] (B_a 48.03, B_b 31.33)
  - P2_iso_budget_g1_minus_g0_aug_full point 11.74, ci [6.6577, 16.6099]

#### wb_isokl_group_snapshots
- `analysis_wb_isokl_group_snapshots_1105_065201_d016` (11-05 06:52:01, waterbirds, done) [부정]: 소수−다수 그룹(landbird) 예산 격차가 MaskedKD@29 student와 Full-KD student에서 e25부터 final까지 커지는지 확인. verdict 키는 없음. 점추정은 음수이고 CI는 0을 포함.
  - P1_mk29_gap_g1_minus_g0_final_minus_e25_aug point -5.07, ci [-10.5284, 0.7138] (gap 19.39 → 14.32)
  - P2_full_gap_g1_minus_g0_final_minus_e25_aug point -2.14, ci [-7.9625, 3.0067]; record_P1_minus_P2 -2.93, ci [-10.13, 5.5595]

#### wb_kd_pull
- `analysis_wb_kd_pull_1103_213452_8fe8` (11-03 21:34:52, waterbirds, done) [부정]: e25 student에서 소수 그룹 KD pull p_T^mask(y) − p_S(y)가 15개 run의 최종 WGA 순위를 맞추는지 확인.
  - verdict P1_rho_25_minor_pull_vs_wga_ge_0.5 false, P2_trustfilt_highest_25_minor_pull false (R_highest: trustmask_v1)
  - rho 25_minor_pull_vs_wga [-0.4679, -0.6179, 0.0, 15]

#### wb_kept_set_shape
- `analysis_wb_kept_set_shape_1103_223942_aae1` (11-03 22:39:42, waterbirds, done) [중립]: group 2에서 teacher rollout top-K와의 Jaccard가 coverage보다 masked-teacher 정답률을 더 잘 설명하는지, online student에서 더 낮은지 확인. 혼재.
  - verdict P1_group2_jac_online_lower true, P2_group2_spearman_jac_gt_cov false
  - online_minus_frozen jac group2 [-0.0128, -0.0216, -0.0036, 133]; group2_pooled_spearman jac_minus_cov [-0.0228, -0.0936, 0.0568]

#### wb_method_targets
- `analysis_wb_method_targets_1103_210529_5746` (11-03 21:05:29, waterbirds, done) [부정]: 방법별 masked-teacher KD target의 그룹별 품질이 5개 방법의 student WGA 순위와 같은지 확인. trustfilt가 teacher_topk보다 WGA에서 앞서는 이유가 더 정확한 target인지 student 주의와의 근접인지도 함께 봄.
  - verdict P1_spearman_masked_teacher_wga_vs_student_wga 0.3, P1_holds_rho_ge_0.9 false
  - P2_trustfilt_minus_topk_tacc_minor group2 [0.1404, 0.0652, 0.218, 133], P2_holds_not_more_correct_both_minor false (예측과 달리 trustfilt target이 더 정확)

#### wb_mkd_group_image_link
- `analysis_wb_mkd_group_image_link_1105_010444_b6a5` (11-05 01:04:44, waterbirds, done) [중립]: group 2에서 maskedkd 마스크가 masked teacher를 틀리게 만드는 이미지가 maskedkd student도 더 자주 틀리는 이미지인지 확인.
  - verdict P1 "uncertain"; P1_group2_contrast_dS_Gplus_minus_Gzero_pp_boot [10.67, -1.4013, 23.6508]
  - record all_contrast_pp_boot [11.4324, 7.4403, 15.7192]; pearson_dT_dS_all_boot [0.2617, 0.1805, 0.3398]

#### wb_own_attention_rank
- `analysis_wb_own_attention_rank_1103_212511_cb38` (11-03 21:25:11, waterbirds, done) [긍정]: 학습된 student 자기 마지막 블록 CLS top-K를 받은 masked teacher의 worst-group 정확도가 run들의 WGA 순위를 맞추는지 확인.
  - verdict P1_rho_t_acc_worst_vs_wga_ge_0.5 true, P2_maskedkd_lowest_t_acc_worst true
  - rho t_acc_worst_vs_wga [0.5143, 0.0688, 0.8378, 21]; maskedkd를 빼면 [0.2281, -0.3045, 0.6656, 18]

#### wb_pull_growth
- `analysis_wb_pull_growth_1103_230949_88eb` (11-03 23:09:49, waterbirds, done) [중립]: online 전용 MaskedKD 토큰의 landbird 끌림이 e25에서 final로 가며 커지는지 확인. 혼재: e25 끌림은 있지만 커지지 않음.
  - verdict P1_at_least_3_of_4 false (P1_groups_land_growth_lower_gt0 [1]), P2_group2_land_e25_lower_gt0 true
  - R_pooled_land_growth [-0.0039, -0.0149, 0.0074, 1199]; growth land group2 [-0.0586, -0.0939, -0.0248, 133]

#### wb_rule_vs_student
- `analysis_wb_rule_vs_student_1103_231927_bae0` (11-03 23:19:27, waterbirds, done) [긍정]: 같은 student 안에서 마지막 블록 CLS 선택이 rollout(6..11) 선택보다 masked teacher를 landbird 쪽으로 끄는지, maskedkd·trustmask_v1 student 모두에서 그런지 확인.
  - verdict P1_maskedkd_e25_group2_land_lower_gt0 true, P2_v1_e25_group2_land_lower_gt0 true
  - R_maskedkd_e25_group2 [0.2364, 0.1919, 0.2779, 133]; R_v1_e25_group2 [0.1504, 0.1064, 0.1946, 133]

#### wb_runlevel_fidelity
- `analysis_wb_runlevel_fidelity_1105_012428_a188` (11-05 01:24:28, waterbirds, done) [부정]: 각 run 규칙·student에서 masked teacher의 full teacher 충실도(KL)가 18개 run의 WGA·acc 순위를 맞추는지 확인.
  - verdict P1 "uncertain", P2 "negative"
  - P1_spearman_kl_wga_runs [0.1352, 0.6776, 0.3254]; P2_spearman_kl_acc_runs [-0.4737, 0.0266, 0.9744] ([rho, p_lower, p_upper])

#### wb_selector_position
- `analysis_wb_selector_position_1104_153811_20e4` (11-04 15:38:11, waterbirds, done) [중립]: group 2에서 남긴 토큰의 평균 중심 거리가 run WGA 순위를 맞추는지, v0가 maskedkd보다 더 중앙 토큰을 남기는지 확인. 혼재.
  - verdict P1_rho_dist_2_vs_val_wga_ci_high_lt0 false, P2_trustfilt_minus_maskedkd_dist_2_ci_high_lt0 true
  - rho dist_2_vs_val_wga [-0.3106, -0.6966, 0.2632, 18]; trustfilt-maskedkd:dist_2 [-0.0936, -0.1398, -0.0474, 3]

#### wb_self_confirm
- `analysis_wb_self_confirm_1103_225942_0b94` (11-03 22:59:42, waterbirds, done) [중립]: online 전용 MaskedKD 토큰이 masked teacher를 online student 자신의 예측 쪽으로 미는지, group 2 피해가 student가 틀린 곳에 몰리는지 확인. 혼재.
  - verdict P1_all_conf_O_lower_gt0 true, P2_group2_dpt_wrong_minus_right_upper_lt0 false
  - all conf_O [0.0693, 0.0579, 0.0804, 1199]; group2_dpt_wrong_vs_right diff [0.0481, -0.0212, 0.1188]

#### wb_student_closeness
- `analysis_wb_student_closeness_1105_024018_47b0` (11-05 02:40:18, waterbirds, done) [중립]: trustfilt student가 worst group에서 Full KD student보다 full teacher에 더 가까운지 확인. 아니라면 worst-group 이득이 teacher 모방이 아니라는 뜻. 혼재: P1 positive, P2 negative.
  - P1_trustfilt_minus_full_student_kl_g2_seed_t [0.0364, 0.0294, 0.0434, [0.0345, 0.0397, 0.0352]] (trustfilt가 teacher에서 더 멂)
  - P2_trustfilt_minus_maskedkd_student_kl_g2_seed_t [-0.1567, -0.2104, -0.1031, …]; record P1_boot_g2 [0.0364, -0.0037, 0.074]

#### wb_student_place_probe
- `analysis_wb_student_place_probe_1103_214434_3809` (11-03 21:44:34, waterbirds, done) [부정]: 학습된 student 특징 속 클래스 내 place 정보가 run WGA와 반대 순위인지 확인.
  - verdict P1_rho_place_bacc_vs_wga_le_-0.5 false, P2_maskedkd_highest_place_bacc false (R_highest: teacher_topk)
  - rho place_bacc_vs_wga [-0.1805, -0.5182, 0.2598, 21]

#### wb_swap_marginal
- `analysis_wb_swap_marginal_1104_151017_a32a` (11-04 15:10:17, waterbirds, done) [중립]: group 2에서 online student만 남긴 토큰은 q_y를 낮추고 frozen student만 남긴 토큰은 q_y를 높이는지 확인. 혼재.
  - verdict P1_group2_dM_ci_high_lt0 true, P2_group2_dF_ci_low_gt0 false
  - group2 t95 d_M [-0.1441, -0.157, -0.1313, 3], d_F [0.012, -0.0403, 0.0643, 3]

#### wb_swap_position
- `analysis_wb_swap_position_1104_151937_1606` (11-04 15:19:37, waterbirds, done) [긍정]: group 2에서 online 전용 토큰이 frozen 전용 토큰보다 중심에서 먼지, 멀수록 marginal q_y가 낮은지 확인.
  - verdict P1_group2_dist_diff_ci_low_gt0 true, P2_group2_rho_ci_high_lt0 true
  - group2 t95 dist_MnF_minus_FnM [0.1354, 0.0698, 0.2011, 3]; rho_dist_MnF_dM [-0.2014, -0.327, -0.0759, 3]

#### wb_target_prior
- `analysis_wb_target_prior_1103_221139_759f` (11-03 22:11:39, waterbirds, done) [긍정]: e25 masked-teacher target의 평균 waterbird 확률이 최종 student의 waterbird 확률·logit offset 순위를 맞추는지 확인.
  - verdict P1_rho_qT25_vs_qS_ge_0.5 true, P2_maskedkd_lowest_qT25 true
  - rho qT_25_vs_qS [0.8821, 0.65, 0.9786, 15]; qT_25_vs_wga [0.7036, 0.3857, 0.8643, 15]; maskedkd qT_25 0.1978

#### wb_teacher_error_rescue
- `analysis_wb_teacher_error_rescue_1105_025031_4d23` (11-05 02:50:31, waterbirds, done) [부정]: trustfilt의 masked teacher가 lateroll보다 full teacher의 오답과 더 자주 어긋나고(rescue), 정답과는 어긋나지 않는지(harm 없음) 확인. verdict 키는 없음. rescue CI는 0을 포함하고 harm이 더 큼.
  - P1_trustfilt_minus_lateroll_rescue mean 5.907, ci [-3.699, 15.514]
  - P2_trustfilt_minus_lateroll_harm mean 9.077, ci [8.739, 9.416]

#### wb_token_swap
- `analysis_wb_token_swap_1103_224939_ca8c` (11-03 22:49:39, waterbirds, done) [긍정]: group 2에서 online vs frozen MaskedKD kept set의 p(y) 하락이 online 전용 토큰의 해로운 추가 때문인지, 빠진 frozen 전용 토큰 때문인지 확인.
  - verdict P1_group2_DO_minus_DF_upper_lt0 true, P2_group2_O_minus_I_upper_lt0 true
  - contrasts group2 DO_minus_DF [-0.1852, -0.2229, -0.1516, 133], O_minus_I [-0.1441, -0.1762, -0.1099, 133]; R_group2_F_minus_I [0.012, -0.0158, 0.0424, 133]

#### wb_v1_weight_prior
- `analysis_wb_v1_weight_prior_1103_222054_e137` (11-03 22:20:54, waterbirds, done) [부정]: trustmask_v1의 coverage 가중치가 waterbird 이미지에 KD 가중을 더 줘서 가중 target에 waterbird 질량이 더 실리는지 확인.
  - verdict P1_v1_r25_ci_lo_gt_1_all_seeds false, P2_v1_qTw25_seedmean_ge_0.231 false
  - trustmask_v1 r_25 0.992, qTw_25 0.2051 (qT_25 0.2083)

#### wb_v1_weight_trust
- `analysis_wb_v1_weight_trust_1103_223000_7c97` (11-03 22:30:00, waterbirds, done) [중립]: trustmask_v1 가중치가 target이 틀린 이미지에 KD 가중을 덜 주는지 확인. 혼재.
  - verdict P1_v1_rho25_ci_lo_gt_0_all_seeds true, P2_v1_dacc_m25_seedmean_gt_0 false
  - trustmask_v1 rho_25 0.0957, dacc_m_25 -0.0036

#### window_fidelity
- `analysis_window_fidelity_1030_165418_e276` (10-30 16:54:18, waterbirds, done) [중립]: student attention 중심점이나 peak에 둔 작은 창이 고정 중앙 창보다 worst group에서 masked teacher를 더 정확하게 유지하는지 확인(clean과 off-centre crop). 판정 키 없음.
  - cols [t_acc_mean, t_wga, kl_mean, kl_worst, shift]; fixed clean/center@29 t_wga 52.63, crop/center@29 t_wga 47.37
  - maskedkd49_final clean/win_rollout_cent@29 t_wga 56.39, clean/top_rollout@29 61.65; crop/win_rollout_cent@29 51.13, crop/top_rollout@29 48.12

## 5. selectors/*.py — 에이전트가 만든 선택기 29개

출처: 각 파일의 `META` 딕셔너리(괄호 안 줄 번호 = META 시작 줄). harness 내장 기준선은 `harness/baselines.py` L185–187의 BUILTIN(full, maskedkd, random, grid, center, rollout, teacher_topk, rand_alloc, dynkd, rand_dyn, sal_ratio, kd_sched, ent_weight)이며, 같은 K에서 주장을 하려면 CLAIM_REFS(maskedkd, rollout, tome, grid, center, random)를 모두 이겨야 한다(`harness/config.py` L223). method·paper·why 열은 META 원문(영어)을 그대로 옮겼다. "run 수"는 runs/*/metrics.json 의 method 값으로 센 것이다(6절). "역할"이 비어 있으면 후보 방법이다. [중립]

| selector (META 줄) | method | paper | why (META 원문) | parent | 역할 | run 수 (데이터셋) |
|---|---|---|---|---|---|---|
| `adaroll` (L17) | attention rollout (CLS row over all student blocks) with entropy-adaptive per-image budget | Abnar & Zuidema ACL 2020 (attention rollout); Meng et al. CVPR 2022 AdaViT / Yin et al. CVPR 2022 A-ViT (input-adaptive token counts) | a fixed K cuts off the object on images where the student's evidence is spread and wastes tokens on background where it is concentrated; spending the same mean budget by spread keeps the teacher whole where it is most likely to lose the object | rollout | 후보 방법 | 1 (waterbirds) |
| `align_dyn` (L15) | student attention rollout vs cached teacher attention rollout, per-image rank agreement | Abnar & Zuidema ACL 2020 (attention rollout); Li et al. EMNLP 2021 (Dynamic KD, sample-level teacher use) | an image where the student attends to different evidence than the teacher is where the teacher's soft label carries what the student lacks, so it gets the whole teacher (H-C22 interpretability primary) | rand_dyn | 후보 방법 | 4 (cub) |
| `attnwin` (L19) | attention maps used for weakly-supervised object localisation (centroid of CLS attention / attention rollout), not for per-token ranking | Abnar & Zuidema, Quantifying Attention Flow in Transformers, ACL 2020; Gao et al., TS-CAM, ICCV 2021 | a masked teacher needs a compact contiguous region to stay close to its full prediction; the student's attention says where the object is, so the region is centred there | center | 이전 설정 초안(PROPOSALS.md L12) | 0 (—) |
| `conceptcov` (L19) | Deep Feature Factorization (NMF concept maps of intermediate features) with budgeted concept coverage | Collins, Achanta & Susstrunk, Deep Feature Factorization for Concept Discovery, ECCV 2018 | the teacher should see every part/concept the student represents in the image once, instead of many tokens of the one concept that dominates the last block's attention | none | 후보 방법 | 1 (waterbirds) |
| `gradattn` (L12) | gradient-weighted attention (Grad-SAM / last layer of Generic Attention Explainability) | Chefer, Gur & Wolf ICCV 2021; Hao et al. AAAI 2021 (attention attribution) | keeps tokens whose attention actually moves the student's own decision, not just where it looks | maskedkd | 이전 설정 초안(PROPOSALS.md L12) | 0 (—) |
| `gradrep` (L12) | ablation of gradient-weighted attention rollout: non-MaskedKD tokens replaced by random patches | Chefer, Gur & Wolf CVPR 2021 (relevance rule); Hooker et al. NeurIPS 2019 (replacement control) | tests whether gradroll's gain comes from the tokens it keeps that last-block CLS attention does not | gradroll | 대조(절제), 제안 방법 아님 | 1 (waterbirds) |
| `gradroll` (L13) | gradient-weighted attention rollout (Generic Attention-model Explainability relevance rule) | Chefer, Gur & Wolf CVPR 2021 (Transformer Interpretability Beyond Attention Visualization) / ICCV 2021 | rollout keeps every token the student looks at, background included; weighting each layer's attention by its gradient on the student's own decision keeps only tokens that support the class evidence | rollout | 후보 방법 | 5 (waterbirds) |
| `jitdisc` (L15) | ablation of student-sufficiency disc placement: the disc shift is random instead of sufficiency-chosen | DeYoung et al. ACL 2020 (ERASER sufficiency); Hooker et al. NeurIPS 2019 (replacement control) | tests whether suffdisc's gain comes from the sufficiency signal or only from moving the disc | suffdisc | 대조(절제), 제안 방법 아님 | 4 (waterbirds) |
| `kdhist_dyn` (L12) | per-image KD loss history (last observed KL to the whole teacher), no attribution | Li et al. EMNLP 2021 (Dynamic KD, sample-level teacher use); loss-based sample selection (e.g. OHEM) | an image whose student was far from the teacher last time is where the teacher's soft label still carries most the student has not learned, so it gets the whole teacher (H-C22 non-interp primary) | rand_dyn | 후보 방법 | 4 (cub) |
| `lateroll` (L14) | attention rollout (CLS row) over the student's blocks 6..11 only | Abnar & Zuidema ACL 2020 (attention rollout); Chefer et al. CVPR 2021 (relevance from late layers) | on CUB the late-half rollout keeps the masked teacher's target probability better than full rollout or last-block attention at the same K (H-C2b), so the teacher's soft label for the student changes less | rollout | 후보 방법 | 37 (aircraft, cub, cub_lt, waterbirds) |
| `layerroll` (L25) | attention rollout (CLS row) over a chosen subset of the student's blocks | Abnar & Zuidema ACL 2020 (attention rollout); Lee et al. ICLR 2023 (surgical fine-tuning: which block matters depends on the type of distribution shift) | if the block that a distribution shift lives in gives the least reliable attention, the teacher should get the tokens ranked by the other blocks; the block set is the experimental variable | none | 공통 틀(새 방법 아님) | 0 (—) |
| `maskedkd_frozen` (L16) | MaskedKD's last-block CLS attention top-K, computed by a frozen snapshot of the initial student instead of the student being trained | Son et al. ECCV 2024 (MaskedKD); Arazo et al. IJCNN 2020 (confirmation bias in self-training) | separates two explanations of MaskedKD's minority-group loss at low K: the pretrained student's attention is already biased (frozen loses too) vs the loop student->mask->teacher->student amplifies the bias during training (only online loses) | maskedkd | 진단(게이트 3 고리 검사) | 6 (cub_lt, waterbirds) |
| `midattn` (L16) | layer-wise CLS attention probing (where a ViT reads object evidence vs global/register tokens) | Darcet, Oquab, Mairal & Bojanowski, Vision Transformers Need Registers, ICLR 2024; Abnar & Zuidema ACL 2020 (attention as explanation) | mid-depth CLS attention still points at object patches; the last block's peaks include register-like background tokens that leave the masked teacher on the background shortcut | none | 후보 방법 | 2 (waterbirds) |
| `mix_dyn` (L12) | MaskedKD top-K (last student block CLS attention) for most images + whole teacher for random images | Son et al. 2023 (MaskedKD); Li et al. EMNLP 2021 (Dynamic KD, all-or-nothing teacher use) | rand_dyn wins at small budgets and maskedkd at large ones; half of each asks whether the two gains (a few clean whole-teacher labels, plus coverage of every image) add up at the same teacher cost | rand_dyn | 진단(주장 대상 아님, PROPOSALS.md L571) | 6 (cub) |
| `mk_halfkd` (L12) | MaskedKD top-K (last student block CLS attention) with kd_weight 0.5 on every image | Son et al. 2023 (MaskedKD); diagnostic control for H-C25 rand_dyn | separates KD-weight dilution from per-image coverage as the reason all-or-nothing rand_dyn@98 stays at CE level while maskedkd@98 reaches Full | maskedkd | 대조(KD 가중 절제) | 4 (cub) |
| `priorroll` (L22) | attention rollout (CLS row over all student blocks) with a Gaussian spatial prior | Abnar & Zuidema ACL 2020 (attention rollout); Sagawa et al. ICLR 2020 (worst-group evaluation) | a compact on-object region keeps the masked teacher faithful on the minority groups at small K, while the rollout signal moves the kept set toward the object when it is off-centre | rollout | 후보 방법 | 4 (waterbirds) |
| `sinkfree` (L15) | last-block CLS attention (MaskedKD) with high-norm artifact tokens (per-image median+3MAD of the block-10 token norms) excluded | Darcet et al. ICLR 2024 (Vision Transformers Need Registers: high-norm artifact tokens); Son et al. ECCV 2024 (MaskedKD) | the student's high-norm tokens absorb last-block CLS attention but are not informative inputs for the teacher; skipping them keeps the masked teacher's soft label closer to the full one (H-C10) | maskedkd | 후보 방법 | 3 (cub) |
| `suffdisc` (L20) | keep-only sufficiency faithfulness of a token subset (ERASER sufficiency / RISE insertion), evaluated on the student to place the teacher's input window | DeYoung et al. ACL 2020 (ERASER); Petsiuk, Das & Saenko BMVC 2018 (RISE); Hooker et al. NeurIPS 2019 (ROAR) | the teacher is most faithful on the minority groups when it sees one compact region on the object; the region where the student's own prediction is sufficient is a label-free estimate of where that is | center | 후보 방법 | 20 (waterbirds) |
| `suffstride` (L18) | keep-only sufficiency faithfulness of a token subset (ERASER sufficiency / RISE insertion), evaluated on the student on a strided set of disc positions to place the teacher's input window | DeYoung et al. ACL 2020 (ERASER); Petsiuk, Das & Saenko BMVC 2018 (RISE); Hooker et al. NeurIPS 2019 (ROAR) | suffdisc's gain is large at the same K but its 25-candidate search costs ~1.5x maskedkd; a coarser grid over the same range tests whether the gain needs the full search | suffdisc | 후보 방법 | 1 (waterbirds) |
| `toknorm` (L12) | token-norm analysis of transformer residual streams (high-norm tokens carry global information) | Darcet, Oquab, Mairal & Bojanowski, Vision Transformers Need Registers, ICLR 2024; Kobayashi et al., Attention is Not Only a Weight, EMNLP 2020 | high-norm student tokens are where the student stores image-level information, so a teacher fed those tokens stays closest to its full-input prediction (analysis_signal_fidelity_1030_014040_eb3d) | none | 이전 설정 초안(PROPOSALS.md L12) | 0 (—) |
| `trustfilt` (L18) | teacher attention rollout (cached) as an allowed region + student late-block attention rollout inside it | Abnar & Zuidema ACL 2020 (attention rollout); Son et al. ECCV 2024 (MaskedKD, teacher-picked tokens worse) | tokens the student attends to that the teacher also uses as evidence keep the masked teacher's soft label (H-C14) while still following the student, unlike teacher top-K which ignores what the student looks at | lateroll | 후보 방법 | 30 (aircraft, cub, cub_lt, waterbirds) |
| `trustfilt_attn` (L14) | cached teacher rollout top ceil(1.5K) as the allowed region; MaskedKD's last-block CLS attention picks the K tokens inside it | Son et al. ECCV 2024 (MaskedKD); Abnar & Zuidema ACL 2020 (attention rollout, cached teacher map) | separates the two parts of trustfilt (teacher region vs late-block rollout picker): which one keeps the masked teacher from confirming the student's shortcut on the minority groups | trustfilt | trustfilt 분해(H-A69) | 6 (cub_lt, waterbirds) |
| `trustfilt_pure` (L14) | intersection of the cached teacher rollout top-K and the student's late-block (6..11) attention rollout top-K, no widening, no padding (at least one token) | Abnar & Zuidema ACL 2020 (attention rollout); Son et al. ECCV 2024 (MaskedKD) | tokens both the teacher uses as evidence and the student attends to; dropping the rest cuts the teacher's cost below MaskedKD@K and tests whether the robustness of trustfilt survives with fewer tokens | trustfilt | trustfilt 분해(H-A70) | 6 (cub_lt, waterbirds) |
| `trustmask_v1` (L16) | student late-block attention rollout picks the K teacher tokens; the cached teacher rollout's mass inside them weights the image's KD term (mean 1) | Abnar & Zuidema ACL 2020 (attention rollout); Son et al. ECCV 2024 (MaskedKD); Hooker et al. NeurIPS 2019 (keep-only faithfulness) | H-A26: the teacher-map filter lowers masked-teacher fidelity; H-A27: teacher-map coverage of the kept tokens predicts per image how faithful the masked teacher is, so it can down-weight unfaithful targets | trustfilt | 후보 방법 | 18 (aircraft, cub, cub_lt, waterbirds) |
| `trustmask_v1m` (L9) | MaskedKD picks (last-block CLS attention top-K); the cached teacher rollout's mass inside them weights the image's KD term (mean 1) | Son et al. ECCV 2024 (MaskedKD); Abnar & Zuidema ACL 2020 (attention rollout, cached teacher map) | v1 beat MaskedKD on both CUB and Aircraft on average but changed both the picks and the KD weight; this isolates the weight as a plug-in part on top of MaskedKD | maskedkd | 후보 방법 | 0 (—) |
| `trustmask_v1s` (L12) | v1 (late-block attention rollout picks, cached teacher-map coverage as KD weight) with the weights randomly permuted across the batch | Abnar & Zuidema ACL 2020 (attention rollout); Son et al. ECCV 2024 (MaskedKD) | control: separates the per-image trust signal in v1 from the regularising effect of uneven KD weights | trustmask_v1 | 대조(가중치 섞기) | 0 (—) |
| `trustmask_v2` (L19) | v1 (late-block attention rollout picks, cached teacher-map coverage as KD weight) with graded per-image token counts from the cached teacher map's effective token count (batch thirds 2/3, 1, 4/3 of K) | Abnar & Zuidema ACL 2020 (attention rollout); Son et al. ECCV 2024 (MaskedKD); human TrustMask note 2026-10-28 ('how many?') | an image whose teacher evidence is concentrated keeps it with fewer tokens; a spread one loses it at a fixed K, so moving tokens from concentrated to spread images should keep the masked teacher's target closer to the full teacher at the same mean cost | trustmask_v1 | 후보 방법 | 5 (aircraft, cub) |
| `trustmask_v2r` (L12) | v1 (late-block attention rollout picks, cached teacher-map coverage as KD weight) with graded per-image token counts assigned at random (batch thirds 2/3, 1, 4/3 of K) | Abnar & Zuidema ACL 2020 (attention rollout); Son et al. ECCV 2024 (MaskedKD) | control: separates the effect of the teacher-map concentration signal in v2 from the effect of giving images different token counts at all | trustmask_v1 | 대조(무작위 토큰 수) | 3 (cub) |

- runs/에 학습 run이 하나도 없는 selector: attnwin, gradattn, toknorm(이전 설정의 초안), layerroll(공통 틀), trustmask_v1m, trustmask_v1s. 제출 후 실패·취소된 job은 runs/에 남지 않았을 수 있다(queue/는 읽지 않음). [중립]
- parent 계보: rollout → lateroll → trustfilt → trustmask_v1 → (v1s, v2, v2r); trustfilt → (trustfilt_attn, trustfilt_pure); maskedkd → (gradattn, sinkfree, mk_halfkd, maskedkd_frozen, trustmask_v1m); center → (attnwin, suffdisc → suffstride, jitdisc); rand_dyn → (align_dyn, kdhist_dyn, mix_dyn); rollout → (adaroll, gradroll → gradrep, priorroll); parent none: conceptcov, layerroll, midattn, toknorm.

## 6. runs/ — 학습 run 집계 (metrics.json 519개)

출처: `runs/<run id>/metrics.json` 의 dataset·method·keep(K)·seed·tier·status·epochs·val_acc_last·val_wga_last. 날짜는 run id 끝의 MMDD_HHMMSS 표기를 그대로 옮겼다. [중립]

- 전체 519개, status: {'done': 519} → metrics.json이 있는 run은 모두 done이다. 실패·취소된 job은 runs/에 남지 않았을 수 있으며 queue/ 는 이 문서에서 읽지 않았다.
- 데이터셋: {'aircraft': 66, 'caltech256': 3, 'cub': 212, 'cub_lt': 43, 'waterbirds': 195}
- tier: {'final': 268, 'screen': 239, 'smoke': 12}; epochs: {100: 504, 20: 3, 1: 12} (smoke 12개 = 1 epoch; caltech256 final 3개 = 20 epoch: caltech256_final_ce_k0_s1_1103_123120_2db8, caltech256_final_full_k196_s1_1103_123120_d6de, caltech256_final_maskedkd_k98_s1_1103_123120_9e43)
- 날짜 범위: 1030_120229 (smoke_ce_k0_s0_1030_120229_3554) ~ 1104_113600 (cub_lt_final_trustfilt_k20_s3_1104_113600_d7c8). 11-05에 시작한 학습 run은 없다(11-05는 분석 작업만, 4절).
- 날짜별 run 수: 10-30: 85, 10-31: 115, 11-01: 90, 11-02: 76, 11-03: 110, 11-04: 43
- 날짜 × 데이터셋:

| 날짜 | aircraft | caltech256 | cub | cub_lt | waterbirds |
|---|---|---|---|---|---|
| 10-30 | 0 | 0 | 3 | 0 | 82 |
| 10-31 | 0 | 0 | 53 | 0 | 62 |
| 11-01 | 0 | 0 | 90 | 0 | 0 |
| 11-02 | 27 | 0 | 49 | 0 | 0 |
| 11-03 | 39 | 3 | 17 | 24 | 27 |
| 11-04 | 0 | 0 | 0 | 19 | 24 |

### 6.1 데이터셋 × method × tier × status 표

K·seed·정확도 범위는 참고용(최솟값–최댓값, val_acc_last / val_wga_last 원값을 소수 둘째 자리로 표시). Waterbirds run id에는 데이터셋 접두어가 없다(예: screen_maskedkd_k49_s0_1030_135953_3e16). cub_lt의 주 지표(val tail 정확도)와 Waterbirds 그룹별 정확도는 metrics.json에 따로 있으나 이 표에는 넣지 않았다(3절 RESULTS 정리 참고). oracle은 harness의 ANALYSIS_ONLY(주장에 쓰지 않음, `harness/config.py` L212).

| dataset | method | tier | status | n | K | seeds | val_acc_last 범위 | val_wga_last 범위 |
|---|---|---|---|---|---|---|---|---|
| aircraft | ce | final | done | 3 | 0 | 1,2,3 | 66.00–66.86 | — |
| aircraft | ent_weight | final | done | 3 | 29 | 1,2,3 | 64.86–67.71 | — |
| aircraft | full | final | done | 3 | 196 | 1,2,3 | 67.43–68.43 | — |
| aircraft | lateroll | final | done | 3 | 29 | 1,2,3 | 64.29–67.71 | — |
| aircraft | maskedkd | final | done | 12 | 12,29,49,98 | 1,2,3 | 62.43–68.43 | — |
| aircraft | oracle | final | done | 1 | 12 | 1 | 63.71–63.71 | — |
| aircraft | random | final | done | 9 | 12,29,49 | 1,2,3 | 61.86–66.57 | — |
| aircraft | rollout | final | done | 9 | 12,29,49 | 1,2,3 | 62.29–68.71 | — |
| aircraft | teacher_topk | final | done | 3 | 29 | 1,2,3 | 64.57–66.29 | — |
| aircraft | tome | final | done | 6 | 12,29 | 1,2,3 | 64.86–66.57 | — |
| aircraft | trustfilt | final | done | 6 | 12,29 | 1,2,3 | 62.29–66.43 | — |
| aircraft | trustmask_v1 | final | done | 6 | 12,29 | 1,2,3 | 63.00–67.86 | — |
| aircraft | trustmask_v2 | final | done | 2 | 29 | 1,2 | 66.00–67.71 | — |
| caltech256 | ce | final | done | 1 | 0 | 1 | 83.31–83.31 | — |
| caltech256 | full | final | done | 1 | 196 | 1 | 84.35–84.35 | — |
| caltech256 | maskedkd | final | done | 1 | 98 | 1 | 83.81–83.81 | — |
| cub | align_dyn | screen | done | 3 | 12 | 0,4,5 | 80.17–80.83 | — |
| cub | align_dyn | smoke | done | 1 | 12 | 0 | 0.20–0.20 | — |
| cub | ce | final | done | 3 | 0 | 1,2,3 | 80.83–81.83 | — |
| cub | ce | screen | done | 8 | 0 | 0,4,5,6,7 | 77.67–82.50 | — |
| cub | center | final | done | 9 | 12,29,49 | 1,2,3 | 76.00–80.33 | — |
| cub | center | screen | done | 7 | 12,29,49 | 0,4,5 | 76.00–80.83 | — |
| cub | dynkd | screen | done | 6 | 12,29 | 0,4,5 | 79.83–81.50 | — |
| cub | full | final | done | 3 | 196 | 1,2,3 | 79.83–82.83 | — |
| cub | full | screen | done | 5 | 196 | 0,4,5,6,7 | 82.00–82.33 | — |
| cub | grid | final | done | 9 | 12,29,49 | 1,2,3 | 74.67–78.50 | — |
| cub | grid | screen | done | 3 | 12,29,49 | 0 | 74.33–77.33 | — |
| cub | kdhist_dyn | screen | done | 3 | 12 | 0,4,5 | 79.83–80.83 | — |
| cub | kdhist_dyn | smoke | done | 1 | 12 | 0 | 0.00–0.00 | — |
| cub | lateroll | final | done | 9 | 12,29,49 | 1,2,3 | 78.67–82.33 | — |
| cub | lateroll | screen | done | 13 | 12,20,29,49,98 | 0,4,5 | 78.33–82.83 | — |
| cub | maskedkd | final | done | 10 | 12,29,49,98 | 1,2,3 | 78.00–83.50 | — |
| cub | maskedkd | screen | done | 17 | 12,20,29,49,98 | 0,4,5,6,7 | 76.00–84.67 | — |
| cub | mix_dyn | screen | done | 6 | 29,98 | 0,4,5 | 78.00–82.00 | — |
| cub | mk_halfkd | screen | done | 3 | 98 | 0,4,5 | 81.33–82.67 | — |
| cub | mk_halfkd | smoke | done | 1 | 98 | 0 | 0.20–0.20 | — |
| cub | oracle | screen | done | 1 | 12 | 0 | 76.33–76.33 | — |
| cub | rand_alloc | final | done | 3 | 29 | 1,2,3 | 80.00–81.33 | — |
| cub | rand_dyn | screen | done | 16 | 12,29,49,98 | 0,4,5,6,7 | 79.50–81.83 | — |
| cub | random | final | done | 9 | 12,29,49 | 1,2,3 | 74.67–78.83 | — |
| cub | random | screen | done | 4 | 12,20,29,49 | 0 | 73.33–78.83 | — |
| cub | rollout | final | done | 9 | 12,29,49 | 1,2,3 | 77.67–83.00 | — |
| cub | rollout | screen | done | 13 | 12,20,29,49,98 | 0,4,5 | 77.67–82.00 | — |
| cub | sinkfree | screen | done | 3 | 12,29,49 | 0 | 77.50–80.83 | — |
| cub | teacher_topk | screen | done | 3 | 29 | 0,4,5 | 78.83–80.67 | — |
| cub | tome | final | done | 9 | 12,29,49 | 1,2,3 | 78.67–80.67 | — |
| cub | tome | screen | done | 7 | 12,29,49 | 0,4,5 | 78.17–81.00 | — |
| cub | trustfilt | final | done | 3 | 29 | 1,2,3 | 80.67–81.17 | — |
| cub | trustfilt | screen | done | 3 | 29 | 0,4,5 | 80.83–81.83 | — |
| cub | trustmask_v1 | final | done | 3 | 29 | 1,2,3 | 81.00–81.50 | — |
| cub | trustmask_v2 | final | done | 3 | 29 | 1,2,3 | 80.33–82.17 | — |
| cub | trustmask_v2r | final | done | 3 | 29 | 1,2,3 | 79.33–82.50 | — |
| cub_lt | ce | final | done | 3 | 0 | 1,2,3 | 58.33–61.17 | 36.00–41.67 |
| cub_lt | center | final | done | 1 | 29 | 1 | 61.83–61.83 | 43.33–43.33 |
| cub_lt | full | final | done | 3 | 196 | 1,2,3 | 62.33–65.33 | 44.00–49.33 |
| cub_lt | grid | final | done | 2 | 29 | 1,2 | 54.50–58.00 | 33.00–38.00 |
| cub_lt | lateroll | final | done | 3 | 29 | 1,2,3 | 64.33–66.33 | 48.33–51.67 |
| cub_lt | maskedkd | final | done | 3 | 29 | 1,2,3 | 61.83–62.83 | 44.00–44.00 |
| cub_lt | maskedkd_frozen | final | done | 3 | 29 | 1,2,3 | 60.33–61.83 | 40.67–43.33 |
| cub_lt | random | final | done | 1 | 29 | 1 | 55.83–55.83 | 36.00–36.00 |
| cub_lt | rollout | final | done | 3 | 29 | 1,2,3 | 63.67–65.17 | 47.33–49.67 |
| cub_lt | teacher_topk | final | done | 3 | 29 | 1,2,3 | 61.67–64.50 | 43.00–48.00 |
| cub_lt | tome | final | done | 3 | 29 | 1,2,3 | 54.17–54.83 | 28.33–30.00 |
| cub_lt | trustfilt | final | done | 6 | 20,29 | 1,2,3 | 60.83–66.83 | 42.00–50.33 |
| cub_lt | trustfilt_attn | final | done | 3 | 29 | 1,2,3 | 62.33–65.17 | 44.33–50.00 |
| cub_lt | trustfilt_pure | final | done | 3 | 29 | 1,2,3 | 60.17–63.67 | 39.00–46.67 |
| cub_lt | trustmask_v1 | final | done | 3 | 29 | 1,2,3 | 64.67–67.50 | 48.67–52.33 |
| waterbirds | adaroll | screen | done | 1 | 49 | 0 | 90.08–90.08 | 63.91–63.91 |
| waterbirds | ce | final | done | 3 | 0 | 1,2,3 | 89.16–90.16 | 67.67–69.17 |
| waterbirds | ce | screen | done | 3 | 0 | 0,1,2 | 88.66–90.08 | 64.66–68.42 |
| waterbirds | ce | smoke | done | 1 | 0 | 0 | 62.60–62.60 | 1.04–1.04 |
| waterbirds | center | final | done | 3 | 12 | 1,2,3 | 88.32–89.16 | 51.88–54.89 |
| waterbirds | center | screen | done | 15 | 12,29,49 | 0,1,2,3,4,5,6 | 87.99–90.91 | 49.62–69.92 |
| waterbirds | center | smoke | done | 1 | 49 | 0 | 54.60–54.60 | 17.71–17.71 |
| waterbirds | conceptcov | screen | done | 1 | 12 | 0 | 81.82–81.82 | 27.07–27.07 |
| waterbirds | full | final | done | 3 | 196 | 1,2,3 | 90.58–91.58 | 66.92–67.67 |
| waterbirds | full | screen | done | 6 | 196 | 0,1,2,4,5,6 | 89.99–91.16 | 61.65–71.43 |
| waterbirds | full | smoke | done | 1 | 196 | 0 | 53.20–53.20 | 25.00–25.00 |
| waterbirds | gradrep | screen | done | 1 | 12 | 0 | 87.99–87.99 | 54.89–54.89 |
| waterbirds | gradroll | final | done | 3 | 12 | 1,2,3 | 87.57–88.41 | 51.88–63.16 |
| waterbirds | gradroll | screen | done | 2 | 12,29 | 0 | 88.16–89.49 | 60.90–63.91 |
| waterbirds | grid | final | done | 3 | 12 | 1,2,3 | 82.15–83.74 | 35.34–35.34 |
| waterbirds | grid | screen | done | 6 | 12,29,49 | 0,4,5,6 | 81.65–85.07 | 34.59–36.84 |
| waterbirds | grid | smoke | done | 1 | 49 | 0 | 53.40–53.40 | 18.75–18.75 |
| waterbirds | jitdisc | screen | done | 4 | 12 | 0,1,2,3 | 88.16–89.41 | 52.63–56.39 |
| waterbirds | lateroll | final | done | 6 | 12,29 | 1,2,3 | 88.07–90.99 | 43.61–65.41 |
| waterbirds | lateroll | screen | done | 3 | 29 | 4,5,6 | 90.33–91.33 | 60.15–62.41 |
| waterbirds | maskedkd | final | done | 9 | 12,29,98 | 1,2,3 | 84.15–90.91 | 21.05–66.92 |
| waterbirds | maskedkd | screen | done | 12 | 12,29,49,98 | 0,1,2,4,5,6 | 84.49–91.24 | 18.80–65.41 |
| waterbirds | maskedkd | smoke | done | 1 | 49 | 0 | 54.20–54.20 | 21.88–21.88 |
| waterbirds | maskedkd_frozen | final | done | 3 | 29 | 1,2,3 | 88.49–89.66 | 58.65–63.91 |
| waterbirds | midattn | screen | done | 2 | 12,49 | 0 | 87.66–89.91 | 30.08–57.89 |
| waterbirds | oracle | final | done | 1 | 12 | 1 | 88.24–88.24 | 52.63–52.63 |
| waterbirds | oracle | screen | done | 1 | 12 | 0 | 87.49–87.49 | 50.38–50.38 |
| waterbirds | oracle | smoke | done | 1 | 49 | 0 | 54.60–54.60 | 21.88–21.88 |
| waterbirds | priorroll | screen | done | 4 | 12,29 | 0,1 | 88.74–89.82 | 53.38–60.90 |
| waterbirds | random | final | done | 4 | 12,29 | 1,2,3 | 81.57–84.57 | 30.83–39.10 |
| waterbirds | random | screen | done | 6 | 12,29,49 | 0,4,5,6 | 82.49–85.82 | 27.82–36.09 |
| waterbirds | random | smoke | done | 1 | 49 | 0 | 53.00–53.00 | 21.88–21.88 |
| waterbirds | rollout | final | done | 6 | 12,29 | 1,2,3 | 86.99–89.99 | 48.87–63.91 |
| waterbirds | rollout | screen | done | 9 | 12,29,49 | 0,1,2,3,4,5,6 | 87.16–89.82 | 45.11–65.41 |
| waterbirds | rollout | smoke | done | 1 | 49 | 0 | 54.60–54.60 | 26.04–26.04 |
| waterbirds | suffdisc | final | done | 3 | 12 | 1,2,3 | 89.16–90.08 | 60.90–65.41 |
| waterbirds | suffdisc | screen | done | 17 | 12,29,49 | 0,1,2,3,4,5,6 | 88.57–91.74 | 55.64–71.43 |
| waterbirds | suffstride | screen | done | 1 | 12 | 0 | 89.24–89.24 | 60.90–60.90 |
| waterbirds | teacher_topk | final | done | 6 | 12,29 | 1,2,3 | 88.41–89.91 | 54.89–64.66 |
| waterbirds | teacher_topk | screen | done | 3 | 29 | 4,5,6 | 89.41–90.58 | 60.90–65.41 |
| waterbirds | tome | final | done | 6 | 12,29 | 1,2,3 | 89.66–90.91 | 48.87–54.89 |
| waterbirds | tome | screen | done | 6 | 12,29,49 | 0,4,5,6 | 88.99–90.58 | 48.12–51.88 |
| waterbirds | tome | smoke | done | 1 | 49 | 0 | 55.00–55.00 | 21.88–21.88 |
| waterbirds | trustfilt | final | done | 6 | 12,29 | 1,2,3 | 89.57–91.49 | 61.65–73.68 |
| waterbirds | trustfilt | screen | done | 6 | 20,29 | 4,5,6 | 90.16–91.16 | 66.92–69.92 |
| waterbirds | trustfilt_attn | screen | done | 3 | 29 | 4,5,6 | 89.74–90.66 | 65.41–66.92 |
| waterbirds | trustfilt_pure | screen | done | 3 | 29 | 4,5,6 | 89.49–90.16 | 63.91–65.41 |
| waterbirds | trustmask_v1 | final | done | 6 | 12,29 | 1,2,3 | 87.41–91.33 | 39.85–64.66 |

### 6.2 데이터셋 × tier 합계

| dataset | final | screen | smoke | 합계 |
|---|---|---|---|---|
| aircraft | 66 | 0 | 0 | 66 |
| caltech256 | 3 | 0 | 0 | 3 |
| cub | 85 | 124 | 3 | 212 |
| cub_lt | 43 | 0 | 0 | 43 |
| waterbirds | 71 | 115 | 9 | 195 |

## 7. 이 문서의 범위와 읽지 않은 것

- 읽은 것: PROPOSALS.md L1–L1945 전부(Codex 절 6곳 제외), RESULTS.md L1–L383 전부, analysis_out 231개 작업의 meta.json 전부와 summary.json(축약본 + 가려진 키는 원본에서 확인), selectors/*.py 29개의 META, runs/*/metrics.json 519개, analysis/*.py 이름 대조(221개)와 출력 없는 4개의 머리 문서.
- 읽지 않은 것: PROGRESS.md·QUEUE.md·AUDIT.md·RESULTS_TABLE.md(다른 문서 담당), DAILY.md, queue/·state/·archive/(object_window·signal_fidelity 확인용 grep 외), runs/의 log.txt·stdout.txt, analysis_out의 stdout.txt·students.json(오류 원인 확인 외), corrected/·quick/·surgical/(루프 뒤 작업).
- PROPOSALS 안의 가설 id 271개는 모두 2절에 블록이 있다(id 목록 대조, 누락·중복 없음).
- 원문 자체의 정정 기록: H-A68 결과가 H-A69 제출 줄(PROPOSALS.md L1134)에 붙어 있고 L1135가 정정; H-A179 결과가 H-A181 뒤(L1724–1725)에 놓임; H-A103 근거의 "+2.78"은 잘못 옮긴 값(L1298); H-A194 제출 라운드 458과 결과 줄 라운드 459 불일치(L1848–1849); cub_lateroll_refs v1의 CI는 bootstrap 버그로 무효(L264). 게이트 1은 등록 문구가 test WGA였으나 val WGA로 판정(L987).
