# 02. 10월 레포 실패 기록 (aim-lab-test-4, -5, -6, -777)

작성 기준: 2026-12-01, GitHub `jeehoo0507/<repo>`를 클론해서 커밋·문서·결과 파일을 직접 읽음.
- 시간은 한국 시간(KST). 커밋 시간이 UTC(+0000)로 찍힌 것은 KST로 바꿔 적고 원래 값을 괄호에 둠.
- 숫자는 모두 레포 파일에서 옮겼다. 출처는 `파일 경로` 또는 커밋 해시로 표시. 기록에 없으면 "기록 없음".
- 내 해석은 "(추정)"으로 표시. 기록에 적힌 이유는 "기록:"으로 표시.
- 클론 위치: `/private/tmp/claude-501/-Users-choejihu-R2E/ecf8bc29-2e9c-449a-9a5d-e26ab3e7db08/scratchpad/repos/` (aim-lab-test-5는 브랜치별 worktree `a5-cv2` = `origin/results-cv2`, `a5-wga` = `origin/wga-collapse`도 만듦).

전체 흐름 한 줄 요약:
COCO-10 scratch에서 KD가 CE를 못 이김(test-4, 9월 실험 2 + 9/30 Stage 1) → 데이터·teacher·student 설정을 통째로 바꿔 CUB/Waterbirds에서 KD > CE 확보, MaskedKD 15%에서 Waterbirds WGA −18.5 발견(test-5, 10/3~10/5) → 해결책 후보들(TAM, tam_r, ImageNet-100, MMR, 다충실도 보정 test-6, 원인분석 test-777, wga-collapse 재현·원인분석)이 대부분 코드만 있고 결과가 레포에 없음.

---

## A. aim-lab-test-4 (브랜치 `stage1-ls-gate`)

### A-0. 기간과 성격
- 레포 전체 커밋: 2026-09-22 02:17 (`51f8fcc`) ~ 2026-10-03 01:45 (`169ba72`), 49개, 브랜치 1개(`stage1-ls-gate`).
- **주의: 앞쪽 커밋(9/22~9/24, `51f8fcc`~`8ebf7af`)은 `aim-lab-test-2`의 main 이력을 그대로 가져온 것**이다. README L160: "이 브랜치는 `aim-lab-test-2`의 `8ebf7af`를 기준으로 한 COCO-10 teacher LS 제거 실험이다." 즉 test-4 고유 작업은 9/30 Stage 1과 10/3 Stage 1b이고, 그 앞은 "실험 2(COCO)" 기록이다. aim-lab-test-2를 따로 정리하는 문서가 있으면 A-1과 겹칠 수 있음.
- 작성 주체: 9/22~9/24 커밋 작성자 `cjh`(서버에서 결과 push), 9/30 이후 커밋은 모두 트레일러 `Agent: Codex`(ChatGPT Codex 에이전트). 프로토콜 원문은 사용자가 작성(`docs/STAGE1_PROTOCOL.md`: "이 문서가 이번 작업의 유일한 기준이다").
- GPU: NVIDIA RTX A5000 24GB (`reports/benchmark/latest.json`의 `hardware.name`). 실험 2는 `/home/kebap/...` 서버, Stage 1은 `tako-server`(`~/Documents/aim-lab-test-4`) (README L77, CHANGELOG 2026-09-30).

### A-1. [상속된 기록] 실험 2 — COCO-10 자연 이미지 MaskedKD (2026-09-22 ~ 09-24)

**목적/가설** (`docs/EXPERIMENT_2.md`, README "MaskedKD 실험 2"):
- "Student-guided masking에 의한 teacher 정보 제한이 일시적인 curriculum을 넘어 학습 후반에도 남는지, 이를 바꾸는 방법이 student의 오류 교정과 일반화 성능까지 개선하는지 검증한다."
- Primary contrast: Low-score Rescue 10 vs MaskedKD의 test macro accuracy.

**설정**:
- 데이터: COCO 2017에서 주석 category가 한 종류인 이미지만 고른 10클래스(giraffe, airplane, clock, zebra, train, bird, elephant, toilet, cow, bear). train 6,000(클래스당 600) / val 1,000 / probe 200(val 안) / test = val2017 잔여(최대 533). 전체 7,533장 (`reports/20260923_152152_732466/dataset_manifest.json`).
- 증강: 전체 이미지 224 resize + 좌우 flip만 (random crop 없음).
- Teacher: DeiT-S ImageNet pretrained → 30 epoch fine-tune, seed마다 1개. LS 0.1 (student와 같은 loss 사용 — 뒤에 이게 문제로 밝혀짐).
- Student: DeiT-Ti, scratch / ImageNet pretrained 각각 100 epoch. AdamW wd 0.05, micro-batch 32 × accum 4, scratch LR 5e-4, pretrained LR 5e-5, LS 0.1, α 0.5, τ 1, teacher 98/196 패치.
- 7방법 × 2초기화 × 3시드 = student 42개 + teacher 3개. 방법: CE, Full KD, Random Mask, MaskedKD(`student`), Random Rescue 10, FG Rescue 10(segmentation oracle), Low-score Rescue 10.
- 지표: macro accuracy (best val checkpoint와 last 둘 다), probe 기반 BSR/FMR, teacher KL, 오류 교정 시점.

**결과 (test macro accuracy, 3 seed 평균; `reports/20260923_152152_732466/analysis/test_results.csv`에서 직접 평균 계산)**:

| 초기화 | 방법 | last (%) | best (%) |
|---|---|---|---|
| scratch | CE | 59.69 | 57.76 |
| scratch | Full KD | 59.03 | 58.40 |
| scratch | Random | 59.72 | 59.65 |
| scratch | MaskedKD | 59.95 | 59.82 |
| scratch | Random Rescue 10 | 60.77 | 59.17 |
| scratch | FG Rescue 10 | 59.51 | 59.88 |
| scratch | Low-score Rescue 10 | 58.80 | 59.44 |
| imagenet | CE | 97.05 | 96.85 |
| imagenet | Full KD | 96.93 | 96.63 |
| imagenet | MaskedKD | 96.80 | 96.92 |
| imagenet | Low-score Rescue 10 | 97.30 | 96.75 |
| imagenet | Random | 97.20 | 96.92 |

- 방법 간 차이가 seed 간 차이보다 작음. 예: scratch Full KD last seed별 57.73 / 62.03 / 57.32. paired 95% t 구간 대부분 0을 포함 (`analysis/paired_seed_differences.csv`, 매 행 "exploratory paired t interval; n=3 insufficient for strong claims"). 유일하게 0을 안 포함하는 것: imagenet last Random − MaskedKD +0.40pp [0.03, 0.77].
- Teacher(DeiT-S) test macro: seed0 98.11 / seed1 98.56 / seed2 98.19 (best) (`seed_*/teacher/test_metrics.json`). teacher 98% vs scratch student 60% → 격차가 매우 큼.
- **실패: scratch에서 Full KD가 CE보다 좋지 않음** (last 59.03 vs 59.69). 이것이 다음 Stage 1의 출발점. ImageNet 초기화는 97% 근처 천장이라 방법 차이가 안 보임 (중립).

**후속 탐색 실험 (모두 seed 0, 단일 seed, 탐색용)**:
1. Random 10→0 anneal vs MaskedKD (`reports/20260923_092556_192697/analysis/comparison.md`): scratch test last 59.30 vs 59.07, imagenet 96.20 vs 96.36. 문서 스스로 "Seed 0 is a pilot; the existing test set has already been examined." → 차이 없음(중립).
2. Random/Full → MaskedKD 전환 4종 (`reports/20260923_152152_732466/analysis/switch_grid_seed_0_scratch.md`): test last 기준 MaskedKD 대비 random_to_student_20 −0.24, random_to_student_50 +0.87, full_to_student_20 +0.29, full_to_student_50 +0.14pp. Full KD 자체는 −1.33pp. 문서: "exploratory single-seed comparison on a previously inspected test set." → 결론 없음.
3. 100-epoch 적응형 마스킹 파일럿 (`reports/20260924_013417_876331/analysis/quick_comparison.csv`, `gate_history.csv`): val probe 200장으로 10 epoch마다 Random10과 후보 마스크를 비교해 두 번 연속 유리하면 전환.
   - scratch adaptive_random_to_low_10: 70 epoch 뒤 전환, last macro 61.29% (MaskedKD 대비 +2.22pp, Random10 대비 +1.57pp). 단일 seed.
   - scratch adaptive_random_to_student: **한 번도 전환 안 됨** (gate가 100 epoch 내내 False) → 결과가 Random Rescue 10과 똑같은 59.72%.
   - imagenet: random_to_low 50 epoch 전환 96.87%(+0.51), random_to_student 50 epoch 전환 96.66%(+0.30).
   - 문서(`docs/ADAPTIVE_100_QUICK.md`): "The test set has already been inspected, so even a seed-0 gain is exploratory." 재현(seed 1, 2) 기록 없음.
4. 200-epoch 적응형 파일럿 (`docs/ADAPTIVE_200.md`, 커밋 `62b1e7e`): 코드만, 결과 export 없음 → 기록 없음.
5. `random_to_student_10`, `random_rescue_to_student_20` (`docs/RANDOM_TO_MASKED_PILOT.md`): 결과 기록 없음.

**실험 2 버그·인프라 문제** (커밋 메시지):
- `65e55be` "fix: avoid nested dataloader workers" — 병렬 학습 시 DataLoader worker 중첩 문제. 이후 병렬 실행은 `num_workers=0`(각 프로세스가 직접 이미지 읽음).
- `3e64f6b` "fix: cache pretrained weights before parallel run" — 병렬 시작 때 가중치 다운로드 충돌(추정).
- `c48f5c2` "fix(kd): read legacy baseline mask history".
- README: "이전 코드의 배치 크기 기반 LR 배율을 제거했다." (이전 레포에서는 LR이 batch 크기로 다시 스케일되고 있었다는 뜻)
- **데이터 로딩 병목**: A5000 단독 실행 벤치에서 teacher·CE·Full·Random·MaskedKD 모두 약 152 img/s로 같음 (teacher 151.7, ce 152.6, full 152.1, random 154.4, student 154.3; `reports/benchmark/latest.json`, 측정 2026-09-22 13:16 KST). 모델 크기·마스킹과 무관하게 속도가 같다는 것은 GPU가 아니라 이미지 읽기·전처리가 병목이라는 뜻(추정, 숫자는 기록). 그래서 MaskedKD의 teacher 연산 절감이 실제 시간 절감으로 안 나타나는 환경이었다(추정).
- 방법론 문제: 탐색 실험을 하는 동안 test set을 이미 여러 번 봄 (위 1~3의 문서 문구). 단일 seed 결과로 다음 실험 설계를 결정.

### A-2. Stage 1 — teacher label smoothing 제거 게이트 (2026-09-30)

**목적/가설** (`docs/STAGE1_PROTOCOL.md`, 사용자 작성):
- 기록: "실험 1·2에서는 teacher도 student용 `label_smoothing=0.1`로 학습됐다 (`coco_kd/train.py` L49의 `distillation_loss`를 teacher도 사용). teacher가 학습셋에서 LS 손실 하한까지 수렴해서(train loss 0.5019, 하한 0.5003), teacher 출력이 LS 라벨과 거의 같아졌고 그 결과 Full KD ≈ CE가 됐다."
- 가설: teacher의 LS를 없애면 COCO-10 scratch에서 KD가 CE보다 확실히 좋아진다. 마스킹 비교는 안 함.
- 테스트 4번이 이 실패 모드를 문서화: "T = 1이고 teacher 확률이 LS 라벨(ε = 0.1)과 같으면, student logits에 대한 KD gradient가 LS-CE gradient와 같다."

**설정**: 실험 2와 동일 데이터(manifest SHA `ffbd7a44…`), 증강 resize+flip, student DeiT-Ti scratch 100 epoch, peak LR 5e-4, student LS 0.1, α 0.5; teacher DeiT-S ImageNet init 30 epoch LR 5e-5. seed 0. workers 0, threads 2, student 5개 병렬, teacher 2개 병렬. 지표 = val macro accuracy 91–100 epoch 평균 (test는 안 봄). 판정: KD − CE ≥ 1.5pp면 seed 0 통과 → seed 1 확인(≥1.0pp).

**실행과 결과** (`reports/stage1/SUMMARY.md`, `reports/stage1/decision.json`, 커밋 `c5a826d` 2026-09-30 22:30):

teacher 출력 점검 (train은 학습 증강 1회):

| teacher | split | acc % | KL to LS (nats) | nontarget entropy T=1 | T=4 | gate |
|---|---|---|---|---|---|---|
| T_LS0 | train | 100.00 | 0.092566 | 0.963456 | 0.997683 | PASS |
| T_LS0 | val | 98.00 | 0.179356 | 0.908407 | 0.990198 | report only |
| T_LS01 | train | 100.00 | 0.000582 | 0.998353 | 0.999898 | PASS |
| T_LS01 | val | 98.50 | 0.056892 | 0.979897 | 0.998909 | report only |
| T_LS01_best | val | 98.60 | 0.058031 | 0.979610 | 0.998886 | report only |

→ LS를 빼면 teacher 출력이 LS 라벨과 달라지는 것은 확인(T_LS0 KL 0.0926 vs T_LS01 0.0006). 이 부분은 의도대로 됨.

student (seed 0, val macro 91–100 평균):

| run | val % | Δ CE (pp) |
|---|---|---|
| R1_ce | 60.78 | 0 |
| R2_full_LS01best_T1 | 58.91 | −1.87 |
| LS01_T4 | 57.87 | −2.91 |
| LS0_T1 | 59.92 | −0.86 |
| LS0_T4 | 60.21 | −0.57 |

- **판정: STOP_SEED0.** 가장 좋은 후보 LS0_T4도 CE보다 −0.57pp ("seed 0 KD − CE ≥1.5 pp: FAIL", `delta_pp: -0.5700000000000003`). seed 1은 실행 안 함(NOT_RUN).
- **실패 내용: teacher LS를 제거해도 COCO-10 scratch DeiT-Ti에서 KD는 CE를 못 이김.** "teacher LS 0.1이 KD≈CE의 원인"이라는 가설은 이 조건에서 지지되지 않음. LS를 빼면 −1.87 → −0.57/−0.86으로 덜 나빠지긴 했지만 여전히 CE 이하.
- 회귀 확인은 통과: R1_ce 60.78, R2 58.91로 실험 2 seed 0 값(CE 60.78, Full KD 58.91)과 소수 넷째 자리까지 같음, 초기 checksum `543d4714…` 일치. (추정) 같은 GPU 종류·같은 seed·결정적 코드라 새로 학습한 T_LS01 best로도 실험 2 teacher와 같은 결과가 나온 것으로 보임. R2가 "원래 teacher와 동일한 파일 재현은 아님"이라고 문서가 명시.
- 과적합 단서: 모든 student의 epoch 100 train accuracy 99.5~99.8%, val 57.8~60.8% (`reports/stage1/seed_0/*/history.json`). 6,000장 scratch ViT라 student 쪽이 데이터가 부족한 상황(추정). 기록 문서에는 이 해석이 없음. SUMMARY 해석: "위 결정은 사전 고정된 임계값만 적용한 결과이며, 미실행 항목의 성능은 추정하지 않는다."
- 메모리의 "scratch DeiT-Ti on small data gave KD ≤ CE", "teacher LS 0.1 broke KD" 둘 다 이 레포 기록과 맞음. 단 "LS 0.1이 KD를 망가뜨렸다"는 원인 가설이었고, LS를 빼는 것만으로는 KD > CE가 되지 않았다는 것이 이 레포의 결과.

**Stage 1 중 인프라·설정 문제** (CHANGELOG, QUESTIONS):
- 사용자가 처음 지정한 서버 자산(`/home/kebap/.../coco_single`, 실험 2 teacher `best.pt`)이 tako-server에 없음. 기록: "서버에 실험 2 데이터와 teacher가 없으며 과거 teacher 파일은 재현할 수 없다는 사용자 지시." → 데이터를 클론 안에 새로 준비, R2를 `R2_full_old_T1`에서 `R2_full_LS01best_T1`(새 T_LS01 best.pt)로 바꿈, 과거 teacher SHA `4a18ddc1…` 검사 제거.
- 경로 오류로 학습 시작 전에 종료된 적 있음 (`docs/STAGE1_RUNBOOK.md` "기존 클론의 경로 오류에서 갱신": "이전 `/home/kebap/...` 파일 부재로 학습 시작 전에 종료한 경우").
- 로그가 안 나오는 문제: teacher 진행이 launcher 로그에 안 찍히고, 첫 epoch 끝날 때까지 출력 없음. README: "`num_workers=0`이므로 CPU의 이미지 읽기·전처리를 기다리며 GPU 사용률이 떨어질 수 있지만, 사용률 변동만으로 정상 진행이라고 확정할 수는 없다." (데이터 로딩 병목이 여기서도 다시 나타남.) 커밋 `eb5eaf2`, `f90eae1`, `ab586cc`는 전부 이 안내 수정.
- 결과 업로드 git 문제: `4e27753`, `275b336` "fix: push reports already committed" (커밋은 됐는데 push 안 된 상태 처리).
- 학습 1 epoch 시간: student 약 86–88 s/epoch (train만), 검증 포함 98–100 s (`history.json`의 `seconds`, `epoch_seconds_with_probe`), 5개 병렬.

### A-3. Stage 1b — 증강(RRC / mixup) 게이트 (2026-10-03, 실행 안 됨)

- 목적: 같은 증강 CE 대비 KD가 +1.5pp 이상인지를 flip / RRC / RRC+mixup에서 확인 (`QUESTIONS.md` "Stage 1b 사전 계획", `README` 상단). 7개 run: `ce_flip`, `LS0_T4_flip`, `ce_rrc`, `LS0_T1_rrc`, `LS0_T4_rrc`, `ce_rrc_mix`, `LS0_T4_rrc_mix`.
- 결과: `reports/stage1b/SUMMARY.md` "Execution: **WAIT_RUNS**", 모든 run NOT_RUN, "No Stage 1b GPU results yet." → **결과 없음 (미완)**.
- 구현 중 실패: `bash setup_stage1b.sh test`에서 70 passed 후 flip 회귀 테스트 1개 실패. 기록: "macOS CPU에서 원본이 생성한 값은 `1284dcfa…`이며 서버 기준 `543d4714…`와 달랐다." "플랫폼별 초기화 차이가 의심되나 아직 확정하지 않았다." → 사용자 승인 후 Mac 비교와 서버 비교를 분리(`QUESTIONS.md` "플랫폼별 검증 분리 승인"). 최종 로컬 테스트 97 passed (`reports/stage1b/tests.json`).
- 마지막 커밋 `169ba72` "feat: support Stage 1b on a fresh server" — 기존 자산 없는 새 서버에서 teacher부터 다시 학습하도록 바꿈. 서버 이동 이유는 기록 없음.

### A-4. 왜 다음 레포(test-5)로 넘어갔나
- test-4 안에 넘어간 이유를 적은 문서는 없음 (기록 없음).
- test-5 `docs/maskedkd_settings.md`의 "Stage 0 채택 설정" 표에 적힌 이유가 사실상 test-4 실패 정리:
  - Student 초기화를 pretrained로: "소규모 데이터에서 scratch student는 KD/CE 모두 성능이 낮고, 이전 실험의 실패 요인 제거를 위해 teacher·student 모두 pretrained로 통일"
  - Teacher LS 0: "이전 실험의 KD≈CE 원인. teacher 출력의 오답 클래스 정보가 smoothing으로 균일해지는 것을 막음"
  - Teacher mixup 끔: "이전 실패: teacher 출력이 label smoothing에 의해 평탄화"
- 또 test-5 Stage 0의 이름이 "KD > CE 환경 확보"이고, 에이전트가 Codex → Claude로 바뀜. Stage 1b(같은 COCO-10에서 증강만 바꿔보기)를 실행하지 않고, 데이터셋(CUB/Waterbirds)·teacher(DeiT-B)·student(pretrained DeiT-Ti)·증강(MaskedKD 기본값)을 한꺼번에 바꾼 것(추정: COCO-10 scratch에서 KD > CE를 만드는 것 자체를 포기).

### A-5. 미완/결과 없음
- Stage 1 seed 1 (조건부라 실행 안 됨).
- Stage 1b 7개 run 전부.
- 실험 2의 200-epoch 적응형, random_to_student_10, random_rescue_to_student_20.
- 실험 2 문서 8절 "후속 시간대 개입"(MaskedKD epoch 50에서 분기) — 문서: "현재 기본42회에 포함되지 않으며, 저장만으로 해당 인과 실험을 수행했다고 주장하지 않는다." 실행 기록 없음.

### A-6. 전체 작업 기록 (실패 외 모든 실험·설정·도구·계획)

**시간순 커밋 요약 (KST)**
- 09-22 02:17 `51f8fcc` COCO 마스킹 실험 파이프라인 추가 → 02:40 `7ac112a` GPU 동시 실행 수 벤치·선택 → 03:13 `7f59d06` 체크포인트 저장량 축소 → 12:38 `0d6f4d4`/13:14 `a0c7e4f` A5000 벤치 결과 → 12:43 `a73ccee` 3 seed 동시 벤치 → 12:55 `ac0df6f` student 조건 병렬화 → 13:21 `65e55be` 중첩 DataLoader 회피 → 14:47 `3e64f6b` 병렬 전 가중치 캐시.
- 09-23 00:52 `28e6b41` 학습 중 interim validation export → 01:01 `d22c1ce`, 12:35 `d453d64` interim 결과 2회 → 12:50 `5b184ff` 실험 2 export (`reports/20260923_035027_040693`, 42 student + teacher 3) → 14:56 `3f2dbe6` Random 10→0 anneal → 15:28~20:00 attention map 그림(`4d750e4`, `7e6dd2b`, `b5e84c4`, `7d8c6a5`, `206fae0`) → 18:26 `7234988` anneal export → 20:26~20:49 Full→Masked / Random→Masked 파일럿, 4개 병렬(`7bcc6a0`, `c37c1d1`, `c4d0d3b`).
- 09-24 00:22 `b1145e5` switch export (`reports/20260923_152152_732466`, student 46 run) → 00:53 `11bf156` switch attention map → 01:54 `62b1e7e` 200-epoch 적응형(코드만) → 02:09 `06a8e55` 100-epoch 빠른 적응형 → 10:34 `278d435` 적응형 export (`reports/20260924_013417_876331`) → 10:55 `7034a65` held-out test attention 그림 → 11:03 `c48f5c2` → 11:04 `8ebf7af` "test".
- 09-30 09:05~22:59 Stage 1 (Codex, 13 커밋), 10-03 00:54~01:45 Stage 1b (3 커밋).

**실험 2 추가 결과 (중립)**
- 수렴 속도 (`analysis/convergence.csv`, 기준 val macro 80% 3 epoch 연속): ImageNet 초기화는 모든 방법이 epoch 2에 도달. scratch는 모든 방법·seed가 100 epoch 안에 80% 도달 못 함.
- 오류 교정 (`analysis/error_correction.csv`, scratch, epoch 0에 teacher 정답·student 오답이던 probe 이미지 177–180장 중 끝까지 교정된 비율, seed 0/1/2): CE 78.8/76.3/78.9%, Full KD 82.1/75.1/77.8%, MaskedKD 72.6/74.6/77.2%, Random 76.0/79.1/79.4%, Low-score 77.7/78.5/78.3%, Random Rescue 77.7/75.7/77.2%, FG Rescue 80.4/75.7/77.8%. MaskedKD가 세 seed 모두 가장 낮은 편이지만 차이는 seed 변동과 비슷함(추정).
- 데이터 QC 설계: dHash 거리 ≤4 근접 중복 제거, 픽셀 해시 중복 제거, split seed 20260922 고정, probe 200장 모든 seed 동일 (`docs/EXPERIMENT_2.md`).

**실험 2 도구·인프라**
- `setup.sh check|prepare|benchmark|pilot|run|evaluate|export|anneal|anneal-export`: uv lockfile 기반 Python 3.11, torch 2.5.1 CUDA 12.4.
- 벤치: teacher + 7방법을 warmup 2 + 측정 8 update로 측정하고, 2~7개 병렬 시 전체 완료 시간이 10% 이상 줄어드는 가장 빠른 작업 수를 권장 (`--jobs auto`, 24시간 이내 같은 설정 벤치만 사용).
- 재개: `last.pt` 매 epoch 원자적 교체, 완료 시 final weights로 축소. MaskedKD만 epoch 50 전체 상태(`resume_050.pt`) 보존. 완료 체크포인트 약 3.8GB 예상, 출력 경고 기준 10GB.
- 저장: 매 epoch validation 전체 logits, probe 200장 attention·선택 인덱스·teacher full/raw/actual logits, 0/10/25/50/75/100 epoch에 6가지 마스크 × 5회 counterfactual.
- `coco_kd.interim --push`: 학습 중 중간 결과 GitHub 업로드.
- `scripts/plot_attention_maps.py`: bird 클래스 등 고정 probe ID 순으로 attention 지도 (결과로 예시를 고르지 않게 설계). 결과 그림 `reports/attention_maps/*.png`.
- 로컬 검증 (`VALIDATION.md`, 2026-09-22 macOS CPU): pytest 25 passed, 공식 MaskedKD 대비 logits·attention·gradient 일치, 재개 동등성, 마스크 불변식. 서버 CUDA 검증은 당시 미완으로 명시.

**Stage 1 / 1b 도구·결정**
- 코드 변경 범위를 사용자가 고정: `teacher_label_smoothing` 필수 필드, `teacher_checkpoint` + SHA-256 기록, `scripts/check_teacher_outputs.py`, `scripts/plan_stage1.py`(역할별 config 감사표 `reports/stage1/CONFIG_AUDIT.md`).
- 사전 질문 Q1–Q6과 사용자 답 (`QUESTIONS.md`): Q3 KL 판정은 train 1회 평균에만, Q5 Probe 끔, Q6 동률이면 T=1, teacher 2개·student 5개 병렬, OOM이면 멈춤.
- 테스트: 서버(tako, torch 2.5.1+cu124) 70 passed (`reports/stage1/tests.json`); Stage 1b 로컬 97 passed (`reports/stage1b/tests.json`).
- 사용된 teacher 파일 SHA: T_LS0 last `6e31acca…`, T_LS01 last `734e0284…`, T_LS01 best `9a435130…` (`reports/stage1/CONFIG_AUDIT.md`).
- Stage 1b 설계 결정: RRC bicubic + antialias, mask는 nearest, 증강 RNG를 모델 RNG와 분리, timm batch 방식 mixup/cutmix를 새 의존성 없이 참조 구현, 혼합 배치 train accuracy 미기록, 판정은 같은 증강 CE 대비 +1.5pp.

---

## B. aim-lab-test-5 (브랜치 7개)

### B-0. 기간·브랜치·서버
- 첫 커밋 `2c5f9de` 2026-10-03 16:10 KST (07:10 UTC), 마지막 커밋 `041a875` 2026-10-28 12:11 KST (`origin/wga-collapse`). 기본 브랜치 `claude/upbeat-curie-lhrxvg` 마지막 `f57b502` 10-05 00:47.
- 브랜치: `claude/upbeat-curie-lhrxvg`(Stage 0 + 문서), `stage12`(Stage 1+2 코드), `stage3-pilot`(TAM 등), `results-cv2`(cv2 서버 결과 아카이브, `82c0b9d` 10-06 02:38 KST), `imagenet100`, `wga-collapse`(10/25~10/28). 모두 Claude 세션(Co-Authored-By Claude Opus 5.5).
- **결과 파일은 `results-cv2` 브랜치 `archive/cv2/`에만 있음** (run별 `config.json`, `eval.json`, `log.csv`, `train.log`; 체크포인트 없음).
- 서버 두 대:
  - cv2: Coder/Kubernetes pod, RTX A5000 24GB(sm_86), 사용 가능 CPU 16(호스트 40), RAM 60GB, `/dev/shm` 64MB, torch 2.9.1+cu128 (`archive/cv2/outputs/preflight.json`, `stage0.log`). Stage 0·2·3(Waterbirds) 실행.
  - cv: CUB Stage 3 파일럿 실행. **cv 결과는 레포에 없음** (아래 B-4).
- 공통 설정 (`docs/maskedkd_settings.md` 6절, `waterbirds/kd/seed0/config.json`): teacher DeiT-B(ImageNet-1k → 데이터셋 fine-tune, LS 0, mixup 끔), student DeiT-Ti ImageNet-1k pretrained(head 새로), MaskedKD 기본 증강(RRC 0.08–1, flip, RandAugment m9, random erasing 0.25, mixup 0.8/cutmix 1.0, LS 0.1), repeated aug 끔, 100 epoch, batch 128, AdamW wd 0.05, cosine warmup 5, α 0.5, τ 1, AMP. Student 평가는 마지막 epoch. LR은 val로 선택: CUB student 1e-4 / teacher 5e-5, Waterbirds student 5e-5 / teacher 5e-5 (`archive/cv2/results_aim-lab-test-5/lr_selection.md`).
- 데이터: CUB-200-2011 train 5394 / val 600 / test 5794; Waterbirds train 4795 / val 1199 / test 5794 (`stage0.log`). 지표: CUB clean top-1, Waterbirds WGA(worst-group accuracy), 두 데이터 모두 corruption 75조건×1000장 평균.

### B-1. Stage 0 설정 확인 단계 (10/3) — 계획과 원본 코드 불일치 발견
- `2c5f9de` 메시지: "MaskedKD defaults enable RandAugment, random erasing, mixup/cutmix, label smoothing 0.1 and repeated aug, so Stage 0 code is on hold pending a team decision on augmentation."
- `docs/maskedkd_settings.md`: "README 명령 + `main.py` 기본값으로 실제 적용되는 train 증강은 RRC + horizontal flip만이 아니다." 원래 Stage 0 계획(RRC+flip, LS 0 assert)이 MaskedKD 원본 설정과 달랐다는 것을 코드 읽기로 발견 → 팀 결정 후 MaskedKD 기본 증강을 채택. (중립: 설정 실수를 학습 전에 잡음.)

### B-2. Stage 0 — KD > CE 환경 확보 (10/3~10/4) — **성공**
- 실행: cv2 서버, 2026-10-03 23:25 KST 시작 ~ 10-04 04:23 KST 무렵 Waterbirds KD 종료 (scheduler `state.json`, `status.json`의 unix 시간 변환). `stage0.log` "finished. failed/blocked: none".
- 결과 (`archive/cv2/results_aim-lab-test-5/stage0_summary.md`, 3 seed 평균 ± std, student는 마지막 epoch):

| 데이터 | 방법 | Clean | WGA | Corruption |
|---|---|---|---|---|
| CUB | Teacher | 84.88 | – | 66.70 |
| CUB | CE | 80.12 ± 0.20 | – | 56.18 ± 0.38 |
| CUB | KD | 81.73 ± 0.28 | – | 60.46 ± 0.43 |
| Waterbirds | Teacher | 93.63 | 75.86 | 83.42 |
| Waterbirds | CE | 90.06 ± 0.55 | 71.91 ± 1.75 | 76.87 ± 0.80 |
| Waterbirds | KD | 90.97 ± 0.46 | 73.99 ± 1.87 | 78.72 ± 0.60 |

- 판정(사전 고정: KD−CE 평균 ≥1.0pp, 3 seed 모두 양수): **CUB 통과 +1.62pp (seed별 +1.52, +1.67, +1.66)**, **Waterbirds 통과 WGA +2.08pp (+1.71, +2.49, +2.02)**. 메모리의 "CUB KD − CE = +1.62 over 3 seeds" 확인됨.
- Teacher 진단: CUB teacher train_view acc 84.72%, p_T(y) τ1 0.712, 오답 클래스 정규화 엔트로피 τ1 0.555 (LS 없이도 오답 클래스 정보가 남음).
- Seed별 원값(`archive/cv2/outputs/*/eval.json`): CUB CE 79.89 / 80.27 / 80.19, KD 81.41 / 81.95 / 81.84; Waterbirds CE WGA 70.40 / 71.50 / 73.83, KD WGA 72.12 / 73.99 / 75.86.
- 한계(기록 없음, 추정): seed 3개뿐이고 Waterbirds WGA std가 1.75~1.87이라 KD−CE +2.08은 seed 노이즈 크기와 비슷. test-6 README는 "WGA seed 노이즈"를 3.0pp로 잡음.

**Stage 0 인프라 버그** (커밋 메시지):
- `98769bb`: 컨테이너 안에서 `os.cpu_count()`와 `/proc/meminfo`가 호스트 전체 값을 보여줘 worker·thread가 pod 한도를 넘어 OOM kill될 수 있었음 → cgroup 한도 읽기.
- `6eadcc9`: CUB 다운로드 403 — "data.caltech.edu rejects urllib's default "Python-urllib" User-Agent".
- `b7f2554`: DataLoader "Bus error" — `/dev/shm` 64MB, 배치 하나 77MB → numpy로 파이프 전달. 그리고 `ImportError libGL.so.1` (imagecorruptions가 GUI용 opencv-python을 끌어옴) → headless만 설치.
- `docs/maskedkd_settings.md` 끝: imagecorruptions 1.1.2가 최신 scikit-image/NumPy와 호환 안 됨 → 인자 이름만 맞추는 shim.

### B-3. Stage 1 (fidelity, 학습 없음) + Stage 2 (MaskedKD/Random 학습) (10/4)
- 지시문: `docs/STAGE12_PROMPT.md`. 코드: `stage12` 브랜치 `1343bbd` (10-04 04:31 KST, 원래 10-03 19:31 UTC).
- 지시문은 "데이터셋은 CUB만 대상으로 한다. … Waterbirds 실행은 하지 않는다."였으나 아카이브에는 Waterbirds Stage 2 결과도 있음 (`wb.log`, `results_aim-lab-stage3/stage2_summary.md`). 언제 범위가 바뀌었는지 기록 없음.

**Stage 1 fidelity** (`archive/cv2/results_aim-lab-stage12/stage1_fidelity.md`, CUB, 학습 끝난 KD student seed0 기준; 칸 = agree % / KL):
- test_clean keep 0.15: maskedkd 56.7 / 1.252, rollout 70.8 / 0.743, random 28.7 ± 0.5 / 2.458, teacher_oracle:attn_last 64.5 / 0.912.
- keep 0.5: maskedkd 93.3, rollout 95.0, random 83.9.
- teacher 캐시 근사 오차: 캐시 top-k와 oracle top-k 겹침이 attn_last keep 0.3 57.3%, 0.15 43.2% → "캐시가 부정확하다" (`docs/STAGE3_PILOT_PROMPT.md` 0절 결정 3).
- Waterbirds fidelity는 훨씬 높음 (test_clean keep 0.15: maskedkd 86.5, rollout 91.6, random 78.1; `results_aim-lab-stage3/stage1_fidelity.md`).
- Teacher GFLOPs/img: keep 1 17.56, 0.5 8.70, 0.3 5.28, 0.15 2.68. 선택 비용: maskedkd 0.022, rollout 0.435, teacher_oracle 22.188.

**Stage 2 CUB** (`archive/cv2/results_aim-lab-stage12/stage2_summary.md`, 3 seed, last epoch):

| 기준 | keep | test acc | Full KD 대비 | seed별 |
|---|---|---|---|---|
| Full KD | 1.0 | 81.73 ± 0.28 | 0 | |
| maskedkd | 0.5 | 81.88 ± 0.24 | +0.14 | +0.19, +0.12, +0.12 |
| maskedkd | 0.3 | 81.77 ± 0.47 | +0.04 | −0.12, +0.29, −0.05 |
| maskedkd | 0.15 | 80.34 ± 0.36 | −1.39 | −1.31, −1.19, −1.67 |
| random | 0.5 | 81.04 ± 0.38 | −0.69 | |
| random | 0.3 | 79.60 ± 0.46 | −2.13 | |
| random | 0.15 | 77.62 ± 0.48 | −4.11 | |
| CE | – | 80.12 ± 0.20 | −1.62 | |

- MaskedKD − random: keep 0.5 +0.83, 0.3 +2.17, 0.15 +2.72pp (모든 seed 양수). → MaskedKD 논문 주장(student attention 선택이 random보다 낫고, 50%에서 손실 없음)은 재현됨 (긍정).
- 사전 고정 판정: "CUB: MaskedKD 한계 비율 = 0.15 (Full KD 대비 −1.39%p)". keep 0.15에서 MaskedKD(80.34)는 CE(80.12)와 거의 같음.

**Stage 2 Waterbirds** (`archive/cv2/results_aim-lab-stage3/stage2_summary.md`):

| 기준 | keep | clean | Δclean vs KD | WGA | ΔWGA vs KD (seed별) |
|---|---|---|---|---|---|
| Full KD | 1.0 | 90.97 ± 0.46 | 0 | 73.99 ± 1.87 | 0 |
| maskedkd | 0.5 | 91.53 ± 0.55 | +0.55 | 74.51 ± 1.54 | +0.52 (+0.62, +1.25, −0.31) |
| maskedkd | 0.3 | 91.74 ± 0.32 | +0.77 | 72.07 ± 0.63 | −1.92 (−0.62, −2.02, −3.12) |
| maskedkd | 0.15 | 90.31 ± 0.47 | −0.67 | **55.50 ± 2.96** | **−18.48 (−19.63, −18.38, −17.45)** |
| random | 0.5 | 91.03 ± 0.50 | +0.06 | 71.18 ± 1.35 | −2.80 |
| random | 0.3 | 89.22 ± 0.46 | −1.75 | 58.00 ± 1.56 | −15.99 |
| random | 0.15 | 84.83 ± 0.44 | −6.14 | 28.87 ± 0.55 | −45.12 |
| rollout | 0.3 | 92.01 ± 0.44 | +1.04 | 75.65 ± 1.11 | +1.66 |
| rollout | 0.15 | 92.11 ± 0.68 | +1.14 | 71.86 ± 2.36 | **−2.13** (−2.96, −0.47, −2.96) |
| CE | – | 90.06 ± 0.55 | −0.91 | 71.91 ± 1.75 | −2.08 |

- **핵심 실패 발견: MaskedKD keep 0.15에서 clean은 −0.67pp밖에 안 떨어지는데 WGA는 −18.48pp 무너짐.** CE(71.91)보다도 16pp 이상 낮음. 메모리의 "−18.5 / rollout −2.1" 확인됨.
- 그룹별(아카이브 `wga_reference_cv2.json`, `wga-collapse` 브랜치): 최악 그룹은 g2 (README: "g2 = 땅 위의 물새가 최악 그룹").
- 긍정: keep 0.5·0.3에서 MaskedKD clean은 Full KD보다 약간 높음(+0.55, +0.77). rollout은 0.3·0.15 모두 clean +1pp 이상.
- 판정: "Waterbirds: MaskedKD 한계 비율 = 0.15 (Full KD 대비 −0.67%p)" — clean 기준 판정이라 WGA 붕괴는 판정 규칙에 안 잡힘. WGA 표는 나중 커밋 `15a38fc` (10-04 17:13) "summarize_stage2: worst-group accuracy table for Waterbirds"에서 추가.

### B-4. Stage 3 파일럿 — TAM (Teachability-Aware Masking) (10/4~10/5)
- 지시문: `docs/STAGE3_PILOT_PROMPT.md` (`6019600`, `bd5e493` "revise Stage 3 pilot after Stage 1 results"). 코드: `dfc93ca` (10-04 12:05 KST), mixup 보정 `8f0b3ae`.
- 아이디어: teacher attribution(캐시된 teacher 마지막 블록 CLS attention) 상위 2k 후보 풀 안에서 student attention 상위(shared) + teacher만 보는 곳(gap)을 섞음. gap 비율 g는 0.1→0.5 커리큘럼. tam_var는 이미지별 3단계 토큰 예산, tam_oracle은 teacher를 직접 돌린 상한선.
- 사전 판정: "이긴다" = 짝 seed 모두 높고 평균 +0.3pp 이상.

**버그/설계 수정 이력**:
- `8f0b3ae` "TAM: teacher attribution follows mixup/cutmix": 기록: "Every training batch is mixed (mixup/cutmix prob 1.0), but T was the attribution of the unmixed view, so the teacher candidate pool did not match the image the teacher sees." 지시문은 "선택은 mixup 전 원본 view의 박스 기준으로 한다"였는데, 이것이 틀린 설계라 코드에서 고침.
- `6e48f6b`: 정수 crop 크기 때문에 면적 비율이 0.08보다 약간 작아져 cache 진단 bin에서 StopIteration.
- 캐시 진단 (`archive/cv2/results_aim-lab-stage3/stage3_cache_diag.md`, CUB): cache_vs_view top-k overlap keep 0.3 전체 66.4%, 큰 크롭 70.2%, 작은 크롭 56.3% → 결론 "혼합". 캐시 저장 오차 +0.0pp(= 오차는 저장 문제가 아니라 크롭에 따라 teacher가 보는 곳이 바뀌는 문제).

**CUB 파일럿 (cv 서버)**: **결과 파일이 레포에 없음.** 다른 문서에 남은 요약만 있음:
- `062301d` (10-04 18:17) 메시지: "Pilot: rollout beat tam on CUB (0.15: -0.36%p), so S = student rollout instead of the last-block CLS attention".
- `docs/STAGE3B_PROMPT.md`: "CUB keep 0.15 (seed 2개): rollout > tam > MaskedKD. tam_oracle(teacher attention 직접 계산)이 가장 나쁨." → **teacher attention 상한선조차 가장 나빴다** = teacher 신호를 쓰는 아이디어 자체가 약함. tam_var 결과 숫자 기록 없음.

**Waterbirds 파일럿 (cv2, 3 seed)** (`archive/cv2/results_aim-lab-stage3/stage2_summary.md`):

| 기준 | keep | clean (Δ vs KD) | WGA (Δ vs KD) | corruption |
|---|---|---|---|---|
| tam | 0.3 | 92.00 (+1.03) | 74.30 (+0.31) | 78.64 |
| tam | 0.15 | 91.52 (+0.55) | 65.78 (−8.20) | 75.62 |
| tam_r | 0.3 | 92.06 (+1.08) | 74.77 (+0.78) | 78.57 |
| tam_r | 0.15 | 91.68 (+0.70) | 66.72 (−7.27) | 75.68 |
| rollout | 0.15 | 92.11 (+1.14) | 71.86 (−2.13) | 74.60 |

- 사전 판정 출력: "Waterbirds: 가능성 있음 → 본 실험(3 seed)으로 확장" (clean 기준으로 maskedkd를 이김: tam 0.15 +1.21, tam_r 0.15 +1.37pp). 그러나 세 경우 모두 "**rollout 대비 우위 없음**" (tam − rollout 0.15: −0.59, tam_r − rollout 0.15: −0.44pp).
- **실패: TAM/tam_r는 clean에서 rollout을 못 이기고, WGA는 keep 0.15에서 −8.2/−7.3pp로 rollout(−2.1)보다 훨씬 나쁨.** `STAGE3B_PROMPT.md`: "tam_r − rollout: clean −0.44, WGA −5.1, corruption +1.1."
- 기록된 원인 진단 (`docs/STAGE3B_PROMPT.md`):
  1. "gap 정보가 student에게 전달될 통로가 없다. student는 항상 전체 이미지를 보고, 받는 신호는 이미지당 logit 하나뿐이다."
  2. "teacher 신호(마지막 블록 CLS attention)는 판단 근거가 아니다. 배경의 고노름 토큰(register/sink)에 몰리고, teacher 자신의 지름길(배경)도 담는다. gap = "teacher는 보고 student는 덜 보는 곳"에 배경이 섞여 WGA를 깎는다."
- 학습 중 cache_oracle_overlap: tam keep 0.15 평균 39.3%, keep 0.3 53.4% (캐시가 실제 view의 teacher top-k와 절반도 안 겹침).

**gap 고정 ablation (tam_r, Waterbirds keep 0.15, 3 seed)** — 요약 md 없음. `archive/cv2/outputs/waterbirds/tam_r_g*_k0.15/seed*/eval.json`에서 직접 계산 (`ablate.log`, 10-05 16:06 KST 종료):

| 변형 | gap g | clean | WGA | ΔWGA vs KD (seed별) |
|---|---|---|---|---|
| tam_r (기본) | 0.1→0.5 | 91.68 ± 0.29 | 66.72 ± 1.36 | −7.27 |
| tam_r_g0.5 | 0.5 고정 | 91.53 ± 0.30 | 65.58 ± 1.24 | −8.41 (−7.94, −7.94, −9.35) |
| tam_r_g0 ("TrustMask") | 0 고정 | 92.66 ± 0.38 | 73.26 ± 0.74 | −0.73 (+0.31, −0.16, −2.34) |

- 해석(추정): gap 토큰(teacher만 보는 곳)을 넣을수록 WGA가 나빠짐. gap을 0으로 하면(teacher 후보 풀 안에서 student rollout 상위만) 15% 토큰에서 WGA가 Full KD에 가깝게 회복되고 clean +1.7pp. 즉 TAM의 핵심인 "gap"이 해롭고, 남은 효과는 "teacher 풀로 후보를 제한 + rollout"뿐.
- **방법론 문제(기록)**: `wga-collapse` README: "TrustMask의 g=0 설정은 예전 test 결과를 보고 고른 것이라 R4는 보고만 한다." → test set으로 설정을 고름.

### B-5. Stage 3b — 토큰 단위 증류 + relevance teacher 신호 (10/5, 문서만)
- `docs/STAGE3B_PROMPT.md` (`4e90f3c`, `f57b502` 10-05 00:47). 새 기준 `rollout_f`, `tam_rf`, `tam_rv`, `tam_rvf`. 사전 판정: tam_rvf/tam_rf가 rollout을 Waterbirds keep 0.15 WGA +1.0pp 이상 이기면 TAM 유지; 아니면 "TAM 접고, 논문 축을 "토큰 축소 KD의 지름길 편향 증폭(MaskedKD WGA −18.5) + student rollout 선택으로 완화"로 정리한다."
- **구현 커밋 없음, `stage3b` 브랜치 없음, 결과 없음 → 미완.** (추정: 여기서 TAM 계열을 실질적으로 접고 다른 방향(ImageNet-100, MMR, test-6 다충실도)으로 갔음.)

### B-6. ImageNet-100 from scratch 확인 + MMR/sink 필터 (10/6~10/7, 코드만)
- `29db49a` (10-06 03:16): HF `ilee0022/ImageNet100` → JPEG, teacher = 공개 DeiT-B의 100클래스 head 행만 잘라 씀(test acc ≥70% 확인), student `--random-init`. 목적: from-scratch 조건 확인(추정: CUB/Waterbirds는 pretrained student라 MaskedKD 원 논문 조건과 다름). 결과 **기록 없음**.
- `0a5811e`/`ab9da5c` (10-06 17:51): `tam_r_var` = TrustMask + 학생 rollout 집중도로 3단계 예산. 결과 기록 없음.
- `4ed56ba`/`a9d5174` (10-07 17:01): `mk_filt`(고노름 sink 토큰을 마지막에 선택), `mk_mmr`, `mk_fmmr`(MMR 다양성). 결과 기록 없음.
- `e8e36a3`/`db51a37` (10-07 17:33) 자체 발견 버그 2개: 기록: "(1) S/max(S) is peaky, so the cosine penalty dominated and MMR would have been close to farthest-point sampling (the random-like regime that lost)", "(2) raw patch features share a large common component, so cosine was uniformly high and the penalty flat". 학습 전에 잡은 설계 버그(중립).
- 같은 날(10-07 20:56) test-6이 시작됨.

### B-7. wga-collapse 브랜치 (10/25~10/28, 결과 레포에 없음)
- 기간: `689f511` 2026-10-25 03:10 ~ `041a875` 2026-10-28 12:11 KST.
- README 질문: "어느 keep에서 무너지기 시작하고, 같은 keep에서 rollout은 버티는가?" maskedkd/rollout × keep 0.5/0.3/0.25/0.2/0.15 × seed 0–2.
- **인프라 실패(기록)**: "체크포인트가 없어져서 Stage 0부터 다시 만들고, 다음 단계(패치 분석)에 쓸 체크포인트를 남긴다." cv2 아카이브는 체크포인트 없이 결과만 저장했음(`82c0b9d` "no checkpoints"). → 분석을 위해 전체 재학습 필요해짐. README: "서버가 사라질 수 있으니 `BACKUP_DIR`을 꼭 지정하거나 끝난 뒤 직접 옮길 것."
- 사전 고정: 붕괴 지점 = MaskedKD ΔWGA 평균 ≤ −3pp이고 모든 seed 음수인 가장 큰 keep. 아카이브에 적용한 결과는 커밋 메시지에만: "Checked the summary on the archived real results (collapse at 0.15, g2)." (keep 0.3은 −1.92라 붕괴 아님.)
- `8aa47b3` 원인 분석(H1 teacher target 손상: rollout − MaskedKD masked-teacher 정답확률 ≥10pp; H2 새 증거 손실: 남긴 패치의 새 비율 차이 ≥0.10) + surgical fine-tuning(head/last2/first4만 학습). 
- `72bf5a1` 후속: random 대조, oracle 새만/배경만(CUB segmentation), sink 필터, TrustMask, rollout 0.1/0.05, 판정 R1–R5. `041a875` 슬라이드 그림 + "round 3 prep" (val로 고른 층 `mk_L*`, R6/R7).
- **결과: 레포에 md/csv 없음 → 기록 없음.** 다만 `stage0/make_figs.py`의 그림 제목에 정성적 결론이 적혀 있음 (라운드 1·2가 실행됐다는 간접 증거, 숫자 없음):
  - "Fewer teacher tokens: clean stays, WGA collapses unless the kept tokens are on the bird"
  - "Same Full-KD student, keep 0.15: attention moves off the bird in the last layers"
  - "Same bird share, far more errors when the background disagrees: the target follows the background"
- (참고: 메모리에는 이후 "서지컬 관찰(전이 안 됨)"이 있음 — 이 레포에는 그 결과가 없음. 다른 문서(`06_surgical_study.md`)에서 다룰 것으로 보임.)

### B-8. 재현성 관련 기록 (긍정)
- `docs/STAGE3B_PROMPT.md`: "두 서버의 Stage 0 결과는 같은 teacher·기준 run을 재현한다 (Waterbirds teacher/KD/CE가 소수점 둘째 자리까지 일치)."
- 짝맞춤: 같은 seed면 kd/maskedkd/random/rollout/tam이 같은 배치·mixup 해시를 보도록 테스트(`STAGE12_PROMPT.md` 체크리스트).

### B-9. 왜 test-6 / 777 / 다시 test-5(wga-collapse)로 갔나
- test-6 README 첫 문단이 직접 동기: "이 차이가 소수 그룹에 몰리면 student가 그쪽으로 치우친다 (Waterbirds keep 0.15에서 WGA −18.5)." → 선택 규칙(TAM 등)을 고치는 대신 타깃 자체를 보정하는 쪽으로 전환.
- test-777은 원인 가설(H1 단순 약화 vs H2 student 방향 약화)을 원본 MaskedKD 코드 위에서 확인하려는 것.
- wga-collapse는 체크포인트가 사라져 원인 분석을 할 수 없어서 다시 만든 것(기록).
- 넘어간 이유를 한곳에 정리한 문서는 없음.

### B-10. 미완/결과 없음 (test-5)
- CUB Stage 3 파일럿(cv 서버) 18 run: 원본 결과 없음 (요약 문장 2개만).
- tam_var, tam_oracle의 Waterbirds 결과: 없음 (아카이브에 run 폴더 없음).
- Stage 3b 전체: 구현도 없음.
- ImageNet-100, tam_r_var, mk_filt/mmr/fmmr: 코드만.
- wga-collapse 재현 sweep, why 분석, surgical, run_more(R1–R5), round 3(R6/R7): 결과 레포에 없음.

### B-11. 전체 작업 기록 (실패 외 모든 실험·설정·도구·계획)

**LR 선택 (seed 0, val acc; `archive/cv2/results_aim-lab-test-5/lr_selection.md`)**

| 데이터 | run | 5e-5 | 1e-4 | 3e-4 | 선택 |
|---|---|---|---|---|---|
| CUB | teacher (best epoch) | 86.33 | 85.83 | – | 5e-5 |
| CUB | student CE (마지막 epoch) | 76.17 | 79.00 | 78.83 | 1e-4 |
| Waterbirds | teacher | 93.99 | 93.33 | – | 5e-5 |
| Waterbirds | student CE | 89.49 | 88.74 | 88.57 | 5e-5 |

- 선택된 sweep run을 seed 0 본 run으로 hard link 승격해서 재학습을 아낌 (`docs/maskedkd_settings.md` "구현상 결정").

**Teacher 진단 (`stage0_summary.md` Notes)**
- CUB teacher train_view: acc 84.72%, p_T(y) τ1 0.712 / τ4 0.044, 오답 엔트로피/log(C−1) τ1 0.555 / τ4 0.986. test_clean: acc 84.88%, p_T(y) τ1 0.736 / τ4 0.047, 엔트로피 τ1 0.490 / τ4 0.985.
- Waterbirds teacher train_view acc 98.85%, p_T(y) τ1 0.981 / τ4 0.873; test_clean 93.63%, τ1 0.928 / τ4 0.830 (C=2라 엔트로피 n/a).

**Run별 원값 (`archive/cv2/outputs/<ds>/<run>/seed*/eval.json`; clean / WGA / corruption, seed 0·1·2)**
- CUB maskedkd 0.5: 81.60 / 82.07 / 81.96; 0.3: 81.29 / 82.24 / 81.79; 0.15: 80.10 / 80.76 / 80.17. random 0.5: 80.86 / 81.48 / 80.79; 0.3: 79.12 / 80.03 / 79.65; 0.15: 77.08 / 77.99 / 77.79.
- Waterbirds WGA: maskedkd 0.5 72.74 / 75.23 / 75.55; 0.3 71.50 / 71.96 / 72.74; 0.15 52.49 / 55.61 / 58.41. random 0.15 29.44 / 28.35 / 28.82. rollout 0.3 74.45 / 75.86 / 76.64; rollout 0.15 69.16 / 73.52 / 72.90. tam 0.15 63.55 / 66.04 / 67.76. tam_r 0.15 65.58 / 66.36 / 68.22. tam_r_g0 0.15 72.43 / 73.83 / 73.52. tam_r_g0.5 0.15 64.17 / 66.04 / 66.51.
- Waterbirds clean: tam_r_g0 0.15 92.32 / 93.06 / 92.60 (가장 높은 clean, Full KD 90.59 / 91.49 / 90.84보다 seed별 +1.73 / +1.57 / +1.76).
- 그룹별 정확도 예(Full KD seed 0, `results/wga_reference_cv2.json`): [99.65, 85.14, 72.12, 96.42], g2가 최소.
- Corruption: Waterbirds MaskedKD 0.15 72.86 (Full KD 78.72 대비 −5.9pp, 3 seed 평균; `stage2_summary.md`). CUB MaskedKD 0.15 55.71 (Full KD 60.46).

**실행 시간·규모 (cv2)**
- Stage 0: 2026-10-03 23:25 KST 시작, CUB CE seed 0 00:12, CUB teacher 00:27, 마지막 status 10-04 04:23 무렵 (Waterbirds KD). Waterbirds KD 1 epoch 약 24.6–30.1 s (`waterbirds/kd/seed0/log.csv`), 5개 병렬 슬롯.
- preflight 측정: teacher step 0.29 s/128장, peak 9.6 GiB; KD step 0.14 s/128장, peak 3.4 GiB; 권장 RUNS_PER_GPU 5, teacher는 3슬롯.
- Stage 2(stage12.log, 38 job 중 9 기존) / Stage 3(wb.log, tam_r_wb.log) / gap ablation(ablate.log) 모두 "failed/blocked: none". ablation 종료 10-05 16:06 KST.
- attribution 캐시 생성: Waterbirds 4795장 14 s, CUB 5394장 약 15 s.

**만든 도구 (wga-collapse 브랜치 기준 파일 목록)**
- `stage0/`: preflight(GPU·cgroup CPU/RAM·/dev/shm·메모리 측정·권장 병렬 수), prepare_data(split 크기 검사, 공식 크기와 다르면 에러), scheduler(의존성 기반 병렬, GPU 슬롯, DONE/FAILED/BLOCKED, last.pt 재개), status, train(teacher/ce/kd/maskedkd, run별 설정 충돌 거부), evaluate(clean, group, WGA, corruption), make_corruptions(15종×5단계×1000장 캐시), select_lr, diagnose_teacher, summarize / summarize_stage2 / summarize_wga / summarize_surgical / summarize_more, attention(fused SDPA라 hook에서 attention 재계산), masking(maskedkd, random, rollout, teacher_cache, teacher_oracle, tam, tam_var, tam_oracle, tam_r, tam_r_var, mk_filt, mk_mmr, mk_fmmr, oracle_bird, oracle_bg, mk_L*), attribution/make_attribution_cache(teacher attn_last·rollout 14×14 캐시, RRC 박스·flip 변환, mixup/cutmix 섞기), fidelity, flops, diagnose_cache, viz_attention, seg_cache(CUB segmentation 캐시), why_collapse, why_more, select_layer, make_figs.
- `scripts/`: ablate_gap.sh, compare_runs.py(같은 seed 짝 비교 clean/WGA/corruption), precheck_mmr.py(학습 전 1분 점검), run_mmr.sh, run_imagenet100.sh, prepare_imagenet100.py(imagenet100 브랜치), run_wga_collapse.sh, run_why.sh, run_surgical.sh, run_more.sh, run_layer.sh.
- 테스트·smoke: tests/test_units.py, test_stage12.py, test_stage3.py, test_mmr.py; smoke_test.sh(가드·병렬·재개 포함), smoke_test_stage12.sh, smoke_test_stage3_pilot.sh(`dfc93ca` 메시지: "updated to the revised spec but not yet re-run end to end"), smoke_test_wga.sh(CPU 약 16분), smoke_test_why.sh(약 26분), smoke_test_more.sh, smoke_test_layer.sh. 대부분 `/dev/shm` 64MB 조건에서도 통과하도록 작성.
- 짝맞춤 원칙: random 마스크는 전용 `torch.Generator`, 같은 seed면 모든 기준이 같은 입력 배치·mixup 해시. 기존 기준의 선택·학습 경로는 새 기준 추가 후에도 비트 단위로 같게 테스트.
- 비용 측정: teacher GFLOPs는 `FlopCounterMode`로 실측(DeiT 관례 /2), 선택 비용 별도 열.

**계획됐지만 결과 없는 사전 고정 규칙 (기록용)**
- wga-collapse: 붕괴 지점 규칙(ΔWGA ≤ −3, 모든 seed 음수), 재현 허용 범위(teacher/CE/KD 평균이 예전과 clean ±1, WGA ±3).
- why: H1 ≥10pp, H2 ≥0.10, surgical(head만 학습해도 MaskedKD − KD WGA ≤ −3이면 "target만으로 붕괴").
- more: R1 random 붕괴, R2 oracle 새만으로 충분(ΔWGA > −3), R3 sink 필터 +5 이상, R4 TrustMask vs rollout(보고만), R5 rollout 0.1/0.05 붕괴, R6 val로 고른 층, R7 oracle 새만도 붕괴하면 토큰 수 한계.
- Stage 3b 판정(B-5), 파일럿 3-way 판정(B-4).

---

## C. aim-lab-test-6 — 다충실도 KD 파일럿 (2026-10-07, 커밋 1개)

### 기간
- 커밋 1개: `58e217d` 2026-10-07 20:56:47 KST, 작성자 jeehoo0507. 이후 커밋 없음.

### 목적/가설 (`README.md`)
- "MaskedKD는 teacher에게 토큰 15%만 보여준 답(m)을 Full KD 타깃(f) 대신 쓴다. 이 차이가 소수 그룹에 몰리면 student가 그쪽으로 치우친다 (Waterbirds keep 0.15에서 WGA −18.5)."
- 방법: `t = m + (z / p) · (f − m), z ~ Bernoulli(p)` → E[t] = f. 확률 p로 뽑힌 샘플만 full teacher를 한 번 더 돌려 1/p로 보정.
- 질문: "1/p 보정을 넣으면 MaskedKD보다 WGA가 오르는가, 그리고 그게 보정 덕분인가?"
- 핵심 ablation: `promote-uniform` (같은 z, 1/p 없음).

### 설정
- Waterbirds, test-5 레시피 그대로 (teacher DeiT-B fine-tune, student DeiT-Ti pretrained, MaskedKD 증강, α 0.5, τ 1, 100 epoch, batch 128). test-5의 데이터·teacher·lr_selection.json을 재사용.
- method: full / masked(keep 0.15 = 29토큰) / random / mf-uniform(p=0.1) / promote-uniform / mf-imp-{entropy,uncovered,disagree}. teacher GMACs/img: full 17.6, masked 2.7, mf ≈ 4.4.
- 기본 파일럿: 4종(full, masked, mf-uniform, promote-uniform) × seed 0,1.
- 사전 판정: 1단계 diagnose(학습 없이 GO/NO-GO: 두 소수 그룹 모두에서 MaskedKD 편향 > mf 노이즈/√10). 2단계: "이긴다" = 모든 seed WGA 높고 평균 차이 ≥ 기준 (vs masked 3.0pp = "WGA seed 노이즈", vs promote 1.0pp). SUCCESS / AMBIGUOUS / FAIL(→ budget 0.2로 한 번만 더, 그래도 안 되면 접음).
- KD 항은 soft-target CE ("`mf` 타깃은 음수 성분이 생길 수 있어 log t를 쓰지 않는다").

### 결과
- **기록 없음.** `results/`에는 `.gitkeep`만 있음. diagnose 리포트, pilot_summary 모두 없음. 실행했는지 여부도 레포로는 알 수 없음.

### 설정상 관찰 (추정)
- README 개별 실행 예시가 `--lr 1e-4`, teacher가 없으면 "lr 1e-4, 100 epoch"로 fine-tune한다고 적혀 있음. test-5가 Waterbirds에서 고른 값은 student 5e-5, teacher 5e-5 (`lr_selection.md`). `STUDENT_LR`을 비우면 lr_selection.json을 읽게 되어 있어 기본 경로는 맞지만, 예시대로 직접 치면 다른 LR로 돌 수 있음(추정, 실제 실행 기록 없음).
- 사용자가 다충실도 보정 아이디어를 test-5의 rollout/TrustMask 결과와 비교할 기준선 없이 새 레포로 시작함(추정).

### 왜 넘어갔나 / 미완
- 다음 레포 777(10/15)로 넘어간 이유: 기록 없음.
- 미완: diagnose, 8개 파일럿 run, importance p, budget 0.2, seed 추가 — 전부 결과 없음.
- (참고: 메모리의 현재 연구 "보정 증류(토큰 vs 이미지)"는 이 아이디어의 후속으로 보임(추정). `07_corrected_distillation.md`와 연결될 수 있음.)

### C-1. 전체 작업 기록
- 코드(`mfkd/`, 약 2,400줄): fidelity.py(method 파싱, 토큰 선택, 싼 신호 proxy, 예산 확률 p, Bernoulli 추출, 타깃 결합, soft-CE), models.py(teacher_forward with keep_idx, student 마지막 블록 CLS attention hook, GMACs), train.py(teacher fine-tune / KD, 재개, 설정 충돌 거부, epoch별 val WGA·비용 로그), diagnose.py(1단계 GO/NO-GO), evaluate.py·summarize.py, scheduler.py·status.py·preflight.py, prepare_data.py(test-5와 같은 `stage0_split.json`), tests/test_units.py·check_smoke.py·make_fake_data.py, smoke_test.sh(가짜 데이터·CPU 가능).
- importance p 변형: p_i ∝ entropy / uncovered / disagree, 평균 p 0.1, 하한 p/4.
- diagnose 지표: 그룹별 masked/full teacher 정확도·일치율·|f − m|₁, 차이 쏠림(상위 10% 몫), 싼 신호와 차이의 Spearman, 한 epoch 그룹 평균 타깃 오차 시뮬레이션.
- log.csv 계획 열: `teacher_gmacs_per_img`, `full_frac`, `max_inv_p`, `neg_frac`(음수 타깃 성분 비율), `corr_l1`.
- 테스트로 확인한다고 적힌 것: 확률 타깃에서 soft-target CE와 MaskedKD KLDiv(batchmean)의 gradient가 같음, `mf`와 `promote`가 같은 z를 뽑음.
- 후속 계획(README): SUCCESS면 seed 5, MetaShift 등 본 실험.

---

## D. aim-lab-test-777 — 원본 MaskedKD 코드 위의 원인 분석 (2026-10-15)

### 기간·성격
- 레포 = 공식 MaskedKD(effl-lab) 저장소 fork. 앞 27개 커밋은 원저자(jgryu, 손승우)의 2024-08-20 ~ 2024-11-07 커밋 (기준 커밋 `96d052d` "erase unused options").
- 사용자 작업은 커밋 1개: `bbec9dd` 2026-10-15 21:53:11 KST "Add stage1 MaskedKD analysis: group training, criteria, probes, smoke test, scripts" (23 파일, +1941줄).
- `PATCHES.md`: "원본 파일(`main.py`, `engine.py`, `losses.py`, `models_student.py`, `models_teacher.py` 등)은 수정하지 않았다." 확인 환경 PyTorch 2.11 (CUDA 13.0 wheel), timm 1.0.x, Python 3.11.

### 목적/가설 (`stage1/README.md` 제목)
- "Stage 1: MaskedKD 원인 분석 (H1 단순 약화 vs H2 student 방향 약화)".
- (추정, 코드로 확인) H1 = 마스킹은 teacher 출력을 단순히 부드럽게/약하게 만들 뿐이다 → 같은 엔트로피가 되도록 온도를 맞춘 full teacher(`tau_match:student_attn`)로 재현돼야 함. H2 = student attention 방향으로 고른 토큰이라는 점이 중요 → `student_attn_inv`, `random`, `teacher_attn`, `rollout`과 차이가 나야 함.

### 설정 (configs, `CODE_NOTES.md`)
- 데이터: ImageNet-100 (CMC 클래스 목록 `stage1/imagenet100.txt`), 184px로 미리 줄여 uint8 memmap(약 5GB), 160px 학습.
- Teacher: 원본 `models_teacher.deit_small_patch16_224(img_size=160)`, pos embed 14×14→10×10 bicubic 보간, head를 ImageNet-100 행만 잘라 교체 (fine-tune 없음). smoke 조건: teacher val top-1 @160 ≥ 75%.
- Student: 원본 `deit_tiny_patch16_224(img_size=160, num_classes=100)` scratch. 40 epoch, batch 256, LR 5e-4, warmup 3, LabelSmoothingCE 0.1, α 0.5, τ 1, keep 30 (/100 패치 = 30%). mixup 없음.
- 그룹 학습: 한 프로세스에서 여러 student를 같은 배치·증강으로 학습. core_s0: none, student_attn, random, student_attn_inv, tau_match:student_attn. core_s1: (inv 제외) 4개. extra_s0: student_attn, teacher_attn, teacher_attn_noisy, rollout, student_attn_noce, tau_const:2, tau_const:4.
- 인프라: `data_gpu.py` "uint8 memmap loader with a prefetch thread + batched GPU augmentation." (추정: 이전 레포들의 데이터 로딩 병목(~152 img/s)을 피하려는 설계.) smoke에 throughput·시간 추정 단계 있음.
- GPU: 기록 없음.

### 결과
- **기록 없음.** `logs/`는 `.gitkeep`만, `results/` 없음, smoke_report.txt·estimate.txt 없음.

### 문제·관찰
- 호환성 문제 기록 (`PATCHES.md`): timm 1.x deprecated import 경로, `@register_model` 이름 중복 경고, `torch.cuda.amp.autocast()` deprecated, 원본 teacher Block이 attention을 반환하지 않음 → 같은 서브모듈로 forward를 재구현해 추출(smoke `equiv_tattn`로 확인).
- 이 레포는 test-5의 결론(pretrained student, CUB/Waterbirds, DeiT-B teacher fine-tune)과 다른 조건(scratch student, ImageNet-100, fine-tune 없는 DeiT-S teacher, 40 epoch)으로 돌아감. test-4에서 실패한 "scratch student + 작은 데이터" 조건과 비슷한 쪽(추정). ImageNet-100은 약 13만 장 규모라 COCO-10(6천 장)보다는 큼(장수는 레포 기록 없음, 일반 지식).

### 왜 넘어갔나 / 미완
- 다음 작업(10/25 test-5 wga-collapse)으로 돌아간 이유: 기록 없음.
- 미완: core_s0/core_s1/extra_s0 전부 결과 없음.

### D-1. 전체 작업 기록
- 원본 코드 동작 확인 문서 `CODE_NOTES.md` (기준 커밋 `96d052d`): student attention은 마지막 블록만, `attn.mean(dim=1)[:, 0, 1:]`(헤드 평균, CLS 행, 패치 열); `--len_num_keep` 기본 196, topk 인덱스는 값 내림차순; teacher는 pos embed를 더한 뒤 gather하므로 위치 정보 유지; base criterion은 mixup 없으면 LabelSmoothingCE(0.1); KD = KLDiv batchmean × T², `(1−α)·base + α·KD`; 마스크 선택으로 gradient 안 흐름; 원본 LR = lr × batch / 512, warmup 5, min_lr 1e-5, grad clip 없음.
- 기준(criteria) 레지스트리 `stage1/masking.py`: none, student_attn, student_attn_inv(반대로 하위 선택), random, teacher_attn, teacher_attn_noisy(이미지별 z-score 점수에 N(0,σ²), σ = 2.0·(1−진행률)), rollout(teacher, Abnar & Zuidema), `*_noce`(loss = KD만), `tau_const:T`(teacher logit에만 T, T² 보정 없음), `tau_match:<name>`(full teacher 온도를 [0.5, 20] 범위에서 20회 반복 탐색해 masked teacher와 엔트로피를 맞춤).
- 학습 중 기록: KD gradient와 CE gradient의 cosine(`gcos`), 사용된 teacher 분포 엔트로피, probe(train 1000 / val 2000장, 2 epoch마다, epoch 0 포함), 마스크 `masks_ep*.npz`, teacher FLOPs.
- smoke 검사(`stage1/smoke_checks.py`): equiv_orig(원본 `losses.DistillationLoss`와 수치 일치), equiv_group(그룹 구성과 무관), teacher(val top-1 @160 ≥ 75%), monotone(random·teacher_attn 마스크에서 keep 100 ≥ 50 ≥ 30), tau_match, outputs, throughput(ms/step), estimate(`logs/estimate.txt`).
- 실행: `scripts/run_all.sh` = setup_env → prepare_in100 → smoke(실패 시 중단) → core → extra → plot. bfloat16 autocast, `--compile auto`, 5 epoch마다 체크포인트·`--resume`.
- 그림 계획(`stage1/README.md`): 그림 1 x축 = 학습 중 probe(epoch ≥2) 평균 masked-teacher top-1 하락.

---

## E. 레포 간 공통 실패 패턴 (기록 근거 있는 것만, 해석은 추정 표시)

1. **KD가 CE를 이기는 환경을 만드는 데 오래 걸림**: COCO-10 scratch에서 Full KD ≤ CE (test-4 실험 2: last 59.03 vs 59.69; Stage 1: 최선 −0.57pp). teacher LS 제거만으로는 해결 안 됨. CUB/Waterbirds + pretrained student + DeiT-B teacher(LS 0)로 바꾼 뒤에야 KD > CE (+1.62 / WGA +2.08).
2. **teacher label smoothing 0.1**: 실험 1·2에서 teacher가 student와 같은 LS loss를 써서 teacher 출력이 LS 라벨과 거의 같아짐(train loss 0.5019 vs 하한 0.5003, KL to LS 0.0006). 설정 실수로 기록됨.
3. **데이터 로딩 병목**: test-4 A5000 벤치 ~152 img/s로 모든 방법 동일; `num_workers=0` 때문에 GPU 사용률 변동. test-5는 컨테이너 `/dev/shm` 64MB로 Bus error. 777은 GPU 증강 로더로 설계(추정: 이 문제 대응).
4. **평균 정확도는 그대로인데 소수 그룹이 무너짐**: Waterbirds MaskedKD 15%에서 clean −0.67, WGA −18.48. clean 기준 사전 판정은 이걸 못 잡음.
5. **제안 방법(TAM)이 단순 기준선(student rollout)을 못 이김**: teacher attention 신호를 섞을수록 WGA 악화, teacher attention 상한선(tam_oracle)도 CUB에서 가장 나쁨.
6. **test set으로 설정 선택**: test-4 탐색 실험들("test set has already been examined"), test-5 TrustMask g=0("예전 test 결과를 보고 고른 것").
7. **결과가 레포에 안 남음 / 체크포인트 유실**: cv 서버 CUB 파일럿, wga-collapse·why·surgical·more, test-6, 777, test-5 ImageNet-100/MMR 모두 결과 파일 없음. cv2는 체크포인트 없이 아카이브해서 원인 분석 때 처음부터 재학습해야 했음.
8. **단일 seed 탐색으로 다음 단계 결정**: test-4 switch/anneal/adaptive 모두 seed 0만.
9. **에이전트·서버가 자주 바뀜**: Codex(test-4) → Claude(test-5~), 서버 kebap → tako → (새 서버, 1b) → cv/cv2 → (wga-collapse 새 서버). 서버마다 자산(데이터·teacher·체크포인트)이 없어서 경로·해시 문제와 재학습이 반복됨.

---

## F. 이 문서가 다룬 범위

- 날짜 범위: 2026-09-22 ~ 2026-10-28 (KST). test-4의 9/22~9/24 커밋은 aim-lab-test-2에서 상속된 이력. test-777의 2024년 커밋은 원저자 코드(내용 정리 안 함).
- 레포·브랜치: aim-lab-test-4 (`stage1-ls-gate`, 유일 브랜치), aim-lab-test-5 (7개 브랜치 전부: `claude/upbeat-curie-lhrxvg`, `stage12`, `stage3-pilot`, `results-cv2`, `imagenet100`, `wga-collapse` + HEAD), aim-lab-test-6 (`main`), aim-lab-test-777 (`main`).
- 읽은 파일:
  - test-4: README, VALIDATION, CHANGELOG, QUESTIONS, NOTICE, `docs/` 중 STAGE1_PROTOCOL·EXPERIMENT_2·ARTIFACTS·ADAPTIVE_200·ADAPTIVE_100_QUICK·SWITCH_GRID·RANDOM_TO_MASKED_PILOT·STAGE1_RUNBOOK(일부), `reports/stage1/*`, `reports/stage1b/*`, `reports/benchmark/latest.json`, 실험 2 export의 analysis CSV/MD(test_results, paired_seed_differences, switch_grid, comparison, quick_comparison, gate_history, convergence, error_correction), teacher test_metrics, dataset_manifest, Stage 1 history/config, 전체 git log.
  - test-5: 모든 브랜치 git log, `docs/` 4개 전부, 기본·wga-collapse README, `results-cv2` 브랜치의 `archive/cv2/results_*` md 전부, `outputs/preflight.json`, 각 run의 eval.json·config.json(집계), 로그 파일 tail/grep, `results/wga_reference_cv2.json`, `stage0/summarize_more.py`·`make_figs.py` 머리말.
  - test-6: README, run_pilot.sh, 커밋 메시지, 파일 목록.
  - test-777: README, PATCHES, CODE_NOTES, stage1/README, configs 4개, scripts 2개, requirements, group_train/data_gpu/probes/prepare_in100/masking/smoke_checks 일부.
- 읽지 않은 것: 각 레포의 Python 코드 대부분(설정 확인용으로만 훑음), test-4 `reports/*/analysis/per_image*/*.csv.gz`와 interim export 세부, `probe_curves.csv` 세부, 모든 PNG/SVG 그림(attention map, val_curves, viz_maskedkd 등), test-4 `docs/RANDOM_ANNEAL.md`·`FULL_TO_MASKED_PILOT.md`·`STAGE1B_RUNBOOK.md` 전문, test-5 `archive/cv2/outputs/_scheduler*/logs/`와 개별 train.log 전체, cv2 `stage1_fidelity.csv`/png.
- 읽을 수 없었던 것: 없음 (모두 클론·체크아웃 성공). 단 결과 파일 자체가 레포에 없는 항목은 위 각 절에 "기록 없음"으로 표시.
