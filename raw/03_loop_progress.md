# 03. 자율 연구 루프(Loop-Research-for-MaskedKD) 전체 기록 — 2026-10-29 ~ 2026-11-05

> 이 파일은 원자료(raw) 정리본이다. 다듬기보다 **빠짐없음과 정확성**을 우선했다. 실패만이 아니라 성공·중립 결과, 사람 개입, 하네스·도구 변경, 계획까지 모두 적었다. 나중에 다른 에이전트가 재구성한다.

## 0. 범위·출처·표기

**저장소:** `/Users/choejihu/R2E/Loop-Research-for-MaskedKD`. 현재 브랜치는 `surgical`이다. 이 브랜치에는 main의 이력이 루프 종료 커밋 `070ba8ae`(2026-11-05 16:43 KST)까지 그대로 들어 있다. `070ba8ae` 뒤의 커밋(11-13 이후 surgical·corrected·quick)은 이 파일의 범위가 아니다. 이 파일에 쓴 세 문서(PROGRESS.md·DAILY.md·agent/QUEUE.md)는 `070ba8ae`와 HEAD 사이에 바뀌지 않았다(`git diff --stat 070ba8ae HEAD`로 확인).

**읽은 자료:**

| 자료 | 범위 | 비고 |
|---|---|---|
| `PROGRESS.md` | 1–2951행 전부 | 840 KB. 여섯 구간으로 나눠 하위 에이전트가 한 줄도 빼지 않고 읽었다(1–640, 641–1360, 1361–1500, 1501–1645, 1646–2100, 2101–2951). 요약 절(1–16, 1278–1290)과 보정 분석(533–560)은 직접 다시 읽었다. |
| `DAILY.md` | 17행 전부 | 직접 읽음. 10-30·10-31 두 날만 있다. |
| `agent/QUEUE.md` | 329행 전부 | 직접 읽음. 사람 지시 원문이다. |
| `git log` | `070ba8ae`까지 1258개 커밋 전부 | 사람(cjh) 커밋 60개는 직접 읽었다. 에이전트·boot 커밋 1198개는 두 하위 에이전트가 나눠 읽었다. |
| 보조 자료 | `agent/BOOT_STATUS.md`(@070ba8ae), `archive/20261030_0235`·`archive/20261030_1156`의 BOOT_STATUS·PROGRESS·runs 목록, 사람 커밋 본문(892df538, 6ae3120c, 2d0791d9, cad1d94d, eb0e3ff0, c7fb3216), `runs/`의 metrics.json | 데이터셋 전환 이유와 관문 수치를 확인하려고 읽었다. |
| 읽지 않은 것 | RESULTS.md, PROPOSALS.md, AUDIT.md 원문, analysis_out/ 원문, selectors/ 소스 | 감사·제안서는 `04_loop_audit_proposals.md`가 다룬다. 이 파일은 PROGRESS에 인용된 범위에서만 다룬다. |

**표기:**
- 시각은 **KST(UTC+9)**를 기본으로 쓴다. PROGRESS·BOOT_STATUS·에이전트 커밋의 시각은 **UTC**라서 필요하면 괄호에 UTC를 함께 적었다. QUEUE의 절 제목 시각은 KST다.
- `L123`은 PROGRESS.md의 행 번호다. `R123`은 에이전트 라운드 번호다. 7자 또는 8자 16진수는 git 커밋 해시다.
- 수치는 원문 그대로 옮겼다. 차이는 같은 seed끼리 짝지은 차이이고, `[a, b]`는 95% CI다. 학습 run은 seed 3개라 t 분포 df 2(t=4.303)로 계산했다. 분석은 대부분 이미지 bootstrap CI다.
- 원문에 없는 값은 "기록 없음"으로 적었다.
- 약어:
  - v0 = `trustfilt`: teacher 지도 상위 1.5K 영역 안에서 lateroll로 고른다.
  - v1 = `trustmask_v1`: 블록 6..11 rollout으로 고르고, 캐시된 teacher 지도의 coverage를 KD 가중치로 쓴다.
  - lateroll = student 블록 6–11 rollout.
  - maskedkd = student 마지막 블록 CLS attention top-K.
  - teacher_topk = teacher 지도만으로 고른 상위 K.
  - frozen = `maskedkd_frozen`: step 0 student 스냅샷의 attention으로 고른다.

**Run 수 (git 트리 @070ba8ae 기준):**
- `runs/`에는 run 디렉터리가 519개 있다. 그중 smoke가 12개다.
- 데이터셋별로 나누면 다음과 같다(접두사 없는 run은 metrics.json의 dataset 값으로 분류).
  - Waterbirds 186개: 접두사 없는 screen 97·final 27, waterbirds_screen 18·waterbirds_final 44. 이 밖에 smoke 9개.
  - CUB 209개: 접두사 없는 screen 124·final 77, cub_final 8. 이 밖에 smoke 3개.
  - cub_lt 43개(final), Aircraft 66개(final), Caltech-256 3개(final, 관문만).
- `analysis_out/`에는 분석 출력이 231개 있다.
- 앞선 두 설정의 run은 `archive/`에 따로 있다.
  - CIFAR-100(설정 A) `archive/20261030_0235/runs` 28개. 이 중 in100 smoke 8개, smoke 8개.
  - CIFAR-100(설정 B) `archive/20261030_1156/runs` 17개. 이 중 smoke 8개.
- 감사(AUDIT) PASS는 루프 기간 전체에서 **0건**이다.

**루프 종료 요약:** QUEUE 11-05 16:50 절(`070ba8ae`)은 "PROGRESS.md 맨 위에 '루프 종료 요약'을 써라"라고 지시했다. 그러나 PROGRESS에는 이 요약이 없다. 마지막 에이전트 커밋은 c79100ba·f4306855(07:42 UTC = 16:42 KST)로, 종료 커밋(16:43 KST)보다 1분 앞이다. 그 뒤로 라운드가 돌지 않았다. PROGRESS 맨 위는 여전히 R468 요약과 11-04 14:00 KST 중간 요약(R327)이다.


## 1. 타임라인: 설정과 전환 순서

### 1.1 한눈에 보기

| # | 기간 (KST) | 탐색 무대 | 라운드 | 가설 id | 전환 이유 (원문 근거) |
|---|---|---|---|---|---|
| 0 | 10-29 16:50 ~ 10-30 09:25 | 하네스 구축 | – | – | 사람이 하네스와 루프를 만들었다(892df538 등). |
| A | 10-30 09:24 ~ 11:35 | **CIFAR-100**. teacher DeiT-S, student DeiT-Ti를 처음부터 학습. screen 28 epoch, final 56 epoch | R1–R3 | H1–H5 | 처음 설정이다. |
| B | 10-30 11:35 ~ 14:10 (boot만) | **CIFAR-100**. teacher DeiT-B, student DeiT-Ti는 ImageNet 사전학습. screen 27 epoch | 라운드 없음 | – | 처음부터 학습한 student가 1시간 screen 예산 안에서 약 24%에 그쳤다. 2d0791d9: "too far from convergence for token-selection results". |
| C | 10-30 20:57 ~ 10-31 19:30 | **Waterbirds**(탐색). CUB는 2단계(일반화)로 둠. 100 epoch 고정 | R1–R67 (라운드 번호 다시 1부터) | H-W1–H-W34, H-C1–H-C2d | cad1d94d: "CIFAR-100 gave no usable KD > CE regime (scratch student ~24 %, pretrained student +0.76 %p)". aim-lab-test-5에서 KD > CE가 확인됐고(CUB +1.62 %p), Waterbirds에서는 토큰 15%의 MaskedKD가 WGA 18.5 %p를 잃어 토큰 선택이 중요해 보였다. |
| D | 10-31 19:46 ~ 11-02 | **CUB-200-2011**(1단계 탐색). Waterbirds는 2단계 확인용. 주 지표는 평균 정확도 + GFLOPs | R68–R201 | H-C3–H-C33 | eb0e3ff0, QUEUE 10-31 18:30 사람 판단: "목표는 강건성이 아니라 KD의 FLOPs 효율이다. WGA가 주 지표에 있어 연구가 지름길 편향 쪽으로 흘렀다. 2클래스는 soft label에 클래스 관계 정보가 거의 없다." 그 직전 QUEUE 10-31 17:30: suffdisc 계열은 위치 편향을 쓰므로 주장 대상에서 뺀다. |
| D′ | 11-01 19:16 ~ 11-02 08:50 | CUB(질문 전환) | R128–R178 | H-C22–H-C30 | QUEUE 11-01(97b3249): 연구 질문을 "student 학습 상태에 따른 이미지별 teacher 토큰 예산"으로 바꿨다. rollout 변형 탐색은 "이득이 이미지 몇 장 수준이고 노벨티가 없다"는 이유로 멈췄다. |
| E | 11-02 12:35 ~ 11-03 16:50 | **FGVC-Aircraft**(2단계, 이전 검증) | 데이터 준비 R179–R184, H-A는 R202–R246 | H-A1–H-A24 | QUEUE 11-02 08:50(8f67ca5): 이미지별 예산 방향을 닫는다. lateroll 정리와 Aircraft 이전 검증으로 간다. |
| F | 11-03 16:41 ~ 23:25 | **Aircraft + CUB**. TrustMask 강화, 탐색 모드 `stage2_explore`. 11-03 20:20부터 Caltech-256을 held-out으로 둠 | R247–R263 | H-A25–H-A36 | QUEUE 11-03 16:50(f4ef803): H-A20에서 Aircraft lateroll@29가 rollout 대비 −0.14였다 → "CUB 특화"로 기록. 이 결과로 lateroll 방향을 닫고 사람 노트의 TrustMask를 강화하기로 했다. 18:40: 같은 코드로 Aircraft와 CUB 둘 다에서 이겨야 한다는 범용성 기준. |
| – | 11-03 23:11 / 23:25 ~ 11-04 01:32 | Waterbirds 폐기 → **일시 정지** | R264–R276 | – | d8680df3: Waterbirds 폐기. 225fd25d: 멘토 피드백을 받아 연구 질문을 다시 정한다. "CUB·Aircraft에서 ±1"이라 주장의 중심이 실패 모드 쪽이라는 판단. |
| G | 11-04 01:32 ~ 11-04 21:21 | **Waterbirds 복귀**(주 분석 무대, 지표 WGA), **cub_lt**(꼬리 정확도), CelebA 계획 | R277–R359 | H-A37–H-A70 | f633170f 새 질문: "student attention으로 teacher 입력을 고르면 student 편향이 teacher 신호에 되먹여 소수 그룹이 무너지는가." 세 게이트를 둔다. |
| H | 11-04 21:21 ~ 11-05 16:42 | 학습 없이 분석만. Waterbirds·cub_lt·CUB·Aircraft·Caltech-256의 기존 run 사용 | R360–R468 | H-A71–H-A204 | CelebA 데이터 준비 실패로 boot가 멈췄다. 새 선택기도, 결과를 본 뒤 K·seed를 더하는 것도 금지였다. 그래서 라운드마다 사전 등록한 짧은 분석 하나만 냈다. |
| 끝 | 11-05 16:43 | 루프 종료 | – | – | 070ba8ae. 사람이 다른 프로젝트를 하려고 닫았다. |

### 1.2 세부 연표 (시간순)

**10-29 (하네스 구축, 사람):**
- 16:50 892df538 — 잠금(locked) 하네스를 만들었다.
  - CIFAR-100을 GPU에서 처리하고 DeiT 증강도 GPU에서 한다.
  - teacher DeiT-S, student DeiT-Ti.
  - MaskedKD와 같은 방식의 가린 teacher forward.
  - 학습 스텝 FLOPs를 실제로 잰다.
  - job 큐와 VRAM을 보는 스케줄러, report·compare·gate.
  - selector 정적·런타임 검증, 저장소 밖에 둔 sha256 잠금.
  - agent 루프와 감사관(claude·codex·none).
- 16:52 b07f71dd — 설정 안내서와 GPT 감사관 스위치.
- 17:31 dc43ceee — 비상 GPT 연구자, 이벤트 기반 라운드, 분석 채널, 잡음 인식 승격.
- 17:54 6ae3120c — 2단계 ImageNet-100, ToMe teacher 기준선, smoke tier, FLOP 자체 검사, 그림 도구.
- 21:29 dda58cb4 — 빈 서버에서 명령 하나로 루프를 시작하는 bootstrap.
- 23:19 27511d29 — 이전 R2E의 교훈으로 주장 규칙을 지켰다: 공간 기준선, parent 규칙, final 먼저, 유의한 것만 표에.
- 23:22 6a654068 — 방법 메뉴와 예시 질문을 뺐다.
- 23:30 8b9703eb — GPT가 매일 아이디어를 낸다(해석 기법 하나 + 검색한 논문 하나).
- BOOT_STATUS(UTC 시각) 기록:
  - 10-29 18:17 teacher 미세조정 실패로 STOPPED.
  - 23:35 teacher val 85.96.
  - 23:37 epoch 예산 screen 28 / final 56.

**10-30 설정 A (CIFAR-100, 처음부터 학습한 student):**
- 08:25 65ff2ec7 — timm이 teacher를 읽도록 `huggingface_hub < 1.0`으로 고정했다.
- 09:24 관문 PASS(BOOT_STATUS 00:24 UTC). Full KD 24.38 vs CE 21.10, MaskedKD@98 24.74. 기준선 20개를 넣었다. ImageNet-100은 teacher val 96.96, final 97 epoch.
- R1–R3(archive/20261030_0235/PROGRESS.md, 커밋 598ced12·433a45b3·9134e8d5·06f35f20):
  - screen Full 24.45, MaskedKD@98 24.46, CE 21.10. σ 0.21 %p, 승격 기준 0.50 %p.
  - 신호 충실도 분석 결과(analysis_signal_fidelity_1030_014040_eb3d, K=49): fid_kl 기준 center 0.905 < toknorm_L-2 1.156 < cls_attn_L0 1.204 < random 1.281 < oracle 1.323 < GAE 1.437 < MaskedKD 1.634 < gradattn_last 1.679. 해석: "attention·기울기 기반 주목도 신호는 teacher 입력으로 random보다 못하다".
  - H2 gradattn, H5 toknorm은 초안만 쓰고 제출하지 않았다.
  - 에이전트 실수 둘:
    - 분석을 priority 1로 넣었는데 스케줄러는 높은 priority부터 돈다.
    - signal_fidelity가 얼린 파라미터에 grad를 걸어 실패했다(9134e8d5에서 수정).

**10-30 설정 B (CIFAR-100, 사전학습 DeiT-Ti + DeiT-B teacher):**
- 11:30 2d0791d9 — 새 설정과 자기 확장 관문(seed 1·2를 더하고 epoch을 2배·4배로 다시 시도). reset 스크립트.
- 11:35 리셋 f35d497a(02:35 UTC) → archive/20261030_0235.
- 12:06 teacher val 88.78(03:06 UTC).
- 13:09 관문 seed 0: Full 83.50 vs CE 82.74, +1.0 미달로 **FAIL**. MaskedKD@98 83.12는 PASS.
- 13:54 c7fb3216 — 주 지표 허용 오차를 min(1 %p, KD 이득의 절반)으로 바꿨다. 이유: "고정 1 %p면 CE(teacher 토큰 0개)도 거의 통과한다".
- 13:57 / 14:10 boot STOPPED: "git push not authorized", "git pull failed"(3cde5bf4, 6a2727b8). 이 설정에서는 라운드가 하나도 돌지 않았다. 20:48까지 커밋 공백 6.6시간.

**10-30 20:56 설정 C 전환 (cad1d94d, 리셋 606c5a72):**
- Waterbirds를 탐색, CUB를 일반화 무대로 했다. 레시피는 aim-lab-test-5(100 epoch, warmup 5, min lr = lr/100).
- 평가에 그룹별 정확도와 최악 그룹 정확도(WGA)를 넣었다.
- 관문 조건: 정확도 +1 또는 WGA +2. 주 지표는 정확도가 KD 이득의 절반 안이고 WGA가 max(1, 2σ) 안일 것.
- 기준선에 attention rollout을 넣었다(주장은 rollout을 이겨야 한다). K는 49·29·12.
- BOOT_STATUS(UTC):
  - 12:35 Waterbirds teacher val 93.41, WGA 64.66.
  - 13:59 관문 PASS(seed 0·1·2): Full 90.83 vs CE 89.32, MaskedKD@98 90.69.
  - 15:00 CUB teacher val 84.67.
  - 18:19 CUB 2단계 관문 FAIL(seed 1): Full 82.83 vs CE 81.00, MaskedKD@98 83.50 — MaskedKD가 Full보다 높아 "within 0.5" 조건에 걸렸다. "stage 2 stays closed; human decision".
- 10-30 23:05 R1(14:05 UTC)부터 10-31 19:30 R67까지 Waterbirds 탐색을 했다(H-W1–H-W34).
  - gradroll@12: 3-seed로 MaskedKD@12 대비 +3.78/+36.84(acc/WGA).
  - suffdisc@12: final에서 CLAIM_REFS 6개를 WGA로 모두 이겼다. 그러나 감사 PASS를 받지 못했다.
  - 자세한 내용은 2절.
- DAILY 10-30: MaskedKD@12 WGA 23.31 < random 33.83. 신호 없는 center가 K=12에서 강한 기준선이다(2-seed 54.14). gradroll@12 seed 0 screen 60.90, final s1 63.16. suffdisc@12는 center 대비 2-seed +7.14.

**10-31 (Waterbirds 감사 막힘 → CUB 전환):**
- 10:17–15:10 suffdisc 감사가 반복해서 막혔다(01:17–06:10 UTC, FAIL 1회와 NEEDS-MORE 여러 번). 자세한 내용은 7절.
- 12:57(03:57 UTC) 감사관이 "final seed 1–3이 승격 전 screen에 이미 쓰였다"고 지적했다. 하네스가 tier와 관계없이 seed를 똑같이 넣기 때문이다. 에이전트는 주장 1을 철회하고 새 seed 4–6으로 H-W30을 등록했다.
- 16:52 9c99bbaf — 사람이 주장 타당성 규칙을 넣었다.
  - 감사 증거에 전체 job 이력을 붙인다.
  - screen seed 1·2·3을 금지하고 잡음 seed는 4·5로 한다.
  - CUB 관문은 "MaskedKD@98 ≥ Full − 0.5, 시드 평균"으로 바꾼다.
- 17:01 eb0e3ff0 — 재계획.
  - 1단계를 CUB, 2단계를 Waterbirds로 바꿨다.
  - 관문과 주 지표는 평균 정확도만 본다. WGA는 진단용으로만 남긴다.
  - 주장은 3 seed 이상으로만 한다.
  - CE lr sweep(5e-5/1e-4/3e-4)을 추가했다.
- 17:13 R57(08:13 UTC) — 에이전트가 재계획을 받아들였다. 그런데 같은 시각 autosave 커밋 c5753fd2(round 55 autosave)가 사람 커밋 9c99bba·eb0e3ff의 잠금 파일 변경을 되돌렸다. 에이전트는 R58(491f447e)에서 이것을 TAMPER로 표시했다.
- 19:39 fd1f96f3(10:39 UTC) — switch: stage 1 = waterbirds. 그러나 relock 중 테스트가 실패해 STOPPED.
- 19:46 85a0f776 — switch: stage 1 = cub.
- 19:42 42906db5 — 사람이 되돌려진 재계획을 복원했다("researcher may not pull or push").
- 20:09 CUB student lr sweep: 5e-5 77.67 / 1e-4 80.83 / 3e-4 78.67 → 1e-4.
- 20:49 CUB 관문 seed 0: Full 82.17 vs CE 78.67. MaskedKD@98 81.00이 FAIL.
- 22:01 seed 0·4·5 평균으로 PASS: Full 82.17, CE 80.83, MaskedKD@98 82.56.
- 22:03 R68부터 CUB 탐색을 시작했다(ed1352c1).
- 20:29–20:31 QUEUE(24c85038·c284c025·c43df77a): 참고 이론(Allen-Zhu & Li multi-view)과 사람의 이전 TrustMask 실험을 소개했다. "screen run 딱 1개만 TrustMask 발전형에 쓴다"(→ H-C14·trustfilt).
- 20:46 38efc2fb — `ctx.teacher_map`(캐시된 teacher 지도)과 `teacher_topk` 기준선을 추가했다.
- 22:15 4a6deb76 — MaskedKD@98 조건만 실패하면 bootstrap은 계속 간다.
- QUEUE 22:20: CUB seed 0의 KD 이득은 +3.5 %p로 충분하다. MaskedKD@98이 Full보다 1.17 낮은 것은 "kept as a finding"으로 남긴다.
- 2단계 Waterbirds 관문: 10-31 22:26 FAIL(Full 91.33 vs CE 90.08, MaskedKD@98 90.33). 11-01 05:12 "kept as a finding"으로 진행했고, K=29·12 기준선 15개를 넣었다.
- DAILY 10-31:
  - CUB screen 3-seed에서 K < 98로 허용 오차(81.50) 안에 든 것은 lateroll@49(82.11) 하나다.
  - H-C4: 같은 K 안에서 가린 teacher TCKD는 student 순위와 맞는다.
  - H-C5–H-C13: 그 신호로 만든 방법 근거는 모두 기각됐다.
  - K=12에서는 모든 선택기가 CE보다 낮다.

**11-01 (스케줄러 정지, 질문 전환):**
- 11-01 05:21 KST(10-31 20:21 UTC)부터 11-01 14:20 KST(05:20 UTC)까지 GPU 스케줄러가 멈췄다(R100–R108). 그래서 H-C14와 기준선이 돌지 못했다.
- 14:04 63cc33bd — 하네스 코드가 바뀌면 스케줄러가 다시 실행되고, 루프가 사라진 스케줄러 세션을 다시 띄운다.
- 05:10–05:16 사람 커밋들:
  - ce5b160e: 2단계도 MaskedKD@98 조건만 실패하면 진행.
  - 93079db8: 루프가 `--autostash`로 pull.
  - c655a44b: 2단계 기준선이 이미 있는 run을 다시 쓴다.
  - ab57bd97: report CLI 테스트.
- 19:16 97b3249f — 연구 질문 전환(이미지별 teacher 토큰 예산).
  - `observe(fb)`, `allocate`, `keep_by_counts`를 추가했다.
  - 기준선 5개 ALLOC_REFS를 추가했다(rand_alloc, dynkd, sal_ratio, kd_sched, ent_weight).
  - lateroll은 주장 대신 "가장 강한 고정 K 기준선"으로 확정했다.
  - 19:20 292ef47e 보충: 해석 신호와 비해석 신호를 같은 조건에서 비교한다.
- 약 21:28(R130, 12:28 UTC) — H-C22 0단계에서 H1이 거짓으로 나와 "방향 종료"를 기록했다(L1629, 2aa93145).
- 22:40 QUEUE / 23:40 faeb3cd4 — 사람 판단: 실패 모양 자체가 결과다(배분 여유가 "일부 이미지에 teacher 전체, 나머지 없음"에서 나온다). `rand_dyn` 기준선과 스케줄러 좀비 수정. "전부/없음 집중을 학습으로 확인"(H-C23–H-C30).

**11-02 (Aircraft 전환):**
- 08:50 QUEUE / 12:35 8f67ca56 — 이미지별 예산 방향을 닫았다.
  - `config.STAGE2 = "aircraft"`(FGVC-Aircraft 2013b, 100 variants, train 5967 / val 700 / test 3333, 아래 20px 띠 제거).
  - stage2_boot가 데이터·teacher·관문·기준선을 자동으로 준비한다. `STAGE2_MAX_RUNNING` 1 → 3.
  - 할 일: Teachability 정리, lateroll 감사 요청, CUB 효율 곡선, Aircraft 이전 검증(판정 규칙을 미리 적었다).
  - 금지: 데이터셋별 상수·분기, Aircraft val로 하이퍼파라미터 고르기.
- 13:37 Aircraft 다운로드 실패. robots.ox.ac.uk 접속이 안 돼 `curl: (28)`(BOOT_STATUS 04:37 UTC) → 13:44 bb22ead8에서 HF 미러와 curl 연결 timeout 추가. 14:24 teacher 실패로 STOPPED.
- 20:54 75d8a5c9 — teacher 미세조정이 job 4개 옆에서 OOM. 미세조정 전에 실행 중인 job을 기다리게 바꿨다. 실패하면 잠금 파일 state/recipe.json을 복원한다(이 파일 때문에 루프가 멈췄었다). 루프 커밋 공백은 7.37시간(05:07–12:30 UTC).
- 21:30 Aircraft teacher val 77.43.
- 22:22 Aircraft 관문 seed 1: Full 68.29 vs CE 66.00, MaskedKD@98 67.14(FAIL, "kept as a finding"). K=29·12 기준선 15개를 넣었다.
- 14:10 / 14:30 QUEUE, bb22ead8·ec9225fa — 감사 묶음 보강: past locks, 잠금 파일 diff, PROPOSALS, selector 이력.

**11-03 (lateroll Aircraft 이전 → TrustMask → 마감 계획 → 정지):**
- 11:28–11:32 3e6a7748(묶음 순서) / 4aa38178(`STAGE2_PREAUDIT`에 lateroll) — 감사 PASS 없이 Aircraft lateroll@29 final s1–3을 낸다.
- 15:54 a5e2e919 — `submit.stage2_rule`이 `kd_only` 관문을 쓴다(H-A20 재제출). 감사 묶음 한도 400k.
- R246(약 16:00 KST) H-A20: Aircraft lateroll − rollout −0.14 → "CUB 특화".
- 16:41 f4ef803d — TrustMask 강화 방향. Aircraft 탐색 모드, GPU 4개 전부.
- 16:46–17:25 a8c6fe33 / 3b236f94 / 82d1a6a9:
  - 가까운 선행연구를 정리했다(LeaF NeurIPS 2025, MaskedKD 커리큘럼 주장, Token-Pruned Pose).
  - 판정 기준은 MaskedKD 대비다.
  - TrustMask를 구조로 삼아 버전을 반복한다(v0 = trustfilt).
- 17:52 2756ce14 / 18:25 ebb41bdf — 범용성 기준(Aircraft·CUB 둘 다). `Feedback.teacher_ok`. 이미지별 토큰 수는 노트 방식대로(0.67K/K/1.33K).
- 20:15 4d73898b — Waterbirds에 맞춘 설계 금지.
- 20:20 43870f96 — Caltech-256 held-out(20 epoch, final 전용). 11/4 마감 계획: 11:00 동결, 16:00 전 결과.
- 21:30 Caltech teacher val 92.6.
- 22:15 Caltech 관문 seed 1: Full 84.35 vs CE 83.31, MaskedKD@98 83.81(FAIL, "kept as a finding"). 기준선 격자는 내지 않았다.
- 23:11 d8680df3 Waterbirds 폐기 → 23:13 b0e849b4 동결 전 세 실험(A·B·C) → 23:25 225fd25d 일시 정지.
  - 정지 때 대기 job 11개를 지웠다.
  - A·B·C를 철회했다.
  - 동결과 Caltech 제출을 보류했다.
- 23:27(14:27 UTC) 에이전트가 정지 커밋 약 2.5분 뒤 job 24개를 제출했다(76e1f93d). R264에서 지웠다. rebase 충돌로 R264–R276이 STUCK됐다.

**11-04 (세 게이트 → CelebA 실패 → 분석만):**
- 01:32 f633170f — 새 틀과 세 게이트. Waterbirds 폐기를 취소했다(`RETIRED = ()`).
  - `cub_lt` 데이터셋(클래스 100–199의 train을 20%로 줄임, CUB teacher 공유).
  - `maskedkd_frozen` 선택기(사람이 씀).
  - 새 선택기 금지.
- 02:12–02:44(17:12–17:44 UTC) 에이전트의 cub_lt 준비가 무인 모드 권한 거부로 두 번 막혔다 → STUCK. 사람이 08:37에 준비했다(3d08f22e).
- 03:48(R281) 게이트 1 판정. 이어 감사 P2 FAIL, P1 NEEDS-MORE가 반복됐다.
- 08:37 3d08f22e — 게이트 2를 지금 낸다(v0·ToMe 추가). 후보를 v0로 바꿨다(게이트 1 사후 관찰).
- 08:38 064cef40 — 감사 묶음에 selector_sha 요약을 넣었다.
- 08:46 2d9fdc9c — 멈춘 rebase를 중단하고, 실패하면 rescue 브랜치를 만든다.
- 08:59 0a4ef071 — CelebA(금발, 지름길 = 남성, train 12%, 그룹당 2000장 상한, final 30 epoch, teacher 8 epoch).
- 09:02 e002d100 — `trustfilt_attn`, `trustfilt_pure` 선택기를 추가했다.
- 09:04 08a1945e / 09:07 f4efa3d9 — lateroll 대조, CelebA 먼저.
- 09:08(00:08 UTC) CelebA 데이터 준비 실패(HF parquet 다운로드 중)로 boot STOPPED. 루프 종료까지 그대로였다.
- 09:00 아침 요약(R305, L1278–1289), 14:00 중간 요약(R327, L3–10).
- 11:50–21:21 KST 학습 job: H-A57, H-A59, H-A60, H-A66–H-A70. CelebA boot가 멈춘 상태라 QUEUE 09:15 순서(CelebA 먼저)를 벗어나 냈다. 마지막 학습 결과는 H-A70(6a11ca0b, 12:21 UTC = 21:21 KST).
- 21:58(R360, 12:58 UTC)부터 학습 없는 분석만 냈다.

**11-05:**
- 분석 H-A102–H-A204가 이어졌다. 11:59 KST(R444)부터는 Caltech-256 분석이다(H-A180–H-A194).
- 큐가 빈 채 GPU가 쉰 시간은 R392에서 325분, R468에서 약 1151분이다.
- 16:42 마지막 결과 커밋은 H-A204(c79100ba)다. 16:43 070ba8ae로 루프를 닫았다(END_DATE 2026-11-05, 새 job 금지, 종료 요약 지시).


## 2. 가설 목록

### 2.0 개수와 읽는 법

**가설 id 개수 (모두 서로 다른 id):**

| 계열 | 개수 | 설명 |
|---|---|---|
| CIFAR 설정 | 5 | H1–H5 |
| Waterbirds | 33 | PROGRESS에 32개(H-W1, H-W2, H-W5–H-W34)가 있다. H-W3은 git 커밋 제목에 "H-W1..3"으로만 나온다. H-W4는 어디에도 없다. |
| CUB | 38 | H-C1, H-C1a, H-C2, H-C2a–d, H-C3–H-C33 |
| Aircraft 이후 | 204 | H-A1–H-A204, 빠진 번호 없음 |
| **합계** | **280** | |

- id와 별도로, 이름만 있는 방법·버전·기준선도 표에 따로 적었다. 예: TrustMask v0/v1/v2/v2r/v3/v1m/v1s, gradroll, suffdisc, lateroll, sinkfree, dynkd, rand_dyn, mix_dyn, conceptcov, Codex IDEA 1·2. 이런 것이 약 40개다.

**2.2–2.8의 표:**
- 하위 에이전트가 PROGRESS 구간마다 만든 표를 시간 순서로 실었다(오래된 것부터).
- 열은 같다: ID | 날짜·라운드 | 데이터셋 | 주장·예측 | 대표 run | 핵심 수치 | 판정 | 실패·중단 이유/해석 | 출처.
- 각 표 아래에 그 구간의 "하네스·도구 변경/추가" 목록이 있다.
- 같은 id가 두 구간에 걸치면 두 표에 모두 나온다. 예: H-C32, H-A37–H-A39, lateroll@29 감사 주장. 뒤쪽 표가 최종 판정이다.
- 커밋 해시 색인(사전 등록 커밋과 결과 커밋)은 2.2절(10-29~11-03)과 부록 B(11-03~11-05)에 있다.

### 2.1 계열별 요약 (판정과 그만둔 이유)

| 계열 | id | 무대 | 무엇을 주장/검증했나 | 결과·판정 | 그만둔 이유 |
|---|---|---|---|---|---|
| 신호 충실도 (CIFAR) | H1–H5, gradattn, toknorm | CIFAR-100 | 해석 신호(층별 CLS attention, rollout, GAE, grad×attn, 엔트로피 기여도, 토큰 노름)로 고른 토큰이 가린 teacher를 Full에 더 가깝게 하는가 | K=49에서 fid_kl 순위는 center 0.905 < toknorm < cls_L0 < random 1.281 < … < MaskedKD 1.634 < gradattn 1.679. 주목도 신호는 random보다 못했다. 선택기를 제출하지 않았다. | 설정 자체를 폐기했다(KD > CE 체제 없음). |
| 공간·지름길 진단·대리 지표 (Waterbirds) | H-W1–H-W15, H-W17 (adaroll), H-W23 (conceptcov) | Waterbirds | 배경 토큰, register 토큰, 장소 탐침, 대리 지표가 MaskedKD의 소수 그룹 붕괴를 설명하는가 | H-W1 지지(anti 65.22/3.01). H-W5는 평균 정확도만 설명. H-W7: L11이 장소 정보를 가장 많이 넘긴다. H-W8: 선택기↔student 되먹임으로 자기 대리 지표가 낫다. H-W12: 분석에서는 맞았으나 screen에서 실패. H-W13·H-W15: 대리 지표 일반화 실패. H-W17 adaroll·H-W23 conceptcov 닫음. | 대부분 판정 뒤 닫음(표 2.2). |
| gradroll / gradrep | H-W16, H-W18, H-W21 | Waterbirds | 기울기 가중 rollout@12 | 3-seed로 MaskedKD@12 대비 +3.78/+36.84(acc/WGA). grid·random도 이겼다. | 노벨티가 없다(rollout도 같은 이득). CLAIM_REFS를 다 이기지 못해 감사 요청을 하지 않았다(L2852). |
| suffdisc / suffstride / jitdisc / attnwin | H-W9 (attnwin), H-W11, H-W19, H-W20, H-W22, H-W24–H-W34 | Waterbirds | student 충분성으로 원판 위치를 고른다 | final에서 CLAIM_REFS 6개를 WGA로 이겼다. 새 seed 4–6에서도 maskedkd 대비 WGA +39.60(H-W30, H-W31 재현). H-W32: 같은 비용이면 center@49에 진다. H-W33: full 대비 재현 실패. | 감사 FAIL 1회, NEEDS-MORE 약 11회 → STUCK. 승격 전 seed 재사용 문제로 주장 1을 철회했다. 사람(10-31 17:30): **위치 편향**이라 주장 대상에서 뺐다. |
| CUB 이전 분석 | H-C1–H-C2d | CUB (Waterbirds 시기) | 가린 teacher soft label 충실도, rollout 깊이(roll6 > roll0, s* = 6), 대리 지표 | H-C2b: 9/9 student에서 roll6 > roll0. H-C2c: 17/18 칸. 이것이 lateroll의 근거가 됐다. | – |
| lateroll과 rollout 변형 | H-C3, H-C10–H-C13, H-C18–H-C21, H-C30–H-C32 | CUB | 블록 6–11 rollout(lateroll), sink 제외, 층 범위 조절 | lateroll@49 screen 82.11만 허용 오차(81.50) 안. lateroll@29 screen 82.00, final 81.39(maskedkd 대비 +1.17 [+0.75, +1.58]). Parent check(rollout 대비 +1.06 < 2.69)를 통과하지 못해 승격하지 않았다. | 사람(11-01): "이득이 이미지 몇 장 수준, 층 범위 조절은 EViT 계열에서 흔해 노벨티 없음". 고정 K 기준선으로만 남겼다. 감사는 STUCK. |
| 가린 teacher 신호 기반 방법 근거 | H-C4–H-C9, H-C11, H-C13 | CUB | TCKD 보존이 student 순위를 예측(H-C4 참, ρ −0.694)한다면, 그 신호로 토큰 한계 기여(C5), 특징 새로움(C6), 이미지별 K(C7), NCKD(C8), 확신-오답(C9), sinkfree screen(C11), 고정 성분(C13)을 만들 수 있는가 | H-C4만 참이고 나머지는 기각. H-C10(sink 진단)은 예측이 맞았지만 방법으로서 이득이 없었다. | DAILY 10-31 #3 |
| TrustMask 기본형 | H-C14, H-C15, H-C16, H-C17 | CUB | teacher 지도로 거르기, 클러스터, Gumbel | trustfilt@29 81.33 < lateroll 82.00. H-C15 P1 참이지만 인과는 아니다. H-C17 P1 거짓 → Gumbel 선택기를 만들지 않았다. | 사람 지시 "1개만 시험". |
| 이미지별 예산 (해석 신호 vs 학습 상태) | H-C22 | CUB | H1: 이미지마다 필요한 K가 크게 다르다. H2: 싼 신호로 예측할 수 있다. H3: 오라클 배분에 여유가 있다. | H1이 5개 student 모두 거짓(K* 분위 [0, 0, 0, 0, 49~64]). H3 5/5 참. | 사전 등록 규칙대로 "방향 종료". 실패 모양은 "대부분 0으로 치우침"이었다. |
| 전부/없음 집중 | H-C23–H-C29 (dynkd, rand_dyn, align_dyn, kdhist_dyn, mk_halfkd, mix_dyn) | CUB | 적은 teacher 예산을 소수 이미지에 통째로 주는 편이 MaskedKD 고정 비율보다 낫다 | H-C23 P1 참(rand_dyn > maskedkd@29), P3 K=12 +4.17. 그러나 rand_dyn ≈ CE 수준이다. 선택 신호는 무작위를 넘지 못했다(P2). H-C25 교차점은 K=49 근처. H-C27 K=98 재현. H-C28 KD 이득 +1.37 재현. | 사람(11-02 08:50)이 닫았다. "같은 총비용에서 CE를 이기는 것은 teacher를 모든 이미지에 주는 고정 K뿐"(L1776). |
| 효율 곡선 | H-C30–H-C33, H-A15, H-A16 | CUB | lateroll의 K별 곡선, 같은 총비용 비교, 실제 시간 비용 | H-C31 G1 +0.50 [−2.73, +3.73](불확실), G2·G3 틀림 → FLOPs 주장 없음. H-A15: lateroll@29가 maskedkd@29보다 시간 14% 느림. H-A16: 싼 경로로도 해결되지 않음. | – |
| Aircraft 대리 지표·충실도 | H-A1–H-A14, H-A17–H-A19, H-A21–H-A24 | Aircraft, CUB | CUB 대리 지표 결과가 Aircraft에서 재현되는가 | H-A1 18/18 칸 재현. H-A2는 K=12에서 실패. H-A11은 K=98에서만. H-A22: K=12에서는 KD가 CE보다 낮다. H-A23·H-A24: rollout > random. | 대리 지표 계열은 R222에서 확장을 멈췄다. |
| lateroll 이전 검증 | H-A20 | Aircraft | CUB에서 고른 lateroll@29가 Aircraft로 이전되는가(규칙을 미리 적음) | lateroll − maskedkd +1.00 [−3.97, +5.97], − rollout −0.14 → **"CUB 특화"** | lateroll 방향을 닫았다. |
| TrustMask 버전 | H-A25–H-A36 (v0, v1, v2, v2r, v3 후보, v1m, v1s) | Aircraft + CUB | 사람 노트를 바탕으로 shared/gap/pruned와 신뢰 가중치, 이미지별 토큰 수 | v0 Aircraft: rollout 대비 필터 이득 없음(H-A25). gap은 해롭다(H-A26). v1(coverage 가중): Aircraft +1.76 [−2.50, +6.03], CUB +1.06 [−1.03, +3.14] → 두 데이터셋 모두 높은 경향이나 불확실, 채택 안 함. v2(0.67K/K/1.33K): CUB +0.94 [−1.99, +3.88], v2 ≈ v2r. Aircraft는 미실행. H-A32 신호 2: 오답은 지속되지만(ρ 0.93) 토큰을 더 줘도 고쳐지지 않는다. | 정지(11-03 23:30). A·B·C 철회. 채택 기준을 통과한 버전이 없다. |
| 되먹임 고리 게이트 | H-A37(게이트 1), H-A38(게이트 3), H-A39(게이트 2) | Waterbirds, cub_lt | 1: teacher가 고르면 더 나쁘다, 신뢰 가중치가 처방이다. 3: online − frozen. 2: cub_lt tail. | 게이트 1 P1 불성립(−2.01 [−6.32, +2.31]) → 노벨티 근거 없음. P2 성립(+23.81). v1 ≈ rollout(+0.25) → "처방은 rollout". 게이트 3 성립(−22.81). 게이트 2 P1 성립(+6.33 [+1.72, +10.94]), P2는 평균만, P3 불성립. | 감사 P2 FAIL(WGA 단독은 이 연구 질문의 주장이 아님), P1 STUCK. |
| v0 사후 관찰과 확인 | H-A57, H-A59, H-A60, H-A66–H-A70 | Waterbirds, cub_lt | v0(teacher 영역 + lateroll)가 게이트 1의 답인가 | H-A59 확인 실패(v0 − teacher_topk +6.01 [−0.46, +12.48]). H-A57·H-A68: Waterbirds에서는 teacher 영역이 lateroll 위에 더한다(+8.77, +7.76). cub_lt에서는 아니다(H-A67 −2.44). H-A66: cub_lt에서는 "물려받음". H-A69 cub_lt "영역이 전부". H-A60·H-A70: pure와 @20은 더 싸게 같은 강건성을 내지 못했다. | v0는 사후 관찰로 남았다. |
| 학습 없는 분석 | H-A40–H-A56, H-A61–H-A65, H-A71–H-A204 | Waterbirds, cub_lt, Aircraft, CUB, Caltech-256 | 기제(되먹임 내용·위치·블록), 표현(NCM·머리), 보정(NLL·ECE), 충실도와 정확도의 연결, sink, iso-KL 토큰 예산, 수축 질량 배분 | 6절 참고. 마지막 H-A202–H-A204: student lateroll은 teacher 쪽 rollout보다도 낫고, KD 학습과는 거의 무관하다. | CelebA 준비 실패와 새 선택기 금지 때문에 분석만 했다. 에이전트가 직접 "학습 없는 분석 줄기는 사실상 다 소진됐다"(L261, L277)고 적었다. |


### 2.2 CIFAR 설정(H1–H5)과 10-29~11-03 커밋 색인 — 출처: git log 630–1258행

(하위 에이전트가 해당 구간을 전부 읽고 만든 표. 원문 행 번호·커밋은 각 행의 마지막 열.)

#### tbl_G — gitlog.txt 630-1258행 (2026-10-29 ~ 11-03 05:20 UTC) 표 정리

- 시각은 UTC(+0000)로 적었다. cjh 커밋만 +0900이다.
- "r"은 [claude] 라운드 번호다.
- 수치와 인용은 커밋 제목을 그대로 옮겼다. 초기 라운드의 제목은 영어 원문 그대로 두었다.
- Waterbirds 수치는 "acc/WGA" 쌍이다.

##### 1. CIFAR 설정 (설정 A, 10-29~10-30): H1-H5와 초안 방법

| ID | 커밋 | 날짜 | 내용·수치 | 판정 |
|---|---|---|---|---|
| H1-H3 | 598ced12 | 10-30 00:31, r1 | "signal-fidelity analysis queued, proposals H1-H3" | 개별 판정 없음 |
| gradattn | 433a45b3 | 10-30 01:33, r2 | "seed sigma 0.31 (threshold 0.62), gradattn selector drafted (trysel ok, not queued)" | 초안만 작성, 큐에 넣지 않음 |
| H4 | 9134e8d5 | 10-30 01:42, r3 | "fix signal_fidelity grad bug and priority, add entropy-attribution signals (H4)" | 판정 없음 |
| H5 | 06f35f20 | 10-30 01:46, r3 | "H5 toknorm drafted" | 판정 없음 |
| toknorm | 06f35f20 | 10-30 01:46, r3 | "signal-fidelity analysis done (center >> toknorm > random > maskedkd)" | 초안만 작성. 02:35에 설정이 리셋됨(f35d497a) |

##### 2. 커밋 색인 (H-W, H-C, H-A1~H-A24)

- "큐:"는 별도의 사전 등록 커밋 없이, 분석이나 run을 큐에 넣은 커밋을 뜻한다.
- "–"는 커밋 제목에서 찾을 수 없다는 뜻이다.

###### 2a. Waterbirds (설정 C, r1-r67)

| ID | 사전 등록 커밋 | 결과 커밋(들) | 날짜·라운드 | 커밋 제목의 결과 요약 (수치 그대로) |
|---|---|---|---|---|
| H-W1..3 | 72f98dac ("hypotheses H-W1..3") | ca776278, f635ee4c | 10-30 14:07 r1 → 15:24 r2 | "block-9 CLS attention keeps masked-teacher WGA (72 vs 47 at K=49)"; "L9 > L11 everywhere, L9 masked teacher beats full teacher WGA". 개별 판정 없음 |
| H-W6 | – | 1daea679 | 10-30 16:02 r4 | "register tokens do not explain MaskedKD WGA loss (H-W6 rejected)" → 기각 |
| H-W7 | – | d88bae97 | 10-30 16:31 r5 | "place probe supports H-W7 at teacher level" → teacher 수준에서 지지 |
| H-W8 | 큐: d88bae97 | 29b043d8 | 10-30 17:12 r7 | "train-condition hypothesis rejected (cause is selector->student attention feedback; self proxy ranks K=49 correctly)" → 기각 |
| H-W9 | 큐: c6bcafda | 29b043d8 | 10-30 16:55 r6 → 17:12 r7 | "H-W9 window rejected" → 기각 |
| H-W10 | 큐: 29b043d8 | 48ad1c9f | 10-30 17:32 r8 | "self worst-group KL is best proxy (\|rho\| 0.94)" → 지지 |
| H-W11 | 큐: 48ad1c9f | 3117ea62 | 10-30 17:44 r9 | "student sufficiency only weakly transfers to teacher (rho 0.25-0.30, no WGA gain)" |
| H-W12 (priorroll) | 큐: 3117ea62 | c81f4dc4; e6ae7b72; 55c8fda9; 9d21815d | 10-30 17:52 r10 → 20:00 r18 | 분석 "H-W12 supported". 방법은 "rejected at K=29 (60.15 vs rollout 65.41) and ties center at K=12". seed-1 결과 "63.16 vs priorroll 60.90, center 57.89". "priorroll closed at K=12" → 종료 |
| H-W13 | – | e6ae7b72 | 10-30 18:28 r11 | "self-KL proxy fails out of sample" → 실패 |
| H-W14 | – | e6ae7b72 | 10-30 18:28 r11 | "cutmix/mixup fidelity does not explain it" → 기각 |
| H-W15 | 큐: 640cc086 | 602af697 | 10-30 18:36 r12 → 18:43 r13 | "shortcut-inheritance rejected (fix_fw rho 0.64, K=29 order wrong)" → 기각 |
| H-W17 (adaroll) | 큐: bbb71738 | c8d2fc9d | 10-30 19:28 r15 → 20:18 r19 | "adaroll@49 UNPROVEN vs rollout, closed" → 종료 |
| H-W19 (jitdisc) | 큐: 9d21815d | 4b2b04bb | 10-30 20:00 r18 → 20:27 r20 | "jitdisc@12 2-seed 88.53/53.01 (= center; suffdisc 61.28 gain is not position jitter, H-W19 rejected)" → 기각 |
| H-W20 | 큐: 0c7bc4ec (suff_teacher_align) | 48963286 | 10-31 00:34 → 00:42 r37 | "supported (... rho +0.03..+0.09 vs center, rises e25->final)" → 지지 |
| H-W21 | – (분석 gradroll_seeds, cb9dc97b) | c68d0a09 | 10-30 23:23 r33 → 23:31 r34 | "seed 3 hard for all methods" |
| H-W22 | – | ea2b3b26 | 10-31 00:26 r36 | "pass (suffdisc vs center screen 4-seed paired +1.35/+10.15, all seeds positive; s2 90.24/62.41, s3 89.99/68.42)" → 통과, suffdisc@12 final 제출 |
| H-W23 (conceptcov) | 큐: eb4a174b | 0c7bc4ec | 10-31 00:07 r35 → 00:34 r37 | "conceptcov@12 s0 81.82/27.07 <= rollout 45.11 -> family closed" → 종료 |
| H-W24 | 큐: 60941863 (suffdisc r=1) | 7e6c3748 | 10-31 01:16 r38 → 01:55 r40 | "suffdisc r=1 closed (vs center WGA +1.88 < 2.45, cost caveat stays)" → 종료 |
| H-W25 | 큐: 60941863 (suffdisc@29 s0) | 34849eaf | 10-31 02:10 r41 | "suffdisc@29 s0 90.16/61.65 below rollout/center by threshold -> K=12-only caveat confirmed" |
| H-W26 | 큐: 560feb87 | a7cbd278 | 10-31 01:26 r39 → 02:19 r42 | "suffdisc@49 s0 90.24/60.90 below rollout@49 by 3.76 WGA -> K=12-only caveat confirmed" |
| H-W27 | 큐: 34849eaf | 9db50b0b | 10-31 02:10 r41 → 02:27 r43 | "supported (jitdisc vs suffdisc WGA all 4 seeds negative, mean -9.03)" → 지지 |
| H-W28 | 큐: 9db50b0b | c3f2291c | 10-31 02:27 r43 → 02:56 r44 | "suffdisc@29 s1 91.74/71.43 beats center/rollout by >2.45 WGA -> K=29 now undecided" |
| H-W29 | 큐: c3f2291c | d672e3eb; c0fe5be9; 3078e904 | 10-31 03:35 r45 → 04:05 r47 | center 결과는 "s2 89.49/62.41, s3 89.91/60.15", "suffdisc@29 vs center WGA -0.76/+13.54/+1.50/+5.26 (mean +4.89)". rollout 대비는 "WGA mean +2.44 < 2.45 -> K=29 indistinguishable from rollout" |
| H-W30 | 3078e904 | 4e5db31e; 4719276f | 10-31 04:05 r47 → 05:12 r49 | maskedkd는 "@12 s4 84.49/20.30, s5 84.74/18.80". 결과는 "replicated on fresh seeds 4-6 (suffdisc-maskedkd @12 acc/WGA +5.50/+37.59, +5.42/+45.86, +4.17/+35.34)" → 재현 |
| H-W31 | 4719276f (31c61e03: "prereg commit came after submit") | adb9fb82; 08114865; 16cf9645; edd7556e | 10-31 06:09 r50 → 07:08 r53 | 각 기준선 대비 평균은 rollout "+1.72/+10.52", center "+1.11/+5.26", tome "-0.08/+10.53, WGA-only", grid "+5.14/+24.56", random "+5.37/+27.32". 결론 "all 6 CLAIM_REFS replicated" |
| H-W32 | 7a7bb66d | 203713d6; 405816e3; c9a9091a; f9de4eed | 10-31 06:40 r52 → 08:11 r57 | "suffdisc@12 beats maskedkd@49 at lower cost (mean +0.92/+10.27), no same-cost win over center@49 (s4 -0.92/-6.77)". center@49 대비는 s5 "-0.75/-5.26", s6 "90.49/62.41", 3-seed "-1.08/-5.26" |
| H-W33 | edd7556e | 491f447e; bc5c86dc; 3c34b463; 372cdfcd; 53c45f72 | 10-31 07:08 r53 → 09:21 r63 | full@196 s4 "91.16/71.43"; suffdisc@29 s4 "90.99/65.41 (vs full@196 s4 -0.17/-6.02)"; s5 "90.08/62.41"; full@196 s5 "89.99/61.65 (vs suffdisc@29 s5 +0.09/+0.76)". 모두 "not a claim" |
| H-W34 (suffstride) | 09757960 (아이디어 기록 405816e3) | c9a9091a(제출); 53c45f72 | 10-31 07:44 r56 → 09:21 r63 | "suffstride@12 s0 submitted (11.86 GFLOPs/img)". "H-W34 s0; not claims" → 판정 없음 |

###### 2b. CUB (r57-r236)

| ID | 사전 등록 커밋 | 결과 커밋(들) | 날짜·라운드 | 커밋 제목의 결과 요약 (수치 그대로) |
|---|---|---|---|---|
| H-C1 | 3c4522f4 ("H-C1 analysis design logged") | – | 10-31 08:13 r57 | 판정 없음. 나중에 H-A6에서 비교 기준으로 쓰임 |
| H-C1a | 654d26d6 | 491f447e(제출); 680bb32b | 10-31 08:27 r58 → 09:02 r62 | "P1 false (CUB loss mostly TCKD), P2 true but rollout matches gxi at no backward cost" |
| H-C2 | – | 680bb32b ("H-C2 idea logged") | 10-31 09:02 r62 | 아이디어만 기록 |
| H-C2a | a553d04e | a63961a0(제출); 79fd73ce | 10-31 09:21 r63 → 10:01 r65 | "H-C2a judged (P1 false)" |
| H-C2b | 79fd73ce | 95bab8fd; 9c7e836c(출력) | 10-31 10:01 → 10:05 r65 | "late-block rollout keeps CUB TCKD better than rollout/center/maskedkd on all 9 students, no centre bias". 이 결과에서 lateroll이 나옴 |
| H-C2c | 701ad911 | a5a2db9a(v1 CI 무효); 7e1f2088 | 10-31 10:13 → 10:16 r66 | "roll6 beats maskedkd/grid/center/random/tome on CUB TCKD with paired CIs at all K; vs rollout only K=12 certain" |
| H-C2d | 72b6984c | b1f6c0a9(제출); ed1352c1(중간); 0df2d13b/dcfc5aaf | 10-31 10:29 r67 → 13:27 r69 | 중간 결과 "rollout@12 s2 79.00 > maskedkd 78.00, random 76.00". 판정 "rollout-maskedkd@12 +0.33, uncertain" |
| H-C3 | 95bab8fd(첫 등록), 4c0ab158 | ed1352c1(제출); fc459faf; 97b28df9; 4bb0f582/45d3fdb0 | 10-31 13:03 r68 → 17:04 r91 | "lateroll@12 s0 78.33", "lateroll@29 s0 81.33" → "H-C3 rejected" |
| H-C4 | 0df2d13b | 4bb0f582; 45d3fdb0 | 10-31 13:27 r69 → 17:04 r91 | "H-C4 supported" |
| H-C5 | 4bb0f582 | 99d2ba5d(분석 수정); a1679748 | 10-31 16:53 → 16:57 r91 | "rejected" |
| H-C6 | a1679748 | e75b0cf6 | 10-31 17:00 r91 | "rejected" |
| H-C7 | e75b0cf6 | b5447c7c | 10-31 17:02 r91 | "rejected" |
| H-C8 | b5447c7c | 45d3fdb0 | 10-31 17:04 r91 | "H-C5..C8 analyses all rejected" |
| H-C9 | f7e21910 | 9496f5ec | 10-31 17:22 → 17:24 r92 | "P1 rejected, P2 held" |
| H-C10 | a624b9f8 | 2cd7e7d6; d9c6e661; 0f24bf92 | 10-31 17:42 r93 → 22:27 r102 | "P1,P2 held; ToMe r=0 ok", "H-C10 supported". DAILY 수정에서 "H-C10 held, not rejected" |
| H-C11 (sinkfree) | 2cd7e7d6 (+1cee6e35) | 8fd86730; c4260e45 | 10-31 18:06 r93 → 18:36 r94 | "P1,P2 wrong, no promotion", "not supported, sinkfree stopped" |
| H-C12 | 0ff238e9 | 53b3b514; a40e2c3a | 10-31 18:47 r95 → 19:38 r99 | "supported (lateroll@49 3-seed 82.11 within tolerance)", "no promotion (parent check)" |
| H-C13 | 53b3b514 | a40e2c3a | 10-31 19:36 → 19:38 r99 | "rejected" |
| H-C14 | a7900dcd | 5e6698a9(제출); 416d2983; 4bb00a07 | 10-31 20:20 r100 → 11-01 05:20 r109 | "rejected (rule c)" |
| H-C15 | 6059daf2 | f2a70c53(제출); 819adba3 | 10-31 22:27 r102 → 11-01 05:41 r110 | "H-C15 verdict". 판정 내용은 제목에 없음 |
| H-C16 (trustfilt) | 819adba3 | 7b350424; 80fdb7eb; 92ea1b19 | 11-01 05:41 r110 → 06:17 r112 | "rejected (TrustMask line ends)" |
| H-C17 | 92ea1b19 | 381fd46f; 075db772(버그 수정); 997a4f3f(재제출); 1e6049f2 | 11-01 06:17 r112 → 06:52 r115 | "rejected (P1/P2 false), lateroll@29 3-seed mean 82.00" |
| H-C18 | 717e29ee | be61b112 | 11-01 07:03 → 07:05 r116 | "P1/P2/P4 true, P3 false". 결과는 "STUCK on CUB parent-check threshold" |
| H-C19 | 6603dc53 | acebe539(제출); 864d066d | 11-01 07:17 r117 → 07:24 r118 | "rejected (P1 false)" |
| H-C20 | b9224624 | e5fb4a30(제출); 4035bac3 | 11-01 08:51 r122 → 08:58 r123 | "rejected (P1 false, concept coverage worse than random)" |
| H-C21 | 3a7f8ee4 | c93dcccb(제출); a2be4f33; fd860100 | 11-01 10:02 r126 → 10:43 r128 | "lateroll/maskedkd/rollout/random @20 s0", "H-C21 verdict". 내용은 제목에 없음 |
| H-C22 | a2be4f33 | fd860100(제출); 2aa93145 | 11-01 10:42 r128 → 12:28 r130 | "H1 false 0/5, H3 true 5/5 -> per-image budget direction ended per prereg" (여기서 H1/H3는 H-C22의 하위 예측) |
| H-C23 | 48898cad | b81fac42(제출); 04cae189; 06a92f08; 0667fd84 | 11-01 14:55 r138 → 17:38 r153 | "K=29 judged (P1 true, P2 false)". "P3 judged true (K=12 rand_dyn - maskedkd +4.17), rand_dyn ~ CE". 개별 run은 dynkd k29 "80.33"/"80.67", rand_dyn k29 s0 "80.83", rand_dyn k12 s0 "79.50", dynkd k12 s4 "81.00" |
| H-C24 | bf15ed24 | 8d95da71(제출); a39689c1; 4e3e789d | 11-01 17:47 r154 → 19:05 r158 | "Q1/Q2 false, Q3 uncertain" |
| H-C25 | 4e3e789d | 10a76918(제출); 2233d6cc | 11-01 19:05 r158 → 20:02 r159 | "R1, R2 true", "efficiency curve in RESULTS, await human direction" |
| H-C26 | 1a2c6829 | 2d230a69; 2da11d7d; 215df73f | 11-01 20:39 r160 → 21:13 r162 | "uncertain: coverage vs KD-weight dilution" |
| H-C27 | 3bf625b6 | 143488fb; 2c401550; 314e8f0f; 857f42f8; 870f3a9f; dac93116; 64671413 | 11-01 21:50 r163 → 23:06 r168 | "C1 재현 불확실, C2 재현" |
| H-C28 | dac93116 | 64671413(제출); 3ecdab7c; 955697c8 | 11-01 23:02 r168 → 23:48 r170 | E1은 "CE s6,7 기록". E2는 "Full s6,7 기록, KD 이득 재현" |
| H-C29 (mix_dyn) | 4ec930f3 | a41c4124; 246e578f; 8928bf49; 45031001 | 11-02 00:23 r171 → 01:24 r174 | K=29는 "M1 거짓·반대, M2 mix < rand_dyn". K=98은 "mix 81.33", "M3 앞 불확실·뒤 참, mix ≈ rand_dyn < maskedkd". 결과는 "종료" |
| H-C30 | 2e17f9ef | 00249c92; b9f7b3ab; 1fdf0f85; a36e5825 | 11-02 02:01 r175 → 03:15 r178 | rollout@98 s0 "81.17". rollout 판정 "F2 거짓 81.39, maskedkd > rollout". lateroll 판정 "F1 참 82.50, F3 maskedkd와 차이 불확실" |
| H-C31 | 17ef8f5f | 79fbf9ba; 5b80a027; 8856d265; 7f7d1b04; 6ad99b47 | 11-02 03:40 r179 → 17:07 r201 | s2 결과 "lateroll@49 82.33". 판정 "G1 +0.50 불확실, G2 lateroll@29−maskedkd@49 −0.28 예측 틀림(FLOPs 주장 없음), G3 틀림" |
| H-C32 | 0343e81a | dc4b20a2(제출); f372f158~a58ab888; 2991cebc | 11-02 22:50 r226 → 11-03 00:59 r234 | "E1 맞음 lateroll@12 78.78 < CE 81.00, E2 +0.50 [−0.60,+1.60]·E3 +0.28 [−1.68,+2.23] 차이 불확실" |
| H-C33 | c7dbafcf | f1541907(제출); c389bc12 | 11-03 01:36 r235 → 01:51 r236 | "CE final s1-3 평균 81.22", "C1 Full−CE +0.50 [−3.04,+4.04] 차이 불확실, C2 맞음; 허용 오차 0.25로 lateroll 최소 K 29→49" |

###### 2c. Aircraft와 분석 (r202-r243)

| ID | 사전 등록 커밋 | 결과 커밋(들) | 날짜·라운드 | 커밋 제목의 결과 요약 (수치 그대로) |
|---|---|---|---|---|
| H-A1 | 9cb3fefb | d4f30677(제출); 62a3ebc5/df0003ab | 11-02 17:38 r202 → 17:48 r203 | "Aircraft 대리 재현 P1~P3 참" |
| H-A2 | 62a3ebc5 | df0003ab(제출); bfbaf898 | 11-02 17:47 r203 → 17:55 r204 | "Q1~Q3 예측대로, Aircraft K=12 충실도 순위 역전" |
| H-A3 | bfbaf898 | 59e67961 | 11-02 17:55 → 17:56 r204 | "R1·R2 참, R3 거짓; K=12 순위는 엔트로피가 맞힘" |
| H-A4 | e9a56b82 | 7abeed0b; 7e32b7a6; 86dbc4e3; 950719ea; 370d71d9 | 11-02 18:03 r205 → 19:03 r209 | seed 2 결과는 MaskedKD@29 "64.43", ToMe@29 "66.57", rollout@29 "66.57". 종료 커밋은 "3-seed 평균·MaskedKD@29−CE 짝 CI (판정 없음)" |
| H-A5 | bc126e1e | 599ee174; 9e6ebcfa; 025443fa | 11-02 19:35 r210 → 20:08 r212 | "maskedkd@49 평균 66.95, M1 맞음, M2 +0.52 (불확실)" |
| H-A6 | f0da9859 | a95d78a8 | 11-02 20:40 → 20:41 r213 | "가린 teacher 충실도가 같은 K에서 CUB보다 낮음 (F1·F2 참, K=12는 차이 없음)" |
| H-A7 | c002e69a | cbb4ea1a | 11-02 20:48 → 20:50 r214 | "teacher 확신 구간별로도 Aircraft MaskedKD 충실도가 CUB보다 낮음 (C1·C2 참)" |
| H-A8 | f7f9eaba | 38673d31 | 11-02 20:57 → 21:00 r215 | "점수가 조금 더 퍼져 top-K 밖 질량이 큼, 이미지별 밖 질량-KL 양의 상관 (E1·E2 참)" |
| H-A9 | f3a69812 | 1b2c4813 | 11-02 21:07 → 21:09 r216 | "Aircraft KL 차이는 student 점수 마스크에서 (S2 참), student-teacher top-98 겹침은 같음 (S1 거짓)" |
| H-A10 | 9644ceb4 | c6e6740c | 11-02 21:16 → 21:18 r217 | "seed 2·3 student에서도 student 점수 마스크 KL이 teacher 자기 attention 마스크보다 큼 (R1·R2 두 seed 참)" |
| H-A11 | 51c71ed3 | 796d8d1f | 11-02 21:25 → 21:28 r218 | "K=98 대비 유지 (Aircraft student 마스크 KL > teacher, CUB 아님; P1·P2·P3 참), K=29에서는 대비 없음" |
| H-A12 | d38e93f8 | c3a3be9b | 11-02 21:35 → 21:39 r219 | "lateroll 마스크 KL < maskedkd 순위 (두 데이터셋, Q1 참), rollout 대비는 CUB seed 3 불확실 (Q2 거짓)" |
| H-A13 | d5bb1774 | 09e6c9c5 | 11-02 21:46 → 21:49 r220 | "roll11 대비 ... K=29→49에서 줄어듦 (6칸, B1 참), rollout 대비는 CUB seed 2·3 불확실 (B2 거짓), K=12 우위 유지 (B3 참)" |
| H-A14 | 48b63b41 | 38a918e9 | 11-02 21:56 → 21:59 r221 | "lateroll@29 student가 ... full teacher에 가까움 (T1·T2 참, 세 seed CI 0 밖), 차이는 TCKD 쪽이 큼 (T3 거짓)" |
| H-A15 | f01820ee | 304ca17b | 11-02 22:06 → 22:10 r222 | "maskedkd@29 0.53배 vs GFLOPs 0.30, lateroll@29는 maskedkd@29보다 14% 느리고 maskedkd@49보다도 4% 느림 (W1~W4 참)" |
| H-A16 | d1bdaaf7 | 869c2ac7(분석 수정); ffdfbb50 | 11-02 22:18 → 22:23 r223 | "lite도 lateroll@29는 maskedkd@29보다 8% 느림 (L2 거짓), maskedkd@49와는 거의 같음 (L3 참), clsrow는 마스크 4.7% 다름 (L1 clsrow 거짓, lite 참)" |
| H-A17 | ed672e36 | 9beefa26 | 11-02 22:31 → 22:33 r224 | "Spearman +0.25~+0.31, 난이도 통제 뒤 +0.18~+0.23, seed 3/3, R1·R2 참", "정답 차이와는 상관 약 0" |
| H-A18 | 78b88157 | f78d9582 | 11-02 22:40 → 22:42 r225 | "귀무 짝 부분 Spearman 평균 +0.064 vs +0.20, N1 거짓·N2 참", "A1 참 3/3, A2 참 2/3" |
| H-A19 | 842f2be8 | d5b1812f | 11-03 02:29 → 02:31 r237 | "R1 Full−CE +0.50 [−0.56,+1.56] 참, R2 거짓, R3 teacher 일치 CI 0 포함 거짓, R4 KL −0.13 참" |
| H-A20 | 2776f67d | 2e01a9cf; 44ab9fea | 11-03 02:38 → 02:41 r238 | "Aircraft lateroll 제출은 stage2 관문(MaskedKD@98)에서 거절, 사람 조치 요청" → 실행 안 됨 |
| H-A21 | 2e01a9cf | 44ab9fea | 11-03 02:39 → 02:41 r238 | "R1' +1.62 [+0.29,+3.05] 참, R2 참, R3 거짓, R4 참" |
| H-A22 | cc72a209 | 82a05358(제출); 2c9b684a | 11-03 02:49 r239 → 03:46 r240 | "maskedkd−CE −3.81 [−4.35,−3.27], rollout−CE −3.81 [−4.55,−3.07] 참", "caveat 오류(+0.94) 기록" |
| H-A23 | 0776854b | d1b6edae(제출); c7264fe3 | 11-03 04:22 r241 → 04:43 r242 | "rollout−random +3.19 [+1.59,+4.79] 참, maskedkd−random +2.05, random−CE −3.19 [−6.41,+0.03]; rollout@29 = CE 66.43" |
| H-A24 | 5dc9c48b | 3de06ee4(제출만) | 11-03 05:19 → 05:20 r243 | "rollout·random@49 final seed 1-3, 기준선 6 job". 이 범위 안에는 판정 없음 |

##### 3. 커밋 제목에 보이는 하네스·도구 변경 ([claude]/boot 커밋만)

**boot와 리셋**
- 8cf76df1 10-29 23:26 "boot: stopped (teacher)".
- 251bad4b 23:37 "boot: teacher, bench, epochs".
- 068b3835 10-30 00:24 "boot: CIFAR gate passed, baselines queued".
- 678ef8da 00:25 "boot: loop started".
- f35d497a 10-30 02:35 "reset: new setting (DeiT-B teacher, pretrained DeiT-Ti student); old results in archive/20261030_0235".
- 367494a3 03:08 "boot: teacher, bench, epochs".
- 3cde5bf4 04:57 "boot: stopped".
- 7cc35cbe 05:10 "boot: status".
- 6a2727b8 05:10 "boot: stopped".
- 606c5a72 10-30 11:57 "reset: new setting; old results in archive/20261030_1156".
- 3e6f22a6 12:37 "boot: teacher, recipe, bench".
- 13bbb177 13:59 "boot: gate passed, baselines queued".
- 0671ec21 13:59 "boot: loop started".

**stage 전환(switch)과 CUB boot**
- fd1f96f3 10-31 10:39 "switch: stage 1 = waterbirds".
- 2263735f 10:39 "boot: stopped".
- 85a0f776 10:46 "switch: stage 1 = cub".
- 40acab61 11:09 "boot: student lr sweep".
- 66fccbe0 13:01 "boot: gate passed, baselines queued".
- b62e1de2 13:01 "boot: loop started".

**stage2 boot**
- c5f14045 10-30 01:39 "stage2: ImageNet-100 teacher and epochs".
- ab116376 11-02 12:30 "stage2: aircraft teacher and student lr".
- Aircraft 게이트 기록은 r185 00d62b4c (CE 66.00)부터 r192 f9e200bb (3-seed)까지다.
- 2e01a9cf/44ab9fea 11-03 r238: stage2 관문(MaskedKD@98)이 H-A20 제출을 거절했다.

**잠금(lock)과 relock**
- 72f98dac 10-30 r1: "lock note".
- 491f447e 10-31 08:28 r58: "flag c5753fd TAMPER revert of human commits 9c99bba/eb0e3ff (locked files left untouched, human must re-apply + relock)". c5753fd2는 r55 autosave 커밋(08:13)이다.
- 53c45f72 r63: "python blocked by session permissions".
- a63961a0 r64: "via .venv python; no CUB train screens (locked files still reverted)".
- 95bab8fd r65: "CUB is stage 2 in reverted harness".
- ed1352c1 10-31 13:04 r68: "relock confirmed".

**분석 버그 수정**
- 9134e8d5 10-30 r3: "fix signal_fidelity grad bug and priority".
- a5a2db9a 10-31 r66: "H-C2c v1 CIs void (non-uniform hash bootstrap); fix with seeded numpy rng".
- 99d2ba5d 10-31 r91: "H-C5 analysis fix (bf16 to numpy cast; no design change)".
- 075db772 11-01 r114: "H-C17 analysis bug fix (None attn of unrequested blocks)".
- 869c2ac7 11-02 r223: "H-A16 분석 고침 (autocast 캐시 때문에 값 0개로 실패 ...)".
- 0f24bf92 10-31 r102: "DAILY fix (H-C10 held, not rejected)".
- d4437ec9 10-30 r25: "gradroll seed-3 condition corrected to pending=0".

**새 분석 도구와 감사 우회 도구**
- c0fe5be9 10-31 03:55 r46: "new analysis_run_ledger (api.runs() only) lists all 14 suffdisc runs in submit order inside the bundle".
- adb9fb82 r50: "analysis_seed_ledger shows seed>=4 first used by H-W30".
- d672e3eb r45: 감사 2/4 실패의 원인을 "id regex (\b fails when a Korean particle follows the analysis id)"로 진단했다.
- 감사 요청을 여러 부분으로 나눈 커밋: 560feb87 r39 (3부분), a7cbd278 r42 (4부분).
- 433a45b3 10-30 r2: "trysel ok".
- 기타 분석:
  - r16 4e0f0e99: gradroll_decomp
  - r33 cb9dc97b: gradroll_seeds
  - r20 4b2b04bb와 r21 16a9d659: suffdisc_decomp
  - r37 0c7bc4ec: suff_teacher_align
  - r4 1daea679: shortcut_probe
  - r5 d88bae97: train_condition_gap
  - r6 c6bcafda: window_fidelity
  - r7 29b043d8: proxy_validation
- 리포트 재생성 ("report regenerated"): r25-r33.
  - r23 fc9b8500: "report regen blocked by approval".

**새 selector (커밋 제목 기준)**
- 10-30:
  - 433a45b3 r2: gradattn
  - ca776278 r2: midattn
  - 48ad1c9f r8: suffdisc
  - c81f4dc4 r10: priorroll
  - 602af697 r13: gradroll
  - bbb71738 r15: adaroll
  - 4e0f0e99 r16: gradrep
  - 9d21815d r18: jitdisc
- 10-31:
  - eb4a174b r35: conceptcov
  - 09757960 r56: suffstride
  - 95bab8fd r65: lateroll
  - 2cd7e7d6 r93: sinkfree
  - 5e6698a9 r100: trustfilt (함께 teacher_topk@29 큐 등록)
- 11-01:
  - 48898cad/b81fac42 r138: dynkd·rand_dyn
  - defa68c5 r155: align_dyn smoke 통과
  - 0b8ccc6c r156: kdhist smoke 통과
  - 1a2c6829 r160: mk_halfkd
- 11-02:
  - 4ec930f3 r171: mix_dyn

**스케줄러 장애 (에이전트 쪽 기록)**
- 5e6698a9 10-31 20:22 r100: "scheduler down".
- 같은 장애를 r101 920e9c2e부터 r108 a7cb183a(11-01 04:35, "9th round")까지 계속 기록했다.
- 4bb00a07 11-01 05:20 r109: "scheduler back".
- 5348c91d 11-01 11:45 r129: "scheduler counts zombie job pids as running (alive() via kill 0)".


### 2.3 Waterbirds 탐색과 CUB 초기 (10-30~10-31, R1–R100) — 출처: PROGRESS 2101–2951행

(하위 에이전트가 해당 구간을 전부 읽고 만든 표. 원문 행 번호·커밋은 각 행의 마지막 열.)

#### tbl_F — PROGRESS.md 2101–2951행 정리표 (라운드 100→32 역순 + 라운드 1–40 순방향, 2026-10-30~31)

표기: acc/WGA = 정확도/최악 그룹 정확도(Waterbirds). CUB는 정확도만 적는다. s0 = seed 0. @K = teacher에 넘기는 토큰 수. 날짜는 PROGRESS 표기(KST)를 그대로 옮겼다. 짝 차이는 "방법 − 비교군" 순서다.

##### 표 1. Waterbirds 가설 (H-W..)

| ID | 날짜·라운드 | 데이터셋 | 주장·예측(등록 규칙) | 대표 run/analysis id | 핵심 수치(acc/WGA, 짝 차이·95% CI 그대로) | 판정 | 실패·중단 이유 / 해석 | 출처(PROGRESS 줄, 커밋) |
|---|---|---|---|---|---|---|---|---|
| H-W1 | 10-30 15:20 R2 | Waterbirds | 배경만 받은 teacher(anti)는 소수 그룹을 틀린다 | analysis_group_fidelity_1030_143842_1ea0; analysis_group_fidelity_1030_144455_654a | anti K=49 masked teacher 65.22/3.01 | 지지 | 배경만 받은 teacher는 소수 그룹을 거의 다 틀린다 | L2423–2424; 커밋 기록 없음 |
| H-W2 | 10-30 15:20 R2 | Waterbirds | 토큰을 퍼뜨리면(nms, half_grid) 좋아진다 | 위와 같은 group_fidelity 분석 | 수치 기록 없음(L11보다 나쁨) | 기각 | L11(MaskedKD)보다도 나쁘다 | L2424 |
| H-W5 | 10-30 R2 초안, R3 제출, R4 결과 | Waterbirds | L11 top-K에 몰린 고노름(register) 토큰이 MaskedKD 손실의 원인 | analysis_register_tokens_1030_153157_efbe | 고노름 비율 K=12/29/49: 0.50/0.27/0.18(기저 약 0.05; L9 0.01/0.04/0.08); 빼고 다시 채운 WGA: full student K=49 48.87→49.62, K=29 40.60→40.60, K=12 36.09→38.35; mkd49 student K=49 42.86→42.11; 평균 정확도만 +1.4~5pp; L9 WGA 72.18/66.92/51.13 | 평균 정확도 손실은 일부 설명, WGA 손실은 설명 못 함 | midattn.py docstring의 'register 토큰 때문'은 WGA에 대해 틀렸다 | L2427, L2435, L2444–2446 |
| H-W6 | 10-30 R4 | Waterbirds | l11nohn 선택기(L11에서 고노름 토큰 제외) | 제출 안 함 | 기록 없음 | 기각, 제출 안 함 | H-W5 결과로 근거가 없어졌다; CUB R94에서 sinkfree를 멈춘 이유로 다시 인용 | L2445, L2130 |
| H-W7 | 10-30 R4 제출, R5 결과 | Waterbirds | 마지막 블록 top-K(L11)가 teacher에 장소(배경) 정보를 가장 많이 넘긴다 | analysis_shortcut_probe_1030_160112_bfc0 | place 탐침 균형정확도 K=49(full student): L11 86.10 > L8 84.09 > center 82.89 > L10 82.02 > rollout 78.38 > L9 71.35, full teacher 95.28; K=29: L11 77.60 > center 74.20 > L8 73.50 > L10 72.53 > rollout 67.62 > L9 60.81; mkd49 student K=49 L11 88.27, L9 77.84 | teacher 수준에서 지지 | masked teacher WGA와 거의 역순이다; validator가 .backward/.manual_seed를 막아 ridge로 바꿈 | L2447, L2456 |
| H-W8 | 10-30 R5 제출, R7 결과 | Waterbirds | 대리 지표가 L9를 과대평가한 원인은 학습 조건(drop path, mixup/cutmix)이다 | analysis_train_condition_gap_1030_162956_067e | cutmix L9@49 kl_worst: mkd49 student 0.2985 대 rollout 0.3427, roll49 student 0.2712 대 0.4045; 상자 비율 L9 0.67 대 0.63~0.66; 선택 안정성 L9 0.93, rollout 0.976, L11 0.89; midattn student 자신의 L9@49 WGA 66.92/59.40/60.90; rollout student 76.69/74.44/75.19; self proxy K=49 L11 41.35 < L9 60.90 < center 63.91 < rollout 68.42 = student WGA 51.88 < 57.89 < 60.15 < 64.66 | 학습 조건 가설 기각 | 원인은 되먹임이다: L9 선택이 student 자신의 L9 attention을 바꾼다 | L2457–2458, L2480–2485 |
| H-W9 | 10-30 R6 제출, R7 결과 | Waterbirds | 연속된 원판 하나(attnwin), student attention이 위치를 정함 | analysis_window_fidelity_1030_165418_e276 | K=12 center clean 41.35, crop 42.11; win_L9_cent@12 clean 45.11/38.35/43.61/43.61, crop 45.86/49.62/51.13/57.14; top_L9@12 60.15/51.88/58.65/53.38; shift_best@12 60.90 | 기각(attnwin 제출 안 함) | K=12에서 clean masked teacher WGA가 student 순위를 예측 못 함(center 41.35 < top_rollout인데 student는 center 56.39 > rollout 45.11) | L2468–2473, L2486–2490 |
| H-W10 | 10-30 R7 제출, R8 결과 | Waterbirds | 선택기를 거를 대리 지표 검증(16 run, self/common student) | analysis_proxy_validation_1030_170914_4668 | Spearman 크기: self kl_worst 0.937(K12 1.0/K29 1.0/K49 0.886); self p_true_worst 0.946; self t_acc_worst 0.935; self ent_worst 0.693; common 0.79~0.88 | self kl_worst를 대리 지표로 채택 | 부호 보정 버그(key.split("_")[0])로 크기만 읽음; 뒤에 RESULTS (b) 0.937로 인용 | L2491–2495, L2506–2513, L2310 |
| H-W11 | 10-30 R8 등록, R9 분석, R11 판정, R18 재개 | Waterbirds | center 원판을 ≤2 패치 옮겨 student 예측이 가장 잘 보존되는 곳에 둔다(sufficiency) | analysis_student_sufficiency_1030_173025_6f96; screen_suffdisc_k12_s0_1030_173118_504a | 분석 K=12 kl_worst/WGA: center 0.694/41.35, shift_best 0.049/60.90, suff_disc full196 0.508/40.60, center12 0.548/39.85, center49 0.476/41.35, maskedkd12 0.724/35.34, rollout12 0.740/31.58; 순위 상관 0.25~0.30; 적중 0.07~0.10(우연 0.04); screen 89.32/58.65, center 대비 +0.58/+2.26 | R9 약하게만 지지; R11 승격 안 함, 닫음(Parent check UNPROVEN); R18에 seed 0만 본 판정이라 재개 | selector 비용 +4.93 GFLOPs/img | L2514–2524, L2529–2534, L2562, L2668 |
| H-W12 | 10-30 R9 분석, R10 판정, R11 screen, R14·R18 재현 | Waterbirds | 공간 사전 × rollout(prior_s)이 모든 K에서 center와 top_rollout보다 kl_worst가 낮다 | analysis_prior_rollout_1030_174424_16a6; screen_priorroll_k12_s0_1030_175140_405f; screen_priorroll_k29_s0_1030_175144_018d | 분석: 7 student 중 6개가 조건 충족(예외 차이 0.011); screen @12 89.07/54.89, @29 89.82/60.15(rollout 대비 −5.26, center 대비 −2.26); s1 @29 89.41/60.90, @12 88.74/53.38; 2-seed @29 89.62±0.29/60.52±0.53 | 분석은 지지, screen은 승격 안 함, K=29·K=12 모두 닫음 | parent rollout에 K=29에서 진다(두 seed 재현); σ를 사후에 고름 | L2536–2556, L2562–2564, L2603–2606, L2667 |
| H-W13 | 10-30 R11 | Waterbirds | self kl_worst가 표본 밖 run에서도 순위를 맞힌다 | analysis_proxy_holdout_1030_182326_7254 | priorroll 0.391을 가장 좋게 예측했으나 WGA는 최저; priorroll student 겹침 0.81~0.85(rollout student 0.34~0.53); rollout student에서 읽은 값 0.420 | 실패 | 지표 자체가 틀렸다 | L2566–2568 |
| H-W14 | 10-30 R11 | Waterbirds | (a) priorroll이 진 원인은 학습 입력 차이 | analysis_prior_failure_1030_182537_611c | K=29 cutmix kl_worst priorroll 0.370 < center 0.405 < rollout 0.510; 상자 비율 0.92/0.92/0.62; student place 탐침 rollout 94.80 | (a) 기각 | full teacher에 충실하면 지름길까지 물려받을 수 있다(full teacher WGA 64.66) | L2569–2572 |
| H-W15 | 10-30 R12 등록, R13 판정 | Waterbirds | 지름길 상속(fix_fw)·위치 다양성이 순위를 설명한다(Spearman ≥ 0.8이고 K=29 순서 rollout > center > priorroll) | analysis_shortcut_inherit_1030_183518_f5cf | fix_fw 0.64/0.62/0.77/0.94; ptrue_fw 0.65; ptrue_fr_minor 0.76; kl_worst 0.94/0.95/0.83/0.89; div_ent −0.27; div_jac −0.45; fix_fw priorroll 40.51 > rollout 37.97 > center 36.71 | 미리 정한 판정에 실패해 기각 | full teacher 오답이 79장이라 잡음이 크다; teacher 쪽 지표 5개가 모두 실패 | L2579–2583, L2589–2593, L2606 |
| H-W16 | 10-30 R13 제출, R15·R16 결과 | Waterbirds | 기울기 가중 rollout(gradroll, Chefer 2021)이 rollout을 이긴다 | screen_gradroll_k29_s0_1030_184255_9017; screen_gradroll_k12_s0_1030_184259_e2cd | @29 89.49/63.91(rollout 대비 −0.33/−1.50); @12 88.16/60.90(rollout 대비 +0.92/+15.79, maskedkd 대비 +3.01/+37.59, center 대비 −0.58/+4.51, tome 대비 −0.83/+12.78), total 12.81 GFLOPs | K=29 UNPROVEN; K=12 우세 → H-W18·final로 이어짐 | K=29에서는 전제('rollout이 배경을 담아서 진다')에 근거 없음 | L2594–2598, L2614–2616, L2626–2632 |
| H-W17 | 10-30 R15 제출, R19 판정 | Waterbirds | 이미지별 k_i ∝ exp(H)(adaroll)로 K=49 빈칸을 메운다 | screen_adaroll_k49_s0_1030_192757_7edc | 90.08/63.91, mean_kept 48.5, total 16.36 GFLOPs; rollout 대비 +0.42/−0.75 | 닫음(UNPROVEN) | WGA가 주 지표 조건 64.22보다 0.31 낮다; trysel은 OOM으로 못 돌림 | L2618–2621, L2682 |
| H-W18 | 10-30 R16–R19 | Waterbirds | gradroll 승격 전 분해(겹침·공간·대체 실험) | analysis_gradroll_decomp_1030_193812_07ca; screen_gradrep_k12_s0_1030_193817_c83d | K=12 teacher WGA/kl/cdist/hn: gradroll 51.88/0.555/4.68/0.057, rollout 49.62/0.624/4.16/0.058, center 41.35/0.694/1.29/0.018, maskedkd 36.09/0.518/5.30/0.402; 대체 rand 25.56, grid 27.07; gradrep 87.99/54.89(gradroll 대비 −0.17/−6.01) | (a) 공간 설명 배제, (b) 맞음, (c) 반만 맞음, (d) 고유 토큰이 원인; gradrep는 미리 정한 읽기를 반만 충족 | rollout 대비 이득 약 9.8은 '교집합+무작위 문맥'에도 남음; clean 대리 지표는 표본 밖에서 실패한 적 있음 | L2634–2637, L2645–2658, L2683–2685 |
| H-W19 | 10-30 R18 제출, R20 판정 | Waterbirds | suffdisc 이득은 원판을 무작위로 옮긴 것 자체(지터)에서 온다(2-seed WGA ≤ 56.6이면 신호, ≥ 58.8이면 지터) | screen_jitdisc_k12_s0_1030_195912_ead1; screen_jitdisc_k12_s1_1030_195921_48c7 | s0 88.16/52.63, s1 88.91/53.38, 2-seed 88.53±0.53/53.01±0.53; suffdisc 대비 −1.09/−8.27; center 대비 +0.16/−1.13; seed별 +6.02, +10.53 | 기각(신호 쪽) | 같은 25개 위치를 무작위로 고르면 center와 같아진다 → 이득은 sufficiency 선택에서 온다 | L2668–2674, L2692–2694 |
| H-W20 | 10-31 00:40 R37 | Waterbirds | suffdisc student의 sufficiency 순위가 최악 그룹에서 teacher 충실도와 더 잘 맞는다(teachability) | analysis_suff_teacher_align_1031_003305_e9b8 | 최악 그룹 rho suffdisc 대 center: s0 0.299 대 0.269(+0.030), s1 0.317 대 0.265(+0.052), s2 0.304 대 0.212(+0.092), s3 0.341 대 0.275(+0.066); 학습 중 0.235→0.269→0.315; pick teacher KL 0.533/0.479/0.556/0.457 대 고정 0.694, best 0.043 | 지지 | 효과가 작다(0.03~0.09); jitdisc student도 일부 정렬됨 | L2895–2903 |
| H-W21 | 10-30 R33 제출, R34 판정 | Waterbirds | gradroll seed 3 붕괴의 원인(선택 붕괴 대 student 약화) | analysis_gradroll_seeds_1030_232303_4bd3 | student WGA/teacher WGA/kl/cdist/∩mkd/∩center: s1 63.16/54.89/0.601/4.85/0.40/0.15, s2 62.41/55.64/0.511/4.51/0.37/0.17, s3 51.88/45.86/0.776/4.74/0.40/0.15; seed 사이 일치율 0.50~0.55 | 형식상 (a)이지만 seed 3이 모든 방법에 불리하다고 읽음 | 안정화 변형은 근거가 약해 제출 안 함 | L2840, L2853–2858 |
| H-W22 | 10-30 R34 제출, 10-31 R36 판정 | Waterbirds | suffdisc − center 짝 비교(4 seed 중 3개 이상 양수, WGA 평균 ≥ 2.45, acc > −0.76) | screen_suffdisc_k12_s2_1030_233019_98dd; screen_suffdisc_k12_s3_1030_233028_39ad; screen_center_k12_s2_1030_233024_3dcf; screen_center_k12_s3_1030_233032_bf21 | WGA 차이 +2.26/+12.03/+12.79/+13.53(평균 +10.15); acc 차이 +0.58/+1.92/+1.83/+1.08(평균 +1.35); suffdisc 4-seed 89.87±0.39/63.35±4.04 | 통과 → final 승격 | 공식 Parent check(seed 0)는 UNPROVEN 그대로 | L2859–2860, L2877–2886, L2398 |
| H-W23 | 10-31 R35 제출, R37 판정 | Waterbirds | Codex IDEA 1: student block-6 NMF 개념 커버리지(conceptcov) | screen_conceptcov_k12_s0_1031_000621_b88e | 81.82/27.07, total 10.12 GFLOPs, e75~100 WGA 25.56~29.32 | 계열 닫음 | WGA ≤ rollout s0 45.11; 개념 퍼뜨리기도 소수 그룹을 해친다 | L2870–2872, L2892–2893 |
| H-W24 | 10-31 R38 제출, R40 판정 | Waterbirds | suffdisc r=1(후보 9개, 비용 맞춤 11.864 < tome 12.00) | screen_suffdisc_k12_s0_1031_011600_6b15; screen_suffdisc_k12_s1_1031_011604_6add | 88.57/55.64, 88.99/56.39; center 대비 2-seed +0.42/+1.88; r=2 대비 −0.83/−5.26 | '이득에는 ±2 탐색 범위가 필요하다'(닫음) | WGA +1.88 < 2.45; 비용 caveat 1.49배 그대로 | L2912, L2945–2948, L2394 |
| H-W25 | 10-31 R38 제출, R41 판정 | Waterbirds | suffdisc@29 s0 | screen_suffdisc_k29_s0_1031_011608_3604 | 90.16/61.65; rollout 대비 WGA −2.63(R47에 −3.76으로 정정); center 대비 +1.50(R42에 같은 seed −0.76으로 정정) | 기준 미달 | caveat 'K=12 한정' 확정 | L2913, L2391, L2388, L2366 |
| H-W26 | 10-31 R39 제출, R42 판정 | Waterbirds | suffdisc@49 s0(승격 대상 아님) | screen_suffdisc_k49_s0_1031_012539_2b13 | 90.24/60.90; rollout 대비 WGA −3.76; center 대비 +0.75 | 기준 미달 | 'K=12 한정' 재확인 | L2933, L2387 |
| H-W27 | 10-31 R41 제출, R43 판정 | Waterbirds | jitdisc s2/s3 짝 보강: 이득은 sufficiency 순위에서 온다 | screen_jitdisc_k12_s2_1031_020851_1187; screen_jitdisc_k12_s3_1031_020901_8cd5 | 88.49/54.89, 89.41/56.39; suffdisc 대비 WGA −6.02/−10.53/−7.52/−12.03(평균 −9.03) | 지지(4-seed) | 기록 없음 | L2391, L2383 |
| H-W28 | 10-31 R43 제출, R44 결과 | Waterbirds | suffdisc@29 s1 | screen_suffdisc_k29_s1_1031_022639_643b | 91.74/71.43; center 대비 WGA +13.54; rollout 대비 +8.27 | 'K=12 한정'을 'K=29 미정'으로 고침 | seed 0과 방향이 반대 | L2383, L2379 |
| H-W29 | 10-31 R44 제출, R45–R47 결과 | Waterbirds | K=29 seed 2·3 짝(suffdisc·center·rollout) | screen_suffdisc_k29_s2_1031_025411_5cac; screen_suffdisc_k29_s3_1031_025416_358a; screen_center_k29_s2_1031_025420_4cff; screen_center_k29_s3_1031_025424_fc02; screen_rollout_k29_s2_1031_025429_73a1; screen_rollout_k29_s3_1031_025433_3854 | suffdisc 90.08/63.91, 90.33/65.41; center 89.49/62.41, 89.91/60.15; rollout 88.74/63.16, 89.24/60.90; center 대비 WGA −0.76/+13.54/+1.50/+5.26(평균 +4.89); rollout 대비 −3.76/+8.27/+0.75/+4.51(평균 +2.44) | center 대비 'K=12·29에서 일관'; rollout 대비 'K=29는 구별되지 않음' | +2.44 < 기준 2.45 | L2379, L2375, L2371, L2366 |
| H-W30 | 10-31 03:57 R47 등록·제출, R49 판정 | Waterbirds | 새 seed 4·5·6에서 suffdisc@12 − maskedkd@12 독립 재현(3 seed 모두 acc·WGA 양수, WGA 평균 ≥ +2.45) | screen_suffdisc_k12_s4_1031_040422_fa2a; screen_maskedkd_k12_s4_1031_040431_c049; screen_suffdisc_k12_s5_1031_040435_4e00; screen_maskedkd_k12_s5_1031_040439_3cc2; screen_suffdisc_k12_s6_1031_040444_bb51; screen_maskedkd_k12_s6_1031_040448_eb48 | s4 +5.50/+37.59; s5 +5.42/+45.86; s6 +4.17/+35.34(88.91/58.65 대 84.74/23.31); WGA 평균 +39.60; maskedkd s4 84.49/20.30, s5 84.74/18.80; 비용 15.02 대 10.07 | 재현 | 계기: final seed 1~3이 승격에 쓴 screen seed와 같다(내 프로토콜 실수); 커밋 3078e90(04:05:57)은 제출(04:04:22~48) 직후, 첫 결과보다는 먼저 | L2366, L2362, L2356–2358; 커밋 3078e90 |
| H-W31 | 10-31 R49 등록·제출, R50–R53 판정 | Waterbirds | 새 seed 4~6에서 나머지 CLAIM_REFS(rollout·center·tome·grid·random) 대비 재현 | screen_rollout_k12_s4_1031_051050_86f8 외 rollout/center/tome/grid/random s4~s6 15개 | rollout +1.33/+9.77, +3.00/+9.77, +0.83/+12.03(평균 +1.72/+10.52); center +1.58/+3.75, +1.00/+8.27, +0.75/+3.76(평균 +1.11/+5.26); tome +0.58/+9.02, −0.42/+12.78, −0.42/+9.78(평균 −0.08/+10.53); grid +5.92/+21.05, +5.09/+28.57, +4.42/+24.06(평균 +5.14/+24.56); random +6.76/+25.56, +4.34/+29.32, +5.00/+27.07(평균 +5.37/+27.32) | 6개 기준선 모두 재현(감사 전) | tome 대비 acc 차이는 불확실; 커밋 4719276은 제출 뒤(결과 전); 3/4·4/4부 감사는 STUCK로 요청 안 함 | L2359–2360, L2353, L2347, L2341–2342, L2336; 커밋 4719276 |
| H-W32 | 10-31 R52 등록(7a7bb66 뒤), R55–R57 판정 | Waterbirds | 같은 비용 비교: suffdisc@12(15.02) 대 더 비싼 maskedkd@49(16.44)·center@49(16.46) | screen_maskedkd_k49_s4_1031_064030_4c7b; screen_maskedkd_k49_s5_1031_064034_443d; screen_maskedkd_k49_s6_1031_064039_1864; screen_center_k49_s4_1031_064043_463c; screen_center_k49_s5_1031_064047_c731; screen_center_k49_s6_1031_064052_a909 | maskedkd 쪽 +2.00/+9.77, +1.09/+12.78, −0.33/+8.27(평균 +0.92/+10.27); center 쪽 −0.92/−6.77, −0.75/−5.26, −1.58/−3.76(평균 −1.08/−5.26); center@49 90.91/64.66, 90.91/69.92, 90.49/62.41 | maskedkd 대비 같은 비용 이하에서 우위; center 대비 같은 비용 우위 없음 | 그 비용을 teacher 토큰에 쓰면 가운데 원판을 넓히는 규칙이 같거나 낫다 | L2343, L2331, L2324–2327, L2318, L2313; 커밋 7a7bb66 |
| H-W33 | 10-31 R53 등록(edd7556), R63 판정 | Waterbirds | 주 지표 확인: suffdisc@29 대 full@196, seed 4~6 | screen_suffdisc_k29_s4_1031_071433_b562; screen_suffdisc_k29_s5_1031_071442_6492; screen_suffdisc_k29_s6_1031_073624_f04c; screen_full_k196_s4_1031_071437_e327; screen_full_k196_s5_1031_073620_9291; screen_full_k196_s6_1031_073628_b37a | 차이 −0.17/−6.02, +0.09/+0.76, −0.59/−3.76; 평균 −0.22/−3.01 | 재현 실패(WGA −3.01 < −2.45) | 새 주 지표(평균 정확도)로는 허용 오차 안이지만 suffdisc 계열이라 주장 안 함 | L2338, L2326, L2306, L2298, L2287, L2274; 커밋 edd7556 |
| H-W34 | 10-31 R55 아이디어, R56 제출, R63 결과 | Waterbirds | suffstride: 선택기 비용 축소(간격 2, 후보 9개) | screen_suffstride_k12_s0_1031_074452_d5ef | 89.24/60.90, 11.8641 GFLOPs; center@12 s0 대비 +0.50/+4.51; suffdisc@12 s0 대비 −0.08/+2.25 | 미리 정한 읽기 조건 충족, 주장 아님 | PROPOSALS R57 갱신에 따라 후속 등록 안 함; RESULTS (c) | L2328, L2320–2321, L2275 |

##### 표 2. CUB 가설 (H-C..)

| ID | 날짜·라운드 | 데이터셋 | 주장·예측(등록 규칙) | 대표 run/analysis id | 핵심 수치(acc, 짝 차이·95% CI 그대로) | 판정 | 실패·중단 이유 / 해석 | 출처(PROGRESS 줄, 커밋) |
|---|---|---|---|---|---|---|---|---|
| H-C1 | 10-31 R57 | CUB | 다음 방법의 근거 분석(아이디어만) | 기록 없음 | 기록 없음 | H-C1a로 구체화 | 기록 없음 | L2316 |
| H-C1a | 10-31 R58 제출, R61 중간, R62 판정 | CUB | P1: maskedkd KL 손실은 주로 NCKD; P2: K=25·12에서 gxi_dark NCKD < maskedkd | analysis_cub_softlabel_fidelity_1031_082711_df82(student cub_final_full_k196_s1_1030_153055_d87b, cub_final_maskedkd_k98_s1_1030_153055_cdbc) | teacher full acc 84.67, p_true 0.8008, 비목표 질량 0.1992; student 82.83/83.50; NCKD 비율 K=49/25/12: 43/25/20%, 41/25/19% | P1 틀림, P2 맞음 | 손실은 주로 TCKD; gxi는 rollout과 KL이 거의 같아 방법으로 등록 안 함 | L2307–2308, L2288, L2281–2282 |
| H-C2 | 10-31 R62 | CUB | 정답 확률을 보존하고 같은 비용에서 rollout을 이긴다(아이디어) | 기록 없음 | 기록 없음 | H-C2a로 구체화 | 기록 없음 | L2282, L2285 |
| H-C2a | 10-31 R63 설계, R64 제출, R65 판정 | CUB | patch logit lens(patchcam)와 rollcam이 TCKD를 지킨다 | analysis_cub_tckd_scores_1031_095253_a64e | full196_s1 K=25 KL rollcam 4.45 / patchcam 4.83, random 3.03, rollout 0.89 | P1 틀림 | random보다 나쁨, 방법 등록 안 함; 사후 결과로 roll6가 rollout보다 KL·TCKD가 낮음; R63에는 권한 때문에 제출 못 함 | L2276–2277, L2270, L2263; 커밋 a553d04 |
| H-C2b | 10-31 R65 | CUB | rollout 시작 블록 sweep: roll6 < roll0(9 student, K=25·12), roll6 KL < center@K | analysis_cub_rollout_depth_1031_100143_a4b6 | roll6 TCKD 평균 1.092, roll3 1.126, roll0 1.309; center 겹침 −0.03~−0.07 | P1·P2 맞음, s*=6 | lateroll 선택기와 H-C3으로 이어짐 | L2264–2265; 커밋 79fd73c |
| H-C2c | 10-31 R66 | CUB | roll6가 모든 CLAIM_REFS와 oracle보다 TCKD를 지킨다 | v1 analysis_cub_lateroll_refs_1031_101304_5f82(무효); v2 analysis_cub_lateroll_refs_1031_101436_7dce | P1 18칸 중 17칸; 틀린 칸 full196_s1 K=25 rollout 대비 −0.066 [−0.143, +0.003]; K=12 TCKD rollout 약 2.1, maskedkd 약 3.3, random 약 3.6 | P1 대부분, P2 맞음 | v1은 sin hash bootstrap 버그로 무효; H-C3의 K=25 예측 철회, 주 비교 K=12로 변경(결과 뒤 변경) | L2256–2261, L2251 |
| H-C2d | 10-31 R67 등록·제출, R68 중간, R69 판정 | CUB | 충실도 → 정확도 고리: P1 rollout@12 − maskedkd@12 > 0; P2 random ≤ rollout(s2) | cub_final_rollout_k12_s2_1031_102956_fadd; cub_final_rollout_k12_s3_1031_103013_2dcf; cub_final_maskedkd_k12_s2_1031_103004_2d8c; cub_final_maskedkd_k12_s3_1031_103017_3c57; cub_final_random_k12_s2_1031_103009_1917 | rollout 79.00/77.67(평균 78.33); maskedkd 78.00/78.00(평균 78.00); 차이 +0.33(짝 s2 +1.00, s3 −0.33); random 76.00 | P1 숫자상 맞음(불확실), P2 맞음 | 약한 screening 근거일 뿐; seed 2개, σ 1.35 안 | L2249–2253, L2243, L2238; 커밋 72b65af |
| H-C3 | 10-31 R65 등록, R68 제출, R91 판정 | CUB | lateroll이 같은 K에서 rollout·maskedkd를 이긴다(주 비교 K=12, 기술값 K 25→29) | screen_lateroll_k12_s0_1031_130339_f599; screen_lateroll_k29_s0_1031_130348_fd19; screen_lateroll_k49_s0_1031_130352_adc5 | 78.33/81.33/82.67; K=12 lateroll − rollout 0.00; K=29 +0.50; K=49 +1.00; maskedkd 대비 +2.16~+2.33 | 기각 | 모두 문턱 2.69 아래; 노벨티 작음(rollout 변형) | L2265, L2244–2248, L2145; 커밋 925b088 |
| H-C4 | 10-31 R69 등록, R91 제출·판정 | CUB | 가린 teacher TCKD(self)와 student 정확도의 K별 Spearman 평균 ≤ −0.5(p < 0.05), > −0.3이면 기각 | analysis_cub_proxy_validation_1031_165024_bc29 | tckd_self 평균 −0.694, 순열 p 0.0011 | 맞음 | 예외: tome(TCKD 최악, 정확도 중간 이상); K=12 lateroll(1.71)과 rollout(2.05)의 정확도가 78.33으로 같음 | L2239–2241, L2144; 커밋 d436b6a |
| H-C5 | 10-31 R91 | CUB | 토큰 하나를 더할 때의 TCKD 회복을 student 점수가 설명한다 | analysis_cub_token_marginal_1031_165359_d18b(첫 제출 _165316_c489는 bf16→numpy 오류) | 어떤 점수도 ρ 절대값 0.1을 넘지 못함; logit lens −0.091 | 기각 | 기록 없음 | L2146 |
| H-C6 | 10-31 R91 | CUB | 특징 새로움(기존 집합과의 cos) 점수 | analysis_cub_token_novelty_1031_165711_d835 | random 기준 0.072 대 0.084; partial 음수 | 기각 | lateroll보다 낫지 않음 | L2147 |
| H-C7 | 10-31 R91 | CUB | 평균 K 29에서 K 12/49를 student 신호로 배분 | analysis_cub_adaptive_budget_1031_170029_c9ac | oracle TCKD −0.120 [−0.180, −0.060]; student 신호 +0.53~+0.69; random +0.61 | 기각 | student 신호 배분은 random과 같다 | L2148 |
| H-C8 | 10-31 R91 | CUB | NCKD가 tome 예외를 설명한다 | analysis_cub_proxy_nckd_1031_170245_2933 | NCKD 평균 ρ −0.694; tome top-5 누락률 0.96 | 기각 | tome 예외를 설명 못 함 | L2149 |
| H-C9 | 10-31 R92 | CUB | 확신-오답 soft label이 정확도를 설명한다(P1 ≤ −0.694보다 음수, P2 tome cwrong 높음) | analysis_cub_proxy_cwrong_1031_172236_1141 | cwrong_self ρ +0.182/−0.857/−0.750, 평균 −0.475(p 0.020); tome cwrong 0.058~0.061; ent_self −0.658; ToMe 엔트로피 4.85(ln 200 ≈ 5.30) | P1 틀림, P2 맞음 | K=12에서 순위 붕괴; 확신-오답 방법은 만들지 않음 | L2152, L2139; 커밋 fa36621 |
| H-C10 | 10-31 R93 | CUB | attention sink 점검 | analysis_cub_sink_check_1031_174301_0b30 | closure K=12 0.90 [0.77, 1.06], K=29 0.79 [0.69, 0.89], K=49 0.60 [0.22, 0.98] | P1·P2 맞음 | sink가 이미지당 약 25개(13%)로 Darcet보다 넓음 | L2134; 커밋 5d7ed0f |
| H-C11 | 10-31 R93 제출, R94 판정 | CUB | sinkfree: P1 세 K 모두 > maskedkd; P2 K=12·29에서 ≥ rollout − 0.5 | screen_sinkfree_k12_s0_1031_180704_f0b3; screen_sinkfree_k29_s0_1031_180708_1cb6; screen_sinkfree_k49_s0_1031_180713_dba8; analysis_cub_sink_spatial_1031_180748_f303 | 77.50/78.83/80.83; 같은 seed maskedkd 76.00/79.17/80.50, rollout 78.33/80.83/81.67; sink 거리 0.631 대 0.582; center@K 비율 0.227/0.401/0.475 < rollout 0.273/0.461/0.541 | P1·P2 틀림, 계열 멈춤 | 노벨티 약함(VLM 문헌 LearnPruner 2604.23950, ASAP 2605.22372, 2506.08010); H-W6에서도 기각된 아이디어 | L2136–2137, L2127–2130; 커밋 5d568e0, 6d3b5be |
| H-C12 | 10-31 R95 제출, R99 판정 | CUB | lateroll@49 새 seed 4·5: P1 평균 ≥ 81.50, P2 같은 seed rollout보다 높다 | screen_lateroll_k49_s4_1031_184753_4b41; screen_lateroll_k49_s5_1031_184758_5d9f | 81.67/82.00(평균 81.83); rollout 81.17/81.00; seed 0·4·5 평균 82.11; 짝 +1.00/+0.50/+1.00 | P1·P2 맞음, 승격 안 함 | parent 문턱 실패(짝 평균 +0.83 < 2.69); 규칙 충돌로 사람 판단이 필요할 수 있음; 메커니즘 근거 없음 | L2124–2125, L2109–2111; 커밋 421b782 |
| H-C13 | 10-31 R99 | CUB | full rollout이 앞쪽 블록에서 이미지 무관 고정 패턴을 끌어온다 | analysis_cub_rollout_fixed_1031_193620_442e | 겹침 차 0.02~0.05, 이미지별 TCKD 손해와 상관 없음 | P1·P2 틀림 | 설명이 맞지 않는다 | L2110; 커밋 a48b7f3 |
| H-C14 | 10-31 R100(QUEUE 20:40 TrustMask) | CUB | teacher 고르기·거르기(TrustMask) 대 student만, K=98·49·29·12; 결과로 단 1개 screen(K=29, s0)의 형태를 고르는 규칙을 먼저 적음 | analysis_cub_teacher_filter_1031_202037_032d; 기준선 screen_teacher_topk_k29_s0_1031_202120_8e2b | trustfilt trysel K=29 선택기 0.076, 총 12.99 GFLOPs | 결과 없음(범위 끝) | 스케줄러가 돌지 않아 대기 11개 | L2101–2107; 커밋 a7900dc |

##### 표 3. 이름 붙은 방법·선택기

| ID | 날짜·라운드 | 데이터셋 | 주장·예측(등록 규칙) | 대표 run/analysis id | 핵심 수치(acc/WGA, 짝 차이·95% CI 그대로) | 판정 | 실패·중단 이유 / 해석 | 출처(PROGRESS 줄, 커밋) |
|---|---|---|---|---|---|---|---|---|
| maskedkd(cls_attn_L11) | 10-30~10-31 | Waterbirds, CUB | harness 기준선 | screen_maskedkd_k49_s0_1030_135953_3e16; final_maskedkd_k12_s1_1030_201811_e49a 등 | Waterbirds @98 90.69/64.66(Full 90.83/66.67); @49 89.24/51.88; @29 87.65/43.61(L2441은 87.66); @12 85.15/23.31; final @12 s1~s3 84.15/21.05, 84.24/23.31, 84.24/22.56(평균 84.21/22.31); CUB @49/29/12 s0 80.50/79.17/76.00 | 기준선 | K=12 소수 그룹 붕괴는 seed와 무관하게 안정 | L2413, L2422, L2433, L2441, L2814, L2234, L2210, L2186 |
| midattn(L9 CLS attention) | 10-30 R2–R8 | Waterbirds | L9 top-K가 rollout 수준이다(대리 지표 72.18) | screen_midattn_k49_s0_1030_153152_3b79; screen_midattn_k12_s0_1030_170938_9fc6 | @49 89.91/57.89(MaskedKD 대비 WGA +6.01, rollout 64.66·center 60.15보다 낮음); e45에 70.68까지 올랐다가 하락; @12 87.66/30.08(random 33.83보다 낮음) | 승격 안 함, 계열 닫음 | 첫 대리 지표 실패; 원인은 되먹임(H-W8) | L2425, L2435, L2453–2455, L2504 |
| gradattn | 이전 설정 초안 | 기록 없음 | 마지막 블록 기울기 attention(parent maskedkd) | 제출 안 함 | 기록 없음 | 제출 안 함 | Waterbirds 근거가 없음; 마지막 블록은 장소 정보를 가장 많이 넘김(H-W7) | L2417, L2598 |
| toknorm | 이전 설정 초안 | 기록 없음 | 기록 없음 | 제출 안 함 | 기록 없음 | 제출 안 함 | Waterbirds 근거가 없음 | L2417 |
| attnwin | 이전 설정 초안, H-W9 | Waterbirds | 연속 창 하나 | 제출 안 함 | 표 1 H-W9 참조 | 기각 | H-W9 분석이 근거를 주지 않음 | L2417, L2474, L2486 |
| l11nohn | 10-30 R4 | Waterbirds | L11에서 고노름 토큰 제외 | 제출 안 함 | 기록 없음 | 기각 | H-W6 | L2445 |
| center | 10-30~10-31 | Waterbirds, CUB | 위치 사전지식 기준선(주장 대상 아님) | screen_center_k12_s0_1030_135953_c64e 등 | Waterbirds @49 90.16/60.15; @29 88.99/62.41; @12 88.74/56.39; @12 s1 87.99/51.88, s2 88.41/49.62, s3 88.91/54.89; final @12 s1~s3 88.32/54.89, 89.16/54.14, 88.57/51.88; CUB @49/29/12 80.17/79.00/76.00 | 기준선 | K=12에서 가장 높은 기준(L2467); K=49에서 MaskedKD보다 WGA 8%p 높음 | L2433–2434, L2465–2467, L2631, L2721, L2792, L2847, L2218, L2194, L2170 |
| grid | 10-30~10-31 | Waterbirds, CUB | 기준선 | screen_grid_k49_s0_1030_135953_19b7 등 | Waterbirds @49/29/12 84.74/35.34, 81.65/36.84, 83.90/35.34; final @12 83.74/35.34, 83.40/35.34, 82.15/35.34; CUB 77.33/74.50/74.33 | 기준선 | CE보다 낮음 | L2422, L2441, L2465, L2722, L2783, L2847, L2222, L2198, L2174 |
| random | 10-30~10-31 | Waterbirds, CUB | 기준선 | screen_random_k49_s0_1030_135953_14e9 등 | Waterbirds 85.40/36.09, 82.49/27.82, 83.49/33.83; final @12 84.57/37.59, 82.82/35.34, 84.15/39.10; CUB 78.83/74.00/75.33 | 기준선 | 기록 없음 | L2422, L2441, L2465, L2733, L2793, L2866, L2226, L2202, L2178 |
| tome | 10-30~10-31 | Waterbirds, CUB | 기준선(예산에 맞춰지지 않음) | screen_tome_k49_s0_1030_135953_1e32 등 | Waterbirds @49 89.66/51.13, @29 89.66/51.13(우연한 일치로 봄), @12 88.99/48.12(teacher 2.69배); final @12 89.66/48.87, 89.74/51.13, 90.49/52.63; CUB 79.00/79.67/78.17 | 기준선 | CUB에서 teacher top-1 일치 0.5~0.8%라 soft label 정보가 거의 없음 | L2453, L2479, L2704, L2774, L2833, L2135, L2214, L2190, L2166 |
| oracle | 10-30, 10-31 | Waterbirds, CUB | 분석 전용 상한 | screen_oracle_k12_s0_1030_135953_d16c; screen_oracle_k12_s0_1031_130151_6802 | Waterbirds @12 87.49/50.38(center@12보다 낮음); CUB @12 76.33(총 45.2147 GFLOPs) | 참고점 | 흩어진 attention top-K는 출처와 상관없이 연속 원판에 진다 | L2505, L2162 |
| rollout | 10-30~10-31 | Waterbirds, CUB | 기준선 | screen_rollout_k49_s0_1030_135953_a1a9 등 | Waterbirds @49 89.66/64.66; @29 89.82/65.41(s1 88.99/63.16); @12 87.24/45.11; final @12 86.99/51.88, 87.99/51.88, 89.32/48.87; CUB @49 81.67(s4 81.17, s5 81.00, 평균 81.28); @29 80.83(s4 81.33, s5 80.67, 평균 80.94); @12 78.33 | 기준선 | K=29·49에서 가장 강함 | L2422, L2441, L2461, L2603, L2704, L2760, L2832, L2133, L2120, L2182 |
| priorroll | 10-30 R10–R18 | Waterbirds | log rollout − d²/(2σ²), σ = √(K/π) | screen_priorroll_k12_s0_1030_175140_405f 등 | 표 1 H-W12 참조; trysel total 10.077 | 닫음 | parent rollout에 K=29에서 짐 | L2551–2556, L2562–2564, L2667 |
| priorrand | 10-30 R11 | Waterbirds | 분해용(random 점수 + 같은 사전) | 초안 뒤 삭제 | 기록 없음 | 쓰지 않음 | 이긴 결과가 없어 필요 없음 | L2564 |
| gradroll | 10-30 R13–R34 | Waterbirds | Chefer relevance rollout이 K=12에서 모든 기준선을 이긴다 | final_gradroll_k12_s1_1030_201811_faf0; final_gradroll_k12_s2_1030_212126_da50; final_gradroll_k12_s3_1030_220958_176b | final 87.99/63.16, 88.41/62.41, 87.57/51.88(3-seed 87.99/59.15); seeds 1,2,3: maskedkd 대비 +3.78 [+2.74, +4.82]/+36.84 [+20.23, +53.46] WIN; grid +4.89 [+3.42, +6.36]/+23.81 [+8.14, +39.48] WIN; random +4.14 [+1.03, +7.25]/+21.81 [+2.30, +41.32] WIN; center −0.70 [−1.53, +0.14]/+5.51 [−6.35, +17.38] n.s.; rollout −0.11 [−3.71, +3.49]/+8.27 [−3.09, +19.64] n.s.; tome −1.97 [−4.05, +0.10]/+8.27 [−11.50, +28.04] n.s.; full −3.17 [−5.48, −0.86] LOSS/−8.27 [−24.56, +8.02] n.s. | CLAIM_REFS 실패, '실패한 방향' | seed 3에서 WGA 붕괴; 2 seed 때의 rollout 대비 WIN이 사라짐; Full s1 대비 −3.34/−3.76으로 허용 오차 밖 | L2685, L2703–2705, L2761–2766, L2822–2824, L2834–2839, L2848–2852, L2868, L2743 |
| gradrep | 10-30 R16–R19 | Waterbirds | gradroll 대체 실험(∩maskedkd 유지, 나머지 random) | screen_gradrep_k12_s0_1030_193817_c83d | 87.99/54.89; gradroll 대비 −0.17/−6.01 | 대체 실험 | 이득이 고유 토큰에서 온다는 방향은 맞지만, rollout 대비 약 9.8은 남음 | L2635, L2683–2684 |
| suffdisc | 10-30 R8 ~ 10-31 R63 | Waterbirds | student sufficiency로 원판 위치를 ±2 안에서 고른다(parent center, r=2) | final_suffdisc_k12_s1_1031_002441_5d86; final_suffdisc_k12_s2_1031_002448_664e; final_suffdisc_k12_s3_1031_002453_9ebe; analysis_suffdisc_decomp_1030_202612_878c | final 90.08/65.41, 89.66/60.90, 89.16/60.90(평균 89.63±0.46/62.40±2.60); seeds 1,2,3 WGA: maskedkd +40.10, rollout +11.53 [+5.82, +17.23], tome +11.53 [+0.58, +22.47], grid +27.06, center +8.77 [+4.06, +13.47], random +25.06 모두 WIN; acc WIN maskedkd +5.42 [4.18, 6.66], grid +6.53, random +5.78; n.s. rollout +1.53, tome −0.33, center +0.95; full −1.53/−5.02 n.s.; 분해 centre_frac 0.024~0.032, mean_shift 2.03~2.06, 일치율 0.34~0.43, ∩maskedkd 0.11~0.14 | 감사 PASS 없음; R57에 사람이 주장 대상에서 뺌 | 비용 1.49배(15.02 대 10.07); K=12 한정; Full 허용 오차 밖; Parent check UNPROVEN; rollout@29·@49가 비슷한 비용에서 비슷함 | L2519–2524, L2707–2712, L2907–2910, L2939, L2310 |
| suffstride | 10-31 R56–R63 | Waterbirds | suffdisc와 같은 규칙, 간격 2, 후보 9개 | screen_suffstride_k12_s0_1031_074452_d5ef | 89.24/60.90, 11.8641 GFLOPs | 기록만 | 표 1 H-W34 참조 | L2320, L2275 |
| suffdisc r=1 | 10-31 R38–R40 | Waterbirds | 비용 맞춤 변형 | screen_suffdisc_k12_s0_1031_011600_6b15; screen_suffdisc_k12_s1_1031_011604_6add | 표 1 H-W24 참조 | 닫음 | ±2 범위가 필요하다 | L2912, L2945–2948 |
| jitdisc | 10-30 R18 ~ 10-31 R43 | Waterbirds | 같은 25개 후보에서 원판을 균등 무작위로 고름(parent suffdisc, 대조군) | screen_jitdisc_k12_s0_1030_195912_ead1 외 3개 | 표 1 H-W19·H-W27 참조; trysel total 10.088 | 대조군 | 이득은 sufficiency 선택에서 온다는 근거 | L2670–2672, L2692–2694, L2383 |
| adaroll | 10-30 R15–R19 | Waterbirds | rollout 순위 + 이미지별 k_i ∝ exp(H) | screen_adaroll_k49_s0_1030_192757_7edc | 표 1 H-W17 참조 | 닫음 | WGA 조건 64.22에 0.31 못 미침 | L2618, L2682 |
| conceptcov | 10-31 R35–R37 | Waterbirds | Codex IDEA 1, NMF 개념 커버리지 | screen_conceptcov_k12_s0_1031_000621_b88e | 표 1 H-W23 참조 | 닫음 | random·grid보다 낮음 | L2870, L2893 |
| Codex IDEA 2(sparse-residual 기울기 귀속) | 10-31 R35 | Waterbirds | 기록 없음 | 제출 안 함 | 비용 1~3 GFLOPs/img | 제출 안 함 | 닫힌 gradroll 계열과 겹침 | L2871 |
| rollcam / patchcam | 10-31 R63–R65 | CUB | patch logit lens(× rollout) | analysis_cub_tckd_scores_1031_095253_a64e | 표 2 H-C2a 참조 | 방법 등록 안 함 | random보다 나쁨 | L2263 |
| gxi_top1 / gxi_dark / attnvnorm | 10-31 R58–R62 | CUB | 토큰별 점수(H-C1a) | analysis_cub_softlabel_fidelity_1031_082711_df82 | 표 2 H-C1a 참조 | gxi는 방법 등록 안 함 | rollout이 같은 KL을 더 싸게 낸다 | L2307, L2282 |
| lateroll(roll6) | 10-31 R65–R99 | CUB | 블록 6~11만으로 rollout(parent rollout) | screen_lateroll_k12_s0_1031_130339_f599 등 | @12 78.33(10.0753), @29 81.33(12.99), @49 82.67/81.67/82.00(16.4464); 선택기 0.0765(rollout 0.1682) | 승격 안 함 | H-C3 기각; H-C12 parent 문턱 실패; 노벨티 작음 | L2265, L2158, L2154, L2143, L2109–2111, L2248 |
| sinkfree | 10-31 R93–R94 | CUB | maskedkd 점수 + 고노름 제외(parent maskedkd) | screen_sinkfree_k12_s0_1031_180704_f0b3 등 | 표 2 H-C11 참조; trysel K=12 10.073 | 계열 멈춤 | 예측 둘 다 틀림; 노벨티 약함 | L2136–2137, L2127–2130 |
| trustfilt | 10-31 R100 | CUB | teacher 상위 1.5K 안에서 lateroll(parent lateroll, uses_teacher_cache) | 아직 screen 안 함 | trysel K=29 선택기 0.076, 총 12.99 GFLOPs | 결과 없음 | H-C14 결과 뒤에 낸다 | L2103 |
| teacher_topk | 10-31 R100 | CUB | 사람이 harness에 추가한 기준선(teacher 지도 top-K) | screen_teacher_topk_k29_s0_1031_202120_8e2b | 기록 없음 | 대기 | 타당성 요건 2번: teacher 지도 방법은 같은 K의 teacher_topk를 이겨야 함 | L2104, L2101 |
| union_half / shift_best / win_* / top_* | 10-30 R6–R9 | Waterbirds | 분석 전용 선택 | analysis_window_fidelity_1030_165418_e276; analysis_prior_rollout_1030_174424_16a6 | shift_best@12 kl_worst 0.049, WGA 60.90 | 분석 전용 | 기록 없음 | L2471, L2489, L2514, L2536 |

##### 기준선 격자 (1D)

###### Waterbirds screen seed 0 (acc/WGA)

| 방법 | K=49 | K=29 | K=12 |
|---|---|---|---|
| maskedkd | 89.24/51.88 | 87.65/43.61(L2441은 87.66) | 85.15/23.31 |
| rollout | 89.66/64.66 | 89.82/65.41 | 87.24/45.11 |
| center | 90.16/60.15 | 88.99/62.41 | 88.74/56.39 |
| tome | 89.66/51.13 | 89.66/51.13 | 88.99/48.12 |
| random | 85.40/36.09 | 82.49/27.82 | 83.49/33.83 |
| grid | 84.74/35.34 | 81.65/36.84 | 83.90/35.34 |
| oracle | 기록 없음 | 기록 없음 | 87.49/50.38 |

- CE 89.32/66.42(L2422).
- 관문: MaskedKD@98 90.69/64.66, Full 90.83/66.67(L2413).
- K=12 WGA 순위: center 56.39 > tome 48.12 > rollout 45.11 > grid 35.34 > random 33.83 > maskedkd 23.31(L2479).

###### Waterbirds final K=12 비교군 (acc/WGA)

| 방법 | s1 | s2 | s3 |
|---|---|---|---|
| maskedkd | 84.15/21.05 | 84.24/23.31 | 84.24/22.56 |
| rollout | 86.99/51.88 | 87.99/51.88 | 89.32/48.87 |
| tome | 89.66/48.87 | 89.74/51.13 | 90.49/52.63 |
| center | 88.32/54.89 | 89.16/54.14 | 88.57/51.88 |
| grid | 83.74/35.34 | 83.40/35.34 | 82.15/35.34 |
| random | 84.57/37.59 | 82.82/35.34 | 84.15/39.10 |
| full@196 | 91.33/66.92 | 90.58/67.67 | 91.58/67.67 |

###### CUB screen seed 0 (acc, 총 GFLOPs/img)

| 방법 | K=49 | K=29 | K=12 |
|---|---|---|---|
| lateroll | 82.67(16.4464) | 81.33(12.99) | 78.33(10.0753) |
| rollout | 81.67(16.4487) | 80.83(12.9923) | 78.33(10.0776) |
| maskedkd | 80.50(16.4444) | 79.17(12.9881) | 76.00(10.0734) |
| center | 80.17(16.4594) | 79.00(13.003) | 76.00(10.0883) |
| tome | 79.00(14.4982, tome_r 46) | 79.67(11.999, tome_r 98) | 78.17(11.999) |
| random | 78.83(16.4594) | 74.00(13.003) | 75.33(10.0883) |
| grid | 77.33(16.4594) | 74.50(13.003) | 74.33(10.0883) |
| oracle | 기록 없음 | 기록 없음 | 76.33(45.2147) |

- CUB 관문(R68): Full 82.17, CE 80.83, MaskedKD@98 82.56. 허용 오차 0.67이라 문턱 81.50. σ 1.35, 문턱 2.69.
- CUB 잡음 seed: rollout@49 s4 81.17, s5 81.00(평균 81.28); maskedkd@49 s4 80.50, s5 81.33(평균 80.78); rollout@29 s4 81.33, s5 80.67(평균 80.94); maskedkd@29 s4 79.67, s5 80.17(평균 79.67). K=49·29에서 seed 3개 기준으로 허용 오차 안에 드는 기준선이 없다. maskedkd의 claim-grade 최소 K는 98 그대로(L2133, L2114).
- CUB lr sweep: 5e-5 77.67 / 1e-4 80.83 / 3e-4 78.67(L2242).

##### 이 범위의 하네스·도구 변경/추가

- **사람이 바꾼 잠금 파일·harness**
  - stage2 boot가 잠금 파일 state/recipe.json에 cub 항목을 더해 digest가 어긋났다(41f9e44de641 대 033df9786a4a). relock 전까지 스케줄러가 멈췄다(L2414–2415).
  - 9c99bba(타당성 규칙, 전체 job 이력)와 eb0e3ff(CUB 전환, 평균 정확도 판정)가 들어왔다(L2310).
  - c5753fd autosave가 위 두 커밋의 잠금 파일 변경을 되돌렸다. 되돌린 판에서는 config.STAGE2 = "cub"이다(L2303, L2266).
  - relock 커밋 42906db, 85a0f77, 40acab6, a60e875: config.STAGE1 = "cub", NOISE_SEEDS (4, 5), BASELINE_KEEPS (49, 29, 12)(L2242).
  - 38efc2f: ctx.teacher_map과 teacher_topk 기준선 추가(L2101).
  - 4a6deb7: MaskedKD@98 조건만 실패하면 부트를 진행한다(L2101).
  - c43df77: TrustMask 1회 지시(L2101).
- **사람용 스크립트**
  - agent/stage2_boot.sh: CUB teacher 학습 뒤 commit·relock하고, `harness.submit --baselines --dataset cub`를 --force 없이 부른다(L2414, L2266, L2252).
  - switch_stage.sh는 "HUMAN, once"라서 실행하지 않았다(L2312).
- **harness 동작에서 드러난 것**
  - `harness.submit --tier final`은 본체와 refs 7개를 함께 넣고, 중복은 skip한다(L2753, L2884).
  - final tier는 seed 1~3만 받는다(L2368).
  - harness/train.py 188·207행은 tier와 무관하게 같은 seed를 쓴다(L2366).
  - report.py는 CI 상한(hi)이 0보다 작을 때만 LOSS로 판정한다(L2943).
  - harness/test_eval.py는 `final/test_*.json`에 쓴다(L2931).
- **증거 묶음(harness/evidence.py)의 한계**
  - 묶음 전체 120k자, 파일 하나 12k자(FILE_LIMIT), 분석 json 하나 4000자, 절 하나 12k자에서 자른다.
  - run id는 전체 id만 잡는다(`final_`로 시작해야 하고 끝에 `\b`가 필요하다).
  - 묶음에 들어가는 것은 인용 id의 metrics.json, queue/done의 job snapshot, git log -25 --stat뿐이다.
  - 출처: L2395, L2391, L2387, L2375, L2337, L2921–2924.
- **validator**
  - `.backward`와 `.manual_seed`를 막는다(L2447). `torch.manual_seed` 때문에 suffdisc_decomp 첫 제출이 거부됐다(L2695).
  - 스케줄러 실행 때 check_source(validate.py)가 소스를 검사한다(L2271).
- **에이전트가 만든 운영 규칙**
  - GPU 여유가 8GB 이상일 때만 trysel을 돌린다(L2425, L2619, L2637).
  - 에이전트 분석은 priority 6으로 넣는다(L2426).
  - 대기 작업은 8개를 넘기지 않는다(AGENT_PROMPT 6항; L2183 등).
  - 앞으로는 PROPOSALS 커밋을 먼저 하고 제출한다(L2360).
  - 원격에 잠금 파일을 바꾼 사람 커밋이 있으면 라운드 중에 rebase하지 않는다(L2304).
- **이 세션의 도구 권한 제약**
  - `python -c`, 변수가 든 for 루프, `harness.report`, `--status`, `python3`, py_compile, `python -I -c`, python heredoc이 승인 대기로 막혔다(L2409, L2405, L2735, L2815, L2277, L2271, L2267, L2254, L2241).
  - `.venv/bin/python -m harness.submit`은 허용됐다(L2271, L2254).
- **Waterbirds 분석 스크립트(에이전트 작성)**
  - analysis/group_fidelity.py(L2416), analysis/register_tokens.py(L2427), analysis/shortcut_probe.py(L2447), analysis/train_condition_gap.py(L2458).
  - analysis/window_fidelity.py: 이전 설정의 analysis/object_window.py를 고쳐 씀(L2469).
  - analysis/proxy_validation.py(L2491), analysis/student_sufficiency.py(L2515), analysis/prior_rollout.py(L2536), analysis/shortcut_inherit.py(L2579), analysis/gradroll_decomp.py(L2634), analysis/suffdisc_decomp.py(L2695), analysis/gradroll_seeds.py(L2840), analysis/suff_teacher_align.py(L2895).
  - analysis/run_ledger.py(L2371)와 analysis/seed_ledger.py(L2351): 둘 다 `api.runs()`만 읽는다. 감사 이력 증명을 우회하려고 만들었다.
- **CUB 분석 스크립트(에이전트 작성)**
  - analysis/cub_softlabel_fidelity.py(L2307), analysis/cub_rollout_depth.py(L2264), analysis/cub_lateroll_refs.py(L2256), analysis/cub_proxy_validation.py(L2239).
  - cub_tckd_scores 분석(L2270). 스크립트 파일명은 기록 없음.
  - token_marginal, token_novelty, adaptive_budget, proxy_nckd, proxy_cwrong, sink_check, sink_spatial, rollout_fixed, teacher_filter 분석(L2146–2149, L2139, L2134, L2128, L2110, L2102). 스크립트 파일명은 기록 없음.
- **선택기(에이전트 작성)**
  - selectors/midattn.py(L2425), selectors/suffdisc.py(L2519), selectors/priorroll.py(L2551), selectors/gradroll.py(L2594), selectors/adaroll.py(L2618), selectors/gradrep.py(L2635), selectors/jitdisc.py(L2670), selectors/conceptcov.py(L2870).
  - selectors/suffstride.py(L2320): 감사 대상 suffdisc.py를 고치지 않으려고 새 파일로 만들었다.
  - selectors/lateroll.py(L2265), selectors/sinkfree.py(L2136), selectors/trustfilt.py(L2103).
  - priorrand는 초안을 쓴 뒤 지웠다(L2564).
- **에이전트가 찾은 버그와 수정**
  - proxy_validation의 부호 보정 버그(L2512).
  - bootstrap sin hash 버그: numpy 생성기와 "CI가 평균을 포함" assert로 고쳤다(L2257).
  - bf16→numpy 형 변환 오류(L2146).
  - 요청문에서 id 바로 뒤에 한글 조사를 붙여 정규식이 id를 못 잡았다(L2375).
  - 요청문에서 seed 2·3 id를 줄여 썼다(L2922).


### 2.4 CUB 탐색 후반·이미지별 예산·전부/없음 (10-31~11-02, R101–R192) — 출처: PROGRESS 1646–2100행

(하위 에이전트가 해당 구간을 전부 읽고 만든 표. 원문 행 번호·커밋은 각 행의 마지막 열.)

#### 가설·방법 표 — PROGRESS.md 1646-2100행 (라운드 192 → 101)

출처: /Users/choejihu/R2E/Loop-Research-for-MaskedKD/PROGRESS.md. 날짜는 UTC 기준이며, run id의 날짜 표기(1031 = 10-31, 1101 = 11-01, 1102 = 11-02)와 로그에 적힌 시각에서 가져왔다. 수치는 모두 CUB `val_acc_last`(%)이고, 따로 적지 않았으면 epochs_done 100이다. screen = seed 0·4·5, final = seed 1·2·3. screen 허용 오차 문턱은 81.50, Parent check 문턱은 2.69다.

| ID | 날짜·라운드 | 데이터셋 | 주장·예측(등록 규칙) | 대표 run/analysis id | 핵심 수치(짝 차이·95% CI 그대로) | 판정 | 실패·중단 이유 / 해석 | 출처(PROGRESS 줄, 커밋) |
|---|---|---|---|---|---|---|---|---|
| H-C14 | 10-31 사전 등록(R100, 범위 밖) → R101~R108 대기 → 11-01 R109 판정 | CUB | common student TCKD 분석: 거르기(trustfilt) vs lateroll, teacher 상위 K(t_pick); 규칙 (a)/(b)/(c)로 trustfilt 스위치 고정; (b) 조건 = "epoch 25에서 CI 위 끝 < 0" | analysis_cub_teacher_filter_1031_202037_032d | final TCKD 거르기 − lateroll: K=29 +0.404 [0.309, 0.506], K=12 +0.869 [0.720, 1.025]; t_pick은 모든 K에서 lateroll보다 나쁨; epoch 25 값 +0.367 [0.277, 0.458] | P1·P2·P3 모두 틀림 | 거르기가 나쁘고 K가 작을수록 더 나쁘다; 코드의 P2 플래그는 true였지만("final보다 작다"만 확인) 사전 등록 문장대로 P2를 틀림으로 판정; 규칙 (c)에 따라 trustfilt 기본형 screen 1개만 냄 | L2058-2061, L2097-2064(스케줄러 정지로 대기); 사전 등록 a7900dc; RESULTS 반영 416d298 |
| trustfilt (QUEUE 20:40 TrustMask 지시, H-C14 규칙 (c)) | 11-01 R109 제출 → R110 판독 | CUB screen | "분석 근거 없는 지시 시험", K=29, seed 0, ADAPTIVE=False, EARLY_ONLY=False; H-C14 기각 규칙으로 판독 | screen_trustfilt_k29_s0_1101_052028_1577 | 81.83 (총 13.3425 GFLOPs/img); lateroll@29 s0 81.33, teacher_topk@29 s0 80.50보다 높고 81.50 위; lateroll 대비 +0.50 < 2.69 | 기각 규칙에 걸리지 않음 → 새 seed로 이어 감(H-C16); 승격 안 함 | "방법 근거"로 쓰지 않음: H-C14 TCKD는 거르기가 lateroll보다 나쁠 것으로 예측했는데 seed 0 결과는 반대 → 재현되면 TCKD-정확도 어긋남을 먼저 분석(타당성 요건 3항) | L2061, L2052-2056 |
| H-C15 | 10-31 R102 사전 등록 → R102~R108 미제출 → 11-01 R109 제출 → R110 판정 | CUB | H-C13이 기각한 "고정 성분" 대신, 앞쪽 블록이 rollout 지도를 공간적으로 번지게 해 상위 K가 덩어리로 뭉치고(multi-view 근거) 그 때문에 TCKD를 잃는가; 인과 대조 = 이웃 억제 상위 K(분석 쪽에서만) | analysis_cub_rollout_cluster_1101_052312_4f10 | 자기상관 +0.065 [0.061, 0.070]; 이미지별 뭉침 차이와 TCKD 손해의 상관 K=29 ρ −0.020 [−0.100, 0.069]; 이웃 억제 roll0 기준 K=29 +0.386 [0.293, 0.485] | P1 맞음, P2·P3 틀림 | "뭉침은 있지만 충실도 손해의 원인이 아니다"; 이웃 억제는 TCKD를 오히려 나쁘게 함 → 이웃 억제 방향은 만들지 않음; 스케줄러가 꺼지고 대기 11개 > 8개라 R102~R108 동안 내지 못함 | L2093-2095, L2062, L2050; 사전 등록 6059daf; analysis/cub_rollout_cluster.py |
| H-C16 | 11-01 R110 사전 등록·제출 → R112 판정 | CUB screen | trustfilt@29 seed 0 결과(81.83)가 seed 4·5에서 재현되는가; P1 seed 4·5 평균 ≥ 81.50, P2 rollout@29보다 높음, P3 parent(lateroll) 비교 | screen_trustfilt_k29_s4_1101_054136_636e, screen_trustfilt_k29_s5_1101_054141_7ad5; P3 비교: screen_lateroll_k29_s4_1101_055810_8619, screen_lateroll_k29_s5_1101_055814_a9a4, screen_teacher_topk_k29_s4_1101_055819_fa5a, screen_teacher_topk_k29_s5_1101_055826_eae2 | s4 81.33, s5 80.83; seed 4·5 평균 81.08 < 81.50; s4 = 같은 seed rollout@29 81.33; seed 0·4·5 평균 81.33 (중간값: s4 epoch 60 val 80.83) | P1 틀림, P2 틀림 | 기각 규칙대로 "seed 0 결과(81.83)는 잡음이었다" → TrustMask 계열 종료; 이미 낸 lateroll·teacher_topk seed 4·5는 기준선 기록으로 둠(대기 파일을 지우는 것은 harness 밖 조작) | L2054, L2046, L2045, L2039-2040; 사전 등록 819adba |
| H-C17 | 11-01 R112 사전 등록·제출 → R114 오류·재제출 → R115 판정 | CUB | KD 기울기가 teacher 확률에 선형 → epoch 평균 목표의 편향; lateroll Gumbel top-K(τ=1 주 조건) 평균이 결정적 top-K보다 full teacher에 가까운가; 균등 random 평균은 그렇지 않은가(지표 타당성 대조); P1·P3가 맞을 때만 Gumbel 선택기 | analysis_cub_mask_average_1101_061802_efa4 (7초 만에 오류), analysis_cub_mask_average_1101_064019_340d (재제출) | final bias_kl(g1) − KL(det): K=49 −0.088 [−0.116, −0.061], K=29 −0.082 [−0.146, −0.022], K=12 +0.139 [0.018, 0.263]; τ=0.5 K=12 −0.330 [−0.428, −0.233] | P1·P2 틀림, P3 맞음 | "확률적 추출의 평균이 결정적 top-K보다 full teacher에 가깝지 않다" → 방향 종료, Gumbel 선택기는 만들지 않음; τ=0.5가 세 K 모두 det보다 낮았지만 τ는 기술값이고 결과를 보고 고르지 않음; 첫 run 오류(AttributeError, `_roll6` 층 인덱싱)는 한 줄 수정 뒤 재제출, 새 사전 등록으로 보지 않음 | L2042, L2027-2029, L2020-2021; 사전 등록 92ea1b1; 수정 075db77 |
| H-C18 | 11-01 R116 사전 등록·제출·판정 | CUB | lateroll 분해: lateroll screen student 6개 + K=29 s0 epoch 25·50으로 MaskedKD·rollout·center와의 겹침, swap(L∖M, L∖R → random·grid), 가운데 거리; 감사용 분해 근거(AUDIT_PROMPT 15항) | analysis_cub_lateroll_decomp_1101_070348_b793 | K=29 student 3개: MaskedKD 겹침 0.41~0.48; L∖M → random swap 시 TCKD +0.31~+0.52 (CI 모두 > 0); rollout 겹침 0.74; R − L +0.07~+0.08 (CI > 0); L∖R → random +0.015~+0.033 (CI가 0 포함); lateroll이 덜 가운데로 쏠림 +0.05~+0.09 패치 | P1·P2·P4 맞음, P3 틀림 | 규칙대로 rollout 대비 메커니즘은 주장하지 않음; MaskedKD 대비 분해 근거는 갖췄지만 rollout(부모) 대비 구성요소 효과는 정확도로도 토큰 수준으로도 확인되지 않음; 나중에 R179 감사 요청에서 분해 근거로 인용 | L2015, L2017-2018, L1670; 사전 등록 717e29e |
| H-C19 | 11-01 R117 사전 등록·제출 → R118 판정 | CUB | rollout만 고르는 토큰(R∖L)을 R∪L 밖 random으로 바꾸면 가린 teacher TCKD가 좋아지는가; lateroll student 6개 중 K=29 3개로 판정; 결과가 어떻든 H-C18 P3 판정은 뒤집지 않는다고 미리 적음 | analysis_cub_rollout_only_1101_071727_7bcc | K=29 TCKD(swapRL_rand) − TCKD(R)의 CI가 student 3개 모두 0 포함 (−0.012·−0.015·−0.022) | P1 틀림, P2 맞음 | "rollout만 고르는 토큰도 random과 구별되지 않는다" → rollout-vs-lateroll 토큰 분해 방향 종료; P2는 정의상 거의 자명하고 기각 규칙은 P1에만 걸려 있어 판정에 쓰지 않음 | L2004-2006, L1998-2000; 사전 등록 6603dc5 |
| H-C20 (Codex 11-01 IDEA 2를 다듬음) | 11-01 R122 사전 등록·제출 → R123 판정 | CUB | student 블록 8 특징 → rank-6 NMF 개념; CLS가 쓰는 개념을 체감 이득으로 덮어 고르기(CC)가 lateroll@29 student 3개에서 lateroll보다 TCKD가 낮은가; CCu·CW 대조; rank·블록·초기값 고정; 사전 등록에 "P1이 틀릴 가능성이 높다"(H-W23·H-C6·H-C15)고 적음 | analysis_cub_concept_cover_1101_085134_5a45 | TCKD(CC) − TCKD(L) = +3.37·+3.36·+3.35 (CI 모두 > 0); CC 3.69~3.73, random 2.06; lateroll과의 겹침 4% (우연 15%) | P1 틀림, P2·P3 맞음 | "CLS 가중 개념 덮기는 lateroll보다 KD 신호를 더 지키지 않는다" → 개념 덮기 계열 종료; P2(CC < CW)는 P1이 맞을 때만 의미가 있어 쓰지 않음; CC가 random보다 나쁜 원인은 사후 분석하지 않음 | L1977-1978, L1972-1974; 사전 등록 b922462 |
| H-C21 | 11-01 R126 사전 등록·제출 → R128 판정 | CUB screen | lateroll이 K=20에서도 screen 허용 오차(81.50) 안에 드는가(주 지표 = 허용 오차 안의 최소 K); 예측은 "밖"(보간 ≈ 79.8); 밖이면 20~29를 더 훑지 않음; 소스 lateroll@69541b, K만 바꿈 | screen_lateroll_k20_s0_1101_100242_f95e, screen_maskedkd_k20_s0_1101_100251_336a, screen_rollout_k20_s0_1101_100255_f59b, screen_random_k20_s0_1101_100259_6430 | lateroll@20 s0 82.00, rollout@20 79.83, maskedkd@20 78.00, random@20 73.33; maskedkd − random 4.67 (중간값: rollout e10 val 51.50) | P1 틀림(허용 오차 안), P2 맞음 | seed 1개라 주 지표에 쓰지 않음; K=20에서도 토큰 선택이 중요한 영역; 규칙상 lateroll@20 seed 4·5를 낼 차례였지만 QUEUE(최우선)가 rollout 변형 탐색을 멈춰서 내지 않음 | L1957-1959, L1952, L1945-1946; 사전 등록 3a7f8ee |
| H-C22 (이미지별 teacher 예산 0단계 go/no-go) | 11-01 R128 사전 등록·제출 → R128·R129 잠금·좀비로 대기 → R130 판정 | CUB | KD 신호 품질 = full KD 대비 logit 기울기 오차 ‖p_T − q_K‖₂, K=0은 ‖p_T − y‖₂; H1 이미지별 필요 K 분포; H2 해석(align·spread·sal_last·drift) vs 비해석(kd29·ent) 신호; H3 oracle 연속 배분 vs 고정 K vs 전부/없음; H4 멘토의 뒤집힌 U자; 사전 기대 "H2 실패"(H-C7 때문); 규칙: H1 거짓이면 방향 종료 | analysis_cub_budget_gonogo_1101_104255_4a16 (priority 5) | H1 0/5, H3 5/5, H2 aon 형태에서 random도 5/5 (숫자는 PROPOSALS H-C22); 정합: screen 3-seed CE 80.83 > maskedkd@29 79.67, center@29 79.61 | H1 거짓, H3 참, H2 신호 정보 없음(lin 형태는 모든 신호가 고정 K보다 나쁨), 갈래 비교(K=29) 불확실, H4 뒤집힌 U자 아님 → 이미지별 예산 방향 종료 | 결과를 보고 H1 정의(K=0 포함 여부)를 바꾸지 않음; QUEUE 설명("필요량이 비슷하면")과 실제 실패 모양("대부분 0으로 치우침")이 달라 PROGRESS 첫 줄에 사람 판단 거리로 적음; RESULTS "Teachability 정리" 절 작성 | L1947, L1933-1936; 사람 커밋 97b3249·292ef47 |
| H-C23 (전부/없음 집중을 학습으로 확인) | 11-01 R138 사전 등록 → R150 K=29 판정 → R153 P3 판정 | CUB screen | P1 rand_dyn 3-seed 평균 > maskedkd@29(79.67) 및 짝 2/3; P2 dynkd > rand_dyn(같은 판정); P3(K=12에서 차이가 더 큼)는 P1이 참일 때만; 예산 주의: batch 128에서 18장만 teacher 전체 → 평균 27.6 토큰 | K=29: screen_dynkd_k29_s0_1101_145520_48c3, screen_rand_dyn_k29_s0_1101_145525_79b0, screen_dynkd_k29_s4_1101_145529_d102, screen_rand_dyn_k29_s4_1101_145534_d590, screen_dynkd_k29_s5_1101_150155_f994, screen_rand_dyn_k29_s5_1101_151255_4296; K=12: screen_rand_dyn_k12_s0_1101_163714_2f8d 외 | K=29 (총 12.5819): rand_dyn 80.83·80.33·81.83 = 81.00 > maskedkd@29 79.67, 짝 +1.67·+0.67·+1.67; dynkd 80.33·80.67·81.33 = 80.78, dynkd − rand_dyn −0.50·+0.33·−0.50; rand_dyn − CE +0.17 (짝 +2.17·−2.17·+0.50); rand_dyn − rollout@29 +0.06, − lateroll@29 −1.00; K=12 (총 9.5632): rand_dyn 79.50·81.33·81.83 = 80.89 − maskedkd 76.72 = +4.17 (짝 +3.50·+4.17·+4.83); rand_dyn@12 − CE +0.06 (짝 +0.83·−1.17·+0.50) | P1 참, P2 거짓(차이 불확실), P3 참 | 이득은 주로 "라벨보다 나쁜 가린 teacher를 뺀 것"; rand_dyn은 K=12·29 모두 CE 수준이고, 소수 이미지에 준 full teacher가 CE에 더하는 것은 보이지 않음 | L1892-1894, L1830-1831, L1811; 사전 등록 48898ca; 사람 커밋 faeb3cd |
| dynkd (엔트로피로 고르는 전부/없음 선택) | 11-01 R138~R154 | CUB screen | H-C23 P2: dynkd > rand_dyn | screen_dynkd_k29_s0_1101_145520_48c3, screen_dynkd_k29_s4_1101_145529_d102, screen_dynkd_k29_s5_1101_150155_f994, screen_dynkd_k12_s0_1101_163718_78af, screen_dynkd_k12_s4_1101_163733_a713, screen_dynkd_k12_s5_1101_163746_4a1a | K=29: 80.33·80.67·81.33 = 80.78 (총 12.5819, teacher 4.9397, mean_kept 27.56); K=12: 79.83·81.00·81.50 = 80.78 (총 9.5632, mean_kept 10.72); dynkd@12 − rand_dyn@12 = −0.11, 짝 +0.33·−0.33·−0.33 | P2 거짓(K=29); K=12에서는 차이가 불확실(기술값) | 엔트로피 선택은 무작위와 구별되지 않았음 | L1849, L1834, L1829, L1817, L1810, L1803 |
| rand_dyn (사람이 추가한 builtin 기준선: 무작위 전부/없음) | 11-01 R138 ~ 11-02 R174 | CUB screen | 같은 평균 예산에서 무작위 이미지에 teacher 전체를 주는 기준선 | screen_rand_dyn_k{12,29,49,98}_s{0,4,5,6,7}_… (H-C23·H-C25·H-C27 행 참조) | K=12 80.89, K=29 81.00, K=49 80.89, K=98 81.28 (seed 0·4·5); CE 대비 5-seed: rand_dyn@29 +0.43, rand_dyn@98 +0.60 | K=12~98에서 80.89~81.28로 평평한 CE 수준 | K≤29에서는 MaskedKD보다 낫지만 CE를 넘지 못함; K=98에서는 KD 비중이 0.25로 maskedkd(0.5)와 달라 비교가 섞임(H-C26) | L1891, L1773, L1714, L1767 |
| H-C24 (전부/없음 틀의 신호 비교) | 11-01 R154 사전 등록·제출 → R158 판정 | CUB screen | K=12, seed 0·4·5; 해석 신호 `align_dyn`(student rollout–캐시 teacher rollout 순위 상관이 낮은 이미지, 캐시 비용을 빼 m=6) vs 비해석 `kdhist_dyn`(마지막 KD 손실이 큰 이미지, m=7); 판정: 평균 + 짝 2/3, 평균 차 0.33 이하면 불확실; 예측: 둘 다 rand_dyn과 불확실 | smoke_align_dyn_k12_s0_1101_174711_95af, smoke_kdhist_dyn_k12_s0_1101_174717_2197, screen_align_dyn_k12_s0_1101_174726_2df8, screen_align_dyn_k12_s4_1101_174735_5d50, screen_align_dyn_k12_s5_1101_174743_56e0, screen_kdhist_dyn_k12_s0_1101_174730_0fb5, screen_kdhist_dyn_k12_s4_1101_174739_13a9, screen_kdhist_dyn_k12_s5_1101_174748_53c6 | align 80.17·80.83·80.50 (총 9.6306), 평균 80.50 vs rand_dyn 80.89 (−0.39, 짝 1/3); kdhist 80.00·80.83·79.83 (총 9.5632), 평균 80.22 (−0.67, 짝 1/3); kdhist − align −0.28; smoke mean_kept align 9.1875 = 6·196/128, kdhist 10.72 = 7·196/128 | Q1 거짓, Q2 거짓, Q3 불확실 | "전부/없음 틀에서 이득은 집중 자체이고, 해석·학습 상태 신호 모두 K=12에서 무작위보다 선택을 개선하지 못한다"; "거짓"은 규칙상 판정일 뿐, 두 신호가 무작위보다 나쁘다는 주장은 아님 | L1804-1807, L1798, L1792, L1786, L1779-1780; 사전 등록 bf15ed2 |
| H-C25 (전부/없음 효율 곡선의 끝) | 11-01 R158 사전 등록·제출 → R159 판정 | CUB screen | R1: K=49에서 rand_dyn − maskedkd < K=29의 +1.33; R2: rand_dyn@98 < maskedkd@98(82.56) | screen_rand_dyn_k49_s0_1101_190515_ccab, screen_rand_dyn_k49_s4_1101_190522_983e, screen_rand_dyn_k49_s5_1101_190526_0e9d, screen_rand_dyn_k98_s0_1101_190530_0832, screen_rand_dyn_k98_s4_1101_190535_b5c8, screen_rand_dyn_k98_s5_1101_190539_cd98 | K=49 80.00·81.33·81.33 (총 16.42), rand_dyn − maskedkd 평균 +0.11 (짝 −0.50·+0.83·0.00); K=98 80.67·81.50·81.67 (총 25.21), 평균 81.28 < 82.56 (짝 −0.33·−0.50·−3.00, 3/3) | R1 참, R2 참 | 두 곡선은 K=49 근처에서 엇갈림; 집중의 이득은 MaskedKD가 CE보다 나쁜 K≤29에서만 나타남; R159의 "정규화 구조 탓이 아니다" 해석은 R160에서 고침(KD 총비중이 다름) | L1781, L1772-1774, L1767; 사전 등록 4e3e789 |
| H-C26 (mk_halfkd: KD 비중 혼동 ablation) | 11-01 R160 사전 등록·제출 → R161 smoke → R162 판정 | CUB screen | `selectors/mk_halfkd.py` = MaskedKD top-K + 모든 이미지 kd_weight 0.5 (0.5·CE + 0.25·KD, teacher 비용은 maskedkd@98과 같음); 진단 ablation이고 주장이 아님; 판정: 중간점 81.92 ± 0.33과 짝 2/3으로 D1 덮기 / D2 희석 / 불확실 | smoke_mk_halfkd_k98_s0_1101_203947_428e, screen_mk_halfkd_k98_s0_1101_203954_2f5c, screen_mk_halfkd_k98_s4_1101_203959_bb22, screen_mk_halfkd_k98_s5_1101_204003_05ab | 81.33·81.50·82.67, 평균 81.83 (총 25.04); rand_dyn@98 대비 짝 +0.67·0.00·+1.00; maskedkd@98 대비 짝 +0.33·−0.50·−2.00; smoke: teacher 17.41 + student 7.63 = 25.04 | 불확실(덮기·희석이 둘 다 일부); D1은 확인되지 않음 | R2("모든 이미지에 조금씩 > 소수에 통째로")를 덮기만의 효과로 읽지 말 것; K=98에서 고정 K의 우위 중 일부는 KD 비중 차이에서 옴 | L1768-1769, L1762, L1757-1759; 사전 등록 1a2c682 |
| H-C27 (seed 6·7로 교차점 재현) | 11-01 R163 사전 등록·제출 → R168 판정 | CUB screen | 교차점(K=29 rand_dyn > maskedkd, K=98 rand_dyn < maskedkd)을 판정에 쓰지 않은 seed 6·7로 재현; builtin만 씀; seed 두 개 모두 예측 부호면 재현, 아니면 "재현 불확실" | screen_rand_dyn_k29_s6_1101_215056_3fe9, screen_maskedkd_k29_s6_1101_215100_14b0, screen_rand_dyn_k98_s6_1101_215105_a208, screen_maskedkd_k98_s6_1101_215109_4112, screen_rand_dyn_k29_s7_1101_215113_d43f, screen_maskedkd_k29_s7_1101_215118_b650, screen_rand_dyn_k98_s7_1101_215122_b95c, screen_maskedkd_k98_s7_1101_215126_017f | s6: rand_dyn@29 81.67, maskedkd@29 80.50, rand_dyn@98 81.33, maskedkd@98 82.17; s7: 81.50, 81.67, 81.83, 82.50; K=29 짝 +1.17(s6)·−0.17(s7), 5-seed 4/5 양수, 평균 +1.00; K=98 짝 −0.83(s6)·−0.67(s7), 5-seed 5/5 음수, 평균 −1.07 | C1 "재현 불확실", C2 "K=98 재현" | 효율 곡선 절의 K≤29 서술을 약하게 고침 | L1752-1753, L1747, L1742, L1737, L1732, L1723, L1727; 사전 등록 3bf625b |
| H-C28 (CE·Full seed 6·7 기준점) | 11-01 R168 사전 등록·제출 → R169 E1 → R170 E2 | CUB screen | H-C27의 한계("CE 수준"은 seed 0·4·5에만 근거)를 채움; E1 "rand_dyn ≈ CE"(문턱 0.83), E2 "KD 이득 재현" | screen_ce_k0_s6_1101_230256_cb6e, screen_ce_k0_s7_1101_230304_50d4, screen_full_k196_s6_1101_230309_8730, screen_full_k196_s7_1101_230313_4eff | CE s6 81.33, s7 80.17; Full s6 82.00, s7 82.33; rand_dyn@29 − CE +0.33(s6), +1.33(s7); Full − CE +0.67(s6), +2.17(s7); 5-seed 평균 CE 80.80, Full 82.17 (KD 이득 +1.37); CE 대비 5-seed: rand_dyn@29 +0.43, maskedkd@29 −0.57, rand_dyn@98 +0.60, maskedkd@98 +1.67 | E1 seed 6·7에서 재현되지 않음(s7이 문턱 밖, 방향은 rand_dyn > CE); E2 KD 이득 재현 | seed 7의 CE는 seed 0·4·5 범위 안이라 "쉬운 seed"로 보이지 않음; RESULTS의 "rand_dyn은 CE 수준" 서술을 5-seed 기준으로 약하게 고침 | L1724, L1719, L1714; 사전 등록 dac9311 |
| H-C29 (mix_dyn: 절반은 full, 나머지는 작은 K) | 11-02 R171 사전 등록·제출 → R172 K=29 판정 → R174 K=98 판정 | CUB screen | `selectors/mix_dyn.py`: 같은 예산의 절반은 무작위 이미지에 teacher 전체, 나머지는 남은 이미지가 똑같이 나눠 MaskedKD top-K; 비율 0.5 고정; M1 mix > maskedkd@29, M2 mix < rand_dyn, M3는 K=98에서 "중간" 예측; 비율·K·seed는 추가하지 않음 | screen_mix_dyn_k29_s0_1102_002353_9d45, screen_mix_dyn_k29_s4_1102_002357_d2a8, screen_mix_dyn_k29_s5_1102_002401_a7c4, screen_mix_dyn_k98_s0_1102_002405_3354, screen_mix_dyn_k98_s4_1102_002410_a8ef, screen_mix_dyn_k98_s5_1102_002414_ad9e | trysel K=29 총 12.988; K=29 79.17·78.00·78.67 = 78.61, − maskedkd@29 0.00·−1.67·−1.50 (평균 −1.06), − rand_dyn −1.67·−2.33·−3.17; K=98 (총 25.16) 81.33·80.50·82.00 = 81.28, − rand_dyn@98 +0.67·−1.00·+0.33 (평균 0.00), − maskedkd@98 +0.33·−1.50·−2.67 (평균 −1.28) | M1 거짓(예측과 반대); M2 mix < rand_dyn(예측대로, 3/3); M3 앞쪽 불확실; M3 뒤쪽 참 | K=29에서 혼합은 두 끝보다 모두 낮음; K=98에서는 혼합 ≈ rand_dyn < maskedkd로 예측한 "중간"이 아님; 두 예산 모두 "더해진다"가 아님 → H-C29 종료 | L1710-1711, L1705, L1700, L1695-1696; 사전 등록 4ec930f; QUEUE 2026-11-01 22:40 |
| H-C30 (고정 K 효율 곡선의 K=98 칸) | 11-02 R175 사전 등록·제출 → R177 F2·F3(rollout) → R178 F1·F3(lateroll) | CUB screen | rollout·lateroll은 K≤49만 있었음; F1 lateroll@98 ≥ 81.50; F2 rollout@98 ≥ 81.50; F3 maskedkd@98과 비교; 결과를 보고 K·seed를 더하지 않음 | screen_rollout_k98_s0_1102_020122_4467, screen_rollout_k98_s4_1102_020129_44d7, screen_rollout_k98_s5_1102_020133_2625, screen_lateroll_k98_s0_1102_020138_8a4c, screen_lateroll_k98_s4_1102_020142_9191, screen_lateroll_k98_s5_1102_020146_a022 | 총 25.04; rollout 81.17·81.00·82.00 = 81.39 (K=49 81.28 대비 +0.11), − maskedkd@98 짝 +0.17·−1.00·−2.67 (평균 −1.17); lateroll 82.17·82.83·82.50 = 82.50, − maskedkd@98 평균 −0.06 (짝 +1.17·+0.83·−2.17) | F1 참; F2 거짓(예측과 반대); F3 rollout 쪽은 maskedkd@98 > rollout@98, lateroll 쪽은 불확실 | K=98에서는 고정 K 선택 규칙 간 이득이 사라지고, lateroll 곡선은 K=29부터 82.0~82.5로 평평함 → H-C30 종료 | L1690-1691, L1688, L1681, L1676-1677; 사전 등록 2e17f9e |
| H-C31 (CUB final 효율 곡선 K=49, 같은 총비용 비교) | 11-02 R179 사전 등록 → R181 seed 2 제출 → R186 seed 2 완료; seed 3 미제출 | CUB final | AUDIT_PROMPT 17항의 같은 총비용 비교(lateroll@29 12.99 vs maskedkd@49 16.44)에 CUB final K=49가 필요함; seed 1부터 하나씩 내고, seed 3개 뒤 G1~G3 판정; K=12는 screen에서 lateroll이 CE보다 낮아(78.56) 뺌 | final_lateroll_k49_s1_1102_034050_9f5a + final_maskedkd_k49_s1_1102_034050_d0b8, final_rollout_k49_s1_1102_034050_c1e4, final_tome_k49_s1_1102_034050_9b6d, final_grid_k49_s1_1102_034050_f172, final_center_k49_s1_1102_034050_dbd2, final_random_k49_s1_1102_034050_5828; seed 2: final_lateroll_k49_s2_1102_043001_b758, final_maskedkd_k49_s2_1102_043001_cd83, final_rollout_k49_s2_1102_043001_2aed, final_tome_k49_s2_1102_043001_61ab, final_grid_k49_s2_1102_043001_e20e, final_center_k49_s2_1102_043001_d845, final_random_k49_s2_1102_043001_3091 | s1: lateroll@49 81.83, maskedkd@49 82.17, rollout@49 82.50, tome@49 79.67 (grid·center·random s1 값은 기록 없음); s2: lateroll@49 82.33, random@49 78.83 (16.4594 GFLOPs/img); 나머지 s2 값은 기록 없음 | 판정 전(미완) | seed 2·3은 큐가 빈 라운드에 내고 Aircraft가 시작되면 GPU를 양보하기로 함; R192까지 seed 3은 제출되지 않음 | L1671-1672, L1661-1662, L1657, L1653, L1648 |
| lateroll@29 흐름(승격·Parent check STUCK·final·감사) | 11-01 R114~R116 screen·STUCK → R128~R147 final → 11-02 R179 감사 요청 → R181·R183 NEEDS-MORE STUCK → R192까지 12:32 NEEDS-MORE | CUB screen·final | screen 허용 오차 81.50 안; Parent check(rollout 대비 문턱 2.69); final seed 1·2·3은 사람 지시 "lateroll STUCK에 대한 답"으로 돌린 고정 K 기준선이고 주장이 아님(소스 sha 69541b) | screen_lateroll_k29_s4_1101_055810_8619, screen_lateroll_k29_s5_1101_055814_a9a4; final_lateroll_k29_s1_1101_104303_ef38, final_lateroll_k29_s2_1101_125958_6470, final_lateroll_k29_s3_1101_140937_ec98 | screen 81.33·82.33·82.33 = 82.00; lateroll − rollout 짝: K=49 +1.00·+0.50·+1.00, K=29 +0.50·+1.00·+1.67 (평균 +0.83, +1.06 < 2.69); final 82.33·80.33·81.50 = 81.39; 감사용 compare(final, cub, seed 1·2·3): − maskedkd +1.17 [+0.75, +1.58], − rollout +0.94 [+0.71, +1.18], − tome +1.61 [+1.37, +1.85], − grid +6.06, − center +3.11 [+0.83, +5.39], − random +6.44, − full −0.33 [−2.23, +1.56] | 승격 안 함; Parent check STUCK; 감사 NEEDS-MORE 두 번(04:23, 04:55) → STUCK, 12:32에도 NEEDS-MORE | 문턱 2.69가 rollout@49(81.28)에서 Full(82.17)까지 거리 0.89보다 커서, rollout의 자식은 Full을 1.8 %p 넘어야 통과하는 구조적 문제; 감사 caveat: 문턱 1.92 미만, Parent check UNPROVEN, novelty 약함, harness digest가 잠금 1f0373dc8ed0과 다름; 감사는 묶음 구성(과거 digest, diff 본문·PROPOSALS) 때문에 막힘 | L2030, L2022-2023, L2012-2013, L1928, L1913, L1896, L1670, L1660, L1656-1658, L1646 |
| teacher_topk@29 (타당성 요건 2번 기준선) | 10-31 제출 → 11-01 R110·R115·R116 기록 | CUB screen | teacher 지도를 쓰는 방법은 같은 K의 teacher_topk를 이겨야 한다 | screen_teacher_topk_k29_s0_1031_202120_8e2b, screen_teacher_topk_k29_s4_1101_055819_fa5a, screen_teacher_topk_k29_s5_1101_055826_eae2 | 80.50·78.83·80.67, 평균 80.00 (총 13.3554); 같은 K의 lateroll 82.00, rollout 80.94 | 허용 오차(81.50) 밖 | MaskedKD 논문의 "teacher attention으로 고르기가 나쁘다"와 같은 방향 | L2051, L2022, L2010 |
| Codex 아이디어 1 (대조 토큰 게이트 / margin 귀속) | 11-01 R104 PROPOSALS에 추가 → R105·R120 기존 결과로 점검 → R123·R124 보류 | CUB | student 예측 클래스 대 경쟁 클래스 margin으로 토큰 점수를 매김 | 기록 없음(실행 없음) | 관련 기존 결과: H-C5·H-C6 logit lens 클래스 증거와 add-one TCKD 회복의 상관 −0.091; H-C2a patchcam KL K=25 4.83 대 random 3.03; H-C5(analysis_cub_token_marginal_1031_165359_d18b)·H-C6 신호가 ρ 절댓값 0.1을 넘지 못함 | 기각은 아님(margin 대조형은 직접 재지 않음); 보류 | 이미 기각된 "student 클래스 증거" 축과 겹쳐 근거가 없음 → 탐색 횟수만 늘어남 | L2082, L2077, L1989-1990, L1975, L1969 |
| Codex 아이디어 2 (CLS 가중 NMF 개념 덮기) | 11-01 R104 추가 → R121 설계 → R122 H-C20으로 사전 등록 | CUB | 공간 덮기가 아니라 특징 덮기(H-C15와 구분); multi-view 가설(Allen-Zhu & Li, QUEUE 20:40) | H-C20 행 참조 | H-C20 행 참조 | H-C20에서 P1 틀림 → 계열 종료 | H-C15의 "흩어 덮기는 TCKD를 나쁘게 한다"와 어떻게 다른지 먼저 적어야 했음 | L2082, L1985, L1977 |
| (중단) lateroll Gumbel 선택기 | 11-01 R115 | CUB | H-C17 P1·P3가 맞을 때만 사전 등록·screen 1개 | 기록 없음 | 기록 없음 | 만들지 않음 | H-C17 P1이 틀렸음 | L2043, L2020 |
| (중단) 이웃 억제 선택기 | 11-01 R110 | CUB | H-C15의 인과 대조 방향 | 기록 없음 | K=29 +0.386 [0.293, 0.485] (TCKD가 더 나빠짐) | 만들지 않음 | 이웃 억제는 TCKD를 나쁘게 함 | L2050 |
| (중단) 학습 진행에 따라 K를 바꾸는 schedule 방향 | 11-01 R112 | CUB | 학습 중 K 변경 | 기록 없음 | 기록 없음 | 내지 않음 | harness는 FLOPs를 학습 초반 몇 스텝에서만 잼(harness/train.py 267행) → 초반에 K를 줄이면 비용이 적게 찍혀 공정한 비교가 안 됨 | L2041 |
| (중단) lateroll 질량 덮기로 이미지별 K 배분 | 11-01 R116 | CUB | 이미지별 K 배분 분석 | 기록 없음 (H-C7: analysis_cub_adaptive_budget_1031_170029_c9ac) | H-C7 집중도 신호 +0.534 [+0.418, +0.653] | 초안 단계에서 그만둠 | H-C7이 이미 student 신호 기반 이미지별 예산을 기각함; 초안을 쓰다 analysis/cub_adaptive_budget.py를 실수로 덮어썼고 HEAD로 되돌림(커밋 diff 없음) | L2014 |
| (중단) lateroll@20 seed 4·5 | 11-01 R128 | CUB screen | H-C21 규칙상 다음 단계 | 기록 없음 | 기록 없음 | 내지 않음 | QUEUE(최우선)가 rollout 변형 탐색을 멈추고 lateroll을 K=29 고정 기준선으로 정함; 0단계 판정이 먼저 | L1946 |
| (중단) 뒤집힌 U자 재시험(멘토, 중간 일치도) | 11-01 R154·R163 | CUB | 이미지별 KD 이득 vs CE student–teacher attribution 일치도의 뒤집힌 U자 | 기록 없음 (H-C22 H4로 이미 시험) | 기록 없음 | 다시 내지 않음 | H-C22 H4에서 뒤집힌 U자가 아니었음; 대기 8개 한도, 오프라인 근거 약함 | L1807, L1754, L1933 |
| (중단) H-C24 K=29 확인 | 11-01 R158 | CUB screen | 신호 비교를 K=29에서 확인 | 기록 없음 | 기록 없음 | 내지 않음 | K=12에서 Q1·Q2가 모두 거짓 | L1780 |
| (보류 → H-C29로 실행) 혼합 배분(일부 full + 나머지 작은 K) | 11-01 R154·R159·R163 보류 → 11-02 R171 실행 | CUB screen | QUEUE 22:40의 후보 | H-C29 행 참조 | 기록 없음(보류 당시) | 보류했다가 H-C29로 냄 | 보류 이유: rand_dyn이 K=98까지 CE 수준이라 "full teacher를 받은 이미지가 CE보다 나아진다"는 근거가 약함; 대기 한도 | L1807, L1775, L1754, L1710-1711 |

##### 기준선 수치 (이 범위에 나온 값)

- CUB screen CE: seed 0 78.67, seed 4 82.50 (L1824, L1797); 3-seed 80.83 (L1935, L1791); 5-seed 80.80 (L1714); s6 81.33, s7 80.17 (L1719).
- CUB screen Full: 5-seed 82.17 (s6 82.00, s7 82.33 포함) (L1714); Parent-check 설명에도 rollout@49 → Full 82.17로 나옴 (L2013).
- CUB screen 고정 K (seed 0·4·5 평균): maskedkd@29 79.67, maskedkd@98 82.56, maskedkd@12 76.72, maskedkd@49 80.78, rollout@49 81.28, rollout@29 80.94, lateroll@49 82.11. seed 0만: center@49 80.17, tome@49 79.00, grid@49 77.33, random@49 78.83 (L1979); K=29 grid 74.50, random 74.00, tome 79.67, center 79.00 (L1994). maskedkd@98 s0 81.00 (L1688).
- CUB final Full KD: s1 cub_final_full_k196_s1_1030_153055_d87b = 82.83; s2 final_full_k196_s2_1101_125958_cc04 = 79.83 (s1보다 3.00 낮음); s3 final_full_k196_s3_1101_140937_e8fa = 82.50 (총 42.7686) (L1928, L1885, L1844). 평균 81.72.
- CUB final 고정 K@29 (seed 1·2·3, 평균): maskedkd 81.33·79.17·80.17 = 80.22; rollout 81.33·79.33·80.67 = 80.44; tome 80.67·78.67·80.00 = 79.78; center 78.33·77.17·79.33 = 78.28; grid 75.50·75.83·74.67 = 75.33; random 74.67·75.00·75.17 = 74.94 (L1879, 1874, 1869, 1859, 1864, 1854).
- Waterbirds 2단계 (harness 자동 기준선, 주장에 쓰지 않음): waterbirds_final_maskedkd_k98_s3_1031_201502_0f31 val 평균 90.91 (25.04) (L2035); waterbirds_final_ce_k0_s3_1031_201502_f7a9 끝남(값 기록 없음) (L2045); waterbirds_final_maskedkd_k29_s1_1031_201502_4be8 = 87.24 (12.9875) (L2011); waterbirds_final_random_k29_s1_1031_201502_830c = 81.57 (13.0024) (L2004); waterbirds_final_tome_k29_s1_1031_201502_610a = 89.74 (11.9985) (L1999); waterbirds_final_oracle_k12_s1_1031_201502_7b51 = 88.24 (45.2138, 분석 전용 oracle) (L1993).
- Aircraft 게이트 (2단계 = FGVC-Aircraft): aircraft_final_full_k196_s1_1102_123044_ed5d (13:10 UTC e75), aircraft_final_maskedkd_k98_s1_1102_123044_bd9b (e28) (L1654); aircraft_final_ce_k0_s3_1102_132227_55cb = 66.43; aircraft_final_maskedkd_k29_s1_1102_132227_6542 = 66.71 (L1650); aircraft_final_full_k196_s3_1102_132227_69cc = 67.43; aircraft_final_maskedkd_k98_s3_1102_132227_c979 = 67.00 (L1647). 3-seed 평균과 짝 CI는 이 범위에 기록 없음.
- 총 GFLOPs/img: 고정 K=29 maskedkd 12.9881, rollout 12.9923, lateroll 12.99, center·grid·random 13.003, tome 11.999; K=49 16.4594 (center·random), tome@49 14.4982; K=98 25.04; K=12 maskedkd 10.0734, rollout 10.0776, lateroll 10.0753; Full 42.7686; rand_dyn·dynkd@29 12.5819; rand_dyn·dynkd·kdhist@12 9.5632; align_dyn@12 9.6306; rand_dyn@49 16.42, @98 25.21; mix_dyn@98 25.16; mix_dyn@29 trysel 12.988; mk_halfkd@98 25.04; teacher_topk@29 13.3554; trustfilt@29 13.3425.

##### 이 범위의 하네스·도구 변경/추가

- 사람 커밋 63cc33b: 스케줄러를 다시 돌려 R101~R108의 정지 STUCK을 해제함 (L2058).
- 사람 커밋 97b3249·292ef47: QUEUE에 이미지별 teacher 토큰 예산을 넣고, harness에 per-image budget·observe·ALLOC_REFS 5개를 추가함. 직후 sched.log 461행에 잠금 불일치 "LOCK harness digest 3b594cc1646f vs locked 1de56a738eb7; not starting jobs"가 찍힘 (L1944, L1950).
- 스케줄러 좀비 문제: scheduler.py 37행 alive()의 os.kill(pid, 0)이 os.execv 재시작 뒤 거두지 않은 좀비를 살아 있다고 봐서 MAX_JOBS=4가 참. 연구자는 고치지 않고 STUCK으로 넘김 (L1939). 사람 커밋 faeb3cd에서 "스케줄러 좀비 수정"과 함께 `rand_dyn` 기준선을 추가함 (L1891).
- 사람 커밋 8f67ca5: 2단계를 FGVC-Aircraft로 정하고 할 일 1~5를 줌. 이후 Aircraft 다운로드가 실패함(stage2_boot.log curl 28; BOOT_STATUS `[stage2] STOPPED: aircraft data preparation failed`) (L1666, L1663, L1656).
- 사람 커밋 faeb3cd·8f67ca5 때문에 harness digest가 잠금(1f0373dc8ed0)과 달라짐. 감사 caveat로 적음 (L1670).
- 연구자가 만든 분석 스크립트: analysis/cub_rollout_cluster.py (H-C15, 6059daf) (L2093). H-C17 분석의 `_roll6` 층 인덱싱 버그를 한 줄 고침(`out.attn[i]`, i = 6..11; 075db77). 원인은 harness/models.py `student_forward`가 요청하지 않은 층을 None으로 채운 목록을 돌려주는 것 (L2027-2028).
- analysis/cub_adaptive_budget.py를 실수로 덮어썼다가 HEAD로 되돌림. 커밋 diff는 없음 (L2014).
- 연구자가 만든 선택기: `selectors/mk_halfkd.py` (H-C26, 1a2c682) (L1768); `selectors/mix_dyn.py` (H-C29, 4ec930f) (L1710); `align_dyn`·`kdhist_dyn` (H-C24, bf15ed2, 파일 경로 기록 없음) (L1804). trustfilt 선택기는 범위 밖인 R100에서 만들었고, 범위 안에서는 screen에만 냄 (L2061).
- harness 동작 확인: harness/train.py 132·164행에서 kd_weight는 재정규화 없이 `ALPHA*w*KD`로 들어감 (L1762). 176행 손실은 이미지별 (1−α)CE+αKD / CE의 배치 평균 (L1774). 267행은 FLOPs를 학습 초반 몇 스텝에서만 잼 (L2041). log.txt에는 epoch별 val_acc가 없음 (L1763).
- 검사 방식: 로컬 trysel·분석 실행은 금지(AGENT_PROMPT 4항)여서 harness/validate.py 규칙을 코드를 읽어 맞춤 (L2096). 임의 Python 실행이 권한으로 막혀 harness smoke tier(30 step)로 대신 검사함 (L1807). 무인 세션에서는 백그라운드 대기 명령이 승인을 요구해 막힘 (L1968).
- 감사 요청 파일 agent/AUDIT_REQUEST.md 작성. 묶음 180k에 맞추려고 run id를 6개만 적음 (L1669-1670).
- PROPOSALS에 "2026-11-01 ideas from Codex (independent)" 두 개를 추가함 (L2082).


### 2.5 Aircraft 대리 지표·lateroll 감사·효율 곡선 (11-02~11-03, R179–R231) — 출처: PROGRESS 1501–1645행

(하위 에이전트가 해당 구간을 전부 읽고 만든 표. 원문 행 번호·커밋은 각 행의 마지막 열.)

#### PROGRESS.md 1501–1645줄 가설·방법 표 (notes_D 1절 기반)

| ID | 날짜·라운드 | 데이터셋 | 주장·예측(등록 규칙) | 대표 run/analysis id | 핵심 수치(짝 차이·95% CI 그대로) | 판정 | 실패·중단 이유 / 해석 | 출처(PROGRESS 줄, 커밋) |
|---|---|---|---|---|---|---|---|---|
| H-C32 | 11-02~11-03(00:10 UTC); 라운드 226 등록, 227–231 진행 | CUB | lateroll@12 final, CUB 효율 곡선의 낮은 끝(QUEUE 08:50 3번); E1 lateroll@12 평균 < CE final 81.00(확신 높음); E2 lateroll − maskedkd > 0(중간); E3 \|lateroll − rollout\| ≤ 0.5(낮음); 코드·sel_args·K 조정 없음, 주장·감사 대상 아님, H-C31 판정에 넣지 않음; seed는 하나씩 큐가 빈 라운드에(대기 8개 규칙); seed 3 뒤 한 번 판정 | final_lateroll_k12_s1_1102_225104_b47e; final_lateroll_k12_s2_1102_232847_70cb; final_lateroll_k12_s3_1102_235618_322a; 기준선 final_maskedkd_k12_s1_1102_225104_7267 등 | s1 lateroll 78.83(총 10.0753 GFLOPs/img, teacher 2.446); s1 maskedkd 78.83; tome 80.00; rollout 78.83(10.0776); center 76.00; grid 76.17; random 76.83(10.0883); s2 lateroll 78.67(10.0753) | 미판정(라운드 231에 남은 job 8개) | GPU 161분 유휴로 냄; K=49는 H-C31로 끝났고 K=12만 비어 있었음; 1030 날짜 tome·grid·center·random@12 s3는 Waterbirds 시기 run이라 CUB용을 새로 냄 | L1501–1512; 커밋 0343e81 |
| H-A18 | 11-02; 라운드 225 | CUB | H-A17의 이미지별 고리가 방법 차이(lateroll 대 maskedkd)에서 오는가, 아무 두 student 사이 결합인가; rollout 대비에서도 보이는가; A1·A2·N1·N2 | analysis_signal_outcome_null_1102_224035_6eb6(36 s); CUB final K=29 student 9개(seed 1·2·3 × lateroll·maskedkd·rollout) | A1 rollout 대비 Spearman +0.10 / +0.17 / +0.18(CI 0 밖); A2 부분 Spearman +0.08(CI 0 포함) / +0.17 / +0.17; N1 귀무 짝 6개 중 CI 하한 > 0은 1개; N2 귀무 부분 Spearman 평균 +0.064 < H-A17 평균 +0.20의 절반 | A1 참(3/3); A2 참(2/3); N1 거짓; N2 참 | 고리는 방법 차이가 있을 때 더 큼 → H-A17 읽기 유지; 단서: 귀무 점추정 6개 모두 양수라 약한 일반 결합 가능; 인과 주장 없음; rollout 마스크는 harness와 같은 곱(A11…A0) | L1513–1514; 커밋 78b8815 |
| H-A17 | 11-02; 라운드 224 | CUB | H-A12 신호 우위와 H-A14 결과 우위가 같은 val 이미지에서 이어지는가; R1·R2 | analysis_signal_outcome_link_1102_223139_feb4; seed 1·2·3 lateroll@29·maskedkd@29 student | R1 Spearman(g, o) +0.31 / +0.25 / +0.26(CI 0 밖); R2 부분 Spearman +0.23 / +0.18 / +0.20(CI 0 밖); 정답 차이와 상관 약 0; seed 엇갈린 상관 +0.19~+0.27 | R1 참(3/3); R2 참(3/3) | run 안 결합보다 이미지 성질로 읽음; 인과 주장 없음; CUB val 600장(클래스당 약 3장)이라 클래스별 분석 대신 이미지별 | L1515–1516; 커밋 ed672e3 |
| H-A16 | 11-02; 라운드 223 | CUB | lateroll 시간 비용이 선택 자체인가 하네스 계산 방식인가; L1~L4(싼 경로 clsrow·lite 측정) | 실패 analysis_lateroll_cheap_path_1102_221813_eaa7; 성공 analysis_lateroll_cheap_path_1102_222047_f44d(73 s) | clsrow 평균 겹침 0.998 < 0.999; lite 0.998 ≥ 0.95; lite / maskedkd@29 = 1.080; 재계산 selector 6.9 ms; lite / maskedkd@49 = 0.986(반복 잡음 수준); clsrow selector 0.81배; 하네스 경로 1.143 | L1 경로별로 갈림(clsrow 거짓, lite 참); L2 거짓; L3 참; L4 거짓 | H-A15 단서 그대로: 계산 방식을 바꿔도 lateroll@29가 같은 시간 maskedkd@49보다 효율적이라 말 못 함; 첫 제출은 analyze.py 바깥 autocast cast 캐시로 값 0개 → 고침; 싼 경로는 selector로 만들지 않음 | L1517–1518; 커밋 d1bdaaf, 고침 869c2ac |
| H-A15 | 11-02; 라운드 222 | CUB | GFLOPs 효율이 학습 1스텝 실제 GPU 시간으로도 이어지는가; W1~W4; RTX A5000 단독, CUDA event, 13개 설정 | analysis_step_walltime_1102_220650_5dde(154 s) | teacher 구간 maskedkd@29 = full의 0.24배; step 전체 0.53배(GFLOPs 비율 0.30); student fwd+grad 약 56 ms 고정; lateroll@29가 maskedkd@29보다 14% 느림(89.3 대 78.0 ms, GFLOPs 차이 0.015%); rollout@29는 lateroll보다 17% 더 느림; 시간으로 lateroll@29는 maskedkd@49보다 4% 느림(GFLOPs로는 0.79배) | W1~W4 모두 참 | 원인: 비융합 attention 블록 6개, float32 rollout, 그 역전파; CUB에서 lateroll@29가 같은 비용 maskedkd@49보다 효율적이라 말 못 함; 사람 판단 요청(GFLOPs만인가 시간 비율도인가) 시작 | L1519–1520; 커밋 f01820e |
| H-A14 | 11-02; 라운드 221 | CUB | 학습 끝난 lateroll@29 student가 같은 seed maskedkd@29·rollout@29 student보다 full teacher 출력에 더 가까운가; T1~T3 | analysis_student_teacher_closeness_1102_215650_213e; student 13개 | T1 KL(maskedkd) − KL(lateroll) +0.144 / +0.190 / +0.119(CI 0 밖); T2 rollout 대비 +0.034 / +0.056 / +0.028(CI 0 밖); Spearman(KL, 정확도) 13개 −0.566 | T1 참; T2 참; T3 거짓(차이는 NCKD보다 TCKD 쪽이 큼) | 보고만: full student가 lateroll보다 더 가까움; 인과 주장 없음; 일관성 확인 통과(정확도 재측정 = val_acc_last) | L1521–1522; 커밋 48b63b4 |
| H-A13 | 11-02; 라운드 220 | Aircraft, CUB | H-A12 대리 우위가 예산(K=12·29·49)이 커지면 줄어드는가; B1~B3 | analysis_lateroll_proxy_kcurve_1102_214606_76f4(Aircraft); analysis_lateroll_proxy_kcurve_1102_214610_76f4(CUB) | B1 roll11 대비 차이 K=49에서 6칸 모두 줄어듦(CI 0 밖); B2 roll0 대비는 Aircraft 3개·CUB seed 1에서 줄고 CUB seed 2·3은 CI 0 포함; B3 K=12에서도 roll11 대비 6칸 모두 CI 0 밖 | B1 참; B2 거짓; B3 참 | 단서: 절대 차이 감소는 KL 자체가 K와 함께 준 결과일 수 있음; 비율 roll11/roll6은 CUB에서 줄고 Aircraft에서 커짐(보고만); 정확도 예측으로 쓰지 않음 | L1523–1524; 커밋 d5bb177 |
| H-A12 | 11-02; 라운드 219 | Aircraft, CUB | Aircraft lateroll@29 판정 전 대리 예측: H-A1 "roll6 마스크가 soft label을 더 지킨다"가 K=29 student(maskedkd@29 seed 1·2·3)에서 보이는가; Q1~Q3 | analysis_lateroll_proxy_k29students_1102_213546_aa9a(Aircraft); analysis_lateroll_proxy_k29students_1102_213550_aa9a(CUB) | Q1 KL(roll6) − KL(roll11) Aircraft −0.79 / −0.86 / −0.51, CUB −0.63 / −0.63 / −0.56(6칸 CI 0 밖); Q2 CUB seed 3 −0.060 [−0.131, +0.007]; Q3 roll11 대비 Aircraft 0.72, CUB 0.61 | Q1 참; Q2 거짓; Q3 참(기술) | 정확도 예측으로 쓰지 않음; random 마스크·bootstrap을 numpy default_rng로 바꿈(H-A1의 sin-hash 대신) | L1525–1526; 커밋 d38e93f |
| H-A11 | 11-02; 라운드 218 | Aircraft, CUB | H-A9·H-A10 데이터셋 대비가 CUB student 하나에만 기대는가; final maskedkd@29 seed 1·2·3에 K=98·29 계산(판정은 K=98만, K=29는 보고만); P1~P3 | analysis_score_source_fidelity_k29students_1102_212537_f655(Aircraft); analysis_score_source_fidelity_k29students_1102_212542_f655(CUB) | P1 Aircraft student − teacher KL +0.084 / +0.062 / +0.057(CI 0 밖); P2 CUB −0.021 / −0.015 / −0.019(CI 상한 모두 Aircraft 하한보다 작음); P3 CUB에서 CI가 0 위인 seed 없음 | P1 참; P2 참; P3 참 | 큰 단서(보고만): 학습 예산 K=29에서는 두 데이터셋 모두 비슷하게 양수거나 불확실해 대비가 안 보임; CUB maskedkd@98 seed 2·3 새 학습은 기준선 중복 위험으로 안 함; py_compile 승인 안 돼 건너뜀 | L1527–1528; 커밋 51c71ed |
| H-A10 | 11-02; 라운드 217 | Aircraft | H-A9 Aircraft 결과(student 점수 마스크 KL > teacher 자기 attention 마스크 KL)가 seed 1 student만의 일인가; maskedkd@98 seed 2·3에 같은 계산; R1·R2 | analysis_score_source_fidelity_seeds_1102_211628_e7e9 | R1 student − teacher KL seed 2 +0.093 [+0.061, +0.127], seed 3 +0.127 [+0.094, +0.165]; R2 CUB seed 1 kl_student 0.0711보다 +0.104 / +0.138(CI 0 밖) | R1 참(두 seed); R2 참(두 seed) | H-A9 Aircraft 쪽은 student 3개로 뒷받침, CUB 쪽은 여전히 seed 1 하나; H-A9 판정은 그대로 두고 별도 등록; analysis끼리 import가 validator에서 막혀 helper 복사 | L1529–1530; 커밋 9644ceb |
| H-A9 | 11-02; 라운드 216 | Aircraft, CUB | H-A6 Aircraft 충실도 손실이 student 점수에서 오는가, 데이터셋·teacher에서 오는가; K=98에서 student 점수·teacher 자기 마지막 블록 CLS attention·random 마스크 비교; S1·S2 | analysis_score_source_fidelity_1102_210713_e8d3(Aircraft); analysis_score_source_fidelity_1102_210717_e8d3(CUB) | kl_student 0.1812 / 0.0711; Jaccard 0.436 / 0.432, 차이 +0.004 [−0.005, +0.013]; teacher 마스크 KL 0.082 / 0.087; 이중차 +0.115 [+0.080, +0.151]; random KL 0.460 / 0.299; 불일치-KL ρ +0.218 / +0.078 | S1 거짓; S2 참 | 겹침 비율은 같지만 Aircraft에서는 student가 놓친 토큰이 teacher에게 더 중요(기술, seed 1 student); teacher attention 마스크는 full teacher forward가 필요해 분석 기준으로만 씀 | L1531–1532; 커밋 f3a6981 |
| H-A8 | 11-02; 라운드 215 | Aircraft, CUB | MaskedKD 점수가 Aircraft에서 더 퍼져 top-K 밖 점수 질량이 크고, 그 질량이 이미지별 KL을 따라가는가; E1·E2 | analysis_attn_mass_fidelity_1102_205746_826c(Aircraft); analysis_attn_mass_fidelity_1102_205750_826c(CUB) | kl@98 0.1812 / 0.0711; top-98 밖 질량 0.113 / 0.099, 차이 +0.0137 [+0.0098, +0.0176]; Spearman Aircraft +0.257 [+0.185, +0.328], CUB +0.366 [+0.291, +0.433] | E1 참; E2 참 | 크기 단서: 질량 차이는 상대 약 14%, KL 차이는 약 2.5배라 퍼짐은 H-A6 차이의 일부만 설명할 가능성; 결과로 selector를 만들지 않음 | L1533–1534; 커밋 f7f9eab |
| H-A7 | 11-02; 라운드 214 | Aircraft, CUB | H-A6 "Aircraft 가린 teacher 충실도가 CUB보다 낮다"가 Aircraft teacher가 덜 확신하는 것만으로 설명되는가; full teacher 최대확률 고정 구간별 비교; C1·C2 | analysis_fidelity_conf_matched_1102_204859_bc28(Aircraft); analysis_fidelity_conf_matched_1102_204903_bc28(CUB) | 일관성 CUB 0.0706, Aircraft 0.1818; 구간별 Aircraft/CUB maskedkd@98 KL 0.648/0.272, 0.537/0.195, 0.272/0.154, 0.045/0.008; 가중 차이 +0.111 [+0.080, +0.142]; 최대확률 평균 0.891 / 0.894 | C1 참; C2 참 | H-A6 단서(teacher 확신)는 맞지 않음; 정확도 차이 원인이라고 쓰지 않음 | L1535–1536; 커밋 c002e69 |
| H-A6 | 11-02; 라운드 213 | Aircraft(대 CUB H-C1) | 같은 K에서 MaskedKD 가린 teacher가 Aircraft에서 CUB보다 soft label을 덜 지키는가; F1·F2 | analysis_aircraft_maskedkd_fidelity_k_1102_204031_9f0e | maskedkd@98 KL 0.182 vs CUB 0.071; top-1 일치 88.0 vs 94.8; 같은 student rollout@98 KL 0.061, top-1 일치 93.1; teacher 77.43 vs 84.67 | F1 참; F2 참; K=49·25에서도 Aircraft 충실도 낮음, K=12에서는 차이 없음 | 데이터셋 차이는 MaskedKD 순위에서 큼; 단서: Aircraft teacher가 덜 확신 → MaskedKD@98 − Full(−0.62, 불확실)의 원인이라 쓰지 않음 | L1537–1538; 커밋 f0da985 |
| H-A5 | 11-02; 라운드 210 제출, 212 판정 | Aircraft | Aircraft maskedkd@49 final seed 1·2·3, lateroll@29(12.99 GFLOPs/img)와 같은 총비용 기준점(16.44, CUB H-C31 G2와 같은 역할, AUDIT_PROMPT 17항); M1 평균이 maskedkd@29 65.29와 @98 67.43 사이; M2 −CE ≥ 0(확신 낮음); 결과 보고 K·seed·기준선 추가 금지 | aircraft_final_maskedkd_k49_s1_1102_193509_429e; aircraft_final_maskedkd_k49_s2_1102_193516_9d71; aircraft_final_maskedkd_k49_s3_1102_193521_573d | 68.43 / 67.43 / 65.00, 평균 66.95, 16.4442 GFLOPs/img; MaskedKD@49 − CE = +0.52 [−4.27, +5.32](95% t CI, df=2) | M1 맞음; M2 평균은 ≥ 0이지만 차이는 불확실 | 참고(주장 아님): K=12 엔트로피-정확도 순위 상관 Aircraft +0.949(H-A3), CUB −0.509(H-C9 ent_self)로 방향이 반대 → 데이터셋 무관 신호로 못 씀; CI 손 계산(python 승인 안 됨) | L1539–1544; 커밋 bc126e1 |
| H-A4 | 11-02; 라운드 205 제출, 206–209 기록 | Aircraft | Aircraft K=29 기준선 seed 2·3(maskedkd·rollout·tome) final, 판정 없는 기술값(3-seed 평균, MaskedKD@29 − CE 짝 CI); 결과 보고 seed·K 추가 금지 | aircraft_final_maskedkd_k29_s2_1102_180321_52e2; aircraft_final_rollout_k29_s2_1102_180325_20b6; aircraft_final_tome_k29_s2_1102_180330_3c69; aircraft_final_maskedkd_k29_s3_1102_180336_347e; aircraft_final_rollout_k29_s3_1102_180341_8606; aircraft_final_tome_k29_s3_1102_180345_552f | s2 MaskedKD@29 64.43(12.9878, CE 66.86보다 −2.43, seed 1 +0.71과 반대); ToMe@29 s2 66.57(11.9988); rollout@29 s2 66.57(12.9921); s3 MaskedKD 64.71, rollout 65.86, ToMe 66.00; 평균 CE 66.43, Full 68.05, MaskedKD@29 65.28, rollout@29 66.43, ToMe@29 66.19; MaskedKD@29 − CE = −1.15 [−5.24, +2.94] | 판정 없음(기록만), 차이는 불확실 | QUEUE 08:50 4번 Aircraft 이전 판정에 감사와 무관하게 필요한 기준선을 미리 돌림; final_refs는 이미 있는 run을 duplicate로 건너뜀(submit.py 136~151행) → 겹침 걱정 해소; 라운드 210은 maskedkd@29를 65.29로 인용 | L1545–1558; 커밋 e9a56b8 |
| H-A3 | 11-02; 라운드 204 | Aircraft | CUB H-C9 "틀린 쪽 확신"(cwrong) 통계량을 Aircraft 같은 8점에 적용; R1~R3 | analysis_aircraft_proxy_cwrong_1102_175553_169e | R1 K=12 ρ −0.316; R2 K=29 −0.400; R3 평균 −0.358 > −0.5, p 0.200 | R1 참; R2 참; R3 거짓 | K=12 음의 ρ는 tome 한 점에 기댐; K=12 순위를 일관되게 맞히는 것은 엔트로피(+0.949); KD가 CE보다 해로운 K에서는 KD 신호가 약할수록 덜 다침, seed 1개라 불확실; 이 계열 Aircraft 대리 분석은 여기서 멈춤 | L1559–1563; 커밋 bfbaf89 |
| H-A2 | 11-02; 라운드 203 등록, 204 판정 | Aircraft | 대리 지표가 Aircraft 정확도 순위를 맞히는가(CUB H-C4와 같은 코드 경로); Aircraft final seed 1 maskedkd·rollout·random·tome × K=12·29 8점; Q1~Q3 | analysis_aircraft_proxy_validation_1102_174801_94bc | 같은 K 안 Spearman(TCKD, 정확도) K=12 +0.949(순위 거꾸로), K=29 −0.800; 평균 +0.074, 순열 p 0.567; K=12 run 4개 모두 CE 66.00 아래 | Q1~Q3 모두 예측대로 | H-A1 대리 예측은 K=29에서만 정확도 근거로 씀; 정확도 값(random@12 64.14 > maskedkd@12·rollout@12 62.43)은 등록 전에 봤다고 밝힘 | L1559, L1564–1568; 커밋 62a3ebc |
| H-A1 | 11-02(17:39–17:40 UTC); 라운드 202 등록, 203 판정 | Aircraft | CUB H-C2c(roll6가 가린 teacher TCKD를 maskedkd 순위·rollout·random보다 잘 지킴)가 Aircraft에서 짝 bootstrap CI로 재현되는가; val 700장, 게이트 student 3개(ce·full·maskedkd@98 seed 1), K=29·12; P1~P3 | analysis_aircraft_lateroll_proxy_1102_173859_778c | 18칸 모두 roll6 TCKD가 roll11·roll0·random보다 낮음(CI 상한 < 0) | P1~P3 모두 참 | 단, seed 1 정확도는 K=12 random 64.14 > maskedkd·rollout 62.43이라 대리-정확도 연결 의심 → H-A2; lateroll 코드·하이퍼파라미터 안 바꾸고 아무것도 고르지 않음 | L1564, L1569–1574; 커밋 9cb3fef |
| H-C31 | 11-02; 라운드 179 등록, 181·194 seed 2·3 제출, 197 판정, 201 종료 | CUB | lateroll@49 final + 같은 seed 기준선 6개; G1 lateroll@49 − maskedkd@49; G2 lateroll@29 − maskedkd@49(같은 비용); G3 \|lateroll@49 − lateroll@29\| ≤ 0.5; 큐가 빈 라운드에 seed; 결과 보고 K·seed 추가 금지; K=12 lateroll final 안 냄 | final_lateroll_k49_s1_1102_034050_9f5a; final_lateroll_k49_s2_1102_043001_b758; final_lateroll_k49_s3_1102_153530_c96e; final_maskedkd_k49_s3_1102_153530_68ef; final_random_k49_s3_1102_153530_ccb4 등 | lateroll@49 81.83 / 82.33 / 82.33; maskedkd@49 82.17 / 80.33 / 82.50; rollout@49 82.50 / 80.83 / 83.00(16.4487); tome 79.67 / 78.83 / 80.50(14.4982); grid 77.83 / 77.83 / 78.50; center 80.00 / 78.67 / 80.33; random 77.33 / 78.83 / 78.83(16.4594), random 평균 78.33; G1 +0.50 [−2.73, +3.73]; G2 −0.28 [−1.85, +1.29]; G3 +0.78 [−2.33, +3.89]; random 대비 짝 +3.83 [+2.40, +5.27](판정 밖) | G1 차이 불확실; G2 예측 틀림; G3 예측 틀림 | lateroll@29의 FLOPs 이득은 같은 비용 maskedkd@49를 넘지 못함 → FLOPs 주장 없음; CI 손 계산 t(0.975, 2) = 4.303; seed 3은 Aircraft에 GPU 양보(STAGE2_PRIORITY −10 vs FINAL_PRIORITY 3)로 라운드 185~193 동안 미룸; 곡선 칸은 K=29·49로 종료 | L1575–1627(특히 L1583–1584, L1575–1576, L1589–1590, L1620–1622) |
| H-C22 | 11-01; 라운드 128 제출, 130 기록 | CUB | 0단계 생사 판정: 이미지별 teacher 토큰 예산; H1(필요량 분위), H3 | analysis_cub_budget_gonogo_1101_104255_4a16 | K* 분위 [0, 0, 0, 0, 49~64], q75 = 0 < 49; 76%의 이미지는 라벨만으로 고정 K=29 수준; 가린 teacher가 라벨보다 full teacher에서 먼 이미지 61~64%; 오라클 추가 여유 −0.045 G | H1 거짓(student 5개 모두); H3 참 | 여유는 대부분 Dynamic KD식 전부/없음(무작위 신호로도 고정 K=29보다 나음)에 있음; "방향 종료" 사람 판단 요청, 1단계 selector 보류 | L1629, L1633–1634 |
| lateroll@29 CUB final 감사 주장 | 11-01~11-02; 라운드 99·115(Parent check), 128(기준선 final), 179(감사 제출), 180·182·184(재제출), 185~231 STUCK | CUB | 처음엔 lateroll@29 final(81.39, CLAIM_REFS 6개); 라운드 180부터 lateroll − maskedkd@29 하나로 좁힘 | final_lateroll_k29_s1_1101_104303_ef38; 근거 분석 analysis_cub_rollout_depth_1031_100143_a4b6, analysis_cub_lateroll_decomp_1101_070348_b793 | 81.39(CLAIM_REFS 6개 CI 0 밖, maskedkd·rollout·tome 대비는 threshold 1.92 미만); +1.17 [+0.75, +1.58](6 run); 비용 12.9900 대 12.9881 GFLOPs/img; screen seed 0·4·5 평균 82.00(허용 오차 81.50); rollout@29 대비 +1.06 < 2.69; lateroll − rollout 짝 K=29 +0.50·+1.00·+1.67, K=49 +1.00·+0.50·+1.00 | 감사 PASS 없음; 03:42·04:23·04:55·12:32 모두 NEEDS-MORE → STUCK | 03:42 harness_digest 불일치(3b594cc1646f·8ac8a710a4ae vs 1f0373dc8ed0), 04:55 잠금 파일 diff 본문·PROPOSALS·selector 이력 요구, 12:32 근거 분석 출력 잘림·H-C2b PROPOSALS 항목 없음(숫자·past locks MATCH는 확인); 그 전엔 Parent check 문턱 2.69 %p를 rollout 자식이 구조적으로 못 넘음 → 고정 K 기준선으로만 final; H-A15·H-A16으로 시간 기준 효율 주장도 못 함 | L1607–1627, L1630–1631, L1634–1636, L1641; 커밋 95bab8f(selectors/lateroll.py 처음 들어감, 10-31 10:04 UTC, 라운드 65) |
| Aircraft 게이트(CE·Full KD·MaskedKD@98 final) | 11-02; 라운드 184(teacher 끝)~192 | Aircraft | harness 게이트: KD 조건 Full − CE ≥ +1.0; MaskedKD@98 ≥ Full − 0.5 | aircraft_final_ce_k0_s1_1102_123044_6d5f; aircraft_final_full_k196_s1_1102_123044_ed5d; aircraft_final_maskedkd_k98_s1_1102_123044_bd9b; seed 2·3 *_1102_132227_* | teacher val 77.43; s1 CE 66.00, Full 68.29(teacher 35.13 / 총 42.77 GFLOPs/img), MaskedKD@98 67.14(25.0369); s2 CE 66.86(7.64), Full 68.43, MaskedKD@98 68.14; s3 CE 66.43, Full 67.43, MaskedKD@98 67.00; 평균 CE 66.43, Full 68.05, MaskedKD@98 67.43; Full − CE = +1.62 [+0.02, +3.22]; MaskedKD@98 − Full = −0.62 [−1.76, +0.52]; MaskedKD@98 − CE = +1.00 [+0.06, +1.94] | harness 판정(13:22 UTC, seed 1): KD 조건 통과(+2.29), MaskedKD@98 조건 실패(−1.15) | 실패는 발견으로 남기고 2단계 계속; MaskedKD@98 − Full은 차이 불확실; CI는 val_acc_last로 손 계산 | L1585–1614(특히 L1593, L1601, L1603) |
| Aircraft K=29·K=12 기준선 seed 1(oracle@12 포함) | 11-02; 라운드 191~198 | Aircraft | 기록만, seed 1개라 판단 안 함 | aircraft_final_maskedkd_k29_s1_1102_132227_6542; aircraft_final_oracle_k12_s1_1102_132227_86cd 등 *_1102_132227_* | K=29: MaskedKD 66.71(12.9878), rollout 66.86, ToMe 66.00, random 64.29; K=12: MaskedKD 62.43(10.0731), random 64.14(10.0880), rollout 62.43(10.0774), ToMe 65.57(11.9988, tome_r 98), oracle 63.71(총 45.21, selector 35.13) | 판단 없음 | K=12 KD run 모두 CE 66.00 아래; ToMe@12는 ToMe@29와 같은 비용이라 비용 맞춤 아님; oracle은 selector 비용 때문에 비용 맞춤 아님 | L1581–1595 |
| H-C23 | 라운드 138 시작(QUEUE 2026-11-01 22:40) | 기록 없음 | 전부/없음 집중을 학습으로 확인 | 기록 없음 | 기록 없음 | 진행 중(이 범위에서 결과 없음) | "방향 종료" 판단 요청에 대한 사람 답 | L1628 |
| dynkd | 라운드 130 기록 | CUB | 전부/없음(Dynamic KD식) 기준선 | 기록 없음 | 기록 없음 | 기록 없음 | H-C22 여유의 대부분이 dynkd식 전부/없음에 있음, 무작위 신호로도 고정 K=29보다 나음 | L1629 |
| rand_dyn | 기록 없음 | 기록 없음 | 기준선 추가(사람 커밋의 config.py 변경) | 기록 없음 | 기록 없음 | 기록 없음 | 사람 커밋 faeb3cd·8f67ca5·bb22ead 중 config.py 변경에 "rand_dyn 기준선 추가" | L1616 |
| H-C21 | 11-01; 라운드 128 무렵 | 기록 없음 | 기록 없음 | job 4개(pid 575448·575896·576025·576152) | 기록 없음 | 기록 없음(metrics.json status done) | 끝났는데 `<defunct>` 좀비로 남아 스케줄러 정지 원인이 됨 | L1633 |
| H-C20 | 11-01; 라운드 122 진행 중 | CUB | CLS 가중 개념 덮기 vs lateroll TCKD | analysis_cub_concept_cover_1101_085134_5a45 | 같이 낸 K=29 center·tome seed 0·4·5 평균 center 79.61, tome 80.39 | 미판정(이 범위) | 기록 없음 | L1640 |
| H-C18 | 라운드 118 이전 종료 | CUB | 기록 없음 | 기록 없음 | 기록 없음 | P3 기각 | MaskedKD 대비 이득은 겹치지 않는 토큰에서 옴; rollout 대비 차이는 토큰 수준에서 불확실 | L1640 |
| H-C19 | 라운드 118 이전 종료 | CUB | 기록 없음 | 기록 없음 | 기록 없음 | P1 기각 | rollout 대비 차이는 어느 방향 swap으로도 토큰 수준에서 불확실 | L1640 |
| H-C14 | 11-01 05:0x UTC 종료 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 라운드 100~108 스케줄러 정지가 63cc33b로 풀린 뒤 끝남 | L1637 |
| H-C13 | 라운드 99 이전 | CUB | 기록 없음 | 기록 없음 | 기록 없음 | 기각 | 메커니즘 미해결 사유로 lateroll@49 승격 안 함 | L1639 |
| suffdisc 2/4부 주장 | Waterbirds 시기(감사 05:13, 06:10 codex) | Waterbirds | suffdisc@12 vs maskedkd@12, 새 seed 4~6 | 기록 없음(유일한 returncode ≠ 0: analysis_group_fidelity_1030_143842_1ea0) | queue/done job 134개 중 returncode ≠ 0은 1개; runs/ metrics.json 116개 모두 done(timeout 0); runs/ 120 = 116 + 실행 중 4 | 두 번 막힘(NEEDS-MORE); 다시 내지 않음 | "run 이력이 빠짐없다는 증거" 요구; api.runs()는 done만 돌려줌(analysis_api.py 57행), queue 이력이 묶음에 없음; 9c99bba 뒤에도 suffdisc 계열이라 QUEUE 지시로 재제출 안 함 | L1642–1643 |
| suffdisc 겹침 주장 | Waterbirds 시기(감사 03:57, 04:06 codex) | Waterbirds | 분석 하나만 인용한 겹침 주장 | analysis_suffdisc_decomp_1030_202612_878c | 10.65–14.14% | NEEDS-MORE 두 번; 다시 내지 않음 | REASON은 값·범위가 맞다고만 적고 빠진 것을 안 적음; H-W30 결과와 함께 주장 1의 분해 근거(AUDIT_PROMPT 15항)로만 넣음 | L1642, L1644 |

언급만: H-C9(ent_self K=12 −0.509, cwrong 통계량; L1543, L1559), H-C4(H-A2 코드 경로; L1564), H-C2c(H-A1이 재현한 CUB 대리 결과; L1569), H-C2b(근거 분석 analysis_cub_rollout_depth_1031_100143_a4b6, PROPOSALS 250행 "roll6", 감사 묶음에서 빠짐; L1607, L1610, L1616), H-C1(CUB MaskedKD 충실도; L1537), H-C18(묶음 H-id 예시로도; L1610), H-W30(suffdisc 겹침 분해 근거; L1644), roll6/roll11/roll0(lateroll/maskedkd 순위/rollout 마스크; L1523, L1525, L1569), lite·clsrow 경로(H-A16; L1517), teacher attention 마스크(분석 기준만; L1532).

##### 이 범위의 하네스·도구 변경/추가
- 사람 커밋 bb22ead(QUEUE 14:10): 감사 묶음(harness/evidence.py)에 "past locks" 절 추가 (L1618, L1616).
- 사람 커밋 ec9225f(QUEUE 14:30): 감사 묶음에 잠금 파일 diff 본문·PROPOSALS 항목·selector git 이력 추가 (L1614).
- 사람 커밋 faeb3cd·8f67ca5·bb22ead: 바꾼 잠금 파일은 baselines.py·config.py·scheduler.py·prepare_data.py·report.py·evidence.py·lock.py·loop.sh·tests; config.py에 aircraft 항목·STAGE2·STAGE2_MAX_RUNNING·rand_dyn 기준선 추가, CUB 학습 설정·FLOPs는 그대로 (L1616).
- 커밋 ab11637: state/recipe.json에 aircraft 항목 추가만 (L1615). 53616be → HEAD에서 train.py·models.py·data.py·selector_api.py는 바뀌지 않음 (L1615, L1623).
- harness/config.py 우선순위: STAGE2_PRIORITY = −10("다른 대기 job이 없을 때만 시작"), FINAL_PRIORITY = 3; STAGE2_MAX_RUNNING = 3 (L1604, L1542, L1544).
- 기존 동작을 다시 확인함: final_refs는 이미 있는 run을 duplicate로 건너뜀(harness/submit.py 136~151행); stage2_boot.sh는 `$B2`가 있으면 기준선 단계를 다시 돌지 않음(54행); stage2_rule은 builtin 기준선을 "baseline"으로 받음 (L1555–1557).
- 분석 쪽 도구(연구자): analyze.py 바깥 autocast cast 캐시 크래시를 869c2ac로 고침 (L1517); random 마스크·bootstrap을 numpy default_rng로 바꿈 (L1526); validator가 analysis끼리 import를 막아 helper를 복사함 (L1530).
- 이전 사람 커밋: 63cc33b(harness 코드가 바뀌면 스케줄러 재실행, 루프가 빠진 스케줄러 세션을 다시 띄움; L1637); 42906db(잠금 파일 되돌림 해결, CUB 1단계; L1638); 9c99bba(evidence.py가 모든 상태의 job 이력을 붙임; L1642).
- 제안만 하고 적용 기록 없음: scheduler alive()에 os.waitpid(WNOHANG) 또는 /proc 'Z' 검사 추가(L1633); 묶음 분석 절을 앞으로 옮기거나 LIMIT 180,000 안으로 절 상한 줄이기, method_history()에 인용 H-id 항목 넣기(L1609–1610); AUDIT_PROMPT 3항(harness_digest = 지금 lock) 대신 과거 잠금 확인(L1625).


### 2.6 CUB final·Aircraft 이전·TrustMask 버전·세 게이트 등록 (11-03, R232–R285) — 출처: PROGRESS 1361–1500행

(하위 에이전트가 해당 구간을 전부 읽고 만든 표. 원문 행 번호·커밋은 각 행의 마지막 열.)

| ID | 날짜·라운드 | 데이터셋 | 주장·예측(등록 규칙) | 대표 run/analysis id | 핵심 수치(짝 차이·95% CI 그대로) | 판정 | 실패·중단 이유 / 해석 | 출처(PROGRESS 줄, 커밋) |
|---|---|---|---|---|---|---|---|---|
| H-C32 | 11-03 r232(00:26 UTC)~r234 판정 | CUB final | E1 lateroll@12 < CE; E2 lateroll − maskedkd@12; E3 lateroll − rollout@12; "결과를 보고 K·seed를 더하지 않는다" | final_grid_k12_s2_1102_232847_19e5 (75.17); final_tome_k12_s2_1102_232847_341f (79.50); final_center_k12_s2_1102_232847_3d41 (76.33); final_lateroll_k12_s3_1102_235618_322a (78.83); final_center_k12_s3_1102_235618_722f (76.17); final_grid_k12_s3_1102_235618_ee11 (76.83); final_tome_k12_s3_1102_235618_333a (80.00); final_random_k12_s3_1102_235618_869b (77.17) | lateroll@12 3-seed 78.78 < CE seed 1 81.00; E2 +0.50 [−0.60, +1.60]; E3 +0.28 [−1.68, +2.23]; tome@12 총 11.999 GFLOPs/img (teacher 4.3568) vs 다른 K=12 10.0883/10.0753 (teacher 2.446) | E1 맞음; E2·E3 차이는 불확실 | "쓸 만한 예산의 아래 경계는 K=12와 29 사이"; ToMe@12는 teacher 비용 약 1.9 GFLOPs 커서 같은 총비용 비교에 반영 필요; E1이 CE seed 1 하나에 기대 → H-C33 | 1495, 1496, 1497, 1499 |
| H-C33 | 11-03 r235 등록~r236 판정 | CUB final | C1 Full − CE 짝 평균 > 0; C2 CE 3-seed 평균 > 78.78 (둘 다 확신 중간) | cub_final_ce_k0_s1_1030_153055_1256 (81.00); final_ce_k0_s2_1103_013642_841b (80.83); final_ce_k0_s3_1103_013646_bb9a (81.83) | CE 3-seed 81.22; C1 Full − CE +0.50 [−3.04, +4.04]; H-C32 E1 단서 lateroll@12 − CE −2.44 [−3.64, −1.25] | C1 평균 양수지만 불확실; C2 맞음 | CUB final에서 KD 이득은 seed 3개로 확인되지 않음; 부수: report.py final 허용 오차 0.36 → 0.25 %p로 lateroll 최소 K 29 → 49 → "기준선보다 적은 토큰" 주장 불가 | 1491, 1492, 1493; 커밋 c7dbafc |
| H-A19 | 11-03 r237 | CUB final (CE·Full seed 1·2·3 student 6개) | H-C33 KD 이득이 val 600장 측정 한계인지, KD가 teacher 정보를 옮기는지 (R1~R5) | analysis_kd_gain_resolution_1103_022913_d9fe | R1 이미지 bootstrap +0.50 [−0.56, +1.56]; R2 불일치 4.5~6.0% (27~36장) vs 다른 seed 7.5~9.7% (비 0.63), McNemar p 0.05·0.41·0.62; R3 argmax 일치 +1.2~1.3 %p CI 0 포함; R4 KL(T‖S) Full이 0.13 낮음(약 23%) CI 0 밖; R5 점추정 | R1 참; R2 거짓; R3 거짓; R4 참; R5 참 | 등록 해석 "CUB final에서 KD 신호 전달 자체가 불확실" + "분포 수준(KL) 전달은 뚜렷"; seed 하나 Full − CE는 ±1%p 이미지 잡음; 데이터셋 변경은 사람 결정 | 1489, 1490; 커밋 b0914a1 |
| H-A20 | 11-03 r238 등록·거절, r245 재제출, r246 판정 | Aircraft final | lateroll@29 이전 검증 (lateroll − maskedkd@29, lateroll − rollout@29) | aircraft_final_lateroll_k29_s1_1103_065756_f0d9; aircraft_final_lateroll_k29_s2_1103_065801_38e1; aircraft_final_lateroll_k29_s3_1103_065805_2130 | 66.86/67.71/64.29 (평균 66.29, 12.9898 GFLOPs/img); − maskedkd@29 +1.00 [−3.97, +5.97]; − rollout@29 −0.14 [−3.53, +3.24]; 등록 밖 − CE −0.14, − Full −1.76; 거절 당시 관문 MaskedKD@98 67.43 vs Full 68.05 FAIL | "경향은 같으나 불확실"; rollout 대비 "CUB 특화" (감사 전) | 1차 제출 하네스 거절(stage2_rule이 kd_only=True 없이 gate 호출) → a5e2e91로 해결; rollout 대비 주장 범위를 CUB로 축소; Aircraft K=29에서 lateroll도 CE 못 넘음 | 1471, 1472, 1473, 1487, 1488; 커밋 2776f67 |
| H-A21 | 11-03 r238 | Aircraft final (student 6개) | KD 이득 해상도 (R1'~R5) | analysis_kd_gain_resolution_1103_023915_d9fe | R1' Full − CE +1.62 [+0.29, +3.05]; R2 불일치율 비 0.81; R3 argmax 일치 CI 0 밖은 seed 1만; R4 KL −0.13~−0.16 세 seed CI 0 밖 | R1' 참; R2 참; R3 거짓; R4 참; R5 참(점추정) | "Aircraft final은 CUB final보다 KD 이득을 가를 측정력이 있다" | 1487, 1488; 커밋 2e01a9c |
| H-A22 | 11-03 r239 등록~r240 판정 | Aircraft final | "teacher 토큰 K=12의 KD가 CE보다 나쁜가" (Q1~Q4) | aircraft_final_maskedkd_k12_s2_1103_024925_555b 외 5개 (maskedkd·random·rollout@12 × seed 2·3) | 3-seed CE 66.43, maskedkd@12 62.62, rollout@12 62.62, random@12 63.14; Q1 −3.81 [−4.35, −3.27]; Q2 −3.81 [−4.55, −3.07]; Q3 −3.29 [−6.67, +0.10]; Q4 random − maskedkd +0.52 [−2.32, +3.37] | Q1 참; Q2 참; Q3 참(CI 0 포함); Q4 불확실 | K=12 가린 teacher KD는 CE보다 나쁨(감사 전, 주장 아님); tome@12는 비용 불일치로 제외 | 1483, 1484, 1485, 1486; 커밋 cc72a20 |
| H-A23 | 11-03 r241 등록~r242 판정 | Aircraft final | "K=29에서 maskedkd·rollout 선택이 무작위 토큰보다 나은가" (Q1~Q3) | aircraft_final_random_k29_s2_1103_042255_db43 (62.71); aircraft_final_random_k29_s3_1103_042259_2272 (62.71) | random@29 평균 63.24 (13.0027 GFLOPs/img); Q1 rollout − random +3.19 [+1.59, +4.79]; Q2 maskedkd − random +2.05 [+1.15, +2.94]; Q3 random − CE −3.19 [−6.41, +0.03] | Q1 참; Q2 참; Q3 참(CI 0 포함) | rollout 선택은 무작위보다 나음(감사 전); 단서 rollout@29(13.0)는 CE(7.64)와 평균 같음(66.43) → KD 이득 안 보임; 손 계산(python -c 승인 안 됨) | 1479, 1480, 1481, 1482; 커밋 0776854 |
| H-A24 | 11-03 r243 등록~r244 판정 | Aircraft final | "K=49에서 rollout 가린 teacher KD가 CE를 넘는가" (Q1~Q3); K=29 결과 본 뒤 고른 K임을 등록에 적음 | aircraft_final_rollout_k49_s1_1103_051925_1dd0; …_s2_1103_051932_f37d; …_s3_1103_051937_47c7; aircraft_final_random_k49_s1_1103_051941_6b71; …_s2_1103_051945_0e0b; …_s3_1103_051949_322a | rollout@49 68.57/68.71/67.14 (68.14, 16.45 GFLOPs/img); random@49 66.57/65.57/64.43 (65.52); Q1 − CE +1.71 [−0.61, +4.04]; Q2 − random +2.62 [+1.19, +4.05]; Q3 − maskedkd +1.19 [−1.30, +3.68] | Q1 높은 경향, 불확실; Q2 참; Q3 평균 > 0 참(CI 보고만) | rollout은 K=12 CE 아래, K=29 CE와 같음, K=49 CE보다 높은 경향(불확실); K=12·29·49 기준선 표 완성 | 1475, 1476, 1477, 1478; 커밋 5dc9c48 |
| lateroll@29 CUB 감사 주장 | 11-03 r238 재요청, 02:43·06:59 답 | CUB final | lateroll@29 주장 (인용 run 6개, 12:32 요청과 같음) | agent/logs/audit_20261103_024203.log.final; agent/logs/audit_20261103_065927.log.final | caveat lateroll@29 − rollout@29 +0.94 (81.39 − 80.44), 요청서 "+0.50"은 오류(K=49 lateroll − maskedkd); 둘 다 1.92 아래 | 02:43 NEEDS-MORE; 06:59 NEEDS-MORE → STUCK | 02:43: locked-file diff·H-C2b 출력·all-runs 표 잘림, test_eval 미사용 증거·caveat 수정 요구, 노벨티 약함 인정; 06:59: test_eval 미사용이 독립 수집 증거에 없음(evidence.py 잠금); QUEUE 16:50이 lateroll 방향 닫아 막는 일 없음 | 1434, 1471, 1473, 1483, 1487, 1488 |
| 노벨티 표 | 11-03 r247 | 기록 없음 (문헌) | QUEUE 16:50 할 일 1: TrustMask 강화 노벨티 점검 | 기록 없음 | 기록 없음 | 본질적으로 같은 방법은 못 찾음 | MaskedKD(ECCV 2024)가 teacher 입력 마스킹·student attention 선택과 "teacher attention 선택이 더 나쁘다"를 이미 보고; 남는 후보: 캐시+warp teacher 지도 필터, 필터 안 선택 조합, 신뢰도 전환(Dynamic KD가 선행); SBAM(ECCV 2024)은 MIM 논문, KD 아님 | 1469 (PROPOSALS "TrustMask 강화" 절) |
| H-A25 | 11-03 r247 등록, r248 Q1·Q3, r249 Q2·Q4 | Aircraft final | trustfilt(v0)@29·teacher_topk@29 기준 재현 (Q1~Q4) | aircraft_final_trustfilt_k29_s1_1103_074527_357e; …_s2_1103_074535_db76; …_s3_1103_074540_2203; aircraft_final_teacher_topk_k29_s1_1103_074554_cd8b; …_s2_1103_074559_69a5; …_s3_1103_074603_470b | trustfilt 66.43/65.71/64.57 (65.57, 13.35 GFLOPs/img); − rollout −0.86 [−1.92, +0.21]; − lateroll −0.71 [−3.62, +2.19]; − maskedkd +0.29 [−1.87, +2.44]; teacher_topk 65.57/66.29/64.57 (65.48); trustfilt − teacher_topk +0.10 [−1.69, +1.88]; teacher_topk − random +2.24 [−0.72, +5.19] | Q1·Q3: "teacher 필터의 이득은 rollout 대비 보이지 않는다"; Q2 "높은 경향, 차이는 불확실"(예측 틀림) | 필터 이득 없음 | 1465, 1467, 1469; 커밋 65bbc2f |
| H-A26 | 11-03 r247 | Aircraft | trust gap 진단: 신뢰도 전환·늦은 gap·필터 폭 적응 근거 | analysis_aircraft_trust_gap_1103_074928_b0d8 | overlap 0.55 평평(학습 25%→100%); lateroll 마스크가 trustfilt보다 충실 fid 차 −0.23~−0.26 (CI 0 아래); 겹침 낮을수록 필터 손해 Spearman +0.22; gap 토큰 충실도 +0.19, target 거리 +0.15 | 전환점 없음; 예측과 반대; gap 방향 닫음 | epoch 0 student는 API에 없어 못 봄; 후보 셋 중 앞의 둘 근거 없음, 필터 폭 적응은 "넓힐수록 lateroll에 가까워져 충실"만 지지 → 강화 run 보류 | 1469, 1470; 커밋 715a431 |
| H-A27 | 11-03 r248 | Aircraft | teacher 지도를 필터 대신 이미지별 신뢰 가중치로? (P1~P3); 규칙 "P1·P3 참이면 cov 가중 v1, P2 거짓이면 ent_weight를 같은 seed로 함께" | analysis_aircraft_trust_weight_1103_083603_2c5c | cov ρ −0.18 [−0.25, −0.10]; 엔트로피 ρ +0.68; cov 가중 이동 −0.04; 1/엔트로피 가중 −0.29 (7배) | P1 참; P2 거짓; P3 참 | 해석 신호가 학습 상태 신호보다 약하다는 H-C22와 같은 모양 | 1467, 1468; 커밋 f68a97d |
| H-A28 | 11-03 r248 제출, r249 R1~R3, r250 R4 | Aircraft final | TrustMask v1@29 vs maskedkd(R1 주 판정)·lateroll·trustfilt·ent_weight | aircraft_final_trustmask_v1_k29_s1_1103_083809_92a4; …_s2_1103_083818_f341; …_s3_1103_083822_5bcd; aircraft_final_ent_weight_k29_s1_1103_083827_9ace; …_s2_1103_083831_e884; …_s3_1103_083836_6aea | v1 66.71/67.86/66.57 (67.05, 13.35 GFLOPs/img); R1 +1.76 [−2.50, +6.03]; R2 − lateroll +0.76 [−2.54, +4.06]; R3 − trustfilt +1.48 [−1.09, +4.04]; − rollout +0.62 [−1.17, +2.41]; R4 ent_weight 66.86/67.71/64.86 (66.48), v1 − ent_weight +0.57 [−1.91, +3.06] | 높은 경향, 불확실 → v1 "잠정 기준(확정 아님)"; QUEUE 18:40 기준 CUB 결과 없어 "아직 채택 아님" | R2는 seed 3이 대부분; ent_weight는 토큰 규칙도 달라 혼입; 엔트로피가 더 강했지만 사전 등록대로 cov 사용 | 1463, 1465, 1466, 1467, 1468; 커밋 640cbec |
| H-A29 | 11-03 r249 등록, r262 T1·T2·T4, r266 T3 | Aircraft final | v1@12 (QUEUE 17:15 "MaskedKD가 무너지는 낮은 K"); T1 − maskedkd@12, T2 − CE, T3 − trustfilt@12, T4 − rollout·random@12 | aircraft_final_trustmask_v1_k12_s3_1103_093025_7076 (63.00); aircraft_final_trustfilt_k12_s2_1103_093020_1091 (64.57) | v1@12 65.00/64.43/63.00 (64.14, 10.43 GFLOPs/img); T1 +1.52 [−0.97, +4.02]; T2 −2.29 [−5.32, +0.75]; T4 − rollout@12 +1.52 [−0.84, +3.89], − random@12 +1.00 [+0.65, +1.35]; trustfilt@12 64.86/64.57/62.29 (63.90); T3 +0.24 [−0.85, +1.32] | T1 높은 경향, 불확실; T2 평균 < 0 참; T3 평균 > 0 맞지만 불확실 | T1이 K=29(+1.76)보다 작아 "K가 작을수록 이득이 크다" 예측과 안 맞음; K=12에서 v1도 CE 아래 → FLOPs 효율 주장 불가; K=49 추가 안 함 | 1432, 1439, 1440, 1459, 1461, 1465, 1466; 커밋 40acac9 |
| H-A30 | 11-03 r250 제출~r255 판정 | CUB final | v1@29 CUB (같은 sha); 등록 해석 "두 데이터셋 모두 높은 경향, 차이는 불확실"이면 채택 아님 | final_trustmask_v1_k29_s1_1103_095834_2518 (81.50); final_trustmask_v1_k29_s2_1103_095842_a161 (81.00); final_trustfilt_k29_s1_1103_095835_0073 (80.67); final_trustfilt_k29_s2_1103_095842_42fd (80.83) | v1 81.50/81.00/81.33 (81.28, 13.34 GFLOPs/img); − maskedkd@29 +1.06 [−1.03, +3.14]; − trustfilt@29 +0.39 [−0.57, +1.35]; − lateroll@29 −0.11 [−1.98, +1.76]; 가중치 기여 Aircraft +0.76, CUB −0.11 | v1 채택 아님, 잠정 기준 유지 | CUB에서 maskedkd 대비 이득은 토큰 규칙(lateroll)에서 오고 cov 가중치에서 오지 않음 | 1453, 1455, 1457, 1459, 1463 |
| H-A31 | 11-03 r250 등록·제출; CUB 기록 r256~r263; Aircraft r267 | CUB final, Aircraft final | v2 채택 규칙: 두 데이터셋 모두 v2 − maskedkd > 0, 하나 이상 CI 하한 > 0, v2 − v2r > 0 두 데이터셋 모두 | final_trustmask_v2_k29_s1_1103_095927_e7db (81.00); …_s2_1103_095932_58e7 (80.33); …_s3_1103_095936_ddb7 (82.17); final_trustmask_v2r_k29_s1_1103_095941_713b (82.50); …_s2_1103_095946_94d8 (79.33); …_s3_1103_095950_3bf0 (82.00); aircraft_final_trustmask_v2_k29_s1_1103_095851_4cd0 (66.00); …_s2_1103_095900_c4a8 (67.71) | CUB v2 평균 81.17 (13.3445 GFLOPs/img); − maskedkd@29 +0.94 [−1.99, +3.88]; − v1@29 −0.11 [−2.15, +1.93]; − rollout@29 +0.72 [−1.63, +3.08]; v2 − v2r −0.11 [−3.27, +3.05]; v2r − maskedkd +1.06 [−1.03, +3.14]; Aircraft n=2 − maskedkd +1.29 [−24.13, +26.70], − v1 −0.43 [−4.06, +3.20] | 판정하지 않음 (Aircraft "미실행") | V2 예측 CUB 평균 ≤ 0; QUEUE 23:30로 사람이 Aircraft s3·v2r·rand_alloc을 지움 | 1430, 1432, 1435, 1437, 1445, 1446, 1449, 1451, 1463, 1464 |
| H-A32 | 11-03 r251 등록·제출, r261 판정 | Aircraft (v1@29 student) | 신호 2(가린 teacher 오답 이력): epoch 25·50 이력이 final 오답 예측; 평균 K 29 고정, 상위 ⅓ 39·하위 ⅓ 19 배분이 uniform·무작위보다 나은지 | analysis_aircraft_signal2_fixable_1103_101502_53d0 | P1 Spearman 0.93 [0.91, 0.95]; P2 sig2 − uniform −0.042 [−0.063, −0.021]; P3 sig2 − random −0.013 [−0.027, +0.002]; 오목성 하위 ⅓ 손실 0.276 > 상위 ⅓ 이득 0.150 | P1 참; P2 거짓; P3 거짓; P4·P2b 거짓 | 오답은 지속되지만 토큰을 더 줘도 고쳐지지 않음 → 신호 2 배분 v3 후보에서 뺌; 대리 지표일 뿐 H-A31 대신 못 함; CUB 버전 안 냄 | 1441, 1442, 1454, 1461, 1462; 커밋 9c1eb81 |
| H-A33 | 11-03 r256 등록, Caltech 게이트 r257~r261 | Caltech-256 (held-out), CUB·Aircraft (후보 선정) | 동결 11/4 02:00 UTC(늦어도 03:00); 후보 = 두 데이터셋 K=29 seed 1·2·3 있는 TrustMask 버전, 채택 통과 시 최신, 없으면 min(Aircraft, CUB)(v − maskedkd@29) 최대; Caltech 후보·maskedkd·rollout@29 seed 1·2·3 + CE·Full seed 2·3 `--priority 5`; 평균 > 0 같은 방향, CI 하한 > 0 확인; 게이트 Full − CE ≤ +1.0이면 참고용 | caltech256_final_ce_k0_s1_1103_123120_2db8 (83.31); caltech256_final_full_k196_s1_1103_123120_d6de (84.35); caltech256_final_maskedkd_k98_s1_1103_123120_9e43 (83.81) | CE 7.6423, Full 42.77, MaskedKD@98 25.04 GFLOPs/img; Full − CE +1.04 (seed 1); MaskedKD@98 ≥ Full − 0.5 (83.85)에 0.04 모자람; 당시 v1 min +1.06이 v0보다 앞섬 | 판정 없음 (동결·Caltech 제출 보류) | QUEUE 23:30 일시 정지로 보류; 게이트 부족은 기록만, 규칙 불변 | 1435, 1441, 1442, 1443, 1444, 1447, 1449, 1451, 1452; 커밋 fadd7be (사람 43870f9, d8a30c1) |
| H-A34 | 11-03 r263 등록·제출, r264 철회 | CUB·Aircraft | QUEUE 23:15 A: `trustmask_v1m`@29 (MaskedKD 토큰 + v1 cov 가중치, parent maskedkd) seed 1·2·3 | id는 PROPOSALS (기록 없음 이 범위) | 기록 없음 | 철회, 판정 안 함 | QUEUE 23:30 "23:15 A·B·C는 등록했더라도 제출하지 않음" → 시작 전 pending에서 삭제 | 1435, 1436, 1437; 커밋 b374883 |
| H-A35 | 11-03 r263 등록·제출, r264 철회 | CUB·Aircraft | QUEUE 23:15 B: v1@20·maskedkd@20 seed 1·2·3; "같다" 기준 v1@20 − maskedkd@29 평균 ≥ −0.5, 확인은 CI 하한 ≥ −0.5 | id는 PROPOSALS (기록 없음 이 범위) | final_refs 자동 부착 27개(CUB 18 + Aircraft 9, 약 30 GPU-시간) 삭제 | 철회, 판정 안 함 | QUEUE 23:30 정지; 자동 ref는 동결·Caltech를 밀어 삭제(ref 없이 make_job 부르는 python -c 승인 거부) | 1435, 1436, 1437, 1438; 커밋 b374883 |
| H-A36 | 11-03 r263 등록·제출, r264 철회 | CUB·Aircraft | QUEUE 23:15 C: `trustmask_v1s`@29 (v1 가중치를 배치 안에서 randperm) | id는 PROPOSALS (기록 없음 이 범위) | 기록 없음 | 철회, 판정 안 함 | QUEUE 23:30 정지 | 1435, 1436, 1437; 커밋 b374883 |
| H-A37 | 11-03 r277 등록·제출, r281 판정(18:50 UTC), r282~r284 감사 | Waterbirds final (val WGA) | 게이트 1: P1 v1 > teacher_topk (거짓이면 "뻔한 수정도 된다, 노벨티 없음"); P2 v1 − maskedkd; 등록 문구 "test WGA"였으나 판정은 val WGA | waterbirds_final_trustmask_v1_k29_s1_1103_170855_2e3c; …_s2_1103_170951_279c; …_s3_1103_170956_fdca; waterbirds_final_teacher_topk_k29_s1_1103_170914_f015 외 2; waterbirds_final_maskedkd_k29_s2_1103_170931_92bd 외 1; waterbirds_final_rollout_k29_s2_1103_170940_2b72 외 1 | v1 WGA 61.65/60.90/64.66 (13.35 GFLOPs/img); P1 −2.01 [−6.32, +2.31]; P2 +23.81 [+22.73, +24.88] → 정정 [+22.73, +24.89]; v1 − rollout +0.25 [−3.65, +4.14]; acc − maskedkd +2.86 [+2.27, +3.46], − teacher_topk +0.89 [−0.29, +2.07], − rollout +1.03 [−0.47, +2.53]; K=12 기록 v1 44.86, − teacher_topk −12.78 [−27.60, +2.03], − maskedkd +22.55 [+14.00, +31.10], − rollout −6.02 [−18.95, +6.92] | P1 불성립 → "노벨티 없음"; P2 성립; 감사 P2 FAIL, P1 NEEDS-MORE ×3 (STUCK) | "처방은 rollout이지 신뢰 가중치가 아니다"; P2 FAIL 이유 CI 반올림 오류 + "WGA 단독은 이 연구 질문(FLOPs 효율)의 주장이 아니다"; P1 문구 "'v1 우위 없음'만 지지됨"으로 정정 | 1363, 1368, 1374, 1378~1382, 1385~1389, 1392, 1396, 1401, 1402, 1406, 1407; 커밋 12c8069 |
| H-A38 | 11-03 r277 등록·제출, r283 판정(19:15 UTC) | Waterbirds final (val WGA) | 게이트 3: online maskedkd − frozen CI 상한 < 0이면 "고리" 성립 | waterbirds_final_maskedkd_frozen_k29_s1_1103_171021_f885 (58.65); …_s2_1103_171026_2b13 (61.65); …_s3_1103_171031_b65e (63.91) | online − frozen −22.81 [−26.69, −18.93]; frozen − rollout −0.75 [−9.30, +7.80]; acc online − frozen −1.39 [−2.85, +0.07]; frozen 15.36 vs 12.99 GFLOPs/img (selector 2.36) | "고리" 성립 | 같은 비용 비교 아님(메커니즘 시험); 주 지표 WGA 단독이라 감사 요청에 넣지 않음 | 1372, 1373, 1375, 1383, 1406, 1407; 커밋 12c8069 |
| H-A39 | 11-03 r277 등록, 이후 STUCK | cub_lt | 게이트 2 (18 job, priority 4 예정) | 기록 없음 (미제출) | 기록 없음 | 판정 없음 (미제출, STUCK) | `harness.prepare_data --datasets cub_lt`가 무인 모드 권한에서 거부, data/cub_lt 없음 → 사람 조치 요청 | 1362, 1367, 1404, 1406, 1409; 커밋 12c8069 |
| TrustMask v0 (trustfilt) | 11-03 r247~r285 | Aircraft, CUB, Waterbirds | 필터 폭 1.5K (H-C14 출처), parent lateroll | aircraft_final_trustfilt_k29_s1_1103_074527_357e 외; final_trustfilt_k29_s1_1103_095835_0073; waterbirds_final_trustfilt_k29_s1_1103_171121_24be | Aircraft@29 65.57; Aircraft@12 63.90; CUB 80.67/80.83 (s1·s2); Waterbirds@29 s1 WGA 72.18 / acc 91.49 (rollout 63.16·v1 61.65·teacher_topk 64.66보다 높음, 방향만) | Aircraft 필터 이득 안 보임(H-A25); Waterbirds는 기록용 | 필터 폭이 Aircraft·CUB로 정당화 안 돼 이후 버전에서 필터 안 씀; Waterbirds v0 결과가 게이트 1 해석("teacher가 고르면 더 나쁘다")과 어긋나 사람 판단 요청 | 1361, 1364, 1408, 1432, 1451, 1454, 1465, 1467 |
| TrustMask v1 | 11-03 r248~r281 | Aircraft, CUB, Waterbirds | lateroll 토큰 + kd_weight = cov/배치 평균 (selectors/trustmask_v1.py) | H-A28·H-A29·H-A30·H-A37 run 참조 | Aircraft@29 67.05; Aircraft@12 64.14; CUB@29 81.28; Waterbirds@29 WGA 평균 기록 없음 (61.65/60.90/64.66) | 잠정 기준 → 채택 아님 → Waterbirds P1 불성립 | 이득은 토큰 규칙(lateroll)에서 옴, cov 가중 기여 불확실·방향 불일치 | 1387, 1453, 1463, 1465, 1467 |
| TrustMask v2 | 11-03 r250~r267 | CUB, Aircraft | v1 + 이미지별 토큰 수: 캐시 teacher 지도 엔트로피 배치 순위 셋 → 2/3·1·4/3 K (약 19.7/29/38.3), `allocate` kmin 1 | selectors/trustmask_v2.py; H-A31 run 참조 | CUB 81.17; Aircraft s1 66.00, s2 67.71 | 판정 안 함 | Aircraft 미실행; CUB v2 − v2r −0.11 | 1430, 1449, 1454, 1463, 1464 |
| TrustMask v2r | 11-03 r250~r259 | CUB (Aircraft 삭제) | v2와 같은 코드, 무작위 셋 (주 대조) | final_trustmask_v2r_k29_s1_1103_095941_713b; …_s2_1103_095946_94d8; …_s3_1103_095950_3bf0 | 82.50/79.33/82.00 (13.3445 GFLOPs/img); v2r − maskedkd@29 +1.06 [−1.03, +3.14] | 대조군 (판정 대상 아님) | rand_alloc은 이미지 안 규칙이 달라 v2r를 직접 만듦 | 1445, 1449, 1464 |
| TrustMask v3 | 11-03 r249~r262 (후보) | 기록 없음 | 후보: 엔트로피 신호 추가 / 신호 2(teacher_ok 이력) 연속 배분 | 기록 없음 | 기록 없음 | 등록 안 됨 | H-A31·H-A32 결과 뒤에만 등록 규칙; H-A32로 신호 2 배분 근거 없음; 이후 노트 수치 대신 비율·순위만 | 1440, 1442, 1446, 1454, 1462, 1463, 1465 |
| trustmask_v1m | 11-03 r263 | CUB·Aircraft | H-A34와 같음 (MaskedKD 토큰 + v1 cov 가중치); H-A33 후보 집합에 한 줄 추가 | 기록 없음 | 기록 없음 | 철회 | QUEUE 23:30 | 1437 |
| trustmask_v1s | 11-03 r263 | CUB·Aircraft | H-A36과 같음 (v1 가중치 배치 내 randperm) | 기록 없음 | 기록 없음 | 철회 | QUEUE 23:30 | 1437 |
| ent_weight | 11-03 r248~r250 | Aircraft final | 비해석 갈래(엔트로피 가중, MaskedKD CLS 토큰) | aircraft_final_ent_weight_k29_s1_1103_083827_9ace 외 2 | 66.86/67.71/64.86 (66.48); v1 − ent_weight +0.57 [−1.91, +3.06] | 기록만 (불확실) | 토큰 규칙이 달라 혼입 | 1463, 1467, 1468 |
| rand_alloc | 11-03 r250~r263 | CUB (Aircraft 삭제) | 하네스 대조: 이미지 안 MaskedKD CLS, 개수 0~2K 연속 무작위 | 기록 없음 (id는 PROPOSALS) | CUB 80.33/81.33/80.00 (80.56); − maskedkd@29 +0.33 [−3.74, +4.41]; − v2r −0.72 [−6.58, +5.14] | 기록만, 둘 다 불확실 | 이미지 안 규칙 차이가 섞여 주 대조 아님; Aircraft는 사람이 지움 | 1430, 1437, 1464 |
| maskedkd_frozen | 11-03 r277~r283 | Waterbirds final | H-A38 메커니즘 시험 (step-0 스냅샷 selector) | waterbirds_final_maskedkd_frozen_k29_s1_1103_171021_f885 외 2 | 58.65/61.65/63.91; 15.36 GFLOPs/img (selector 2.36) | H-A38 "고리" 성립 근거 | 같은 비용 비교 아님 | 1372, 1373, 1383 |
| teacher_topk | 11-03 r247~r285 | Aircraft final, Waterbirds final | 기준선 (teacher가 토큰 선택) | aircraft_final_teacher_topk_k29_s1_1103_074554_cd8b 외; waterbirds_final_teacher_topk_k29_s1_1103_170914_f015 외; waterbirds_final_teacher_topk_k12_s1_1103_171046_0a7d 외 | Aircraft@29 65.48; teacher_topk − random +2.24 [−0.72, +5.19]; Waterbirds@29 WGA 64.41; Waterbirds@12 WGA 57.64 (10.44 GFLOPs/img); Waterbirds teacher_topk − maskedkd +25.8, − rollout +2.25 (기록) | 기준선 | v1이 이기지 못함 (H-A37 P1) | 1363, 1369, 1376, 1392, 1396, 1401, 1465 |

언급만: H-C22 (1467, H-A27과 같은 모양); H-C14 (1454, trustfilt 필터 폭 출처); H-C2b (1483, analysis_cub_rollout_depth_1031_100143_a4b6 출력이 감사 묶음에서 잘림); H-A4·H-A5 (1494, "더하지 않는다"로 Aircraft K=12 seed 2·3·rollout@49 보류); Codex IDEA 1·2 (1494, QUEUE 08:50 금지로 미제출); analysis_cub_lateroll_decomp_1101_070348_b793 (1483, 감사 묶음 잘림)

이 범위의 하네스·도구 변경/추가
- report.py final 허용 오차 0.36 → 0.25 %p (Primary metric lateroll 최소 K 29 → 49) (1491)
- 사람 커밋 3e6a774 감사 묶음 순서 수정, dd2ba98, 4aa3817 STAGE2_PREAUDIT (1487)
- 사람 커밋 a5e2e91: `submit.stage2_rule`이 `kd_only` 관문 사용, 감사 묶음 한도 400k로 상향 (1473)
- 문제로 남은 잠금 파일: `harness/submit.py` stage2_rule이 kd_only=True 없이 gate 호출 (a5e2e91 전, 1487); `harness/evidence.py`에 test_eval 미사용 확인 없음 (1434); AUDIT_PROMPT의 WGA 진단 문장이 새 주 지표와 충돌 (1382)
- 사람 커밋 2756ce1, ebb41bd: `Feedback.teacher_ok` 추가 (1463)
- 사람 커밋 d8a30c1: Caltech-256 teacher(val 92.6)·student lr 설정; stage2_boot이 Caltech-256 데이터 다운로드·teacher 미세조정 (1449, 1451)
- 새 selector: selectors/trustmask_v1.py (1467), selectors/trustmask_v2.py + v2r (1463, 1464), trustmask_v1m·trustmask_v1s (1437, 철회)
- 새 진단 분석 job: analysis_kd_gain_resolution (CUB·Aircraft, 1489, 1487), analysis_aircraft_trust_gap (1469), analysis_aircraft_trust_weight (1467), analysis_aircraft_signal2_fixable (1461)
- RESULTS에 "TrustMask 버전" 표 신설 (1467)
- final_refs 자동 부착(기존 동작)을 연구자가 pending 삭제로 우회 (1408, 1438)
- 승인 거부·실패: `python -c` 계산 (1479), make_job 직접 호출 (1438), CPU 단위 확인 스크립트 (1464), `harness.prepare_data --datasets cub_lt` (1409)


### 2.7 세 게이트 판정·v0 확인·기제 분석 (11-03~11-04, R286–R391) — 출처: PROGRESS 641–1360행

(하위 에이전트가 해당 구간을 전부 읽고 만든 표. 원문 행 번호·커밋은 각 행의 마지막 열.)

#### PROGRESS.md 641–1360줄 가설·방법 표 (라운드 286, 11-03 20:25 UTC → 라운드 391, 11-04 17:50 UTC)

| ID | 날짜·라운드 | 데이터셋 | 주장·예측(등록 규칙) | 대표 run/analysis id | 핵심 수치(짝 차이·95% CI 그대로) | 판정 | 실패·중단 이유 / 해석 | 출처(PROGRESS 줄, 커밋) |
|---|---|---|---|---|---|---|---|---|
| 게이트 1 = H-A37 | 판정 재기술 11-04 00:15 UTC R305 (v0 기록 R286·R287) | Waterbirds final K=29 (val WGA) | P1: v1 − teacher_topk > 0; P2: v1 − maskedkd > 0 | waterbirds_final_trustfilt_k29_s2_1103_171126_b33d; waterbirds_final_trustfilt_k12_s3_1103_171144_fdb5 (v0 기록) | P1 −2.01 [−6.32, +2.31]; P2 +23.81 [+22.73, +24.89]; v1 − rollout +0.25 [−3.65, +4.14]; WGA 평균 v0 72.68, Full 67.42, teacher_topk 64.41, v1 62.40, rollout 62.16, frozen 61.40, maskedkd 38.59; 사후 v0 − teacher_topk +8.27 [+6.41, +10.13], − rollout +10.52 [+5.58, +15.47], − Full +5.26 [+3.40, +7.12] (비용 0.31배); v0@12 평균 63.41, v0 − maskedkd +41.10 [+35.40, +46.81] | P1 불성립; P2 성립; v0는 사후 관찰(주장 아님) | "처방은 rollout이지 신뢰 가중치가 아니다"; v0 후보는 H-A59에서 재현 안 됨; P1 감사 NEEDS-MORE → STUCK | L1279, L1353, L1357-1358 |
| 게이트 3 = H-A38 | 판정 재기술 11-04 00:15 UTC R305 | Waterbirds K=29 | online maskedkd − frozen(step-0 student) < 0 → "고리" | 기록 없음 | online − frozen −22.81 [−26.69, −18.93]; frozen − rollout −0.75 [−9.30, +7.80]; frozen 1.18배 비용 | "고리" 성립 | 기제 시험(같은 비용 아님); cub_lt 재현(H-A66)은 불성립 | L1280 |
| 게이트 2 = H-A39 | 제출 11-03 23:50 UTC R304; 판정 11-04 02:15 UTC R321 | cub_lt final K=29 (tail = val_wga_last) | P1: v1 − maskedkd CI 하한 > 0; P2: v1 − teacher_topk 평균 > 0; P3(보탬): v0 − maskedkd CI 하한 > 0; tome 기록만 | cub_lt_final_trustmask_v1_k29_s1_1103_234609_10df; cub_lt_final_maskedkd_k29_s1_1103_234609_76d1; cub_lt_final_trustfilt_k29_s1_1103_234609_dbe3 (24 job) | P1 +6.33 [+1.72, +10.94]; P2 +4.22 [−0.63, +9.08]; P3 +3.33 [−3.44, +10.11]; tome − maskedkd −14.67 [−16.86, −12.48]; Full − CE +8.11 [+4.66, +11.57]; 평균 tail v1 50.33 > rollout 48.78 > v0 47.33 > full 46.33 ≈ teacher_topk 46.11 > maskedkd 44.00 > ce 38.22 > tome 29.33 | P1 성립; P2 성립(평균 > 0, CI 0 포함); P3 불성립 | compare CLI가 전체 정확도만 내서 tail 손 계산; 감사 요청 안 함(첫 줄 STUCK) | L1192-1198, L1299; 커밋 f7a2ba3 |
| H-A40 | 11-03 20:25 UTC R286 | Waterbirds | maskedkd@29·v1@29 e25·e50·final 가린 teacher 정확도·coverage·KL; P3: 소수 그룹 DiD | analysis_wb_feedback_snapshots_1103_202250_390b | final maskedkd − v1 그룹 1 −0.069 [−0.094, −0.044], 그룹 2 −0.281 [−0.353, −0.211]; 그룹 최소 0.213 vs 0.494; coverage 차이 ≤ 0.006; DiD −0.005 [−0.026, +0.017]; e25 −0.261 | P1 참; P2 거짓; P3 거짓 | "고리"가 있다면 epoch 0~25 안에서 닫힘; FG/BG 라벨 없음 | L1359; 커밋 24e1b3c |
| H-A41 | 11-03 21:10 UTC R288 | Waterbirds | 가린 teacher 그룹 최소 정확도가 student WGA 순위를 설명 | analysis_wb_method_targets_1103_210529_5746 | 순위 상관 0.30 (teacher_topk 0.436인데 WGA 2위); v0 − teacher_topk 그룹 1 +0.123 [+0.083, +0.164], 그룹 2 +0.140 [+0.065, +0.218] | P1 거짓; P2 거짓 | v0 목표가 더 맞고 salign도 높아 둘을 나눌 수 없음 | L1349-1350; 커밋 eea5744 |
| H-A42 | 11-03 21:20 UTC R289 | Waterbirds | 게이트 3 기제: online·frozen student 자기 attention 상위 29로 가린 teacher | analysis_wb_frozen_attention_1103_211510_4fc9 | final online − frozen 그룹 1 −0.001 [−0.021, +0.020], 그룹 2 −0.198 [−0.261, −0.143]; e25 그룹 2 −0.193 | P1 거짓; P2 거짓 | 나쁜 teacher 입력화는 그룹 2에서만, e25 전에 생김 | L1346; 커밋 feed515 |
| H-A43 | 11-03 21:30 UTC R290 | Waterbirds (21 run) | 자기 마지막 블록 CLS 상위 29 가린 teacher 최악 그룹 정확도 ↔ run WGA | analysis_wb_own_attention_rank_1103_212511_cb38 | ρ 0.514 [0.069, 0.838]; maskedkd 최저 0.213; maskedkd 빼면 ρ 0.228 [−0.305, 0.666] | P1 참(점 추정); P2 참 | 상관은 주로 maskedkd 한 방법이 만듦 | L1343; 커밋 5d362f6 |
| H-A44 | 11-03 21:40 UTC R291 | Waterbirds | 소수 그룹 KD 끌림 pull ↔ WGA (예측 ρ ≥ 0.5) | analysis_wb_kd_pull_1103_213452_8fe8 | ρ −0.468 [−0.618, 0.000]; pull 최대 v1 +0.106, trustfilt −0.043 | P1 거짓; P2 거짓 | WGA 상위 두 방법은 pull < 0; 정규화 가설은 ps 교란으로 나눌 수 없음 | L1340; 커밋 2f2b09e |
| H-A45 | 11-03 21:50 UTC R292 | Waterbirds (21 student) | pre-logit 특징 place 탐침(H-W7 ridge) ↔ WGA | analysis_wb_student_place_probe_1103_214434_3809 | ρ −0.181 [−0.518, +0.260]; 최대 teacher_topk 0.949, maskedkd 0.944; 모두 0.92–0.95 (teacher 0.953) | P1 거짓; P2 거짓 | 천장 근처 → 붕괴는 특징의 배경 정보 양이 아님(분류기 쪽); H-A41~45 네 경로 모두 WGA 순서 설명 못 함 | L1337-1338; 커밋 15ccb99 |
| H-A46 | 11-03 21:58 UTC R293 | Waterbirds (21 student) | 마지막 선형 층만 그룹 균형 ridge 재적합(DFR)하면 방법 차이 사라짐 | analysis_wb_head_refit_1103_215422_2d0d | 평균 WGA sd 10.86 → 0.99 (클래스 균형만 0.88); maskedkd +47.62 (38.59 → 86.22); refit 86.2–88.9, teacher 특징 89.47 | P1 참; P2 참 | WGA 차이는 특징이 아니라 원래 머리; caveat: val이 train보다 덜 치우침, refit WGA는 val 반쪽 held-out | L1334-1335; 커밋 e10da1d |
| H-A47 | 11-03 22:08 UTC R294 | Waterbirds (21 student) | 머리 방향 두고 logit 문턱만 클래스 균형으로 이동 | analysis_wb_head_threshold_1103_220306_9e71 | sd 10.86 → 1.64; maskedkd +32.51 (38.59 → 71.10); 문턱 모두 waterbird 쪽(t < 0), maskedkd −0.62 sd; 문턱만 WGA 71–76 vs 재학습 86–89 | P1 참; P2 참 | 방법 차이는 대부분 머리 logit 치우침 하나, 남은 공통 몫은 결정 방향 | L1331-1332; 커밋 3fca53a |
| H-A48 | 11-03 22:15 UTC R295 | Waterbirds | 가린 teacher 평균 p(waterbird) qT ↔ student 치우침 | analysis_wb_target_prior_1103_221139_759f | ρ(qT_25, student p(waterbird)) +0.882 [+0.650, +0.979]; qT_25 maskedkd 0.198 (안 가린 0.202), teacher_topk 0.327, trustfilt 0.309 | P1 참; P2 참 | ρ는 사실상 다섯 방법 묶음 순위; teacher 지도 토큰 방법은 소수 클래스 쪽으로 기움 | L1328-1329; 커밋 33678ed |
| H-A49 | 11-03 22:25 UTC R296 | Waterbirds | v1 coverage KD 가중치가 waterbird 이미지를 더 가중 | analysis_wb_v1_weight_prior_1103_222054_e137 | 가중치 비 0.991–0.993 (CI 1 포함); qTw_25 0.205 (가중 전 0.208, rollout 0.231) | P1 거짓; P2 거짓 | v1 가중치는 클래스 중립 → H-A48의 v1 vs maskedkd WGA 62 vs 39 설명 못 함 | L1325-1326; 커밋 fbb503b |
| H-A50 | 11-03 22:35 UTC R297 | Waterbirds | v1 가중치가 틀린 목표 이미지를 덜 믿음 | analysis_wb_v1_weight_trust_1103_223000_7c97 | Spearman(w, p_T^mask(y)) +0.07~+0.12; 소수 그룹 가중 − 가중 전 −0.0036; 가중치 0.94배; 목표 정확도 v1 0.833 vs maskedkd 0.721 | P1 참(작음); P2 거짓 | v1 > maskedkd는 가중치(±0.4%p)가 아니라 토큰 규칙(블록 6..11 rollout) | L1322-1323; 커밋 11b05de |
| H-A51 | 11-03 22:45 UTC R298 | Waterbirds | online·frozen 남긴 집합과 teacher rollout 상위 29 겹침 | analysis_wb_kept_set_shape_1103_223942_aae1 | Jaccard −0.013 [−0.022, −0.004]; Jaccard vs coverage −0.023 [−0.094, +0.057]; disp +0.37 patch, ρ(disp, pt) −0.20 | P1 참(작음); P2 거짓 | 그룹 2 pt −0.16은 겹침 차이(질량 −0.5%p, 집합 −1.3%p)로 설명 안 됨 | L1319-1320; 커밋 8f201f9 |
| H-A52 | 11-03 22:55 UTC R299 | Waterbirds | 집합 분해 O, F, I, D_O, D_F의 가린 teacher p(y) | analysis_wb_token_swap_1103_224939_ca8c | pt(D_O) − pt(D_F) −0.185 [−0.223, −0.152]; pt(O) − pt(I) −0.144 [−0.176, −0.110]; pt(F) − pt(I) +0.012 [−0.016, +0.042] | P1 참; P2 참 | 그룹 2 하락(−0.156)은 online만 고른 토큰의 해로운 추가; 네 그룹 모두 landbird 쪽 증거 | L1316-1317; 커밋 222bfdf |
| H-A53 | 11-03 23:05 UTC R300 | Waterbirds | D_O가 online student 자기 예측 쪽으로 끔(자기 확인) | analysis_wb_self_confirm_1103_225942_0b94 | conf_O +0.069 [+0.058, +0.080], 대조 conf_F −0.053; 그룹 3 conf_O −0.065 [−0.095, −0.034]; 틀림 − 맞음 +0.048 [−0.021, +0.119] | P1 참(규칙상); P2 거짓 | 그룹별로는 자기 확인 아님, 다수 클래스 쏠림(합산 +는 landbird 78% 때문) | L1313-1314; 커밋 ac79cbf |
| H-A54 | 11-03 23:15 UTC R301 | Waterbirds | D_O landbird 쏠림이 학습을 따라 자람 | analysis_wb_pull_growth_1103_230949_88eb | final − e25 그룹 2 −0.059 [−0.094, −0.025] (자란 그룹 1개, 그룹 1 +0.026); e25 그룹 2 land +0.244 [+0.210, +0.278] | P1 거짓; P2 참 | 쏠림은 e25에 이미 있고 안 자람; step-0 스냅샷 API에 없음 | L1310-1311; 커밋 6c3d49d |
| H-A55 | 11-03 23:30 UTC R302 | Waterbirds | 같은 student 안 마지막 블록 규칙 vs rollout 규칙 차집합 토큰이 landbird로 끔 | analysis_wb_rule_vs_student_1103_231927_bae0 | maskedkd student +0.236 [+0.192, +0.278]; v1 student +0.150 [+0.106, +0.195]; 차 +0.086 [+0.051, +0.122], final +0.175 | P1 참; P2 참 | 쏠림은 마지막 블록 규칙 성질, maskedkd 학습이 키움; 배경 쪽 해석은 가설(FG/BG 라벨 없음) | L1307-1308; 커밋 c66cdc1 |
| H-A56 | 11-03 23:35 UTC R303 | Waterbirds | 쏠림이 마지막 블록만의 성질인가(블록 6..11) | analysis_wb_block_depth_pull_1103_232920_8f0a | land_11 − mean(land_6..10) +0.127 [+0.095, +0.158]; 블록별 +0.177, +0.194, +0.046, −0.090, +0.220, +0.236 | P1 참; P2 참(점 추정) | 단일 블록 대부분(블록 9 제외)이 rollout보다 landbird 쪽; 마지막 블록 최대지만 혼자 성질 아님 | L1304-1305; 커밋 f952a8e |
| H-A57 | 등록 R305 (00:15 UTC) → R306 삭제 → 재제출 R322 (02:52) → K=29 기록 R324, K=12 기록 R325 | Waterbirds final | 기록 항목: v0 − lateroll WGA K=29 CI와 해석 규칙(QUEUE 09:10 빠진 대조군) | waterbirds_final_lateroll_k29_s1_1104_025003_b396; waterbirds_final_lateroll_k12_s1_1104_025017_463f | K=29 v0 − lateroll +8.77 [+4.07, +13.47], acc +0.22 [−0.41, +0.86], lateroll − rollout +1.75 [−0.40, +3.90], lateroll − maskedkd +25.31 [+19.92, +30.71]; K=12 v0 − lateroll +17.04 [+14.19, +19.89], acc +1.70 [+1.03, +2.36], lateroll − rollout −4.51 [−17.60, +8.58], lateroll − maskedkd +24.06 [+15.92, +32.21] | 기록: "teacher 영역이 lateroll 위에 더한다" | 첫 제출분은 QUEUE 09:15 놓쳐 R306에 pending 삭제; v0 자체는 사후 관찰 | L1168-1190, L1271-1272, L1291; 커밋 91a3caf |
| H-A58 | 등록 11-04 00:27 UTC R307 | CelebA | QUEUE 08:58·09:03·09:10 목록 37 job, P1·P2·P3·분해 규칙·예측 | 기록 없음(제출 안 됨) | 기록 없음 | 미판정(미제출) | CelebA 데이터 준비 실패(00:08 UTC)로 boot STOPPED; "celeba gate submitted" 대기 | L1267-1268, L1197, L1295 |
| H-A59 | 제출 04:14 UTC R326; 판정 05:04 UTC R329 | Waterbirds screen K=29 seed 4·5·6 | v0 − teacher_topk WGA CI 하한 > 0 그리고 v0 − full 평균 > 0 → 게이트 1 v0 주장 가능 | waterbirds_screen_trustfilt_k29_s4_1104_041245_3797; waterbirds_screen_teacher_topk_k29_s4_1104_041258_c453 | v0 − teacher_topk +6.01 [−0.46, +12.48] (+4.51, +9.02, +4.51); v0 − full +3.00 [−9.25, +15.26]; acc v0 − teacher_topk +0.89 [−1.97, +3.75], v0 − full +0.03 [−2.25, +2.30] | 불성립 ("게이트 1의 v0 우위는 seed 4·5·6에서 재현되지 않았다") | CI 하한 < 0; FINAL_SEEDS 제한으로 screen tier | L1138-1166; 커밋 e2c7790 |
| H-A60 | 제출 05:04 UTC R329; 판정 06:26 UTC R335 | Waterbirds screen seed 4·5·6 | v0 분해(QUEUE 09:03): (a) attn − v0, (b) pure − v0 "같은 강건성을 더 싸게" | waterbirds_screen_trustfilt_attn_k29_s4_1104_050310_43e0; waterbirds_screen_trustfilt_pure_k29_s4_1104_050326_25d1; waterbirds_screen_trustfilt_k20_s4_1104_050339_b2dd | (a) −3.51 [−5.67, −1.35]; (b) −4.76 [−7.61, −1.91] (pure 10.22 GFLOPs); v0@20 − v0@29 −1.50 [−3.36, +0.36]; v0@20 − pure +3.26 [+1.11, +5.41] | (a) "lateroll도 필요"; (b) 더 싸게는 아님 | v0가 H-A59에서 재현 안 돼 기제 기록일 뿐 | L1096-1144; 커밋 f307515 |
| H-A61 | 07:10 UTC R336 | Waterbirds (s4-6 15 run) | 각 run 토큰 규칙 가린 teacher 그룹별 정확도 | analysis_wb_decomp_targets_1104_065923_a58a | v0 − teacher_topk 그룹 1 +0.109 [+0.070, +0.149], 그룹 2 +0.143 [+0.070, +0.221]; v0 − attn 그룹 2 +0.053 [−0.005, +0.113]; Spearman 0.68 | P1 참; P2 거짓(주); P3 참 | "lateroll도 필요"를 목표 정확도로 설명 못 함 | L1086-1094; 커밋 8f52216 |
| H-A62 | 07:15 UTC R337 | cub_lt (게이트 2 15 run) | 가린 teacher head/tail 목표 정확도 | analysis_cub_lt_tail_targets_1104_070927_c7e1 | v1 − maskedkd tail +0.111 [+0.074, +0.147], head +0.128 [+0.090, +0.166]; Spearman 0.52 (arm 0.70) | P1 참(주); P2 참(경계) | tail에만 있는 기제 아님; teacher_topk는 목표 최저(0.523)인데 tail은 maskedkd보다 높음 | L1077-1084; 커밋 9679d48 |
| H-A63 | 07:25 UTC R338 | cub_lt | 가린 teacher head 클래스 질량 변화(hpull) | analysis_cub_lt_head_pull_1104_071941_5e0e | maskedkd − v1 tail hpull +0.039 [+0.022, +0.056]; Spearman −0.56; head 이미지 −0.078 | P1 참(주); P2 참 | 대부분 방향 없는 평탄화, 다수 쪽 끌림 증거 약함; teacher_topk 가장 끌림(0.171) | L1068-1075; 커밋 5d43ef6 |
| H-A64 | 07:35 UTC R339 | cub_lt | 목표 정확도 차이의 시점(e25·e50·final) | analysis_cub_lt_target_timing_1104_072913_cb08 | e25 v1 − maskedkd tail t_acc +0.110 [+0.072, +0.148]; final − e25 +0.001 [−0.031, +0.033]; student 차이 e25 +0.029 → final +0.067 | P1 참(주); P2 거짓 | 목표 차이는 e25에 이미 있고 안 자람(H-A54와 같은 모양) | L1059-1066; 커밋 235c3a7 |
| H-A65 | 07:45 UTC R340 | cub_lt | 이미지별 e25 목표 차이 → final student 차이 | analysis_cub_lt_target_to_student_1104_073756_af4a | r +0.152 [+0.034, +0.262]; 부호 분할 −0.009 [−0.159, +0.122]; 증가분 r −0.024 [−0.150, +0.102] | P1 참(주, 약함); P2 거짓 | H-A64 시간 순서를 이미지 수준 기제로 읽을 근거 약함 | L1050-1057; 커밋 7164fce |
| H-A66 | 제출 07:47 UTC R341; 판정 08:15 UTC R344 | cub_lt final K=29 | 게이트 3을 cub_lt에서: maskedkd − frozen tail CI 상한 < 0 → "cub_lt에서도 고리" | cub_lt_final_maskedkd_frozen_k29_s1_1104_074618_8245 | online − frozen tail +2.22 [−1.22, +5.66]; frozen − rollout −7.00 [−10.00, −4.00]; acc +1.22 [+0.59, +1.85]; head +0.23 [−2.17, +2.62]; 15.36 vs 12.99 GFLOPs | 불성립 → "물려받음에 가깝다" | 예측(평균 < 0) 틀림 | L1020-1048; 커밋 5138a20 |
| H-A67 | 제출 08:43 UTC R345; 기록 09:10 UTC R348 | cub_lt final | v0 − lateroll tail(QUEUE 09:10 대조군) | cub_lt_final_lateroll_k29_s1_1104_084157_2b15 | v0 − lateroll −2.44 [−4.96, +0.07]; lateroll − rollout +1.00 [−4.05, +6.05]; lateroll − maskedkd +5.78 [+1.52, +10.04]; acc v0 − lateroll −0.61 [−3.52, +2.30], lateroll − maskedkd +2.94 [+0.90, +4.99] | "차이는 불확실" | 예측(평균 > 0) 틀림, 세 seed 모두 음수; Waterbirds(H-A57)와 다름 | L990-1018; 커밋 603e950 |
| H-A68 | 제출 09:39 UTC R349; 기록 10:10 UTC R351 | Waterbirds screen seed 4·5·6 | v0 − lateroll WGA | waterbirds_screen_lateroll_k29_s4_1104_093813_f1e8 | v0 − lateroll +7.76 [+3.06, +12.47]; lateroll − teacher_topk −1.75 [−10.18, +6.68]; trustfilt_attn − lateroll +4.26 [−1.15, +9.66]; acc −0.06 [−1.53, +1.41] | "seed 4·5·6에서도 teacher 영역이 lateroll 위에 더한다" | 예측 맞음; cub_lt에서는 아님 | L968-988; 커밋 093bd61 |
| H-A69 | 제출 10:40 UTC R352; 기록 11:10 UTC R355 | cub_lt final | trustfilt_attn@29: attn − maskedkd tail, attn − v0 (±3 규칙) | cub_lt_final_trustfilt_attn_k29_s1_1104_103757_81f3 | attn − maskedkd +3.22 [−3.83, +10.27]; attn − v0 −0.11 [−1.83, +1.60]; acc attn − maskedkd +1.22 [−1.69, +4.13], attn − v0 −1.11 [−3.15, +0.93] | R1 "차이는 불확실"; R2 "영역이 전부" | Waterbirds H-A60(−3.51 "lateroll도 필요")과 다름 | L939-966; 커밋 dcacb79 |
| H-A70 | 제출 11:37 UTC R356; 기록 12:25 UTC R359 | cub_lt final | pure − v0 tail ≥ −2 그리고 pure GFLOPs < 12.99 → "같은 tail을 더 싸게" | cub_lt_final_trustfilt_pure_k29_s1_1104_113513_79a8; cub_lt_final_trustfilt_k20_s1_1104_113537_fc0c | pure − v0 −5.11 [−10.63, +0.41]; pure 10.54 GFLOPs, mean_kept 12.80; v0@20 − pure +0.67 [−6.70, +8.03]; v0@20 − v0@29 −4.44 [−9.44, +0.55]; acc pure − v0 −3.11 [−3.35, −2.87], v0@20 − v0@29 −3.33 [−6.23, −0.43] | "더 싸게" 아님 | GFLOPs 예측 맞음, tail 틀림 | L911-937; 커밋 62fd0dc |
| H-A71 | 13:05 UTC R360 | cub_lt (v0 분해 12 run) | H-A62 연결 표본 밖 재측정 | analysis_cub_lt_decomp_targets_1104_125901_660e | Spearman 0.814 (18 run 0.571); pure − v0 tail t_acc −0.260 [−0.309, −0.212] | P1 참; P2 참 | 연결 상당 부분은 남긴 토큰 수; K=29 안에서는 teacher 영역이 목표를 낮춰도 tail 안 낮춤 | L903-909; 커밋 ebc3673 |
| H-A72 | 13:15 UTC R361 | cub_lt (게이트 2 30 run) | tail logit 스칼라 b 하나로 tail 차이 사라짐(H-A47의 cub_lt판) | analysis_cub_lt_head_offset_1104_130910_e961 | sd 6.42 → 4.07; ToMe +19.33, maskedkd +11.78; v1 − maskedkd adj +5.33 [−2.56, +13.23]; Full − CE adj +7.22 [+3.13, +11.32] | P1 거짓; P2 거짓 | 치우침이 아니라 표현·결정 방향; Waterbirds 붕괴와 기제 다름 | L894-901; 커밋 169e191 |
| H-A73 | 13:25 UTC R362 | cub_lt | 머리 빼고 LOO NCM 특징만으로 tail 차이 남는가 | analysis_cub_lt_feature_ncm_1104_131813_75ad | sd 6.42 → 3.04 (비 0.47); v1 − maskedkd ncm −1.56 [−8.98, +5.86]; maskedkd 57.56 | P1 거짓; P2 거짓 | 차이는 특징 아닌 머리 방향(H-A46과 같은 모양); 클래스당 val 3장 | L886-892; 커밋 71d782b |
| H-A74 | 13:35 UTC R363 | cub_lt | 머리 행 τ-정규화(Kang 2020)로 차이 사라짐 | analysis_cub_lt_head_norm_1104_132734_2add | sd 6.43 → 6.08; Spearman(norm_ratio, tail) 0.57 [0.19, 0.81]; align_tail 0.90 [0.74, 0.97]; v1 − maskedkd align +0.020 [+0.014, +0.025] | P1 거짓; P2 참(ToMe가 끌어냄) | 낮은 tail은 tail 머리 행 방향(인과 아님) | L878-884; 커밋 54861ae |
| H-A75 | 13:40 UTC R364 | cub_lt | 가린 teacher tail 열 순도 ↔ 머리 행 정렬 | analysis_cub_lt_target_purity_1104_133739_6b04 | Spearman 0.78 [0.44, 0.94]; v1 − maskedkd purity +0.118 [+0.061, +0.174] | P1 참; P2 참 | 새 정보 적음; teacher 영역 규칙은 엇갈림(purity vs tail 0.45) | L870-876; 커밋 777858f |
| H-A76 | 13:50 UTC R365 | cub_lt | 정답 밖 관계 보존(off_kl)이 엇갈림 설명 | analysis_cub_lt_offtarget_fidelity_1104_134712_6b8a | teacher_topk − maskedkd off_kl_tail +0.452 [+0.279, +0.625]; Spearman 0.46 [0.06, 0.79]; vs q_y_tail 0.98 | P1 거짓(반대); P2 거짓 | val 요약 어느 것도 설명 못 함 → 엇갈림 열어 둠, val 분석 중단 | L862-868; 커밋 8992bbf |
| H-A77 | 14:00 UTC R366 | cub_lt | 학습 시야(crop+flip)에서 teacher 영역 목표 결손 줄어듦 | analysis_cub_lt_aug_targets_1104_135628_0c83 | aug − clean +0.080 [+0.056, +0.104] (−0.105 → −0.025); v0 − maskedkd aug +0.028 [+0.002, +0.054]; Spearman 0.69 vs 0.44, 차 +0.25 [−0.01, +0.59] | P1 참; P2 참 | 엇갈림 상당 부분은 시야 차이; 이후 학습 시야로도 잼 | L853-860; 커밋 2586f64 |
| H-A78 | 14:10 UTC R367 | cub_lt | 학습 시야 전체 클래스 q_y ↔ val 정확도 | analysis_cub_lt_aug_targets_all_1104_140518_2466 | Spearman 0.70 [0.45, 0.89] vs 0.56, 차 +0.13 [−0.02, +0.33]; head aug − clean +0.049 [+0.010, +0.088]; v1 +3.50 [+0.60, +6.40], lateroll +2.94 [+0.90, +4.99] | P1 참; P2 참 | rollout 이점 줄어듦 −0.038 [−0.064, −0.013]; teacher_topk seed 무관이라 짝 CI 한계 | L844-851; 커밋 54350b6 |
| H-A79 | 14:20 UTC R368 | Waterbirds (18 run) | 학습 시야 최악 그룹 q_y ↔ WGA | analysis_wb_aug_targets_1104_141452_e3d5 | Spearman 0.65 [0.24, 0.94] vs 0.44, 차 +0.21 [−0.12, +0.71]; v0 − teacher_topk +0.062 [+0.038, +0.086]; v0 − lateroll aug +0.231 [+0.167, +0.295] | P1 참; P2 참 | 주 지표 Spearman clean 0.38, aug 0.32로 약함 | L835-842; 커밋 870ce4f |
| H-A80 | 14:30 UTC R369 | Aircraft (18 run) | 학습 시야 순위 이점이 Aircraft에도 | analysis_aircraft_aug_targets_1104_142404_36f5 | Spearman 0.51 [−0.02, 0.84] < clean 0.57, 차 −0.06 [−0.23, +0.07]; aug − clean +0.054 [+0.012, +0.097]; maskedkd 0.418 → 0.292 | P1 거짓; P2 참 | 순위 이점은 cub_lt에서만, 일반 규칙 아님; 학습 시야 줄(H-A77~80) 닫음 | L826-833; 커밋 3de1535 |
| H-A81 | 14:40 UTC R370 | Aircraft | 표현 수준 되먹임: maskedkd − full cov | analysis_aircraft_feedback_snapshots_1104_143412_446a | cov +0.014 [−0.012, +0.039]; final − e25 −0.001 [−0.027, +0.024]; ce −0.019 [−0.033, −0.006] | P1 거짓(반대); P2 거짓 | 물려받음 쪽 | L818-824; 커밋 664e808 |
| H-A82 | 14:45 UTC R371 | cub_lt | 표현 수준 되먹임: maskedkd − frozen cov | analysis_cub_lt_feedback_snapshots_1104_144312_9be8 | cov +0.0014 [−0.0022, +0.0049]; final − e25 −0.0023 [−0.0087, +0.0040]; maskedkd − full cov +0.0038 [+0.0032, +0.0043], q_y +0.049 [+0.022, +0.075] | P1 거짓; P2 거짓 | 물려받음 쪽(H-A66과 같음); 모든 팔 cov 0.176~0.183 (균등 0.148) | L810-816; 커밋 43fdbc7 |
| H-A83 | 14:55 UTC R372 | Waterbirds | 양성 대조: cov 측정이 고리를 보는가 | analysis_wb_feedback_cov_1104_145250_e90f | cov −0.0052 [−0.0077, −0.0027]; 그룹 2 −0.0051 [−0.0075, −0.0027]; final − e25 −0.0002 [−0.0090, +0.0085]; t_acc −0.198 [−0.237, −0.159] (e25 −0.193) | P1 참; P3 참; P2 거짓 | 측정은 고리를 봄 → H-A81·82 물려받음 읽기 유지; 고리는 e25 이전 | L802-808; 커밋 ca22080 |
| H-A84 | 15:05 UTC R373 | Waterbirds | cov 보정 q_y 차이 | analysis_wb_cov_adjusted_gap_1104_150123_719c | 보정 −0.152 [−0.207, −0.097] ≈ 원 −0.156 (+0.004 [−0.002, +0.011]); Spearman 0.113 [0.032, 0.193] | P1 참; P2 참(약함) | 고리는 질량이 아니라 남긴 토큰 내용을 바꿈; Jaccard 0.36~0.52 | L794-800; 커밋 cf57201 |
| H-A85 | 15:15 UTC R374 | Waterbirds | online만/frozen만 토큰의 한계 기여 | analysis_wb_swap_marginal_1104_151017_a32a | d_M −0.144 [−0.157, −0.131]; d_F +0.012 [−0.040, +0.064] | P1 참; P2 거짓 | 반대 클래스 근거(능동적 해); 배경 해석은 라벨 없어 미확인 | L786-792; 커밋 c8f9488 |
| H-A86 | 15:25 UTC R375 | Waterbirds | 격자 중심 거리 대리 지표로 배경 해석 | analysis_wb_swap_position_1104_151937_1606 | dist(M∖F) − dist(F∖M) +0.135 [+0.070, +0.201]; Spearman −0.201 [−0.327, −0.076]; 그룹 0 +0.229 | P1 참; P2 참 | 가장자리 쪽 = 배경 해석과 맞음(대리 지표) | L778-784; 커밋 3f441e7 |
| H-A87 | 15:35 UTC R376 | cub_lt | 음성 대조(고리 없는 무대) | analysis_cub_lt_swap_position_1104_152849_2393 | 전체 −0.020 [−0.057, +0.016]; tail −0.050 [−0.117, +0.018]; d_M +0.112 | P1 참; P2 참 | 바깥 이동은 Waterbirds에서만 → H-A86 유지; 고리 내용 줄 닫음 | L770-776; 커밋 9b98c84 |
| H-A88 | 15:45 UTC R377 | Waterbirds (18 run) | 중심 거리가 게이트 1 선택기 WGA 순위 설명 | analysis_wb_selector_position_1104_153811_20e4 | Spearman −0.31 [−0.70, +0.26]; v0 − maskedkd dist −0.094 [−0.140, −0.047]; v0 − lateroll +0.003 | P1 거짓; P2 참 | 필터 몫은 위치가 아님; 위치 대리 지표 줄 닫음 | L762-768; 커밋 c8f3e5e |
| H-A89 | 15:55 UTC R378 | Waterbirds | 필터가 빼는 lateroll 토큰 내용 | analysis_wb_filter_marginal_1104_154650_cd6f | d_L +0.128 [+0.096, +0.160]; d_V − d_L −0.096 [−0.131, −0.060]; 등록 밖 q_L +0.175 [+0.104, +0.246] | P1 거짓(반대); P2 거짓(반대) | 해석 규칙 세 경우 밖; v0 이득은 q_y 보존이 아님; v0 학습이 attention 자체를 바꾼 듯(추정) | L754-760; 커밋 64525c7 |
| H-A90 | 16:05 UTC R379 | Waterbirds | v0 학습이 언제 attention을 바꾸는가 | analysis_wb_filter_snapshots_1104_155628_6d71 | e25 +0.097 [+0.044, +0.150]; final − e25 +0.078 [+0.052, +0.104]; e50 +0.169; 정확도 차 final +0.088 [+0.041, +0.135] | P1 참; P2 거짓 | e25 전에 바뀌고 후반에 자람; attention 차이가 정확도보다 먼저 | L746-752; 커밋 3972a60 |
| H-A91 | 16:20 UTC R380 | cub_lt | 행동 차이 없는 무대 대조 | analysis_cub_lt_filter_snapshots_1104_160528_ffe5 | tail q_L final −0.011 [−0.020, −0.003] | P1 거짓(반대, 작음); P2 참 | 효과는 데이터에 따라 다름(Waterbirds에서만) | L738-744; 커밋 076ac16 |
| H-A92 | 16:20 UTC R381 | Aircraft | 주 지표 데이터로 확장 | analysis_aircraft_filter_snapshots_1104_161434_157c | q_L final +0.001 [−0.036, +0.038] | P1 참; P2 참 | v0 attention 효과는 지름길 데이터에 묶임; 평균 정확도 + FLOPs에서 v0는 lateroll에 더하는 것 없음 | L730-736; 커밋 d0081f9 |
| H-A93 | 16:35 UTC R382 | Aircraft | 뒤집힌 U자가 아니다(QUEUE 11-01 2단계 멘토 질문) | analysis_aircraft_inverted_u_1104_162332_2b9a | 분위 [2.62, 0.71, 3.10, −0.48, 2.62]; 가운데 − Q1 −1.51 [−5.48, +2.24]; 가운데 − Q5 −1.51 [−4.79, +1.82]; Spearman −0.008 | P1 참 | CUB H4와 같음, 일치도는 이미지별 KD 이득 예측 못 함 | L722-728; 커밋 ec6484b |
| H-A94 | 16:40 UTC R383 | Aircraft | teacher 확신 분위 양 끝 KD 이득 차이 | analysis_aircraft_gain_teacher_conf_1104_163219_24af | 분위 [−0.24, 3.81, 2.14, 1.19, 1.19]; Q1 − Q5 −1.43 [−4.89, +1.95]; Spearman −0.037; 맞힘 +1.97, 틀림 +0.42 | P1 거짓 | 이미지 한 장 값으로 이득 위치 예측 못 함 | L713-720; 커밋 a7b52bd |
| H-A95 | 16:50 UTC R384 | Aircraft | 가린 teacher KL 분위별 손실(Full − maskedkd) | analysis_aircraft_mask_cost_fidelity_1104_164143_f8c7 | [−1.43, 1.67, 5.00, 3.81, 4.76]; Q5 − Q1 +6.19 [+1.72, +11.12]; Spearman +0.043 [−0.014, +0.128]; seed t +7.38 [−7.71, +22.47] | P1 참 | 비단조, KL과 확신 섞임(−0.33); 틀린 soft label에서 KD가 해(추정) | L704-711; 커밋 6d449ea |
| H-A96 | 16:55 UTC R385 | Aircraft | 같은 비용 lateroll이 손실 분위를 줄임 | analysis_aircraft_lateroll_cost_fidelity_1104_165052_3d58 | [−2.14, 3.10, −0.71, 5.00, −0.71]; Q5 − Q1 +1.43 [−2.95, +5.89]; seed t +4.05 [−1.08, +9.17]; Q5 정답률 39.5% vs 9.8% | P1 거짓 | teacher 신호 회복이 같은 이미지 student 정확도로 안 옮겨짐 | L696-702; 커밋 d52f439 |
| H-A97 | 17:05 UTC R386 | CUB | H-A95 CUB 재현 | analysis_cub_mask_cost_fidelity_1104_165915_959e | [−0.83, −0.83, −0.28, 4.44, 5.00]; Q5 − Q1 +5.83 [+0.37, +11.62]; Spearman +0.069 [−0.005, +0.160]; seed t +5.56 [−4.86, +15.98] | P1 참 | KL과 확신 섞임(−0.46); 난이도 혼입 가능(추정) | L687-694; 커밋 6f45bc1 |
| H-A98 | 17:15 UTC R387 | CUB | Full teacher 확신 층 안에서도 결합 | analysis_cub_mask_cost_fidelity_strat_1104_170817_ab9d | D +5.00 [+1.92, +8.14]; 층별 +8.33, +5.67, +1.00; seed t +5.89 [+3.23, +8.55]; CE 정답 층 +7.23 [+0.68, +13.82] | P1 참 | 난이도만으로 설명 안 됨(추정, 인과 아님) | L678-685; 커밋 07eadfd |
| H-A99 | 17:20 UTC R388 | Aircraft | H-A98 층화를 Aircraft에서 | analysis_aircraft_mask_cost_fidelity_strat_1104_171636_5a44 | D +3.26 [−0.19, +6.65]; 층별 +0.60, +6.61, +2.56; seed t +2.50 [−11.60, +16.59] | P1 거짓 | 재현 여부 알 수 없음; 결합 줄(H-A95~99)은 두 데이터가 갈려 멈춤 | L669-676; 커밋 663b9ce |
| H-A100 | 17:30 UTC R389 | CUB | H-A96 CUB판 | analysis_cub_lateroll_cost_fidelity_1104_172528_2a3c | [−0.28, −0.56, 0.83, 2.78, 2.50]; Q5 − Q1 +2.78 [−1.86, +7.72]; Spearman +0.038 [−0.078, +0.090]; seed t +2.78 [+0.39, +5.17] | P1 거짓 | 이미지별 충실도로 lateroll 이득 위치 못 말함 | L660-667; 커밋 59ce071 |
| H-A101 | 17:40 UTC R390 | cub_lt (tail) | tail 안에서 같은 대비 | analysis_cub_lt_lateroll_cost_fidelity_1104_173507_2b0e | [+5.56, −2.22, +9.44, +5.56, +10.56]; Q5 − Q1 +5.00 [−3.12, +12.76]; seed t +6.11 [+3.72, +8.50]; tail − head +5.67 [+2.33, +8.89] | P1 거짓 | 세 데이터 모두 위치 못 말함; lateroll 이득 위치 줄(H-A96·100·101) 닫음 | L651-658; 커밋 35027f4 |
| H-A102 | 17:50 UTC R391 | cub_lt (tail) | tail 이득이 student 특징(LOO-NCM)에서 오는가 | analysis_cub_lt_lateroll_tail_feature_1104_174430_706d | NCM 이득 0.00 [−2.33, +2.56]; logit +5.78 [+3.22, +8.44]; logit − NCM +5.78 [+2.00, +9.33]; NCM 54.67 vs 54.67 | P1 거짓 | 이득은 특징보다 선형 머리 tail 편향 쪽(추정, NCM 거칠어 특징 차이 없음은 주장 안 함) | L642-649; 커밋 854769c |
| 등록 밖 기준 run (grid·center·random, WB tome) | 11-04 R306~R357 | cub_lt; Waterbirds | 비교에 안 씀(기록만) | cub_lt_final_grid_k29_s1_1104_074618_a6a8; cub_lt_final_center_k29_s1_1104_084157_57ad; cub_lt_final_random_k29_s1_1104_103758_b521; cub_lt_final_grid_k29_s2_1104_113520_5a1e; waterbirds_final_tome_k29_s2_1103_234725_3539 | grid s1 acc 58.00 / tail 38.0; center s1 61.83 / 43.33; random s1 55.83 / 36.0; grid s2 54.50 / 33.0; WB tome@29 WGA 51.38, v0 − tome +21.30 [+12.67, +29.93], maskedkd − tome −12.79 [−22.68, −2.90] | 기록 | 하네스가 자동으로 붙인 run 중 이미 시작된 것만 남김 | L927, L950, L995, L1031, L1273 |

언급만: H-W7 (H-A45의 ridge 탐침, L1337); H4 (CUB 뒤집힌 U자, H-A93에서 인용, L724); "H-A4x" (CelebA 등록 자리표시 = H-A58, L1295)

##### 이 범위의 하네스·도구 변경/추가
- 이 범위에는 루프가 하네스를 새로 만들거나 고친 기록이 없다. 있는 것은 사람 커밋 1건과 관찰된 동작·제약뿐이다.
- 사람 커밋 064cef4: 감사 증거 묶음과 selector_sha 문제를 고쳤고, data/cub_lt를 준비했다. 이로써 STUCK 두 줄이 풀렸다 (L1298).
- submit 동작: 등록 목록 밖의 final ref(grid·center·random)를 자동으로 붙인다. 루프는 이를 매번 시작 전에 지웠다 (L1046, L1188, L1292, L1300, L965, L1017, L936).
- 하네스는 같은 teacher_sha·lr·epoch의 중복 제출을 막는다. 그래서 full@196 s4·5·6은 기존 run을 썼다 (L1162).
- FINAL_SEEDS는 final tier를 seed 1·2·3만 받는다. seed 4·5·6은 screen tier로 냈다 (L1165).
- compare CLI는 전체 정확도만 낸다. WGA·tail 짝 CI는 손으로 계산했다 (t, df 2) (L1196).
- 분석 API의 제약: val만 열린다 (L855). 파일 접근이 없어 bounding box를 못 읽는다 (L780). step-0 스냅샷이 없다 (L1310). FG/BG 라벨이 없다 (L791).
- harness.prepare_data는 무인 실행에서 막힌다. CelebA boot는 00:08 UTC에 HF parquet 다운로드가 실패해 STOPPED 상태다 (L1187, L1295).
- 무인 라운드에서는 백그라운드 대기가 막힌다. 그래서 판정이 다음 라운드로 밀린다 (L952, L1004).


### 2.8 학습 없는 분석 H-A103–H-A204 (11-04~11-05, R392–R468)와 R327 중간 요약 — 출처: PROGRESS 1–640행

(하위 에이전트가 해당 구간을 전부 읽고 만든 표. 원문 행 번호·커밋은 각 행의 마지막 열.)

#### PROGRESS.md 1–640줄 가설 표 (A 범위: 라운드 468 → 392, 그리고 라운드 327 중간 요약)

| ID | 날짜·라운드 | 데이터셋 | 주장·예측(등록 규칙) | 대표 run/analysis id | 핵심 수치(짝 차이·95% CI 그대로) | 판정 | 실패·중단 이유 / 해석 | 출처(PROGRESS 줄, 커밋) |
|---|---|---|---|---|---|---|---|---|
| H-A37 (게이트 1) | 라운드 327 요약(04:45 UTC) | Waterbirds (final K=29, 3/3 seed) | P1 v1 > teacher_topk (WGA); P2 v1 > maskedkd | 기록 없음 | P1 v1 − teacher_topk −2.01 [−6.32, +2.31]; P2 v1 − maskedkd +23.81 [+22.73, +24.89]; MaskedKD WGA 38.6, rollout·teacher_topk·v1 62~64 | P1 불성립(차이 불확실); P2 성립 | P1 감사는 NEEDS-MORE ×3로 STUCK(AUDIT_PROMPT 평균 정확도 vs QUEUE 08:50 WGA 기준 충돌 추정) | L1, L5; 수정 커밋 064cef4(라운드 304 재요청) |
| 게이트 1 사후 관찰 v0(trustfilt) | 라운드 327 요약 | Waterbirds | 등록 밖, 주장 아님 | 기록 없음 | v0 WGA 72.68; v0 − teacher_topk +8.27 [+6.41, +10.13]; v0 − Full@196 +5.26 [+3.40, +7.12] (GFLOPs 0.31배); v0 − tome +21.30 [+12.67, +29.93] | 사후 관찰 | H-A59에서 재현 안 됨; cub_lt(H-A39 P3)에서도 재현 안 됨 | L6 |
| H-A57 | 라운드 327 요약에 인용 | Waterbirds | v0 vs lateroll 대조 | 기록 없음 | v0 − lateroll K=29 +8.77 [+4.07, +13.47]; K=12 +17.04 [+14.19, +19.89] | 기록(방향 확인) | v0의 몫은 lateroll이 아니라 teacher 영역 필터 | L6 |
| H-A59 | 6/6 끝, 05:05 UTC 갱신 | Waterbirds (seed 4·5·6) | v0 우위 확인 실험 | 기록 없음 | v0 − teacher_topk WGA +6.01 [−0.46, +12.48] (세 seed 모두 양수); v0 − full +3.00 [−9.25, +15.26] | 불성립 | 등록 문구 "게이트 1의 v0 우위는 seed 4·5·6에서 재현되지 않았다"; v0는 사후 관찰로 남음 | L6 |
| H-A60 | 9/9 끝, 라운드 335 판정 | Waterbirds | v0 분해(attn, pure) | 기록 없음 | attn − v0 −3.51 [−5.67, −1.35]; pure − v0 −4.76 [−7.61, −1.91] | 기록 | "lateroll도 필요"; pure는 더 싸게 같은 강건성 아님 | L6 |
| H-A68 | 3/3, 라운드 351 | Waterbirds (seed 4·5·6) | lateroll 대조 | 기록 없음 | v0 − lateroll WGA +7.76 [+3.06, +12.47]; clean acc −0.06 [−1.53, +1.41] | 기록 | seed 4·5·6에서도 teacher 영역이 lateroll 위에 더함(H-A57과 같은 방향) | L6 |
| H-A38 (게이트 3) | 라운드 327 요약 | Waterbirds (K=29, 3/3) | online MaskedKD vs frozen ("고리") | 기록 없음 | online − frozen −22.81 [−26.69, −18.93]; frozen − rollout −0.75 [−9.30, +7.80] | "고리" 성립 | 학습 중 student 마지막 층 attention을 따라가는 것이 소수 그룹 붕괴를 만듦; frozen은 비용 1.18배라 메커니즘 시험 | L7 |
| H-A66 | 3/3, 라운드 344 갱신 | cub_lt | 게이트 3 재시험(tail) | 기록 없음 | online − frozen tail +2.22 [−1.22, +5.66]; frozen − rollout tail −7.00 [−10.00, −4.00] | 불성립(불확실) | 평균 ≥ 0 → "cub_lt에서는 물려받음에 가깝다"; 고리는 Waterbirds에서만 | L7 |
| H-A39 (게이트 2) | 24/24, 라운드 327 요약 | cub_lt (final K=29, tail 정확도) | P1 v1 > maskedkd; P2 v1 > teacher_topk; P3 v0 > maskedkd | 기록 없음 | P1 +6.33 [+1.72, +10.94]; P2 +4.22 [−0.63, +9.08]; P3 +3.33 [−3.44, +10.11]; Full − CE tail +8.11 [+4.66, +11.57] | P1 성립; P2 평균 > 0으로 성립(CI 0 포함); P3 불성립 | v0 사후 관찰은 cub_lt에서 재현 안 됨 | L8 |
| H-A67 | 3/3, 라운드 348 | cub_lt | lateroll 대조 | 기록 없음 | v0 − lateroll tail −2.44 [−4.96, +0.07]; lateroll − maskedkd +5.78 [+1.52, +10.04] (같은 12.99 GFLOPs) | 기록 | v0 − lateroll은 불확실, Waterbirds H-A57(+8.77)과 반대 방향 | L8 |
| H-A69 | 3/3, 라운드 355 | cub_lt | v0 분해 | 기록 없음 | trustfilt_attn − v0 tail −0.11 [−1.83, +1.60]; attn − maskedkd +3.22 [−3.83, +10.27] | 기록 | "영역이 전부"(±3 규칙); attn − maskedkd 불확실 | L8 |
| H-A70 | 6/6, 라운드 359 | cub_lt | v0 분해(pure, v0@20) | 기록 없음 | pure − v0 tail −5.11 [−10.63, +0.41] (10.54 GFLOPs/img); v0@20 − pure +0.67 [−6.70, +8.03] | 기록 | "같은 tail을 더 싸게"가 아님 | L8 |
| H-A103 | 11-04 17:55 UTC, 라운드 392 | CUB | logit 이득 − NCM 이득 (lateroll − maskedkd 특징 probe) | analysis_cub_lateroll_feature_ncm_1104_175316_2b69 | P1 −1.44 [−3.22, +0.22]%p; 기록 NCM 이득 +2.61 [+1.22, +4.00], logit 이득 +1.17 [−0.22, +2.44] | P1 거짓(불확실) | cub_lt tail(H-A102)과 반대 방향; 등록 근거 "+2.78"은 H-A100 Q5 − Q1 seed t였음(정정); 특징/머리 줄 닫음 | L632–640, 커밋 5886e7c |
| H-A104 | 11-04 18:05 UTC, 라운드 393 | Aircraft | 같은 probe (H-A96 run) | analysis_aircraft_lateroll_feature_ncm_1104_180122_bdc4 | P1 −1.52 [−3.52, +0.38]%p; 기록 NCM 이득 +2.52 [+1.05, +4.10], logit 이득 +1.00 [−0.52, +2.43] | P1 거짓(불확실) | 주 대비 세 번 모두 불확실 → 주장 안 함; H-A102~104 줄 닫음 | L623–630, 커밋 7c68268 |
| H-A105 | 11-04 18:15 UTC, 라운드 394 | CUB | Full KD가 특징에 주는 것을 가림이 잃는가(multi-view 가설) | analysis_cub_kd_gain_feature_ncm_1104_181011_af48 | P1 Full − CE NCM +1.78 [+0.39, +3.22]%p; P2 Full − maskedkd@29 +2.83 [+1.17, +4.56]%p; NCM maskedkd 66.95 < CE 68.00 < Full 69.78 | P1 참; P2 참 | seed t CI는 둘 다 0 포함(seed 3 −0.17, 0.00); logit 차 +0.50, +1.50(CI ∋ 0); 주장 아님 | L613–621, 커밋 474b509 |
| H-A106 | 11-04 18:25 UTC, 라운드 395 | Aircraft | H-A105 데이터 재현 | analysis_aircraft_kd_gain_feature_ncm_1104_181920_0135 | P1 +2.05 [+0.62, +3.52]%p (seed 3 +0.57, seed t ∋ 0); P2 +3.67 [+1.95, +5.53]%p, seed t [+1.92, +5.42] | P1 참; P2 참; "두 데이터에서 같은 방향" | NCM maskedkd@29 < CE < Full; 분석이지 방법 주장 아님 | L603–611, 커밋 8e3e085 |
| H-A107 | 11-04 18:35 UTC, 라운드 396 | CUB | lateroll@29가 특징 이득을 지키는가(vs CE) | analysis_cub_lateroll_ce_feature_ncm_1104_182901_6742 | P1 lateroll − CE NCM +1.56 [−0.06, +3.28] (seed t [+0.22, +2.89]); P2 Full − lateroll +0.22 [−1.39, +1.84] | P1 거짓; P2 거짓(불확실) | "lateroll은 특징 이득을 지킨다"는 쓰지 않음; lateroll NCM은 CE와 Full 사이 | L594–600, 커밋 1d5d4ba |
| H-A108 | 11-04 18:35 UTC, 라운드 396 | Aircraft | 같은 질문 | analysis_aircraft_lateroll_ce_feature_ncm_1104_182905_5b28 | P1 +0.90 [−0.76, +2.62]; P2 +1.14 [−0.38, +2.71]; logit Full − lateroll +1.76 [+0.24, +3.33](기록) | P1 거짓; P2 거짓(불확실) | MaskedKD@29와 달리 CE 아래로 떨어지지 않음; H-A105~108 닫음 | L594–600, 커밋 1d5d4ba |
| H-A109 | 11-04 18:45 UTC, 라운드 397 | CUB | 특징 손실이 가린 teacher KL 상위 분위에 몰리는가 | analysis_cub_mask_loss_ncm_fidelity_1104_183949_19d2 | NCM Q5 − Q1 +1.39 [−4.00, +7.25]; logit Q5 − Q1 +5.83 [+0.44, +11.57] (H-A97 재현) | P1 거짓 | 특징 NCM 손실은 분위마다 +2~5%p로 평평, logit 손실만 몰림; summary logit 라벨에 NCM 이름 오기 | L584–592, 커밋 04640da |
| H-A110 | 11-04 18:45 UTC, 라운드 397 | Aircraft | 같은 질문 | analysis_aircraft_mask_loss_ncm_fidelity_1104_183953_bf51 | NCM Q5 − Q1 −0.24 [−5.67, +4.95]; logit +6.19 [+1.46, +10.96] (H-A95 재현) | P1 거짓 | H-A105~110 줄 닫음 | L584–592, 커밋 04640da |
| H-A111 | 11-04 18:55 UTC, 라운드 398 | CUB | 클래스 여백(주)·NC1(기록) | analysis_cub_feature_class_margin_1104_185131_3307 | P1 Full − maskedkd 여백(×100) +2.93 [+2.36, +3.49]; P2 maskedkd − CE −1.45 [−2.00, −0.88] | P1 참; P2 참 | seed t CI도 0 제외; NC1 maskedkd < CE; 가림 KD@29가 여백을 CE 아래로 줄임 | L575–582, 커밋 5eaf6b1 |
| H-A112 | 11-04 18:55 UTC, 라운드 398 | Aircraft | 같은 질문 | analysis_aircraft_feature_class_margin_1104_185136_2f8a | P1 +3.94 [+3.36, +4.47]; P2 −3.02 [−3.56, −2.49] | P1 참; P2 참; "두 데이터에서 같은 방향" | NC1 maskedkd가 가장 큼; 분석이지 방법 주장 아님 | L575–582, 커밋 5eaf6b1 |
| H-A113 | 11-04 19:10 UTC, 라운드 399 | CUB | student 특징 최근접 다른 클래스 = teacher 2위인가 | analysis_cub_feature_confuser_teacher_1104_190158_17f1 | P1 Full − maskedkd 겹침(×100) +2.67 [+0.61, +4.67]; P2 Full − CE +1.06 [−0.50, +2.61] | P1 참; P2 불확실 | 가린 teacher 2위는 full과 약 30%만 같음; maskedkd 특징은 CE 수준 | L566–573, 커밋 ba6e92f |
| H-A114 | 11-04 19:10 UTC, 라운드 399 | Aircraft | 같은 질문 | analysis_aircraft_feature_confuser_teacher_1104_190202_3ec8 | P1 +3.52 [+1.67, +5.38]; P2 +2.38 [+0.86, +3.95] | P1 참("두 데이터에서 같은 방향"); P2 참 | CE도 겹침 40–50%, KD 몫 1~2%p | L566–573, 커밋 ba6e92f |
| H-A115 | 11-04 19:20 UTC, 라운드 400 | CUB | lateroll@29가 혼동 구조 겹침을 지키는가 | analysis_cub_lateroll_confuser_teacher_1104_191217_b588 | P1 Full − lateroll +1.61 [−0.17, +3.50]; P2 lateroll − maskedkd +1.06 [−0.67, +2.83] | P1 불확실; P2 불확실 | "lateroll은 전달을 지킨다" 쓰지 않음; logit 겹침 lateroll − maskedkd +4.2(하한 > 0) | L557–564, 커밋 eb047c8 |
| H-A116 | 11-04 19:20 UTC, 라운드 400 | Aircraft | 같은 질문 | analysis_aircraft_lateroll_confuser_teacher_1104_191222_cc64 | P1 +2.19 [+0.48, +3.91]; P2 +1.29 [−0.43, +2.91] | P1 참(lateroll도 일부 잃음); P2 불확실 | logit 겹침 +4.1(하한 > 0); H-A113~116 닫음 | L557–564, 커밋 eb047c8 |
| H-A117 | 11-04 19:30 UTC, 라운드 401 | CUB | 가림이 출력 보정(NLL·ECE)을 잃는가 | analysis_cub_mask_calibration_1104_192252_d0b4 | P1 maskedkd − Full NLL +0.240 [+0.214, +0.267]; P2 ECE×100 +12.43 [+10.15, +13.72] | P1 참; P2 참 | 가림 student는 CE보다도 나쁨; lateroll@29가 NLL 손실 약 2/3 되돌림(maskedkd − lateroll +0.167) | L548–555, 커밋 925c9e8 |
| H-A118 | 11-04 19:30 UTC, 라운드 401 | Aircraft | 같은 질문 | analysis_aircraft_mask_calibration_1104_192256_9dbb | P1 +0.280 [+0.251, +0.310]; P2 +10.16 [+7.20, +11.33] | P1 참; P2 참; "두 데이터에서 같은 방향" | 모든 student 확신 부족, maskedkd가 가장 심함 | L548–555, 커밋 925c9e8 |
| H-A119 | 11-04 19:40 UTC, 라운드 402 | CUB | held-out 2-fold 온도 하나로 보정 손실이 사라지는가 | analysis_cub_mask_tempscale_1104_193308_c994 | P1 보정 뒤 NLL +0.075 [+0.037, +0.115] (31% 남음); P2 ECE×100 −0.82 [−1.86, +1.29] | P1 참; P2 불확실 | P2 ∋ 0이라 "모양 손실"이라 쓰지 않음; 24 run 모두 T < 1, maskedkd T 최소 | L539–546, 커밋 8603926 |
| H-A120 | 11-04 19:40 UTC, 라운드 402 | Aircraft | 같은 질문 | analysis_aircraft_mask_tempscale_1104_193313_0d08 | P1 +0.142 [+0.106, +0.177] (51% 남음); P2 −0.78 [−2.09, +1.28] | P1 참; P2 불확실 | 보정 줄 H-A117~120 닫음 | L539–546, 커밋 8603926 |
| H-A121 | 11-04 19:50 UTC, 라운드 403 | CUB | NLL 손실의 K(12·29·49·98) 의존 | analysis_cub_mask_k_calibration_1104_194351_020e | P1 maskedkd@49 − Full NLL +0.039 [+0.020, +0.058] (정확도 −0.06%p 불확실); P2 @12 − @49 +0.633 [+0.606, +0.661] | P1 참; P2 참 | CUB @98은 seed 1뿐; 손실 경계는 K 49와 98 사이 | L530–537, 커밋 a67e256 |
| H-A122 | 11-04 19:50 UTC, 라운드 403 | Aircraft | 같은 질문 | analysis_aircraft_mask_k_calibration_1104_194355_c417 | P1 maskedkd@98 − Full +0.004 [−0.011, +0.021]; P2 +0.580 [+0.548, +0.611] | P1 불확실; P2 참("용량-반응" 같은 방향) | P1은 데이터마다 K가 달라 같은 방향이라 쓰지 않음 | L530–537, 커밋 a67e256 |
| H-A123 | 11-04 20:00 UTC, 라운드 404 | CUB | K=29 선택기 사이 NLL 차이 | analysis_cub_selector_calibration_1104_195453_bfaa | P1 maskedkd − rollout NLL +0.123 [+0.105, +0.143] (정확도 −0.22%p 불확실); P2 maskedkd − v1 +0.167 [+0.149, +0.186] | P1 참; P2 참 | 모든 K=29 선택기 NLL > Full; 순서 v1 < rollout·trustfilt < maskedkd < random < tome | L521–528, 커밋 070e387 |
| H-A124 | 11-04 20:00 UTC, 라운드 404 | Aircraft | 같은 질문 | analysis_aircraft_selector_calibration_1104_195457_64c2 | P1 +0.122 [+0.100, +0.144]; P2 +0.185 [+0.164, +0.206] | P1 참; P2 참; "두 데이터에서 같은 방향" | tome이 확신 부족 가장 심함 | L521–528, 커밋 070e387 |
| H-A125 | 11-04 20:10 UTC, 라운드 405 | CUB | 선택기 NLL 차이가 전역 온도로 사라지는가 | analysis_cub_selector_tempscale_1104_200538_5777 | P1 보정 뒤 maskedkd − rollout +0.053 [+0.021, +0.083] (0.43 남음); P2 maskedkd − v1 +0.068 [+0.044, +0.095] | P1 참; P2 참 | tome 손실은 거의 전역 온도; CUB 보정 뒤 rollout·v1 − Full 불확실 | L512–519, 커밋 10b0384 |
| H-A126 | 11-04 20:10 UTC, 라운드 405 | Aircraft | 같은 질문 | analysis_aircraft_selector_tempscale_1104_200542_1624 | P1 +0.056 [+0.026, +0.086] (0.46 남음); P2 +0.096 [+0.067, +0.126] | P1 참; P2 참; 같은 방향 | 보정 ECE 차이는 모두 불확실 | L512–519, 커밋 10b0384 |
| H-A127 | 11-04 20:25 UTC, 라운드 406 | CUB | 보정 뒤 student 비정답 분포 KL | analysis_cub_selector_nontarget_shape_1104_201641_fa41 | P1 maskedkd − rollout +0.120 [+0.093, +0.149]; P2 maskedkd − v1 +0.152 [+0.124, +0.181] | P1 참; P2 참 | Full보다 나쁜 선택기는 maskedkd·tome·random뿐; CUB v1은 Full보다 teacher에 가까움 | L503–510, 커밋 0806796 |
| H-A128 | 11-04 20:25 UTC, 라운드 406 | Aircraft | 같은 질문 | analysis_aircraft_selector_nontarget_shape_1104_201645_aeb1 | P1 +0.132 [+0.106, +0.161]; P2 +0.127 [+0.102, +0.152] | P1 참; P2 참; 같은 방향 | tome 비정답 모양 손실 최대(+0.49) | L503–510, 커밋 0806796 |
| H-A129 | 11-04 20:35 UTC, 라운드 407 | CUB | 비정답 KL 연쇄 분해(상위 5 vs 나머지) | analysis_cub_selector_nontarget_split_1104_202759_5a49 | P1 상위 5 쪽 +0.076 [+0.051, +0.102]; P2 나머지 +0.044 [+0.037, +0.051]; 앞쪽 비율 0.64 [0.55, 0.70] | P1 참; P2 참 | teacher 상위 5 비정답 질량 이미 큼(p(H) 0.81) | L494–501, 커밋 7f65938 |
| H-A130 | 11-04 20:35 UTC, 라운드 407 | Aircraft | 같은 질문 | analysis_aircraft_selector_nontarget_split_1104_202803_57bc | P1 +0.120 [+0.094, +0.147]; P2 +0.011 [+0.009, +0.014]; 비율 0.91 [0.89, 0.93] | P1 참; P2 참; "주로 혼동 상위 클래스" | p(H) 0.91; 비율은 teacher 분포 쏠림 반영 | L494–501, 커밋 7f65938 |
| H-A131 | 11-04 20:50 UTC, 라운드 408 | CUB | 이미지별 student 차이 ↔ 신호 차이 연결 | analysis_cub_signal_student_nt_link_1104_204037_8967 | P1 Spearman +0.21 [+0.13, +0.29]; P2 비정답 KL maskedkd − rollout +0.496 [+0.408, +0.591] | P1 참; P2 참 | 상관 약함(ρ ≈ 0.2); rollout 재측정 정확도가 metrics와 한 장 다름(bf16 경로) | L485–492, 커밋 8ab13d8 |
| H-A132 | 11-04 20:50 UTC, 라운드 408 | Aircraft | 같은 질문 | analysis_aircraft_signal_student_nt_link_1104_204042_2c89 | P1 +0.24 [+0.16, +0.31]; P2 +0.479 [+0.376, +0.580] | P1 참; P2 참; 같은 방향 | 신호 차이는 student 차이의 약 4배 | L485–492, 커밋 8ab13d8 |
| H-A133 | 11-04 21:00 UTC, 라운드 409 | CUB | 같은 연결을 학습 view에서 | analysis_cub_signal_student_nt_link_aug_1104_205213_9fce | P1 ρ +0.17 [+0.09, +0.25]; P2 dG_aug +0.283 [+0.205, +0.363]; ρ_aug − ρ_clean −0.04 [−0.14, +0.06] | P1 참; P2 참 | view 차이는 약한 ρ의 원인 아님 | L476–483, 커밋 95106a3 |
| H-A134 | 11-04 21:00 UTC, 라운드 409 | Aircraft | 같은 질문 | analysis_aircraft_signal_student_nt_link_aug_1104_205219_2cf0 | P1 +0.26 [+0.18, +0.33]; P2 +0.427 [+0.339, +0.519]; ρ 차이 +0.02 [−0.08, +0.11] | P1 참; P2 참; 같은 방향 | 기록 없음 | L476–483, 커밋 95106a3 |
| H-A135 | 11-04 21:05 UTC, 라운드 410 | CUB | 같은 연결을 e25·e50 스냅샷에서 | analysis_cub_signal_student_nt_link_snap_1104_210244_7fef | P1 ρ +0.22 [+0.14, +0.31]; P2 dG_25 +0.41, dG_50 +0.33; ρ_mid − ρ_final +0.01 [−0.03, +0.06] | P1 참; P2 참 | 신호 차이는 e25에 이미 대부분; maskedkd 가린 teacher 정확도 62.4 → 57.3, rollout 약 70 | L467–474, 커밋 17ef32c |
| H-A136 | 11-04 21:05 UTC, 라운드 410 | Aircraft | 같은 질문 | analysis_aircraft_signal_student_nt_link_snap_1104_210249_790b | P1 +0.25 [+0.17, +0.32]; P2 +0.38·+0.38; ρ 차이 +0.01 [−0.04, +0.05] | P1 참; P2 참; 같은 방향 | 비정답 모양 연결 줄(H-A127~136) 닫음 | L467–474, 커밋 17ef32c |
| H-A137 | 11-04 21:20 UTC, 라운드 411 | CUB | attention 집중 기전 | analysis_cub_mask_attn_concentration_snap_1104_211320_77d5 | P2 집중도 +0.008 [+0.006, +0.010]; P1 ρ +0.12 [+0.04, +0.20] | P1 참; P2 참 | 집중도는 e50이 최고, e50 → final엔 조금 내려감(시점 어긋남) | L458–465, 커밋 bc497bd |
| H-A138 | 11-04 21:20 UTC, 라운드 411 | Aircraft | 같은 질문 | analysis_aircraft_mask_attn_concentration_snap_1104_211324_aabb | P2 −0.0095 [−0.011, −0.008] (seed t ∋ 0); P1 −0.05 [−0.13, +0.02] | P2 반대; P1 불확실; "같은 방향" 아님 | 집중 기전 지지 안 됨; 공통: maskedkd KL e25 → final +0.13·+0.17, Jaccard maskedkd 0.52~0.59 vs rollout 0.78~0.80 | L458–465, 커밋 bc497bd |
| H-A139 | 11-04 21:35 UTC, 라운드 412 | CUB | 선택 집합 변화(churn) ↔ dG | analysis_cub_mask_keep_churn_snap_1104_212422_cdaf | P1 ρ +0.12 [+0.04, +0.20]; P2 부분 ρ +0.11 [+0.03, +0.19] | P1 참; P2 참 | 상관 약함; churn 상위 삼분위 dG 0.26 vs 하위 0.02 | L449–456, 커밋 3a164e7 |
| H-A140 | 11-04 21:35 UTC, 라운드 412 | Aircraft | 같은 질문 | analysis_aircraft_mask_keep_churn_snap_1104_212427_8640 | P1 +0.10 [+0.02, +0.17]; P2 +0.13 [+0.05, +0.20] | P1 참; P2 참; 같은 방향 | 집합 변화는 e25 → e50이 더 커서 시점 불일치 | L449–456, 커밋 3a164e7 |
| H-A141 | 11-04 21:45 UTC, 라운드 413 | CUB | 버린−넣은 patch의 teacher rollout 순위 차이 d | analysis_cub_mask_churn_teacher_rank_snap_1104_213521_fe7b | P1 d +0.040 [+0.027, +0.052]; P2 ρ(d, dG) +0.28 [+0.20, +0.35] | P1 참; P2 참 | maskedkd는 학습 후반 teacher가 높게 보는 patch를 버림; rollout d ≤ 0 | L440–447, 커밋 3713448 |
| H-A142 | 11-04 21:45 UTC, 라운드 413 | Aircraft | 같은 질문 | analysis_aircraft_mask_churn_teacher_rank_snap_1104_213525_29b4 | P1 +0.099 [+0.084, +0.113]; P2 +0.26 [+0.19, +0.32] | P1 참; P2 참; 같은 방향 | seed 3 d −0.06이라 seed 수준 확인 안 됨 | L440–447, 커밋 3713448 |
| H-A143 | 11-04 21:55 UTC, 라운드 414 | CUB | H-A141을 학습 view에서 | analysis_cub_mask_churn_teacher_rank_aug_1104_214633_4c99 | P1 d +0.011 [+0.001, +0.022]; P2 +0.30 [+0.22, +0.37] | P1 참; P2 참 | 학습 view maskedkd 가린 teacher 정확도 50.7 → 48.6 | L431–438, 커밋 dc0d8f9 |
| H-A144 | 11-04 21:55 UTC, 라운드 414 | Aircraft | 같은 질문 | analysis_aircraft_mask_churn_teacher_rank_aug_1104_214637_ac22 | P1 +0.086 [+0.074, +0.098]; P2 +0.30 [+0.23, +0.36] | P1 참; P2 참; 같은 방향 | 39.0 → 36.0; seed 3 다시 반대 | L431–438, 커밋 dc0d8f9 |
| H-A145 | 11-04 22:10 UTC, 라운드 415 | cub_lt (CUB에 teacher_topk final 없음) | maskedkd − teacher_topk 신호·student 연결 | analysis_cub_lt_signal_student_nt_link_ttopk_1104_215908_9f20 | P1 ρ(dS, dG) +0.14 [+0.06, +0.22]; P2 dG −0.195 [−0.316, −0.078] | P1 참; P2 반대(상한 < 0) | cub_lt에서는 teacher_topk가 비정답 모양 더 잃음; student rollout 집합이 teacher top-29보다 신호를 더 지킴(dG −0.62) | L422–429, 커밋 754982b |
| H-A146 | 11-04 22:10 UTC, 라운드 415 | Aircraft | 같은 질문 | analysis_aircraft_signal_student_nt_link_ttopk_1104_215913_f206 | P1 +0.20 [+0.13, +0.27]; P2 +0.196 [+0.089, +0.307] | P1 참; P2 참; P2는 데이터 사이 갈림 | dG −0.28; dS는 작음(−0.010) | L422–429, 커밋 754982b |
| H-A147 | 11-04 22:20 UTC, 라운드 416 | cub_lt | teacher top-29 충실도가 낮은 이유: 집합 모양 | analysis_cub_lt_ttopk_set_shape_1104_221107_7f75 | P1 dSpread −1.70 [−1.79, −1.61]; P2 ρ −0.14 [−0.22, −0.06] | 같은 방향이나 예측(뭉침)과 반대 | teacher 상위 29는 더 흩어짐(성분 8.5 vs 4.5), 지도 더 평평(질량 0.23 vs 0.27) | L413–420, 커밋 8f1dac5 |
| H-A148 | 11-04 22:20 UTC, 라운드 416 | Aircraft | 같은 질문 | analysis_aircraft_ttopk_set_shape_1104_221111_a111 | P1 −0.81 [−0.88, −0.76]; P2 −0.09 [−0.17, −0.02] | 같은 방향; 예측 둘 다 틀림 | 성분 5.5 vs 2.9; 질량 0.25 vs 0.35 | L413–420, 커밋 8f1dac5 |
| H-A149 | 11-04 22:30 UTC, 라운드 417 | cub_lt | teacher 전용 patch가 sink인가; 집합 차이 ↔ dG | analysis_cub_lt_ttopk_sink_diff_1104_222123_3ad5 | P1 −0.015 [−0.032, +0.003]; P2 부분 ρ +0.28 [+0.20, +0.35] | P1 불확실; P2 참 | sink 기전 지지 안 됨 | L404–411, 커밋 034abdd |
| H-A150 | 11-04 22:30 UTC, 라운드 417 | Aircraft | 같은 질문 | analysis_aircraft_ttopk_sink_diff_1104_222128_cdca | P1 −0.040 [−0.055, −0.024]; P2 +0.11 [+0.03, +0.18] | P1 음수(같은 방향 아님); P2 같은 방향 | spread 통제해도 연결 유지(+0.14 → +0.11) | L404–411, 커밋 034abdd |
| H-A151 | 11-04 22:35 UTC, 라운드 418 | cub_lt | 차이 patch 하나씩의 기여(add-one) | analysis_cub_lt_ttopk_addone_1104_223206_71fc | P1 dM +0.048 [+0.028, +0.069]; P2 ρ(dM, dG) +0.55 [+0.48, +0.62] | P1 참; P2 참 | teacher 집합 손실은 patch 몫의 합에 가까움; rollout 점수는 patch 가치 예측 못 함(ρ ≈ 0) | L395–402, 커밋 6e61024 |
| H-A152 | 11-04 22:35 UTC, 라운드 418 | Aircraft | 같은 질문 | analysis_aircraft_ttopk_addone_1104_223210_648f | P1 +0.042 [+0.023, +0.060]; P2 +0.65 [+0.59, +0.70] | P1 참; P2 참; 같은 방향 | \|D\| × dM 0.37 vs dG 0.28 | L395–402, 커밋 6e61024 |
| H-A153 | 11-04 22:50 UTC, 라운드 419 | cub_lt | patch 가치를 nov_T·adj로 설명 | analysis_cub_lt_ttopk_addone_why_1104_224331_4fdc | P1 ρ(nov_T, G) −0.029 [−0.051, −0.008]; P2 ρ(adj, G) −0.032 [−0.052, −0.012] | P1 상한 < 0; P2 상한 < 0 | \|ρ\| < 0.06로 아주 작음; patch 성질은 거의 설명 못 함 | L386–393, 커밋 c54ee34 |
| H-A154 | 11-04 22:50 UTC, 라운드 419 | Aircraft | 같은 질문 | analysis_aircraft_ttopk_addone_why_1104_224335_8339 | P1 −0.021 [−0.043, +0.001]; P2 −0.045 [−0.065, −0.025] | P1 불확실(데이터 갈림); P2 같은 방향 | adj D_T 0.59 vs D_R 1.17 | L386–393, 커밋 c54ee34 |
| H-A155 | 11-04 23:00 UTC, 라운드 420 | cub_lt | 이미지 단위 conf_T·mass_T ↔ dG | analysis_cub_lt_ttopk_image_why_1104_225439_be14 | P1 ρ(conf_T, dG) −0.016 [−0.100, +0.062]; P2 ρ(mass_T, dG) −0.175 [−0.257, −0.100] | P1 불확실; P2 상한 < 0 | 평평한 teacher 지도일수록 더 잃음; \|ρ\| ≤ 0.18; T29/R29 줄기 멈춤 | L377–384, 커밋 "라운드 420 첫 커밋"(해시 기록 없음) |
| H-A156 | 11-04 23:00 UTC, 라운드 420 | Aircraft | 같은 질문 | analysis_aircraft_ttopk_image_why_1104_225443_04dc | P1 −0.043 [−0.116, +0.031]; P2 −0.083 [−0.160, −0.012] | P1 불확실; P2 같은 방향 | 확신 통제 뒤 −0.178·−0.081 | L377–384, 커밋 "라운드 420 첫 커밋" |
| H-A157 | 11-04 23:10 UTC, 라운드 421 | Aircraft (21 run) | run 수준 충실도 ↔ 정확도 | analysis_aircraft_runlevel_fidelity_1104_230650_162b | P1 Spearman −0.739 (p_lower 0.0001); P2 arm 평균 −0.893 (p 0.0066); random 제외 −0.624 (p 0.003) | 성립("충실도가 run(arm) 정확도 순위를 따른다(분석, 인과 아님)") | 상위 넷(lateroll·v1·rollout·trustfilt) 정확도 차 1.5%p 안 → 상위 순서 근거 아님 | L369–375, 커밋 f689c6e |
| H-A158 | 11-04 23:20 UTC, 라운드 422 | CUB (18 run) | 같은 질문 | analysis_cub_runlevel_fidelity_1104_231615_11b3 | P1 −0.734 (p_lower 0.0006); P2 −0.886 (p 0.019); random 제외 −0.539 (p 0.022) | 성립(같은 문구) | 예외: trustfilt KL 1.15인데 정확도 80.89 > rollout(0.74 / 80.44) | L361–367, 커밋 17f95da |
| H-A159 | 11-04 23:35 UTC, 라운드 423 | CUB·Aircraft | trustfilt KL 순서 어김이 온도 때문인가 | analysis_cub_filter_temp_1104_232744_95d3; analysis_aircraft_filter_temp_1104_232748_7aff | 보정 KL trustfilt − lateroll CUB +0.519 [+0.440, +0.598], Aircraft +0.237 [+0.198, +0.275] (99%·95% 남음) | "온도 하나로 설명되지 않는다(모양 손실이 남는다)" | τ* 1.0–1.2(예측 τ* < 1 틀림); 필터가 lateroll top-29의 38%·23% 지움 | L353–359, 커밋 "이번 라운드 앞쪽"(해시 기록 없음) |
| H-A160 | 11-04 23:50 UTC, 라운드 424 | CUB·Aircraft | 필터 손실의 TCKD/NCKD 분해 | analysis_cub_filter_dkd_1104_233853_052e; analysis_aircraft_filter_dkd_1104_233857_ee17 | TCKD CUB +0.411 [+0.353, +0.470], Aircraft +0.176 [+0.161, +0.191]; wNCKD +0.115 [+0.082, +0.148], +0.073 [+0.048, +0.098]; TCKD 몫 0.78·0.71 | "추가 손실의 절반 이상은 정답 확률이다" | p_true 0.53 vs 0.64인데 run 정확도는 rollout보다 높음 → 이 범위 정답 확률 차는 정확도를 크게 정하지 않음 | L345–351, 커밋 35c67fc |
| H-A161 | 11-05 00:00 UTC, 라운드 425 | CUB·Aircraft | 이미지 단위 연결(trustfilt − lateroll) | analysis_cub_filter_image_link_1104_235031_948b; analysis_aircraft_filter_image_link_1104_235036_2084 | C: CUB +1.44 [−2.04, +5.10]%p, Aircraft +3.18 [−0.40, +6.84]%p | "이미지 단위 연결은 불확실하다" | 더 만든 오답은 쉬운 이미지에 몰림; trustfilt 충실도 줄기(H-A158~161) 닫음 | L337–343, 커밋 f36e006 |
| H-A162 | 11-05 00:10 UTC, 라운드 426 | CUB·Aircraft | 이미지 단위 연결(maskedkd − lateroll) | analysis_cub_mkd_image_link_1105_000057_51c6; analysis_aircraft_mkd_image_link_1105_000102_96a3 | C: CUB +1.80 [−1.03, +4.80]%p, Aircraft +1.95 [−0.96, +4.89]%p | "이 짝에서도 이미지 단위 연결은 불확실하다" | 가린 teacher 오답 +14.1·12.8%p인데 student 오답 차 1.2·1.0%p | L329–335, 커밋 aa2a8d2 |
| H-A163 | 11-05 00:20 UTC, 라운드 427 | cub_lt | tail 이미지 단위 연결(maskedkd − lateroll) | analysis_cub_lt_mkd_tail_image_link_1105_001406_46a5 | tail C +11.38 [+5.43, +18.04]%p (세 seed 양수); head C +0.53 [−3.67, +4.50] | 성립(tail에서는 연결 있음) | 예측 P1(CI ∋ 0)·Pearson < 0.15 틀림; 데이터 적은 tail에서 틀린 신호가 student 오답으로 옮겨짐 | L321–327, 커밋 0556fa4 |
| H-A164 | 11-05 00:30 UTC, 라운드 428 | cub_lt | 같은 tail 대비를 trustfilt − lateroll 짝에서 | analysis_cub_lt_filter_tail_image_link_1105_002427_58e7 | tail C +0.04 [−5.63, +5.49]%p; seed별 +1.76, +0.97, −6.94; tail dT +14.33, dS +2.44 | 불확실 | H-A163 연결은 maskedkd 짝 특유로 보임; "공통 원인" 읽기(시험 안 함) | L313–319, 커밋 4430b40 |
| H-A165 | 11-05 00:40 UTC, 라운드 429 | cub_lt | frozen 규칙 tail 연결(공통 원인 시험) | analysis_cub_lt_frozen_tail_image_link_1105_003415_1fa2 | C_frozen +3.95 [−2.46, +10.31]%p; C_maskedkd − C_frozen +7.44 [+0.28, +15.06]; frozen seed t +3.38 [+1.03, +5.73] | 불확실("공통 원인 읽기를 지지한다고 말할 수 없다") | step-0 student가 API에 없어 frozen run final student 사용(한계) | L304–311, 커밋 b2a6d38 |
| H-A166 | 11-05 00:50 UTC, 라운드 430 | cub_lt | e25 → final tail C 변화 | analysis_cub_lt_e25_tail_image_link_1105_004401_099d | C_maskedkd final − e25 +7.65 [−0.51, +15.82]%p; 간격 변화 +11.80 [+2.94, +20.88] | 불확실 | e25 tail 정확도 12~19%로 바닥 효과; 예측 "e25 간격 > 0" 틀림 | L296–302, 커밋 58b64ce |
| H-A167 | 11-05 01:00 UTC, 라운드 431 | cub_lt | e50 → final (결과 뒤 epoch 변경이라 별도 기록) | analysis_cub_lt_e50_tail_image_link_1105_005507_789c (첫 제출 …_005314_789c 실패) | C final − e50 +7.68 [−1.14, +16.79]%p; 간격 변화 +10.82 [+1.63, +20.24] | 불확실("이 줄기를 닫는다") | 첫 제출 --dataset 누락(val_groups None); cub_lt tail 연결 줄기(H-A163~167) 닫음 | L287–294, 커밋 76d2dba |
| H-A168 | 11-05 01:10 UTC, 라운드 432 | Waterbirds | group 2 이미지 단위 연결(maskedkd − lateroll) | analysis_wb_mkd_group_image_link_1105_010444_b6a5 | group 2 C +10.67 [−1.40, +23.65]%p; dT +30.33, dS +25.31%p; group 3 +7.14 [+1.67, +13.93]; 전체 +11.43 [+7.44, +15.72] | 불확실 | G0(어려운 이미지)에서도 손실 +20.5%p라 대비가 흐려짐 | L279–285, 커밋 d0947b0 |
| H-A169 | 11-05 01:20 UTC, 라운드 433 | Waterbirds | group 2 연결(trustfilt − lateroll) | analysis_wb_filter_group_image_link_1105_011405_8536 | C −0.46 [−11.47, +9.64]%p; dT −6.52, dS −8.77%p | 불확실 | 이득이 그룹 전체에 퍼짐(−7~−13%p); 이미지 단위 연결 줄기 닫음 | L271–277, 커밋 e342abb |
| H-A170 | 11-05 01:35 UTC, 라운드 434 | Waterbirds | run 수준 충실도 ↔ WGA·정확도 | analysis_wb_runlevel_fidelity_1105_012428_a188 | P1 ρ(KL, WGA) +0.135; P2 ρ(KL, acc) −0.474 (p 0.027); maskedkd 제외 −0.382 (p 0.073); group 2 KL–WGA −0.525 (p 0.016) | P1 불확실; P2 성립 | "정확도와의 연결은 maskedkd 하나가 만든다"; trustfilt group 2 KL 0.432 최저, WGA 72.7 최고 | L263–269, 커밋 1d9c1e0 |
| H-A171 | 11-05 01:45 UTC, 라운드 435 | cub_lt | run 수준 충실도 | analysis_cub_lt_runlevel_fidelity_1105_013350_a195 | P1 ρ(KL, acc) −0.558 (p_lower 0.009); P2 ρ(KL, tail) −0.618 (p_lower 0.004); maskedkd 제외 −0.529·−0.575 | 성립 | trustfilt KL ≈ maskedkd인데 정확도 높음(어긋남, 세 무대 공통) | L255–261, 커밋 cef045f |
| H-A172 | 11-05 01:55 UTC, 라운드 436 | cub_lt | 어긋남을 KL 분포 모양(중앙값)으로 | analysis_cub_lt_kl_shape_1105_014250_de8e | P1 중앙값 KL −0.123 [−0.410, +0.164]; P2 ρ −0.690 (p_lower 0.001); trustfilt − lateroll 중앙값 +0.213 [+0.199, +0.227] | 불확실 | 모양으로 설명할 근거 없음; 어긋남 열린 채 | L247–253, 커밋 df4458e |
| H-A173 | 11-05 02:05 UTC, 라운드 437 | cub_lt | 학습 crop+flip 시야 KL | analysis_cub_lt_aug_kl_1105_015210_1495 | P1 −0.187 [−0.375, +0.001] (세 seed 음수); P2 ρ −0.721 (p_lower 0.0005) | 불확실 | 시야로 설명할 근거 없음; trustfilt KL > lateroll(+0.356); H-A171~173 닫음 | L239–245, 커밋 81ab404 |
| H-A174 | 11-05 02:10 UTC, 라운드 438 | cub_lt | TCKD·wNCKD 분해 | analysis_cub_lt_filter_dkd_1105_020133_58c9 | P1 TCKD −0.002 [−0.146, +0.142]; P2 wNCKD −0.003 [−0.014, +0.008]; tail TCKD +0.207 [+0.010, +0.404] | 불확실 | 성분 분해로도 설명 못 함; tail에서는 trustfilt가 더 먼데 tail 정확도 3.3 높음 | L231–237, 커밋 629db83 |
| H-A175 | 11-05 02:25 UTC, 라운드 439 | cub_lt | e25·e50 스냅샷 KL | analysis_cub_lt_filter_snapshot_kl_1105_021056_b5e3 | P1 e25 +0.060 [−0.066, +0.187]; P2 e50 +0.107 [−0.004, +0.219]; tail +0.230 [+0.104, +0.356] | 불확실 | 학습 중 스냅샷으로도 설명 못 함; student 학습 동역학은 시험 안 함 | L223–229, 커밋 5b11e36 |
| H-A176 | 11-05 02:35 UTC, 라운드 440 | cub_lt | 학습된 student의 full teacher 근접도 | analysis_cub_lt_student_closeness_1105_022034_33ab | P1 −0.074 [−0.099, −0.049]; P2 tail −0.064 [−0.120, −0.007]; full − lateroll −0.004 [−0.020, +0.013] | 성립(trustfilt student가 더 가까움) | 정확도 우위의 재진술에 가까움(18 run ρ −0.83); 이유 모름; H-A171~176 닫음 | L215–221, 커밋 328a580 |
| H-A177 | 11-05 02:45 UTC, 라운드 441 | Aircraft | 정확도 같은 데서 근접도(65.57 vs 65.29) | analysis_aircraft_student_closeness_1105_022942_c05d | P1 −0.144 [−0.196, −0.093]; P2 wNCKD −0.043 [−0.061, −0.025]; ce − maskedkd −0.150 [−0.234, −0.066] | 성립(재진술만은 아님) | 근접도는 진단값, 정확도 차로 이어지지 않음 | L207–213, 커밋 b4a084b |
| H-A178 | 11-05 02:55 UTC, 라운드 442 | Waterbirds | group 2 근접도(trustfilt − full) | analysis_wb_student_closeness_1105_024018_47b0 | P1 +0.036 [+0.029, +0.043] (이미지 bootstrap [−0.004, +0.074]); P2 trustfilt − maskedkd −0.157 [−0.210, −0.103] | P1 성립("WGA 이득은 teacher 모방이 아니다") | teacher group 2 정확도 64.7%; 근접도 줄기 닫음 | L199–205, 커밋 b078a95 |
| H-A179 | 11-05 03:05 UTC, 라운드 443 | Waterbirds | teacher 오답 구제·해침 | analysis_wb_teacher_error_rescue_1105_025031_4d23 | P1 구제 +5.91 [−3.70, +15.51]%p; P2 해침 +9.08 [+8.74, +9.42]%p; Spearman −0.664 | P1 불확실 | 신호 쪽 설명 근거 없음; teacher 오답 줄기 닫음 | L191–197, 커밋 7dc8eb5 |
| H-A180 | 11-05 03:10 UTC, 라운드 444 | Caltech-256 | 가린 teacher 충실도 순서 | analysis_caltech_mask_fidelity_1105_025943_3e04 | P1 lateroll − maskedkd KL −1.14 [−1.24, −1.05]; P2 trustfilt − maskedkd −0.45 [−0.55, −0.34]; 가린 teacher 정확도 54.5/42.7/35.9/32.8 | 성립(1단계와 같은 방향) | 신호 쪽 기술이지 정확도 주장 아님(seed 1 student) | L183–189, 커밋 227086c |
| H-A181 | 11-05 03:20 UTC, 라운드 445 | Caltech-256 | 학습 시야 충실도 | analysis_caltech_aug_fidelity_1105_030940_4124 | P1 −1.013 [−1.080, −0.946]; P2 −0.562 [−0.642, −0.484]; K=98 aug 정확도 차 +1.50 [+0.84, +2.19] | 성립 | teacher_topk − maskedkd 부호 반전(+0.18 → −0.16) | L175–181, 커밋 b174455 |
| H-A182 | 11-05 03:35 UTC, 라운드 446 | Caltech-256 | K 곡선·무작위 대조 | analysis_caltech_kcurve_fidelity_1105_032022_dd15 | P1 K=12 −0.503 [−0.595, −0.419]; P2 K=49 −0.487 [−0.549, −0.426]; P3 random − maskedkd −0.093 [−0.192, +0.006] | P1·P2 성립; P3 불확실 | 간격 K 12/29/49/98 = −0.50/−1.14/−0.49/−0.05 | L167–173, 커밋 a51aac5 |
| H-A183 | 11-05 03:45 UTC, 라운드 447 | Caltech-256 | 이미지별 충실도 ↔ student 차이 | analysis_caltech_fidelity_student_gap_1105_032955_9b59 | P1 +0.071 [+0.027, +0.111]; P2 −0.032 [−0.079, +0.013] | P2 "난이도 대조와 구분되지 않는다" | 게이트의 좁은 FAIL(MaskedKD@98 83.81 vs Full 84.35)을 설명 못 함 | L159–165, 커밋 42f9cea |
| H-A184 | 11-05 03:45 UTC, 라운드 448 | Caltech-256 | DKD 분해 | analysis_caltech_filter_dkd_1105_033847_67f1 | TCKD −1.094 [−1.184, −1.003]; wNCKD −0.050 [−0.068, −0.030]; TCKD 몫 0.957 | 성립(lateroll이 덜 잃음) | 손실은 거의 정답 확률 쪽(p_true 0.30 vs 0.46) | L151–157, 커밋 ef98411 |
| H-A185 | 11-05 03:55 UTC, 라운드 449 | Caltech-256 | 스냅샷 e5·e10·final | analysis_caltech_snapshot_fidelity_1105_034847_3135 | P1 e5 −1.438 [−1.532, −1.349]; P2 final − e5 +0.294 [+0.200, +0.383] | P1 성립; P2 예측 틀림 | 간격은 학습하며 줄어듦(maskedkd 규칙이 나아짐) | L143–149, 커밋 ed12bd4 |
| H-A186 | 11-05 04:05 UTC, 라운드 450 | Caltech-256 | sink 설명 | analysis_caltech_sink_gap_1105_035910_bf90 | P1 sink 비율 +0.369 [+0.360, +0.377]; P2 closure 0.652 [0.594, 0.711] | 성립 | 선택기 만들지 않음(H-C11, 새 선택기 금지) | L135–141, 커밋 ffd0152 |
| H-A187 | 11-05 04:15 UTC, 라운드 451 | Caltech-256 | 고정 center 대조 | analysis_caltech_center_fidelity_1105_040932_ef9f | P1 lateroll − center +0.138 [+0.037, +0.234]; P2 +0.060 [+0.055, +0.065] | P1 예측 반대(center가 더 보존) | clean 시야 위치 사전 강함; center는 선택기로 안 씀(사람 10-31 17:30) | L127–133, 커밋 67299d7 |
| H-A188 | 11-05 04:25 UTC, 라운드 452 | Caltech-256 | center를 학습 시야에서 | analysis_caltech_center_aug_fidelity_1105_041900_ccc4 | P1 −0.281 [−0.367, −0.193]; P2 −0.419 [−0.510, −0.324] | 성립(학습 시야에선 lateroll이 더 보존) | H-A187 center 우위는 clean 가운데 시야 효과 | L119–125, 커밋 806aa0f |
| H-A189 | 11-05 04:40 UTC, 라운드 453 | Caltech-256 | sink를 학습 시야에서 | analysis_caltech_sink_aug_gap_1105_042900_b9e3 | P1 +0.359 [+0.352, +0.365]; P2 closure 0.547 [0.501, 0.596] | 성립(P2 겨우) | sink 회피가 가장 큰 단일 몫 | L111–117, 커밋 9a01d70 |
| H-A190 | 11-05 04:45 UTC, 라운드 454 | Caltech-256 | 남은 간격: 블록 깊이 vs 곱 | analysis_caltech_sink_residual_depth_1105_043830_4d02 | P1 −0.245 [−0.290, −0.198]; P2 closure 0.533 [0.452, 0.614] | P1 성립; P2 불확실 | 간격 1.01 = sink 0.55 + 앞 블록 0.24 + 곱 0.21 | L103–109, 커밋 d190d21 |
| H-A191 | 11-05 04:58 UTC, 라운드 455 | Caltech-256 | rollout 잔차 항등 | analysis_caltech_rollout_identity_1105_045014_2410 | P1 rawprod − lateroll +0.155 [+0.117, +0.194]; P2 avgall − avgnosink +0.014 [−0.027, +0.058] | P1 성립; P2 불확실 | 0.214 중 순수 곱 0.06, 잔차 항등 0.15 | L95–101, 커밋 3985529 |
| H-A192 | 11-05 05:10 UTC, 라운드 456 | Caltech-256 | iso-KL 토큰 예산(FLOPs 단위) | analysis_caltech_isokl_budget_1105_050046_496d | P1 maskedkd@49 − lateroll@29 −0.774 [−0.833, −0.714]; P2 @69 −1.539 [−1.602, −1.478]; iso-KL 38.9 [38.3, 39.7] (1.34배) | 성립(N개면 더 보존) | KL 간격 1.01은 teacher 토큰 약 10개 가치; P1 예측 반대 | L87–93, 커밋 f145394 |
| H-A193 | 11-05 05:22 UTC, 라운드 457 | Caltech-256 | 이미지별 질량 문턱 예산 배분 | analysis_caltech_mass_alloc_1105_051227_a85a | P1 mass − uniform +0.008 [−0.034, +0.049]; P2 mass − shuffle −0.119 [−0.166, −0.067] | P1 불확실; P2 성립 | 정보 이득(−0.12) ≈ 볼록성 손해(+0.13); "고정 K가 맞는 기본값" | L79–85, 커밋 93fde47 |
| H-A194 | 11-05 05:45 제출(라운드 458), 06:05 판정(라운드 459) | Caltech-256 | 수축 질량 배분(λ 격자 0.25·0.5·0.75·1.0) | analysis_caltech_mass_shrink_1105_052938_a01c | P1 mass0.5 − uniform −0.033 [−0.057, −0.008]; P2 mass0.5 − mass1.0 −0.041 [−0.067, −0.012] | 성립(Caltech) | P1 예측 "CI ∋ 0" 틀림; CUB 재현 실패(H-A195) | L66–68, L73–77, 커밋 b3280ef |
| H-A195 | 11-05 06:05 UTC, 라운드 459 | CUB | H-A194 재현(λ 재조정 없음) | analysis_cub_mass_shrink_1105_055717_e964 | P1 −0.007 [−0.040, +0.029]; P2 −0.131 [−0.177, −0.089] | P1 불확실(재현 안 됨); P2 성립 | 수축 안 한 배분이 고정 K보다 +0.125 나쁨; H-A193~195 갈래 닫음 | L69–70, 커밋 c351f8a |
| H-A196 | 11-05 06:20 UTC, 라운드 460 | CUB | H-A192 iso-KL 재현 | analysis_cub_isokl_budget_1105_061104_7aeb | P1 −0.172 [−0.237, −0.106]; P2 −0.541 [−0.604, −0.479]; iso-KL 44.5 [42.7, 46.3] (1.54배) | 성립("CUB에서 재현된다") | 비율은 K가 클수록 줄어듦 | L60–64, 커밋 02fe439 |
| H-A197 | 11-05 06:35 UTC, 라운드 461 | Aircraft | 세 번째 데이터 iso-KL | analysis_aircraft_isokl_budget_1105_062032_1564 | P1 −0.064 [−0.149, +0.024]; P2 −0.622 [−0.703, −0.544]; iso-KL 47.5 [45.6, 49.7] (1.64배); 학습 정확도 +0.67 [−1.64, +2.98] | P1 불확실; P2 성립 | 세 데이터 비율 1.34/1.54/1.64배 | L54–58, 커밋 a4d38dd |
| H-A198 | 11-05 06:45 UTC, 라운드 462 | Waterbirds | 그룹별 iso-KL 예산 | analysis_wb_isokl_group_budget_1105_063238_cf23 (첫 제출 …_063034_c1a0 KeyError) | P1 B_2 − B_3 +16.7 [+4.5, +45.9]; P2 B_1 − B_0 +11.7 [+6.7, +16.6] | 성립(소수 그룹에서 토큰이 더 듦) | full teacher도 group 2 aug에서 56.4%; nosink P1 불확실 | L48–52, 커밋 e767f6d(수정 f6e0ac2) |
| H-A199 | 11-05 06:50 UTC, 라운드 463 | cub_lt | tail vs head 예산 | analysis_cub_lt_isokl_tail_budget_1105_064202_14f2 | P1 B_tail − B_head −1.56 [−4.96, +2.35] | 불확실 | H-A198 그룹 차이가 tail로 옮겨지지 않음; tail 손실(+5.78)은 예산 차로 설명 안 됨 | L42–46, 커밋 5bda0ee |
| H-A200 | 11-05 06:58 UTC, 라운드 464 | Waterbirds | 학습 중 예산 간격 성장 | analysis_wb_isokl_group_snapshots_1105_065201_d016 | P1 mk29 final − e25 −5.07 [−10.53, +0.71]; P2 full −2.14 [−7.96, +3.01] | 불확실 | 붕괴(39.9%)·간격(19.4개)은 e25에 이미 있음 | L36–40, 커밋 d2eabdb |
| H-A201 | 11-05 07:15 UTC, 라운드 465 | Waterbirds | online vs frozen 예산 직접 비교 | analysis_wb_isokl_frozen_online_1105_070513_3a69 | P1 +5.82 [−1.75, +12.97]; P2 e25 +4.33 [−4.81, +17.93] | 불확실 | 고리는 같은 K 절대 충실도에서 보임(group 2 KL 0.95 vs 0.63; 가린 teacher 19.0% vs 36.2%) | L30–34, 커밋 250ccaf |
| H-A202 | 11-05 07:25 UTC, 라운드 466 | CUB | teacher rollout 점수의 여유(headroom) | analysis_cub_isokl_teacher_headroom_1105_072030_8f71 | P1 KL_tview@20 − KL_lateroll@29 +1.837 [+1.698, +1.970]; P2 tcache@29 − lateroll@29 +0.792 [+0.682, +0.907] | P1 등록 문구 "20개로는 못 미친다"; P2 성립 | 전제 "teacher rollout = 상한"이 틀림(tview 1.818 vs 0.858); 점수 출처·블록 범위 섞임 | L24–28, 커밋 134a06d |
| H-A203 | 11-05 07:35 UTC, 라운드 467 | CUB | 블록 범위 혼동 분리 | analysis_cub_isokl_teacher_blockrange_1105_073039_d27c | P1 KL_tlate@29 − KL_lateroll@29 +0.099 [+0.053, +0.150]; P2 tlate − tview −0.862 [−0.972, −0.749] | 성립(둘 다) | H-A202 간격의 약 90%는 블록 범위 탓; P1 예측 틀림 | L18–22, 커밋 b3c682a |
| H-A204 | 11-05 07:45 UTC, 라운드 468 | CUB | student lateroll 우위가 KD 학습 때문인가 | analysis_cub_isokl_student_kdsource_1105_074004_0866 | P1 ce − full lateroll@29 +0.004 [−0.032, +0.041]; P2 ce lateroll − tlate −0.096 [−0.148, −0.045] | P1 불확실; P2 성립("KD 학습 없이도 있다") | 예산 ce 29.1, e25 30.7, tlate 31.6, maskedkd 42.9~44.5 | L12–16, 커밋 065613b |

언급만: H-A33(Caltech held-out 제출 보류, L257); H-A102(cub_lt tail logit/NCM, L628·637·639); H-A100(L638); H-A97·H-A95(L588–589); H-A96(L626); H-A14, H-A77, H-A77~80, H-A62·H-A71, H-A78, H-A8·H-A9, H-A42, H-A53, H-A51·52, H-A85, H-A40~55, H-A64·82·91, H-A93·98·99, H-A101, H-A2, H-A27; H-C2b, H-C10, H-C11, H-C20·W23, H-C4·H-C8, H-C1a·C2a~c, H-C5·C6, H-C14·15(모두 겹침 확인·근거로만 인용).

###### 이 범위의 하네스·도구 변경/추가
- H-A198 기록 단계 수정: api.runs()에 그룹별 정확도가 없어 KeyError → 기록 항목을 val_acc·WGA로 고쳐 커밋 f6e0ac2 (L51).
- H-A167 첫 제출에서 `--dataset cub_lt` 누락으로 val_groups None 오류 → 같은 코드로 재제출(설정 오류) (L290).
- 분석 API 한계 확인: 스냅샷은 e25·e50·final만, step-0 student 없음 (L307); 학습 중 KD 손실 조회 가능 여부는 확인 안 함 (L221).
- rollout 재측정을 12블록 모두 명시 softmax 경로로 돌려 bf16 경로와 정확도 한 장 차이 (L491).
- 새 분석 스크립트 계열 추가: Waterbirds image_link 스크립트는 없었고 새로 만듦(L281); iso-KL 예산 분석(analysis_*_isokl_*, L89 이후); mass_alloc·mass_shrink(L81, L75); 이미지별 Jaccard는 H-A137·138 스크립트가 저장하지 않아 새 등록(L465).
- summary verdict의 logit 라벨에 NCM 이름이 잘못 들어간 버그(판정 무관) (L591).
- 첫 줄 STUCK: 감사 묶음 수정 커밋 064cef4 (L1).


## 3. 사람 개입: QUEUE.md와 사람 커밋, 그리고 각각이 바꾼 것

QUEUE.md는 329행이고 전부 읽었다. 행 번호는 `agent/QUEUE.md` 기준이다. 파일 안에서는 최신 절이 맨 위에 있고, 아래 표는 시간 순서로 다시 배열했다. QUEUE의 시각은 KST다.

| 시각 (KST) | 출처 | 지시 내용 (요약) | 바꾼 것 / 루프의 반응 |
|---|---|---|---|
| 10-29 16:50 ~ 10-30 13:54 | 사람 커밋 892df538 … c7fb3216 | 하네스, 루프, 감사관을 만들었다. ImageNet-100 2단계를 두었다. 주장 규칙(27511d29), 아이디어 생성(8b9703eb), 설정 B(2d0791d9), 허용 오차 min(1 %p, KD 이득/2)(c7fb3216)을 넣었다. | 루프의 뼈대가 되었다. 1.2절 참고. |
| 10-30 20:56 | cad1d94d | Waterbirds(탐색)와 CUB(일반화)로 바꿨다. WGA와 rollout 기준선을 추가했다. | R1부터 Waterbirds 탐색을 시작했다. |
| 10-30 R1–R56 | – | QUEUE에 지시가 없었다("QUEUE(지시 없음)", notes_F §3). | 에이전트가 혼자 탐색했다. |
| 10-31 16:52 / 17:01 | 9c99bbaf, eb0e3ff0 | 주장 타당성 규칙을 넣었다. 감사 증거에 전체 job 이력을 붙였다. CUB를 탐색 무대로 하고 평균 정확도와 FLOPs로 판정한다. | R57에서 받아들였다. autosave c5753fd가 이 변경을 되돌렸고, 42906db(19:42)로 복원했다. |
| 10-31 17:30 | QUEUE L10–16 | suffdisc 계열(suffdisc, suffstride, attnwin)은 위치 편향을 쓰므로 주장 대상에서 뺀다. 남길 교훈: (a) MaskedKD 마지막 층 attention은 토큰을 줄이면 최악 그룹이 크게 무너진다(WGA −40%p 수준). (b) 가린 teacher의 KL 충실도가 student WGA를 예측한다(Spearman 0.94). (c) 원판 규칙이 강한 것은 위치 편향 때문이다. screen에서 seed 1·2·3을 금지하고 잡음 seed는 4·5로 한다. | suffdisc 주장을 철회했다. 감사 STUCK 2개를 "해제(기록용)"로 바꿨다(L1642–1644). |
| 10-31 18:30 | QUEUE L18–26 | 17:30보다 우선한다. 1단계 탐색은 CUB, 2단계 확인은 Waterbirds다. 주 지표는 평균 정확도(허용 오차 = KD 이득의 절반, 최대 1%p)와 GFLOPs다. 주장은 seed 3개 이상 평균으로만 한다. 위치 사전지식은 금지한다. (a)(b)는 WGA에 관한 것이라 근거로 쓸 수 없다. | 기록 중 D 단계(R68–)를 열었다. 새 Waterbirds 실험은 2단계 규칙 뒤로 미뤘다. |
| 10-31 20:29–20:46 | QUEUE L28–35 (24c85038, c284c025, c43df77a, 38efc2fb) | Allen-Zhu & Li multi-view를 참고 이론으로 주었다. 사람의 TrustMask 실험(필터와 이미지별 개수)을 소개했다. **screen run은 딱 1개만** TrustMask 발전형에 쓴다. 선택 분석으로 teacher가 고르기/거르기의 TCKD 보존을 볼 수 있다. 하네스에 `ctx.teacher_map`과 `teacher_topk`를 추가했다. | H-C14(teacher 필터 분석)와 trustfilt(H-C16)를 만들었다. 결과는 trustfilt@29 81.33 < lateroll 82.00(QUEUE L147). |
| 10-31 22:20 | QUEUE L37–38, 4a6deb76 | CUB에서 MaskedKD@98 조건만 실패하면 boot는 멈추지 않고 진행하고, 그 실패는 "kept as a finding"으로 남긴다. | Waterbirds 2단계 기준선 15개가 들어갔다. |
| 11-01 14:04 | 63cc33bd | 하네스 코드가 바뀌면 스케줄러가 다시 실행된다. 사라진 스케줄러 세션을 다시 띄운다. | R100–R108의 정지를 풀었다(R109). |
| 11-01 (19:16) | QUEUE L40–83 (97b3249f) | **질문을 바꿨다.** rollout 변형 탐색(lateroll, sinkfree, priorroll, adaroll)을 멈춘다. 이유는 "이득이 이미지 몇 장 수준, EViT 계열에서 흔한 설정이라 노벨티 없음"이다. 새 질문은 student 학습 상태에 따른 이미지별 teacher 토큰 예산이다. 선행연구 경계(Dynamic KD, Masters, SBAM, EGAD, EGKD)를 적었다. 하네스: 이미지별 keep, `observe(fb)`, `allocate`, `keep_by_counts`, ALLOC_REFS 5개를 추가하고 "5개를 모두 이겨야 기여"로 했다. lateroll은 가장 강한 고정 K 기준선으로 확정하고 final s1–3을 낸다. 0단계 H1–H3의 생사 판정을 둔다. | 하네스 변경이 lock 불일치를 일으켰다(sched.log 461, R128). H-C22 0단계에서 H1이 거짓이라 "방향 종료"를 썼다(R130, L1629). lateroll@29 final s1–3을 냈다. |
| 11-01 19:20 | QUEUE L74–80 (292ef47e) | 예산 신호가 핵심 질문이다. 해석 기반 신호와 비해석 신호를 같은 조건에서 비교한다. 결과를 보고 신호를 고르지 않는다. | H-C22 등록에 두 갈래를 넣었다. |
| 11-01 22:40 | QUEUE L85–95 (faeb3cd4 23:40) | H-C22의 실패 모양이 곧 결과라고 보았다. "적은 예산은 소수 이미지에 통째로"가 맞는지 학습으로 확인한다. `rand_dyn`을 추가하고 스케줄러 좀비를 수정했다. P1: rand_dyn > maskedkd@29. P2: dynkd > rand_dyn. | H-C23–H-C30. P1과 P3(K=12)는 참이었다. 그러나 rand_dyn ≈ CE 수준이고, 선택 신호는 무작위를 넘지 못했다. |
| 11-02 08:50 | QUEUE L97–117 (8f67ca56 12:35) | 이미지별 예산 방향을 닫는다. stage 2 = Aircraft를 자동으로 준비하고 `STAGE2_MAX_RUNNING` 1→3. 할 일 1–5: Teachability 정리, lateroll 감사, CUB 효율 곡선, Aircraft 이전 판정 규칙을 미리 적기, 관문이 실패하면 기다리기. 금지: 데이터셋별 분기, Aircraft val로 고르기. | H-C31(K=49 곡선)과 H-C32(K=12)를 냈다. lateroll 감사 요청(R179)이 NEEDS-MORE 반복으로 STUCK이 되었다. Aircraft 다운로드가 실패했다. |
| 11-02 14:10 | QUEUE L119–121 (bb22ead8) | 감사 STUCK을 풀었다: evidence.py에 "past locks" 절을 넣었다. Aircraft는 HF 미러를 쓴다. | 재요청했으나 04:55에 다시 NEEDS-MORE. |
| 11-02 14:30 | QUEUE L123–124 (ec9225fa) | 묶음에 잠금 diff 본문, PROPOSALS, selector 이력을 넣었다. "이번에도 묶음 구성 때문에 막히면 다시 내지 말고 무엇이 빠졌는지 적어라." | 12:32 UTC에 NEEDS-MORE(묶음 잘림). R185–R237에는 재요청을 금지했다. |
| 11-02 20:54 | 75d8a5c9 | teacher를 미세조정하기 전에 실행 중인 job을 기다린다(OOM 대응). 실패하면 recipe.json을 복원한다. | Aircraft teacher val 77.43(21:30 KST). |
| 11-03 11:50 | QUEUE L126–127 (3e6a7748) | 묶음 순서를 바꿨다(분석 출력과 PROPOSALS 먼저, 180k). | R238에서 재요청했고 02:43 UTC에 NEEDS-MORE(묶음 잘림). |
| 11-03 12:10 | QUEUE L129–133 (4aa38178) | 감사가 하루 넘게 막혀 있었으므로 lateroll을 `STAGE2_PREAUDIT`로 Aircraft final s1–3에 먼저 낸다. 판정 규칙은 08:50에 적은 그대로다. | stage2_rule 관문에서 H-A20 세 job이 거절됐다(R238). |
| 11-03 16:10 | QUEUE L135–137 (a5e2e919 15:54) | stage2_rule을 `kd_only=True`로 했다. H-A20을 다시 낸다. 묶음 한도를 400k로 올렸다. | H-A20 결과: lateroll − maskedkd +1.00 [−3.97, +5.97], − rollout −0.14 → "CUB 특화". 감사는 06:59 UTC에 NEEDS-MORE(test_eval 증거 없음) → STUCK. |
| 11-03 16:50 (+16:55 보강) | QUEUE L139–175 (f4ef803d, a8c6fe33) | **TrustMask 강화**로 방향을 바꿨다. lateroll과 이미지별 예산은 닫는다. Aircraft `STAGE2_EXPLORE`, GPU 4개. 할 일: 노벨티 표(LeaF, MaskedKD 커리큘럼 주장, Distilling Token-Pruned Pose Transformer를 반드시 넣기), trustfilt·teacher_topk 기준 재현, 신뢰도 곡선과 gap 진단, 강화 시도, 09:00 아침 요약. | 노벨티 표(R247): 본질적으로 같은 방법은 못 찾았다. H-A25–H-A28. |
| 11-03 17:15 | QUEUE L177–184 (3b236f94) | 판정 비교 대상은 MaskedKD다(같은 토큰 수에서 더 정확하거나, 같은 정확도에서 더 싸거나). trustfilt는 기준점이다. K=29를 먼저 본다. | H-A29(K=12). |
| 11-03 17:25 | QUEUE L186–191 (82d1a6a9) | TrustMask가 연구 구조다. 약점 하나 진단 → 구성요소 하나 → 이전 버전과 MaskedKD에 같은 seed로 비교 → 이기면 새 버전(`trustmask_v<N>`). RESULTS에 "TrustMask 버전" 표를 둔다. | v1(coverage 가중치)을 만들었다. 버전 표(9c9677a2, 393e1a15). |
| 11-03 18:40 (두 절) | QUEUE L193–210 (2756ce14, ebb41bdf) | 범용성 기준: Aircraft와 CUB 둘 다에서 같은 코드로 MaskedKD 대비 평균이 양수이고, 하나 이상에서 CI가 0 위여야 채택한다. 하이퍼파라미터는 비율이나 순위로 정한다. 다음 구성요소는 사람 노트 방식의 이미지별 토큰 수(신호 1: teacher 지도 집중도, 신호 2: `Feedback.teacher_ok` 오답 이력, 0.67K/K/1.33K). 몰아주기 결과를 근거로 쓰지 않는다. | H-A30(v1 CUB), H-A31(v2/v2r), H-A32(신호 2 진단). |
| 11-03 20:20 | QUEUE L212–216 (4d73898b) | Waterbirds에 맞춘 설계(배경·WGA·2클래스, Waterbirds에서 고른 값)를 금지한다. 노트에서는 아이디어만 가져온다. | R255에서 점검했다. v0 필터 폭 1.5K는 이후 버전에서 쓰지 않았다. |
| 11-03 20:50 | QUEUE L218–231 (43870f96) | Caltech-256 held-out(final 20 epoch, CUB와 Aircraft final이 모두 있는 소스만 허용). 11/4 11:00 동결, 16:00 전에 최종 요약을 쓴다. | H-A33 등록(fadd7be6). Caltech 관문 seed 1을 돌렸다. |
| 11-03 23:15 | QUEUE L237–248 (b0e849b4) | 동결 전 세 실험: A v1m(가중치를 MaskedKD에), B v1@20, C v1s(섞은 가중치). | H-A34–H-A36으로 등록하고 제출했다(76e1f93d). 23:30에 철회됐다. |
| 11-03 23:30 (d8680df3 23:11) | QUEUE L233–235 | Waterbirds 폐기(`config.RETIRED`). 이력 한 줄로만 남긴다. | 01:40에 취소됐다. |
| 11-03 23:30 (225fd25d 23:25) | QUEUE L250–256 | **일시 정지.** 새 job과 등록을 금지한다. 대기 job 11개를 지웠다. A·B·C를 철회한다. 동결과 Caltech를 보류한다. 이유: 멘토 피드백. 결과가 "CUB·Aircraft ±1, Waterbirds 15%에서 WGA +18"이라 주장의 중심이 실패 모드 쪽이다. | R264–R276. rebase 충돌 STUCK. GPU 유휴 문구와 충돌하면 QUEUE를 우선했다. H-A31 Aircraft는 "미실행"이 되었다. |
| 11-04 01:40 | QUEUE L258–294 (f633170f 01:32) | **새 틀.** 질문: student attention 선택이 student 편향을 teacher 신호에 되먹여 소수 그룹을 무너뜨리는가, 그리고 캐시한 teacher 지도를 신뢰 가중치로 쓰면 고리가 끊기는가. 게이트 1(Waterbirds K=29 WGA: P1 v1 − teacher_topk, P2 v1 − maskedkd), 게이트 3(online − frozen), 게이트 2(cub_lt tail). Waterbirds를 주 무대로 되돌렸다. 새 선택기는 금지한다. 09:00·14:00 요약. | H-A37·H-A38·H-A39. cub_lt 준비는 권한 거부로 STUCK. 감사 P2 FAIL, P1 NEEDS-MORE. 분석 H-A40–H-A56. |
| 11-04 08:50 | QUEUE L296–301 (3d08f22e 08:37, 064cef40) | cub_lt를 사람이 준비했다. 게이트 2를 지금 낸다(v0·tome 추가, 24 job). 게이트 1 해석을 정정한다: 답은 v1이 아니라 v0이고, 후보를 v0로 바꾼다(사후 관찰). Waterbirds tome s2·s3. 감사 묶음 selector_sha를 수정했다. | 게이트 2 제출(R304). 감사 재요청 후 NEEDS-MORE → STUCK. 이 STUCK은 끝까지 풀리지 않았다(L1). |
| 11-04 08:58 | QUEUE L303–309 (0a4ef071) | CelebA(Sagawa 설정)를 두 번째 강건성 데이터셋으로 넣는다. 자동 준비는 BOOT_WHEN_IDLE. 37 job 목록과 사전 등록(P1 v0 − maskedkd, P2 v0 − teacher_topk, P3 online − frozen). 그다음 Waterbirds v0 확인(seed 4·5·6). | H-A58 등록. CelebA 데이터 준비가 09:08 KST에 실패해 **제출하지 못했다**. |
| 11-04 09:03 | QUEUE L311–317 (e002d100) | v0 분해 선택기 `trustfilt_attn`, `trustfilt_pure`, `trustfilt@20`. 판정 규칙: ±3, ≥ −2와 GFLOPs. | H-A60(WB), H-A69·H-A70(cub_lt). |
| 11-04 09:10 | QUEUE L319–323 (08a1945e) | 빠진 대조군 lateroll(Waterbirds K=29·12, CelebA 목록에도). | H-A57, H-A67, H-A68. |
| 11-04 09:15 | QUEUE L325–328 (f4efa3d9) | 순서: CelebA 먼저, Waterbirds lateroll은 그 뒤. 큐를 비워 두어야 boot가 시작된다. | R306에서 H-A57 대기 job 6개를 지웠다. CelebA가 멈춘 상태라 R322부터 순서를 벗어나 실행했다. **이것이 마지막 사람 지시다**(이후 R468까지 새 지시 없음). |
| 11-05 16:50 | QUEUE L3–7 (070ba8ae 16:43) | 루프를 닫는다. 새 job과 분석을 금지한다. PROGRESS 맨 위에 "루프 종료 요약"을 쓴다(확정 결과, 미판정, 다시 열 때 할 일: CelebA 데이터 준비, 감사 STUCK). 다시 열려면 END_DATE를 12-31로 되돌린다. | 종료 요약은 **쓰이지 않았다**(0절). |

**에이전트가 요청했지만 사람이 답하지 않은 판단** (notes_C §3, notes_D §3, notes_A §3):
- 비용 단위를 GFLOPs만으로 볼지, 시간 비율로 볼지(R222 이후).
- CUB final을 주 판정 무대로 계속 쓸지(R236).
- 감사가 막힌 동안 GPU를 어디에 쓸지(R234).
- 정지 중 라운드 프롬프트에서 "GPU 유휴" 문구를 빼 달라는 요청(R267–R276).
- AUDIT_PROMPT 주 지표 문장을 WGA 틀에 맞춰 달라는 요청(R282, L1).
- CelebA 데이터 준비(R305–R468).
- Caltech 동결을 재개할지(R444–R461).
- lateroll@49 승격 규칙 충돌(R99, L2111).
- 감사관에게 이력 완전성을 증명할 경로(R51, L2337).


## 4. 인프라·하네스: 만든 것과 문제

### 4.1 만든 하네스·도구 (사람 커밋 기준, 시간순, KST)

| 시각 | 커밋 | 무엇을 만들었나/바꿨나 |
|---|---|---|
| 10-29 16:50 | 892df538 | 잠금 하네스. 구성: GPU 위 CIFAR-100과 DeiT 증강, 가린 teacher forward(MaskedKD와 같은 방식), 학습 스텝 FLOPs 측정, job 큐, VRAM을 보는 스케줄러, report·compare·gate, selector 정적·런타임 검증(trysel), sha256 잠금(저장소 밖), agent 루프, 감사관 스위치 |
| 10-29 16:52 | b07f71dd | 설정 안내서(docs/SETUP.md)와 GPT 감사관 스위치 |
| 10-29 17:31 | dc43ceee | 비상 GPT 연구자, 이벤트 기반 라운드, 분석 채널(analysis job), 잡음을 고려한 승격 |
| 10-29 17:54 | 6ae3120c | ImageNet-100 2단계(HF clane9/imagenet-100), teacher 쪽 ToMe 기준선(토큰 예산에 맞춤), smoke tier(경로당 30 스텝), FLOP 자체 검사(DeiT-S 9.2 GFLOPs), throughput, harness.figures |
| 10-29 21:29 | dda58cb4 | 빈 서버에서 명령 하나로 시작하는 bootstrap |
| 10-29 23:19–23:30 | 27511d29, 6a654068, 8b9703eb | 주장 규칙(공간 기준선, parent 규칙, final 먼저, 유의한 것만 표에). 방법 메뉴를 뺐다. GPT 일일 아이디어 |
| 10-30 08:25 | 65ff2ec7 | huggingface_hub < 1.0으로 고정 |
| 10-30 11:30 | 2d0791d9 | 설정 B(DeiT-B teacher, 사전학습 DeiT-Ti). 관문이 seed를 더하고 epoch을 2·4배로 늘려 다시 시도한다. reset_setting.sh(이전 결과를 archive로). ToMe 비용 표시 |
| 10-30 13:22 | f778f5a8 | Codex에 셸이 없어 감사와 아이디어 증거를 프롬프트에 넣는다(evidence.py 묶음) |
| 10-30 13:54 | c7fb3216 | 주 지표 허용 오차 = min(1 %p, KD 이득/2) |
| 10-30 14:10, 20:48 | a968d566, 7ee8b8c5 | bootstrap: push 확인 전에 pull, `--autostash` |
| 10-30 20:56 | cad1d94d | Waterbirds·CUB 데이터 준비(prepare_data), 100 epoch 레시피(state/recipe.json 잠금), 그룹별·최악 그룹 평가, rollout 기준선, K = 49·29·12, stage2_boot |
| 10-31 16:52 | 9c99bbaf | 타당성 규칙(AGENT_PROMPT "타당성 요건", AUDIT_PROMPT 16·17항). 감사 증거에 모든 상태의 job 이력. screen seed 1·2·3 금지(잡음 seed 4·5). CUB 관문 수정 |
| 10-31 17:01 | eb0e3ff0 | 1단계 CUB / 2단계 Waterbirds. 평균 정확도 판정. claim-grade(3 seed 이상)와 screen 구분. CE lr sweep(5e-5/1e-4/3e-4). switch_stage.sh |
| 10-31 19:42 | 42906db5 | 되돌려진 재계획 복원. 연구자는 pull과 push를 못 한다 |
| 10-31 20:46 | 38efc2fb | `ctx.teacher_map`(캐시한 teacher 지도, META `uses_teacher_cache`), `teacher_topk` 기준선. lock이 위에서 push된 하네스 변경을 받아들인다 |
| 10-31 22:15 / 11-01 05:10 | 4a6deb76, ce5b160e | MaskedKD@98 조건만 실패하면 bootstrap과 2단계를 계속한다("kept as a finding") |
| 11-01 05:11–05:16 | 93079db8, c655a44b, ab57bd97 | 루프 pull에 `--autostash`. 2단계 기준선이 있는 run을 재사용. stage2_boot가 실패 이유를 기록. report CLI 테스트 |
| 11-01 14:04 | 63cc33bd | 하네스 코드가 바뀌면 스케줄러가 re-exec. 루프가 사라진 스케줄러 세션을 다시 띄운다 |
| 11-01 19:16 | 97b3249f | 이미지별 예산 API: bool keep의 이미지별 개수(0개면 CE만), `(keep, kd_weight)`, `observe(fb)`(이미지별 KD 손실, sample_idx), `allocate`, `keep_by_counts`. ALLOC_REFS 5개(rand_alloc, dynkd, sal_ratio, kd_sched, ent_weight). FLOPs를 run 전체 여러 구간에서 측정 |
| 11-01 23:40 | faeb3cd4 | `rand_dyn` 기준선. 스케줄러가 잃어버린 Popen job을 회수(좀비 수정) |
| 11-02 12:35 | 8f67ca56 | Aircraft 2단계(분할, 아래 띠 자르기). 루프가 데이터셋별 stage2_boot를 시작. STAGE2_MAX_RUNNING 3 |
| 11-02 13:44 | bb22ead8 | 감사 증거가 인용 run 커밋의 잠금 digest를 다시 계산(past locks). Aircraft HF 미러, curl 연결 timeout |
| 11-02 14:20 | ec9225fa | 감사 증거에 인용 run 이후 잠금 파일 전체 diff, PROPOSALS 항목, selector git 이력 |
| 11-02 20:54 | 75d8a5c9 | 2단계 teacher 미세조정 전에 새 job 시작을 멈추고 실행 중인 job을 기다린다(OOM). 실패하면 recipe.json 복원 |
| 11-03 11:28–11:32 | 3e6a7748, dd2ba986, 4aa38178 | 감사 묶음 순서(인용 분석 출력과 PROPOSALS 먼저, 180k). `STAGE2_PREAUDIT`(lateroll) |
| 11-03 15:54 | a5e2e919 | stage2_rule이 KD > CE 관문(kd_only). 감사 묶음 한도 400k |
| 11-03 16:41 | f4ef803d | `STAGE2_EXPLORE`(Aircraft에서 agent 방법을 탐색, 라벨 stage2_explore). STAGE2_MAX_RUNNING 4 |
| 11-03 18:25 | ebb41bdf | `Feedback.teacher_ok`(이미지마다 가린 teacher가 맞았는지) |
| 11-03 20:20 | 43870f96 | Caltech-256 held-out(clutter 제외 29,780장, 80/10/10, final 20 epoch, teacher 20 epoch). `submit.holdout_rule`. held-out용 boot 스크립트와 루프 |
| 11-03 23:11 | d8680df3 | `config.RETIRED`(Waterbirds 제출 거부). 11-04 01:32에 `RETIRED = ()`로 취소 |
| 11-03 23:25 | 225fd25d | 대기 job 삭제(정지) |
| 11-04 01:32 | f633170f | `cub_lt` 데이터셋(LT_TAIL_CLASSES/FRACTION, group 0 = head, 1 = tail, `wga` = tail 정확도). `selectors/maskedkd_frozen.py`(step 0 스냅샷 attention, 스냅샷 forward 비용 포함) |
| 11-04 08:38 | 064cef40 | 감사 묶음에 run별 요약(selector_sha, WGA, FLOPs, digest). run-id 정규식에 caltech256_와 cub_lt_ 추가 |
| 11-04 08:46 | 2d9fdc9c | 루프가 멈춘 rebase를 중단한다. pull 실패 시 rescue 브랜치를 만들고 origin 우선으로 병합 |
| 11-04 08:59 | 0a4ef071 | CelebA(HF parquet 미러, image_id로 공식 분할 복원, train 12%, 그룹 상한 val/test, final 30 epoch, teacher 8 epoch). 엄격하지 않은 held-out은 어떤 방법이든 받는다. BOOT_WHEN_IDLE(큐가 비었을 때만 boot) |
| 11-04 09:02 | e002d100 | `trustfilt_attn`, `trustfilt_pure` 선택기(사람이 작성) |
| 11-05 16:43 | 070ba8ae | END_DATE 2026-11-05 |

**에이전트 쪽에서 만든 분석 도구와 선택기** (커밋 제목·PROGRESS 기준. 자세한 목록은 표 2.2–2.8 아래 "하네스·도구 변경/추가", 2.2절 3항, 부록 B 2항):
- 기록 도구: `analysis/run_ledger.py`(analysis_run_ledger_1031_035326_a927), `analysis/seed_ledger.py`(analysis_seed_ledger_1031_054457_4e01). 감사 이력 증명용 우회로다(L2344).
- 선택기:
  - Waterbirds 시기: gradattn, toknorm, midattn, priorroll, gradroll, gradrep, adaroll, suffdisc, suffstride, jitdisc, conceptcov.
  - CUB 시기: lateroll, sinkfree, gxi, trustfilt, align_dyn, kdhist_dyn, mk_halfkd, mix_dyn.
  - TrustMask 시기: trustmask_v1, trustmask_v2, trustmask_v2r, trustmask_v1m, trustmask_v1s.
- 분석 스크립트: 라운드마다 하나 이상(analysis/*.py). 분석 출력은 231개다.

### 4.2 문제·장애 (시간순)

| 시각 (KST) | 종류 | 내용 | 결과/해결 | 출처 |
|---|---|---|---|---|
| 10-30 03:17 (BOOT_STATUS 10-29 18:17 UTC) | teacher 실패 | 첫 boot에서 teacher 미세조정 실패로 STOPPED | 08:25 KST hub 버전 고정(65ff2ec7) 후 08:27 KST에 다시 시도 | archive BOOT_STATUS |
| 10-30 R1(CIFAR) | 우선순위 실수 | 분석을 priority 1로 넣었는데 스케줄러는 높은 priority부터 실행한다 | R3에서 priority 6으로 다시 넣음 | archive PROGRESS R3 |
| 10-30 R3 | 분석 버그 | signal_fidelity가 얼린 파라미터에 grad를 걸어 2.8초 만에 실패 | 9134e8d5 | archive PROGRESS |
| 10-30 10:39(R3) | lock 불일치 | `LOCK harness digest ac7a07d9a881 vs locked 4e2095e93694; not starting jobs`(c5f1404 stage2 시점) | 곧 다시 시작 | archive PROGRESS |
| 10-30 13:57/14:10 | git 권한 | 설정 B boot가 "git push not authorized", "git pull failed"로 STOPPED | 설정 C로 리셋. 공백 6.6시간 | BOOT_STATUS(archive 1156), notes_G §5 |
| 10-30 23:05(R1) | lock 불일치 | `LOCK harness digest 41f9e44de641 vs locked 033df9786a4a`. stage2 boot가 잠금 파일 recipe.json에 cub 항목을 넣었다 | R2에서 relock 후 풀림 | L2414–2421 |
| 10-30 R2 | OOM | analysis_group_fidelity_1030_143842_1ea0이 CUDA OOM(CUB teacher 미세조정 9GB + 학습 2개). midattn trysel도 OOM | batch 50으로 다시 제출. 규칙 "trysel은 8GB 이상 남을 때만" | L2423–2425 |
| 10-30 R4/R20 | validator | `.backward`, `.manual_seed`를 막는다 | 설계 변경 후 다시 제출 | L2447, L2695 |
| 10-30 R15–R20 | GPU 메모리 | trysel OOM(0.7GB 남음). 24.0/24.6GB | trysel 없이 제출 | L2619–2697 |
| 10-30 R23·R31 | 승인 | `python -m harness.report` 승인 대기로 RESULTS_TABLE을 만들 수 없음. `python -c`도 막힘 | jq·Read·Grep으로 대체 | L2735, L2815, L2409 |
| 10-31 03:19 (10-30 18:19 UTC) | 관문 | CUB 2단계 관문 FAIL. MaskedKD@98 83.50 > Full 82.83 + 0.5 → "stage 2 stays closed" | 사람이 22:15에 4a6deb76 | BOOT_STATUS |
| 10-31 01:17–06:10 UTC | 감사 묶음 | 120k 한도, RESULTS_TABLE 12k 잘림(FILE_LIMIT), 한국어 조사가 id 정규식 `\b`를 깨뜨림, 실패·중단 run 이력을 보일 수 없음 | 7절 | L2346–2924 |
| 10-31 R47 | 프로토콜 결함 | harness/train.py 188/207행이 tier와 관계없이 같은 seed를 준다. final seed 1–3이 승격 전 screen seed와 같다 | 주장 1 철회. 9c99bba에서 screen seed 1·2·3 금지 | L2366 |
| 10-31 17:13 | **autosave가 사람 커밋을 되돌림** | c5753fd2(round 55 autosave)가 9c99bba·eb0e3ff의 잠금 파일을 되돌림. 에이전트가 TAMPER로 표시(491f447e) | 42906db5(19:42) 복원. "researcher may not pull or push". R63–R67: python 승인 거부, CUB가 되돌려진 하네스에서 stage 2라 제출 불가 | L2303, notes_G §3 |
| 10-31 19:39 | relock 실패 | switch stage 1 = waterbirds 중 테스트 실패로 STOPPED | 19:46 switch = cub | BOOT_STATUS |
| 10-31 R66 | 분석 버그 | H-C2c v1 bootstrap 해시가 균일하지 않아 CI 무효 | seed를 준 numpy rng로 다시 | a5a2db9a |
| 10-31 R91 | 분석 버그 | H-C5 bf16→numpy 변환 | 99d2ba5d | L2146 |
| 10-31 20:21 UTC ~ 11-01 05:20 UTC (11-01 05:21–14:20 KST) | **스케줄러 정지** | R100–R108 9라운드. 대기 11개, 실행 0, GPU 0%. sched.log 마지막 07:36. 연구자는 `start.sh sched`를 실행할 수 없음. 대기 11 > 상한 8이라 H-C15도 못 냄 | 사람 63cc33bd → R109 재개 | L2097–2064, L2105 |
| 11-01 R114 | 분석 버그 | H-C17 AttributeError(요청하지 않은 블록 attn None) | 075db772 | L2027 |
| 11-01 R116 | 실수 | analysis/cub_adaptive_budget.py를 덮어씀 | HEAD로 복원 | L2014 |
| 11-01 R116 | 규칙 STUCK | Parent check 문턱 구조 문제(non-rollout 자식 방법은 rollout을 2.69 넘게 이겨야 함) | QUEUE 11-01 "lateroll은 기준선" | L2013 |
| 11-01 R124~ | 승인 | 무인 라운드에서 백그라운드 대기를 허용하지 않음 → 판정이 다음 라운드로 밀림 | 끝까지 계속 | L1968, L952 |
| 11-01 R128 | lock 불일치 | 사람의 97b3249 변경 뒤 sched.log 461 `LOCK harness digest 3b594cc1646f vs locked 1de56a738eb7` | relock | L1950 |
| 11-01 R129 (약 20:45 KST) | **스케줄러 좀비** | os.execv로 재시작한 뒤 Popen 객체를 잃음. alive()(scheduler.py 37행, os.kill(pid, 0))가 좀비를 살아 있다고 봄 → 4칸이 찬 것처럼 보이고 대기 8개가 시작하지 않음 | R130에 재시작, faeb3cd(23:40) 수정 | L1938–1943, L1632–1633 |
| 11-01 R154 | 승인 | CPU 단위 확인 python이 막힘 | smoke tier로 대체 | L1807 |
| 11-01 R112 | 하네스 한계 | FLOPs를 처음 몇 스텝에서만 잰다(train.py 267) → 스케줄 K 방향은 불공정 | 방향 포기 | L2041 |
| 11-02 13:37 | **데이터 다운로드** | Aircraft: `curl: (28) Failed to connect to www.robots.ox.ac.uk port 443` → STOPPED. 남아 있던 Waterbirds 시대 tmux `stage2` 세션도 의심 | bb22ead8 HF 미러, 사람이 다시 켬 | L1621, L1626 |
| 11-02 14:24 | teacher 실패 | Aircraft teacher failed STOPPED | 아래 OOM | BOOT_STATUS |
| 11-02 14:07–21:30 | **OOM + 잠금 파일 정지** | teacher 미세조정이 학습 job 4개 옆에서 OOM. 잠금 파일 recipe.json이 바뀌어 루프가 멈춤. 루프 커밋 공백 7.37시간 | 75d8a5c9 | notes_G §5 |
| 11-02 07:22 UTC | 분석 버그 | H-A16 autocast 캐시 때문에 값 0개 | 869c2ac7 | L1517 |
| 11-02~03 | 감사 묶음 | 180k 한도로 분석 출력, H-C2b, diff가 잘림. 과거 digest 확인 불가 | bb22ead, ec9225f, 3e6a774, a5e2e91(400k) | 7절 |
| 11-03 R238 | 관문 규칙 | submit.stage2_rule이 kd_only 없이 관문을 불러 H-A20 세 job을 거절(MaskedKD@98 67.43 vs Full 68.05 FAIL) | a5e2e919(15:54) | L1487 |
| 11-03 R236 | 판정 규칙 변경 | report.py final 허용 오차 0.36 → 0.25 %p. lateroll 최소 K가 29 → 49 | 기록 | L1491 |
| 11-03 23:27 | 경쟁 | 정지 커밋(23:25) 2.5분 뒤 24 job 제출(76e1f93d) | R264에서 지움 | L1435 |
| 11-03 23:30 ~ 11-04 02:12 | **git rebase STUCK** | `git pull --rebase --autostash`가 225fd25 위에서 충돌(queue/running json 4개). detached HEAD, R264 커밋 실패 | R277 해소. 사람 2d9fdc9c(rebase 중단, rescue 브랜치) | L1411–1435 |
| 11-03 23:30 ~ 11-04 02:12 | GPU 유휴 vs 정지 | 라운드 프롬프트는 "GPU가 30~83분째 놀고 있으니 큐에 넣어라", QUEUE는 정지 | 매번 QUEUE를 우선. 문구를 빼 달라고 요청 | L1413–1431 |
| 11-04 02:12–02:44 | 권한 | 무인 모드에서 `.venv/bin/python -m harness.prepare_data --datasets cub_lt` 권한 거부 2회 → STUCK | 사람이 08:37에 준비 | L1409 |
| 11-04 R282 | 감사 기준 충돌 | 잠금된 AUDIT_PROMPT "WGA 단독은 이 연구 질문의 주장이 아니다" vs QUEUE 01:40 주 지표 WGA | 끝까지 풀리지 않음 | L1382, L1 |
| 11-04 09:08 | **데이터 준비 실패** | CelebA HF parquet 다운로드 중 실패 → boot STOPPED. 연구자는 prepare_data를 실행할 수 없음 | **루프 끝까지 미해결**. 37 job(H-A58) 미제출 | L10, L1275, L1288 |
| 11-04 R304~R356 | 기준선 자동 부착 | final 제출 때 하네스가 등록 밖 기준선(grid, center, random 등)을 붙임 | 에이전트가 6~9개씩 지움(R304, R305, R322, R341, R345, R352, R356) | notes_B §4 |
| 11-04 R326 | seed 규칙 | final tier는 seed 1·2·3만 받음 → seed 4·5·6은 screen tier로(같은 100 epoch) | 기록 | L1165 |
| 11-04 R321~ | 도구 한계 | compare CLI가 전체 정확도만 낸다 → tail과 WGA CI는 손 계산(t, df 2) | 끝까지 | L1196 |
| 11-04 | 분석 API 한계 | 파일 접근 없음(CUB 상자 못 읽음), FG/BG 라벨 없음, step 0 스냅샷 없음, val만 노출 | 대리 지표로 대체 | L780, L1307, L1310, L855 |
| 11-04 12:21 UTC ~ 11-05 07:42 UTC | **GPU 유휴** | 큐가 빈 채 분석만. R392 325분 → R468 약 1151분 | 루프 종료 | L13, L633 |
| 11-05 | 분석 오류 | H-A198 KeyError(api.runs()에 그룹별 정확도 없음), H-A167 `--dataset cub_lt` 빠짐 | 고쳐서 다시 제출(f6e0ac2) | L51, L290 |

**카운터 이상** (notes_G §5, notes_H §5):
- autosave 카운터가 9번 이상 1로 돌아갔다(9a83c2d9, 8807cdca, dbb04028, 8d6b6389, ec26c9e4, 75f8a23c, 16786a1f, 78882c0d, d8ee7f76).
- 라운드 번호는 CIFAR R3 → Waterbirds R1로 한 번 초기화됐고, 그 뒤 1→468로 이어진다. R264가 빠져 있다.
- 커밋 로그 순서가 시각과 어긋나는 곳이 3곳 있다(rebase 때문으로 보임).


## 5. 루프가 끝날 때 남은 미완 항목 (11-05 16:43 KST 기준)

| 항목 | 상태 | 막힌 이유 | 출처 |
|---|---|---|---|
| 루프 종료 요약(QUEUE 11-05 16:50) | 쓰지 않음 | 종료 커밋 뒤로 라운드가 돌지 않았다 | 070ba8ae, PROGRESS 맨 위 |
| CelebA 강건성 게이트 H-A58 (37 job: v0·teacher_topk·maskedkd·rollout·lateroll, maskedkd_frozen·v1·tome, 분해 3종, CE·Full s2·3) | 등록만 하고 제출 안 함 | 11-04 09:08 KST 데이터 준비 실패. prepare_data는 사람 전용. 다시 열면 가장 먼저 할 일로 지정됨 | L10, L1267, QUEUE L6 |
| Waterbirds v0 확인 묶음의 나머지 (QUEUE 08:58 (4)·(5), lateroll@12) | 일부만 실행 | H-A59·60·68·57은 끝남. CelebA 뒤로 미루라는 순서 지시 | L1165, L1189 |
| 게이트 1 P1 감사 | NEEDS-MORE ×3 → STUCK | AUDIT_PROMPT(평균 정확도) vs QUEUE 08:50(WGA) 기준 충돌. 사람이 AUDIT_PROMPT를 맞춰야 풀림 | L1 |
| 게이트 1 P2 감사 | FAIL 뒤 다시 내지 않음("감사 전") | "WGA 단독은 이 연구 질문의 주장이 아니다" | L1378–1382 |
| 게이트 2·3과 H-A57–H-A70 감사 | 요청하지 않음 | 첫 줄 STUCK 때문 | L1196, L1375 |
| lateroll@29 CUB 감사 | NEEDS-MORE 반복 → STUCK(11-03 06:59 UTC) | test_eval 미사용 증거가 묶음에 없음(evidence.py는 잠금 파일). 16:50에 lateroll 방향이 닫혀 무의미해짐 | L1434, L1471 |
| suffdisc 감사(Waterbirds) | 3/4·4/4 부분은 요청하지 않음. 주장 대상에서 빠짐 | 이력 증거를 낼 수 없었고, 사람이 위치 편향 판단 | L2337–2349 |
| H-A33 동결 + Caltech-256 held-out 판정 | 보류. Caltech는 관문 seed 1 세 run만 | QUEUE 23:30 정지, 01:40에 취소 | L1435, L257 |
| H-A31 Aircraft 쪽 v2·v2r·rand_alloc | "미실행", 판정하지 않음(v2 s1·s2만, n=2) | 정지 때 대기 job 삭제 | L1430 |
| H-A34·35·36 (v1m, v1@20, v1s) | 철회 | 정지 | L1435 |
| TrustMask v3 | 등록 안 됨 | 정지 | notes_C |
| Aircraft 이전 판정 lateroll 외 K(12·49) | 내지 않음 | H-A29 K=49도 미제출 | L1440 |
| H-C31 seed 3, H-C21 lateroll@20 seed 4·5 | 일부 미제출 | 감사 STUCK과 대기 상한 | L1946, L1648 |
| Codex IDEA 1(대조 마진 기여도) | 돌리지 않음("기각 아님") | 새 선택기 금지 | L2077 |
| 11-05 Codex 아이디어 2개 | 내지 않음 | 새 선택기 금지(QUEUE 01:40) | L322 |
| 열린 과학 질문 | 미검증 | trustfilt의 KL ≈ maskedkd인데 정확도가 높은 이유(학습 동역학), H-A163/164 "공통 원인" 읽기, trustfilt student가 teacher에서 더 먼데 최악 그룹이 더 정확한 이유, H-A76 불일치, H-A86 라벨 재검사(FG/BG 필요), 비용 단위(GFLOPs vs 시간) | L220–228, L310–318, L867, L784 |
| 사람 판단 대기 | 답 없음 | 3절 끝 목록 | – |

## 6. 긍정·중립 결과 (표시: **[긍정]** 등록 예측이 맞았거나 방향이 확인됨, **[중립]** 불확실하거나 설명용, **[부정]** 대조를 위해 함께 적음)

> 이 결과들은 감사 PASS를 받지 못했다. "확정"이 아니라 "사전 등록 판정" 또는 "기록"이다.

### 6.1 rollout 계열이 마지막 층 attention(MaskedKD)보다 낫다

- **[긍정] CIFAR(설정 A).** attention·기울기 주목도 신호는 가린 teacher 충실도에서 random보다 못했다. MaskedKD fid_kl 1.634 > random 1.281 (archive R3).
- **[긍정] Waterbirds 초기.**
  - MaskedKD@12의 소수 그룹 붕괴는 seed가 바뀌어도 같았다(84.21/22.31, L2814).
  - 신호 없는 center가 MaskedKD보다 WGA가 높았다: K=49에서 +8pp, K=29에서 +18.8pp (L2434, L2442).
  - gradroll@12 대 MaskedKD@12는 3-seed로 +3.78/+36.84였다. 다만 rollout에도 같은 이득이 있다 (L2839).
- **[긍정] CUB.**
  - H-C2b: roll6가 roll0을 9/9 student에서 이겼다.
  - K=29에서 rollout(80.94)이 maskedkd(79.67)를 seed 3개 모두에서 이겼다.
  - lateroll@29 final 81.39는 maskedkd보다 +1.17 [+0.75, +1.58], rollout보다 +0.94 [+0.71, +1.18], tome보다 +1.61 [+1.37, +1.85] 높았다. Full 대비는 −0.33 [−2.23, +1.56]이고 총비용은 약 30%였다 (L1667, L1844).
  - 단, 승격 문턱(1.92/2.69)에는 못 미쳤다.
- **[긍정] Aircraft.**
  - H-A1: lateroll 대리 지표가 18/18 칸에서 재현됐다.
  - H-A23: rollout@29 − random +3.19 [+1.59, +4.79].
  - H-A24: rollout@49 − random +2.62 [+1.19, +4.05].
- **[중립]** H-A20: Aircraft에서 lateroll − maskedkd +1.00 [−3.97, +5.97], − rollout −0.14 → "CUB 특화" (L1471).
- **[긍정] Waterbirds 게이트 1** (H-A37, K=29, WGA 평균):
  - 방법별 WGA: v0 72.68, Full 67.42, teacher_topk 64.41, v1 62.40, rollout 62.16, frozen 61.40, **maskedkd 38.59**.
  - P2 v1 − maskedkd +23.81 [+22.73, +24.89]. v1 − rollout +0.25 [−3.65, +4.14] → "처방은 rollout이지 신뢰 가중치가 아니다" (L1279).
- **[긍정] 같은 비용(12.99 GFLOPs)에서 lateroll − maskedkd:**
  - Waterbirds WGA +25.31 [+19.92, +30.71] (K=29), +24.06 [+15.92, +32.21] (K=12).
  - cub_lt tail +5.78 [+1.52, +10.04], 전체 정확도 +2.94 [+0.90, +4.99] (H-A67·H-A78, notes_B §7).
- **[긍정] 게이트 2** (cub_lt): v1 − maskedkd tail +6.33 [+1.72, +10.94]. Full − CE tail +8.11 [+4.66, +11.57].
- **[긍정] 가린 teacher의 soft label 보존** (분석):
  - Caltech-256 K=29 lateroll − maskedkd KL −1.14 [−1.24, −1.05] (H-A180), crop+flip 시야에서 −1.01 (H-A181).
  - 간격은 K=29에서 가장 크다(H-A182). 학습 초기 e5에도 이미 있다(H-A185 −1.44).
  - 간격의 96%가 정답 확률(TCKD) 손실이다(H-A184).
- **[긍정] 왜 lateroll이 나은가** (분해):
  - sink 회피: closure 0.652 (H-A186), 학습 시야 0.547 (H-A189).
  - 간격의 몫: sink 0.55, 깊이 평균 0.24, rollout 곱 0.21 (H-A190). 곱의 몫은 대부분 잔차 항등 항이다 (H-A191).
  - CUB H-C10의 sink 진단과 같은 답이다.
- **[긍정] iso-KL 토큰 예산.** MaskedKD 규칙이 lateroll@29의 충실도에 닿으려면 필요한 토큰 수:

  | 데이터셋 | 필요한 토큰 | lateroll@29 대비 | 출처 |
  |---|---|---|---|
  | Caltech-256 | 38.9개 | 1.34배 | H-A192 |
  | CUB | 44.5개 | 1.54배 | H-A196 |
  | Aircraft | 47.5개 | 1.64배 | H-A197 |

  - Waterbirds 소수 그룹은 더 많이 필요하다: +16.7, +11.7 (H-A198).
  - cub_lt tail에서는 아니다 (H-A199).
- **[긍정] 마지막 세 분석.**
  - H-A202: teacher 전 블록 rollout은 상한이 아니다.
  - H-A203: teacher 블록 6–11 rollout(tlate@29)보다 student lateroll이 KL을 +0.099 [+0.053, +0.150] 더 보존한다. teacher 쪽 열세의 약 90%는 블록 범위 때문이다.
  - H-A204: CE student의 lateroll − full KD student의 lateroll KL +0.004 [−0.032, +0.041] → **lateroll 충실도는 KD 학습과 거의 무관**하다 (c79100ba).
- **[중립]** H-A187: clean 시야에서는 고정 center가 lateroll보다 더 보존한다(+0.138). 학습 시야(H-A188)에서는 lateroll이 낫다(−0.281).

### 6.2 되먹임 고리 결과 (Waterbirds online 38.6 vs frozen 61.4)

- **[긍정] 게이트 3** (H-A38, Waterbirds final K=29, seed 1·2·3, 사전 등록):
  - online maskedkd WGA **38.59**, frozen(step 0 student) **61.40**. 차이 −22.81 [−26.69, −18.93] → **"고리" 성립** (L1279–1280, L7).
  - 해석: 학습 중인 student의 마지막 층 attention을 따라가는 것이 소수 그룹 붕괴를 만든다.
  - frozen − rollout −0.75 [−9.30, +7.80] (불확실). frozen은 1.18배 비용(15.36 vs 12.99 GFLOPs)이라 같은 비용 비교가 아닌 기제 시험이다.
- **[긍정] 기제 분석** (H-A40–H-A56, 학습 없음, L1282–1287):
  - H-A40: MaskedKD 토큰으로 가린 teacher는 그룹 2에서 정답률 0.21이고, v1은 0.49다. 이 차이는 e25에 이미 있다 → 고리는 학습 초반에 닫힌다.
  - H-A46–H-A48: 방법 간 WGA 차이는 student 머리의 클래스 치우침이다. 가린 teacher 목표의 쏠림과 같은 순서다(ρ +0.88 [+0.65, +0.98]). DFR로 머리를 다시 맞추면 차이가 사라진다(sd 10.86 → 0.99, maskedkd 38.59 → 86.22).
  - H-A51–H-A56: 마지막 블록 CLS가 rollout 대신 새로 고르는 약 12개 토큰이 teacher를 landbird 쪽으로 끈다(+0.236).
  - H-A83(양성 대조): 측정 방법이 Waterbirds의 고리를 실제로 본다. 그룹 2 t_acc maskedkd − frozen −0.198이고 이미 e25에 있다.
- **[중립·부정] 다른 데이터에서의 재시험:**
  - cub_lt H-A66: online − frozen tail +2.22 [−1.22, +5.66] → 불성립. "cub_lt에서는 물려받음에 가깝다".
  - Aircraft H-A81, cub_lt H-A82: 표현 수준에서도 "물려받음".
  - 즉 **"고리"는 Waterbirds에서만 보였다** (L7).

### 6.3 보정(calibration)의 물려받음

- **[긍정] H-A117·H-A118** (L551–553):
  - 가린 student는 NLL과 ECE를 잃는다.
  - CUB maskedkd − Full NLL +0.240 [+0.214, +0.267], ECE×100 +12.43. Aircraft +0.280 [+0.251, +0.310], ECE +10.16.
  - 가린 student는 CE보다도 NLL·ECE가 나쁘다. 같은 비용의 lateroll@29가 NLL 손실의 약 2/3를 되돌린다(maskedkd − lateroll +0.167, 두 데이터 모두 하한 > 0).
  - 모든 student가 확신 부족(conf < acc)이고, maskedkd가 가장 심하다.
- **[긍정·중립] H-A119·H-A120** (L545–547):
  - 온도 하나로 보정한 뒤에도 NLL 차이가 남는다: CUB +0.075 (31% 남음), Aircraft +0.142 (51% 남음).
  - ECE는 불확실하다 → "모양 손실"이라고 쓰지 않는다. 24개 run 모두 T < 1이고 maskedkd의 T가 가장 작다.
- **[긍정] H-A121·H-A122** (L534–536): 용량-반응. @12 − @49 NLL은 CUB +0.633, Aircraft +0.580이다. 손실이 보이는 경계는 K 49와 98 사이다.

### 6.4 이미지별 예산·집중 배분의 실패 (부정이지만 일관된 결과)

- **[부정]** H-C22: 이미지마다 필요한 K가 크게 다르지 않다. 대부분 0으로 치우친다. H1 거짓 → 방향 종료.
- **[부정·중립]** H-C23–H-C29: 전부/없음 집중(rand_dyn)이 maskedkd@29를 이겼다. 그러나 CE 수준이다. 이득은 "나쁜 가린 teacher를 빼는 것"에서 왔다(L1830). 선택 신호(엔트로피, 일치도, KD 손실 이력)는 무작위를 넘지 못했다. 같은 총비용에서 CE를 이기는 것은 모든 이미지에 teacher를 주는 고정 K뿐이다(L1776).
- **[부정]** TrustMask v2(0.67K/K/1.33K): CUB v2 ≈ v2r(무작위 배분). H-A32 신호 2는 오답이 지속되지만(ρ 0.93) 토큰을 더 줘도 고쳐지지 않는다.
- **[부정]** H-A193–H-A195:
  - 질량 문턱 배분 − 고정 K는 Caltech에서 +0.008(불확실)이었다. 수축 배분은 −0.033 [−0.057, −0.008]로 Caltech에서만 이겼다.
  - CUB(H-A195)에서는 재현되지 않았다 → "고정 K가 맞는 기본값이다", 이 줄기는 닫았다 (L70, L84).

### 6.5 그 밖의 긍정·중립

- **[긍정]** 가린 teacher의 TCKD/KL 충실도는 같은 K 안에서 student 정확도 순위를 예측한다.
  - H-C4: ρ −0.694, p 0.0011.
  - run 수준: Aircraft −0.739, CUB −0.734, cub_lt −0.558 (H-A157, H-A158, H-A171).
  - QUEUE 10-31 17:30의 Waterbirds 교훈: Spearman 0.94.
- **[긍정]** KD는 분포 수준에서 전달된다.
  - H-A19: KL(T‖S)이 Full에서 CE보다 0.13(약 23%) 낮다.
  - H-A105·H-A106: Full KD의 NCM 이득 +1.78, +2.05. MaskedKD@29는 NCM에서 CE보다 낮다.
- **[중립]** Waterbirds v0 사후 관찰. 게이트 1 seed 1–3에서:
  - v0 − teacher_topk +8.27 [+6.41, +10.13].
  - v0 − Full +5.26 [+3.40, +7.12] (비용 0.31배).
  - v0 − tome +21.30.
  - 새 seed 4–6(H-A59)에서는 재현되지 않았다.
  - teacher 영역이 lateroll 위에 더하는 몫은 두 seed 묶음 모두에서 보였다(H-A57 +8.77 [+4.07, +13.47], H-A68 +7.76 [+3.06, +12.47]). cub_lt에서는 아니다.
- **[중립]** 멘토의 "뒤집힌 U자" 가설: CUB(H-C22 H4)와 Aircraft(H-A93) 모두 뒤집힌 U가 아니다. teacher 확신은 KD 이득을 예측하지 못한다(H-A94).
- **[중립]** 노벨티 표(R247): 본질적으로 같은 방법은 찾지 못했다. 가까운 연구는 LeaF, MaskedKD 커리큘럼 주장, Distilling Token-Pruned Pose다 (L1469).
- **[부정]** 작은 K에서는 가린 teacher가 해롭다.
  - CUB K=12: rollout 78.11, lateroll 78.56, maskedkd 76.72로 모두 CE 80.83보다 낮다.
  - Aircraft K=12(H-A22)와 v1@12 < CE(H-A29 T2)도 같다.
- **[중립]** 효율의 실제 시간: lateroll@29는 maskedkd@29보다 14% 느리다(H-A15). 싼 경로로도 해결되지 않는다(H-A16) → FLOPs 이득이 시간 이득은 아니다.

## 7. 감사(AUDIT) 이력: PASS 0건

| 시각 (UTC, KST = +9) | 대상 | 결과 | 이유 (원문 요약) | 출처 |
|---|---|---|---|---|
| 10-31 01:16 요청 | suffdisc@12 final (Waterbirds) | – | CLAIM_REFS 6개를 이김 | 60941863, L2909 |
| 01:17 | 〃 | NEEDS-MORE | 비교 run seed 2·3 metrics와 분석 전문 없음(축약 id, 120k 한도) → 3부로 나눔 | L2920 |
| 01:27 | 1/3 | **FAIL** | "rollout 대비 정확도 손해 없음" 문구를 CI [−2.52, +5.58]가 지지하지 않음 | L2939 |
| 01:56 / 02:11 / 02:20 / 02:28 | 1/3 → 1/4 | NEEDS-MORE ×4 | 분석 출력 잘림, RESULTS_TABLE 12k 잘림, 설정 수 불일치, 전체 run 목록 없음 → STUCK | L2391–2379 |
| 02:57 / 03:36 | 2/4 | NEEDS-MORE ×2 | 한국어 조사가 붙어 정규식이 id를 놓침, 겹침 측정 조건 | L2375, L2371 |
| 03:57 | 2/4 | NEEDS-MORE | **final seed 1–3이 승격 전 screen에 이미 쓰임** → 주장 1 철회, H-W30을 새 seed로 | L2366, 3078e904 |
| 04:06 | 겹침 단독 주장 | NEEDS-MORE → STUCK | 무엇이 빠졌는지 말하지 않음 | L2362 |
| 05:13 / 06:10 | 2/4 새 seed | NEEDS-MORE ×2 → STUCK | 사전 등록 시점, 실패·중단 run 이력을 하네스로 보일 수 없음 | L2351, L2346 |
| 10-31 08:13 | – | STUCK 해제(기록용) | 사람이 하네스 이력 문제를 고침. 그러나 suffdisc는 주장 대상에서 빠짐 | L1642 |
| 11-02 03:40 요청 | lateroll@29 CUB final | – | maskedkd·rollout·tome 등 대비 양수(문턱 1.92 미달, Parent check UNPROVEN, 노벨티 약함을 caveat로) | 17ef8f5f, L1669 |
| 03:42 / 04:23 | 〃 | NEEDS-MORE ×2 | harness_digest 불일치(3b594cc1646f·8ac8a710a4ae vs 1f0373dc8ed0), 과거 digest를 확인할 수 없음 → STUCK | L1623, L1660 |
| 04:55 | 〃 | NEEDS-MORE | 묶음에 diff 본문·PROPOSALS 없음 → STUCK | L1616 |
| 12:32 | 〃 | NEEDS-MORE | 분석 출력 잘림, H-C2b 항목 없음(숫자와 과거 잠금 MATCH는 확인됨) → STUCK R185–R237 | L1607 |
| 11-03 02:43 | 〃 | NEEDS-MORE | diff·H-C2b·전체 run 표가 아직 잘림. test_eval 미사용 증거 요구. caveat +0.94 정정 | L1483 |
| 06:59 | 〃 | NEEDS-MORE → STUCK | test_eval 미사용은 "요청서의 주장일 뿐, 독립 수집 증거 없음" | L1471, L1434 |
| 11-03 18:48 요청 | 게이트 1 (H-A37) P1·P2 | – | – | 958e8feb, L1388 |
| 18:49 | P2 | **FAIL** | CI 상한 반올림(+24.88 → +24.89). "WGA 단독은 이 연구 질문(FLOPs 효율)의 주장이 아니다" | L1378 |
| 18:49 / 18:56 / 19:15 | P1 | NEEDS-MORE ×3 → STUCK | selector_sha 잘림. "'v1 우위 없음'만 지지됨". 숫자와 문구는 지지 | L1378, L1374, L1368 |
| 11-03 23:49 재요청, 11-04 00:06(또는 00:18) | P1 | NEEDS-MORE ×3 → **최종 STUCK** | 여섯 run, 산술, selector, lock이 다 맞다고 하면서 무엇이 부족한지 말하지 않음. AUDIT_PROMPT와 WGA 기준이 충돌하는 것으로 보임 | L1, 352f6d69 |
| 그 뒤 ~ 11-05 | – | 감사 없음 | AUDIT.md "11-04 00:18" 그대로 | notes_A §5 |


## 부록 B. 커밋 색인 (11-03 05:20 UTC ~ 11-05, H-A20·H-A24–H-A204) — 출처: git log 1–629행

(10-29~11-03 색인은 2.2절에 있다.)

### tbl_H — gitlog.txt 1–629행 (2026-11-03 05:20 UTC ~ 2026-11-05 07:43 UTC) 커밋 색인

- 출처: 커밋 제목만. 수치는 제목 그대로 옮김. 시간은 UTC, `r` = 분석 라운드 번호.
- 같은 커밋 쌍을 공유하는 짝 가설(예: H-A121·H-A122)은 한 행으로 묶음.
- "(범위 밖)" = 사전 등록 커밋이 630행 이후(더 오래된 절반)에 있음.
- 게이트 대응(12c80697): H-A37 = 게이트 1, H-A38 = 게이트 3, H-A39 = 게이트 2.
- H-A21~H-A23은 이 범위에 없음. H-C10은 H-A186 결과(a1b3d8ae)에서 "CUB H-C10과 같음"으로 언급만 됨.

#### 1. 커밋 색인

| ID | 사전 등록 커밋 | 결과 커밋(들) | 날짜(UTC)·라운드 | 커밋 제목의 결과 요약(수치 그대로) |
|---|---|---|---|---|
| H-A20 | (범위 밖) | 재제출 1a56e6cc; 판정 29495a10 | 2026-11-03 06:59→07:32 · r245–246 | Aircraft lateroll@29 seed 1-3: vs maskedkd +1.00 [-3.97,+5.97] 불확실, vs rollout -0.14 → CUB 특화; 감사 NEEDS-MORE(test_eval 증거 묶음 누락) STUCK |
| H-A24 | (범위 밖) | 판정 f18de172 | 2026-11-03 06:26 · r244 | Aircraft K=49 seed 1-3: rollout−CE +1.71 [−0.61,+4.04] 불확실, rollout−random +2.62 [+1.19,+4.05] 참, rollout−maskedkd +1.19 |
| H-A25 | 365fff34 | 제출 id e79420c3; 실행 중 cb5a5d9d; Q1·Q3 f68a97d3; trustfilt 판정 9c9677a2; Q2·Q4 판정 8e80e9a1 | 2026-11-03 07:45→08:51 · r247–249 | Aircraft trustfilt·teacher_topk@29 seed 1-3: trustfilt 판정 (vs rollout −0.86, vs maskedkd +0.29 불확실); Q2·Q4 (trustfilt − teacher_topk +0.10 불확실, teacher_topk − random +2.24) |
| H-A26 | e79420c3 | cb5a5d9d | 2026-11-03 07:49→08:26 · r247 | Aircraft K=29: student 단독이 trustfilt보다 충실, 전환점 없음, gap은 충실도↓ → gap 방향 닫음 |
| H-A27 | f68a97d3 | 640cbec7; 9c9677a2(재기재) | 2026-11-03 08:35→08:38 · r248 | cov는 충실도를 약하게 예측 ρ−0.18, 엔트로피 ρ+0.68 |
| H-A28 | 640cbec7 | 6 job 9c9677a2; R1~R3 판정 a64b703a; R4 기록 3eef98df | 2026-11-03 08:38→09:29 · r248–250 | trustmask_v1·ent_weight@29: v1 − maskedkd +1.76 불확실, v1 − trustfilt +1.48 → v1 잠정 기준 |
| H-A29 | 405175e9 | 제출 2db80866; s1 2541c8de; s2 28b4786d; 판정 ce9722a7; T3 4a9f8647 | 2026-11-03 09:30→14:58 · r249–266 | TrustMask v1@12 Aircraft: v1@12 − maskedkd@12 +1.52, 차이는 불확실; CE 아래; T3 v1@12 − trustfilt@12 +0.24 [−0.85, +1.32] (ToMe@12 3-seed 65.43 6b80fff8, trustfilt@12 3-seed 63.90) |
| H-A30 | 3eef98df | 제출 393e1a15; s1 28b4786d; s2 5ac1a331; trustfilt s2 5288de9e; 판정 1c0d2d8e | 2026-11-03 09:58→11:24 · r250–255 | CUB v1@29: maskedkd 대비 +1.06, 차이는 불확실 → 채택 아님 |
| H-A31 | 3eef98df | 제출 393e1a15; CUB v2 s1 56b5461b; s2·s3 2243b968; v2r s3 d25c9693; rand_alloc 76e1f93d; Aircraft v2 18523027 | 2026-11-03 09:58→15:34 · r250–267 | 판정 없음: "H-A31 판정은 Aircraft 대기"(2243b968); Aircraft v2@29 s1·s2 (66.00, 67.71; H-A31 Aircraft 미실행, 판정 없음) |
| H-A32 | 9c1eb81c | 제출 id 2541c8de·0be5c731; 판정 0de15e58 | 2026-11-03 10:14→13:18 · r251–261 | 신호 2 이력은 지속되나 토큰으로 고쳐지지 않음 → 배분 안 함 |
| H-A33 | fadd7be6 | Caltech 게이트 CE s1 457a5708; Full s1 eb054fdb; MaskedKD@98 0de15e58 | 2026-11-03 11:49→13:18 · r256–261 | 후보 동결 규칙 + Caltech-256 held-out 판정 규칙; 판정 없음 (cc259b49에서 후보에 v1m 추가; 사람 225fd25d "hold the freeze and Caltech") |
| H-A34·H-A35·H-A36 | cc259b49 | 제출 76e1f93d (24 job) | 2026-11-03 14:24→14:27 · r263 | v1m, v1@20·maskedkd@20, v1s; 결과 없음 (사람 225fd25d 일시 정지·철회 2.5분 뒤 제출) |
| H-A37 (게이트 1) | 12c80697 | 제출 c2f5ef14; 기록 1a00f982·3b6d0afe·75de2cdf; 판정 958e8feb | 2026-11-03 17:08→18:48 · r277–281 | P1 v1−teacher_topk WGA −2.01 불성립 → 노벨티 없음, P2 v1−maskedkd +23.81 성립; 감사 P2 FAIL(CI 반올림 +24.89 정정) ecb105eb; P1 NEEDS-MORE→STUCK 3cb4b3f2·352f6d69 |
| 게이트 1 추가 기록 | — | 3cb4b3f2; 9be46714; 86c45ac1; 19e94680; 906e98d9 | 2026-11-03 19:22→2026-11-04 00:19 · r284–306 | teacher_topk@12 WGA 57.64; v1@12 WGA 44.86, v1 − teacher_topk −12.78 [−27.60, +2.03], trustfilt@29 s1 72.18; v0@29 WGA 72.68, v0 − rollout +10.52; v0@12 WGA 63.41, v0 − teacher_topk +5.77 [+1.88, +9.66]; v0 − tome WGA +21.30 |
| H-A38 (게이트 3) | 12c80697 | 제출 c2f5ef14; frozen s1·s2 ecb105eb; 판정 74cd5338 | 2026-11-03 17:08→19:15 · r277–283 | online maskedkd − frozen WGA −22.81 [−26.69, −18.93] → 고리 성립 |
| H-A39 (게이트 2) | 12c80697; 보탬 12eb350e | 제출 135e218d (24 job); 기록 9ffddef0…b322062b (3/24→21/24); 판정 27e1128f | 2026-11-03 17:08→2026-11-04 02:13 · r277–321 | cub_lt final K=29 × 8 방법 × s1·2·3: P1·P2 성립, P3 불성립 (P3 = v0 − maskedkd tail CI 하한 > 0); 대기 사유 cub_lt 준비 2회 거부 → STUCK 1a00f982 |
| H-A40 | 24e1b3c5 | 86c45ac1 | 2026-11-03 20:22→20:24 · r286 | Waterbirds 스냅샷별 그룹별 KD 목표 품질, MaskedKD vs v1: P1 참, P2·P3 거짓 |
| H-A41 | eea57441 | 9d8dcb3b | 2026-11-03 21:05→21:07 · r288 | P1 거짓 ρ 0.30, P2 거짓 v0 − teacher_topk 가린 teacher 정확도 소수 그룹 +0.12/+0.14 |
| H-A42 | feed515d | 01e611f9 | 2026-11-03 21:15→21:17 · r289 | P1·P2 거짓, online − frozen 자기 attention 가린 teacher 정확도 그룹 2 −0.198, 그룹 1 차이 불확실 |
| H-A43 | 5d362f68 | f398bffa | 2026-11-03 21:25→21:27 · r290 | P1 참 ρ 0.51 [0.07, 0.84], P2 참 maskedkd 최저; maskedkd 빼면 ρ 0.23 차이는 불확실 |
| H-A44 | 2f2b09e6 | 76df54f9 | 2026-11-03 21:34→21:37 · r291 | P1·P2 거짓, e25 소수 그룹 KD 끌림 vs WGA ρ −0.47 [−0.62, 0.00] 반대 방향, 부호 불확실 |
| H-A45 | 15ccb991 | 5409b35c | 2026-11-03 21:44→21:46 · r292 | P1·P2 거짓, student 특징 place 탐침 vs WGA ρ −0.18 [−0.52, +0.26] 차이는 불확실, 전 방법 0.92–0.95 천장 |
| H-A46 | e10da1d5 | 2778fae1 | 2026-11-03 21:54→21:56 · r293 | P1·P2 참, 머리만 그룹 균형 재학습하면 방법 사이 WGA sd 10.86 → 0.99, maskedkd gain +47.62 최대 |
| H-A47 | 3fca53a1 | 967f37a4 | 2026-11-03 22:02→22:05 · r294 | P1·P2 참, 원래 머리 문턱만 옮겨도 방법 사이 WGA sd 10.86 → 1.64, maskedkd gain +32.51 최대 |
| H-A48 | 33678edb | 1273ebc3 | 2026-11-03 22:11→22:13 · r295 | P1·P2 참, 가린 teacher 목표 p(waterbird) vs student ρ 0.88 [0.65, 0.98], maskedkd 최저 0.198 ≈ 안 가린 teacher 0.202 |
| H-A49 | fbb503b2 | 8da4dd33 | 2026-11-03 22:20→22:23 · r296 | P1·P2 거짓, v1 KD 가중치의 waterbird/landbird 비 0.99 — 클래스 중립, 가중 목표 0.205 < 0.231 |
| H-A50 | 11b05de3 | 9fc7e10e | 2026-11-03 22:29→22:32 · r297 | P1 참·작음 ρ 0.07–0.12, P2 거짓 소수 그룹 가중 목표 정확도 −0.004 — v1 가중치는 소수 그룹 신뢰 선택 아님 |
| H-A51 | 8f201f9f | d174e1d9 | 2026-11-03 22:39→22:42 · r298 | P1 참·작음 그룹 2 Jaccard −0.013, P2 거짓 Jaccard가 coverage보다 가린 teacher p(y)를 더 잘 가르지 않음; online 토큰 더 흩어짐 +0.37 |
| H-A52 | 222bfdf2 | 663045aa | 2026-11-03 22:49→22:52 · r299 | P1·P2 참, 그룹 2 online만 고른 토큰 pt −0.185 vs frozen만 고른 토큰, 공통 핵에 더하면 −0.144 — 해로운 추가 |
| H-A53 | ac79cbf0 | 71bec2f2 | 2026-11-03 22:59→23:01 · r300 | P1 규칙상 참 conf_O +0.069 이나 그룹 3 −0.065 — 자기 확인 아닌 다수 클래스 쏠림, P2 거짓 |
| H-A54 | 6c3d49d7 | eea114f8 | 2026-11-03 23:09→23:12 · r301 | P1 거짓 쏠림이 e25 → final 자라지 않음, 그룹 2는 −0.059; P2 참 e25 그룹 2 land +0.244 — 쏠림은 학습 초반에 이미 있다 |
| H-A55 | c66cdc1a | a591b0d8 | 2026-11-03 23:19→23:22 · r302 | P1·P2 참, 같은 student 안에서 마지막 블록 규칙이 rollout보다 landbird 쪽으로 끔: maskedkd student 그룹 2 +0.236, v1 student +0.150 |
| H-A56 | 198ad6db | 91567d50 | 2026-11-03 23:29→23:39 · r303 | P1·P2 참, 마지막 블록 쏠림 최대 +0.236이지만 블록 6·7·10도 비슷하고 블록 9만 음수 — 깊이를 따라 커지지 않음 |
| H-A57 | 59834164 | 제출 352f6d69; 철회 906e98d9; 재제출 2e564a2f; 1/6 1dda6abe; K=29 3e8ade9e; K=12 b474f530 | 2026-11-04 00:10→03:40 · r305–325 | Waterbirds lateroll: K=29 v0 − lateroll WGA +8.77 [+4.07, +13.47]; K=12 v0 − lateroll WGA +17.04 [+14.19, +19.89]; lateroll@29 s1 WGA 65.41 |
| H-A58 | 9ffddef0 | 없음 (2e564a2f "CelebA boot STOPPED") | 2026-11-04 00:26 · r307 | CelebA 사전 등록(37 job, 제출 전); 실행·결과 없음 |
| H-A59 | e2c77907 | 6 job f675f66e; 1/6 c5e58800; 4/6 b0dd9d08; 판정 f3075157; 기록 85ee7c6c | 2026-11-04 04:12→05:04 · r326–329 | Waterbirds v0 확인 seed 4·5·6: v0 − teacher_topk +6.01 [−0.46, +12.48] 불성립; trustfilt@29 s4 WGA 69.92 |
| H-A60 | f3075157 | 9 job 85ee7c6c; 1/9 26a794f5; 3/9 aaf14d80; 4/9 6ca5e175; 5/9 df47b575; 7/9 ef936a2e; 판정 10885625 | 2026-11-04 05:03→06:25 · r329–335 | Waterbirds v0 분해 seed 4·5·6: attn − v0 WGA −3.51 [−5.67, −1.35] lateroll도 필요; pure − v0 −4.76 [−7.61, −1.91]; 큐 비움 (trustfilt_attn@29 s4 66.92, s5·s6 65.41; trustfilt_pure@29 s4 63.91·10.17 GFLOPs, s5 65.41, s6 64.66; trustfilt@20 s4 67.67·11.80 GFLOPs) |
| H-A61 | 8f522162 | 52be4183 | 2026-11-04 06:59→07:02 · r336 | v0 − teacher_topk 소수 그룹 목표 정확도 재현, v0 − attn 불확실, run 수준 Spearman 0.68 |
| H-A62 | 9679d484 | 0094bf22 | 2026-11-04 07:09→07:11 · r337 | cub_lt v1 − maskedkd 가린 teacher tail 목표 정확도 +0.111, head도 같은 크기; run Spearman 0.52 |
| H-A63 | 5d43ef61 | 204473af | 2026-11-04 07:19→07:21 · r338 | cub_lt maskedkd − v1 tail head 질량 +0.039, head 이미지 −0.078 → 대부분 평탄화; run Spearman −0.56 |
| H-A64 | 235c3a76 | 10b5d048 | 2026-11-04 07:29→07:31 · r339 | cub_lt v1 − maskedkd tail 목표 정확도 차이 e25 +0.110, final까지 자라지 않음; student tail 차이는 그 뒤 +0.029→+0.067 |
| H-A65 | 7164fcec | a4267eca | 2026-11-04 07:37→07:39 · r340 | cub_lt e25 이미지별 목표 차이 → final student tail 차이 r +0.15, 증가분은 예측 못함 |
| H-A66 | 5138a202 | 제출 dafe7d42; 진행 638e0d99; 진행 a293446e; 결과 04d4855f | 2026-11-04 07:46→08:10 · r341–344 | cub_lt maskedkd − frozen tail +2.22 [−1.22, +5.66], 불성립 → 물려받음에 가깝다 |
| H-A67 | 603e9504 | 제출 60a4f7c4; 진행 04000040; 진행 52cf9201; 결과 896f4eab | 2026-11-04 08:41→09:06 · r345–348 | cub_lt v0 − lateroll tail −2.44 [−4.96, +0.07], 불확실; lateroll − maskedkd +5.78 |
| H-A68 | 093bd61b | 제출 eccff6c8; 진행 191049c6; 결과 38a5417a | 2026-11-04 09:38→10:06 · r349–351 | Waterbirds s4-6 v0 − lateroll WGA +7.76 [+3.06, +12.47] |
| H-A69 | dcacb79b | 제출 357d8252; 진행 3af4e768; 진행 567cfa83; 결과 f63004b4 | 2026-11-04 10:37→11:03 · r352–355 | cub_lt attn − v0 tail −0.11 [−1.83, +1.60] 영역이 전부; attn − maskedkd +3.22 불확실 |
| H-A70 | 62fd0dc3 | 제출 65357879; 진행 d87b1d9e; 진행 4dd6ecae; 결과 6a11ca0b | 2026-11-04 11:35→12:21 · r356–359 | cub_lt pure − v0 tail −5.11 [−10.63, +0.41] → 더 싸게 같은 tail 아님; v0@20 − pure +0.67 불확실 |
| H-A71 | ebc36732 | 96eec911 | 2026-11-04 12:58→13:01 · r360 | cub_lt v0 분해 12 run 표본 밖 Spearman 0.81, 토큰 수 교란; K=29끼리는 teacher 영역이 목표 정확도를 낮추나 tail은 아님 |
| H-A72 | 169e1910 | f9baff24 | 2026-11-04 13:09→13:11 · r361 | cub_lt tail 차이는 머리 tail logit 치우침 하나로 설명되지 않음, sd 6.42→4.07; 모든 방법 b +1.2~+1.9, 순위 유지 |
| H-A73 | 71d782b6 | 16ccb64b | 2026-11-04 13:18→13:20 · r362 | cub_lt 특징만 보면 KD 방법 사이 tail 차이 대부분 사라짐, sd 6.42→3.04; maskedkd 특징 tail 최고 → 차이는 머리 방향 |
| H-A74 | 54861ae1 | 7b68597d | 2026-11-04 13:27→13:29 · r363 | cub_lt τ-정규화로도 방법 사이 tail 차이 남음, sd 6.43→6.08; 차이는 norm 아니라 tail 행 정렬, align Spearman 0.90 |
| H-A75 | 777858f4 | 054f2990 | 2026-11-04 13:37→13:40 · r364 | cub_lt 가린 teacher tail 열 순도 ↔ tail 머리 행 정렬 Spearman 0.78, v1 − maskedkd 순도 +0.118; teacher 영역 규칙은 순도 낮아도 tail 낮지 않음 |
| H-A76 | 8992bbfd | 91566560 | 2026-11-04 13:47→13:48 · r365 | cub_lt teacher 영역 규칙은 정답 밖 클래스 관계도 덜 보존, teacher_topk − maskedkd off_kl_tail +0.452; P1·P2 거짓, 엇갈림 열린 채 |
| H-A77 | 2586f64a | 1066a343 | 2026-11-04 13:56→13:58 · r366 | cub_lt teacher 영역 규칙의 가린 teacher 목표 결손은 학습 crop+flip 시야에서 거의 사라짐, teacher_topk − maskedkd q_y_tail aug − clean +0.080; P1·P2 참 |
| H-A78 | 54350b6a | cdf2e6d3 | 2026-11-04 14:05→14:07 · r367 | 학습 시야 가린 teacher 목표가 cub_lt 전체 val 정확도와 rho 0.70 > clean 0.56, 차이 불확실; teacher_topk head 결손도 축소 +0.049; P1·P2 참 |
| H-A79 | 870ce4fd | 312d195c | 2026-11-04 14:14→14:16 · r368 | Waterbirds 학습 시야 가린 teacher 최악 그룹 목표가 WGA와 rho 0.65 > clean 0.44, 차이 불확실; v0 − teacher_topk aug +0.062; P1·P2 참 |
| H-A80 | 3de1535c | 03e78d3a | 2026-11-04 14:23→14:26 · r369 | Aircraft 학습 시야 가린 teacher 목표는 val 정확도 rho 0.51 < clean 0.57, 차이 불확실; teacher_topk 결손 축소 +0.054; P1 거짓·P2 참 |
| H-A81 | 664e8088 | 2f11b334 | 2026-11-04 14:33→14:36 · r370 | Aircraft 자기 선택 학습 maskedkd student의 attention은 full보다 teacher 근거를 덜 덮지 않음, cov +0.014 차이 불확실, 학습 따라 자라지 않음; P1·P2 거짓, 물려받음 쪽 |
| H-A82 | 43fdbc70 | 52a12027 | 2026-11-04 14:43→14:45 · r371 | cub_lt 자기 선택 학습 maskedkd student의 attention은 frozen보다 teacher 근거를 덜 덮지 않음, cov +0.0014 차이 불확실, 학습 따라 자라지 않음; P1·P2 거짓, 물려받음 쪽, H-A66과 일치 |
| H-A83 | ca22080f | bd0eb6bb | 2026-11-04 14:52→14:54 · r372 | Waterbirds에서 cov 측정이 게이트 3 고리 쪽 차이를 본다, maskedkd − frozen cov −0.0052 CI 0 밖, 그룹 2도; P1·P3 참, P2 거짓 → H-A81·82 물려받음 읽기 유지 |
| H-A84 | cf57201c | 8caca39f (등록 커밋 id 기입 a8c7679d) | 2026-11-04 15:01→15:03 · r373 | Waterbirds 그룹 2 가린 teacher 붕괴는 cov로 설명되지 않음, 보정 q_y 차이 −0.152 CI 0 밖, 원 −0.156; P1·P2 참 → H-A81·82 cov 읽기에 단서 |
| H-A85 | c8f94883 | 8ec7992d | 2026-11-04 15:10→15:12 · r374 | Waterbirds 그룹 2에서 online maskedkd만 남긴 토큰이 가린 teacher q_y를 −0.144 낮춤, 능동적 해; frozen 쪽 +0.012 불확실; P1 참 P2 거짓 |
| H-A86 | 3f441e7e | 2a28aa5b | 2026-11-04 15:19→15:22 · r375 | Waterbirds 그룹 2 online만 남긴 토큰이 가장자리 쪽, 중심 거리 차이 +0.135, 바깥일수록 d_M 낮음 ρ −0.20; P1·P2 참, 배경 대리 지표 |
| H-A87 | 9b98c84c | ee255ad3 | 2026-11-04 15:28→15:30 · r376 | cub_lt 음성 대조: online만 남긴 토큰의 바깥 쪽 이동 없음, 중심 거리 차이 −0.020 불확실; P1·P2 참 → H-A86 배경 읽기 유지 |
| H-A88 | c8f3e5e8 | b9403e97 | 2026-11-04 15:38→15:40 · r377 | Waterbirds 선택기들의 그룹 2 중심 거리는 WGA 순위를 정하지 못함 ρ −0.31 불확실; v0 − maskedkd dist −0.094, v0 − lateroll 차이 없음; P1 거짓 P2 참 |
| H-A89 | 64525c7c | 7d86626f | 2026-11-04 15:46→15:49 · r378 | Waterbirds teacher 영역 필터는 가린 teacher q_y를 낮춘다: v0 student 그룹 2 d_V − d_L −0.128, 그룹 2 − 0 −0.096; P1·P2 거짓 반대 방향 |
| H-A90 | 3972a60c | 4131df05 | 2026-11-04 15:56→15:58 · r379 | v0 student의 그룹 2 q_L 우위는 e25에 이미 +0.097, final까지 +0.078 자란다; P1 참 P2 거짓 |
| H-A91 | 076ac161 | b07b2bbd | 2026-11-04 16:05→16:07 · r380 | cub_lt에는 Waterbirds의 v0 attention 차이가 없다: tail q_L 차이 −0.011, 반대 방향이고 작다; P1 거짓 P2 참 |
| H-A92 | d0081f99 | a99cc1d6 | 2026-11-04 16:14→16:16 · r381 | Aircraft에도 Waterbirds의 v0 attention 차이가 없다: q_L 차이 +0.001 [−0.036, +0.038] 불확실; P1·P2 참 |
| H-A93 | ec6484bd | 8e40a7f4 | 2026-11-04 16:23→16:25 · r382 | Aircraft에서도 뒤집힌 U자 아님: 가운데 − Q1 −1.51 [−5.48, +2.24], 가운데 − Q5 −1.51 [−4.79, +1.82] 불확실; P1 참 |
| H-A94 | a7b52bdd | 8ee93a7b | 2026-11-04 16:32→16:34 · r383 | Aircraft KD 이득은 teacher 저확신 이미지에 몰리지 않음: Q1 − Q5 −1.43 [−4.89, +1.95] 불확실; P1 거짓 |
| H-A95 | 6d449ea2 | 77e9d7bc | 2026-11-04 16:41→16:44 · r384 | Aircraft MaskedKD@29 손실은 가린 teacher KL 높은 이미지 쪽: Q5 − Q1 +6.19 [+1.72, +11.12]; P1 참, Spearman·seed t는 불확실 |
| H-A96 | d52f4399 | 2718f0ef | 2026-11-04 16:50→16:52 · r385 | Aircraft lateroll@29 − maskedkd@29 이득은 maskedkd 가린 teacher KL 높은 이미지에 몰리지 않음: Q5 − Q1 +1.43 [−2.95, +5.89] 불확실; P1 거짓 |
| H-A97 | 6f45bc1c | a0924be7 | 2026-11-04 16:59→17:00 · r386 | H-A95가 CUB에서 재현: MaskedKD@29 손실은 가린 teacher KL 높은 이미지 쪽, Q5 − Q1 +5.83 [+0.37, +11.62]; P1 참, Spearman·seed t는 불확실 |
| H-A98 | 07eadfd8 | c7056883 | 2026-11-04 17:08→17:10 · r387 | CUB teacher 확신 3분위 안에서도 MaskedKD@29 손실은 가린 teacher KL 높은 반 쪽: D +5.00 [+1.92, +8.14]; P1 참, 부분 Spearman은 불확실 |
| H-A99 | 663b9ce0 | 33386af7 | 2026-11-04 17:16→17:18 · r388 | Aircraft teacher 확신 3분위 안 MaskedKD@29 손실의 KL 높은/낮은 반 차이는 불확실: D +3.26 [−0.19, +6.65]; P1 거짓, H-A98 재현 불명 |
| H-A100 | 59ce0719 | 2ca0a394 | 2026-11-04 17:25→17:27 · r389 | CUB 같은 비용 lateroll@29 − maskedkd@29 이득의 maskedkd 가린 teacher KL Q5 − Q1 +2.78 [−1.86, +7.72] 불확실; P1 거짓 |
| H-A101 | 35027f40 | 6c9a5145 | 2026-11-04 17:35→17:37 · r390 | cub_lt 같은 비용 lateroll@29 − maskedkd@29 tail 이득의 maskedkd 가린 teacher KL Q5 − Q1 +5.00 [−3.12, +12.76] 불확실; P1 거짓 |
| H-A102 | 854769c2 | e2cbb98f | 2026-11-04 17:44→17:46 · r391 | cub_lt 같은 비용 lateroll@29 − maskedkd@29 tail LOO-NCM 이득 0.00 [−2.33, +2.56] 불확실, logit 이득 +5.78; P1 거짓 |
| H-A103 | 5886e7c6 | 339b48ad | 2026-11-04 17:53→17:54 · r392 | 균형 CUB 같은 비용 lateroll@29 − maskedkd@29 logit − NCM 이득 −1.44 [−3.22, +0.22] 불확실, NCM 이득 +2.61; P1 거짓 |
| H-A104 | 7c682680 | d6720d2f | 2026-11-04 18:01→18:03 · r393 | Aircraft 같은 비용 lateroll@29 − maskedkd@29 logit − NCM 이득 −1.52 [−3.52, +0.38] 불확실, NCM 이득 +2.52; P1 거짓 |
| H-A105 | 474b509b | b4315d90 | 2026-11-04 18:10→18:12 · r394 | CUB KD 이득 Full − CE 특징 NCM +1.78 [+0.39, +3.22], 가림 손실 Full − maskedkd@29 NCM +2.83 [+1.17, +4.56]; P1·P2 참, seed t는 0 포함 |
| H-A106 | 8e3e0858 | 4b3b5647 | 2026-11-04 18:19→18:21 · r395 | Aircraft KD 이득 Full − CE 특징 NCM +2.05 [+0.62, +3.52], 가림 손실 Full − maskedkd@29 NCM +3.67 [+1.95, +5.53]; P1·P2 참, CUB와 같은 방향 |
| H-A107·H-A108 | 1d5d4ba3 | 729a2329 | 2026-11-04 18:28→18:31 · r396 | lateroll@29 − CE 특징 NCM CUB +1.56 [−0.06, +3.28], Aircraft +0.90 [−0.76, +2.62]; Full − lateroll 둘 다 불확실; P1·P2 거짓 |
| H-A109·H-A110 | 04640dab | 747c4462 | 2026-11-04 18:39→18:43 · r397 | 가림 특징 NCM 손실 KL Q5 − Q1 CUB +1.39 [−4.00, +7.25], Aircraft −0.24 [−5.67, +4.95] 불확실; logit은 +5.83·+6.19 재현; P1 거짓 |
| H-A111·H-A112 | 5eaf6b17 | ba8769b7 | 2026-11-04 18:51→18:54 · r398 | Full − maskedkd@29 특징 클래스 여백 CUB +2.93 [+2.36, +3.49], Aircraft +3.94 [+3.36, +4.47]; maskedkd − CE −1.45·−3.02 상한 < 0; P1·P2 참 |
| H-A113·H-A114 | ba6e92fc | ec09b905 | 2026-11-04 19:01→19:04 · r399 | Full − maskedkd@29 특징 최근접 클래스 = teacher 2위 겹침 CUB +2.67 [+0.61, +4.67], Aircraft +3.52 [+1.67, +5.38]; P1 참, P2 Aircraft만 참 |
| H-A115·H-A116 | eb047c80 | 0264b038 | 2026-11-04 19:12→19:15 · r400 | Full − lateroll@29 특징 teacher 2위 겹침 CUB +1.61 [−0.17, +3.50] 불확실, Aircraft +2.19 [+0.48, +3.91]; lateroll − maskedkd 둘 다 불확실; '지킨다' 불성립 |
| H-A117·H-A118 | 925c9e8d | e8fa6607 | 2026-11-04 19:22→19:26 · r401 | maskedkd@29 − Full NLL CUB +0.240 [+0.214, +0.267], Aircraft +0.280 [+0.251, +0.310]; ECE +12.43·+10.16 하한 > 0; P1·P2 참; lateroll이 NLL 손실 약 2/3 되돌림 |
| H-A119·H-A120 | 8603926e | e6229471 | 2026-11-04 19:33→19:36 · r402 | 온도 보정 뒤 maskedkd@29 − Full NLL CUB +0.075 [+0.037, +0.115], Aircraft +0.142 [+0.106, +0.177]; 31%·51% 남음; 온도 ECE 차이 불확실; P1 참, P2 불확실 |
| H-A121·H-A122 | a67e2563 | a181c700 | 2026-11-04 19:43→19:46 · r403 | maskedkd − Full NLL은 K를 따라 줄어듦; CUB @49 +0.039 [+0.020, +0.058], Aircraft @98 +0.004 [−0.011, +0.021]; @12 − @49 두 데이터 하한 > 0; CUB P1 참, Aircraft P1 불확실, P2 참 |
| H-A123·H-A124 | 070e3878 | 04a8dc52 | 2026-11-04 19:54→19:58 · r404 | 같은 K=29에서 maskedkd − rollout NLL CUB +0.123 [+0.105, +0.143], Aircraft +0.122 [+0.100, +0.144]; maskedkd − v1 +0.167·+0.185 하한 > 0; 모든 K=29 선택기 NLL > Full; P1·P2 참 |
| H-A125·H-A126 | 10b03845 | 72d8d1b2 | 2026-11-04 20:05→20:08 · r405 | 온도 보정 뒤 maskedkd − rollout NLL CUB +0.053 [+0.021, +0.083], Aircraft +0.056 [+0.026, +0.086]; maskedkd − v1 +0.068·+0.096 하한 > 0; 차이의 40~50%가 남음; tome 손실은 거의 전역 온도; P1·P2 참 |
| H-A127·H-A128 | 08067962 | 8cbfddd6 | 2026-11-04 20:16→20:20 · r406 | 온도 보정 뒤 비정답 클래스 KL maskedkd − rollout CUB +0.120 [+0.093, +0.149], Aircraft +0.132 [+0.106, +0.161]; maskedkd − v1 +0.152·+0.127 하한 > 0; rollout·v1·trustfilt는 Full과 차이 불확실; tome 모양 손실 최대; P1·P2 참 |
| H-A129·H-A130 | 7f659384 | 4d2aa515 | 2026-11-04 20:27→20:31 · r407 | 보정 뒤 maskedkd − rollout 비정답 KL의 상위 5 혼동 클래스 쪽 CUB +0.076 [+0.051, +0.102], Aircraft +0.120 [+0.094, +0.147]; 나머지 쪽 +0.044·+0.011 하한 > 0; 비율 0.64·0.91 → 주로 혼동 상위 클래스; P1·P2 참 |
| H-A131·H-A132 | 8ab13d84 | 244028ed | 2026-11-04 20:40→20:44 · r408 | maskedkd − rollout student 비정답 모양 손실과 가린 teacher 신호 손실의 이미지별 Spearman CUB +0.21 [+0.13, +0.29], Aircraft +0.24 [+0.16, +0.31]; 신호 차이 +0.50·+0.48 하한 > 0; P1·P2 참 |
| H-A133·H-A134 | 95106a37 | 0683ee79 | 2026-11-04 20:52→20:55 · r409 | 학습 view crop+flip에서 maskedkd − rollout student 비정답 모양 손실과 가린 teacher 신호 손실의 이미지별 Spearman CUB +0.17 [+0.09, +0.25], Aircraft +0.26 [+0.18, +0.33]; 신호 차이 +0.28·+0.43 하한 > 0; ρ_aug − ρ_clean 불확실; P1·P2 참 |
| H-A135·H-A136 | 17ef32cb | fedd1df8 | 2026-11-04 21:02→21:05 · r410 | e25·e50 스냅샷 student가 고른 신호와 final student 비정답 모양 손실의 이미지별 Spearman CUB +0.22 [+0.14, +0.31], Aircraft +0.25 [+0.17, +0.32]; dG_25·dG_50 하한 > 0; ρ_mid − ρ_final 불확실; P1·P2 참 |
| H-A137·H-A138 | bc497bd7 | 1c692675 | 2026-11-04 21:13→21:16 · r411 | maskedkd 점수 집중도 e25 → final CUB +0.008 [+0.006, +0.010]·Aircraft −0.010 [−0.011, −0.008] 반대 방향; 이미지별 ρ CUB +0.12, Aircraft 불확실 → 집중 기전 지지 안 됨; 가린 teacher KL 증가 +0.13·+0.17 하한 > 0, 선택 집합 Jaccard maskedkd 0.52~0.59 대 rollout 0.78~0.80 |
| H-A139·H-A140 | 3a164e75 | ba04a45f | 2026-11-04 21:24→21:27 · r412 | maskedkd 선택 집합 churn과 가린 teacher 신호 악화의 이미지별 Spearman CUB +0.12 [+0.04, +0.20]·Aircraft +0.10 [+0.02, +0.17], 부분 Spearman +0.11·+0.13 하한 > 0; rollout 불확실; 두 데이터 같은 방향, 약함 |
| H-A141·H-A142 | 37134488 | d088634a | 2026-11-04 21:35→21:38 · r413 | maskedkd가 e25 → final에서 버린 patch − 넣은 patch의 teacher rollout 순위 차이 CUB +0.040 [+0.027, +0.052]·Aircraft +0.099 [+0.084, +0.113]; 이미지별 Spearman(d, 신호 KL 변화) +0.28·+0.26 하한 > 0; rollout 불확실; 두 데이터 같은 방향 |
| H-A143·H-A144 | dc0d8f99 | c9512de5 | 2026-11-04 21:46→21:50 · r414 | 학습 view crop+flip에서 maskedkd e25 → final 버린 − 넣은 patch의 teacher rollout 순위 차이 CUB +0.011 [+0.001, +0.022]·Aircraft +0.086 [+0.074, +0.098]; 이미지별 Spearman(d, 신호 KL 변화) +0.30·+0.30 하한 > 0; rollout 불확실; 두 데이터 같은 방향 |
| H-A145·H-A146 | 754982bc | 3e8e71a1 | 2026-11-04 21:59→22:02 · r415 | maskedkd − teacher_topk 이미지별 Spearman(dS, dG) cub_lt +0.14 [+0.06, +0.22]·Aircraft +0.20 [+0.13, +0.27] 하한 > 0; 신호 차이 dG는 갈림 −0.195·+0.196; 두 데이터 모두 student rollout 집합이 teacher top-29보다 가린 teacher 신호를 더 지킴 |
| H-A147·H-A148 | 8f1dac5d | 8dcba305 | 2026-11-04 22:10→22:14 · r416 | teacher 자기 rollout 상위 29개는 student rollout 집합보다 더 흩어져 있음 dSpread cub_lt −1.70·Aircraft −0.81 상한 < 0; Spearman(dSpread, dG) −0.14·−0.09 → 흩어진 이미지일수록 가린 teacher 신호 손실 큼; 뭉침 예측과 반대, 두 데이터 같은 방향 |
| H-A149·H-A150 | 034abdd3 | 48ed6055 | 2026-11-04 22:21→22:24 · r417 | teacher 집합에만 있는 patch의 teacher sink 비율 − student 집합에만 있는 patch: cub_lt −0.015 CI ∋ 0, Aircraft −0.040 상한 < 0 → sink 기전 지지 안 됨; 부분 Spearman(1 − J, dG / dSpread) +0.28·+0.11 하한 > 0 → 집합 차이 연결은 spread 통제 뒤에도 남음 |
| H-A151·H-A152 | 6e61024e | 388f8056 | 2026-11-04 22:32→22:35 · r418 | teacher 집합에만 있는 patch를 교집합에 하나씩 더하면 student 집합 patch보다 신호를 덜 되돌림: dM cub_lt +0.048·Aircraft +0.042 하한 > 0; Spearman(dM, dG) +0.55·+0.65 → 집합 손실은 patch 수준, 대략 몫의 합; 차이 집합 안 rollout 점수는 patch 가치와 무관 |
| H-A153·H-A154 | c54ee347 | 582bfb9c | 2026-11-04 22:43→22:46 · r419 | 차이 patch 하나의 가치와 teacher 특징 새로움: cub_lt −0.029 상한 < 0, Aircraft −0.021 CI ∋ 0; 교집합 4-인접: −0.032·−0.045 상한 < 0 → 붙은 patch가 조금 더 되돌림, 두 데이터 같은 방향, /ρ/ < 0.06로 매우 약함 |
| H-A155·H-A156 | 31c141a4 | fbd1d4ad | 2026-11-04 22:54→22:57 · r420 | dG와 teacher 확신: cub_lt −0.016·Aircraft −0.043 CI ∋ 0; teacher 지도 평평함 mass_T: −0.175·−0.083 상한 < 0 → 지도가 평평한 이미지에서 teacher 자기 top-29가 더 잃음, 두 데이터 같은 방향, /ρ/ ≤ 0.18 |
| H-A157 | f689c6e3 | 7abc74b4 | 2026-11-04 23:06→23:08 · r421 | Aircraft K=29 21 run: 가린 teacher KL ↔ run 정확도 Spearman −0.739 p 0.0001, arm −0.893 p 0.0066, random 빼도 −0.624 → 충실도가 정확도 순위를 따름, 상위 넷 차이는 seed 잡음 수준 |
| H-A158 | 17f95da0 | 1fb2b8bb | 2026-11-04 23:16→23:18 · r422 | CUB K=29 18 run: 가린 teacher KL ↔ run 정확도 Spearman −0.734 p 0.0006, arm −0.886 p 0.019, random 빼도 −0.539 → Aircraft와 같은 방향; trustfilt는 KL 높은데 정확도 상위로 순서를 어김 |
| H-A159 | 8ee9bec5 | 18d35f56 | 2026-11-04 23:27→23:31 · r423 | teacher 영역 필터가 더하는 가린 teacher KL은 온도 보정 뒤에도 남는다: trustfilt − lateroll KL_cal CUB +0.519 [+0.440, +0.598], Aircraft +0.237 [+0.198, +0.275], 원 차이의 99%·95% → 모양 손실; CUB 순서 어김은 온도로 설명되지 않음 |
| H-A160 | 35c67fc8 | 6dc97cf2 | 2026-11-04 23:38→23:42 · r424 | teacher 영역 필터가 더하는 가린 teacher KL의 78%·71%는 정답 확률 손실: trustfilt − lateroll TCKD CUB +0.411 [+0.353, +0.470], Aircraft +0.176 [+0.161, +0.191], wNCKD +0.115·+0.073; CUB 가린 teacher 정확도 −11.7%p인데 run 정확도는 rollout보다 높음 |
| H-A161 | f36e006a | 3c668ba5 | 2026-11-04 23:50→23:53 · r425 | 필터가 가린 teacher를 틀리게 만든 이미지에서 trustfilt student가 더 틀리는지는 불확실: C CUB +1.44 [−2.04, +5.10]%p, Aircraft +3.18 [−0.40, +6.84]%p; 가린 teacher 오답 시 student 오답 확률은 trustfilt가 더 낮음 |
| H-A162 | aa2a8d21 | 156719e4 | 2026-11-05 00:00→00:04 · r426 | MaskedKD 규칙이 가린 teacher를 틀리게 만든 이미지에서 maskedkd student가 더 틀리는지는 불확실: C CUB +1.80 [−1.03, +4.80]%p, Aircraft +1.95 [−0.96, +4.89]%p; 약한 이미지 단위 연결은 필터 특유가 아님 |
| H-A163 | 0556fa42 | b7b657ce | 2026-11-05 00:13→00:16 · r427 | cub_lt tail에서는 MaskedKD 규칙이 가린 teacher를 틀리게 만든 이미지에서 maskedkd student가 더 틀림: tail C +11.38 [+5.43, +18.04]%p; head는 불확실 +0.53 [−3.67, +4.50] |
| H-A164 | 4430b40d | dfd8f2bd | 2026-11-05 00:24→00:26 · r428 | cub_lt tail에서 teacher 영역 필터가 가린 teacher를 틀리게 만든 이미지와 trustfilt student 오답의 연결은 불확실: tail C +0.04 [−5.63, +5.49]%p; H-A163의 tail 연결은 maskedkd 짝 특유로 보임 |
| H-A165 | b2a6d388 | 93db9e89 | 2026-11-05 00:34→00:36 · r429 | maskedkd_frozen final student의 자기 attention 마스크에서는 cub_lt tail 이미지 단위 연결이 불확실: C +3.95 [−2.46, +10.31]%p; maskedkd 짝 +11.38 재현, 차이 +7.44 [+0.28, +15.06] 기록 → 공통 원인 읽기는 지지 못함 |
| H-A166 | 58b64cee | b61fbd22 | 2026-11-05 00:43→00:46 · r430 | cub_lt tail에서 online maskedkd의 이미지 단위 연결이 e25 → final에서 커지는지는 불확실: +7.65 [−0.51, +15.82]%p; e25 tail 정확도 12~19%로 바닥 효과; online − frozen 간격 변화 +11.80 [+2.94, +20.88] 기록 |
| H-A167 | 76d2dba6 | 46619c4b | 2026-11-05 00:53→00:57 · r431 | e50 스냅샷에서도 cub_lt tail 이미지 단위 연결의 e50 → final 증가는 불확실: +7.68 [−1.14, +16.79]%p; e50 tail 정확도 31~42%로 바닥 아님; 간격 변화 +10.82 [+1.63, +20.24] 기록; H-A163~167 줄기 닫음 |
| H-A168 | d0947b0b | 3daeb36c | 2026-11-05 01:04→01:07 · r432 | Waterbirds group 2에서 MaskedKD 규칙이 가린 teacher를 틀리게 만든 이미지와 maskedkd student 오답의 연결은 불확실: C +10.67 [−1.40, +23.65]%p; group 2 손실은 G0 어려운 이미지에도 퍼짐; group 3 +7.14 [+1.67, +13.93] 기록 |
| H-A169 | e342abbc | e2c3b5fd | 2026-11-05 01:13→01:16 · r433 | Waterbirds group 2에서 teacher 영역 필터의 가린 teacher 정답 변화와 trustfilt student 정답 변화의 이미지 단위 연결은 불확실: C −0.46 [−11.47, +9.64]%p; student 이득은 무리 전체에 퍼짐; H-A168·169 줄기 닫음 |
| H-A170 | 1d9c1e07 | d62f5d01 | 2026-11-05 01:24→01:26 · r434 | Waterbirds final K=29 18 run: 가린 teacher 전체 KL과 WGA 순위의 연결은 불확실 ρ +0.135; 정확도 순위는 따름 ρ −0.474 p 0.027, maskedkd를 빼면 불확실; group 2 KL–WGA −0.525 기록; trustfilt는 전체 KL은 maskedkd 수준, group 2 KL은 가장 낮음 |
| H-A171 | cef045f6 | d4b46635 (등록 커밋 id 기입 01cacf08) | 2026-11-05 01:33→01:35 · r435 | cub_lt final K=29 18 run: 가린 teacher KL이 run 정확도 ρ −0.558 p 0.009·tail ρ −0.618 p 0.004 순위를 따름, maskedkd를 빼도 남음; trustfilt는 KL이 maskedkd 수준인데 정확도 +2.3 |
| H-A172 | df4458ed | 09f03e01 | 2026-11-05 01:42→01:44 · r436 | cub_lt K=29: trustfilt − maskedkd 중앙값 KL −0.123 [−0.410, +0.164] 불확실 → 분포 모양으로 어긋남 설명 못함; 중앙값 KL–run 정확도 ρ −0.690 p 0.001, 평균판보다 강함 |
| H-A173 | 81ab404a | d669b806 | 2026-11-05 01:51→01:54 · r437 | cub_lt K=29 crop+flip 시야: trustfilt − maskedkd KL −0.187 [−0.375, +0.001] 불확실 → 시야로 어긋남 설명 못함; 시야 KL–run 정확도 ρ −0.721 p 0.0005, clean판보다 강함 |
| H-A174 | 629db836 | e992e162 | 2026-11-05 02:01→02:03 · r438 | cub_lt K=29: trustfilt − maskedkd TCKD −0.002 [−0.146, +0.142]·wNCKD −0.003 [−0.014, +0.008] 불확실 → 성분으로 어긋남 설명 못함; tail에서는 trustfilt가 더 멂; H-A171~174 줄기 닫음 |
| H-A175 | 5b11e362 | f59884c3 | 2026-11-05 02:10→02:13 · r439 | cub_lt K=29 스냅샷: trustfilt − maskedkd KL e25 +0.060 [−0.066, +0.187]·e50 +0.107 [−0.004, +0.219] 불확실 → 학습 시점으로 어긋남 설명 못함; tail KL은 학습 내내 trustfilt가 더 멂; 정확도 간격은 e25에 이미 +2.0 |
| H-A176 | 328a580a | 833c9cee | 2026-11-05 02:20→02:22 · r440 | cub_lt K=29: trustfilt − maskedkd student KL −0.074 [−0.099, −0.049]·tail −0.064 [−0.120, −0.007] → 신호는 같았지만 trustfilt student가 teacher에 더 가깝다, 주로 TCKD라 정확도 우위의 재진술에 가까움; lateroll·v1 student는 full만큼 가깝다 |
| H-A177 | b4a084b7 | 078bbae4 | 2026-11-05 02:29→02:32 · r441 | Aircraft K=29, 정확도 같음 +0.29 [−1.87, +2.44]: trustfilt − maskedkd student KL −0.144 [−0.196, −0.093]·wNCKD −0.043 [−0.061, −0.025] → 정확도가 같아도 trustfilt student가 teacher에 더 가깝다, H-A176은 재진술만은 아님; maskedkd student는 CE보다도 멂 |
| H-A178 | b078a95e | 9450f260 | 2026-11-05 02:40→02:43 · r442 | Waterbirds K=29 group 2: trustfilt − full student KL +0.036 [+0.029, +0.043] → WGA가 높은 trustfilt student가 최악 그룹에서 teacher에서 더 멀다, teacher 오답 추종 70.0 대 full 79.3; trustfilt − maskedkd −0.157은 재진술 |
| H-A179 | 7dc8eb52 | 28424db4 | 2026-11-05 02:50→02:52 · r443 | Waterbirds K=29: trustfilt − lateroll 가린 teacher 구제 +5.9 [−3.7, +15.5] 불확실, 해침 +9.08 [+8.74, +9.42] → 선택적 교정 근거 없음; 오답 이미지 p(y) +0.057 |
| H-A180 | 227086cd | 16cf8a57 | 2026-11-05 02:59→03:02 · r444 | Caltech-256 K=29: lateroll − maskedkd 가린 teacher KL −1.14 [−1.24, −1.05], trustfilt − maskedkd −0.45 [−0.55, −0.34] → 1단계와 같은 방향; K=98에서 −0.047로 작아짐 |
| H-A181 | b1744559 | 2ac74c9d | 2026-11-05 03:09→03:13 · r445 | Caltech-256 crop+flip 시야 K=29: lateroll − maskedkd 가린 teacher KL −1.01 [−1.08, −0.95], trustfilt − maskedkd −0.56 [−0.64, −0.48] → 학습 시야에서도 H-A180과 같은 방향; teacher_topk − maskedkd는 aug에서 −0.16으로 부호 바뀜 |
| H-A182 | a51aac5c | ce2f7be5 | 2026-11-05 03:20→03:22 · r446 | Caltech-256 lateroll − maskedkd 가린 teacher KL K=12 −0.50 [−0.60, −0.42], K=49 −0.49 [−0.55, −0.43] → 간격은 K=29(−1.14)에서 가장 큼; random − maskedkd K=29 −0.09 [−0.19, +0.01] 불확실 |
| H-A183 | 42f9cea2 | 4f1d67c4 | 2026-11-05 03:29→03:31 · r447 | Caltech-256 MaskedKD@98 가린 teacher 이미지별 KL과 maskedkd98 − full student teacher KL 간격 Spearman +0.071 [+0.027, +0.111]; CE 난이도 대조를 빼면 −0.032 [−0.079, +0.013] → 난이도와 구분되지 않음 |
| H-A184 | ef98411f | 541e6144 | 2026-11-05 03:38→03:41 · r448 | Caltech-256 K=29 lateroll − maskedkd 가린 teacher KL −1.14 중 TCKD −1.09 [−1.18, −1.00], wNCKD −0.05 [−0.07, −0.03] → 간격의 96%가 정답 확률 손실 |
| H-A185 | ed12bd45 | f2057600 | 2026-11-05 03:48→03:51 · r449 | Caltech-256 K=29 lateroll − maskedkd 가린 teacher KL 간격 e5 −1.44 [−1.53, −1.35] → 학습 초기에도 있음; final − e5 +0.29 [+0.20, +0.38] → full student에서는 줄어듦, maskedkd98 student에서는 −0.10으로 조금 커짐 |
| H-A186 | ffd01522 | a1b3d8ae | 2026-11-05 03:58→04:01 · r450 | Caltech-256 K=29 MaskedKD top-29 중 sink 비율 − lateroll +0.369 [+0.360, +0.377]; sink 제외 closure 0.652 [0.594, 0.711] → sink가 간격의 절반 이상을 설명, CUB H-C10과 같음 |
| H-A187 | 67299d7b | e93e2d20 | 2026-11-05 04:09→04:11 · r451 | Caltech-256 K=29 lateroll − center@29 가린 teacher KL +0.138 [+0.037, +0.234] → 고정 위치 사전이 더 보존한다; lateroll − maskedkd 가운데 비율 +0.060 → 간격은 가운데 쏠림이 아니라 주로 sink 회피 |
| H-A188 | 806aa0f4 | 454e7654 | 2026-11-05 04:18→04:21 · r452 | Caltech-256 crop+flip 시야 K=29 lateroll − center@29 가린 teacher KL −0.281 [−0.367, −0.193] → 학습 시야에서는 lateroll이 위치 사전보다 더 보존; clean→crop 간격 변화 −0.419 |
| H-A189 | 9a01d703 | 5f8dd29d | 2026-11-05 04:28→04:31 · r453 | Caltech-256 crop+flip 시야 K=29 MaskedKD − lateroll sink 비율 +0.359 [+0.352, +0.365]; sink 제외 closure 0.547 [0.501, 0.596] → 학습 시야에서도 절반 이상, clean보다 −0.104 작음 |
| H-A190 | d190d21b | 370d9791 | 2026-11-05 04:38→04:42 · r454 | Caltech-256 crop+flip 시야 K=29 avgnosink − nosink −0.245 [−0.290, −0.198]; 남은 간격 closure 0.533 [0.452, 0.614] → 간격 몫 sink 0.55·깊이 평균 0.24·rollout 곱 0.21 |
| H-A191 | 3985529d | 76f40630 | 2026-11-05 04:50→04:53 · r455 | Caltech-256 crop+flip 시야 K=29 rawprod − lateroll +0.155 [+0.117, +0.194] → 곱 몫은 대부분 잔차 항등; avgall − avgnosink +0.014 [−0.027, +0.058] 불확실 |
| H-A192 | f145394f | e43c844c | 2026-11-05 05:00→05:04 · r456 | Caltech-256 crop+flip 시야 maskedkd@49 − lateroll@29 KL −0.774 [−0.833, −0.714] → MaskedKD 규칙은 약 38.9개(1.34배)면 lateroll@29 충실도에 닿는다; nosink 34.3개 |
| H-A193 | 93fde47a | a3d2aa06 | 2026-11-05 05:12→05:22 · r457 | Caltech-256 crop+flip 시야 M=29 rollout 질량 문턱 배분 − 고정 K KL +0.008 [−0.034, +0.049] 불확실; mass − shuffle −0.119 [−0.166, −0.067] → 이미지별 정보는 있으나 볼록성 손해와 상쇄 |
| H-A194 | b3280efb | 제출 d2447846; 결과 c351f8a2 | 2026-11-05 05:29→05:57 · r458–459 | Caltech-256 λ=0.5 수축 질량 배분 − 고정 K KL −0.033 [−0.057, −0.008], − 수축 없음 −0.041 [−0.067, −0.012] |
| H-A195 | c351f8a2 | 0450c85c | 2026-11-05 05:57→06:04 · r459 | CUB 재현: λ=0.5 수축 질량 배분 − 고정 K KL −0.007 [−0.040, +0.029] 불확실 → 재현 확인 안 됨; − 수축 없음 −0.131 [−0.177, −0.089] |
| H-A196 | 02fe4393 | fad01461 | 2026-11-05 06:10→06:13 · r460 | CUB 재현: maskedkd@49 − lateroll@29 KL −0.172 [−0.237, −0.106] → iso-KL 예산 44.5개(1.54배), Caltech 1.34배보다 큼 |
| H-A197 | a4d38dd8 | ac81858a | 2026-11-05 06:20→06:22 · r461 | Aircraft 재현: maskedkd@49 − lateroll@29 KL −0.064 [−0.149, +0.024] 불확실, iso-KL 예산 47.5개(1.64배); maskedkd@69 −0.622 |
| H-A198 | e767f6da | bf63766d (기록 항목 수정 f6e0ac21: api.runs()에 그룹별 정확도 없음 → val_acc·WGA 짝 차이, 판정 그대로) | 2026-11-05 06:30→06:34 · r462 | Waterbirds: MaskedKD 규칙 iso-KL 예산 소수 − 다수 그룹 물새 +16.7 [+4.5, +45.9], 육지새 +11.7 [+6.7, +16.6] → 소수 그룹에서 토큰이 더 든다 |
| H-A199 | 5bda0ee9 | 5004fe98 | 2026-11-05 06:41→06:43 · r463 | cub_lt: iso-KL 예산 tail − head −1.56 [−4.96, +2.35] → 차이는 불확실, H-A198 그룹 차이는 꼬리로 옮겨지지 않음 |
| H-A200 | d2eabdb7 | 72e42a3e | 2026-11-05 06:51→06:56 · r464 | Waterbirds: 육지새 소수 그룹 iso-KL 예산 간격 final − e25, maskedkd@29 −5.07 [−10.53, +0.71], full −2.14 [−7.96, +3.01] → 둘 다 변화는 불확실, 붕괴는 e25 전에 이미 있음 |
| H-A201 | 250ccaf6 | 359e411f | 2026-11-05 07:04→07:11 · r465 | Waterbirds: 그룹 2 iso-KL 예산 online − frozen final +5.82 [−1.75, +12.97], e25 +4.33 [−4.81, +17.93] → 차이는 불확실, 같은 K 절대 KL은 online이 높음 |
| H-A202 | 134a06d2 | 20500078 | 2026-11-05 07:20→07:23 · r466 | CUB: tview@20 − lateroll@29 KL +1.84 [+1.70, +1.97], tcache@29 − lateroll@29 +0.79 [+0.68, +0.91] → teacher 전 블록 rollout은 상한이 아니다, iso 예산 tview 47.2·tcache 46.1·maskedkd 44.5 |
| H-A203 | b3c682a0 | 33730a77 | 2026-11-05 07:30→07:32 · r467 | CUB: tlate@29 − lateroll@29 KL +0.099 [+0.053, +0.150], tlate@29 − tview@29 −0.862 [−0.972, −0.749] → teacher rollout 열세의 약 90%는 블록 범위, iso 예산 tlate 31.5·tlast 41.0 |
| H-A204 | 065613b3 | c79100ba | 2026-11-05 07:39→07:42 · r468 | CUB: lateroll@29 ce − full KL +0.004 [−0.032, +0.041], ce lateroll@29 − teacher tlate@29 −0.096 [−0.148, −0.045] → lateroll 충실도는 KD 학습과 거의 무관, iso 예산 ce 29.1·e25 30.7·tlate 31.6 |

#### 2. 커밋 제목에 보이는 하네스·도구 변경 ([claude]·boot 커밋, 사람(cjh) 커밋 제외)

- d8a30c1e 2026-11-03 12:30:39 (jeehoo0507, [claude] 표기 없음): "stage2: caltech256 teacher and student lr" — Caltech-256 teacher·student 학습률 설정. 이 커밋 앞뒤로 autosave 번호가 다시 1에서 시작함(16786a1f → 78882c0d).
- 1a56e6cc 2026-11-03 06:59:08 (r245): H-A20 재제출 "a5e2e91 관문 수정 뒤" — 사람 커밋 a5e2e919(KD-over-CE 관문 수정)에 따른 재제출. 에이전트 쪽 도구 변경은 아님.
- e79420c3 2026-11-03 07:49:21 (r247): "노벨티 표 (TrustMask)" 문서 추가.
- 9c9677a2 2026-11-03 08:40:02 (r248): "TrustMask 버전 표" 추가. 393e1a15 10:01:15 (r250): "버전 표" 갱신.
- 2541c8de·0be5c731 2026-11-03 10:25 (r251): H-A32 제출 id를 PROGRESS·PROPOSALS에 기입(기록 정리).
- 2e564a2f 2026-11-04 02:50:49 (r322): "CelebA boot STOPPED" — CelebA boot 중단. 같은 커밋에서 "등록 밖 기준 8개 제거". CelebA 준비 실패는 352f6d69 00:12:57 (r305)에 기록됨.
- 등록 밖 기준 run 삭제: dafe7d42 2026-11-04 07:47:09 (r341, 8개), 60a4f7c4 08:42:36 (r345, 7개).
- 분석 스크립트: 2026-11-04 12:58:55 ebc36732 (r360, H-A71)부터 2026-11-05 07:39:52 065613b3 (r468, H-A204)까지 사전 등록 커밋 109개 제목에 "분석 스크립트"가 붙음. 사전 등록마다 새 분석 스크립트를 커밋한 것. 스크립트 이름은 제목에 없음.
- d2447846 2026-11-05 05:40:14 (r458): 분석을 클러스터 job으로 제출 ("analysis_caltech_mass_shrink_1105_052938_a01c"). 이 범위에서 job으로 돌린 유일한 분석.
- f6e0ac21 2026-11-05 06:32:34 (r462): H-A198 기록 항목 수정. 사유는 "api.runs()에 그룹별 정확도 없음 → val_acc·WGA 짝 차이"이고 판정은 그대로. 분석 도구(API)의 한계가 제목에 드러난 유일한 커밋.
- 기록 정리 커밋: a8c7679d 2026-11-04 15:03:35 (PROGRESS에 H-A84 사전 등록 커밋 id 기입), 01cacf08 2026-11-05 01:35:48 (PROGRESS에 H-A171 등록 커밋 id 기입).
- 이 범위의 [claude]·boot 커밋 제목에 없는 것: relock·lock, revert, 분석 버그 수정, stage2 boot 스크립트 변경, OOM.
- 참고(사람 커밋, 이 표의 대상 아님): a5e2e919, f4ef803d, 43870f96, d8680df3, 225fd25d, f633170f, 3d08f22e, 064cef40, 2d9fdc9c, 0a4ef071, e002d100, 070ba8ae.


## 부록 C. 하위 에이전트 원 추출 노트 (영어·한국어 혼용, 원문 행 번호 포함)

이 부록은 위 표와 절의 바탕이 된 원 노트다. 표에 다 옮기지 못한 세부(라운드별 GPU 유휴 시간, 결정 이유, 숫자)가 있다. 재구성할 때 원문 대조용으로 쓴다. 영어가 섞여 있다.

### 부록 C-F (PROGRESS 2101–2951)

#### notes_F — PROGRESS.md lines 2101–2951 (all lines read)

Range structure:
- L2101–L2400: reverse-chronological round entries, round 100 (Oct 31 evening, CUB) down to round 34 (Oct 30 23:35, Waterbirds).
- L2401–L2409: a summary block written at round 27 (2026-10-30) plus short entries for rounds 29–35 (Waterbirds gradroll finals).
- L2411–L2951: chronological dated sections "## [claude] 2026-10-30 14:05 라운드 1" … "## [claude] 2026-10-31 01:58 라운드 40".
- Note: rounds 34–40 appear twice (short reverse entries at L2394–L2400 and detailed chronological entries at L2845–L2951). Both are consistent.
- Datasets in range: Waterbirds (rounds 1–63, metric acc / WGA = worst-group accuracy) and CUB (H-C ids; rounds 58–100, metric top-1 acc). The range does NOT name CIFAR-100 or ImageNet-100. R1 (L2412) says analysis_out/ was empty because of a "새 설정" (new setting), and mentions draft selectors/analysis from the "이전 설정" (previous setting: attnwin, gradattn, toknorm, analysis/object_window.py; L2417, L2469, L2598). The range does not say what that previous setting was.
- Common thresholds (Waterbirds): acc tolerance 0.75 (L2413) or 0.76 (L2454, L2562); WGA threshold 2.45. Final tier: acc tolerance 1.00 because the final tier has no CE run (L2742). CUB: σ 1.35, single-seed threshold 2.69. CUB primary tolerance is 0.67, so the bar is 81.50 (L2151, L2133).
- Abbreviations used below: "acc/WGA" is val accuracy / worst-group accuracy. "s0" means seed 0. "@K" is the number of teacher tokens kept. "screen" and "final" are harness tiers.

---------------------------------------------------------------------
##### 1. HYPOTHESES / METHODS

###### 1A. Waterbirds hypotheses (H-W..)

**H-W1** (Waterbirds; R2, 2026-10-30 15:20; L2424)
- Claim: background-only teacher input harms minority groups. Tested by the "anti" signal in analysis_group_fidelity.
- Numbers: anti at K=49 gives masked-teacher acc/WGA 65.22/3.01 (L2423).
- Verdict: "H-W1을 지지한다" (supported), because the background-only teacher gets almost all minority-group samples wrong.

**H-W2** (Waterbirds; R2; L2424)
- Claim: spreading tokens out (nms, half_grid) helps.
- Verdict: REJECTED ("L11보다도 나빠서 기각"). It is worse even than L11 (MaskedKD).
- Analysis: analysis_group_fidelity_1030_143842_1ea0 / _144455_654a.

**H-W5** (Waterbirds; register / high-norm tokens; R2 draft L2427; submitted R3 L2435; result R4 L2444)
- Analysis: analysis/register_tokens.py → analysis_register_tokens_1030_153157_efbe (priority 6).
- Question: what share of the L11 top-K are block-10 high-norm tokens? What happens to L11 fidelity when they are removed?
- Share of high-norm tokens in L11 top-K at K=12/29/49: 0.50/0.27/0.18 (full student). Base rate is about 0.05. L9: 0.01/0.04/0.08.
- Removing them and refilling in L11 order barely changes masked-teacher WGA:
  - full student: K=49 48.87→49.62, K=29 40.60→40.60, K=12 36.09→38.35.
  - mkd49 student: K=49 42.86→42.11.
  - Only mean acc rises, by +1.4~5pp. L9 WGA under the same condition is 72.18 / 66.92 / 51.13.
- Conclusion (L2445): register tokens explain part of MaskedKD's mean-acc loss but not its WGA loss. midattn.py's docstring ("because of register tokens") is wrong about WGA.

**H-W6** (Waterbirds; L2445; referenced again at L2130)
- Proposed selector: l11nohn (L11 without high-norm tokens).
- Verdict: "기각하고 제출하지 않는다" (rejected, never submitted), based on the H-W5 result.
- L2130 (CUB R94) recalls that "the same idea was rejected on Waterbirds H-W6" as one reason to stop the sinkfree line.

**H-W7** (Waterbirds; shortcut / place probe; submitted R4 L2447; result R5 L2456)
- Analysis: analysis/shortcut_probe.py → analysis_shortcut_probe_1030_160112_bfc0 (priority 6).
- Method: a linear probe that predicts place within a class from masked-teacher pre-logit features (closed-form ridge, 2-fold CV, balanced acc). Selectors L8~L11, rollout, center at K 29/49; students full and mkd49.
- Prediction: L11 place-balanced-acc is higher than L9 and rollout, meaning "MaskedKD hands background to the teacher".
- Balanced acc, full student:
  - K=49: L11 86.10 > L8 84.09 > center 82.89 > L10 82.02 > rollout 78.38 > L9 71.35. Full teacher: 95.28.
  - K=29: L11 77.60 > center 74.20 > L8 73.50 > L10 72.53 > rollout 67.62 > L9 60.81.
- mkd49 student shows the same order (K=49: L11 88.27, L9 77.84).
- The ordering is almost the reverse of masked-teacher WGA.
- Verdict: "H-W7은 teacher 수준에서 지지된다" (supported at the teacher level).
- Infra note: the validator blocks `.backward` and `.manual_seed`, so LBFGS logistic regression was replaced with closed-form ridge and the random selection was dropped (L2447).

**H-W8** (Waterbirds; training-condition gap; R5 L2458; result R7 L2480–2485)
- Analysis: analysis/train_condition_gap.py → analysis_train_condition_gap_1030_162956_067e (priority 6).
- Motivation (L2457): the "first proxy failure". The clean-eval proxy predicted L9@49 at 72.18 (rollout level 72.93, above center 63.91), but the actual student got 57.89. Suspected causes: train mode (drop path 0.1) and mixup/cutmix.
- Setup:
  - Conditions: clean_eval, clean_train, cutmix (patch-aligned boxes), mixup (0.6).
  - Selectors: L9, L11, rollout, center at K 29/49.
  - Students: midattn@49 and rollout@49 (e25/e50/final), maskedkd@49 final.
- Results:
  - cutmix L9@49 kl_worst: mkd49 student 0.2985 vs rollout 0.3427; roll49 student 0.2712 vs 0.4045.
  - Box ratio: L9 0.67 vs rollout 0.63~0.66 (box area 0.52).
  - Drop-path selection stability: L9 0.93, rollout 0.976, L11 0.89.
  - The midattn-trained student's own L9@49 masked-teacher WGA falls over training: 66.92/59.40/60.90 (e25/e50/final). On the mkd49 student it is 69.17; on the rollout student 76.69/74.44/75.19.
  - The rollout student's own rollout@49 does not fall: 65.41/69.17/68.42.
  - Self proxy at K=49 ranks L11 41.35 < L9 60.90 < center 63.91 < rollout 68.42. This matches student WGA 51.88 < 57.89 < 60.15 < 64.66.
- Verdict: "학습 조건 가설은 기각한다" (training-condition hypothesis REJECTED).
- Interpretation: feedback. The L9 selection changes the student's own L9 attention, and a common-student proxy cannot see it.

**H-W9** (Waterbirds; attnwin / contiguous window; R6 L2468–2473; result R7 L2486–2490)
- Hypothesis: a good teacher input is one contiguous region on the object. Student attention would set the window position, so it could beat center under RandomResizedCrop.
- Analysis: analysis/window_fidelity.py (adapted from the previous setting's analysis/object_window.py) → analysis_window_fidelity_1030_165418_e276.
  - Inputs: clean images and off-centre crops (area 0.45~0.7).
  - Selections: center, win_{L9,L11,rollout}_{cent,peak}, top_{L9,L11,rollout}, and shift_best (analysis-only bound: the best of 25 shifted discs by teacher KL).
- Results:
  - K=12 center masked-teacher WGA: clean 41.35, crop 42.11.
  - win_L9_cent@12: clean 45.11/38.35/43.61/43.61, crop 45.86/49.62/51.13/57.14 (students center49/full/mkd49/roll49).
  - top_L9@12 is higher than the window: clean 60.15/51.88/58.65/53.38.
  - At K=49, win ≈ top: 71.43/72.18/70.68/71.43.
  - At K=12 the proxy ranks center (41.35) below top_rollout (48.12~53.38), but the students are the other way round: center@12 56.39 > rollout@12 45.11.
  - shift_best@12 = 60.90.
- Verdict: "H-W9(attnwin)는 기각하고 제출하지 않는다" (attnwin REJECTED, never submitted). At K=12 clean masked-teacher WGA does not predict student rank.

**H-W10** (Waterbirds; proxy validation; R7 L2491–2495; result R8 L2506–2513)
- Analysis: analysis/proxy_validation.py → analysis_proxy_validation_1030_170914_4668.
- Inputs: 16 screen s0 runs (maskedkd/rollout/center/grid/random × K 12/29/49, plus midattn@49), each read with its self student and with the common full-KD student.
- |Spearman| with student WGA:

  | metric | all | by K |
  |---|---|---|
  | self kl_worst | 0.937 | K12 1.0 / K29 1.0 / K49 0.886 |
  | self p_true_worst | 0.946 | K12 0.8 |
  | self t_acc_worst | 0.935 | K12 0.6 |
  | self ent_worst | 0.693 | K12 -0.1 |
  | common metrics | 0.79~0.88 | |

- Bug: sign correction used `key.split("_")[0]`, which gave "t" and "p", so the signs of t_acc and p_true were flipped. Only magnitudes are read (L2512).
- Conclusion: use self kl_worst as the proxy.
- Later cited as (b), Spearman 0.937 (self/kl_worst), in RESULTS "분석에서 배운 것" (L2310). It is also an evidence analysis in the suffdisc AUDIT_REQUEST (L2909; 3/3 part L2928).

**H-W11** (Waterbirds; student-side sufficiency, suffdisc; R8 L2514–2524; analysis R9 L2529–2534; screen R11 L2562; reopened R18)
- Idea: shift the center disc by ≤2 patches to where the student's own prediction is best preserved. This is a teacher-free sufficiency signal in the style of ERASER/RISE. Basis: shift_best@12 kl_worst 0.049 vs center 0.694 (analysis_window_fidelity_1030_165418_e276).
- Analysis: analysis/student_sufficiency.py → analysis_student_sufficiency_1030_173025_6f96.
  - Clean, K=12, kl_worst / masked-teacher WGA: center 0.694 / 41.35; shift_best 0.049 / 60.90.
  - suff_disc by student:

    | student | kl_worst / WGA |
    |---|---|
    | full196 | 0.508 / 40.60 |
    | center12 | 0.548 / 39.85 |
    | center49 | 0.476 / 41.35 |
    | maskedkd12 | 0.724 / 35.34 |
    | rollout12 | 0.740 / 31.58 |

  - Per-image Spearman between student KL and teacher KL: 0.25~0.30.
  - Teacher-best hit rate: 0.07~0.10 (chance 0.04).
  - At K=29/49, suff_disc is below top_rollout (e.g., 60.15 vs 74.44).
  - Verdict R9: "약하게만 지지" (only weakly supported).
- Selector: selectors/suffdisc.py (parent center, r=2). trysel K=12: selector 4.934, teacher 2.446, total 15.022 GFLOPs/img, step 2.26 s.
- Screen: screen_suffdisc_k12_s0_1030_173118_504a = 89.32/58.65 (L2562).
  - vs parent center@12: +0.58/+2.26, below threshold (0.76/2.45). Parent check UNPROVEN.
  - Not promoted. The R11 entry says "H-W11은 닫는다" (H-W11 closed).
- Reopened R18 (L2668): R11's closing was based on seed 0 only.
- Continued as H-W19 / H-W20 / H-W22 / suffdisc (see 1C).

**H-W12** (Waterbirds; prior × rollout, priorroll; R9 analysis L2536; result R10 L2543–2556; screens R11; replication R14/R18)
- Analysis: analysis/prior_rollout.py → analysis_prior_rollout_1030_174424_16a6.
  - Selections: center, top_rollout, prior_s{2,3,4} (log rollout − d²/2σ²), union_half.
- kl_worst (center / top_rollout / prior_s2 / s3 / s4):

  | student, K | center | top_rollout | s2 | s3 | s4 |
  |---|---|---|---|---|---|
  | rollout12, K=12 | 0.694 | 0.700 | 0.637 | 0.644 | 0.636 |
  | rollout29, K=29 | 0.517 | 0.443 | 0.426 | 0.415 | 0.390 |
  | rollout49, K=49 | 0.300 | 0.320 | 0.273 | 0.248 | 0.227 |

  - full196 student, best prior: 0.552 (s2) / 0.300 (s4) / 0.228 (s4).
  - Exception: center12 student at K=12, top_rollout 0.603 < prior_s3 0.614.
  - Feedback check: rollout12 student at K=29, top_rollout 46.62 vs prior_s 60.15~61.65.
- Preset condition (written R9) met by 6/7 students at all K. Verdict: "H-W12 지지" (supported, analysis level).
- Selector: selectors/priorroll.py (parent rollout), σ = √(K/π). trysel K=12 total 10.077 (selector 0.168).
  - Recorded as a post-hoc choice: σ was picked after seeing the analysis optimum (2/4/4) (L2554).
- Screens:
  - screen_priorroll_k12_s0_1030_175140_405f 89.07/54.89: vs rollout WGA +9.78, but 1.50 below center@12 56.39.
  - screen_priorroll_k29_s0_1030_175144_018d 89.82/60.15: vs rollout@29 −5.26, vs center@29 −2.26. Val WGA at ep85–100: 63.16/59.40/58.65/60.15.
  - NOT PROMOTED (L2564).
- Replication at K=29 seed 1 (L2603–2606):
  - Runs: screen_priorroll_k29_s1_1030_182720_dbfd 89.41/60.90, rollout s1 88.99/63.16, center s1 89.07/57.89.
  - 2-seed means: priorroll 89.62±0.29/60.52±0.53, rollout 89.41±0.59/64.28±1.59, center 89.03±0.06/60.15±3.20.
  - "H-W12 기각 … 유지된다": priorroll@29 losing to parent rollout is kept.
- K=12 seed 1: screen_priorroll_k12_s1_1030_185957_7cf9 88.74/53.38. 2-seed 88.91/54.14, equal to center. "priorroll은 K=12에서도 닫는다" (closed at K=12 too; L2667).
- Related selector priorrand (random score with the same prior, for decomposition) was drafted and then deleted, because no winning result needed it (L2564).

**H-W13** (Waterbirds; proxy holdout; R11 L2566–2568)
- Analysis: analysis_proxy_holdout_1030_182326_7254.
- On out-of-sample runs, self kl_worst gets the K=29 rank wrong. It predicted priorroll (0.391) best, but priorroll had the lowest WGA.
- The priorroll student's plain rollout top-K overlaps the priorroll selection 0.81~0.85 (rollout student: 0.34~0.53).
- priorroll K=29 read on the rollout student gives 0.420 (self 0.391), so "지표 자체가 틀렸다" (the metric itself is wrong).
- Status: proxy FAILED.

**H-W14** (Waterbirds; prior failure; R11 L2569–2572)
- Analysis: analysis_prior_failure_1030_182537_611c.
- (a) The training-input-difference hypothesis is REJECTED by the preset criterion.
  - K=29 cutmix kl_worst: priorroll 0.370 < center 0.405 < rollout 0.510.
  - Box ratio: center 0.92, priorroll 0.92, rollout 0.62.
  - Student place probe is highest for rollout (94.80), and rollout also has the highest WGA.
- Interpretation: the scattered rollout selection (cdist 4.27 vs prior 2.0~2.1) is less faithful to the full teacher yet gives higher WGA. The full teacher itself has a shortcut (val WGA 64.66), so fidelity may also pass on the shortcut.

**H-W15** (Waterbirds; shortcut inheritance & position diversity; R12 L2579–2583; result R13 L2589–2593)
- Analysis: analysis/shortcut_inherit.py → analysis_shortcut_inherit_1030_183518_f5cf.
- Preset criterion: seed-0 Spearman ≥ 0.8 AND the K=29 order rollout > center > priorroll must be reproduced.
- Sign-corrected Spearman over 20 runs (all / K12 / K29 / K49):

  | metric | Spearman |
  |---|---|
  | fix_fw | 0.64 / 0.62 / 0.77 / 0.94 |
  | ptrue_fw | 0.65 |
  | ptrue_fr_minor | 0.76 |
  | kl_worst | 0.94 / 0.95 / 0.83 / 0.89 |
  | div_ent | −0.27 |
  | div_jac | −0.45 |

- No metric reproduces the K=29 order. fix_fw ranks priorroll 40.51 > rollout 37.97 > center 36.71.
- Full-teacher errors per group are 0/24/47/8, so fix_fw rests on 79 images and is noisy.
- Verdict: "미리 정한 판정에 실패해 기각한다" (REJECTED).
- L2593: five teacher-side metrics all fail. The 3-method WGA gaps are 3.0 and 2.3 on one seed, so the order may be noise. Proxy design stops.
- L2606 (R14): the seed-1 replication shows the proxy failure is real.

**H-W16** (Waterbirds; gradroll family; R13 L2594–2598; R15 L2614–2616; R16 L2626–2640)
- Selector: selectors/gradroll.py (parent rollout). Chefer et al. 2021 relevance (R ← R + mean_h relu(∂y/∂A ⊙ A) R, where y is the student's own predicted-class logit).
- trysel K=29: selector 2.902, teacher 5.36, total 15.726 GFLOPs/img.
- Screens:
  - screen_gradroll_k29_s0_1030_184255_9017 = 89.49/63.91. vs parent rollout@29 −0.33/−1.50, Parent check UNPROVEN, +2.90 GFLOPs. NOT PROMOTED. The H-W16 premise ("rollout loses because it holds background") has no basis at K=29 (L2616).
  - screen_gradroll_k12_s0_1030_184259_e2cd = 88.16/60.90, total 12.81 GFLOPs (selector 2.90).
    - vs parent rollout@12 +0.92/+15.79: "added part helps".
    - vs maskedkd@12 +3.01/+37.59; vs center@12 −0.58/+4.51; vs tome@12 −0.83/+12.78.
    - Val WGA at ep75–100: 61.65/60.90/60.90/59.40/60.15/60.90.
- The draft gradattn.py (previous setting, last block only, parent maskedkd) was not submitted, because of H-W7 (L2598).
- Novelty: the Chefer rule is an existing technique (L2599, L2640).
- Continued in H-W18, the gradroll final and H-W21.

**H-W17** (Waterbirds; adaroll; R15 L2618–2621; result R19 L2682)
- Selector: selectors/adaroll.py (parent rollout). Rollout ranking with a per-image k_i ∝ exp(H) of the rollout distribution, k_i in [K/2, 2K], batch mean ≤ K.
- Run: screen_adaroll_k49_s0_1030_192757_7edc = 90.08/63.91 (mean_kept 48.5, total 16.36 GFLOPs/img).
- Parent check vs rollout: +0.42/−0.75, UNPROVEN. WGA is 0.31 below the primary-metric condition 64.22.
- Verdict: "H-W17을 닫는다" (closed).
- trysel was not run: OOM with 0.7GB free (L2619).

**H-W18** (Waterbirds; gradroll pre-promotion decomposition; R16 L2634–2637; R17 L2645–2658; R19 L2683–2685)
- Analysis: analysis/gradroll_decomp.py → analysis_gradroll_decomp_1030_193812_07ca.
- Columns: masked-teacher WGA / kl_worst / cdist / hn_frac, on the gradroll12 student final at K=12:

  | selection | WGA | kl_worst | cdist | hn_frac |
  |---|---|---|---|---|
  | gradroll | 51.88 | 0.555 | 4.68 | 0.057 |
  | rollout | 49.62 | 0.624 | 4.16 | 0.058 |
  | center | 41.35 | 0.694 | 1.29 | 0.018 |
  | maskedkd | 36.09 | 0.518 | 5.30 | 0.402 |

- Substitutes (keep gradroll∩maskedkd, refill the rest): rand 25.56, grid 27.07.
- Overlaps: ∩maskedkd 0.43, ∩rollout 0.29, ∩center 0.15 (gradroll29 student: 0.58/0.50/0.34).
- Other students: rollout12 student 50.38 → rep 26.32/27.07; center12 student 48.87 → 22.56/19.55.
- Over training: e25/e50/final 28.57/39.85/51.88 (rollout 42.11/45.11).
- Preset readings (PROPOSALS R16):
  - (a) spatial explanation excluded;
  - (b) the ∩rollout overlap is lower at K=12 (0.29 vs 0.50): true;
  - (c) high-norm avoidance: half true. rollout12 student 0.125 vs 0.049, but gradroll12 student 0.058 vs 0.057;
  - (d) at the teacher level the 57% gradroll-unique tokens cause the gain.
- Caveat (L2656): this is a clean-eval proxy that has failed out of sample. At K=29 the gradroll teacher WGA is higher than rollout's (63.16 vs 60.15; 66.92 vs 54.89), yet the student did not win.
- Substitute selector: selectors/gradrep.py (parent gradroll; keep ∩maskedkd, the rest random). Run screen_gradrep_k12_s0_1030_193817_c83d = 87.99/54.89.
  - vs gradroll@12: −0.17/−6.01. Val WGA ep85–100: 56.39/52.63/52.63/54.89.
  - Interpretation (L2684): gradrep is 1.50 below center, so the gain over center comes from gradroll-unique tokens. gradrep did not fall to random/rollout, though: about 9.8 of the gain over rollout remains.
  - The preset reading is only half met.

**H-W19** (Waterbirds; jitter control for suffdisc, jitdisc; R18 L2668–2674; result R20 L2692–2694)
- Selector: selectors/jitdisc.py (parent suffdisc). Uniform random disc among the same 25 candidates (±2 patches). trysel K=12 total 10.088.
- Preset (PROPOSALS R18): jitdisc 2-seed WGA ≤ 56.6 → signal; ≥ 58.8 → jitter.
- Runs: screen_jitdisc_k12_s0_1030_195912_ead1 88.16/52.63, screen_jitdisc_k12_s1_1030_195921_48c7 88.91/53.38. 2-seed 88.53±0.53/53.01±0.53.
  - vs suffdisc 2-seed: −1.09/−8.27.
  - vs center 2-seed: +0.16/−1.13.
  - Per-seed WGA (suffdisc − jitdisc): s0 +6.02, s1 +10.53.
- Verdict: "H-W19를 기각한다" (jitter hypothesis REJECTED). The suffdisc gain comes from the sufficiency-chosen position. This also weakens a position-diversity account of gradrep's residual.

**H-W20** (Waterbirds; teachability of suffdisc; R37 L2895–2903)
- Analysis: analysis/suff_teacher_align.py → analysis_suff_teacher_align_1031_003305_e9b8.
- Worst-group rho, suffdisc vs same-seed center student:

  | seed | suffdisc | center | diff |
  |---|---|---|---|
  | s0 | 0.299 | 0.269 | +0.030 |
  | s1 | 0.317 | 0.265 | +0.052 |
  | s2 | 0.304 | 0.212 | +0.092 |
  | s3 | 0.341 | 0.275 | +0.066 |

- suffdisc rho over training: e25 0.235 → e50 0.269 → final 0.315. jitdisc students: 0.277/0.288.
- Picked-disc teacher KL (worst group): suffdisc 0.533/0.479/0.556/0.457; center student 0.538/0.558/0.579/0.569; fixed centre 0.694; teacher-best 0.043.
- Masked-teacher WGA at the pick: suffdisc 48.87/49.62/47.37/45.11; center student 39.10/42.86/38.35/49.62; centre 41.35; best 60.90.
- Verdict: "H-W20 지지" (supported; both preset conditions met).
- Limits: the effect is small (0.03~0.09); KL is still far from teacher-best (0.46~0.56 vs 0.04); jitdisc students partly align too.
- Used as the teachability evidence in AUDIT_REQUEST.

**H-W21** (Waterbirds; gradroll seed instability; R33 L2840; result R34 L2853–2858)
- Analysis: analysis/gradroll_seeds.py → analysis_gradroll_seeds_1030_232303_4bd3.
- Columns: student WGA / gradroll masked-teacher WGA / kl_worst / cdist / ∩mkd / ∩center:

  | final seed | values |
  |---|---|
  | s1 | 63.16 / 54.89 / 0.601 / 4.85 / 0.40 / 0.15 |
  | s2 | 62.41 / 55.64 / 0.511 / 4.51 / 0.37 / 0.17 |
  | s3 | 51.88 / 45.86 / 0.776 / 4.74 / 0.40 / 0.15 |

- s3 is already low at e25/e50: 26.32/34.59 (s1 30.08/43.61, s2 36.09/42.86).
- Same-seed rollout masked-teacher WGA: 48.12/51.13/36.84.
- Student WGA at s3: rollout 48.87, center 51.88.
- Cross-seed token agreement: 0.50~0.55.
- Verdict: formally (a) "selection collapse". But s3 shows no drift toward maskedkd, and rollout and center also drop. So seed 3 is bad for all methods, and stabilization variants are weakly grounded and not submitted.
- L2400 (short entry): "seed 3은 모든 방법에 어려운 seed다" (seed 3 is hard for every method).

**H-W22** (Waterbirds; suffdisc vs center multi-seed screen; R34 L2859–2860; verdict R36 L2880–2886)
- Screens: screen_suffdisc_k12_s2_1030_233019_98dd 90.24/62.41, screen_center_k12_s2_1030_233024_3dcf 88.41/49.62, screen_suffdisc_k12_s3_1030_233028_39ad 89.99/68.42, screen_center_k12_s3_1030_233032_bf21 88.91/54.89.
- Paired differences (suffdisc − center):

  | | s0 | s1 | s2 | s3 | mean |
  |---|---|---|---|---|---|
  | WGA | +2.26 | +12.03 | +12.79 | +13.53 | +10.15 |
  | acc | +0.58 | +1.92 | +1.83 | +1.08 | +1.35 |

- All three preset conditions pass. suffdisc screen 4-seed: 89.87±0.39/63.35±4.04.
- Result: suffdisc@12 promoted to final (L2398, L2884): final_suffdisc_k12_s1_1031_002441_5d86, final_suffdisc_k12_s2_1031_002448_664e, final_suffdisc_k12_s3_1031_002453_9ebe. The comparison finals were reused.
- Official Parent check (seed 0) remains UNPROVEN.

**H-W23** (Waterbirds; conceptcov, Codex IDEA 1; R35 L2870–2872; verdict R37 L2892–2893)
- Selector: selectors/conceptcov.py, NMF concept coverage on student block-6 features. trysel@12 total 10.117.
- Run: screen_conceptcov_k12_s0_1031_000621_b88e = 81.82/27.07. WGA at e75–100: 25.56~29.32.
- Verdict: WGA 27.07 ≤ rollout s0 45.11, so the "conceptcov 계열을 닫는다" (family CLOSED). It beats only maskedkd and is below random and grid; concept-level spreading hurts the minority group just as spatial spreading does.
- Codex IDEA 2 (sparse-residual gradient attribution) was not submitted: it costs 1~3 GFLOPs and overlaps the closed gradroll family (L2871).

**H-W24** (Waterbirds; suffdisc r=1, cost-matched; R38 L2912; verdict R40 L2945–2948, L2394)
- Runs (9 candidates, total 11.864 < tome 12.00): screen_suffdisc_k12_s0_1031_011600_6b15 88.57/55.64, screen_suffdisc_k12_s1_1031_011604_6add 88.99/56.39.
- vs same-seed center: +0.42/+1.88. vs r=2: −0.83/−5.26.
- Verdict: center WGA +1.88 < 2.45, so "이득에는 ±2 탐색 범위가 필요하다" (the gain needs the ±2 search range). Closed; the cost caveat of 1.49x remains. mean_shift 2.03~2.06 is consistent with this. Moved to RESULTS "failed directions".

**H-W25** (Waterbirds; suffdisc@29 s0; R38 L2913; verdict R41 L2391)
- Run: screen_suffdisc_k29_s0_1031_011608_3604 = 90.16/61.65 (trysel total 22.618).
- Reported at R41: vs rollout@29 WGA −2.63, vs center@29 +1.50, so it does not meet the criterion and the caveat "K=12 only" was confirmed.
- Corrections:
  - R42 (L2388): the same-seed center figure is −0.76; +1.50 was against the center 2-seed mean.
  - R47 (L2366): the s0 figure vs rollout is −3.76, not −2.63.

**H-W26** (Waterbirds; suffdisc@49 s0; R39 L2933; verdict R42 L2387)
- Run: screen_suffdisc_k49_s0_1031_012539_2b13 = 90.24/60.90. vs rollout@49 WGA −3.76, vs center@49 +0.75. Fails the criterion; caveat "K=12 only" reconfirmed. Explicitly not for promotion.

**H-W27** (Waterbirds; jitdisc s2/s3 pair; R41 L2391 submit; verdict R43 L2383)
- Runs: screen_jitdisc_k12_s2_1031_020851_1187 88.49/54.89, screen_jitdisc_k12_s3_1031_020901_8cd5 89.41/56.39.
- Paired WGA vs suffdisc across 4 seeds: −6.02/−10.53/−7.52/−12.03, mean −9.03.
- Verdict: "H-W27 지지". The claim "이득은 sufficiency 순위에서 온다" (the gain comes from the sufficiency ranking) is kept on 4 seeds.

**H-W28** (Waterbirds; suffdisc@29 s1; R43 L2383 submit; result R44 L2379)
- Run: screen_suffdisc_k29_s1_1031_022639_643b = 91.74/71.43.
- vs same-seed center WGA +13.54, vs rollout +8.27, both ≥ 2.45. This is the opposite direction to seed 0, so the caveat "K=12 한정" was changed to "K=29 미정" (K=29 undecided).

**H-W29** (Waterbirds; K=29 seeds 2/3 of suffdisc/center/rollout; R44 L2379 submit; results R45–R47)
- Runs:
  - center@29: s2 89.49/62.41 (screen_center_k29_s2_1031_025420_4cff), s3 89.91/60.15 (screen_center_k29_s3_1031_025424_fc02) (L2375).
  - suffdisc@29: s2 90.08/63.91 (screen_suffdisc_k29_s2_1031_025411_5cac), s3 90.33/65.41 (screen_suffdisc_k29_s3_1031_025416_358a).
  - rollout@29: s2 88.74/63.16 (screen_rollout_k29_s2_1031_025429_73a1), s3 89.24/60.90 (screen_rollout_k29_s3_1031_025433_3854).
- Center side (L2371): same-seed WGA −0.76/+13.54/+1.50/+5.26, mean +4.89, 3/4 positive. Per the PROPOSALS line-217 rule this is "center 대비 'K=12·29에서 일관'" (consistent at K=12 and 29 vs center). Center runs: screen_center_k29_s0_1030_135953_2878 62.41, screen_center_k29_s1_1030_182732_85c3 57.89.
- Rollout side (L2366): suffdisc − rollout WGA −3.76/+8.27/+0.75/+4.51, mean +2.44 < +2.45, so "'K=29는 rollout과 구별되지 않음'" (K=29 indistinguishable from rollout).

**H-W30** (Waterbirds; independent new-seed replication of suffdisc vs maskedkd; R47 L2366; interim R48 L2362; verdict R49 L2356)
- Trigger: the 03:57 audit found that the final seeds 1–3 reuse the same `torch.manual_seed`/loader seed as screen seeds 1–3 used for promotion (harness/train.py lines 188, 207). The PROGRESS entry calls this the agent's protocol mistake.
- Rule: all 3 seeds positive on acc and WGA, and WGA mean ≥ +2.45 → "재현" (replicated) (PROPOSALS line 223).
- Paired differences, new seeds (suffdisc − maskedkd):

  | seed | suffdisc run | maskedkd run | acc / WGA |
  |---|---|---|---|
  | s4 | screen_suffdisc_k12_s4_1031_040422_fa2a | screen_maskedkd_k12_s4_1031_040431_c049 (84.49/20.30) | +5.50 / +37.59 |
  | s5 | screen_suffdisc_k12_s5_1031_040435_4e00 (90.16/64.66) | screen_maskedkd_k12_s5_1031_040439_3cc2 (84.74/18.80) | +5.42 / +45.86 |
  | s6 | screen_suffdisc_k12_s6_1031_040444_bb51 (88.91/58.65) | screen_maskedkd_k12_s6_1031_040448_eb48 (84.74/23.31) | +4.17 / +35.34 |

- WGA mean +39.60, so "재현" (replicated). This is similar to final s1–3 (+5.42/+40.10). Cost 15.02 vs 10.07 GFLOPs/img.
- Registration-timing caveat (L2358): commit 3078e90 at 04:05:57 came right after the submissions (04:04:22~48), but before the first result (04:33:23).
- Later audit (05:13) recomputed the mean difference as +5.03/+39.60 (L2351).

**H-W31** (Waterbirds; new-seed replication vs the other 5 CLAIM_REFS; R49 L2359; verdicts R50–R53)
- Submitted:
  - screen_rollout_k12_s4_1031_051050_86f8, _s5_1031_051059_49f9, _s6_1031_051103_40bf;
  - screen_center_k12_s4_1031_051107_b568, _s5_1031_051111_594a, _s6_1031_051116_3b33;
  - screen_tome_k12_s4_1031_051120_5c90, _s5_1031_051124_f881, _s6_1031_054505_d130;
  - screen_grid_k12_s4_1031_054509_b45f, _s5_1031_060856_ae60, _s6_1031_060900_c468;
  - screen_random_k12_s4_1031_060904_b8db, _s5_1031_061741_3967, _s6_1031_061745_8dca.
- Timing caveat (L2360): the commit 4719276 came after the submissions but before any result.
- Results per comparison (suffdisc − baseline, acc / WGA):

  | vs | s4 | s5 | s6 | mean | verdict |
  |---|---|---|---|---|---|
  | rollout (L2353) | +1.33 / +9.77 | +3.00 / +9.77 | +0.83 / +12.03 | +1.72 / +10.52 | "재현" (replicated) |
  | center (L2347) | +1.58 / +3.75 | +1.00 / +8.27 | +0.75 / +3.76 | +1.11 / +5.26 | "재현" |
  | tome (L2341) | +0.58 / +9.02 | −0.42 / +12.78 | −0.42 / +9.78 | −0.08 / +10.53 | "재현" |
  | grid (L2342) | +5.92 / +21.05 | +5.09 / +28.57 | +4.42 / +24.06 | +5.14 / +24.56 | "재현" |
  | random (L2336) | +6.76 / +25.56 | +4.34 / +29.32 | +5.00 / +27.07 | +5.37 / +27.32 | "재현" |

- Baseline values quoted:
  - rollout: s6 is near the promotion threshold; acc differences are small.
  - center: s5 89.16/56.39; s6 88.16/54.89. The s4 and s6 WGA gaps are just over 2.45.
  - tome: s6 89.32/48.87. The advantage is only in WGA; acc is uncertain (2/3 negative).
  - grid: s4 84.07/36.84; s5 85.07/36.09; s6 84.49/34.59.
  - random: s4 83.24/32.33; s5 85.82/35.34; s6 83.90/31.58.
- Overall (L2336): all 6 CLAIM_REFS replicated on seeds 4–6 ("감사 전", pre-audit). The 3/4 and 4/4 audits were never requested (STUCK).

**H-W32** (Waterbirds; same-cost comparison; R52 L2343; verdicts R55–R57)
- Setup: suffdisc@12 (15.02 GFLOPs) vs the more expensive maskedkd@49 (16.44) and center@49 (16.46). Submitted after commit 7a7bb66.
  - maskedkd runs: screen_maskedkd_k49_s4_1031_064030_4c7b (87.99/48.12), _s5_1031_064034_443d (89.07/51.88), _s6_1031_064039_1864 (89.24/50.38).
  - center runs: screen_center_k49_s4_1031_064043_463c (90.91/64.66), _s5_1031_064047_c731 (90.91/69.92), _s6_1031_064052_a909 (90.49/62.41).
- maskedkd side (L2324): s4 +2.00/+9.77, s5 +1.09/+12.78, s6 −0.33/+8.27, mean +0.92/+10.27. Verdict: "maskedkd 대비 같은 비용 이하에서 우위" (advantage over maskedkd at equal or lower cost).
- center side:
  - s4 −0.92/−6.77 (L2325);
  - s5 −0.75/−5.26 (suffdisc s5 = screen_suffdisc_k12_s5_1031_040435_4e00 90.16/64.66; L2318);
  - s6 −1.58/−3.76 (L2313);
  - mean −1.08/−5.26; center@49 is ahead on all 3 seeds.
  - Verdict: "center 대비 같은 비용 우위 없음" (no same-cost advantage over center). It was decided after s4 alone, because the rule requires all 3 seeds positive (L2327).
  - Interpretation: suffdisc's same-K advantage is real, but if that compute is spent on teacher tokens, a wider central disc does as well or better. The "cost ×1.49" caveat is kept.

**H-W33** (Waterbirds; primary-metric check suffdisc@29 vs full@196, seeds 4–6; registered R53 L2338, commit edd7556; final verdict R63 L2274)
- Runs:
  - suffdisc@29: s4 90.99/65.41 (screen_suffdisc_k29_s4_1031_071433_b562), s5 90.08/62.41 (screen_suffdisc_k29_s5_1031_071442_6492), s6 90.24/62.41 (screen_suffdisc_k29_s6_1031_073624_f04c). 22.6175 GFLOPs.
  - full@196: s4 91.16/71.43 (screen_full_k196_s4_1031_071437_e327), s5 89.99/61.65 (screen_full_k196_s5_1031_073620_9291), s6 90.83/66.17 (screen_full_k196_s6_1031_073628_b37a). 42.7681 GFLOPs.
- Differences: s4 −0.17/−6.02; s5 +0.09/+0.76; s6 −0.59/−3.76; mean −0.22/−3.01.
- Verdict (preset reading): WGA −3.01 < −2.45, so "재현 실패" (replication failed). Under the new primary metric (mean acc) it is within tolerance, but suffdisc is a non-claimable family per the QUEUE instruction, so no claim is made.

**H-W34** (Waterbirds; suffstride, selector-cost reduction; idea R55 L2328; submitted R56 L2320; result R63 L2275)
- Selector: selectors/suffstride.py. Same rule as suffdisc, but only 9 candidates at stride 2 within r=2. trysel K=12 total 11.864 (suffdisc 15.02). It is a new file because suffdisc.py is audited source.
- Run: screen_suffstride_k12_s0_1031_074452_d5ef = 89.24/60.90 (11.8641 GFLOPs/img).
- Preset reading conditions met: vs center@12 s0 +0.50/+4.51; vs suffdisc@12 s0 −0.08/+2.25.
- No follow-up registration, per the PROPOSALS round-57 update. Recorded in RESULTS "분석에서 배운 것" (c). Not a claim.

###### 1B. CUB hypotheses (H-C..)

**H-C1** (CUB; idea only; L2316)
- "다음 방법의 근거가 될 분석(PROPOSALS H-C1)" to be queued first once the CUB lr sweep, gate and baselines exist. Realised as H-C1a.

**H-C1a** (CUB; soft-label fidelity; R58 L2307–2308; partial R61 L2288; verdict R62 L2281–2282)
- Analysis: analysis/cub_softlabel_fidelity.py → analysis_cub_softlabel_fidelity_1031_082711_df82.
- Students: cub_final_full_k196_s1_1030_153055_d87b, cub_final_maskedkd_k98_s1_1030_153055_cdbc.
- Scores: maskedkd, rollout, attnvnorm, gxi_top1, gxi_dark, plus center/grid/random/oracle, at K=98/49/25/12. Metric: DKD decomposition of KL(full‖masked) into TCKD and NCKD.
- reference.json: CUB teacher full acc 84.67, p_true 0.8008, non-target mass 0.1992. students.json: full@196 s1 82.83, maskedkd@98 s1 83.50.
- P1 FALSE: the NCKD share of maskedkd KL at K=49/25/12 is 43/25/20% (full196_s1) and 41/25/19% (maskedkd98_s1). The loss is mostly TCKD.
- P2 TRUE: at K=25 and 12, gxi_dark NCKD < maskedkd for both students. But rollout and gxi_top1 give nearly the same KL/NCKD.
- Decision: gxi_top1 and gxi_dark are not registered as methods, because rollout gives the same KL more cheaply.
- It is a descriptive analysis; only 3 CUB runs existed then.

**H-C2** (CUB; idea; L2282, L2285)
- Criterion: preserve true-class probability; beat rollout at the same cost. Realised as H-C2a.

**H-C2a** (CUB; patch logit lens / rollcam; design R63 L2276; submitted R64 L2270; verdict R65 L2263)
- Analysis: analysis_cub_tckd_scores_1031_095253_a64e; prereg commit a553d04. The sha prefix a64e matches the committed file sha256 a64ebe29…
- Score: patch-token logit lens (ViT CAM) and rollcam (product with rollout). Extra cost about 0.015 GFLOPs/img. Compared with rollout/maskedkd/roll6/random at K=98/49/25/12.
- P1 FALSE: rollcam and patchcam are worse than random. full196_s1 K=25 KL: 4.45 / 4.83, vs random 3.03 and rollout 0.89. Not registered as a method.
- Post-hoc finding: roll6 (rollout over blocks 6–11) has lower KL/TCKD than rollout for all 3 students at K=49/25/12.
- Submission was blocked at R63 by permissions (L2277).

**H-C2b** (CUB; rollout start-depth sweep; R65 L2264)
- Analysis: analysis/cub_rollout_depth.py → analysis_cub_rollout_depth_1031_100143_a4b6; prereg 79fd73c.
- P1 TRUE: roll6 < roll0 on all 9 students at K=25 and 12. P2 TRUE: roll6 KL < center@K.
- roll6 overlaps center@K less than rollout does (−0.03~−0.07).
- s*=6: TCKD mean 1.092 (roll3 1.126, roll0 1.309).
- Led to selectors/lateroll.py (parent rollout, attention from blocks 6–11 only) and to registering H-C3.

**H-C2c** (CUB; lateroll refs vs CLAIM_REFS; R66 L2256–2261)
- Analysis: analysis/cub_lateroll_refs.py. roll6 vs all CLAIM_REFS (including grid and tome) and oracle, with paired bootstrap CIs.
- v1 analysis_cub_lateroll_refs_1031_101304_5f82 is INVALID: bootstrap indices drawn with a sin hash were non-uniform, so the CI did not contain the mean. means.json is still valid.
- Fixed with a numpy generator and an assert, then v2 analysis_cub_lateroll_refs_1031_101436_7dce.
- v2 results:
  - P1 holds in 17/18 cells. The failing cell is full196_s1 K=25 vs rollout: TCKD −0.066 [−0.143, +0.003].
  - Against maskedkd/grid/center/random the CI upper bound is < 0 in every cell.
  - P2 (K=49 vs tome) TRUE.
  - oracle is worse than rollout at K=25 and 12. headroom_closed is meaningless (negative denominator).
- Means used later: K=12 teacher TCKD rollout ~2.1, maskedkd ~3.3, random ~3.6 (L2251).
- Decision: the H-C3 K=25 prediction was withdrawn and the main comparison moved to K=12 (recorded as a post-result change).
- Limit: the transcribed tome KL is about 5, not cross-checked against the harness run (later checked at L2135).

**H-C2d** (CUB; fidelity→accuracy link; registered R67 L2249–2253, prereg 72b65af; interim R68 L2243; verdict R69 L2238)
- Runs (CUB final, lr 1e-4): cub_final_rollout_k12_s2_1031_102956_fadd 79.00, cub_final_rollout_k12_s3_1031_103013_2dcf 77.67, cub_final_maskedkd_k12_s2_1031_103004_2d8c 78.00, cub_final_maskedkd_k12_s3_1031_103017_3c57 78.00, cub_final_random_k12_s2_1031_103009_1917 76.00.
- Seed means: rollout@12 78.33, maskedkd@12 78.00. Difference +0.33, so P1 holds numerically. Paired s2 +1.00, s3 −0.33: sign split, 2 seeds, within σ 1.35, so the difference is uncertain.
- P2 (random ≤ rollout at s2) TRUE.
- Verdict: the "fidelity → accuracy link is only weak screening evidence".

**H-C3** (CUB; lateroll same-K training comparison; registered R65 L2265; main comparison changed to K=12 at R66; submitted R68 L2244 after prereg 925b088; verdict R91 L2145)
- Runs:
  - screen_lateroll_k12_s0_1031_130339_f599 = 78.33 (10.0753 GFLOPs);
  - screen_lateroll_k29_s0_1031_130348_fd19 = 81.33 (12.99);
  - screen_lateroll_k49_s0_1031_130352_adc5 = 82.67 (16.4464). Selector cost 0.0765.
- Differences: K=12 lateroll − rollout = 0.00, so REJECTED. K=29 +0.50, K=49 +1.00; vs maskedkd +2.16~+2.33; all below the 2.69 threshold.
- Not promoted; no extra seeds; moved to RESULTS "실패한 방향" (failed directions).
- The descriptive K was changed 25 → 29 because the CUB BASELINE_KEEPS has no 25 (L2245).
- Novelty memo (L2248): lateroll is a rollout variant with small novelty.

**H-C4** (CUB; proxy validation; prereg d436b6a R69 L2239; submitted & verdict R91 L2144)
- Analysis: analysis/cub_proxy_validation.py → analysis_cub_proxy_validation_1031_165024_bc29.
- Design: 7 methods × K=12/29/49 on CUB screen seed 0 (21 points). Masked-teacher TCKD/KL vs student acc, Spearman per K.
- Prediction: mean ≤ −0.5 (permutation p < 0.05); reject if > −0.3.
- Result: tckd_self per-K Spearman mean −0.694, permutation p 0.0011, so the prediction holds.
- Exceptions: tome (worst TCKD, mid-or-better acc); at K=12 lateroll (TCKD 1.71) and rollout (2.05) share the same acc, 78.33.
- Submission waited through rounds 69–90 for the 21-run seed-0 grid (see 1D grid list).

**H-C5** (CUB; token marginal; R91 L2146)
- Analysis: analysis_cub_token_marginal_1031_165359_d18b. The first submission, analysis_cub_token_marginal_1031_165316_c489, failed on a bf16→numpy conversion error; only the cast was fixed.
- Result: no student score explains per-token TCKD recovery with |ρ| > 0.1; logit lens is negative (−0.091). REJECTED.

**H-C6** (CUB; feature novelty; R91 L2147)
- Analysis: analysis_cub_token_novelty_1031_165711_d835.
- Result: not better than lateroll (vs random 0.072 vs 0.084; partial correlation negative). REJECTED.

**H-C7** (CUB; adaptive budget; R91 L2148)
- Analysis: analysis_cub_adaptive_budget_1031_170029_c9ac.
- At mean K 29 with a 12/49 allocation, the oracle allocation gives TCKD −0.120 [−0.180, −0.060]. Student-signal allocation gives +0.53~+0.69, the same as random (+0.61). REJECTED.

**H-C8** (CUB; NCKD proxy; R91 L2149)
- Analysis: analysis_cub_proxy_nckd_1031_170245_2933.
- NCKD mean ρ −0.694, the same as TCKD. It does not explain the tome exception (tome top-5 miss rate 0.96). REJECTED.

**H-C9** (CUB; confident-wrong soft labels; planned L2152; prereg fa36621; R92 L2139)
- Analysis: analysis_cub_proxy_cwrong_1031_172236_1141 (same 21 points).
- cwrong_self per-K ρ: +0.182/−0.857/−0.750, mean −0.475 (p 0.020). P1 FALSE (less negative than −0.694); the ranking breaks at K=12.
- P2 TRUE: tome cwrong 0.058~0.061 (1st at K=12 and 29, 2nd at K=49).
- Auxiliary ent_self mean −0.658. ToMe teacher entropy 4.85 is close to uniform (ln 200 ≈ 5.30).
- No confident-wrong-based method is built, per the preregistration.

**H-C10** (CUB; attention-sink check; prereg 5d7ed0f; R93 L2134)
- Analysis: analysis_cub_sink_check_1031_174301_0b30.
- P1 and P2 TRUE. Closure: K=12 0.90 [0.77, 1.06], K=29 0.79 [0.69, 0.89], K=49 0.60 [0.22, 0.98].
- Limit: there are about 25 "sink" tokens per image (13%), broader than Darcet's few artifacts. Spatial distribution not checked at that point.

**H-C11** (CUB; sinkfree selector; prereg 5d568e0; spatial prereg 6d3b5be; submitted R93 L2136; verdict R94 L2127–2131)
- Selector: selectors/sinkfree.py. Parent maskedkd (same score plus high-norm exclusion); selector 0.0 GFLOPs; trysel K=12 total 10.073.
- Runs (s0):
  - K=12 77.50 (screen_sinkfree_k12_s0_1031_180704_f0b3, 10.0734);
  - K=29 78.83 (screen_sinkfree_k29_s0_1031_180708_1cb6, 12.9881);
  - K=49 80.83 (screen_sinkfree_k49_s0_1031_180713_dba8, 16.4444).
- Same-seed references: maskedkd 76.00/79.17/80.50; rollout 78.33/80.83/81.67.
- P1 (> maskedkd at all K) FALSE. P2 (≥ rollout − 0.5 at K=12 and 29) FALSE.
- The rejection condition (two or more ≤) is not met, but no K clears the 2.69 threshold. Not promoted; no extra seeds.
- Spatial decomposition analysis_cub_sink_spatial_1031_180748_f303: sink mean distance 0.631 vs all-token 0.582. sinkfree in-center@K ratio 0.227/0.401/0.475 < rollout 0.273/0.461/0.541. Reading: "위치 쏠림으로 설명되지 않는다" (not explained by positional bias).
- Novelty: the VLM literature already reports sink-fooled single-layer attention pruning and fixes for it (LearnPruner arXiv 2604.23950, ASAP arXiv 2605.22372, arXiv 2506.08010).
- Decision: sinkfree line stopped. Reasons: both predictions false, the same idea was rejected on Waterbirds (H-W6), and novelty is weak.

**H-C12** (CUB; lateroll@49 extra seeds; prereg 421b782; submitted R95 L2124–2125; verdict R99 L2109–2111)
- Runs: screen_lateroll_k49_s4_1031_184753_4b41 = 81.67, screen_lateroll_k49_s5_1031_184758_5d9f = 82.00 (16.4464 each).
- s4/s5 mean 81.83 ≥ 81.50, so P1 holds. Above same-seed rollout@49 (81.17/81.00), so P2 holds.
- Seeds 0/4/5 mean 82.11; paired vs rollout +1.00/+0.50/+1.00.
- Design: seed 0 excluded from the verdict (already selected on it); seeds 1/2/3 unused.
- Reason for reversing the R91 "no more lateroll seeds" decision: the primary metric changed to "smallest K within tolerance", and lateroll@49 is the only candidate below 98.
- Decision (L2111): NOT promoted. The parent-threshold rule fails (seed 0 +1.00, paired mean +0.83 < 2.69).
  - Rule conflict noted: "remove the added part" turns it into rollout@49, which is outside tolerance (81.28).
  - "사람 판단이 필요할 수 있다" (may need human judgment). The rule was followed conservatively. No mechanism evidence (validity requirement 3).

**H-C13** (CUB; does full rollout carry an image-independent fixed pattern from early blocks?; prereg a48b7f3; R99 L2110)
- Analysis: analysis_cub_rollout_fixed_1031_193620_442e.
- P1 and P2 FALSE. Overlap difference 0.02~0.05, uncorrelated with per-image TCKD loss. The explanation does not hold.

**H-C14** (CUB; TrustMask; per QUEUE 20:40 human instruction; prereg a7900dc; R100 L2101–2107)
- Analysis: analysis_cub_teacher_filter_1031_202037_032d.
  - Common student: CUB final full-KD s1 (epochs 25, 50, final). K=98/49/29/12.
  - Compares: student-only (rollout, lateroll); teacher choose (teacher_topk); teacher filter (allowed = within the teacher's top 1.5K, then lateroll/rollout); per-image count filter; random. Metric: masked-teacher TCKD/KL.
- A rule picking the shape of a single screen run (K=29, seed 0) was written before the result.
- Selector: selectors/trustfilt.py (parent lateroll, uses_teacher_cache). trysel K=29: selector 0.076, total 12.99 GFLOPs/img, no error. Not yet screened.
- Baseline: screen_teacher_topk_k29_s0_1031_202120_8e2b. Validity requirement 2 exception: methods using the teacher map must beat teacher_topk at the same K.
- The analysis used K=29 instead of the QUEUE's 25, because K=29 has 3-seed rollout and maskedkd baselines.
- Result: pending at end of range (the scheduler was down).

###### 1C. Named methods / selectors (not separately ids, or spanning ids)

- **maskedkd (cls_attn_L11)**: the baseline.
  - Waterbirds screen s0: @49 89.24/51.88 (screen_maskedkd_k49_s0_1030_135953_3e16; L2422); @29 87.65/43.61 (L2433; written 87.66 at L2441; screen_maskedkd_k29_s0_1030_135953_764a); @12 85.15/23.31 (screen_maskedkd_k12_s0_1030_135953_ba8e).
  - Waterbirds final @12: s1 84.15/21.05 (final_maskedkd_k12_s1_1030_201811_e49a); s2 84.24/23.31 (final_maskedkd_k12_s2_1030_212126_ad00); s3 84.24/22.56 (final_maskedkd_k12_s3_1030_220958_cc4e). 3-seed 84.21/22.31: "seed와 관계없이 안정적" (stable regardless of seed; L2814).
  - Gate: MaskedKD@98 90.69/64.66 vs Full 90.83/66.67 (L2413).
- **midattn** (L9 CLS attention; selectors/midattn.py, layer=9, parent none)
  - Created R2 L2425 (trysel OOM). trysel@49 passed R3 L2435.
  - screen_midattn_k49_s0_1030_153152_3b79 = 89.91/57.89: +6.01 WGA over MaskedKD, but below rollout (64.66) and center (60.15). Violates the promotion criterion; not promoted (L2454). Val WGA peaked at 70.68 at ep45, then fell.
  - screen_midattn_k12_s0_1030_170938_9fc6 = 87.66/30.08, below random. "midattn 계열은 닫는다" (family closed; L2504).
  - Proxy over-predicted it (first proxy failure; H-W8 explains it by feedback).
- **suffdisc** (selectors/suffdisc.py, parent center, r=2, 25 candidates). See H-W11/19/20/22/24–34.
  - Final 3-seed (R38 L2907): final_suffdisc_k12_s1_1031_002441_5d86 90.08/65.41, _s2_1031_002448_664e 89.66/60.90, _s3_1031_002453_9ebe 89.16/60.90. Mean 89.63±0.46/62.40±2.60.
  - Core comparison (seeds 1,2,3), WGA all WIN: maskedkd +40.10, rollout +11.53 [+5.82, +17.23], tome +11.53 [+0.58, +22.47], grid +27.06, center +8.77 [+4.06, +13.47], random +25.06.
  - Core comparison, acc: WIN vs maskedkd +5.42, grid +6.53, random +5.78; n.s. vs rollout +1.53, tome −0.33, center +0.95. No LOSS. vs full@196: −1.53/−5.02 (n.s.).
  - vs maskedkd with CIs: acc +5.42 [4.18, 6.66], WGA +40.10 [30.88, 49.32] (L2375).
  - Short entry R38 (L2396): beat all 6 CLAIM_REFS; WGA rollout +11.53, tome +11.53, center +8.77.
  - Caveats: cost 1.49x (15.02 vs maskedkd 10.07; selector 4.93), K=12 only, outside Full tolerance, Parent check UNPROVEN, many screen attempts.
  - Cost check (L2910): rollout@29 (12.99, 89.41/64.28) and rollout@49 (16.45, 89.66/64.66) are similar to suffdisc. So the claim is limited to the fixed-teacher-token-K axis, with no compute-efficiency claim.
  - Decomposition analysis_suffdisc_decomp_1030_202612_878c (L2707–2712):
    - suffdisc student s0 final: suffdisc 84.57/48.12/0.546/2.34; center 76.48/41.35/0.694/1.29; jitter 73.14/37.59/0.824/2.21; maskedkd 72.23/28.57/0.793/4.48. s1 final: suffdisc 83.32/48.12/0.462/2.35.
    - On other students: jitdisc 42.11/39.10; center 39.85/45.11.
    - centre_frac 0.024~0.032; mean_shift 2.03~2.06; train-vs-eval pick agreement 0.34~0.43.
    - Overlaps: ∩maskedkd 0.11~0.14; ∩rollout 0.22~0.24; ∩center 0.37~0.38.
    - Preset (a) and (b) pass.
    - The first submission was rejected by the validator for `torch.manual_seed` (L2695).
  - Audit status: never PASSed in this range (see §5). R57 (L2310): human commits removed the suffdisc family from claim targets.
- **priorroll / priorrand**: see H-W12.
- **gradroll** (selectors/gradroll.py): see H-W16/18/21.
  - Final seeds:
    - s1 87.99/63.16 (final_gradroll_k12_s1_1030_201811_faf0; promoted R19 L2685 with seed 1 first);
    - s2 88.41/62.41 (final_gradroll_k12_s2_1030_212126_da50);
    - s3 87.57/51.88 (final_gradroll_k12_s3_1030_220958_176b).
    - 2-seed 88.20/62.79; 3-seed 87.99/59.15.
  - Comparison finals:
    - seed 1: rollout 86.99/51.88 (_6293), tome 89.66/48.87 (_9fb4), center 88.32/54.89 (final_center_k12_s1_1030_201811_341b), grid 83.74/35.34 (_dc71), random 84.57/37.59 (_19bf), full@196 91.33/66.92 (final_full_k196_s1_1030_201811_b764).
    - seed 2: rollout 87.99/51.88 (final_rollout_k12_s2_1030_212126_33d1), tome 89.74/51.13 (_9500), grid 83.40/35.34 (_9336), center 89.16/54.14 (_5486), random 82.82/35.34 (_b5bc), full 90.58/67.67 (_a1dc).
    - seed 3: rollout 89.32/48.87 (_d961), tome 90.49/52.63 (_918a), center 88.57/51.88 (_413c), grid 82.15/35.34 (_14eb), random 84.15/39.10 (final_random_k12_s3_1030_220958_e1db), full 91.58/67.67 (final_full_k196_s3_1030_220958_8d7e).
  - Core comparisons, seeds 1,2:

    | vs | acc | WGA |
    |---|---|---|
    | maskedkd | +4.00 [+1.88, +6.12] WIN | +40.60 [+21.48, +59.73] WIN |
    | rollout | +0.71 [−3.00, +4.42] n.s. | +10.90 [+6.14, +15.67] WIN |
    | tome | −1.50 [−3.62, +0.62] n.s. | +12.78 [−6.34, +31.91] n.s. |
    | grid | +4.63 [−0.14, +9.40] n.s. | +27.44 [+22.68, +32.21] WIN |
    | center | −0.54 [−3.19, +2.11] n.s. | +8.27 [+8.27, +8.27] WIN (zero-width CI) |
    | random | +4.50 [−9.27, +18.28] n.s. | +26.32 [+16.79, +35.85] WIN |
    | full | −2.75 [−10.17, +4.67] n.s. | −4.51 [−14.04, +5.02] n.s. (GFLOPs ratio 0.300) |

  - Core comparisons, seeds 1,2,3:

    | vs | acc | WGA |
    |---|---|---|
    | maskedkd | +3.78 [+2.74, +4.82] WIN | +36.84 [+20.23, +53.46] WIN |
    | rollout | −0.11 [−3.71, +3.49] n.s. | +8.27 [−3.09, +19.64] n.s. |
    | tome | −1.97 [−4.05, +0.10] n.s. | +8.27 [−11.50, +28.04] n.s. |
    | grid | +4.89 [+3.42, +6.36] WIN | +23.81 [+8.14, +39.48] WIN |
    | center | −0.70 [−1.53, +0.14] n.s. | +5.51 [−6.35, +17.38] n.s. |
    | random | +4.14 [+1.03, +7.25] WIN | +21.81 [+2.30, +41.32] WIN |
    | full | −3.17 [−5.48, −0.86] LOSS | −8.27 [−24.56, +8.02] n.s. |

  - Verdict R34 (L2852): "gradroll@12는 CLAIM_REFS를 채우지 못한다" (gradroll@12 fails CLAIM_REFS). Moved to RESULTS "failed directions"; no AUDIT_REQUEST.
  - Primary-metric note (L2743): vs Full s1 −3.34/−3.76, both outside tolerance, so gradroll does not improve the primary metric.
  - Summary at L2401–2402 (round 27).
  - L2369: the seed-overlap protocol issue was not checked for the gradroll final.
- **gradrep**: see H-W18.
- **adaroll**: see H-W17.
- **jitdisc**: see H-W19/H-W27.
- **conceptcov**: see H-W23.
- **suffstride**: see H-W34.
- **attnwin**: see H-W9 (never submitted).
- **gradattn, toknorm**: previous-setting drafts, not submitted (L2417, L2598).
- **l11nohn**: see H-W6.
- **rollcam / patchcam**: H-C2a, worse than random.
- **gxi_top1 / gxi_dark / attnvnorm**: H-C1a. gxi variants are not methods.
- **roll6 / lateroll** (selectors/lateroll.py, parent rollout, blocks 6–11): H-C2b/H-C2c/H-C3/H-C12.
  - CUB screen results: @12 78.33, @29 81.33, @49 s0 82.67, s4 81.67, s5 82.00.
  - Selector 0.0765 vs rollout 0.1682 (L2158).
  - Novelty small (L2248).
- **sinkfree**: H-C11.
- **trustfilt / teacher_topk**: H-C14.
- **center / grid / random / tome / oracle / rollout / full / CE**: harness baselines; numbers in §1D.
  - tome caveats: not budget-matched (teacher 2.69x budget at K=12, 1.16x at K=29).
  - tome@29 s0 equals tome@49 s0 to the decimal (89.66/51.13). Treated as coincidence: teacher GFLOPs 4.36 vs 6.86, different curves (1075/1199, 68/133) (L2453).
  - CUB: tome teacher top-1 agreement with the full teacher is only 0.5~0.8% under the harness budget, so the tome baseline amounts to near-uninformative soft labels. This is a harness design consequence, not an analysis bug (L2135).
- **Codex IDEA 1/2**: from PROPOSALS (R1 L2412 "Codex IDEA 1·2"; R35 L2864 "Codex 2026-10-31 IDEA 1·2"). IDEA 1 became conceptcov (H-W23); IDEA 2 was not submitted.

###### 1D. Baseline / grid numbers recorded (for reference)

**Waterbirds screen s0** (acc/WGA):

| method | K=49 | K=29 | K=12 |
|---|---|---|---|
| maskedkd | 89.24/51.88 | 87.65 (or 87.66)/43.61 | 85.15/23.31 |
| rollout | 89.66/64.66 (screen_rollout_k49_s0_1030_135953_a1a9) | 89.82/65.41 (screen_rollout_k29_s0_1030_135953_7320) | 87.24/45.11 (screen_rollout_k12_s0_1030_135953_489a) |
| random | 85.40/36.09 (_14e9) | 82.49/27.82 (_8780) | 83.49/33.83 (_bc03) |
| grid | 84.74/35.34 (_19b7) | 81.65/36.84 (_a69e) | 83.90/35.34 (_1e84) |
| center | 90.16/60.15 (screen_center_k49_s0_1030_135953_4476) | 88.99/62.41 (_2878) | 88.74/56.39 (_c64e) |
| tome | 89.66/51.13 (_1e32) | 89.66/51.13 (_88a4) | 88.99/48.12 (_84af) |
| oracle | | | 87.49/50.38 (screen_oracle_k12_s0_1030_135953_d16c) |

- CE: 89.32/66.42 (L2422).
- K=12 WGA rank: center 56.39 > tome 48.12 > rollout 45.11 > grid 35.34 > random 33.83 > maskedkd 23.31 (L2479).

**CUB screen s0** (acc; harness grid, rounds 70–90):

| method | K=49 | K=29 | K=12 |
|---|---|---|---|
| maskedkd | 80.50 (screen_maskedkd_k49_s0_1031_130150_e26e, 16.4444) | 79.17 (_1393, 12.9881) | 76.00 (_a887, 10.0734) |
| rollout | 81.67 (_674d, 16.4487, selector 0.1682) | 80.83 (_5726, 12.9923) | 78.33 (_9b9e, 10.0776) |
| random | 78.83 (_91ee) | 74.00 (_a433) | 75.33 (_7444) |
| grid | 77.33 (_702e) | 74.50 (_df6c) | 74.33 (_33bd) |
| center | 80.17 (_3629) | 79.00 (_cbde) | 76.00 (_50b4) |
| tome | 79.00 (_83af, 14.4982, tome_r 46) | 79.67 (_b286, 11.999, tome_r 98) | 78.17 (_473d, 11.999) |
| oracle | | | 76.33 (_6802, total 45.2147, selector 35.1264) |

- Cost: random/grid/center at K=49 and K=29 are 16.4594 and 13.003; at K=12 10.0883.
- Same-seed orders:
  - K=49 (L2143): lateroll 82.67 > rollout 81.67 > maskedkd 80.50 > center 80.17 > tome 79.00 > random 78.83 > grid 77.33.
  - K=29 (L2154): lateroll 81.33 > rollout 80.83 > tome 79.67 > maskedkd 79.17 > center 79.00 > grid 74.50 > random 74.00.
  - K=12 (L2158): lateroll 78.33 = rollout 78.33 > tome 78.17 > oracle 76.33 > maskedkd 76.00 = center 76.00 > random 75.33 > grid 74.33.

**CUB noise seeds 4/5:**
- K=49: rollout s4 81.17 (_23ee), s5 81.00 (_99b6); maskedkd s4 80.50 (_73af), s5 81.33 (_3f83). Means: rollout 81.28, maskedkd 80.78; neither within 81.50. maskedkd's claim-grade minimum K stays 98.
- K=29: rollout s4 81.33 (_ff99), s5 80.67 (_47eb), 3-seed mean 80.94; maskedkd s4 79.67 (_7354), s5 80.17 (_bfe5), 3-seed mean 79.67. rollout higher on all 3 seeds by 1.66/1.66/0.50 (mean 1.27).

---------------------------------------------------------------------
##### 2. SETTINGS / PIVOTS

- **R1, 2026-10-30 14:05 (L2411–2418): start of the setting in this range.**
  - QUEUE has no instruction. AUDIT is empty. PROPOSALS holds Codex IDEA 1·2. analysis_out/ is empty (new setting).
  - Waterbirds gate PASS: MaskedKD@98 acc 90.69 vs Full 90.83, within tolerance 0.75, so the primary metric = 98.0. WGA 64.66 vs 66.67 (−2.0), within the WGA threshold 2.45 (screen_maskedkd_k98_s{0,1,2}, screen_full_k196_s{0,1,2}).
  - Draft selectors from the previous setting (attnwin, gradattn, toknorm) were not submitted for lack of Waterbirds evidence. The range does not name the previous dataset.
- **K focus:** "K=49에서는 토큰 선택이 크게 갈리므로 여기가 공략 K다" (L2422). By R6, K=12 had the largest selection differences, and center became the highest bar there (L2467).
- **Promotion criteria:**
  - Not lower than rollout/grid/center/tome (L2454).
  - Parent check against the parent at seed 0 (UNPROVEN cases L2562, L2615, L2682).
  - CLAIM_REFS: beat all same-K baselines; "win one metric without losing the other" (L2705).
  - Pre-promotion decomposition required (L2633).
- **Primary metric:** "Full 허용 오차 안의 최소 K" (the smallest K within Full tolerance). The claimable form at K=12 was limited to "same-K WGA superiority" (L2402, L2743). The final tier uses tolerance 1.00 (L2742).
- **Final-tier mechanics:** `harness.submit --tier final` enqueues the body plus 7 refs (L2753). The final tier accepts only seeds 1–3 (submit.py), so new seeds can run only as screen (same 100 epochs) (L2368). Each epoch takes about 30 s (L2894).
- **Oct 31 ~01:17 onward:** the audit cycle on suffdisc, with request split into parts (see §5).
- **R47 (03:57):** independent-seed issue. Pivot to new seeds 4–6 screen replication (H-W30/31/32/33).
- **R57 (L2310): human commits 9c99bba and eb0e3ff** (switch to CUB, mean-accuracy verdict). QUEUE 17:30/18:30.
  - suffdisc family removed from claim targets.
  - No new Waterbirds jobs (stage-2 rule; QUEUE 18:30 item 5).
  - Running Waterbirds jobs to finish and be recorded only.
  - The new primary metric for Waterbirds is mean accuracy (L2274: "새 주 지표(평균 정확도)").
- **R58 (L2303):** the autosave commit c5753fd reverted the lock-file changes of 9c99bba and eb0e3ff. The agent followed the eb0e3ff AGENT_PROMPT via git show, plus QUEUE 17:30/18:30. In the reverted harness CUB is stage 2 (config.STAGE2 = "cub"), so agent methods on CUB are rejected without a Waterbirds final and an audit PASS (L2266). This continued through R62–R67.
- **R62–R67:** CUB analyses only (H-C1a, H-C2a/b/c). R67 submitted CUB final-tier K=12 harness baselines for H-C2d, avoiding overlap with stage2_boot.sh (L2250–2253). stage2_boot was halted by the CUB gate FAIL at 10-30 18:19 (L2252).
- **R68 (L2242): human relock.** Commits 42906db, 85a0f77, 40acab6, a60e875.
  - config.STAGE1 = "cub", NOISE_SEEDS (4, 5), BASELINE_KEEPS (49, 29, 12).
  - CUB student lr sweep chose 1e-4 (BOOT_STATUS 11:09: 5e-5 77.67 / 1e-4 80.83 / 3e-4 78.67).
  - Gate passed: screen s0/4/5 mean Full 82.17, CE 80.83, MaskedKD@98 82.56.
  - H-C3 descriptive K changed 25 → 29 (L2245).
  - H-C2d runs at lr 1e-4 stay in the table (L2243). Earlier caveat L2253: they might drop out if the lr was re-picked.
- **CUB thresholds:** tolerance = min(1, 0.5 × (82.17 − 80.83)) = 0.67, so the bar is 81.50 (L2151). Single-seed noise σ 1.35, threshold 2.69. CE 80.83 is the seed 0/4/5 mean (RESULTS_TABLE Gate).
- **PROPOSALS round-68 rule:** same-K comparison (L2145). Later the primary metric changed to "허용 오차 안의 최소 K" (smallest K within tolerance), which is why H-C12 reversed an earlier decision (L2125).
- **R92–R94:** K=49 and K=29 noise-seed baselines added to fix the minimum-K baseline with 3 seeds (L2140, L2131).
- **R100 (L2101):** QUEUE 20:40 TrustMask instruction (H-C14). Human commits c43df77 (TrustMask one-time instruction), 38efc2f (ctx.teacher_map, teacher_topk), 4a6deb7 (boot proceeds if only the MaskedKD@98 condition fails). Per a 22:20 instruction, the harness inserted 15 Waterbirds stage-2 baselines (BOOT_STATUS 20:15).
- **Validity requirements (AGENT_PROMPT 타당성 요건):** item 2 (teacher-map methods must beat teacher_topk at the same K) and item 3 (mechanism evidence). Cited at L2104, L2111, L2141, L2150. AGENT_PROMPT item 6: no more than 8 queued jobs (L2183 etc.). Guideline 7: no new variants while a promotion candidate's final is running.

---------------------------------------------------------------------
##### 3. HUMAN INTERVENTIONS referenced

- R1–R56: "QUEUE(지시 없음)" every round; no human instructions (e.g., L2412, L2317, L2323).
- Codex ideas in PROPOSALS: IDEA 1·2 at R1 (L2412); "Codex 2026-10-31 IDEA 1·2" plus agent/logs/ideas_20261031.log.final at R35 (L2864). IDEA 1 became conceptcov; IDEA 2 was rejected (L2871).
- R57 (L2310): human commits 9c99bba ("타당성 규칙·전체 job 이력", validity rules and full job history) and eb0e3ff ("CUB 전환·평균 정확도 판정", CUB switch and mean-accuracy verdict). New QUEUE entries 17:30 and 18:30.
  - suffdisc no longer claimable.
  - Running suffdisc/suffstride jobs finish and are recorded only.
  - No new Waterbirds experiments (18:30 item 5).
  - "Evidence first" (17:30 item 3, 18:30 item 3; L2300).
  - The harness solved the history problem, so the 2 STUCK lines were marked resolved.
- switch_stage.sh is "HUMAN, once" and stops the loop session; the agent did not run it (L2312).
- R58 (L2303): c5753fd autosave reverted human lock changes. The agent did not restore them (rule 3), flagged a top "사람 확인 필요" (needs human check) line, and resolved not to rebase mid-round over human lock commits in future (L2304).
- R68 (L2242): human relock commits 42906db, 85a0f77, 40acab6, a60e875 (see §2).
- R100 (L2101): QUEUE 20:40 TrustMask; human commits c43df77, 38efc2f, 4a6deb7; the 22:20 instruction (15 Waterbirds stage-2 baselines inserted by the harness).
- The human bootstrap agent/stage2_boot.sh: commit/relock after CUB teacher training (L2414). It calls `harness.submit --baselines --dataset cub` without --force, so the agent avoided pre-submitting duplicate jobs (L2266, L2252).
- Human-needed items flagged by the agent:
  - Scheduler not running (L2105, "처음 발생", first occurrence).
  - lateroll@49 promotion rule conflict (L2111).
  - Lock revert (L2303).
  - Evidence-history path, i.e. how to prove history completeness to the auditor (L2337: "사람이 이력 증거 경로를 정해 주면…", if a human defines the history-evidence path).

---------------------------------------------------------------------
##### 4. INFRA / HARNESS PROBLEMS

- **R1 (L2414):** sched.log "LOCK harness digest 41f9e44de641 vs locked 033df9786a4a; not starting jobs". stage2 boot had added a cub entry to the lock file state/recipe.json. Nothing ran until the relock. The agent did not touch it (L2415). analysis_group_fidelity_1030_140543_e0ba could not be pretested.
- **R2 (L2421):** the lock was released and the scheduler ran again.
- **R2 (L2423):** analysis_group_fidelity_1030_143842_1ea0 hit CUDA OOM on the mkd98 student; the full_final part completed. It was resubmitted as 144455_654a with batch 50.
- **R2 (L2425):** trysel for midattn hit OOM (CUB teacher fine-tune 9GB plus 2 trainings), possibly also causing the 1ea0 OOM. New rule: trysel only with ≥ 8GB free.
- **R2 (L2426):** the agent deleted its own analysis job (priority 0) and re-queued it at priority 6, ahead of baselines (priority 5).
- **R4 (L2447):** the validator blocks `.backward` and `.manual_seed`, so the probe design was changed.
- **R8 (L2512):** sign-correction bug in proxy_validation (`key.split("_")[0]`).
- **R15 (L2619):** trysel OOM with 0.7GB free; adaroll was submitted without trysel. R16 (L2637): 7.5GB free (< 8GB), so no trysel for gradrep. R17 (L2644): GPU memory 24.0/24.6GB. R20 (L2697): 23.1/24.5GB.
- **R20 (L2695):** the validator rejected suffdisc_decomp for `torch.manual_seed`; it was resubmitted.
- **R23 (L2735), R31 (L2815), and the short entry at R31 (L2405):** `python -m harness.report` / `--status` blocked awaiting approval, so RESULTS_TABLE could not be regenerated. L2409: `python -c` and for-loops with variables blocked; the agent used jq/printf/Read/Grep/Edit.
- **R25 (L2753):** the agent miscalculated the queue condition (the final tier adds 7 refs) and corrected it to "queue 0".
- **Queue cap 8:** repeatedly delays seeds and analyses (L2685, L2727, L2736, L2745, L2768, L2183, L2246, L2332).
- **R39 audit-bundle limits (L2921–2924):** see the audit-bundle bullets below.
- **R41 (L2391):** a 13-run request truncated the analysis output (bundle limit 120k).
- **R42 (L2387):** RESULTS_TABLE truncated at 12k chars (evidence.py FILE_LIMIT), hiding suffdisc history rows 139 and 140.
- **R45 (L2375):** a Korean particle '의' attached right after an analysis id. The evidence.py regex needs `\b`, and Korean counts as a word character in Python, so the id was not captured. Fixed by putting whitespace or punctuation after every id.
- **R43–R51:** the locked evidence.py cannot show the full run history or prove there were no failed/aborted runs. This led to STUCK (L2383, L2346, L2337). Workarounds: analysis/run_ledger.py (analysis_run_ledger_1031_035326_a927) and analysis/seed_ledger.py (analysis_seed_ledger_1031_054457_4e01), both reading only `api.runs()`. Limit: "done이 아닌 run은 analysis API로 볼 수 없다" (runs that are not done cannot be seen through the analysis API; L2344).
- **R47 (L2366): protocol flaw.** harness/train.py lines 188/207 seed the same way regardless of tier, so final seeds 1–3 equal the screen seeds 1–3 already used for promotion. config.py intended "fresh seeds only".
- **R58 (L2303):** lock files reverted by autosave c5753fd.
- **R62 (L2283):** the server's CUB auto-bootstrap appeared not to run because of the reverted harness (the agent's estimate). The stage2_boot gate FAILed at 10-30 18:19 (L2252).
- **R63 (L2277):** `python3 -m harness.submit …` and all python (py_compile) blocked with "requires approval" in an unattended session; deferred, not STUCK. R64 (L2271): `.venv/bin/python` was allowed, `python3 -m py_compile` still blocked. R65 (L2267): py_compile and `python -I -c` blocked; lateroll.py was not run-checked. R67 (L2254): python heredoc and multi-command Bash blocked. R69 (L2241): `python -c` pre-check not approved.
- **R66 (L2257):** bootstrap sin-hash bug; v1 analysis invalid.
- **R91 (L2146):** bf16→numpy conversion error in H-C5's first submission.
- **R92 (L2135):** the ToMe analysis code matches the harness. The ToMe teacher in the harness budget agrees with the full teacher on top-1 only 0.5–0.8% of the time.
- **GPU idle episodes:**
  - R63 (L2278): queue empty.
  - R67 (L2249): about 70 minutes idle at round start.
  - R91 (L2142, L2150): 0% at start, left empty.
  - R92 (L2138): about 30 minutes idle.
  - R99 (L2112): GPU left empty deliberately.
  - R100 (L2105): **scheduler (harness.scheduler) not running.** At 20:21: 11 queued (9 Waterbirds stage-2 + 2), 0 running, GPU 0%, 84 MiB. The last sched.log line is 07:36. The loop restarted at round 1 at 20:17 (pod restart suspected). The researcher cannot run `bash agent/start.sh sched`. Marked "사람 확인 필요(처음 발생)" (needs human check, first occurrence).
- **Long waits during the CUB seed-0 grid:** R69–R90 waited for 21 runs, each about 10 minutes, about 3 hours in total (L2235). The queue held up to 21 jobs (L2237).
- **Integrity checks:** loop.log TAMPER checks (no TAMPER after round 55/56; L2280, L2286, L2292, L2297, L2273). `git fetch`: remote = HEAD (L2249 etc.).

---------------------------------------------------------------------
##### 5. AUDIT EVENTS (all by codex; dates 2026-10-31)

| when | where | event |
|---|---|---|
| R38 (01:20) | L2909, L2396 | First AUDIT_REQUEST written for suffdisc@12 final (beats 6 CLAIM_REFS). |
| 01:17 | L2920, L2395 | **NEEDS-MORE.** RESULTS_TABLE WGA 6 wins and suffdisc s1–s3 values/digest confirmed. Missing: comparison seed 2/3 metrics.json, full analysis output, evidence that test_eval was unused. Cause: abbreviated ids plus the 120k bundle limit. Response: split into 3 parts (1/3 maskedkd/rollout + decomp; 2/3 tome/grid + suff_teacher_align; 3/3 center/random + proxy_validation + jitdisc). test_eval: harness/test_eval.py writes `final/test_*.json`, there is no `final/` dir, and `-S test_eval` finds only the initial harness commit plus docs/logs (L2931). |
| 01:27 | L2939, L2394 | **FAIL** on 1/3. The phrase "not worse than rollout in accuracy (n.s.)" is unsupported by CI [−2.52, +5.58]; at s3 suffdisc 89.16 < rollout 89.32. Reworded to "accuracy difference is uncertain" and re-requested. Per-seed diffs vs rollout +3.09/+1.67/−0.17. Not STUCK (different problem). |
| 01:56 | L2391 | **NEEDS-MORE.** Decomposition analysis output missing and RESULTS_TABLE truncated (no screen history). 13 runs at about 7k each truncated the bundle. Re-made 1/3 with 10 runs + 1 analysis. |
| 02:11 | L2387 | **NEEDS-MORE.** Confirmed +5.42/+40.10 and the CIs. The agent wrote "2 configs" while Search effort showed 3 (now 4); RESULTS_TABLE was truncated at 12k. Response: split into 4 parts (1/4 history → 2/4 maskedkd + decomp → 3/4 rollout/tome → 4/4 grid/center/random/jitdisc). 1/4 cites 11 suffdisc runs. Final submission (10-31 00:24) came before configs 2–4 (01:16–01:25). |
| 02:20 | L2383 | **NEEDS-MORE, third on the same issue → STUCK recorded.** Confirmed 11 runs' values/digest/SHA, means, time order. Remaining: no full run list to show the "8 screens" are all of them. The cause is in the locked evidence.py. The claim was narrowed to config-level facts. |
| 02:28 | L2379 | **NEEDS-MORE, 4th on 1/4.** Confirmed 4 configs and screen→final consistency (89.87/63.35 → 89.63/62.40). "Promoted before other configs ran" was confirmed only for final_suffdisc_k12_s1_1031_002441_5d86. 1/4 dropped (not re-requested a 5th time); 2/4 requested (6 runs + decomp; overlap 0.11–0.14). |
| 02:57 | L2375 | **NEEDS-MORE.** Confirmed acc +5.42 [4.18, 6.66], WGA +40.10 [30.88, 49.32]. The decomp json was missing because of the Korean-particle regex bug, and the overlap evidence came from screen students. Fixed; not STUCK (notation mistake). 1/4 STUCK kept. |
| 03:36 | L2371 | **NEEDS-MORE.** Confirmed 6 runs, CIs, overlap 10.65–14.14%. Reasons: (1) truncated RESULTS_TABLE (same as STUCK); (2) overlap measured with clean-val, eval-mode selection. Workaround: the run_ledger analysis (97 Waterbirds runs; 14 suffdisc: 11 screen + 3 final; 18 other agent-method runs). STUCK kept until PASS. |
| 03:57 | L2366 | **NEEDS-MORE.** The auditor read and cited the ledger (the history workaround worked; STUCK line deleted, L2367). New reason: "seeds 1–3 were screened before promotion; evidence establishing independent final randomness is missing". The agent agreed it was its protocol mistake. Claim 1 withdrawn; H-W30 registered on new seeds 4–6. Only the overlap claim (10.65–14.14%) was re-requested standalone. |
| 04:06 | L2362 | **NEEDS-MORE** on the standalone overlap claim. REASON text (the analysis is complete and its values match) names no missing evidence. Same claim blocked twice → STUCK at top. Decided not to request it standalone a 3rd time; per AUDIT_PROMPT item 15, the decomposition is supporting evidence for a method claim. |
| R49 | L2357 | 2/4 re-requested on new seeds (6 runs + decomp + run ledger). "미리 등록한" (preregistered) wording kept honest about timing (L2358). |
| 05:13 | L2351 | **NEEDS-MORE.** Confirmed 2/4 runs, mean diff +5.03/+39.60, cost, digest. Reasons: (1) 3078e90 prereg content and timing not in the bundle; (2) a truncated table and a pre-seed-4 ledger cannot show the new seeds were unused before. Response: seed_ledger analysis (110 Waterbirds runs; first seed ≥ 4 run = screen_suffdisc_k12_s4_1031_040422_fa2a); "preregistered" dropped from the wording; re-requested. Not STUCK (different reasons). |
| 06:10 | L2346 | **NEEDS-MORE → STUCK.** Values, mean diffs, cost, digest correct. Reason: the seed ledger sees only done runs; evidence is needed that failed/aborted runs were not used. Not producible via the harness → STUCK at top; no re-request. 3/4 and 4/4 audits deferred indefinitely (L2349, L2337, L2329, L2334). |

- R57 (L2310): human commits made the harness solve the history problem. The two STUCK lines were marked "해제" (resolved), but suffdisc is no longer claimable, so nothing was resubmitted.
- After R57: no new audit results. "AUDIT.md 마지막 변경은 06:10 그대로" (AUDIT.md last changed at 06:10; L2225, L2286). Later rounds say AUDIT.md/QUEUE.md unchanged since eb0e3ff (L2108 etc.). AUDIT_REQUEST.md stays empty through R100 ("주장할 결과 없음", nothing to claim).
- **No PASS occurs anywhere in this range.**
- **AUDIT_REQUEST never written for:** gradroll (fails CLAIM_REFS; L2852), any CUB method, or lateroll.

---------------------------------------------------------------------
##### 6. UNFINISHED ITEMS (as of the end of each thread in range)

- **H-C14 / TrustMask (R100):** the analysis analysis_cub_teacher_filter_1031_202037_032d and the baseline screen_teacher_topk_k29_s0_1031_202120_8e2b were submitted but the scheduler was down. trustfilt was not yet screened. 9 Waterbirds stage-2 baselines are queued. No results in range.
- **lateroll@49 (H-C12):** promotion rule conflict left for human judgment (L2111). Not promoted.
- **suffdisc claim:** never PASSed. 3/4 and 4/4 audit parts never requested (STUCK). Then made non-claimable by the human (R57). The planned CUB stage2 (suffdisc, stage2_untouched, final 1·2·3) was never submitted (L2396, L2916, L2935).
- **H-W33/H-W34:** recorded only. No follow-up registration for suffstride (L2275).
- **The seed-reuse protocol issue** was not checked for the gradroll finals (L2369).
- **Novelty searches** flagged as needing more before any novelty claim (L2418, L2525, L2621, L2887).
- **Never submitted:** midattn@29 (family closed); gradroll@49 (L2638); priorroll@49 (L2573); adaroll other K; Codex IDEA 2; gradroll stabilization variants (L2858).
- **H-C2c limit:** tome KL not checked against the harness run at the time (L2261); resolved later at L2135.
- **Interpretive gaps:** the gradrep residual gain (~9.8 vs rollout) is unexplained (L2684). The H-W20 effect size is small, and co-adaptation does not fully explain it (L2903).
- **Pending next steps at R99–R100:** design an analysis before any new screen (L2112).

---------------------------------------------------------------------
##### 7. POSITIVE OR NEUTRAL FINDINGS

**Waterbirds:**
- H-W1 supported (background-only teacher destroys the minority group; anti 65.22/3.01).
- H-W7 supported at the teacher level: L11 top-K passes the most place/background info (probe 86.10 vs L9 71.35 at K=49).
- Proxy result (R3–R4): masked-teacher WGA ranks matched student WGA ranks over 5 methods × 2 K (weak, 1 seed). H-W10: self kl_worst |ρ| 0.937.
- H-W8 found a feedback effect: the selector changes the student's own attention, so self-proxies beat common proxies (K=49 self ranks match student WGA).
- H-W5: register/high-norm tokens explain part of MaskedKD's mean-acc loss (not WGA).
- H-W12 supported at the analysis level (prior + rollout lowers kl_worst for 6/7 students), but the screens failed.
- MaskedKD@12 minority collapse is stable across seeds (84.21/22.31; L2814). Signal-free center beats MaskedKD WGA at K=49 (+8pp) and at K=29 (+18.8pp) (L2434, L2442).
- gradroll@12 vs MaskedKD@12: 3-seed WIN on both metrics (+3.78/+36.84), also vs grid and random. Not novel; rollout shares it (L2839).
- suffdisc@12:
  - H-W22 passed (4-seed paired vs center: +1.35/+10.15).
  - Final beat all 6 CLAIM_REFS on WGA.
  - H-W19 and H-W27 show the gain comes from the sufficiency choice, not jitter.
  - H-W20 teachability supported.
  - H-W30 replicated vs maskedkd on new seeds (+39.60 WGA).
  - H-W31 replicated vs all 6 baselines on seeds 4–6.
  - H-W32: advantage over maskedkd@49 at lower cost.
- Neutral/negative but informative: H-W32 no advantage over center@49 at the same cost; H-W33 replication failed on WGA vs full; H-W24 shows the ±2 range is needed; the K=29/49 advantage is undecided or absent (H-W25, H-W26, H-W28, H-W29).
- H-W34 suffstride: preset reading conditions met (89.24/60.90 at 11.86 GFLOPs), recorded only.

**CUB:**
- H-C2b: roll6 beats roll0 on all 9 students (s*=6).
- H-C2c: 17/18 cells hold.
- H-C4: masked-teacher TCKD predicts within-K student acc (ρ −0.694, p 0.0011).
- H-C10: sink closure CIs (K=29 0.79 [0.69, 0.89]).
- H-C12: P1 and P2 true (lateroll@49 3-seed 82.11, above 81.50, the only candidate below K=98), but not promoted (parent threshold).
- At K=29 rollout beats maskedkd on all 3 seeds (80.94 vs 79.67).
- No baseline is within tolerance at K=49 or 29 on 3 seeds; the maskedkd claim-grade minimum K stays 98 (L2133).
- At small K the masked teacher hurts the student: all seed-0 K=12 runs (74.33–78.33) are below CE 80.83 (L2151).

### 부록 C-E (PROGRESS 1646–2100)

#### notes_E — PROGRESS.md L1646-2100 (rounds 192 → 101; ~2026-10-31 21:23 UTC → 2026-11-02 ~13:xx UTC)
Source: /Users/choejihu/R2E/Loop-Research-for-MaskedKD/PROGRESS.md, read every line 1646-2100 via sed. Log is reverse-chronological. Times in the log are UTC (KST = +9). L = PROGRESS line.
Note: rounds 187-190, 180, 182, 184-185 do not appear in this range (log jumps 192→191→186→183→181→179). Range covers R192, 191, 186, 183, 181, 179, 178 … 101 (continuous from 179 down to 101).
All CUB numbers are val_acc_last (%) from metrics.json, epochs_done 100 unless stated. "screen" = seeds 0·4·5 (NOISE 4·5); "final" = seeds 1·2·3. Screen tolerance threshold 81.50 (= 0.67 below Full); Parent-check threshold 2.69.

==========================================================
##### 1. HYPOTHESES / METHODS (one entry per id; chronological order, oldest first)
==========================================================

###### H-C14 — TrustMask-style teacher filtering (analysis) — analysis_cub_teacher_filter_1031_202037_032d
- Prereg a7900dc (made in R100, just outside range). Common-student TCKD analysis: filtering (trustfilt) vs lateroll; teacher top-K (t_pick).
- Blocked: queued in pending 11 during scheduler stops R101-R108 (L2097-2067).
- Verdict R109 (L2058-2063): **P1·P2·P3 all WRONG.** final TCKD filtering − lateroll: K=29 +0.404 [0.309, 0.506], K=12 +0.869 [0.720, 1.025] (filtering worse, worse at smaller K). t_pick worse than lateroll at all K. Numbers in PROPOSALS H-C14 + RESULTS "분석에서 배운 것" (commit 416d298).
- Code P2 flag = true but judged WRONG: prereg (b) "epoch 25 CI upper end < 0"; actual +0.367 [0.277, 0.458]; flag only checked "smaller than final" (L2060).
- Rule (c) → one "instruction test without analysis evidence": trustfilt basic screen (see trustfilt/H-C16).

###### trustfilt selector (TrustMask instruction from QUEUE 20:40) — selectors/trustfilt.py (parent lateroll, uses_teacher_cache)
- screen_trustfilt_k29_s0_1101_052028_1577 (K=29, seed 0, ADAPTIVE=False, EARLY_ONLY=False) submitted R109 (L2061). Result R110 (L2052): 81.83 (total 13.3425 GFLOPs/img) > lateroll@29 s0 81.33, teacher_topk@29 s0 80.50, above 81.50 → not hit by reject rule → continue with new seeds (H-C16). vs lateroll +0.50 < 2.69 → no promotion.
- Interpretation (L2056): not used as "method evidence" since H-C14 TCKD predicted filtering worse; if reproduced, first analyze TCKD–accuracy mismatch (validity req. 3).

###### H-C15 — rollout spatial clumping (multi-view) — analysis_cub_rollout_cluster_1101_052312_4f10
- Prereg 6059daf, analysis/cub_rollout_cluster.py written R102 (L2093). Claim: instead of H-C13's rejected "fixed component", early blocks diffuse the rollout map so top-K clumps into blobs → TCKD loss; causal control = neighbor-suppressed top-K (analysis only).
- Not submitted R102-R108 (scheduler off, pending 11 > 8). Submitted R109 at 05:23 UTC when waiting dropped to 7 (L2062).
- Verdict R110 (L2050): **P1 RIGHT, P2·P3 WRONG.** full rollout map more diffuse (autocorrelation +0.065 [0.061, 0.070]), top-K clumps into fewer blobs, but per-image clumping diff uncorrelated with TCKD loss (K=29 ρ −0.020 [−0.100, 0.069]). Neighbor suppression worsens TCKD (vs roll0, K=29 +0.386 [0.293, 0.485]). Written: "clumping exists but is not the cause of fidelity loss". Neighbor-suppression direction not built.

###### H-C16 — trustfilt@29 seed reproduction — prereg 819adba
- Runs: screen_trustfilt_k29_s4_1101_054136_636e, screen_trustfilt_k29_s5_1101_054141_7ad5 (R110, L2054). P3 comparators (R111, L2046): screen_lateroll_k29_s4_1101_055810_8619, screen_lateroll_k29_s5_1101_055814_a9a4 (selectors/lateroll.py sha 69541b27…), screen_teacher_topk_k29_s4_1101_055819_fa5a, screen_teacher_topk_k29_s5_1101_055826_eae2.
- Interim R111 (L2045): trustfilt s4 epoch 60 val 80.83.
- Verdict R112 (L2039): s4 = 81.33, s5 = 80.83; seed 4·5 mean 81.08 < 81.50 → **P1 WRONG**; s4 = same-seed rollout@29 81.33 → **P2 WRONG**. "seed 0 result (81.83) was noise" → **TrustMask family ended**. seed 0·4·5 mean 81.33.

###### H-C17 — stochastic (Gumbel) top-K mask averaging — prereg 92ea1b1
- R112 (L2042): KD gradient linear in teacher prob → bias of epoch-mean target. Is lateroll Gumbel top-K (τ=1 main) mean closer to full teacher than deterministic top-K; uniform random mean not (metric validity control). Plan: if P1·P3 right → Gumbel selector + K=29 screen s0.
- First run analysis_cub_mask_average_1101_061802_efa4 CRASHED after 7 s (R114, L2027): AttributeError 'NoneType' object has no attribute 'float' — harness/models.py student_forward returns depth-length list with None for unrequested layers; `_roll6` read whole list. Fix `out.attn[i]`, i=6..11, commit 075db77; resubmitted analysis_cub_mask_average_1101_064019_340d (prereg unchanged; not treated as new prereg).
- Verdict R115 (L2020): **P1·P2 WRONG, P3 RIGHT.** final bias_kl(g1) − KL(det): K=49 −0.088 [−0.116, −0.061], K=29 −0.082 [−0.146, −0.022], K=12 +0.139 [0.018, 0.263]. Written: "mean of stochastic sampling not closer to full teacher than deterministic top-K" → direction ended; no Gumbel selector. τ=0.5 lower than det at all K (K=12 −0.330 [−0.428, −0.233]) but not pursued (τ descriptive, no τ-picking) (L2021).

###### H-C18 — lateroll decomposition analysis — analysis_cub_lateroll_decomp_1101_070348_b793 — prereg 717e29e (R116)
- lateroll's 6 screen students + K=29 s0 epoch 25·50; overlap with MaskedKD·rollout·center; swaps L∖M, L∖R → random·grid; center distance. Purpose: AUDIT_PROMPT item 15 decomposition evidence (L2015).
- Verdict R116 (L2017): **P1·P2·P4 RIGHT, P3 WRONG.** K=29 3 students: MaskedKD overlap 0.41~0.48; L∖M → random worsens TCKD +0.31~+0.52 (CI all > 0). rollout overlap 0.74; R − L +0.07~+0.08 (CI > 0). L∖R → random +0.015~+0.033 CI includes 0. lateroll less center-biased than rollout (+0.05~+0.09 patch). No mechanism claim vs rollout. Decomposition vs MaskedKD done; component effect vs rollout (parent) not confirmed (L2018).
- Later cited in audit request R179 as decomposition evidence (L1670).

###### H-C19 — rollout-only tokens (R∖L) swap — analysis_cub_rollout_only_1101_071727_7bcc — prereg 6603dc5 (R117, L2004-2006)
- Claim: replacing R∖L with random outside R∪L improves masked-teacher TCKD? Same 6 lateroll students, 3 at K=29 judged. Pre-stated: won't overturn H-C18 P3 (post-hoc).
- Verdict R118 (L1998): **P1 WRONG, P2 RIGHT.** K=29 TCKD(swapRL_rand) − TCKD(R) CI includes 0 for all 3 students (−0.012·−0.015·−0.022). "Tokens only rollout picks are not distinguishable from random" → rollout-vs-lateroll token decomposition direction ended. P2 unused (near-trivial by definition; reject rule only on P1) (L2000).

###### H-C20 — CLS-weighted NMF concept covering (Codex 11-01 IDEA 2) — analysis_cub_concept_cover_1101_085134_5a45 — prereg b922462 (R122, L1977)
- Student block-8 features → rank-6 NMF concepts; CC = cover CLS-used concepts by diminishing gain; lower TCKD than lateroll on 3 lateroll@29 students? Controls CCu·CW. Basis: multi-view hypothesis (QUEUE 20:40), H-C1a·H-C4. Prereg itself said P1 likely wrong (H-W23·H-C6·H-C15). rank·block·init fixed.
- Verdict R123 (L1972): **P1 WRONG, P2·P3 RIGHT.** TCKD(CC) − TCKD(L) = +3.37·+3.36·+3.35 (CI all > 0). CC (3.69~3.73) worse than random (2.06); overlap with lateroll 4% < chance (15%). "CLS-weighted concept covering does not preserve KD signal better than lateroll" → concept-cover family closed. P2 (CC < CW) unused. No post-hoc cause analysis (L1974).

###### H-C21 — lateroll K=20 probe — prereg 3a7f8ee (R126, L1957)
- Does lateroll stay within screen tolerance (81.50) at K=20? Primary metric = min K within tolerance. Source lateroll@69541b, K only. Prediction "outside" (interpolation ≈ 79.8); if outside, won't scan 20~29.
- Runs: screen_lateroll_k20_s0_1101_100242_f95e, screen_maskedkd_k20_s0_1101_100251_336a, screen_rollout_k20_s0_1101_100255_f59b, screen_random_k20_s0_1101_100259_6430. Interim R127 (L1952): rollout_k20 val e10 51.50.
- Verdict R128 (L1945): **P1 wrong (within tolerance), P2 right.** lateroll@20 s0 82.00, rollout@20 79.83, maskedkd@20 78.00, random@20 73.33. One seed → not primary metric. maskedkd−random gap 4.67 → token selection matters at K=20.
- Rule said lateroll@20 seed 4·5 next, but NOT submitted: QUEUE (top priority) stopped rollout-variant exploration, fixed lateroll as K=29 baseline (L1946). → Unfinished.

###### H-C22 — per-image teacher budget go/no-go (stage 0) — analysis_cub_budget_gonogo_1101_104255_4a16 (priority 5) — R128 (L1947)
- KD signal quality = logit gradient error vs full KD ‖p_T − q_K‖₂; K=0 (CE only) ‖p_T − y‖₂. H1 per-image needed-K distribution; H2 interp (align·spread·sal_last·drift) vs non-interp (kd29·ent) signals; H3 oracle continuous allocation vs fixed K vs all/none; H4 mentor's inverted-U (per-image KD gain vs CE student–teacher attribution agreement). Prior expectation "H2 fails" due to H-C7.
- Blocked by lock mismatch (R128) and zombie scheduler (R129). Done rc 0 by R130.
- Verdict R130 (L1933): **H1 FALSE 0/5, H3 TRUE 5/5, H2: in aon form random also 5/5 → no signal info; lin form all signals worse than fixed K; branch comparison (K=29) uncertain; H4 not inverted-U.** Per prereg (H1 false → direction ended) → per-image budget direction ended; didn't redefine H1 (K=0 inclusion). Mismatch QUEUE description ("if requirements similar") vs actual failure shape ("mostly skewed to 0") put on PROGRESS first line for human (L1934).
- Consistency (L1935): screen 3-seed CE 80.83 > maskedkd@29 79.67, center@29 79.61.

###### H-C23 — all/none concentration by training (rand_dyn, dynkd) — prereg commit 48898ca (R138, L1892); human QUEUE faeb3cd
- P1 rand_dyn 3-seed mean > maskedkd@29 (79.67) & pairs 2/3; P2 dynkd > rand_dyn same rule; P3 (larger diff at K=12) only if P1 true. Budget caveat: batch 128, only 18 images get full teacher → mean 27.6 tokens (~5% cheaper than fixed 29); measured total 12.5819 GFLOPs/img, teacher 4.9397, mean_kept 27.56 (~3% cheaper per L1849).
- K=29 runs: screen_dynkd_k29_s0_1101_145520_48c3 = 80.33; screen_rand_dyn_k29_s0_1101_145525_79b0 = 80.83; screen_dynkd_k29_s4_1101_145529_d102 = 80.67; screen_rand_dyn_k29_s4_1101_145534_d590 = 80.33; screen_dynkd_k29_s5_1101_150155_f994 = 81.33; screen_rand_dyn_k29_s5_1101_151255_4296 = 81.83 (L1849, 1839, 1834, 1829).
- Verdict K=29 R150 (L1830): **P1 TRUE** — rand_dyn 81.00 > maskedkd@29 79.67, pairs +1.67·+0.67·+1.67. **P2 FALSE** — dynkd 80.78; dynkd − rand_dyn pairs −0.50·+0.33·−0.50, uncertain. rand_dyn − CE mean +0.17 (pairs +2.17·−2.17·+0.50) → gain mainly "removing masked teacher worse than labels". rand_dyn − rollout@29 +0.06, − lateroll@29 −1.00.
- P3 K=12 runs (R150 submit; R151-154): screen_rand_dyn_k12_s0_1101_163714_2f8d = 79.50 (total 9.5632, teacher 1.921, mean_kept 10.72; ~5% cheaper than fixed K=12 total 10.07); screen_dynkd_k12_s0_1101_163718_78af = 79.83; screen_rand_dyn_k12_s4_1101_163722_152f = 81.33; screen_maskedkd_k12_s4_1101_163726_3dc8 = 77.17 (total 10.0734, mean_kept 12); screen_dynkd_k12_s4_1101_163733_a713 = 81.00; screen_rand_dyn_k12_s5_1101_163737_06e0 = 81.83; screen_maskedkd_k12_s5_1101_163741_b2e9 = 77.00; screen_dynkd_k12_s5_1101_163746_4a1a = 81.50.
- Verdict P3 R153 (L1811): **TRUE.** K=12 rand_dyn 80.89 − maskedkd 76.72 = +4.17 > K=29 +1.33 (pairs +3.50·+4.17·+4.83). rand_dyn@12 − CE mean +0.06 (pairs +0.83·−1.17·+0.50) → rand_dyn at CE level at K=12·29; gain = removing bad masked teacher; no visible addition from full teacher on few images.
- P2 at K=12 descriptive R154 (L1803): dynkd@12 mean 80.78 − rand_dyn@12 80.89 = −0.11, pairs +0.33·−0.33·−0.33 → uncertain.
- "Baseline supplement" (commit 2210ce3, R152, L1819): screen_rollout_k12_s4_1101_171039_2114 = 77.67 (total 10.0776, teacher 2.446); screen_rollout_k12_s5_1101_171046_f2c5 = 78.33; screen_lateroll_k12_s4_1101_171051_5464 = 78.50 (total 10.0753); screen_lateroll_k12_s5_1101_171055_ddbf = 78.83. seed 0·4·5 means: rollout@12 78.11, lateroll@12 78.56, maskedkd@12 76.72 — all below CE 80.83. rand_dyn@12 − lateroll@12 pairs +1.17·+2.83·+3.00 (L1791). seed 0 refs: maskedkd@12 76.00, rollout@12 78.33, lateroll@12 78.33, CE 78.67 (L1824). seed 4: CE 82.50 (L1797).

###### dynkd (named method in H-C23) — entropy-based all/none selection; P2 FALSE/uncertain at K=29 and K=12 (above).
###### rand_dyn (builtin baseline added by human commit faeb3cd) — random all/none; see H-C23/H-C25/H-C27/H-C28.

###### H-C24 — signal comparison in all/none frame, K=12 — prereg commit bf15ed2 (R154, L1804)
- align_dyn (interp: full teacher to images with low rank correlation student rollout vs cached teacher rollout; cache cost subtracted → m=6) vs kdhist_dyn (non-interp: images with large last KD loss, m=7, same cost as rand_dyn). Both = per-branch primary signals fixed in H-C22. Rule mean + pairs 2/3; mean diff ≤ 0.33 uncertain. Prediction: both uncertain vs rand_dyn.
- Smoke: smoke_align_dyn_k12_s0_1101_174711_95af done (mean_kept 9.1875 = 6·196/128; teacher cache 35.13 GFLOPs/img one-time → smoke 35.24/step, screen ~0.35) (L1798); smoke_kdhist_dyn_k12_s0_1101_174717_2197 done (mean_kept 10.72 = 7·196/128; total 9.5632; val 0.0 meaningless, align smoke 0.2) (L1792).
- Runs: screen_align_dyn_k12_s0_1101_174726_2df8 = 80.17 (total 9.6306); screen_align_dyn_k12_s4_1101_174735_5d50 = 80.83; screen_align_dyn_k12_s5_1101_174743_56e0 = 80.50; screen_kdhist_dyn_k12_s0_1101_174730_0fb5 = 80.00 (total 9.5632); screen_kdhist_dyn_k12_s4_1101_174739_13a9 = 80.83; screen_kdhist_dyn_k12_s5_1101_174748_53c6 = 79.83. Interim pairs vs rand_dyn@12: align +0.67·−0.50, kdhist +0.50·−0.50 (L1786).
- Verdict R158 (L1780): **Q1 align_dyn > rand_dyn FALSE** (80.50 vs 80.89, −0.39, pairs 1/3). **Q2 kdhist_dyn > rand_dyn FALSE** (80.22, −0.67, pairs 1/3). **Q3 kdhist − align −0.28 → uncertain.** Written: "in all/none frame the gain is concentration itself; neither interp nor learning-state signal improves selection over random at K=12." No K=29 check. "FALSE" is rule verdict, not claim signals are worse than random.
- Inverted-U (middle agreement) and mix allocation not submitted (wait-8 limit, weak offline evidence) (L1807).

###### H-C25 — all/none efficiency curve end (rand_dyn@49·98) — prereg commit 4e3e789 (R158, L1781)
- R1: K=49 rand_dyn − maskedkd < K=29 +1.33. R2: rand_dyn@98 < maskedkd@98 (82.56).
- Runs: screen_rand_dyn_k49_s0_1101_190515_ccab = 80.00; _k49_s4_1101_190522_983e = 81.33; _k49_s5_1101_190526_0e9d = 81.33 (total 16.42); screen_rand_dyn_k98_s0_1101_190530_0832 = 80.67; _k98_s4_1101_190535_b5c8 = 81.50; _k98_s5_1101_190539_cd98 = 81.67 (total 25.21) (L1772).
- Verdict R159 (L1773): **R1 TRUE** — K=49 rand_dyn − maskedkd mean +0.11 (pairs −0.50·+0.83·0.00) < +1.33. **R2 TRUE** — rand_dyn@98 81.28 < maskedkd@98 82.56 (pairs −0.33·−0.50·−3.00, 3/3). rand_dyn flat 80.89~81.28 over K=12~98 (CE level). Curves cross near K=49; concentration gains only in K≤29 where MaskedKD < CE.
- Claim in R159 (L1774) that K=98 rand_dyn's 1/3-of-Full gain "not due to normalization" (harness/train.py line 176) was CORRECTED in R160 (L1767): batch KD weight differs (rand_dyn@98 0.25 vs maskedkd@98/Full 0.5) → R2 confounds covering and KD weight.

###### H-C26 — mk_halfkd ablation (KD-weight confound) — prereg commit 1a2c682 (R160, L1768)
- selectors/mk_halfkd.py = MaskedKD top-K + all-image kd_weight 0.5 (0.5·CE + 0.25·KD; teacher cost = maskedkd@98). Diagnostic, not claim. Rule: midpoint 81.92 ± 0.33 and pairs 2/3 → D1 covering / D2 dilution / uncertain.
- smoke_mk_halfkd_k98_s0_1101_203947_428e: rc 0, epochs_done 1, teacher 17.41 + student 7.63 = 25.04 GFLOPs/img; harness/train.py lines 132·164 confirm kd_weight enters as `ALPHA*w*KD` without renormalization (L1762).
- Runs: screen_mk_halfkd_k98_s0_1101_203954_2f5c = 81.33; _s4_1101_203959_bb22 = 81.50; _s5_1101_204003_05ab = 82.67 (total 25.04) (L1757).
- Verdict R162 (L1758): mean 81.83 inside 81.92 ± 0.33 → **uncertain** (part covering, part dilution). vs rand_dyn@98 pairs +0.67·0.00·+1.00; vs maskedkd@98 +0.33·−0.50·−2.00. D1 not confirmed. RESULTS: R2 shouldn't be read as pure covering effect.

###### H-C27 — reproduce crossover on fresh seeds 6·7 — prereg commit 3bf625b (R163, L1752)
- Crossover: K=29 rand_dyn > maskedkd, K=98 rand_dyn < maskedkd. builtin only. Rule: both seeds predicted sign → reproduced; else "reproduction uncertain".
- Runs: screen_rand_dyn_k29_s6_1101_215056_3fe9 = 81.67; screen_maskedkd_k29_s6_1101_215100_14b0 = 80.50; screen_rand_dyn_k98_s6_1101_215105_a208 = 81.33; screen_maskedkd_k98_s6_1101_215109_4112 = 82.17; screen_rand_dyn_k29_s7_1101_215113_d43f = 81.50; screen_maskedkd_k29_s7_1101_215118_b650 = 81.67; screen_rand_dyn_k98_s7_1101_215122_b95c = 81.83; screen_maskedkd_k98_s7_1101_215126_017f = 82.50.
- Verdict R168 (L1723, L1727): **C1 "reproduction uncertain"** (K=29 pair seed 6 +1.17, seed 7 −0.17; 5-seed pairs 4/5 positive, mean +1.00). **C2 "K=98 reproduced"** (seed 6 −0.83, seed 7 −0.67; 5-seed 5/5 negative, mean −1.07). RESULTS: efficiency-curve K≤29 statement weakened.
- Reason for H-C27 (L1754): mentor inverted-U already tested (H-C22 H4: no); mix allocation weak (H-C24 note).

###### H-C28 — CE·Full seeds 6·7 reference — prereg commit dac9311 (R168, L1724)
- Runs: screen_ce_k0_s6_1101_230256_cb6e = 81.33; screen_ce_k0_s7_1101_230304_50d4 = 80.17; screen_full_k196_s6_1101_230309_8730 = 82.00; screen_full_k196_s7_1101_230313_4eff = 82.33.
- E1 R169 (L1719): rand_dyn@29 − CE = +0.33 (s6), +1.33 (s7) → **E1 "rand_dyn ≈ CE" not reproduced on seeds 6·7** (s7 outside threshold 0.83; direction rand_dyn > CE). seed 7 CE within seed 0·4·5 range → not "easy seed".
- E2 R170 (L1714): Full − CE +0.67 (s6), +2.17 (s7) → **E2 "KD gain reproduced"**. 5-seed mean CE 80.80, Full 82.17 (KD gain +1.37). vs CE 5-seed: rand_dyn@29 +0.43, maskedkd@29 −0.57, rand_dyn@98 +0.60, maskedkd@98 +1.67. RESULTS "rand_dyn is CE level" softened.

###### H-C29 — mix_dyn (half budget full-teacher random images, rest MaskedKD top-K) — prereg commit 4ec930f (R171, L1710)
- selectors/mix_dyn.py, ratio 0.5 fixed; trysel K=29 total 12.988 GFLOPs/img (= maskedkd@29). QUEUE 2026-11-01 22:40 named "some full, rest small K" as candidate. Diagnostic, no audit.
- Runs: screen_mix_dyn_k29_s0_1102_002353_9d45 = 79.17; _k29_s4_1102_002357_d2a8 = 78.00; _k29_s5_1102_002401_a7c4 = 78.67 (mean 78.61); screen_mix_dyn_k98_s0_1102_002405_3354 = 81.33; _k98_s4_1102_002410_a8ef = 80.50; _k98_s5_1102_002414_ad9e = 82.00 (total 25.16; mean 81.28).
- Verdict K=29 R172 (L1705): **M1 FALSE, opposite to prediction** (− maskedkd@29 pairs 0.00·−1.67·−1.50, mean −1.06). **M2 mix < rand_dyn** (pairs −1.67·−2.33·−3.17, 3/3, as predicted). Mix below both ends at K=29.
- Verdict K=98 R174 (L1695): **M3 front uncertain** (− rand_dyn@98 pairs +0.67·−1.00·+0.33, mean 0.00); **M3 back TRUE** (− maskedkd@98 pairs +0.33·−1.50·−2.67, mean −1.28). mix ≈ rand_dyn < maskedkd, not the predicted "middle"; not "additive". H-C29 closed.

###### H-C30 — fixed-K efficiency curve K=98 cell (rollout·lateroll) — prereg commit 2e17f9e (R175, L1690)
- Runs: screen_rollout_k98_s0_1102_020122_4467 = 81.17; _s4_1102_020129_44d7 = 81.00; _s5_1102_020133_2625 = 82.00 (mean 81.39); screen_lateroll_k98_s0_1102_020138_8a4c = 82.17; _s4_1102_020142_9191 = 82.83; _s5_1102_020146_a022 = 82.50 (mean 82.50). total 25.04 GFLOPs/img.
- R176 (L1688): rollout s0 vs same-seed maskedkd@98 81.00 → +0.17.
- Verdict R177 (L1681): **F2 FALSE** (81.39 < threshold 81.50, opposite to prediction; vs K=49 81.28 +0.11). **F3 rollout side: maskedkd@98 > rollout@98** (pairs +0.17·−1.00·−2.67, mean −1.17).
- Verdict R178 (L1676): **F1 TRUE** (82.50 ≥ 81.50); **F3 lateroll side uncertain** (vs maskedkd@98 mean −0.06, pairs +1.17·+0.83·−2.17). Conclusion: at K=98 gains among fixed-K rules vanish; lateroll curve flat 82.0~82.5 from K=29. H-C30 closed.

###### H-C31 — CUB final efficiency curve at K=49 (lateroll vs refs), same-total-cost comparison — prereg R179 (L1671)
- Reason: AUDIT_PROMPT item 17 same-total-cost comparison lateroll@29 12.99 vs maskedkd@49 16.44 needs CUB final K=49; none existed. K=12 skipped (lateroll < CE in screen, 78.56). One seed at a time (7 jobs/seed), yield GPU to Aircraft.
- seed 1 runs: final_lateroll_k49_s1_1102_034050_9f5a; final_maskedkd_k49_s1_1102_034050_d0b8; final_rollout_k49_s1_1102_034050_c1e4; final_tome_k49_s1_1102_034050_9b6d; final_grid_k49_s1_1102_034050_f172; final_center_k49_s1_1102_034050_dbd2; final_random_k49_s1_1102_034050_5828 (full s1 existed). Results (R181, L1661): lateroll@49 s1 81.83, maskedkd@49 s1 82.17, rollout@49 s1 82.50, tome@49 s1 79.67 (grid·center·random s1 running, values not recorded in range).
- seed 2 runs (R181, L1662): final_lateroll_k49_s2_1102_043001_b758 = 82.33 (R183, L1657); final_maskedkd_k49_s2_1102_043001_cd83; final_rollout_k49_s2_1102_043001_2aed; final_tome_k49_s2_1102_043001_61ab; final_grid_k49_s2_1102_043001_e20e; final_center_k49_s2_1102_043001_d845; final_random_k49_s2_1102_043001_3091 = 78.83 (16.4594 GFLOPs/img) (R186, L1653). "seed 2 7개 완료" by R186.
- seed 3 not yet submitted at R192 (L1648). G1~G3 verdict pending (after 3 seeds). → UNFINISHED.

###### lateroll@29 (main candidate) — Parent check / promotion / final / audit
- Screen: lateroll@29 s0 81.33, s4 = 82.33 (screen_lateroll_k29_s4_1101_055810_8619, R114 L2030), s5 = 82.33 (screen_lateroll_k29_s5_1101_055814_a9a4, R115 L2022); mean 82.00 ≥ 81.50. Same-cost rollout@29 80.94, maskedkd@29 79.67 outside (L2022).
- Not promoted (R115, L2023): vs rollout@29 mean +1.06 < threshold 2.69 → Parent check fails (same as R99 lateroll@49); mechanism (roll from block 6) unresolved.
- Paired lateroll − rollout (R116, L2012): K=49 s0 82.67−81.67=+1.00, s4 81.67−81.17=+0.50, s5 82.00−81.00=+1.00; K=29 s0 81.33−80.83=+0.50, s4 82.33−81.33=+1.00, s5 82.33−80.67=+1.67; all 6 positive, means +0.83, +1.06 < 2.69. CUB val 600 imgs → 0.17 %p = 1 image.
- STUCK written R116 (L2013): threshold 2.69 > rollout@49 (81.28) → Full (82.17) distance 0.89 → rollout child must beat Full by 1.8 %p.
- Screen same-K comparisons: K=29 seed 0·4·5 means center 79.61, tome 80.39 vs lateroll 82.00, rollout 80.94, maskedkd 79.67, teacher_topk 80.00; lateroll−center mean +2.39 (s0 +2.33, s4 +2.83, s5 +2.00), lateroll−tome mean +1.61 (+1.67·+1.83·+1.33) (R121, L1984). K=49 means center 80.44, tome 79.83 vs lateroll 82.11, rollout 81.28, maskedkd 80.78; lateroll−center +2.50·+1.34·+1.17 (mean +1.67), lateroll−tome +3.67·+1.34·+1.83 (mean +2.28) (R125, L1963).
- Final (QUEUE instruction "answer to lateroll STUCK", source sha 69541b): s1 final_lateroll_k29_s1_1101_104303_ef38 = 82.33; s2 final_lateroll_k29_s2_1101_125958_6470 = 80.33; s3 final_lateroll_k29_s3_1101_140937_ec98 = 81.50; mean 81.39 (L1928, L1913, L1896).
- Final refs @29 seeds 1·2·3 (means): maskedkd 81.33·79.17·80.17 = 80.22; rollout 81.33·79.33·80.67 = 80.44; tome 80.67·78.67·80.00 = 79.78; center 78.33·77.17·79.33 = 78.28; grid 75.50·75.83·74.67 = 75.33; random 74.67·75.00·75.17 = 74.94; Full 82.83·79.83·82.50 = 81.72. Paired lateroll − X: maskedkd +1.00·+1.16·+1.33; rollout +1.00·+1.00·+0.83; tome +1.66·+1.66·+1.50; center +4.00·+3.16·+2.17; grid +6.83·+4.50·+6.83; random +7.66·+5.33·+6.33; Full −0.50·+0.50·−1.00 (mean −0.33, ~30% total cost) (L1879-1880, 1874, 1869, 1864, 1859, 1854, 1844).
- Audit claim (R179, L1670): compare(final, cub, seed 1·2·3) lateroll@29 − maskedkd +1.17 [+0.75, +1.58], − rollout +0.94 [+0.71, +1.18], − tome +1.61 [+1.37, +1.85], − grid +6.06, − center +3.11 [+0.83, +5.39], − random +6.44, − full −0.33 [−2.23, +1.56]. Caveats: below threshold 1.92, Parent check UNPROVEN, novelty weak, harness digest ≠ current lock 1f0373dc8ed0.
- Audit outcome: 04:23 NEEDS-MORE (past lock digest unverifiable), 04:55 NEEDS-MORE again (diff body·PROPOSALS) → STUCK (L1660, L1656). Still NEEDS-MORE at 12:32 (L1646).

###### teacher_topk@29 (validity-requirement-2 baseline: teacher-map methods must beat same-K teacher_topk)
- s0 = 80.50 (screen_teacher_topk_k29_s0_1031_202120_8e2b, total 13.3554) (R110, L2051); s4 = 78.83 (screen_teacher_topk_k29_s4_1101_055819_fa5a, 13.36) (L2022); s5 = 80.67 (screen_teacher_topk_k29_s5_1101_055826_eae2, 13.3554) (L2010). mean 80.00, outside tolerance; below lateroll 82.00, rollout 80.94. Same direction as MaskedKD paper "selecting by teacher attention is bad".

###### Codex idea 1 — contrastive token gate / margin attribution (PROPOSALS "2026-11-01 ideas from Codex (independent)")
- Appended R104 (L2082). Checked against existing results R105 (L2077): class-evidence family; H-C5·H-C6 logit-lens class evidence corr with add-one TCKD recovery −0.091; H-C2a patchcam KL worse than random (K=25 4.83 vs 3.03). Priority after H-C15; not rejected (margin form not measured). R120 (L1989): H-C5 (analysis_cub_token_marginal_1031_165359_d18b)·H-C6 student signals (gradxin, logit lens, predicted-class evidence) failed |ρ| 0.1; class-evidence negative → overlaps rejected axis. R123/R124 (L1975, L1969): on hold / "no basis". Never run in range.

###### Codex idea 2 — CLS-weighted NMF concept covering → became H-C20 (above). R121 (L1985) distinguishes feature covering vs spatial covering (H-C15).

###### Dropped / not-built directions (with reasons)
- Gumbel lateroll selector: not built (H-C17 P1 false) (L2020).
- Neighbor-suppression selector: not built (H-C15) (L2050).
- Schedule direction (K varies over training): not submitted — harness measures FLOPs only in first few steps (harness/train.py line 267) → unfair (R112, L2041).
- Per-image K allocation via lateroll mass covering: dropped (H-C7 analysis_cub_adaptive_budget_1031_170029_c9ac already rejected; concentration signal +0.534 [+0.418, +0.653]) (R116, L2014).
- lateroll@20 seeds 4·5: not submitted (QUEUE priority) (L1946).
- Inverted-U (mentor) — tested as H-C22 H4: not inverted-U (L1933); not re-run (L1754, L1807).
- Mix allocation — initially withheld (R154 L1807, R159 L1775, R163 L1754), later run as H-C29 after QUEUE.
- Referenced older ids (only mentioned): H-C1a, H-C2a, H-C4, H-C5, H-C6, H-C7, H-C13, H-W23, H-C17~H-C20 "rejected" summary (L1959).

###### BASELINE NUMBERS seen in range
- CUB screen CE: seed 0 78.67, seed 4 82.50 (L1824, L1797); 3-seed CE 80.83 (L1935); 5-seed CE 80.80 (L1714); s6 81.33, s7 80.17.
- CUB screen Full: 82.17 (5-seed mean incl s6 82.00, s7 82.33; L1714; also used as rollout@49 → Full 82.17 in L2013).
- CUB screen maskedkd@29 3-seed 79.67; maskedkd@98 82.56 (3-seed) / s0 81.00; maskedkd@12 76.72; maskedkd@49 80.78; rollout@49 81.28; rollout@29 80.94; lateroll@49 82.11; center@49 seed0 80.17, tome@49 seed0 79.00, grid@49 s0 77.33, random@49 s0 78.83 (L1979); K=29 seed 0 grid 74.50·random 74.00·tome 79.67·center 79.00 (L1994).
- CUB final Full KD s1 cub_final_full_k196_s1_1030_153055_d87b = 82.83; s2 final_full_k196_s2_1101_125958_cc04 = 79.83 (3.00 lower than s1); s3 final_full_k196_s3_1101_140937_e8fa = 82.50 (total 42.7686) (L1928, L1885, L1844).
- Waterbirds stage-2 (harness auto, not claims): waterbirds_final_maskedkd_k98_s3_1031_201502_0f31 val mean 90.91 (25.04) (L2035); waterbirds_final_ce_k0_s3_1031_201502_f7a9 done (no value) (L2045); waterbirds_final_maskedkd_k29_s1_1031_201502_4be8 = 87.24 (12.9875) (L2011); waterbirds_final_random_k29_s1_1031_201502_830c = 81.57 (13.0024) (L2004); waterbirds_final_tome_k29_s1_1031_201502_610a = 89.74 (11.9985) (L1999); waterbirds_final_oracle_k12_s1_1031_201502_7b51 = 88.24 (45.2138; analysis-only oracle) (L1993).
- Aircraft gate (stage 2 = FGVC-Aircraft): aircraft_final_full_k196_s1_1102_123044_ed5d (e75 at 13:10 UTC), aircraft_final_maskedkd_k98_s1_1102_123044_bd9b (e28) (L1654); aircraft_final_ce_k0_s3_1102_132227_55cb = 66.43; aircraft_final_maskedkd_k29_s1_1102_132227_6542 = 66.71 (L1650); aircraft_final_full_k196_s3_1102_132227_69cc = 67.43; aircraft_final_maskedkd_k98_s3_1102_132227_c979 = 67.00 (L1647). 3-seed means / paired CI not yet written in range.
- GFLOPs/img totals: fixed K=29 maskedkd 12.9881, rollout 12.9923, lateroll 12.99, center/grid/random 13.003, tome 11.999; K=49 16.4594 (center/random), tome@49 14.4982; K=98 25.04; K=12 maskedkd 10.0734, rollout 10.0776, lateroll 10.0753; Full 42.7686; rand_dyn/dynkd@29 12.5819; rand_dyn/dynkd/kdhist@12 9.5632; align_dyn@12 9.6306; rand_dyn@49 16.42, @98 25.21; mix_dyn@98 25.16; teacher_topk@29 13.3554; trustfilt@29 13.3425.

==========================================================
##### 2. SETTINGS / PIVOTS
==========================================================
- R100/R101 context (L2097-2101): working on QUEUE 20:40 TrustMask instruction (QUEUE last change 4a6deb7). Waterbirds stage-2 baselines (harness auto) running in background through R119 (L1993: last one oracle@12 s1 → queue empty).
- R102 (L2096): no local trysel/analysis runs (AGENT_PROMPT item 4) → errors surface only after submission (confirmed by H-C17 crash R114).
- R112 (L2041): schedule-K direction ruled out because harness FLOPs measured only in early steps (train.py 267).
- R116 (L2013, L2016): STUCK on Parent check structural problem; deadline 11-04 mentioned (AUDIT_PROMPT 5·13: non-rollout-child method must beat rollout above threshold in final).
- R128 (L1944-1946): **PIVOT** by human commits 97b3249·292ef47 — QUEUE: per-image teacher token budget; harness: per-image budget·observe·ALLOC_REFS 5. QUEUE stopped rollout-variant exploration; lateroll fixed as K=29 fixed baseline; lateroll@29 final seeds 1·2·3 to run.
- R130 (L1932-1936): H-C22 H1 false → per-image budget direction ended per prereg; "Teachability 정리" in RESULTS per QUEUE '종료 시'; awaiting human.
- R138 (L1891): **PIVOT** human commit faeb3cd: rand_dyn baseline, scheduler zombie fix, QUEUE "confirm all/none concentration by training" → H-C23…
- QUEUE 2026-11-01 22:40 (referenced L1775, L1696, L1711, L1717): stage 1 (P1·K=12·signal comparison), stage 2 (mentor efficiency curve: accuracy vs mean teacher GFLOPs), '종료 시' wait after Teachability summary; mix candidate listed.
- R159 decision (L1775): no new selector exploration until human instruction — reaffirmed R160-R178.
- Seed scheme (L1725): harness baseline seeds screen 0, NOISE 4·5, FINAL 1·2·3; seeds 6·7 used as fresh reproduction seeds (H-C27, H-C28).
- R175 (L1691): K=98 not in config.BASELINE_KEEPS (49·29·12).
- R179 (L1666): **PIVOT** human commit 8f67ca5: stage 2 = FGVC-Aircraft; per-image budget exploration ended; to-do items 1-5 (1 Teachability conclusion, 2 lateroll audit request, 3 efficiency curve, 4·5 Aircraft — wait for gate and audit PASS).
- QUEUE 2026-11-02 08:50 (L1660, L1658): forbids new analysis/selectors; item 5 = what to do if Aircraft gate fails (record and wait for human) (L1655). QUEUE later sections 14:10 (L1656), 14:30 (L1652).
- Datasets in range: CUB (screen/final), Waterbirds (stage-2 harness baselines), Aircraft (stage 2 from R179).

==========================================================
##### 3. HUMAN INTERVENTIONS
==========================================================
- 63cc33b (R109, L2058): restarted scheduler → STUCK (scheduler stops) released. QUEUE unchanged.
- 97b3249·292ef47 (R128, L1944): QUEUE per-image teacher token budget; harness per-image budget·observe·ALLOC_REFS 5 → caused lock mismatch (sched.log 461).
- Human restart of scheduler after zombie STUCK (R130 L1932 "scheduler running again (zombie STUCK released)"; exact commit not named in R130).
- QUEUE instruction "answer to lateroll STUCK" (R131 L1929, R136 L1904): run lateroll@29 final seeds 1·2·3 as fixed-K baseline (not claim).
- PROGRESS first line "direction ended" human-judgment request unanswered (R134-R137, L1912, 1907, 1899).
- faeb3cd (R138, L1891): rand_dyn baseline added, scheduler zombie fix, QUEUE "confirm all/none concentration by training". QUEUE 2026-11-01 22:40 = latest QUEUE through R178.
- 8f67ca5 (R179, L1666): stage 2 = FGVC-Aircraft, per-image budget exploration ended, to-do 1-5.
- QUEUE 2026-11-02 08:50 (L1660), 14:10 (L1656), 14:30 (L1652) sections; human said they would restart Aircraft (BOOT_STATUS stage2) (L1656). Aircraft gate subsequently running by R186 (L1654) → implies human re-enabled.
- Human commits faeb3cd·8f67ca5 changed harness digest vs lock 1f0373dc8ed0 (caveat L1670).

==========================================================
##### 4. INFRA / HARNESS PROBLEMS
==========================================================
- R101-R108 (L2097-2064), 2026-10-31 21:23 → 11-01 04:35 UTC: **scheduler stopped** (2nd through 9th stop; R100 was the 1st). queue/running 0, queue/pending 11 (H-C14, teacher_topk@29 s0, 9 Waterbirds stage-2 baselines); no harness.scheduler process; GPU 0% (·84 MiB from R104); sched.log last line 07:36; pull.log "Already up to date". STUCK on PROGRESS first line from R101, updated each round. Agent did not run training directly (AGENT_PROMPT item 4). Resolved R109 by human commit 63cc33b.
- Pending 11 > wait limit 8 (AGENT_PROMPT item 6 / line 51) blocked H-C15 submission R102-R108.
- R114 (L2027): H-C17 analysis crash after 7 s, AttributeError (student_forward None layers); fixed commit 075db77.
- R116 (L2014): accidentally overwrote analysis/cub_adaptive_budget.py; restored to HEAD, no commit diff.
- R124 (L1968): background wait command needed approval in unattended session → blocked. Same rule cited R161 (L1764), R164, R172, etc. ("백그라운드 대기는 무인 라운드에서 허용되지 않는다").
- R128 (L1950): sched.log line 461 "LOCK harness digest 3b594cc1646f vs locked 1de56a738eb7; not starting jobs" after human harness change.
- R129 (L1938-1943): lock now OK (3b594cc1646f) but **scheduler zombie stall**: H-C21 4 jobs finished; after scheduler os.execv restart not reaped → zombies; alive() (scheduler.py line 37, os.kill(pid,0)) treats zombie as alive → running/ 4 fill MAX_JOBS=4. STUCK; agent did not kill processes or fix harness. Resolved by R130; fix committed by human in faeb3cd (L1891).
- R154 (L1807): arbitrary Python (CPU unit check) blocked by permissions → used harness smoke tier (30 steps).
- GPU idle periods: R119 queue empty GPU 0% (L1993); R121 GPU idle (L1985); R122 queue empty 30 min (L1976); R125 queue empty (L1961); R126 queue empty 31 min (L1956); R149 1 GPU slot idle ~1 h (L1835-1836); R157 2 slots briefly idle (L1788); R159/R162/R170/R174/R178 GPU empty after decisions; R160 ~30 min idle (L1766); R163 ~30 min idle (L1751); R171 31 min idle GPU 0% (L1709); R175 ~30 min idle GPU 0% (L1689).
- Wait-cap (8) deferrals: R110 (L2055), R128 (L1949), R130-R135 (lateroll s3 deferred; would be 9-11), R138-R139 (seed 5 pair).
- log.txt has no per-epoch val_acc → no interim verdicts (R161, L1763).
- Smoke val_acc 0.0/0.2 meaningless (30 steps) (L1792). Teacher cache one-time cost 35.13 GFLOPs/img shows as 35.24/step in 1-epoch smoke (L1798).
- Aircraft: R179 BOOT_STATUS no `[stage2]` line yet (L1666); R181 **Aircraft download failed (stage2_boot.log curl 28)** → to human (L1663); R183 BOOT_STATUS last line 04:37 `[stage2] STOPPED: aircraft data preparation failed` (L1656). By R186 Aircraft gate running (L1654).
- Audit bundle issues: R179 only 6 run ids listed to fit bundle 180k (L1670); harness digest differs from lock 1f0373dc8ed0 (L1670); R183 audit blocked twice by bundle composition (04:23 past digest; 04:55 diff body·PROPOSALS), no path to insert evidence (L1658).
- Pending-file deletion considered harness-external manipulation → not done (R112, L2040).

==========================================================
##### 5. AUDIT EVENTS
==========================================================
- R101-R178: "no new audit result", no AUDIT_REQUEST.md (repeated each round). AUDIT.md last change faab686 (R134, L1912); "AUDIT last change 10-31" (R178, L1674).
- Throughout R115-R125: lateroll not promoted, no audit requested due to Parent check failure (threshold 2.69) → STUCK (R116, L2013). Descriptive records labeled "pre-audit, Parent check STUCK" (L1963, L1984).
- R179 (L1669-1670): audit request agent/AUDIT_REQUEST.md for lateroll@29 (numbers in §1); caveats: threshold 1.92 not met, Parent check UNPROVEN, novelty weak, digest mismatch.
- R181 (L1660): AUDIT.md 04:23 codex: lateroll@29 NEEDS-MORE again (past lock digest can't be verified) → STUCK at top.
- R183 (L1656, L1658): AUDIT.md 04:55 codex: NEEDS-MORE again (diff body·PROPOSALS). Decision: don't re-request until human action.
- R186-R192 (L1646, 1649, 1652): AUDIT.md last audit 12:32 NEEDS-MORE (STUCK at top).
- Items 4·5 (Aircraft) were to wait for audit PASS (L1673) — no PASS in range.

==========================================================
##### 6. UNFINISHED ITEMS (as of end of range, R192)
==========================================================
- H-C31: seed 3 not submitted; G1~G3 verdict pending; seed 1 grid·center·random@49 and seed 2 maskedkd/rollout/tome/grid/center@49 values not recorded in range (only lateroll s2 82.33, random s2 78.83) (L1648, L1653, L1661).
- Aircraft gate: 3-seed means and paired CI not yet written; K=29·12 baseline seed 1 still to record (L1648, L1651). Gate outcome unknown in range.
- lateroll@29 audit: STUCK (NEEDS-MORE ×2 at 04:23, 04:55; still 12:32 NEEDS-MORE); awaiting human action (L1658, L1646).
- Parent-check STUCK (R116) — superseded by QUEUE answer to run final, but never "passed".
- H-C21 lateroll@20 seeds 4·5 never run (L1946).
- Codex idea 1 (contrastive margin attribution) never run; "not rejected" (L2077).
- "Direction ended" human-judgment question (QUEUE description vs H-C22 failure shape) on PROGRESS first line — unanswered R131-R137; effectively superseded by faeb3cd QUEUE.
- R178 request for next human question (L1678) → answered by 8f67ca5.

==========================================================
##### 7. POSITIVE OR NEUTRAL FINDINGS
==========================================================
- lateroll@29 screen mean 82.00 ≥ 81.50 tolerance; only fixed-K method within tolerance at K=29 and K=49 (L2022, L1984, L1963).
- lateroll@29 final 3-seed mean 81.39; paired positive vs maskedkd (+1.17 [+0.75, +1.58]), rollout (+0.94 [+0.71, +1.18]), tome (+1.61 [+1.37, +1.85]), center (+3.11 [+0.83, +5.39]), grid +6.06, random +6.44; vs Full −0.33 [−2.23, +1.56] at ~30% total cost (L1670, L1844). But below threshold 1.92 / 2.69.
- lateroll@20 s0 82.00 still within tolerance (H-C21 P1 "wrong" = it stayed within tolerance, contrary to prediction) (L1945).
- lateroll@98 82.50 (F1 true); lateroll curve flat 82.0~82.5 from K=29 (L1676).
- H-C18: lateroll differs from MaskedKD (overlap 0.41~0.48; L∖M swap worsens TCKD +0.31~+0.52) — decomposition evidence vs MaskedKD (L2017).
- H-C23 P1 TRUE (rand_dyn > maskedkd@29) and P3 TRUE (+4.17 at K=12) — but rand_dyn ≈ CE level; gain = removing bad masked teacher (L1830, L1811).
- H-C25 R1·R2 TRUE (crossover near K=49) (L1773); H-C27 C2 K=98 reproduced (5/5) (L1727).
- H-C28 E2: KD gain +1.37 reproduced on 5 seeds (L1714).
- teacher_topk@29 (80.00) < student-based selectors — consistent with MaskedKD paper (L2010).
- Fixed-K at K=12 (rollout 78.11, lateroll 78.56, maskedkd 76.72) all below CE 80.83 (L1791).
- At K=20 maskedkd−random 4.67 → token selection matters (L1945).
- H-C15 P1 true (rollout map more diffuse/clumped) but not causal (L2050).
- Summary statements (R159 L1776; R170 L1717; R174 L1698): only fixed K giving teacher to all images (lateroll·maskedkd@98) beats CE at same total cost; no image-selection signal better than random; at K=98 no allocation beats fixed-K MaskedKD.
- Aircraft gate seed 3: Full 67.43 > MaskedKD@98 67.00 > CE 66.43; MaskedKD@29 s1 66.71 (L1647, L1650).

==========================================================

#### APPENDIX: raw round-by-round extraction
#### notes_E — PROGRESS.md lines 1646-2100 (rounds 192 → ~101, reverse-chronological)
(Line numbers = PROGRESS.md line numbers. "L" = line. All numbers copied as written. Times in log are UTC unless noted.)

##### RAW ROUND-BY-ROUND EXTRACTION (part 1: L1646-1800)

- R192 (L1646-1648): Aircraft gate seed 3. aircraft_final_full_k196_s3_1102_132227_69cc = 67.43; aircraft_final_maskedkd_k98_s3_1102_132227_c979 = 67.00 (epochs_done 100). AUDIT last 12:32 NEEDS-MORE (STUCK at top). Next: K=29·12 baseline seed 1; if queue empty submit H-C31 seed 3.
- R191 (L1649-1651): aircraft_final_ce_k0_s3_1102_132227_55cb = 66.43; aircraft_final_maskedkd_k29_s1_1102_132227_6542 = 66.71 (epochs_done 100). Next: Full·MaskedKD@98 seed 3 → gate 3-seed mean & paired CI; K=29·12 baseline seed 1; H-C31 seed 3 if queue empty.
- R186 (L1652-1655): H-C31 seed 2 done: final_random_k49_s2_1102_043001_3091 = 78.83 (epochs_done 100, 16.4594 GFLOPs/img). seed 2: 7 done. Aircraft gate running: aircraft_final_full_k196_s1_1102_123044_ed5d e75, aircraft_final_maskedkd_k98_s1_1102_123044_bd9b e28 (13:10 UTC). QUEUE last section 2026-11-02 14:30. Next: record Aircraft gate (BOOT_STATUS `[stage2]`); if gate fails, record per QUEUE 08:50 item 5 and wait for human.
- R183 (L1656-1659): lateroll audit STUCK. QUEUE last section 2026-11-02 14:10. AUDIT.md 04:55 codex: lateroll@29 NEEDS-MORE again (reason at top STUCK). BOOT_STATUS last line still 04:37 `[stage2] STOPPED: aircraft data preparation failed` (human said they'd restart; not touched). final_lateroll_k49_s2_1102_043001_b758 = 82.33 (epochs_done 100). Running (05:06 UTC): maskedkd@49 s2 e40, rollout@49 s2 e30, tome@49 s2 e34, grid@49 s2 e7; waiting center·random@49 s2; ~20-25 s/epoch. Decision: (1) do not re-request audit — same audit blocked twice in a row by bundle composition (04:23 past digest; 04:55 diff body·PROPOSALS); no path for researcher to insert required evidence; copying diff into request = self-report auditor can't verify. (2) no H-C31 seed 3 yet (2 waiting; per prereg submit in empty-queue round). (3) no new analysis/selector (QUEUE 08:50 forbids). Audit to be re-requested after human action; Aircraft waits for human to re-enable config.
- R181 (L1660-1665): AUDIT.md 04:23 codex: lateroll@29 audit NEEDS-MORE again (past lock digest can't be verified) → STUCK at top. QUEUE last 2026-11-02 08:50. Results: lateroll@49 final s1 81.83, maskedkd@49 s1 82.17, rollout@49 s1 82.50, tome@49 s1 79.67. grid·center·random@49 s1 running (04:29 UTC ~e37, ~15 s/epoch). Submitted seed 2: final_lateroll_k49_s2_1102_043001_b758, final_maskedkd_k49_s2_1102_043001_cd83, final_rollout_k49_s2_1102_043001_2aed, final_tome_k49_s2_1102_043001_61ab, final_grid_k49_s2_1102_043001_e20e, final_center_k49_s2_1102_043001_d845, final_random_k49_s2_1102_043001_3091. **Aircraft download failed (stage2_boot.log curl 28) → to human.** STUCK audit not re-requested until human action.
- R179 (L1666-1673): New human commit 8f67ca5: stage 2 = FGVC-Aircraft, per-image budget exploration ended, to-do items 1-5. BOOT_STATUS no `[stage2]` Aircraft line yet.
  - Item 1 Teachability summary: RESULTS "Teachability 정리" section head: 7-item conclusion + answer to mentor question (H-C22~H-C29 incl. H-C28 verdicts); wording = prereg verdicts.
  - Item 2 audit request: agent/AUDIT_REQUEST.md. compare(final, cub, seed 1·2·3): lateroll@29 − maskedkd +1.17 [+0.75, +1.58], − rollout +0.94 [+0.71, +1.18], − tome +1.61 [+1.37, +1.85], − grid +6.06, − center +3.11 [+0.83, +5.39], − random +6.44, − full −0.33 [−2.23, +1.56] (final_lateroll_k29_s1_1101_104303_ef38, final_lateroll_k29_s2_1101_125958_6470, final_lateroll_k29_s3_1101_140937_ec98). Evidence analysis_cub_rollout_depth_1031_100143_a4b6, decomposition analysis_cub_lateroll_decomp_1101_070348_b793. Only 6 run ids listed to fit bundle 180k. Caveats: below threshold 1.92, Parent check UNPROVEN, novelty weak, harness digest differs from current lock (1f0373dc8ed0) due to human commits faeb3cd·8f67ca5.
  - Item 3 efficiency curve: H-C31 prereg (submit after commit) → final_lateroll_k49_s1_1102_034050_9f5a + final_refs final_maskedkd_k49_s1_1102_034050_d0b8, final_rollout_k49_s1_1102_034050_c1e4, final_tome_k49_s1_1102_034050_9b6d, final_grid_k49_s1_1102_034050_f172, final_center_k49_s1_1102_034050_dbd2, final_random_k49_s1_1102_034050_5828 (full s1 exists).
  - Decision: efficiency-curve final K=49 only, seed by seed. Reason: same-total-cost comparison (AUDIT_PROMPT item 17: lateroll@29 12.99 vs maskedkd@49 16.44) needs CUB final K=49, none exist. K=12: lateroll below CE in screen (78.56) → low info/cost. 7 jobs per seed; respect wait-8 rule; yield GPU to Aircraft → seeds 2·3 in empty-queue rounds.
  - Items 4·5 (Aircraft) wait for gate and audit PASS.
- R178 (L1674-1679): H-C30 final verdict & closed. QUEUE last 2026-11-01 22:40, AUDIT last change 10-31. screen_lateroll_k98_s0_1102_020138_8a4c = 82.17, screen_lateroll_k98_s4_1102_020142_9191 = 82.83, screen_lateroll_k98_s5_1102_020146_a022 = 82.50 (epochs_done 100, 25.04 GFLOPs/img). mean 82.50. Verdict: **F1 true** (82.50 ≥ 81.50), **F3 lateroll side difference uncertain** (vs maskedkd@98 mean −0.06, pairs +1.17·+0.83·−2.17). F2 false in R177 (rollout@98 81.39). Conclusion: at K=98 gains among fixed-K rules vanish; lateroll curve flat 82.0~82.5 from K=29. H-C30 closed. Queue 0 running 0 waiting, GPU empty. Decision: no new job (keep R159 decision; fixed-K curve maskedkd·rollout·lateroll × K=12·29·49·98, rand_dyn × same K is full; adding K/seed after seeing results violates prereg). Asks human for next question via QUEUE.
- R177 (L1680-1685): screen_rollout_k98_s4_1102_020129_44d7 = 81.00, screen_rollout_k98_s5_1102_020133_2625 = 82.00 (epochs_done 100, total 25.04 GFLOPs/img). rollout@98 seed 0·4·5 mean 81.39. **F2 false** (81.39 < threshold 81.50, opposite to prediction; vs K=49 81.28 +0.11). **F3 rollout side maskedkd@98 > rollout@98** (pairs +0.17·−1.00·−2.67, mean −1.17). Running lateroll k98 (02:44 UTC) ~20 s/epoch.
- R176 (L1684-1688): screen_rollout_k98_s0_1102_020122_4467 = 81.17 (epochs_done 100, total 25.04). vs same seed maskedkd@98 81.00 +0.17. (02:38 UTC running list; ~22 s/epoch.)
- R175 (L1689-1692): At round start 0 running/waiting, GPU 0% (~30 min idle). Prereg H-C30 (after commit 2e17f9e): K=98 cell of fixed-K efficiency curve (rollout·lateroll had only K≤49). Submitted screen_rollout_k98_s0_1102_020122_4467, screen_rollout_k98_s4_1102_020129_44d7, screen_rollout_k98_s5_1102_020133_2625, screen_lateroll_k98_s0_1102_020138_8a4c, screen_lateroll_k98_s4_1102_020142_9191, screen_lateroll_k98_s5_1102_020146_a022. Reason: system instruction said put a job this round; new selectors await human (R159); serves QUEUE 2026-11-01 stage 2 (mentor Efficiency curve); K=98 not in config.BASELINE_KEEPS (49·29·12) → no duplicate risk. seeds 0·4·5.
- R174 (L1693-1698): screen_mix_dyn_k98_s4_1102_002410_a8ef = 80.50, screen_mix_dyn_k98_s5_1102_002414_ad9e = 82.00 (epochs_done 100, total 25.16 GFLOPs/img); with seed 0 81.33 mean 81.28. **M3 front: uncertain** (− rand_dyn@98 pairs +0.67·−1.00·+0.33, mean 0.00); **M3 back: true** (− maskedkd@98 pairs +0.33·−1.50·−2.67, mean −1.28). mix ≈ rand_dyn < maskedkd, not predicted "middle". Both budgets: mix ≤ lower of two ends → not "additive". H-C29 closed. 01:23 UTC queue 0. Summary: at same teacher budget no allocation (all/none, mix) or image-selection signal beat fixed-K MaskedKD at K=98; at K=29 random all/none above fixed K but CE level (+0.4).
- R173 (L1699-1703): screen_mix_dyn_k98_s0_1102_002405_3354 = 81.33 (epochs_done 100). pairs − rand_dyn@98 +0.67, − maskedkd@98 +0.33. ~13 s/epoch.
- R172 (L1704-1708): screen_mix_dyn_k29_s0_1102_002353_9d45 = 79.17, screen_mix_dyn_k29_s4_1102_002357_d2a8 = 78.00, screen_mix_dyn_k29_s5_1102_002401_a7c4 = 78.67 (epochs_done 100), mean 78.61. **M1 false, opposite to prediction** (− maskedkd@29 pairs 0.00·−1.67·−1.50, mean −1.06). **M2 mix < rand_dyn** (pairs −1.67·−2.33·−3.17, 3/3, as predicted). At K=29 mix below both ends. ~19-25 s/epoch.
- R171 (L1709-1712): At round start 0 running, GPU 0% (31 min idle). Prereg H-C29 (after commit 4ec930f): `selectors/mix_dyn.py` — half of same budget = full teacher on random images (rand_dyn style), rest split equally among remaining images as MaskedKD top-K. ratio 0.5 fixed. trysel K=29 total 12.988 GFLOPs/img (= maskedkd@29). Submitted screen_mix_dyn_k29_s0_1102_002353_9d45, _s4_..._d2a8, _s5_..._a7c4, screen_mix_dyn_k98_s0_1102_002405_3354, _s4_..._a8ef, _s5_..._ad9e. Reason: system instruction to put a job; QUEUE 2026-11-01 22:40 explicitly listed "some full, rest small K" mix candidate. diagnostic (not claim, no audit). No ratio/K/seed additions after results.
- R170 (L1713-1717): screen_full_k196_s6_1101_230309_8730 = 82.00, screen_full_k196_s7_1101_230313_4eff = 82.33 (epochs_done 100). Full − CE +0.67 (s6), +2.17 (s7) → **E2 "KD gain reproduced"**. 5-seed mean CE 80.80, Full 82.17 (KD gain +1.37). vs CE 5-seed: rand_dyn@29 +0.43, maskedkd@29 −0.57, rand_dyn@98 +0.60, maskedkd@98 +1.67. RESULTS "rand_dyn is CE level" wording softened to 5-seed basis. Queue 0, GPU empty. Summary: KD gain +1.37 on 5 seeds; all/none (rand_dyn) CE+0.4~0.6 regardless of K; fixed-K maskedkd below CE at K=29, Full level at K=98; no image-selection signal better than random.
- R169 (L1718-1722): screen_ce_k0_s6_1101_230256_cb6e = 81.33, screen_ce_k0_s7_1101_230304_50d4 = 80.17 (epochs_done 100). rand_dyn@29 − CE = +0.33 (s6), +1.33 (s7) → **E1 "rand_dyn ≈ CE" not reproduced on seed 6·7** (s7 outside threshold 0.83, direction rand_dyn > CE). seed 7 CE within seed 0·4·5 range → not an "easy seed". ~16 s/epoch.
- R168 (L1723-1730): screen_maskedkd_k29_s7_1101_215118_b650 = 81.67 (epochs_done 100). seed 7 K=29 pair rand_dyn − maskedkd = −0.17 → **H-C27 C1 "reproduction uncertain"** (seed 6 +1.17, seed 7 −0.17). 5-seed pairs 4/5 positive, mean +1.00. Prereg H-C28 (after commit dac9311): CE·Full seed 6·7 reference: screen_ce_k0_s6_1101_230256_cb6e, screen_ce_k0_s7_1101_230304_50d4, screen_full_k196_s6_1101_230309_8730, screen_full_k196_s7_1101_230313_4eff. Reason: fills H-C27 limitation ("CE level" based only on seed 0·4·5); seed 7 maskedkd@29 high → need seed difficulty reference. seed 6·7 don't overlap harness baseline seeds (screen 0, NOISE 4·5, FINAL 1·2·3). Same round later: screen_rand_dyn_k98_s7_1101_215122_b95c = 81.83, screen_maskedkd_k98_s7_1101_215126_017f = 82.50. seed 7 K=98 pair −0.67, seed 6 −0.83 → **H-C27 C2 "K=98 reproduced"**. 5-seed pairs 5/5 negative, mean −1.07. RESULTS notes K≤29 efficiency-curve statement weakened. CE ~10 s/epoch.
- R167 (L1731-1735): screen_rand_dyn_k29_s7_1101_215113_d43f = 81.50. ~17 s/epoch.
- R166 (L1736-1740): screen_rand_dyn_k98_s6_1101_215105_a208 = 81.33, screen_maskedkd_k98_s6_1101_215109_4112 = 82.17. seed 6 K=98 pair −0.83; seed 6 both K predicted sign (K=29 +1.17, K=98 −0.83).
- R165 (L1741-1745): screen_maskedkd_k29_s6_1101_215100_14b0 = 80.50. seed 6 K=29 pair rand_dyn − maskedkd = +1.17. 2 waiting.
- R164 (L1746-1750): screen_rand_dyn_k29_s6_1101_215056_3fe9 = 81.67. 3 waiting.
- R163 (L1751-1755): GPU ~30 min idle (0 running/waiting). lateroll@29 final s1·2·3 and final_refs all done. Prereg H-C27 (after commit 3bf625b): reproduce efficiency-curve crossover (K=29 rand_dyn > maskedkd, K=98 rand_dyn < maskedkd) on unused seeds 6·7; builtin baselines only. Rule: both seeds predicted sign → reproduced, else "reproduction uncertain". Submitted 8: screen_rand_dyn_k29_s6_1101_215056_3fe9, screen_maskedkd_k29_s6_1101_215100_14b0, screen_rand_dyn_k98_s6_1101_215105_a208, screen_maskedkd_k98_s6_1101_215109_4112, screen_rand_dyn_k29_s7_1101_215113_d43f, screen_maskedkd_k29_s7_1101_215118_b650, screen_rand_dyn_k98_s7_1101_215122_b95c, screen_maskedkd_k98_s7_1101_215126_017f. 7 waiting (limit 8). Reason: don't idle GPU; mentor's inverted-U already tested in H-C22 H4 (no); mix allocation weak (H-C24 note). CE·Full s6·7 not submitted due to wait limit.
- R162 (L1756-1760): screen_mk_halfkd_k98_s0_1101_203954_2f5c = 81.33, screen_mk_halfkd_k98_s4_1101_203959_bb22 = 81.50, screen_mk_halfkd_k98_s5_1101_204003_05ab = 82.67 (epochs_done 100, total 25.04 GFLOPs/img). **H-C26 verdict:** mean 81.83, inside midpoint 81.92 ± 0.33 → uncertain (part covering, part dilution). vs rand_dyn@98 pairs +0.67·0.00·+1.00; vs maskedkd@98 +0.33·−0.50·−2.00. D1 not confirmed. RESULTS: don't read R2 ("a little to all images > whole to a few") as pure covering effect. Human-judgment request: all/none better than MaskedKD at K≤29 but CE level; no selection signal beats random; part of fixed-K advantage at K=98 from KD-weight difference (H-C26, uncertain).
- R161 (L1761-1765): smoke_mk_halfkd_k98_s0_1101_203947_428e: returncode 0, epochs_done 1, teacher 17.41 + student 7.63 = total 25.04 GFLOPs/img (same as maskedkd@98). harness/train.py lines 132·164: kd_weight enters as `ALPHA*w*KD` without renormalization → ablation as intended (0.5·CE + 0.25·KD). 20:46 UTC epoch 23/100 ~18 s/epoch. log.txt has no per-epoch val_acc → no interim verdict.
- R160 (L1766-1770): GPU ~30 min idle. Fix of R159 interpretation: "not due to normalization" only looked at per-image normalization; batch-loss KD total weight differs: rand_dyn@98 0.25 (CE 0.75), maskedkd@98·Full 0.5 (CE 0.5) (ALPHA 0.5) → R2 confounds covering and KD weight. Prereg H-C26 (after commit 1a2c682): `selectors/mk_halfkd.py` = MaskedKD top-K + all-image kd_weight 0.5 (0.5·CE + 0.25·KD, teacher cost = maskedkd@98). diagnostic ablation, not claim. Rule: midpoint 81.92 ± 0.33 and pairs 2/3 → D1 covering / D2 dilution / uncertain. Submitted smoke_mk_halfkd_k98_s0_1101_203947_428e (priority 5), screen_mk_halfkd_k98_s0_1101_203954_2f5c, _s4_..._bb22, _s5_..._05ab.
- R159 (L1771-1777): screen_rand_dyn_k49_s0_1101_190515_ccab = 80.00, screen_rand_dyn_k49_s4_1101_190522_983e = 81.33, screen_rand_dyn_k49_s5_1101_190526_0e9d = 81.33 (total 16.42), screen_rand_dyn_k98_s0_1101_190530_0832 = 80.67, screen_rand_dyn_k98_s4_1101_190535_b5c8 = 81.50, screen_rand_dyn_k98_s5_1101_190539_cd98 = 81.67 (total 25.21). **H-C25:** R1 true — K=49 rand_dyn − maskedkd mean +0.11 (pairs −0.50·+0.83·0.00) < K=29 +1.33. R2 true — rand_dyn@98 81.28 < maskedkd@98 82.56 (pairs −0.33·−0.50·−3.00, 3/3). rand_dyn flat 80.89~81.28 over K=12~98 (CE level). Curves cross near K=49; concentration gains only in K≤29 where MaskedKD < CE. Check: harness/train.py line 176 loss = per-image (1−α)CE+αKD / CE batch mean → claims K=98 rand_dyn reaching only 1/3 of Full gain not due to normalization (later corrected in R160). Decision: no new job (GPU empty). QUEUE 22:40 stage 1 (P1·K=12·signal comparison) and stage 2 efficiency curve done; H-C24 signals didn't beat random; mix allocation weak basis. Follows QUEUE '종료 시' (wait for human after Teachability summary). Human-judgment request: only fixed K giving teacher to all images (lateroll·maskedkd@98) beats CE at same total cost.
- R158 (L1778-1784): screen_align_dyn_k12_s5_1101_174743_56e0 = 80.50 (total 9.6306), screen_kdhist_dyn_k12_s5_1101_174748_53c6 = 79.83 (total 9.5632). **H-C24:** Q1 align_dyn > rand_dyn false (80.50 vs 80.89, −0.39, pairs 1/3). Q2 kdhist_dyn > rand_dyn false (80.22, −0.67, pairs 1/3). Q3 kdhist − align −0.28 → uncertain. Written: "in all/none frame the gain is concentration itself; neither interp nor learning-state signal improves selection over random at K=12." No K=29 check. "false" is rule verdict, not claim signals worse than random. Prereg H-C25 (after commit 4e3e789): rand_dyn@49·98 seeds 0·4·5; R1: K=49 rand_dyn − maskedkd < K=29 +1.33; R2: rand_dyn@98 < maskedkd@98 (82.56). Submitted screen_rand_dyn_k49_s0_1101_190515_ccab, _k49_s4_..._983e, _k49_s5_..._0e9d, _k98_s0_..._0832, _k98_s4_..._b5c8, _k98_s5_..._cd98. Reason: GPU empty; QUEUE stage 2 mentor Efficiency curve (accuracy vs mean teacher GFLOPs); all/none had only K=12·29.
- R157 (L1785-1789): CUB screen K=12: screen_align_dyn_k12_s0_1101_174726_2df8 = 80.17 (total 9.6306), screen_align_dyn_k12_s4_1101_174735_5d50 = 80.83, screen_kdhist_dyn_k12_s0_1101_174730_0fb5 = 80.00 (total 9.5632), screen_kdhist_dyn_k12_s4_1101_174739_13a9 = 80.83. pairs vs rand_dyn@12: align +0.67·−0.50, kdhist +0.50·−0.50. GPU 2 slots briefly idle.
- R156 (L1790-1795): CUB screen: screen_rollout_k12_s5_1101_171046_f2c5 = 78.33 (total 10.0776), screen_lateroll_k12_s4_1101_171051_5464 = 78.50 (total 10.0753), screen_lateroll_k12_s5_1101_171055_ddbf = 78.83. seed 0·4·5 means: rollout@12 78.11, lateroll@12 78.56, maskedkd@12 76.72 — all below CE 80.83. rand_dyn@12 (total 9.56) − lateroll@12 pairs +1.17·+2.83·+3.00. Smoke smoke_kdhist_dyn_k12_s0_1101_174717_2197 done (1 epoch, mean_kept 10.72 = 7·196/128, = prereg m=7; total 9.5632 = rand_dyn). val_acc 0.0 (smoke 30 steps, meaningless; align smoke 0.2). screen_kdhist_dyn_k12_s0 epoch 10 val 50.67.
- R155 (L1796-1800+): screen_rollout_k12_s4_1101_171039_2114 = 77.67 (total 10.0776, teacher 2.446, epochs_done 100). same seed 4: maskedkd@12 77.17 (rollout − maskedkd +0.50), rand_dyn@12 81.33 (rand_dyn − rollout +3.67), CE 82.50. Smoke smoke_align_dyn_k12_s0_1101_174711_95af done (1 epoch, mean_kept 9.1875 = 6·196/128 = prereg m=6). teacher cache 35.13 GFLOPs/img one-time → smoke shows 35.24/step, screen 100 epoch ~0.35 per prereg. 7 waiting (kdhist smoke + H-C24 screen 6).

##### RAW ROUND-BY-ROUND EXTRACTION (part 2: L1801-1975)

- R155 cont. (L1801): next: check kdhist smoke; record rollout@12 s5·lateroll@12 s4·s5.
- R154 (L1802-1808): CUB screen seed 5: screen_dynkd_k12_s5_1101_163746_4a1a = 81.50 (total 9.5632, epochs_done 100). dynkd@12 mean 80.78 − rand_dyn@12 80.89 = −0.11, pairs +0.33·−0.33·−0.33 → uncertain (P2 K=12 descriptive). Running (17:44 UTC): rollout@12 s4 (e36)·s5 (e27), lateroll@12 s4 (e17)·s5 (e14).
  - Prereg H-C24 (after commit bf15ed2): all/none frame, K=12, seed 0·4·5. Interp signal `align_dyn` (full teacher to images with low rank correlation between student rollout and cached teacher rollout; cache cost subtracted from budget → m=6) vs non-interp `kdhist_dyn` (images with large last KD loss, m=7, same cost as rand_dyn). Both = per-branch primary signals fixed before results in H-C22. Rule: mean + pairs 2/3; mean diff ≤ 0.33 → uncertain. Prediction: both uncertain vs rand_dyn.
  - Submitted: smoke_align_dyn_k12_s0_1101_174711_95af, smoke_kdhist_dyn_k12_s0_1101_174717_2197 (priority 5), screen_align_dyn_k12_s0_1101_174726_2df8, screen_align_dyn_k12_s4_1101_174735_5d50, screen_align_dyn_k12_s5_1101_174743_56e0, screen_kdhist_dyn_k12_s0_1101_174730_0fb5, screen_kdhist_dyn_k12_s4_1101_174739_13a9, screen_kdhist_dyn_k12_s5_1101_174748_53c6. 8 waiting.
  - **INFRA: arbitrary Python execution (CPU unit check) in researcher session blocked by permissions → used harness smoke tier (30 step) instead.** Inverted-U (middle alignment) and mix allocation not submitted (wait-8 limit, weak offline evidence) — written before results.
- R153 (L1809-1815): CUB screen seed 4: screen_dynkd_k12_s4_1101_163733_a713 = 81.00 (total 9.5632 GFLOPs/img, teacher 1.921, mean_kept 10.72, epochs_done 100). seed 4: rand_dyn@12 81.33 (dynkd − rand_dyn = −0.33; s0 +0.33), maskedkd@12 77.17 (+3.83), CE 82.50 (−1.50). Also: screen_rand_dyn_k12_s5_1101_163737_06e0 = 81.83 (total 9.5632), screen_maskedkd_k12_s5_1101_163741_b2e9 = 77.00 (total 10.0734).
  - **H-C23 P3 verdict: TRUE.** K=12 rand_dyn 80.89 − maskedkd 76.72 = +4.17 > K=29 +1.33 (pairs +3.50·+4.17·+4.83). Descriptive: rand_dyn@12 − CE mean +0.06 (pairs +0.83·−1.17·+0.50). rand_dyn at CE level for K=12·29 → gain = "removing bad masked teacher", no visible addition from full teacher on few images over CE.
  - Decision: no signal-comparison prereg this round (need to also define "condition where full-teacher images exceed CE"). Next: QUEUE 22:40 + supplement: interp (e.g., student attention–teacher_map agreement) vs non-interp (entropy, observe KD-loss history) vs random signals, same mean K, seeds 0·4·5; mix candidate considered.
- R152 (L1816-1821): CUB screen: screen_dynkd_k12_s0_1101_163718_78af = 79.83 (total 9.5632, mean_kept 10.72), screen_rand_dyn_k12_s4_1101_163722_152f = 81.33 (total 9.5632), screen_maskedkd_k12_s4_1101_163726_3dc8 = 77.17 (total 10.0734, mean_kept 12). pairs: s0 dynkd − rand_dyn +0.33; s4 rand_dyn − maskedkd +4.17 (s0 +3.50). s4 rand_dyn − CE(82.50) −1.17. Submitted (PROPOSALS H-C23 "baseline supplement", after commit 2210ce3): screen_rollout_k12_s4_1101_171039_2114, screen_rollout_k12_s5_1101_171046_f2c5, screen_lateroll_k12_s4_1101_171051_5464, screen_lateroll_k12_s5_1101_171055_ddbf. Reason: queue empty soon; QUEUE stage 1 requires same-seed maskedkd·rollout·lateroll comparison, K=12 had only seed 0.
- R151 (L1822-1827): CUB screen seed 0: screen_rand_dyn_k12_s0_1101_163714_2f8d = 79.50 (total 9.5632, teacher 1.921, mean_kept 10.72, epochs_done 100). ~5% cheaper than fixed K=12 (total 10.07). seed 0: maskedkd@12 76.00 (+3.50), rollout@12 78.33 (+1.17), lateroll@12 78.33 (+1.17), CE 78.67 (+0.83). K=29 seed 0 rand_dyn − maskedkd +1.67. Running (17:04 UTC): dynkd@12 s0·s4, rand_dyn@12 s4, maskedkd@12 s4; waiting 3: rand_dyn·maskedkd·dynkd @12 s5.
- R150 (L1828-1833): CUB screen (total 12.5819 GFLOPs/img, epochs_done 100): screen_rand_dyn_k29_s4_1101_145534_d590 = 80.33, screen_dynkd_k29_s5_1101_150155_f994 = 81.33, screen_rand_dyn_k29_s5_1101_151255_4296 = 81.83.
  - **H-C23 K=29 verdict:** P1 TRUE — rand_dyn 81.00 > maskedkd@29 79.67, pairs +1.67·+0.67·+1.67. P2 FALSE — dynkd 80.78, dynkd − rand_dyn pairs −0.50·+0.33·−0.50, diff uncertain. Descriptive: rand_dyn − CE mean +0.17 (pairs +2.17·−2.17·+0.50) → gain mainly "removing masked teacher worse than labels". rand_dyn − rollout@29 +0.06, − lateroll@29 −1.00.
  - Submitted P3 per prereg: rand_dyn·dynkd @12 seed 0·4·5 (6) + maskedkd@12 seed 4·5 (2) (job ids in PROPOSALS H-C23 verdict line). No audit request (baseline comparison).
  - Decision: signal comparison (QUEUE 22:40 next step) prereg after P3 since P2 entropy selection indistinguishable from random and rand_dyn ≈ CE.
- R149 (L1834-1837): CUB screen seed 4: screen_dynkd_k29_s4_1101_145529_d102 = 80.67 (total 12.5819, teacher 4.9397, mean_kept 27.56, epochs_done 100). seed 4: maskedkd@29 79.67 (+1.00), rollout@29 81.33 (−0.67), lateroll@29 82.33 (−1.67). dynkd s0·s4 = 80.33·80.67. Running (16:25 UTC): rand_dyn s4 e70, dynkd s5 e45, rand_dyn s5 e28. 0 waiting, **GPU 1 slot idle** (~1 hour accepted as more conservative than conditional job).
- R148 (L1838-1842): CUB screen seed 0: screen_rand_dyn_k29_s0_1101_145525_79b0 = 80.83 (total 12.5819, teacher 4.9397, mean_kept 27.56, epochs_done 100). seed 0: maskedkd@29 79.17 (+1.67), dynkd@29 80.33 (dynkd − rand_dyn = −0.50), rollout@29 80.83 (±0), lateroll@29 81.33 (−0.50). ~3% cheaper than fixed K=29.
- R147 (L1843-1847): CUB final seed 3: final_full_k196_s3_1101_140937_e8fa = 82.50 (total 42.7686 GFLOPs/img, epochs_done 100). Full KD final seed 1·2·3 = 82.83·79.83·82.50, mean 81.72. lateroll@29 (mean 81.39) − full pairs −0.50·+0.50·−1.00 (mean −0.33, total cost ~30%). All final seed 1·2·3 fixed-K@29 baselines and Full now collected. No audit request (baseline record).
- R146 (L1848-1852): CUB screen seed 0: screen_dynkd_k29_s0_1101_145520_48c3 = 80.33 (total 12.5819, teacher 4.9397, mean_kept 27.56, epochs_done 100). seed 0: maskedkd@29 79.17 (+1.17), rollout@29 80.83 (−0.50), lateroll@29 81.33 (−1.00). ~3% cheaper than fixed K=29.
- R145 (L1853-1857): CUB final seed 3: final_random_k29_s3_1101_140937_24cb = 75.17 (total 13.003, epochs_done 100). random@29 final s1·2·3 = 74.67·75.00·75.17, mean 74.94. lateroll@29 − random pairs +7.66·+5.33·+6.33 (3/3 positive).
- R144 (L1858-1862): final_center_k29_s3_1101_140937_62e7 = 79.33 (total 13.003). center@29 final s1·2·3 = 78.33·77.17·79.33, mean 78.28. lateroll − center pairs +4.00·+3.16·+2.17 (3/3).
- R143 (L1863-1867): final_grid_k29_s3_1101_140937_8b9f = 74.67 (total 13.003). grid@29 final s1·2·3 = 75.50·75.83·74.67, mean 75.33. lateroll − grid pairs +6.83·+4.50·+6.83 (3/3). screen_dynkd_k29_s0 epoch 13 mean_kept 27.56.
- R142 (L1868-1872): final_tome_k29_s3_1101_140937_cdbb = 80.00 (total 11.999). tome@29 final s1·2·3 = 80.67·78.67·80.00, mean 79.78. lateroll − tome pairs +1.66·+1.66·+1.50 (3/3).
- R141 (L1873-1877): final_rollout_k29_s3_1101_140937_8573 = 80.67 (total 12.9923). rollout@29 final s1·2·3 = 81.33·79.33·80.67, mean 80.44. lateroll − rollout pairs +1.00·+1.00·+0.83 (3/3); rollout − maskedkd@29 (mean 80.22) +0.00·+0.16·+0.50. 7 waiting.
- R140 (L1878-1883): final_maskedkd_k29_s3_1101_140937_b00f = 80.17 (total 12.9881). maskedkd@29 final s1·2·3 = 81.33·79.17·80.17, mean 80.22. lateroll@29 (82.33·80.33·81.50, mean 81.39) − maskedkd pairs +1.00·+1.16·+1.33 (3/3). Submitted (H-C23, CUB screen, builtin, not claim): screen_rand_dyn_k29_s5_1101_151255_4296 → all 6 H-C23 jobs queued. 8 waiting (cap).
- R139 (L1884-1890): CUB final: final_full_k196_s2_1101_125958_cc04 = 79.83 (total 42.7686, epochs_done 100). seed 2: lateroll@29 80.33, rollout@29 79.33, maskedkd@29 79.17. 3.00 lower than seed 1 Full 82.83 (large seed variance). Submitted screen_dynkd_k29_s5_1101_150155_f994. 8 waiting (cap). rand_dyn s5 deferred (would be 9 > cap 8).
- R138 (L1891-1898): **HUMAN commit faeb3cd: `rand_dyn` baseline added, scheduler zombie fix, QUEUE "confirm all/none concentration by training".** Prereg (commit 48898ca, before submit): PROPOSALS H-C23. P1 rand_dyn 3-seed mean > maskedkd@29 (79.67) and pairs 2/3; P2 dynkd > rand_dyn same rule; P3 (larger diff at K=12) only if P1 true. Budget caveat written before results: batch 128 only 18 images get full teacher → mean 27.6 tokens (~5% cheaper than fixed 29). Submitted (CUB screen, builtin, not claim): screen_dynkd_k29_s0_1101_145520_48c3, screen_rand_dyn_k29_s0_1101_145525_79b0, screen_dynkd_k29_s4_1101_145529_d102, screen_rand_dyn_k29_s4_1101_145534_d590. 8 waiting (cap); seed 5 pair deferred. Records: final_center_k29_s2_1101_125958_d08b = 77.17, final_random_k29_s2_1101_125958_9495 = 75.00, final_lateroll_k29_s3_1101_140937_ec98 = 81.50 (epochs_done 100). lateroll@29 final s1·2·3 = 82.33·80.33·81.50, mean 81.39.
- R137 (L1899-1903): QUEUE last change 292ef47. "Direction ended" human-judgment request on PROGRESS first line unanswered. final_grid_k29_s2_1101_125958_44d7 = 75.83 (total 13.003, epochs_done 100). seed 2: lateroll@29 80.33, rollout@29 79.33, maskedkd@29 79.17, tome@29 78.67. 7 waiting. No stage-1 selector before human judgment (R130 decision).
- R136 (L1904-1906): final_rollout_k29_s2_1101_125958_2ad2 = 79.33 (total 12.9923). Submitted (human instruction "answer to lateroll STUCK", fixed-K baseline, not claim, source sha 69541b): final_lateroll_k29_s3_1101_140937_ec98 + auto baselines final_maskedkd_k29_s3_1101_140937_b00f, final_rollout_k29_s3_1101_140937_8573, final_tome_k29_s3_1101_140937_cdbb, final_grid_k29_s3_1101_140937_8b9f, final_center_k29_s3_1101_140937_62e7, final_random_k29_s3_1101_140937_24cb, final_full_k196_s3_1101_140937_e8fa (harness attached; CUB full s3 missing). 8 waiting (cap). Rule (R131): submit when waiting ≤1.
- R135 (L1907-1911): final_maskedkd_k29_s2_1101_125958_5b02 = 79.17 (total 12.9881), final_tome_k29_s2_1101_125958_ab06 = 78.67 (11.999). seed 2 lateroll@29 80.33. lateroll s3 deferred (waiting 2 → would be 9 > 8).
- R134 (L1912-1916): AUDIT.md last change faab686. final_lateroll_k29_s2_1101_125958_6470 = 80.33 (total 12.99, epochs_done 100). 2.00 lower than seed 1 82.33. s3 deferred (would be 10 > 8).
- R133 (L1917-1921): CUB final seed 1 (all total 13.003): final_center_k29_s1_1101_104303_c1f7 = 78.33, final_grid_k29_s1_1101_104303_0ce5 = 75.50, final_random_k29_s1_1101_104303_9664 = 74.67. seed 1 k29 all 7: lateroll 82.33, maskedkd 81.33, rollout 81.33, tome 80.67, center 78.33, grid 75.50, random 74.67; Full KD 82.83. Single seed → not primary metric. s3 deferred (would be 11).
- R132 (L1922-1926): final_rollout_k29_s1_1101_104303_3861 = 81.33 (total 12.9923). seed 1: lateroll@29 82.33, maskedkd@29 81.33, Full 82.83. 7 waiting.
- R131 (L1927-1931): final_lateroll_k29_s1_1101_104303_ef38 = 82.33 (total 12.99), final_maskedkd_k29_s1_1101_104303_b676 = 81.33 (12.9881), final_tome_k29_s1_1101_104303_ff82 = 80.67 (11.999). CUB Full KD final s1 cub_final_full_k196_s1_1030_153055_d87b = 82.83. Submitted (human instruction "answer to lateroll STUCK", fixed-K baseline, source 69541b): final_lateroll_k29_s2_1101_125958_6470 + auto baselines maskedkd·rollout·tome·grid·center·random k29 s2, final_full_k196_s2_1101_125958_cc04 (harness attached). 8 waiting. s3 when waiting ≤1.
- R130 (L1932-1937): Scheduler running again (zombie STUCK released). H-C22 done (rc 0); final k29 s1 baselines 3 running, 4 waiting.
  - **H-C22 verdict** (numbers in PROPOSALS H-C22): H1 FALSE 0/5, H3 TRUE 5/5, H2 in aon form random also 5/5 → no signal info; lin form all signals worse than fixed K; branch comparison (K=29) uncertain; H4 not inverted-U.
  - Decision: follow prereg rule (H1 false → direction ended). Changing H1 definition (incl. K=0 or not) after results would void prereg. Mismatch between QUEUE description ("if requirements similar") and actual failure shape ("mostly skewed to 0") put on PROGRESS first line as human-judgment item. Don't submit stage 1; wait for human.
  - Consistency: screen 3-seed CE 80.83 > maskedkd@29 79.67, center@29 79.61; "K=29 masked teacher worse than labels on many images" matches H-C22 measurement.
  - Per QUEUE '종료 시', RESULTS.md "Teachability 정리" section (fixed-K curve, teacher_topk < student-based, TrustMask reproduction failure, budget signals, no inverted-U) + failed-direction item written.
  - lateroll@29 final s2·3 deferred (would make 11 waiting > 8).
- R129 (L1938-1943): **Scheduler stall diagnosed → STUCK.** Lock now OK (harness.lock --check OK, 3b594cc1646f). But no job started after last sched.log line. Cause: H-C21 4 jobs finished but after scheduler os.execv restart nobody reaped them → zombies; alive() (scheduler.py line 37, os.kill(pid, 0)) sees zombies as alive → running/ 4 fill MAX_JOBS=4. Details & proposal at top STUCK. H-C21 values (recorded R128) unaffected. Decision: did not kill processes or fix harness (harness locked; process kill outside allowed commands, hard to revert) → hand to human. No new jobs (8 waiting, scheduler stopped). Next: after human restarts scheduler, H-C22 → final k29 s1 baselines; then lateroll@29 final seed 2·3.
- R128 (L1944-1950): **HUMAN commits 97b3249·292ef47 (QUEUE: per-image teacher token budget; harness: per-image budget·observe·ALLOC_REFS 5).** = research question pivot.
  - **H-C21 verdict: P1 wrong (within tolerance), P2 right.** lateroll@20 s0 82.00 (screen_lateroll_k20_s0_1101_100242_f95e), rollout@20 79.83 (screen_rollout_k20_s0_1101_100255_f59b), maskedkd@20 78.00 (screen_maskedkd_k20_s0_1101_100251_336a), random@20 73.33 (screen_random_k20_s0_1101_100259_6430). One seed → not primary metric. K=20 maskedkd−random gap 4.67 large → token selection matters.
  - Decision: per H-C21 rule lateroll@20 seed 4·5 due, but not submitted: QUEUE (top priority) stopped rollout-variant exploration and fixed lateroll as K=29 fixed baseline; stage-0 verdict first.
  - **H-C22 prereg** (PROPOSALS, with prior-work boundary) → commit → submit: analysis_cub_budget_gonogo_1101_104255_4a16 (priority 5). KD signal quality = logit gradient error vs full KD ‖p_T − q_K‖₂; K=0 (CE only) ‖p_T − y‖₂ same scale. H1 per-image needed-K distribution; H2 interp (align·spread·sal_last·drift) vs non-interp (kd29·ent) signals; H3 oracle continuous allocation vs fixed K vs all/none; H4 mentor's inverted-U (per-image KD gain vs CE student–teacher attribution agreement). Prior expectation "H2 fails" due to H-C7, written in advance.
  - lateroll@29 final seed 1 submitted (QUEUE instruction, not claim): final_lateroll_k29_s1_1101_104303_ef38, auto baselines final_maskedkd_k29_s1_1101_104303_b676, final_rollout_k29_s1_1101_104303_3861, final_tome_k29_s1_1101_104303_ff82, final_grid_k29_s1_1101_104303_0ce5, final_center_k29_s1_1101_104303_c1f7, final_random_k29_s1_1101_104303_9664 (full s1 exists). seeds 2·3 deferred (QUEUE "wait ≤ 8").
  - **INFRA: sched.log line 461 "LOCK harness digest 3b594cc1646f vs locked 1de56a738eb7; not starting jobs".** Right after human harness change; loop's lock --check should handle. Work tree didn't touch harness/tests (git status). If still stopped next round → STUCK.
- R127 (L1951-1955): Waiting round, STUCK maintained. QUEUE.md·AGENT_PROMPT·harness last change 63cc33b; no AUDIT_REQUEST.md; analysis_out newest H-C20. Running (10:08 UTC, H-C21): lateroll_k20 e29, maskedkd_k20 e19, rollout_k20 e11 (val e10 51.50), random_k20 e9. No new candidates (R125·126 judgment).
- R126 (L1956-1960): Queue empty 31 min. **H-C21 prereg (3a7f8ee)** then submitted: does lateroll stay within screen tolerance (81.50) at K=20 (between K=29 and K=12)? (primary metric = min K within tolerance). Source same (lateroll@69541b), only K changed. screen_lateroll_k20_s0_1101_100242_f95e, builtin same K: screen_maskedkd_k20_s0_1101_100251_336a, screen_rollout_k20_s0_1101_100255_f59b, screen_random_k20_s0_1101_100259_6430. Reasons: GPU empty must put job; no evidence-based new selector (H-C17~H-C20 rejected); K=20 answers primary metric and gives K curve for STUCK judgment. Prediction "outside" (interpolation ≈ 79.8). If outside, won't scan 20~29 (anti K-picking). Search effort: lateroll config +1. No promotion/audit.
- R125 (L1961-1965): Queue empty (0 waiting, 0 running). Baselines (builtin, R122 submissions): screen_center_k49_s5_1101_085152_c3b1 = 80.83 (total 16.4594 GFLOPs/img), screen_tome_k49_s4_1101_085156_6f20 = 80.33, screen_tome_k49_s5_1101_085201_e36a = 80.17 (total 14.4982). K=49 screen seed 0·4·5 means: center 80.17·80.33·80.83 → 80.44, tome 79.00·80.33·80.17 → 79.83. Same K: lateroll 82.11, rollout 81.28, maskedkd 80.78. Only lateroll within tolerance. lateroll − center s0 +2.50, s4 +1.34, s5 +1.17 (mean +1.67); lateroll − tome s0 +3.67, s4 +1.34, s5 +1.83 (mean +2.28); all positive. Descriptive, not claim (pre-audit, Parent check STUCK). tome total cost 2.0 GFLOPs/img lower → not same-cost comparison. No new candidates: concept-cover (H-C20), rollout decomposition (H-C18·19), stochastic sampling (H-C17) all rejected; variants without evidence only raise search count (validity requirement 3). Next if no answer: design new evidence analysis linked to KD-signal preservation vs MaskedKD not parented on lateroll.
- R124 (L1966-1970): screen_center_k49_s4_1101_085148_3a5e = 80.33 (total 16.4594). vs lateroll@49 s4 (81.67) −1.34. Running (09:24 UTC): center_k49_s5 e92, tome_k49_s4 e89, tome_k49_s5 e85. **INFRA: in unattended session, background wait command required approval → blocked.** Remaining Codex idea 1 overlaps H-C5·H-C6 → no basis.
- R123 (L1971-1975): **H-C20 analysis_cub_concept_cover_1101_085134_5a45 (prereg b922462): P1 WRONG, P2·P3 RIGHT.** lateroll@29 3 students: TCKD(CC) − TCKD(L) = +3.37·+3.36·+3.35 (CI all > 0). CC (3.69~3.73) worse than random (2.06); overlap with lateroll 4% < chance (15%). Per rule: "CLS-weighted concept covering does not preserve KD signal better than lateroll" → concept-cover family closed (PROPOSALS·RESULTS). P2 (CC < CW) not used (P2 meaningful only if P1 right; both worse than random). No post-hoc cause analysis. Running (08:58 UTC): K=49 center·tome seed 4·5 (R122). Remaining Codex idea 1 (contrastive margin attribution) overlaps H-C5·H-C6, on hold.

##### RAW ROUND-BY-ROUND EXTRACTION (part 3: L1976-2100)

- R122 (L1976-1981): Queue empty 30 min. QUEUE.md·AGENT_PROMPT·harness last change 63cc33b. **H-C20 prereg (b922462)** → analysis_cub_concept_cover_1101_085134_5a45. Refines Codex 11-01 IDEA 2: student block-8 features → rank-6 NMF concepts; CLS-used concepts covered greedily by diminishing gain (CC); does CC give lower TCKD than lateroll on 3 lateroll@29 students? Covering vs CLS-relevance contributions separated by CCu·CW controls. Basis: multi-view hypothesis (QUEUE 20:40), H-C1a·H-C4. Decision: wrote in prereg that P1 likely wrong given H-W23·H-C6·H-C15 but still submitted: (1) concept covering never measured by TCKD on CUB → close/open family with one analysis before building selector; (2) analysis doesn't increase Search effort; (3) GPU empty. rank·block·init fixed. Also submitted builtin baselines: screen_center_k49_s4_1101_085148_3a5e, screen_center_k49_s5_1101_085152_c3b1, screen_tome_k49_s4_1101_085156_6f20, screen_tome_k49_s5_1101_085201_e36a. Reason: lateroll@49 (seed 0·4·5 mean 82.11) had center (80.17)·tome (79.00) only seed 0. grid·random excluded (seed 0 gaps large: 77.33·78.83). No promotion/audit.
- R121 (L1982-1986): analysis_out newest H-C19 analysis_cub_rollout_only_1101_071727_7bcc. Baselines (R119 submissions): screen_center_k29_s4_1101_074021_b6e4 = 79.50, screen_center_k29_s5_1101_074025_d5c6 = 80.33 (total 13.003 GFLOPs/img); screen_tome_k29_s4_1101_074029_5765 = 80.50, screen_tome_k29_s5_1101_074033_0da0 = 81.00 (total 11.999). K=29 screen seed 0·4·5 means: center 79.00·79.50·80.33 → 79.61; tome 79.67·80.50·81.00 → 80.39. Same K: lateroll 82.00, rollout 80.94, maskedkd 79.67, teacher_topk 80.00. Only lateroll within tolerance (81.50). lateroll − center s0 +2.33, s4 +2.83, s5 +2.00 (mean +2.39); lateroll − tome s0 +1.67, s4 +1.83, s5 +1.33 (mean +1.61); all positive. Descriptive, not claim (pre-audit, Parent check STUCK). tome 1.0 GFLOPs/img cheaper. GPU idle (queue empty) but no new analysis: promotion blocked by STUCK; remaining Codex idea 2 (block-8 NMF concept coverage) linked to multi-view (Allen-Zhu & Li, QUEUE 20:40) but undesigned; H-C15 showed scattered covering (neighbor suppression) worsens TCKD → must first distinguish (feature covering vs spatial covering). Next: prereg idea 2 (common student, K=49·29·12, concept coverage top-K vs lateroll TCKD).
- R120 (L1987-1991): 07:46 UTC 4 running (R119 baselines): screen_center_k29_s4 epoch 31 (val e30 73.50), center s5, tome s4, tome s5 epoch 8. Reviewed Codex idea 1 (contrastive-margin token attribution): similar student signals (gradxin, logit lens, predicted-class evidence) in H-C5 (analysis_cub_token_marginal_1031_165359_d18b)·H-C6 failed to explain add-one TCKD recovery beyond |ρ| 0.1; class-evidence score negative. No new job: GPU full; idea 1 overlaps H-C5·H-C6 rejected axis.
- R119 (L1992-1996): Stage 2 record: waterbirds_final_oracle_k12_s1_1031_201502_7b51 val_acc_last = 88.24 (total 45.2138 GFLOPs/img); harness auto baseline (analysis-only oracle), not used for claims. Queue then empty (GPU 0%). Submitted builtin baselines: screen_center_k29_s4_1101_074021_b6e4, screen_center_k29_s5_1101_074025_d5c6, screen_tome_k29_s4_1101_074029_5765, screen_tome_k29_s5_1101_074033_0da0. Reasons: GPU empty (AGENT_PROMPT item 6 "don't idle"); lateroll@29 CLAIM_REFS only rollout·maskedkd had seed 0·4·5; seed 0 closest to lateroll were tome 79.67·center 79.00; grid 74.50·random 74.00 excluded (large gaps). builtin → no Search effort. CUB bootstrap done; since c655a44 stage-2 baselines reuse existing runs → low duplicate-submission risk (memo: boot duplication).
- R118 (L1997-2002): **H-C19 analysis_cub_rollout_only_1101_071727_7bcc (prereg 6603dc5): P1 WRONG, P2 RIGHT.** K=29 TCKD(swapRL_rand) − TCKD(R) CI includes 0 for all 3 students (−0.012·−0.015·−0.022). Per rule: "tokens only rollout picks are not distinguishable from random" → rollout-vs-lateroll token decomposition direction ended (PROPOSALS·RESULTS). Stage 2 record: waterbirds_final_tome_k29_s1_1031_201502_610a val_acc_last = 89.74 (total 11.9985); harness auto baseline. P2 not used (R∖L = "rollout top-K but not block 6~11 rollout top-K" → high front rank near-trivial by definition; reject rule tied to P1 only). No new selector/analysis even though GPU almost empty (prereg quality over cost).
- R117 (L2003-2008): analysis_out newest H-C18 analysis_cub_lateroll_decomp_1101_070348_b793. Stage 2: waterbirds_final_random_k29_s1_1031_201502_830c = 81.57 (total 13.0024); harness auto baseline. Running tome@29 s1, waiting oracle@12 s1 (both harness stage-2). **H-C19 prereg** (submitted right after commit): replacing rollout-only tokens (R∖L) with random outside R∪L — does masked-teacher TCKD improve? analysis_cub_rollout_only_1101_071727_7bcc. Same 6 lateroll students, 3 at K=29 judged. Decision: H-C19 result won't overturn H-C18 P3 verdict (measured after P3 failed → post-hoc); descriptive only.
- R116 (L2009-2018): Baseline: teacher_topk@29 s5 = 80.67 (screen_teacher_topk_k29_s5_1101_055826_eae2, total 13.3554). seed 0·4·5 = 80.50·78.83·80.67, mean 80.00 — outside tolerance (81.50); below lateroll 82.00, rollout 80.94 at same K. Same direction as MaskedKD paper "selecting by teacher attention is bad". Stage 2: waterbirds_final_maskedkd_k29_s1_1031_201502_4be8 = 87.24 (total 12.9875); harness auto.
  - Paired lateroll − rollout: K=49 s0 82.67 − 81.67 = +1.00, s4 81.67 − 81.17 = +0.50, s5 82.00 − 81.00 = +1.00. K=29 s0 81.33 − 80.83 = +0.50, s4 82.33 − 81.33 = +1.00, s5 82.33 − 80.67 = +1.67. All 6 positive but means (+0.83, +1.06) < threshold 2.69. CUB val 600 images → 0.17 %p = 1 image.
  - **STUCK written on PROGRESS first line**: lateroll blocked twice by Parent check (R99·R115) — structural: threshold 2.69 > distance rollout@49 (81.28) → Full KD (82.17) 0.89, so a rollout child must exceed Full KD by 1.8 %p to pass. Changing/interpreting the rule is human's job.
  - Dropped per-image K allocation (lateroll mass covering) analysis: H-C7 (analysis_cub_adaptive_budget_1031_170029_c9ac) already rejected student-signal per-image budget (concentration signal +0.534 [+0.418, +0.653]). **Accidentally overwrote analysis/cub_adaptive_budget.py while drafting; restored to HEAD, no commit diff.**
  - **H-C18 (prereg 717e29e): analysis_cub_lateroll_decomp_1101_070348_b793.** lateroll's own 6 screen students + K=29 s0 epoch 25·50. Overlap with MaskedKD·rollout·center, swap (L∖M, L∖R → random·grid), center distance. Prepares decomposition evidence for audit (AUDIT_PROMPT item 15). No new selector: by deadline (11-04) a non-rollout-child method must beat rollout above threshold in final (AUDIT_PROMPT items 5·13); no candidate.
  - **H-C18 verdict (same round): P1·P2·P4 RIGHT, P3 WRONG.** K=29 3 students: MaskedKD overlap 0.41~0.48; L∖M → random worsens TCKD by +0.31~+0.52 (CI all > 0). rollout overlap 0.74, R − L +0.07~+0.08 (CI > 0). But L∖R → random diff +0.015~+0.033, CI includes 0. lateroll less center-biased than rollout (+0.05~+0.09 patch). Per rule, no mechanism claim vs rollout. Numbers in PROPOSALS H-C18 and RESULTS "분석에서 배운 것". STUCK judgment material: decomposition vs MaskedKD (AUDIT_PROMPT 15) done, but component effect vs rollout (parent) not confirmed by accuracy (below threshold) or token level (P3).
- R115 (L2019-2025): **H-C17 analysis_cub_mask_average_1101_064019_340d (prereg 92ea1b1): P1·P2 WRONG, P3 RIGHT.** final bias_kl(g1) − KL(det): K=49 −0.088 [−0.116, −0.061], K=29 −0.082 [−0.146, −0.022], K=12 +0.139 [0.018, 0.263]. Per reject rule: "mean of stochastic sampling not closer to full teacher than deterministic top-K" → direction ended; no Gumbel selector. τ=0.5 lower than det at all 3 K (K=12 −0.330 [−0.428, −0.233]) but not pursued (prereg: τ = 0.5·2 descriptive, no τ picking). Baseline: lateroll@29 s5 = 82.33 (screen_lateroll_k29_s5_1101_055814_a9a4, 12.99 GFLOPs/img). seed 0·4·5 = 81.33·82.33·82.33, mean 82.00 ≥ 81.50 (screen tolerance 0.67). Same total cost rollout@29 80.94, maskedkd@29 79.67 outside. teacher_topk@29 s4 = 78.83 (screen_teacher_topk_k29_s4_1101_055819_fa5a, 13.36); s5 running. No promotion/audit: like R99 lateroll@49, vs rollout@29 mean +1.06 < threshold 2.69 → Parent check fails; mechanism of difference (roll from block 6) unresolved. 4 waiting all harness Waterbirds stage-2 baselines. Next candidate: whether early-block attention shifts rollout top-K to tokens teacher last layer uses less.
- R114 (L2026-2032): **H-C17 analysis_cub_mask_average_1101_061802_efa4 crashed after 7 s (AttributeError: 'NoneType' object has no attribute 'float').** Cause: harness/models.py `student_forward` returns depth-length list with None for unrequested layers; `_roll6` requested only blocks 6..11 but read whole list. No numeric results. One-line fix (`out.attn[i]`, i = 6..11) committed 075db77, resubmitted analysis_cub_mask_average_1101_064019_340d. Prereg 92ea1b1 conditions/predictions/reject rule/seed unchanged. Not treated as new prereg (failed run produced no numbers). Baseline: lateroll@29 s4 = 82.33 (screen_lateroll_k29_s4_1101_055810_8619, total 12.99). seed 0·4 = 81.33·82.33. Next: H-C17 verdict → only if P1·P3 right, prereg lateroll Gumbel selector + 1 screen.
- R113 (L2033-2037): analysis_out newest analysis_cub_rollout_cluster_1101_052312_4f10. 06:29 UTC 4 running: lateroll@29 s4 epoch 84, s5 epoch 45 (val 78.50), teacher_topk@29 s4 epoch 43, s5 epoch 4. 6 waiting (H-C17 analysis_cub_mask_average_1101_061802_efa4 + 5 Waterbirds stage-2 baselines). Scheduler running. waterbirds_final_maskedkd_k98_s3_1031_201502_0f31 done (harness auto stage-2 baseline, val mean 90.91, total 25.04 GFLOPs/img), not for claims.
- R112 (L2038-2043): **H-C16 (prereg 819adba): trustfilt@29 s4 = 81.33 (screen_trustfilt_k29_s4_1101_054136_636e), s5 = 80.83 (screen_trustfilt_k29_s5_1101_054141_7ad5).** seed 4·5 mean 81.08 < 81.50 → P1 WRONG. s4 equals same-seed rollout@29 (81.33) → P2 WRONG. Per reject rule: "seed 0 result (81.83) was noise" → TrustMask family ended. seed 0·4·5 mean 81.33. Already-submitted lateroll@29·teacher_topk@29 seed 4·5 kept as baselines (deleting pending files = manipulation outside harness). Schedule direction (vary K over training) not submitted: harness measures FLOPs only in first few training steps (harness/train.py line 267) → early-K-reduction methods would look cheap, unfair. **H-C17 prereg (92ea1b1)** → analysis_cub_mask_average_1101_061802_efa4: KD gradient linear in teacher prob → bias of epoch-mean target; is lateroll Gumbel top-K (τ=1 main) mean closer to full teacher than deterministic top-K; uniform random mean not (metric validity control). Plan: if P1·P3 right → lateroll Gumbel selector prereg + K=29 screen seed 0; else record and end.
- R111 (L2044-2048): 05:58 UTC trustfilt@29 s4 epoch 60 (val 80.83), s5 running. waterbirds_final_ce_k0_s3_1031_201502_f7a9 done (stage-2 baseline, harness auto). For prereg 819adba P3 comparison submitted: screen_lateroll_k29_s4_1101_055810_8619, screen_lateroll_k29_s5_1101_055814_a9a4 (selectors/lateroll.py sha 69541b27… = seed 0), screen_teacher_topk_k29_s4_1101_055819_fa5a, screen_teacher_topk_k29_s5_1101_055826_eae2. waiting 5 → after submit 8 (AGENT_PROMPT line 51 "don't stack more than 8").
- R110 (L2049-2057): QUEUE.md last change 4a6deb7. **H-C15 (analysis_cub_rollout_cluster_1101_052312_4f10, prereg 6059daf): P1 RIGHT, P2·P3 WRONG.** full rollout map more diffuse (autocorrelation +0.065 [0.061, 0.070]) and top-K clumps into fewer blobs, but per-image clumping difference uncorrelated with TCKD loss (K=29 ρ −0.020 [−0.100, 0.069]). Neighbor suppression worsens TCKD (vs roll0 K=29 +0.386 [0.293, 0.485]). Per rule: "clumping exists but isn't cause of fidelity loss". Neighbor-suppression direction not built. Baseline: teacher_topk@29 s0 = 80.50 (screen_teacher_topk_k29_s0_1031_202120_8e2b, total 13.3554). **H-C14 single run: trustfilt@29 s0 = 81.83 (screen_trustfilt_k29_s0_1101_052028_1577, total 13.3425)** > lateroll@29 s0 81.33, teacher_topk@29 s0 80.50, above threshold 81.50. Not hit by reject rule → per QUEUE 20:40 and prereg continue with new seeds. vs lateroll +0.50 < 2.69 → no promotion. **H-C16 prereg 819adba** → screen_trustfilt_k29_s4_1101_054136_636e, screen_trustfilt_k29_s5_1101_054141_7ad5 (source same). Only 2 submitted (6 waiting; limit 8 per AGENT_PROMPT item 6); P1·P2 can use existing rollout·maskedkd s4·5; P3 (parent comparison) after baselines. trustfilt result not used as "method evidence": H-C14 analysis (common student TCKD) predicted filtering worse than lateroll, seed 0 opposite → if reproduced must first analyze TCKD-accuracy mismatch (validity requirement 3).
- R109 (L2058-2063): **Human commit 63cc33b restarted scheduler → STUCK released.** QUEUE.md unchanged, no AUDIT_REQUEST.md. **H-C14 (analysis_cub_teacher_filter_1031_202037_032d, prereg a7900dc): P1·P2·P3 all WRONG.** final TCKD filtering − lateroll: K=29 +0.404 [0.309, 0.506], K=12 +0.869 [0.720, 1.025] → filtering worse, worse at smaller K. teacher top-K (t_pick) worse than lateroll at all K. Numbers in PROPOSALS H-C14 result line and RESULTS "분석에서 배운 것" (416d298). Code P2 flag was true but judged P2 WRONG: prereg (b) condition "epoch 25 CI upper end < 0"; actual +0.367 [0.277, 0.458]; flag only checked "smaller than final" → follow prereg text conservatively. Per rule (c) submitted trustfilt basic: screen_trustfilt_k29_s0_1101_052028_1577 (K=29, seed 0, ADAPTIVE=False, EARLY_ONLY=False) = "instruction test without analysis evidence"; TrustMask family screen ends with this 1 run. H-C15 submitted only when waiting ≤8 (AGENT_PROMPT line 51): 05:23 UTC trustfilt moved to running, waiting 7 → submitted H-C15 unchanged prereg (6059daf): analysis_cub_rollout_cluster_1101_052312_4f10 (waiting 8).
- R108 (L2064-2067): **Scheduler 9th stop**, no new work. QUEUE.md·AGENT_PROMPT·harness last change c655a44. analysis_out newest analysis_cub_rollout_fixed_1031_193620_442e. pull.log "Already up to date". 04:35 UTC queue/running 0, queue/pending 11 (H-C14, teacher_topk@29 s0, 9 Waterbirds stage-2 baselines). No harness process, GPU 0%·84 MiB, sched.log last line 07:36. STUCK first line updated to R108. H-C15 not submitted (scheduler off, 11 waiting > 8, depends on H-C14).
- R107 (L2068-2070): **Scheduler 8th stop.** 03:34 UTC same state (running 0, pending 11, GPU 0%·84 MiB, sched.log last 07:36). STUCK updated R107.
- R106 (L2071-2074): **Scheduler 7th stop.** 02:33 UTC same. STUCK updated R106. Codex ideas (2) to be reviewed after H-C15 (per R104·105).
- R105 (L2075-2079): **Scheduler 6th stop.** 01:32 UTC same. Codex idea 1 (contrastive token gate attribution: token score by student predicted class vs competing class margin) checked against existing results only (no new run): class-evidence family; H-C5·H-C6 logit-lens class evidence negatively correlated with add-one TCKD recovery (−0.091); H-C2a patch logit lens (patchcam) KL worse than random (K=25 4.83 vs 3.03). Priority after H-C15; **not rejected** (margin-contrast form not directly measured).
- R104 (L2080-2084): **Scheduler 5th stop.** 00:31 UTC same. Loop appended to PROPOSALS "2026-11-01 ideas from Codex (independent)" two ideas (contrastive token gate attribution; CLS-weighted NMF concept covering) — committed as unverified ideas. Second overlaps H-C15 "multiple parts instead of blob" → review with H-C15 result.
- R103 (L2085-2090): **Scheduler 4th stop.** 23:28 UTC running 0, pending 11 (H-C14 analysis_cub_teacher_filter_1031_202037_032d, screen_teacher_topk_k29_s0_1031_202120_8e2b, 9 Waterbirds stage-2 baselines). No harness process, GPU 0%. STUCK updated R103. H-C15 (6059daf prereg) not submitted (scheduler off, 11 > 8). No new design code (would be choosing after results).
- R102 (L2091-2096): **Scheduler 3rd stop**; H-C15 design & prereg only. QUEUE.md last change 4a6deb7. 22:24 UTC running 0, pending 11, no harness process, GPU 0%. STUCK updated R102. **H-C15 prereg (6059daf)**, wrote analysis/cub_rollout_cluster.py: instead of "fixed component" rejected by H-C13, check whether early blocks spatially diffuse rollout map so top-K clumps into blobs (multi-view basis) causing TCKD loss; causal control: neighbor-suppressed top-K (analysis side only). Not submitted (scheduler off, 11 > 8). Didn't run trysel/analysis locally (AGENT_PROMPT item 4); validated harness/validate.py rules by reading code (allowed imports, no forbidden attrs, META 3 keys, run function) → runtime errors only after submission.
- R101 (L2097-2100): **Scheduler 2nd stop → STUCK.** QUEUE.md last change 4a6deb7, no AUDIT_REQUEST.md. H-C14 analysis_cub_teacher_filter_1031_202037_032d still waiting. 21:23 UTC running 0, pending 11 (H-C14, teacher_topk@29 s0, 9 Waterbirds stage-2 baselines). harness.scheduler process absent, GPU 0%. Second block after R100 → STUCK on PROGRESS first line. Did not submit (scheduler off; next step trustfilt switch fix depends on H-C14 rule). Did not run training/analysis directly (AGENT_PROMPT item 4). Next: scheduler restart → H-C14 readout → PROPOSALS H-C14 rule (a)/(b)/(c) fix trustfilt switch → 1 screen (K=29, seed 0) → lateroll mechanism analysis.
(L2101 onward = round 100, outside range; not read beyond a peek at the first ~200 chars to confirm boundary.)

### 부록 C-D (PROGRESS 1501–1645)

#### notes_D — PROGRESS.md lines 1501-1645 (inclusive), all lines read

##### 0. Orientation
- PROGRESS.md is reverse-chronological here (newest at top). L1501 = round 231 (latest, "실행 중(00:10 UTC)" i.e. ~Nov 3 00:10 UTC); L1553-1558 = round 205; L1627 = round 179; then the block jumps to older carried-over notes: round 130 (L1630), round 128 (L1634), round 99 (L1639), round 122 progress (L1640), and older resolved STUCK records (L1642-1644). L1645 = "# PROGRESS" (a file/section header line; nothing else on it).
- Rounds 131-178 are NOT in this range (only references to round 138 answer at L1628).
- Run ids "…_1102_HHMMSS_…" = Nov 2; "…_1101_…" = Nov 1; "…_1031_…" = Oct 31; "…_1030_…" = Oct 30. Times written in text are UTC.
- Line map: each round = "요약 (라운드 N, [claude])" line + "[claude] 결정:" line. R231 L1501-1502, R230 L1503-04, R229 L1505-06, R228 L1507-08, R227 L1509-10, R226 L1511-12, R225 L1513-14, R224 L1515-16, R223 L1517-18, R222 L1519-20, R221 L1521-22, R220 L1523-24, R219 L1525-26, R218 L1527-28, R217 L1529-30, R216 L1531-32, R215 L1533-34, R214 L1535-36, R213 L1537-38, R212 L1539-40, R211 L1541-42, R210 L1543-44, R209 L1545-46, R208 L1547-48, R207 L1549-50, R206 L1551-52, R205 L1553 + decision L1554-1558, R204 L1559 + L1560-1563, R203 L1564 + L1565-1568, R202 L1569 + L1570-1574, R201 L1575-76, R200 L1577-78, R199 L1579-80, R198 L1581-82, R197 L1583-84, R196 L1585-86, R195 L1587-88, R194 L1589-90, R193 L1591-92, R192 L1593-94, R191 L1595-96, R190 L1597-98, R189 L1599-1600, R188 L1601-02, R187 L1603-04, R186 L1605-06, R185 L1607-1613, R184 L1614-1615 (+STUCK record L1616), R183 L1617, R182 L1618-1619, R181 L1620-1622, R180 L1623-1626, R179 L1627, older L1628-1644.
- Standing state in every round 179-231: no audited result ("감사된 결과는 아직 없다"). From R185 on: audit STUCK, last audit 12:32, no new human commit / QUEUE change. Standing blocks repeated in almost every decision line: audit re-submission blocked by QUEUE 14:30; new selector search blocked by QUEUE 08:50; Aircraft lateroll blocked until audit PASS (submit.stage2_rule, QUEUE 08:50 item 4).

---------------------------------------------------------------------
##### 1. HYPOTHESES / METHODS (one entry per id / named method)

###### H-C32 — CUB lateroll@12 final (low end of CUB efficiency curve)
- Lines: L1501-1512 (R226-R231).
- Registered R226 (L1511), commit 0343e81. Trigger: GPU idle 161 min. Content: "CUB 효율 곡선의 낮은 끝인 lateroll@12 final" (QUEUE 08:50 item 3). Existing selector as-is; no code / sel_args / K tuning; "주장 대상도 아니며, 감사 요청도 하지 않는다"; curve-record only, NOT folded into H-C31 verdict (L1512). Rationale: QUEUE 08:50 item 3 gave K=12·49 as examples; K=49 done by H-C31; H-C31 (R179) had decided not to submit K=12 (L1512).
- Predictions (L1511): E1 lateroll@12 mean < CE final 81.00 (확신 높음); E2 lateroll − maskedkd > 0 (중간); E3 |lateroll − rollout| ≤ 0.5 (낮음). Verdict only once after seed 3.
- Submission rule: one seed at a time, in a round with empty queue, to respect "대기 8개 규칙" (L1508, L1510, L1506, L1504). Yield GPU if Aircraft job starts (L1511).
- Runs / values (recorded only, not judged):
  - seed 1 (submitted R226, L1511): final_lateroll_k12_s1_1102_225104_b47e = val 78.83, total 10.0753 GFLOPs/img (teacher 2.446) (L1509). Plus final_refs same seed: maskedkd·rollout·tome·grid·center·random@12 (7 jobs; full s1 already existed) (L1511).
    - final_maskedkd_k12_s1_1102_225104_7267 = 78.83; final_tome_k12_s1_1102_225104_3037 = 80.00 (L1507)
    - final_rollout_k12_s1_1102_225104_31a8 = 78.83, total 10.0776 GFLOPs/img (teacher 2.446) (L1505)
    - final_center_k12_s1_1102_225104_539f = 76.00; final_grid_k12_s1_1102_225104_b379 = 76.17; final_random_k12_s1_1102_225104_c1a9 = 76.83 (total 10.0883 GFLOPs/img, teacher 2.446) (L1503). Seed 1 all 7 done (L1503).
  - seed 2 (submitted R228, L1507): final_lateroll_k12_s2_1102_232847_70cb, final_tome_k12_s2_1102_232847_341f, final_grid_k12_s2_1102_232847_19e5, final_center_k12_s2_1102_232847_3d41; maskedkd·rollout·random@12 s2 and full s2 already existed so final_refs skipped them (L1507).
    - final_lateroll_k12_s2_1102_232847_70cb = 78.67, total 10.0753 GFLOPs/img (teacher 2.446) (L1501).
  - seed 3 (submitted R230, L1503): final_lateroll_k12_s3_1102_235618_322a, final_tome_k12_s3_1102_235618_333a, final_grid_k12_s3_1102_235618_ee11, final_center_k12_s3_1102_235618_722f, final_random_k12_s3_1102_235618_869b. maskedkd·rollout@12 s3 (cub_final_*_1031) and full s3 existed, skipped. Note: the 1030-dated tome·grid·center·random@12 s3 were Waterbirds-era runs, so final_refs issued new CUB ones (same handling as seed 1·2) (L1504).
- Status at R231 (L1501): running (00:10 UTC) seed 2 tome·grid·center@12 and final_lateroll_k12_s3_1102_235618_322a; waiting seed 3 tome·grid·center·random@12 (4). "남은 8개 job이 끝나면 E1~E3을 등록대로 판정". UNJUDGED in range.
- Each decision line states "seed N 값을 보고 예측이나 계획을 바꾸지 않았다".

###### H-A18 — null control for H-A17 image-wise link
- Lines: L1513-1514 (R225). Registered commit 78b8815. Trigger GPU idle 152 min.
- Analysis id: analysis_signal_outcome_null_1102_224035_6eb6 (CUB), finished in 36 s.
- Question: Is H-A17's per-image link from the method difference (lateroll vs maskedkd) or a coupling between any two students? Visible vs rollout too? Used CUB final K=29 students 9 (seed 1·2·3 × lateroll·maskedkd·rollout). Consistency check passed (maskedkd-reference reproduction = H-A17).
- Verdict (registered, once): A1 TRUE (3/3): vs rollout Spearman +0.10 / +0.17 / +0.18, CI outside 0. A2 TRUE (2/3): partial Spearman +0.08 (CI includes 0) / +0.17 / +0.17. N1 FALSE: of 6 same-method different-seed null pairs only 1 has CI lower > 0. N2 TRUE: null partial Spearman mean +0.064, smaller than half of H-A17 mean +0.20.
- Interpretation: link is larger when there is a method difference → keep H-A17 reading. Caveat: all 6 null point estimates positive → possible weak general coupling. No causal claim. Written to RESULTS·PROPOSALS.
- Decision rationale (L1514): conservative check that could weaken H-A17, registered separately rather than adding stats to H-A17; rollout mask computed as same product (A11…A0) as harness baseline.

###### H-A17 — signal-outcome link per image (CUB)
- Lines: L1515-1516 (R224). Registered commit ed672e3. GPU idle 142 min.
- Analysis id: analysis_signal_outcome_link_1102_223139_feb4 (CUB), finished in round.
- Question: H-A12 signal advantage (lateroll mask preserves soft label better) and H-A14 outcome advantage (lateroll student closer to teacher) true only on average; do they link on the same val images? Used seed 1·2·3 lateroll@29 and maskedkd@29 students, each with own mask. Consistency passed.
- Verdict: R1 TRUE (3/3): Spearman(g, o) +0.31 / +0.25 / +0.26, CI outside 0. R2 TRUE (3/3): partial Spearman controlling difficulty (teacher entropy and mean of two KLs) +0.23 / +0.18 / +0.20, CI outside 0. Report-only: correlation with correctness difference ≈ 0. Cross-seed correlations similar (+0.19~+0.27) → read as image property rather than within-run coupling. No causal claim.
- Decision (L1516): CUB val is 600 images (~3 per class) so class-wise analysis is noise only → chose per-image link. maskedkd mask computed exactly like harness baseline (last block head-mean CLS row).

###### H-A16 — lateroll cheap path (is the time cost selection-inherent or harness computation?)
- Lines: L1517-1518 (R223). Registered commit d1bdaaf. GPU idle 129 min.
- First submission analysis_lateroll_cheap_path_1102_221813_eaa7 FAILED with 0 values; cause: analyze.py outer autocast cast cache. Fixed by moving mask comparison after timing and disabling cache (commit 869c2ac, predictions unchanged); analysis_lateroll_cheap_path_1102_222047_f44d finished (73 s).
- Verdict: L1 split by path: clsrow (CLS row vector chain) mean overlap 0.998 < 0.999 → FALSE; lite (blocks 6..10 via fused path then no_grad recompute) 0.998 ≥ 0.95 → TRUE. L2 FALSE: lite still 8% slower than maskedkd@29 (1.080); recompute selector 6.9 ms. L3 TRUE: lite / maskedkd@49 = 0.986 but at repetition-noise level. L4 FALSE: clsrow selector only drops to 0.81×. Harness path 1.143, reproducing H-A15.
- Conclusion: H-A15 caveat stands — even changing computation, cannot say lateroll@29 more efficient than same-time maskedkd@49.
- Decision (L1518): cheap path only measured, not made into a selector (lock file, QUEUE 08:50). Fix was a crash fix before any value; no config/prediction/repeat change. Audit request not edited since it makes no FLOPs-efficiency claim.

###### H-A15 — step wall-time vs GFLOPs (CUB)
- Lines: L1519-1520 (R222). Registered commit f01820e. GPU idle 117 min.
- Analysis id: analysis_step_walltime_1102_220650_5dde (CUB), 154 s. Measured 13 configs with CUDA events on RTX A5000 with this job alone.
- Verdict W1-W4 all TRUE. W1: teacher segment maskedkd@29 = 0.24× full. W2: whole step 0.53×, larger than GFLOPs ratio 0.30; student fwd+grad ~56 ms fixed cost. W3: lateroll@29 14% slower than maskedkd@29 (89.3 vs 78.0 ms) though GFLOPs differ 0.015%; cause: 6 non-fused attention blocks, float32 rollout, its backward. rollout@29 17% slower than lateroll. W4: maskedkd time monotone in K.
- Important report-only caveat: by time lateroll@29 is 4% slower than maskedkd@49 (0.79× by GFLOPs) → cannot claim lateroll@29 more efficient than same-cost maskedkd@49 on CUB.
- Human-judgement request (first here, repeated R223-R231): "효율 주장의 비용 단위를 GFLOPs만으로 할지, 이 시간 비율도 같이 볼지."
- Decision (L1520): stopped extending proxy-KL family (H-A1~H-A14); chose new question on measurement validity of primary metric (FLOPs efficiency). Audit request already states "FLOPs 효율 주장은 하지 않는다" so not edited (resubmission banned).

###### H-A14 — student-teacher closeness (training outcome)
- Lines: L1521-1522 (R221). Registered commit 48b63b4. GPU idle 108 min.
- Analysis id: analysis_student_teacher_closeness_1102_215650_213e (CUB).
- Question: H-A1·H-A12·H-A13 looked only at training signal; is the trained CUB lateroll@29 student closer to full teacher output than same-seed maskedkd@29·rollout@29 students? Consistency: 13 students' accuracy re-measured = val_acc_last.
- Verdict: T1 TRUE: KL(maskedkd) − KL(lateroll) = +0.144 / +0.190 / +0.119, all 3 seeds CI outside 0. T2 TRUE: vs rollout +0.034 / +0.056 / +0.028, CI outside 0. T3 FALSE: difference larger on TCKD than NCKD side. Report-only: full student closer than lateroll. Spearman(KL, accuracy) over 13 students = −0.566. No causal claim.
- Decision (L1522): CUB lateroll@12 final blocked by H-C31 registration (at that time); chose outcome-side question instead of extending proxy KL.

###### H-A13 — lateroll proxy K-curve
- Lines: L1523-1524 (R220). Registered commit d5bb177. GPU idle 97 min.
- Analysis ids: analysis_lateroll_proxy_kcurve_1102_214606_76f4 (Aircraft), analysis_lateroll_proxy_kcurve_1102_214610_76f4 (CUB).
- Question: CUB accuracy lateroll advantage present at K=29, uncertain at K=49; does H-A12 proxy advantage (roll6 mask KL lower) shrink with budget? Same 6 students at K=12·29·49; K=29 values = H-A12.
- Verdict: B1 TRUE: diff vs roll11 (maskedkd ranking) shrank at K=49 in all 6 cells (CI outside 0). B2 FALSE: vs roll0 (rollout) shrank in Aircraft ×3 and CUB seed 1, but CUB seed 2·3 CI includes 0. B3 TRUE: at K=12 advantage vs roll11 CI outside 0 in all 6.
- Caveat: absolute shrink may be because KL itself falls with K. Ratio roll11/roll6 decreases on CUB, increases on Aircraft (report only). Not written as accuracy prediction.
- Decision (L1524): K=12·49 chosen as budgets where CUB efficiency curve and Aircraft baselines exist, not selected from results.

###### H-A12 — lateroll proxy on K=29 students (both datasets)
- Lines: L1525-1526 (R219). Registered commit d38e93f. GPU idle 87 min.
- Analysis ids: analysis_lateroll_proxy_k29students_1102_213546_aa9a (Aircraft), analysis_lateroll_proxy_k29students_1102_213550_aa9a (CUB).
- Purpose: proxy prediction written before Aircraft lateroll@29 judgement (after audit PASS): does H-A1 "roll6 mask preserves soft label better" hold on training-budget K=29 students (maskedkd@29 seed 1·2·3) on both datasets?
- Verdict: Q1 TRUE: KL(roll6) − KL(roll11) CI outside 0 in all 6 (Aircraft −0.79 / −0.86 / −0.51, CUB −0.63 / −0.63 / −0.56). Q2 FALSE: vs rollout CI outside 0 for Aircraft ×3 and CUB seed 1·2, but CUB seed 3 −0.060 [−0.131, +0.007]. Q3 TRUE (descriptive): vs roll11 diff Aircraft 0.72, CUB 0.61. Not an accuracy prediction.
- Decision (L1526): random mask and bootstrap switched to numpy default_rng (instead of H-A1 sin-hash). Chose question directly tied to QUEUE 08:50 item 4 instead of H-A6~H-A11 dataset-contrast series.

###### H-A11 — score-source fidelity on K=29 students
- Lines: L1527-1528 (R218). Registered commit 51c71ed. GPU idle 77 min.
- Analysis ids: analysis_score_source_fidelity_k29students_1102_212537_f655 (Aircraft), analysis_score_source_fidelity_k29students_1102_212542_f655 (CUB).
- Question: does H-A9/H-A10 dataset contrast rely on a single CUB student? CUB lacks maskedkd@98 seed 2·3, so computed on final maskedkd@29 seed 1·2·3 (exist on both) at K=98 and K=29. Consistency passed.
- Verdict: P1 TRUE: Aircraft K=98 student − teacher KL > 0 all 3 seeds (+0.084 / +0.062 / +0.057, CI outside 0). P2 TRUE: CUB −0.021 / −0.015 / −0.019, CI upper all below Aircraft lower. P3 TRUE: no CUB seed with CI above 0.
- Big report-only caveat: at training budget K=29 both datasets student − teacher similarly positive or uncertain → contrast not visible. K=29 was set "보고만" at registration; verdict only on K=98.
- Decision (L1528): did not train CUB maskedkd@98 seed 2·3 (risk of CUB baseline duplication). python py_compile not approved → skipped; submit validation and actual run passed.

###### H-A10 — score-source fidelity seed replication (Aircraft)
- Lines: L1529-1530 (R217). Registered commit 9644ceb. GPU idle 67 min.
- Analysis id: analysis_score_source_fidelity_seeds_1102_211628_e7e9.
- Question: H-A9 Aircraft result (student-score mask KL > teacher self-attention mask KL) only seed 1 student? Ran on Aircraft final maskedkd@98 seed 2·3 students. teacher·random KL same as seed 1 (student-independent, code path check).
- Verdict: R1 TRUE (both seeds): student − teacher KL seed 2 +0.093 [+0.061, +0.127], seed 3 +0.127 [+0.094, +0.165]. R2 TRUE (both): higher than CUB seed 1 kl_student 0.0711 by +0.104 / +0.138 (CI outside 0). Aircraft side of H-A9 now backed by 3 students; CUB side still 1 student.
- Decision (L1530): H-A9 rule ("결과를 보고 student를 더하지 않는다") applies to H-A9 verdict, so H-A9 left as is and checked via separate registration. analysis-to-analysis import blocked by validator → helper copied verbatim.

###### H-A9 — score source fidelity (student score vs teacher attention vs random)
- Lines: L1531-1532 (R216). Registered commit f3a6981. GPU idle 58 min.
- Analysis ids: analysis_score_source_fidelity_1102_210713_e8d3 (Aircraft), analysis_score_source_fidelity_1102_210717_e8d3 (CUB).
- Question: H-A6 Aircraft fidelity loss — from student score or dataset/teacher? At K=98, masks from student score, teacher's own last-block CLS attention, random. Consistency passed (kl_student 0.1812 / 0.0711).
- Verdict: S1 FALSE: student-teacher top-98 Jaccard 0.436 / 0.432, same; diff +0.004 [−0.005, +0.013] uncertain. S2 TRUE: teacher-mask KL 0.082 / 0.087 same; double-difference +0.115 [+0.080, +0.151].
- Reading (descriptive, seed 1 student): overlap ratio same but in Aircraft the tokens the student misses matter more to the teacher. random KL 0.460 / 0.299; mismatch-KL ρ +0.218 / +0.078.
- Decision (L1532): teacher-attention mask needs a full teacher forward → cost mismatch, used only as analysis reference, not method candidate.

###### H-A8 — attention mass outside top-K and fidelity
- Lines: L1533-1534 (R215). Registered commit f7f9eab. GPU idle 49 min.
- Analysis ids: analysis_attn_mass_fidelity_1102_205746_826c (Aircraft), analysis_attn_mass_fidelity_1102_205750_826c (CUB).
- Question: simplest explanation after H-A6·H-A7 — MaskedKD score (student last-block CLS attention) more spread on Aircraft so more mass outside top-K, which tracks per-image KL? Consistency passed (kl@98 0.1812 / 0.0711).
- Verdict: E1 TRUE: mass outside top-98 0.113 / 0.099, diff +0.0137 [+0.0098, +0.0176]. E2 TRUE: per-image Spearman Aircraft +0.257 [+0.185, +0.328], CUB +0.366 [+0.291, +0.433].
- Size caveat: mass difference ~14% relative, KL difference ~2.5× → spread likely explains only part of H-A6 difference.
- Infra note: scheduler kept one finished analysis job as zombie 1-2 min then reaped (normal poll delay, no action) (L1533).
- Decision (L1534): registered that H-A8 selects nothing and no selector made from result.

###### H-A7 — confidence-matched fidelity
- Lines: L1535-1536 (R214). Registered commit c002e69. GPU idle 40 min.
- Analysis ids: analysis_fidelity_conf_matched_1102_204859_bc28 (Aircraft), analysis_fidelity_conf_matched_1102_204903_bc28 (CUB).
- Question: is H-A6 "Aircraft masked teacher fidelity lower than CUB" explained only by Aircraft teacher being less confident? Method: bins of full teacher max-prob. Consistency passed (CUB 0.0706, Aircraft 0.1818).
- Verdict: C1 TRUE: in all 4 bins Aircraft maskedkd@98 KL higher (0.648/0.272, 0.537/0.195, 0.272/0.154, 0.045/0.008). C2 TRUE: CUB-bin-weighted diff +0.111 [+0.080, +0.142]. Teachers' max-prob distributions nearly same (mean 0.891 / 0.894) → H-A6 caveat (teacher confidence) does not hold. Not written as cause of accuracy difference.
- Decision (L1536): Aircraft rollout@98 etc. would be choosing from H-A6 result → H-A6 rule. H-A7 only splits the confounder (teacher confidence) pre-listed at H-A6 registration.

###### H-A6 — Aircraft vs CUB MaskedKD fidelity-K curve
- Lines: L1537-1538 (R213). Registered commit f0da985. GPU idle 31 min.
- Analysis id: analysis_aircraft_maskedkd_fidelity_k_1102_204031_9f0e.
- Question: at same K, does MaskedKD masked teacher keep soft labels worse on Aircraft than CUB (H-C1)?
- Verdict: F1 TRUE (maskedkd@98 KL 0.182 vs CUB 0.071), F2 TRUE (top-1 agreement 88.0 vs 94.8). At K=49·25 Aircraft fidelity also lower; at K=12 no difference. Same student rollout@98: KL 0.061, top-1 agreement 93.1 → dataset difference large in MaskedKD ranking.
- Caveat: Aircraft teacher less confident (77.43 vs 84.67) → not written as cause of MaskedKD@98 − Full (−0.62, uncertain). Written to RESULTS "분석에서 배운 것" and PROPOSALS H-A6.
- Decision (L1538): new question (cross-dataset MaskedKD fidelity-K curve), not the "selector ranking proxy" series stopped at H-A3; selects nothing.

###### H-A5 — Aircraft MaskedKD@49 final (same-total-cost reference for lateroll@29)
- Lines: L1539-1544 (R210-R212). Registered commit bc126e1. GPU idle 31 min (R210).
- Runs: aircraft_final_maskedkd_k49_s1_1102_193509_429e = 68.43, aircraft_final_maskedkd_k49_s2_1102_193516_9d71 = 67.43, aircraft_final_maskedkd_k49_s3_1102_193521_573d = 65.00; mean 66.95; 16.4442 GFLOPs/img (L1539).
- Role: same-total-cost reference point (16.44 GFLOPs/img, same role as CUB H-C31 G2) to compare with lateroll@29 (12.99 GFLOPs/img) (L1543); required by AUDIT_PROMPT item 17 (same-total-cost comparison) (L1544).
- Predictions (descriptive): M1 mean between maskedkd@29 65.29 and @98 67.43; M2 −CE ≥ 0 (low confidence) (L1543).
- Verdict (R212, L1539): M1 (65.29 < mean < 67.43) correct. M2 MaskedKD@49 − CE = +0.52 [−4.27, +5.32] (95% t CI, df=2) — mean ≥ 0 but difference uncertain. Recorded in RESULTS gate section and PROPOSALS H-A5.
- Progress R211 (L1541): s1 e28, s2 e19, s3 e13 (~17 s/epoch), STAGE2_MAX_RUNNING = 3 (L1542, L1544).
- Note (L1543, reference not claim): within-K rank correlation of masked-teacher entropy and accuracy at K=12: Aircraft +0.949 (H-A3), CUB −0.509 (H-C9 ent_self) — opposite directions → "soft label이 퍼질수록 해가 작다" cannot be a dataset-independent signal.
- R212 decision (L1540): no new submission despite idle GPU; H-A5 rule bans adding K/seed/baselines after results; all Aircraft baselines needed for verdict (K=29·49·98, CE, Full seed 1·2·3) exist. CI by hand (python not approved).

###### H-A4 — Aircraft K=29 baselines seed 2·3 (descriptive record, no verdict)
- Lines: L1545-1558 (R205-R209). Registered commit e9a56b8. GPU idle 55 min (R205).
- Runs submitted (L1553): aircraft_final_maskedkd_k29_s2_1102_180321_52e2, aircraft_final_rollout_k29_s2_1102_180325_20b6, aircraft_final_tome_k29_s2_1102_180330_3c69, aircraft_final_maskedkd_k29_s3_1102_180336_347e, aircraft_final_rollout_k29_s3_1102_180341_8606, aircraft_final_tome_k29_s3_1102_180345_552f.
- Values: MaskedKD@29 s2 = 64.43 (12.9878 GFLOPs/img), −2.43 vs same-seed CE 66.86, opposite direction to seed 1 (+0.71) (L1551). ToMe@29 s2 = 66.57 (11.9988 GFLOPs/img), −0.29 vs CE, +2.14 vs MaskedKD@29 s2 (L1549). rollout@29 s2 = 66.57 (12.9921 GFLOPs/img), −0.29 vs CE 66.86, +2.14 vs MaskedKD@29 s2, = ToMe@29 s2 (L1547). Seed 3: MaskedKD@29 64.71, rollout@29 65.86, ToMe@29 66.00 (L1545).
- 3-seed means (L1545): CE 66.43, Full 68.05, MaskedKD@29 65.28, rollout@29 66.43, ToMe@29 66.19. Pre-registered descriptive: MaskedKD@29 − CE = −1.15 [−5.24, +2.94] (uncertain). Record only, no verdict (RESULTS gate section, PROPOSALS H-A4). (Note R210 L1543 cites maskedkd@29 as 65.29.)
- Rationale (L1554-1558): QUEUE 08:50 item 4 Aircraft transfer verdict needs same-seed maskedkd·rollout·tome@29 seed 2·3 regardless of audit; pre-running what final_refs would issue after PASS. final_refs skips existing runs as duplicate (harness/submit.py lines 136~151). R187-R204 had said "baselines directly would overlap final_refs"; on re-reading code, overlap only skips, no conflict; stage2_boot.sh baseline step does not rerun if `$B2` exists (line 54), so CUB baseline-duplication risk (stage2_boot --baselines) doesn't apply. Builtin baselines only → stage2_rule accepts as "baseline". K=12 seed 2·3 not needed. H-A3 proxy series stopped per registration.

###### H-A3 — Aircraft proxy "cwrong" (wrong-side confidence)
- Lines: L1559-1563 (R204). Registered commit bfbaf89. GPU idle 47 min.
- Analysis id: analysis_aircraft_proxy_cwrong_1102_175553_169e. Applies CUB H-C9 "틀린 쪽 확신"(cwrong) statistic to same 8 points. Code = H-A2 script with only the statistic changed to match H-C9 (diff-checked).
- Verdict: R1 TRUE (K=12 ρ −0.316), R2 TRUE (K=29 −0.400), R3 FALSE (mean −0.358 > −0.5, p 0.200). K=12 negative ρ relies on one tome point; what consistently ranks K=12 is entropy (+0.949). Shape: at K where KD is worse than CE, weaker KD signal hurts less; 1 seed → uncertain. This Aircraft proxy series STOPS. Next: only register new questions (not adding stats after results) if GPU idle again.
- Decision (L1560-1563): R1 true would still not create a new selector (QUEUE 08:50).

###### H-A2 — Aircraft proxy validation (does proxy predict Aircraft accuracy ranking?)
- Lines: L1559, L1564-1568 (registered R203, judged R204). Registered commit 62a3ebc. GPU idle 38 min.
- Analysis id: analysis_aircraft_proxy_validation_1102_174801_94bc. Same code path as CUB H-C4; Aircraft final seed 1 maskedkd·rollout·random·tome × K=12·29 = 8 points.
- Motivation: seed-1 Aircraft accuracy random@12 64.14 > maskedkd@12·rollout@12 62.43 doubts the proxy-accuracy link. Accuracy values seen before registration, disclosed in PROPOSALS (L1568).
- Verdict (L1559): Q1~Q3 all as predicted. Within-K Spearman(TCKD, accuracy) at K=12 +0.949 (ranks reversed), at K=29 −0.800 (correct). Mean +0.074, permutation p 0.567. All 4 K=12 runs below CE 66.00. So H-A1 proxy prediction used as accuracy evidence only at K=29.

###### H-A1 — Aircraft lateroll proxy (replication of CUB H-C2c)
- Lines: L1564, L1569-1574 (registered R202, judged R203). Registered commit 9cb3fef. GPU idle 31 min.
- Analysis id: analysis_aircraft_lateroll_proxy_1102_173859_778c (started 17:39 UTC, ended 17:40 UTC).
- Question: does CUB H-C2c (roll6/lateroll preserves masked teacher TCKD better than maskedkd ranking·rollout·random) replicate on Aircraft with paired bootstrap CI? Aircraft val 700 images, gate students 3 (ce·full·maskedkd@98 seed 1), K=29·12.
- Verdict P1~P3 all TRUE: roll6 TCKD lower than roll11 (maskedkd ranking)·roll0 (rollout)·random in all 18 cells (CI upper < 0).
- Decision (L1570-1574): not changing lateroll code/hparams, selects nothing; proxy prediction written before Aircraft accuracy verdict → not violating QUEUE 08:50 "Aircraft val로 하이퍼파라미터를 고르지 않는다".

###### H-C31 — CUB lateroll@49 final (efficiency curve, same-cost comparison)
- Lines: L1575-1627 (R179-R201), also L1512, L1522, L1543.
- Registered R179 (L1627): lateroll@49 final seed 1 + 6 same-seed baselines. Rule "큐가 빈 라운드에" seeds; "결과를 보고 K·seed를 더하지 않는다"; K=12 lateroll final not to be submitted (L1576).
- Seed 1: final_lateroll_k49_s1_1102_034050_9f5a = 81.83 (digest = current lock) (L1623). Baselines s1: maskedkd 82.17, rollout 82.50, tome 79.67 (L1620), grid@49 77.83, center@49 80.00, random@49 77.33 (L1618).
- Seed 2 (submitted R181, L1620): final_lateroll_k49_s2_1102_043001_b758 + 6 baselines (full s2 duplicate, skipped). Values: lateroll 82.33 (L1617), maskedkd 80.33, rollout 80.83, tome 78.83, grid 77.83 (L1614), center 78.67 (final_center_k49_s2_1102_043001_d845) (L1612), random 78.83 (final_random_k49_s2_1102_043001_3091) (L1605).
- Seed 3 (submitted R194, L1589): final_lateroll_k49_s3_1102_153530_c96e + final_refs 6 (maskedkd·rollout·tome·grid·center·random; full s3 existed). lateroll@49 82.33, maskedkd@49 82.50 (final_maskedkd_k49_s3_1102_153530_68ef) (L1583). rollout@49 83.00 (final_rollout_k49_s3_1102_153530_4395, 16.4487 GFLOPs/img), tome@49 80.50 (final_tome_k49_s3_1102_153530_f477, 14.4982) (L1579). grid@49 78.50 (final_grid_k49_s3_1102_153530_d0e5, 16.4594), center@49 80.33 (final_center_k49_s3_1102_153530_7a3d, 16.4594) (L1577). random@49 78.83 (final_random_k49_s3_1102_153530_ccb4, 16.4594 GFLOPs/img), 3-seed mean 78.33; same-seed lateroll@49 paired diff mean +3.83 [+2.40, +5.27] (descriptive, outside verdict) (L1575).
- Verdict (R197, L1583, registered G1-G3, once): G1 lateroll@49 − maskedkd@49 = +0.50 [−2.73, +3.73] (uncertain). G2 lateroll@29 − maskedkd@49 = −0.28 [−1.85, +1.29] → prediction WRONG: lateroll@29 FLOPs gain does not beat same-cost maskedkd@49, no FLOPs claim. G3 lateroll@49 − lateroll@29 = +0.78 [−2.33, +3.89] → prediction (|diff| ≤ 0.5) WRONG.
- Decision (L1584): judged without waiting for rollout etc. seed 3 since G1-G3 only use lateroll·maskedkd runs. CI by hand (t(0.975, 2) = 4.303; python inline not approved). lateroll@29 audit request (AUDIT_REQUEST.md) claims same-K (K=29) only, so no conflict with G2, but if resubmittable, G2 (indistinguishable at same total cost) must be added.
- Closed R201 (L1575): all H-C31 runs done; marked ended in RESULTS·PROPOSALS. CUB efficiency curve cells ended with K=29·49 (L1576).
- Seed 3 delay R182-R193: waiting due to queue not empty (L1619: 대기 5개; L1615: 대기 4개) and then yielding GPU to Aircraft: STAGE2_PRIORITY = −10 ("다른 대기 job이 없을 때만 시작"), FINAL_PRIORITY = 3 in harness/config.py, so CUB final would jump ahead of Aircraft (QUEUE 08:50 item 3) (L1604, L1606, L1602, L1600, L1598, L1596, L1594, L1592, L1613).
- R180 (L1624): seed 2 not submitted since queue would reach 9 > 8 rule. R181 (L1622): R180 alternative ("lateroll@49 final을 대신 감사에 낸다") not done since s1 lateroll@49 is −0.33 vs maskedkd@49 and −0.67 vs rollout@49.

###### lateroll@29 CUB final — the (only) audit claim; lateroll method history
- Lines: L1627, L1623-1625, L1618, L1616, L1614, L1607-1613, L1630-1631, L1634-1636, L1639, L1641, L1520, L1584.
- R179 (L1627): lateroll@29 CUB final 81.39, CLAIM_REFS 6 all CI outside 0, but vs maskedkd·rollout·tome below threshold 1.92; submitted via agent/AUDIT_REQUEST.md. Plan: PASS → after Aircraft gate, lateroll@29 final s1·2·3 with `--dataset aircraft`; NEEDS-MORE → fulfil.
- R180 (L1623): audit 03:42 NEEDS-MORE (cited runs' harness_digest 3b594cc1646f·8ac8a710a4ae differ from current lock 1f0373dc8ed0; no other baselines' metrics). Resubmitted with claim narrowed to lateroll − maskedkd@29 (+1.17 [+0.75, +1.58], 6 run), per-run digest·git commit in integrity section. `git diff --stat`: lock files at 53616be·63ddfd6·34ec731 = human commit 97b3249, cc12489 = human commit faeb3cd; between 97b3249 → HEAD only humans changed lock files and train.py·models.py·data.py·selector_api.py unchanged. Narrowed to fit bundle size 180k (L1624).
- R182 (L1618): after human action (QUEUE 14:10, bb22ead: "past locks" section in audit bundle) STUCK released and AUDIT_REQUEST.md resubmitted once (claim maskedkd@29 +1.17 [+0.75, +1.58], 6 run, exact costs 12.9900 vs 12.9881 GFLOPs/img, integrity via past locks section).
- L1616 (STUCK record, released R184): audit 04:55 codex NEEDS-MORE again (first audit after bb22ead; second consecutive after 04:23 due to bundle composition). Required: (a) actual lock-file diffs of human commits faeb3cd·8f67ca5·bb22ead (bundle had only `git diff --stat`), (b) PROPOSALS and selector creation history (analysis → implementation order). selectors/lateroll.py first entered at 95bab8f (10-31 10:04 UTC, round 65) in same commit as H-C2b verdict (analysis_cub_rollout_depth_1031_100143_a4b6).
- R184 (L1614): human action QUEUE 14:30, ec9225f (bundle gets lock-file diff bodies, PROPOSALS entries, selector git history) released STUCK; AUDIT_REQUEST.md resubmitted (claim and 6 cited runs same as 04:55; only integrity/order sections re-pointed). If blocked again by bundle, will not resubmit (QUEUE 14:30).
- R185 (L1607): 12:32 audit NEEDS-MORE: (a) evidence analyses analysis_cub_rollout_depth_1031_100143_a4b6 and analysis_cub_lateroll_decomp_1101_070348_b793 outputs truncated in bundle, (b) H-C2b PROPOSALS entry absent. Auditor confirmed numeric comparison (6 runs) and past locks MATCH. → STUCK thereafter (R185-R231).
- Earlier history: R99 (L1639): on primary metric (screen, seed 0·4·5), only lateroll@49 within tolerance at K<98 (mean 82.11, RESULTS_TABLE claim-grade); same-cost rollout@49 81.28, maskedkd@49 80.78 outside; not promoted due to Parent check failure (vs rollout +0.83 < 2.69), weak novelty, unresolved mechanism (H-C13 rejected). L1641: lateroll@29 screen seed 0·4·5 mean 82.00 within tolerance (81.50) but Parent check failed (vs rollout@29 +1.06 < 2.69), not promoted. L1636: Parent check threshold 2.69 %p structurally unreachable for rollout children (K=49 rollout 81.28 + 2.69 = 83.97 > Full KD 82.17); lateroll blocked twice (R99 K=49, R115 K=29); paired lateroll − rollout all 6 positive (K=49 +1.00·+0.50·+1.00, K=29 +0.50·+1.00·+1.67, seeds 0·4·5). Released R128 (L1635) by human QUEUE 2026-11-01 "lateroll STUCK에 대한 답": lateroll not raised as claim, final submitted as fixed-K baseline; Parent check rule for claims unchanged. R128 (L1634): final seed 1 final_lateroll_k29_s1_1101_104303_ef38 + 6 baselines. R130 (L1630-1631): running; seed 2·3 to follow when queue ≤1 (fixed-K baseline, not a claim).
- Efficiency caveats from H-A15/H-A16 (L1519, L1517) apply.

###### Aircraft gate (stage 2 harness gate; CE / Full KD / MaskedKD@98 final)
- Lines: L1585-1614.
- Teacher fine-tune done val 77.43 (BOOT_STATUS 12:30) (L1614); gate jobs 3 (ce·full·maskedkd@98 seed 1) waiting.
- Seed 1: CE 66.00 (aircraft_final_ce_k0_s1_1102_123044_6d5f) (L1612); Full KD 68.29 (aircraft_final_full_k196_s1_1102_123044_ed5d, teacher 35.13 / total 42.77 GFLOPs/img) → Full − CE = +2.29 passes KD condition (+1.0) (L1603); MaskedKD@98 67.14 (aircraft_final_maskedkd_k98_s1_1102_123044_bd9b, 25.0369 GFLOPs/img) (L1601). Harness verdict (13:22 UTC): KD condition PASS (+2.29), MaskedKD@98 ≥ Full − 0.5 FAIL (−1.15) but kept as finding and stage 2 continues; Aircraft baselines 15 entered (L1601).
- Seed 2: CE 66.86 (aircraft_final_ce_k0_s2_1102_132227_80b7, 7.64 GFLOPs/img) (L1599); Full KD 68.43 (aircraft_final_full_k196_s2_1102_132227_123b), MaskedKD@98 68.14 (aircraft_final_maskedkd_k98_s2_1102_132227_2f10, 25.0369) (L1597). seed 1·2 means (record): CE 66.43, Full 68.36, MaskedKD@98 67.64 → Full − CE = +1.93, MaskedKD@98 − Full = −0.72.
- Seed 3: CE 66.43 (aircraft_final_ce_k0_s3_1102_132227_55cb) → CE mean 66.43 (L1595); Full KD 67.43 (aircraft_final_full_k196_s3_1102_132227_69cc), MaskedKD@98 67.00 (aircraft_final_maskedkd_k98_s3_1102_132227_c979, 25.0369) (L1593).
- 3-seed (L1593): CE 66.43, Full 68.05, MaskedKD@98 67.43. Paired 95% t CI: Full − CE = +1.62 [+0.02, +3.22]; MaskedKD@98 − Full = −0.62 [−1.76, +0.52] (uncertain); MaskedKD@98 − CE = +1.00 [+0.06, +1.94]. CI by hand with val_acc_last (python inline not allowed) (L1594).

###### Aircraft K=29 / K=12 baselines seed 1 (incl. oracle@12)
- Lines: L1581-1595.
- K=29 s1: MaskedKD@29 66.71 (aircraft_final_maskedkd_k29_s1_1102_132227_6542, 12.9878 GFLOPs/img; vs CE +0.71, vs Full −1.58) (L1595); rollout 66.86 (aircraft_final_rollout_k29_s1_1102_132227_c3d7), ToMe 66.00 (aircraft_final_tome_k29_s1_1102_132227_ccc7), random 64.29 (aircraft_final_random_k29_s1_1102_132227_7454); same seed CE 66.00, Full 68.29 (L1591).
- K=12 s1: MaskedKD@12 62.43 (aircraft_final_maskedkd_k12_s1_1102_132227_f01c, 10.0731), random@12 64.14 (aircraft_final_random_k12_s1_1102_132227_c818, 10.0880), both below CE 66.00 (L1589); rollout@12 62.43 (aircraft_final_rollout_k12_s1_1102_132227_d6d1, 10.0774), = MaskedKD@12, CE −3.57 (L1587); ToMe@12 65.57 (aircraft_final_tome_k12_s1_1102_132227_991f, 11.9988, tome_r 98 — same cost as ToMe@29 so not cost-matched at K=12), CE −0.43, MaskedKD@12 +3.14 (L1585); oracle@12 63.71 (aircraft_final_oracle_k12_s1_1102_132227_86cd, total 45.21 GFLOPs/img, selector 35.13), CE −2.29, MaskedKD@12 +1.29, random@12 −0.43; not cost-matched due to selector cost, 1 seed → no judgement (L1581).
- All "seed 1개라 판단하지 않는다"; recorded in RESULTS gate section.

###### H-C22 — per-image teacher token budget go/no-go (stage 0)
- Lines: L1629, L1633-1634.
- R128 (L1634): research question changed (QUEUE 2026-11-01): image-wise teacher token budget by student training state. Pre-registered (after commit) stage-0 go/no-go analysis analysis_cub_budget_gonogo_1101_104255_4a16.
- Result (L1629): pre-registered H1 FALSE for all 5 students (K* quantiles [0, 0, 0, 0, 49~64], q75 = 0 < 49). Failure shape: not "similar need" but "76% of images at label-only reach fixed K=29 level (images where masked teacher is farther from full teacher than label: 61~64%)". H3 TRUE but slack mostly in Dynamic-KD-style all/none (random signal also beats fixed K=29). Human judgement requested: treat as "방향 종료" or test continuous allocation beyond all/none baseline (dynkd) (oracle extra slack −0.045 G) as stage 1. No stage-1 selector until instructed. Teachability summary in RESULTS.md.

###### H-C23 — all/none concentration verified by training
- Line L1628: human answered (QUEUE 2026-11-01 22:40) the 방향 종료 request: confirm all/none concentration by training → H-C23 in progress (as of round 138). No result in range.

###### dynkd (Dynamic KD all/none baseline) / rand_dyn
- L1629: all/none baseline "dynkd"; random signal also beats fixed K=29. L1616: config.py change by human includes "rand_dyn 기준선 추가". No numbers.

###### H-C21
- L1633: H-C21 job 4 (pid 575448·575896·576025·576152) finished (metrics.json status done) but remained `<defunct>` zombies → scheduler stall. No results here.

###### H-C20 — CLS-weighted concept cover vs lateroll TCKD
- L1640 (in progress R122): analysis_cub_concept_cover_1101_085134_5a45; plus K=49 center·tome seed 4·5 baselines 4. R121: K=29 center·tome seed 4·5 done (seed 0·4·5 mean center 79.61, tome 80.39). No verdict in range.

###### H-C18, H-C19
- L1640 (R118): done. Gain vs MaskedKD comes from non-overlapping tokens. vs rollout difference uncertain at token level in either swap direction (H-C18 P3, H-C19 P1 rejected). Queue had only harness Waterbirds stage-2 baselines (oracle@12 s1 running).

###### H-C14
- L1637: finished 11-01 05:0x UTC after scheduler stall released.

###### H-C13
- L1639: rejected ("메커니즘 미해결(H-C13 기각)").

###### H-C9 (ent_self, cwrong) — referenced
- L1543: CUB within-K=12 rank corr masked-teacher entropy–accuracy −0.509 (H-C9 ent_self). L1559: cwrong statistic from H-C9 reused in H-A3.

###### H-C4 — referenced: CUB proxy validation code path reused for H-A2 (L1564).
###### H-C2c — referenced: CUB proxy result (roll6 keeps TCKD better) replicated by H-A1 (L1569).
###### H-C2b — referenced: verdict analysis analysis_cub_rollout_depth_1031_100143_a4b6; PROPOSALS entry (PROPOSALS.md line 250) calls it "roll6" (pre-method); lateroll.py entered at 95bab8f same commit (L1610, L1616); missing from audit bundle (L1607).
###### H-C1 — referenced: CUB MaskedKD fidelity at K (L1537).
###### H-C18 also referenced as example H-id in bundle proposal (L1610).
###### H-W30 — referenced L1644: overlap claim to be used only as decomposition evidence for claim 1 together with H-W30 (AUDIT_PROMPT item 15).

###### suffdisc (Waterbirds-era) — 2/4부 claim and overlap claim
- L1642-1644 (released STUCK records). 9c99bba changed harness/evidence.py to attach job history of all states; but both claims are suffdisc family so not resubmitted per QUEUE directive.
- 2/4부 (suffdisc@12 vs maskedkd@12, new seeds 4~6): blocked twice (05:13, 06:10 codex) for "evidence run history complete". 06:10 required submission history incl. failed/aborted. analysis API `api.runs()` returns only status done (harness/analysis_api.py line 57); analyses cannot read files; queue history not in evidence bundle. Manual count: of 134 jobs in queue/done, returncode ≠ 0 only analysis_group_fidelity_1030_143842_1ea0 (analysis, not train). runs/ metrics.json 116 all status done (timeout 0). runs/ dirs 120 = 116 + 4 running. Not resubmitted.
- Overlap claim citing one analysis (analysis_suffdisc_decomp_1030_202612_878c, 10.65–14.14%) got NEEDS-MORE twice (03:57, 04:06 codex); REASON only said values/range correct, not what was missing. Not resubmitted.

###### Named components / masks used in analyses
- roll6 = lateroll mask; roll11 = maskedkd ranking; roll0 = rollout (L1523, L1525, L1569).
- lite path, clsrow path (H-A16, L1517).
- teacher-attention mask (analysis reference only, L1532).
- oracle selector (Aircraft oracle@12; selector cost 35.13 GFLOPs) (L1581).

---------------------------------------------------------------------
##### 2. SETTINGS / PIVOTS
- L1627 (R179): human decision QUEUE 2026-11-02 08:50 closed the per-image budget direction and switched stage 2 to FGVC-Aircraft.
- L1634 (R128): research question changed (QUEUE 2026-11-01) to student-state-dependent per-image teacher token budget; lateroll@29 becomes strongest fixed-K baseline (not claim).
- L1629: "(기록) 방향 종료: 이미지별 teacher 토큰 예산(QUEUE 2026-11-01)" — H-C22 H1 false; human asked whether to close or test continuous allocation. L1628: answered round 138 (QUEUE 2026-11-01 22:40) → H-C23 training check.
- L1638 (released R68): CUB became stage 1 after human commit 42906db; CUB gate passed (screen s0·4·5); harness added 23 CUB baselines.
- L1635: Parent check rule kept for claims; lateroll final runs as fixed-K baseline (QUEUE 2026-11-01).
- L1576 (R201): CUB efficiency curve cells ended at K=29·49 (H-C31 rule). Later R226 (L1512) H-C32 adds K=12 as curve record only.
- L1561/L1558 (R204-R205): Aircraft proxy-analysis series stopped after H-A3 per registration.
- L1520 (R222): stopped extending proxy-KL family (H-A1~H-A14), moved to measuring the primary metric (wall time vs GFLOPs).
- L1519 onward: open question on cost unit (GFLOPs vs time ratio) — human judgement requested.
- L1597/L1601: Aircraft gate MaskedKD@98 ≥ Full − 0.5 failed but stage 2 continued per harness.
- Primary metric (L1639): "주 지표(허용 오차 안의 최소 K)"; screen seeds 0·4·5; final seeds 1·2·3.
- Metric details: CI as paired 95% t CI, df=2, t(0.975,2)=4.303 (L1584, L1539).
- Dataset/val sizes: CUB val 600 images (~3/class) (L1516); Aircraft val 700 images (L1569). Teacher val: Aircraft 77.43 vs CUB 84.67 (L1537).
- harness/config.py: STAGE2_PRIORITY = −10 ("다른 대기 job이 없을 때만 시작"), FINAL_PRIORITY = 3 (L1604); STAGE2_MAX_RUNNING = 3 (L1542, L1544); MAX_JOBS=4 (L1633); "대기 8개 규칙" (L1508, L1510, L1624).

---------------------------------------------------------------------
##### 3. HUMAN INTERVENTIONS
- QUEUE 2026-11-02 08:50 (L1627 + passim): per-image budget direction closed; stage 2 → FGVC-Aircraft; item 3 CUB efficiency curve (K=12·49 examples) and "Aircraft에 GPU 양보"; item 4 lateroll Aircraft transfer after audit PASS (lateroll@29 Aircraft final seed 1·2·3, L1537); bans new selector search; "Aircraft val로 하이퍼파라미터를 고르지 않는다" (L1573); "막히면 PROGRESS에 적고 사람을 기다린다" (L1621).
- QUEUE 14:10, commit bb22ead (L1618): audit bundle gets "past locks" section → released lateroll@29 STUCK; resubmitted.
- QUEUE 14:30, commit ec9225f (L1614): audit bundle gets lock-file diff bodies, PROPOSALS entries, selector git history → released STUCK; resubmitted once; rule: if blocked again by bundle composition, do not resubmit, write what's missing. Referenced in all later rounds as blocking resubmission.
- Human commits faeb3cd, 8f67ca5, bb22ead (L1616): changed lock files baselines.py·config.py·scheduler.py·prepare_data.py·report.py·evidence.py·lock.py·loop.sh·tests only; config.py change = aircraft entry, STAGE2, STAGE2_MAX_RUNNING, rand_dyn baseline; CUB training settings and FLOPs unchanged.
- Human commits 97b3249, faeb3cd (L1623): lock files of 53616be·63ddfd6·34ec731 = 97b3249; cc12489 = faeb3cd.
- ab11637 (L1615): state/recipe.json change only adds aircraft entry. Check 53616be → HEAD: train.py·models.py·data.py·selector_api.py unchanged.
- Aircraft setup to be restarted by human (L1619: "사람이 다시 켠다고 했으니 건드리지 않는다").
- QUEUE 2026-11-01 (L1634): research question change.
- QUEUE 2026-11-01 "lateroll STUCK에 대한 답" (L1631, L1635): lateroll final as fixed-K baseline, seed 2·3 when queue ≤1.
- QUEUE 2026-11-01 22:40 (L1628): answer to 방향 종료 → H-C23.
- 63cc33b (L1637): harness code change triggers scheduler rerun; loop restarts missing scheduler session → released R100-108 scheduler stall.
- 42906db (L1638): resolved R58 lock-file revert; CUB stage 1.
- 9c99bba (L1642): evidence.py attaches job history of all states.
- QUEUE directive: suffdisc family claims not to be resubmitted (L1642).
- Scheduler restarted by human or loop (L1632) released zombie STUCK.
- Pending human-judgement requests: cost unit GFLOPs vs time (L1519-L1501); AUDIT_PROMPT item 3 digest issue (L1625); bundle fixes (L1608-1611, L1616).

---------------------------------------------------------------------
##### 4. INFRA / HARNESS PROBLEMS
- GPU idle durations prompting analyses: R202 31 min (L1569), R203 38 (L1565), R204 47 (L1560), R205 55 (L1553), R210 31 (L1543), R213 31 (L1537), R214 40, R215 49, R216 58, R217 67, R218 77, R219 87, R220 97, R221 108, R222 117, R223 129, R224 142, R225 152, R226 161 (L1511). R201 (L1575-1576) and R209/R212 GPU idle but no submission by choice.
- Analysis crash: analysis_lateroll_cheap_path_1102_221813_eaa7 0 values, analyze.py outer autocast cast cache; fixed 869c2ac (L1517).
- Validator blocks analysis-to-analysis import → helper copied (L1530).
- python inline / py_compile not approved in session → CIs computed by hand (L1540, L1546, L1584, L1594); py_compile skipped (L1528). `tmux ls` not allowed (L1626). Local evidence.py run not possible due to permission (L1608). Researcher cannot kill processes or edit harness (L1633).
- Scheduler zombie 1-2 min after an analysis job, reaped (normal poll delay) (L1533).
- Zombie STUCK (released R130, L1632-1633): second stall after R128 lock mismatch. Lock OK (harness.lock --check: 3b594cc1646f = 3b594cc1646f). H-C21 4 jobs `<defunct>`; cause: scheduler restarted ~10:4x UTC via os.execv, lost Popen objects; recover put pids as (None, pid); harness/scheduler.py line 37 alive() uses os.kill(pid, 0) → True for zombies → 4 slots (MAX_JOBS=4) appear full; 8 waiting (incl. H-C22) not starting; GPU 0%. Proposed: restart scheduler (pid 530720) or add os.waitpid(pid, os.WNOHANG) / /proc/<pid>/stat 'Z' check.
- Round 128 lock mismatch (L1633, mentioned only).
- R100-108 scheduler stall, released R109 by 63cc33b (L1637).
- R58 lock-file revert needing human check, resolved 42906db (L1638).
- Aircraft data download failure (R181, L1621): agent/logs/stage2_boot.log ends with `curl: (28) Failed to connect to www.robots.ox.ac.uk port 443` twice; no `[stage2]` aircraft line in BOOT_STATUS. R182 (L1619): BOOT_STATUS 04:37 STOPPED: data preparation failed; R183 (L1617) still 04:37 STOPPED (human wait). R180 (L1626): Aircraft setup apparently not started; no "stage 2 (aircraft) not set up yet" in loop.log; leftover tmux `stage2` session (Waterbirds era) may block loop.sh line 159 condition. Resolved by R184: teacher fine-tune done (BOOT_STATUS 12:30) (L1614).
- Audit bundle problems: LIMIT 180,000 chars, analysis section last → truncated "[bundle truncated]" (job history 60k + past locks 40k + method history 60k + metrics 6×12k + rest > 180k); method_history() only includes PROPOSALS entries containing method name "lateroll" (L1609-1610). Earlier: bundle lacked diff bodies and PROPOSALS (L1616); harness_digest mismatch vs current lock (L1623, L1625: AUDIT_PROMPT item 3 makes old final runs unable to satisfy after any harness edit). analysis_api runs() only status done; queue history not in bundle (L1643).
- Parent check threshold structural issue (L1636).
- final_refs duplicate skip (harness/submit.py 136~151), stage2_boot.sh line 54 `$B2` (L1555-1556).
- One analysis with returncode ≠ 0: analysis_group_fidelity_1030_143842_1ea0 (L1643).

---------------------------------------------------------------------
##### 5. AUDIT EVENTS
- (Older, suffdisc) overlap claim analysis_suffdisc_decomp_1030_202612_878c NEEDS-MORE 03:57 and 04:06 codex (L1644); 2/4부 suffdisc@12 vs maskedkd@12 seeds 4~6 blocked 05:13 and 06:10 codex (L1643). Not resubmitted.
- R179 (L1627): lateroll@29 CUB final submitted via agent/AUDIT_REQUEST.md.
- 03:42 NEEDS-MORE (L1623): harness_digest mismatch (3b594cc1646f·8ac8a710a4ae vs 1f0373dc8ed0), no other baselines' metrics. R180 resubmitted narrowed claim.
- 04:23 NEEDS-MORE (bundle composition) and 04:55 codex NEEDS-MORE (L1616) → STUCK: needs lock-file diffs of faeb3cd·8f67ca5·bb22ead, PROPOSALS and selector history. (R182 resubmission after bb22ead was the one judged at 04:55.)
- R182 (L1618): resubmitted after bb22ead.
- R184 (L1614): STUCK released by ec9225f; resubmitted.
- 12:32 NEEDS-MORE (L1607): analysis outputs truncated, H-C2b PROPOSALS entry missing; auditor confirmed numbers (6 runs) and past locks MATCH. → STUCK R185-R231, no resubmission (QUEUE 14:30), last audit stays 12:32 through R231 (L1501).
- No PASS/FAIL in range.

---------------------------------------------------------------------
##### 6. UNFINISHED
- H-C32 (E1-E3) pending; 8 jobs left at R231 (L1501).
- lateroll@29 CUB audit STUCK (since 12:32 NEEDS-MORE) awaiting human fix of evidence bundle (L1607-1611, L1501).
- Aircraft lateroll@29 final seed 1·2·3 transfer (QUEUE 08:50 item 4) — blocked pending audit PASS (L1537, L1539).
- Human judgement: GFLOPs vs time cost unit (L1519-L1501).
- Human judgement: AUDIT_PROMPT item 3 / past-lock checking (L1625) (later partly addressed by bb22ead past locks).
- H-C23 in progress (as of round 138; L1628).
- H-C20 in progress at R122 (L1640).
- lateroll@29 final seed 2·3 (CUB) pending at R130 (L1631).

---------------------------------------------------------------------
##### 7. POSITIVE / NEUTRAL FINDINGS
- lateroll@29 CUB vs maskedkd@29: +1.17 [+0.75, +1.58] (6 run) (L1623, L1618); 81.39, CLAIM_REFS 6 CI outside 0 but below threshold 1.92 vs maskedkd·rollout·tome (L1627). Unaudited.
- H-C31 G1 lateroll@49 − maskedkd@49 +0.50 [−2.73, +3.73] (neutral/uncertain); random@49 paired +3.83 [+2.40, +5.27] (L1575).
- Signal-side proxies consistently favour lateroll mask: H-A1 (18/18 cells), H-A12 Q1, H-A13 B1/B3, H-C2c.
- Outcome side: H-A14 T1/T2 (lateroll student closer to full teacher than maskedkd/rollout students), H-A17 per-image link R1/R2, H-A18 A1/A2 and N2 (link larger with method difference).
- Aircraft-vs-CUB MaskedKD fidelity: H-A6, H-A7, H-A8, H-A9 (S2), H-A10, H-A11 P1-P3 (only at K=98).
- Aircraft gate: Full − CE = +1.62 [+0.02, +3.22], MaskedKD@98 − CE = +1.00 [+0.06, +1.94] (L1593).
- H-A5 M1 correct; H-A15 W1-W4 true (but negative for lateroll efficiency by time).
- Earlier: lateroll@49 screen mean 82.11 only method within tolerance at K<98 (L1639); lateroll − rollout paired all 6 positive (L1636); H-C18/H-C19: gain vs MaskedKD from non-overlapping tokens (L1640).
- Negative/caveat findings worth noting: H-C31 G2/G3 wrong (no FLOPs claim); H-A15 lateroll@29 14% slower than maskedkd@29 and 4% slower than maskedkd@49; H-A16 cheap paths don't fix it; H-A2 proxy fails at K=12 (+0.949 reversed); H-A3 R3 false; Aircraft K=12 all KD runs below CE; MaskedKD@29 Aircraft − CE −1.15 [−5.24, +2.94].

### 부록 C-C (PROGRESS 1361–1500)

#### notes_C — PROGRESS.md lines 1361–1500 (all lines read)

범위 개요
- PROGRESS.md는 최신이 위(역시간순). 이 범위는 라운드 232(맨 아래, 1499–1500, 00:26 UTC) → 라운드 285(1362, 19:50 UTC) + 라운드 286(?)의 마지막 한 줄(1361, 라운드 헤더는 범위 밖 1360 이전).
- run id 날짜가 거의 모두 `1103`(=11-03), 라운드 232–233 run 일부는 `1102`. 즉 이 범위는 대략 2026-11-03 00:26 UTC ~ 19:50 UTC(= 11-03 09:26 KST ~ 11-04 04:50 KST).
- QUEUE 항목 시각(08:50, 11:50, 12:10, 14:30, 16:10, 16:50, 17:15, 17:25, 18:40, 20:20, 20:50, 23:15, 23:30, 11-04 01:40)은 KST로 보임: 라인 1435 "QUEUE 23:30 … 이 지시는 14:25 UTC에 왔고"; 라인 1405 "QUEUE 11-04 01:40 KST". (해석: 내 추정, 명시는 01:40만 KST)
- 모든 판정: "같은 seed 짝, 95% t CI df 2" 혹은 harness.compare. 손 계산 다수(python -c 승인 안 됨, 1479).
- 데이터셋 흐름(이 범위): CUB final (H-C32, H-C33, H-A19) → Aircraft final (H-A20~H-A29, H-A31, H-A32) + CUB (H-A30, H-A31) → Caltech-256 게이트 (H-A33) → 정지(QUEUE 23:30) → Waterbirds final 세 게이트(H-A37/38/39, cub_lt for gate 2).

---------------------------------------------------------------------
##### 1. HYPOTHESES / METHODS

###### H-C32 (CUB final, K=12 기준선 표; E1–E3) — lines 1495, 1497, 1499 (+1491, 1493 언급)
- 예측 E1: lateroll@12 < CE ("쓸 만한 예산의 아래 경계는 K=12와 29 사이"); E2: lateroll − maskedkd@12; E3: lateroll − rollout@12.
- 데이터셋: CUB final.
- run (기록, 라운드 232, 1499): final_grid_k12_s2_1102_232847_19e5 = 75.17 (총 10.0883 GFLOPs/img, teacher 2.446); final_tome_k12_s2_1102_232847_341f = 79.50 (총 11.999 GFLOPs/img, teacher 4.3568 — "ToMe@12는 다른 K=12 방법보다 teacher 비용이 약 1.9 GFLOPs 크다는 점을 판정 때 같은 총비용 비교에 반영해야 한다"). 실행 중(00:26 UTC): final_center_k12_s2_1102_232847_3d41, final_lateroll_k12_s3_1102_235618_322a, final_tome_k12_s3_1102_235618_333a, final_grid_k12_s3_1102_235618_ee11; 대기 seed 3 center·random@12.
- run (기록, 라운드 233, 1497): final_center_k12_s2_1102_232847_3d41 = 76.33 (총 10.0883 GFLOPs/img, teacher 2.446), final_lateroll_k12_s3_1102_235618_322a = 78.83 (총 10.0753 GFLOPs/img, teacher 2.446). 실행 중(00:42 UTC): final_center_k12_s3_1102_235618_722f, final_grid_k12_s3_1102_235618_ee11, final_tome_k12_s3_1102_235618_333a, final_random_k12_s3_1102_235618_869b.
- 판정 (라운드 234, 1495, 손 계산, RESULTS.md 라운드 234·PROPOSALS H-C32): seed 3: center@12 76.17 (final_center_k12_s3_1102_235618_722f), grid@12 76.83 (final_grid_k12_s3_1102_235618_ee11), tome@12 80.00 (final_tome_k12_s3_1102_235618_333a, 총 11.999 GFLOPs/img), random@12 77.17 (final_random_k12_s3_1102_235618_869b).
  - E1 맞음: lateroll@12 3-seed 78.78 < CE seed 1 81.00.
  - E2 lateroll − maskedkd@12 +0.50 [−0.60, +1.60] 차이는 불확실.
  - E3 lateroll − rollout@12 +0.28 [−1.68, +2.23] 차이는 불확실.
- 후속: 1491 H-C33에서 "H-C32 E1 단서: lateroll@12 − CE −2.44 [−3.64, −1.25]로 방향이 같다"; E1이 CE 한 seed에 기대고 있었음이 H-C33의 동기(1493).
- 결정(1496): 판정 뒤 새 run 없음 ("결과를 보고 K·seed를 더하지 않는다").

###### H-C33 (CUB final CE seed 2·3 채우기) — lines 1491, 1493 (+1489 언급)
- 등록 commit c7dbafc (라운드 235, 1493). 동기: CUB final CE는 게이트 seed 1(cub_final_ce_k0_s1_1030_153055_1256, 81.00)뿐이고 Full은 seed 1·2·3(81.72)이라 허용 오차(KD 이득의 절반)와 H-C32 E1이 CE 한 seed에 기댐.
- 예측: C1 Full − CE 짝 평균 > 0, C2 CE 3-seed 평균 > 78.78 (둘 다 확신 중간).
- run: final_ce_k0_s2_1103_013642_841b = 80.83, final_ce_k0_s3_1103_013646_bb9a = 81.83 → CE 3-seed 평균 81.22.
- 판정 (라운드 236, 1491, 손 계산; RESULTS 라운드 236, PROPOSALS H-C33): C1 Full − CE +0.50 [−3.04, +4.04] 평균은 양수지만 차이는 불확실 ("CUB final에서 KD 이득은 seed 3개로 확인되지 않음"). C2 CE 81.22 > lateroll@12 78.78 맞음. H-C32 E1 단서: lateroll@12 − CE −2.44 [−3.64, −1.25].
- 부수 결과 (중요): report.py의 final 허용 오차가 0.36 → 0.25 %p로 줄어, Primary metric에서 lateroll의 최소 K가 29 → 49가 됨(maskedkd·rollout과 같음) → "이 주 지표로는 CUB final에서 lateroll이 기준선보다 적은 토큰을 쓴다고 말할 수 없다". lateroll@29 감사 재요청 시 이 점을 적어야 함.
- 결정(1492): 새 run 없음. "허용 오차가 바뀐 것을 보고 seed를 더해 값을 되돌리려는 것은 결과를 보고 고르는 일이라 하지 않는다."
- 1489: "H-C33은 다시 판정하지 않았다."

###### H-A19 (CUB KD 이득 해상도 분석) — lines 1489–1490
- 등록 commit b0914a1 (라운드 237). 분석 id: analysis_kd_gain_resolution_1103_022913_d9fe (CUB), `submit --wait`로 라운드 안에 끝남.
- 질문: H-C33의 CUB final KD 이득 +0.50 [−3.04, +4.04]가 val 600장의 측정 한계인가, KD가 teacher 정보를 student에 옮기는가. student = CE·Full seed 1·2·3 6개. 일관성 확인 통과.
- 판정(등록대로 한 번): R1 참: seed 평균 Full − CE 이미지 bootstrap CI +0.50 [−0.56, +1.56] (student 고정해도 0 포함). R2 거짓: 같은 seed Full 대 CE 불일치(4.5~6.0%, 27~36장) < 같은 방법 다른 seed(7.5~9.7%) (비 0.63); 이미지별 결과는 KD 여부보다 seed에 좌우; seed 하나 짝 차이는 이미지 몇 장으로 정해짐(McNemar p 0.05·0.41·0.62). R3 거짓: teacher argmax 일치 Full − CE +1.2~1.3 %p, 세 seed 모두 CI 0 포함. R4 참: KL(T‖S) Full이 CE보다 0.13 낮음(약 23%), 세 seed 모두 CI 0 밖. R5 참(점추정만).
- 등록된 해석: "CUB final에서 KD 신호 전달 자체가 불확실" + 단서 "분포 수준(KL) 전달은 뚜렷하다". RESULTS·PROPOSALS에 기록.
- 사람 판단 요청 (4)의 새 근거: val 600장에서 seed 하나의 Full − CE는 ±1%p 수준 이미지 잡음; KD 이득 +0.5%p를 seed 3개로 가리기 어렵다; Aircraft(test 3333장 아님, val 700장)도 같은 한계인지는 미확인.
- 결정(1490): 학습 run 아니라 기존 student 6개 분석 1개만. 데이터셋 변경은 사람 결정으로 남김.

###### H-A20 (Aircraft lateroll@29 final, 이전 검증) — lines 1471–1473, 1487–1488 (+1477, 1479, 1481, 1483, 1485 "관문에 막힘")
- 등록: commit 2776f67 (라운드 238; 1473은 "PROPOSALS 808행, 라운드 238").
- 1차 제출(라운드 238, 1487): Aircraft lateroll@29 final seed 1·2·3 → 세 개 모두 하네스 거절: "stage 2 is closed until the stage-2 gate passes: [aircraft final, mean of seeds [1, 2, 3]] Full KD 68.05 vs CE 66.43: PASS; MaskedKD@98 67.43 vs Full 68.05 (need >= Full − 0.5): FAIL". 원인: `harness/submit.py` `stage2_rule`이 `gate(runs, "final", C.STAGE2)`를 `kd_only=True` 없이 부름. 잠금 파일이라 고치지 않음. 사람 조치 요청.
- 라운드 239–244 동안 "stage2 관문(MaskedKD@98)에 막혀 있다".
- 재제출(라운드 245, 1473): 사람 커밋 a5e2e91 + QUEUE 16:10 → `submit.stage2_rule`이 `kd_only` 관문 사용. run: aircraft_final_lateroll_k29_s1_1103_065756_f0d9, aircraft_final_lateroll_k29_s2_1103_065801_38e1, aircraft_final_lateroll_k29_s3_1103_065805_2130. final_refs(maskedkd·rollout·tome@29, full@196) 이미 있어 건너뜀.
- 판정(라운드 246, 1471, 감사 전): lateroll@29 = 66.86/67.71/64.29 (평균 66.29, 12.9898 GFLOPs/img, selector_sha가 CUB와 같음). lateroll − maskedkd@29 = +1.00 [−3.97, +5.97] → "경향은 같으나 불확실". lateroll − rollout@29 = −0.14 [−3.53, +3.24], 평균 ≤ 0 → "CUB 특화", rollout 대비 주장 범위를 CUB로 줄임. 등록 밖: lateroll − CE −0.14, lateroll − Full −1.76 → "Aircraft K=29에서는 lateroll도 CE를 넘지 못했다". RESULTS final 절·PROPOSALS H-A20.
- 결정(1472): 새 run 없음, lateroll 고치지 않음(`stage2_tuned` 없음). H-A20으로 QUEUE 08:50 할 일 4 끝 → 다음 방향 필요(새 selector 탐색은 08:50에 금지).

###### H-A21 (Aircraft KD 이득 해상도 분석) — line 1487
- 등록 commit 2e01a9c (라운드 238). 분석 id: analysis_kd_gain_resolution_1103_023915_d9fe (aircraft). GPU 40분 넘게 비어서 냄; 라운드 안에 끝남.
- 판정(등록대로 한 번): R1' 참 (seed 평균 Full − CE +1.62 [+0.29, +3.05], CUB와 달리 val 표본 잡음 밖), R2 참 (불일치율 비 0.81), R3 거짓 (teacher argmax 일치 CI 0 밖은 seed 1만), R4 참 (KL −0.13~−0.16, 세 seed 모두 CI 0 밖), R5 참 (점추정).
- 해석: "Aircraft final은 CUB final보다 KD 이득을 가를 측정력이 있다." (CUB final 주 판정 무대 질문(라운드 236)의 새 사실: "Aircraft는 seed 평균 KD 이득이 가려진다")
- 결정(1488): 이미 있는 Aircraft student 6개 분석만(결과 보고 고르는 것 없음, H-A20 규칙 불변).

###### H-A22 (Aircraft K=12 KD < CE?) — lines 1483, 1485–1486
- 등록 commit cc72a20 (라운드 239). 질문: "Aircraft에서 teacher 토큰 K=12의 KD가 CE보다 나쁜가" (seed 1에서 K=12 run 4개 모두 CE 아래).
- run: maskedkd·random·rollout@12 × seed 2·3 (aircraft final; aircraft_final_maskedkd_k12_s2_1103_024925_555b 외 5개, id는 PROPOSALS H-A22). stage2_rule이 "baseline"으로 받음. tome@12는 비용이 맞지 않아 뺌.
- 판정(라운드 240, 1483, 등록대로 한 번, RESULTS final·PROPOSALS H-A22): 3-seed 평균 CE 66.43, maskedkd@12 62.62, rollout@12 62.62, random@12 63.14. Q1 maskedkd@12 − CE −3.81 [−4.35, −3.27] 참. Q2 rollout@12 − CE −3.81 [−4.55, −3.07] 참. Q3 random@12 − CE −3.29 [−6.67, +0.10] 평균 < 0 참, CI 0 포함. Q4 random − maskedkd +0.52 [−2.32, +3.37] 불확실.
- 해석: "Aircraft에서 K=12의 가린 teacher KD는 seed 3개 평균으로 CE보다 나쁘다(감사 전, 주장 아님)."
- 1478: tome@12는 비용이 맞지 않아(x2.69) H-A22에서 이미 제외.

###### H-A23 (Aircraft random@29 seed 2·3) — lines 1479–1482
- 등록 commit 0776854 (라운드 241). 질문: "K=29에서 maskedkd·rollout 선택이 무작위 토큰보다 나은가". random@29는 seed 1(64.29)뿐이었음.
- run: aircraft_final_random_k29_s2_1103_042255_db43 = 62.71, aircraft_final_random_k29_s3_1103_042259_2272 = 62.71 (13.0027 GFLOPs/img). random@29 3-seed 평균 63.24.
- 판정(라운드 242, 1479): Q1 rollout@29 − random@29 +3.19 [+1.59, +4.79] 참. Q2 maskedkd@29 − random@29 +2.05 [+1.15, +2.94] 평균 > 0 참. Q3 random@29 − CE −3.19 [−6.41, +0.03] 평균 < 0 참, CI 0 포함.
- 해석: "Aircraft K=29에서 rollout 선택은 무작위 토큰보다 낫다(감사 전, 주장 아님)". 단서: rollout@29(13.0 GFLOPs/img)는 CE(7.64)와 평균이 같아(66.43) KD 이득이 안 보임.
- 결정(1480, 1482): 판정 뒤 새 run 없음; 제출은 "GPU를 놀리지 말라는 지시를 지키는 가장 보수적인 방법", "H-A22 결과로 고른 K가 아니라 K=29 표의 빈칸".

###### H-A24 (Aircraft rollout/random@49) — lines 1475–1478
- 등록 commit 5dc9c48 (라운드 243). 질문 "K=49에서 rollout 가린 teacher KD가 CE를 넘는가" (K=29에서 rollout = CE 66.43). K=49는 maskedkd(66.95)만 있었음. "K=29 결과(rollout = CE)를 본 뒤 고른 K라는 점은 등록에 적었다."
- run: aircraft_final_rollout_k49_s1_1103_051925_1dd0, aircraft_final_rollout_k49_s2_1103_051932_f37d, aircraft_final_rollout_k49_s3_1103_051937_47c7, aircraft_final_random_k49_s1_1103_051941_6b71, aircraft_final_random_k49_s2_1103_051945_0e0b, aircraft_final_random_k49_s3_1103_051949_322a.
- 판정(라운드 244, 1475, 손 계산; RESULTS final·PROPOSALS H-A24): rollout@49 = 68.57/68.71/67.14 (평균 68.14, 16.45 GFLOPs/img). random@49 = 66.57/65.57/64.43 (평균 65.52). Q1 rollout@49 − CE +1.71 [−0.61, +4.04] → "CE보다 높은 경향, 차이는 불확실". Q2 rollout − random +2.62 [+1.19, +4.05] 참. Q3 rollout − maskedkd +1.19 [−1.30, +3.68] 평균 > 0 참(CI 보고만).
- 해석(감사 전): Aircraft 곡선에서 rollout은 K=12 CE 아래, K=29 CE와 같음, K=49 CE보다 높은 경향(불확실); K=29·49 모두 무작위보다 나음. Aircraft K=12·29·49 기준선 표(maskedkd·rollout·random, seed 3개) 다 참.
- 결정(1478): tome@12 seed 2·3 대신 K=49를 냄(tome@12 비용 x2.69로 H-A22에서 제외). 1476: 판정 뒤 새 run 없음.

###### lateroll@29 CUB 감사 주장 (method lateroll, CUB final) — lines 1434, 1471, 1473, 1483, 1487–1488, 1491
- 주장: lateroll@29 (CUB final) — 인용 run 6개 (1473: "주장과 인용 run 6개는 02:43 요청과 같다").
- caveat: lateroll@29 − rollout@29 final +0.94 (81.39 − 80.44); 요청서의 "+0.50"은 오류(+0.50은 K=49 lateroll − maskedkd). "둘 다 1.92 아래라 주장은 바뀌지 않는다"(1483). 라운드 238 caveat에 허용 오차 0.25 → 최소 K 49와 H-C33·H-A19 추가(1487).
- 감사 결과: 02:43 NEEDS-MORE (1483), 06:59 NEEDS-MORE (1434, 1471). 아래 5절 참고.
- 라운드 247: QUEUE 16:50이 lateroll 방향을 닫음 → 이 감사는 지금 막는 일이 없음 (1434).

###### H-A25 (Aircraft trustfilt(v0)@29 + teacher_topk@29 기준 재현) — lines 1465, 1467, 1469
- 등록 commit 65bbc2f (라운드 247, QUEUE 16:50 할 일 2).
- run: aircraft_final_trustfilt_k29_s1_1103_074527_357e, aircraft_final_trustfilt_k29_s2_1103_074535_db76, aircraft_final_trustfilt_k29_s3_1103_074540_2203, aircraft_final_teacher_topk_k29_s1_1103_074554_cd8b, aircraft_final_teacher_topk_k29_s2_1103_074559_69a5, aircraft_final_teacher_topk_k29_s3_1103_074603_470b.
- 판정 Q1·Q3 (라운드 248, 1467): trustfilt K=29 = 66.43/65.71/64.57 (평균 65.57, 13.35 GFLOPs/img). trustfilt − rollout = −0.86 [−1.92, +0.21] → "teacher 필터의 이득은 rollout 대비 보이지 않는다". trustfilt − lateroll = −0.71 [−3.62, +2.19]. 주 비교 trustfilt − maskedkd = +0.29 [−1.87, +2.44] 불확실.
- 판정 Q2·Q4 (라운드 249, 1465): teacher_topk@29 = 65.57/66.29/64.57 (평균 65.48). trustfilt − teacher_topk = +0.10 [−1.69, +1.88] → "높은 경향, 차이는 불확실"(Q2 예측 틀림). teacher_topk − random = +2.24 [−0.72, +5.19].

###### H-A26 (trust gap 진단) — line 1469–1470
- 등록 commit 715a431 (라운드 247, 할 일 3). 분석 id: analysis_aircraft_trust_gap_1103_074928_b0d8 (끝남).
- 결과: overlap은 학습 25%→100% 동안 0.55로 평평. student 단독(lateroll) 마스크가 세 시점 모두 trustfilt보다 충실(fid 차 −0.23~−0.26, CI 0 아래) → 전환점 없음. 겹침 낮은 이미지일수록 필터 손해 큼: Spearman +0.22, 예측과 반대. gap 토큰은 가린 teacher 충실도도 떨어뜨리고(+0.19) target도 student에서 멀어짐(+0.15) → gap 방향 닫음. 사전학습(epoch 0) student는 API에 없어 못 봄. RESULTS "분석에서 배운 것" 라운드 247.
- 결과적으로 QUEUE 예시 후보(신뢰도 전환, 늦은 gap, 필터 폭 적응) 중 앞의 둘은 근거 없음; 필터 폭 적응은 "필터를 넓힐수록 lateroll에 가까워져 충실해진다"만 지지; lateroll은 Aircraft에서 rollout과 정확도 같음 (1470).

###### 노벨티 표 (라운드 247, QUEUE 16:50 할 일 1) — line 1469
- PROPOSALS "TrustMask 강화" 절. 결론: 본질적으로 같은 방법은 못 찾음. MaskedKD(ECCV 2024)가 teacher 입력 마스킹과 student attention 선택을 이미 다뤘고, teacher attention 선택이 더 나쁘다는 것도 이미 보고. 남는 후보: 캐시+warp teacher 지도를 토큰 필터로 쓰기, 필터 안 선택 조합, 신뢰도 전환. 신뢰도 전환은 Dynamic KD가 아이디어 선행 사례. "SBAM"(ECCV 2024)은 MIM 마스킹 논문, KD 아님.

###### H-A27 (trust weight 진단: teacher 지도를 신뢰 가중치로?) — lines 1467–1468
- 등록 commit f68a97d. 분석 id: analysis_aircraft_trust_weight_1103_083603_2c5c (끝남).
- 결과: cov(남긴 토큰이 덮는 teacher 지도 질량)가 가린 teacher 충실도 예측, 약함: ρ −0.18 [−0.25, −0.10], P1 참. 엔트로피 훨씬 강함: ρ +0.68, P2 거짓. cov 가중은 KD 가중치를 충실한 이미지 쪽으로 조금 옮김(−0.04, P3 참); 1/엔트로피 가중은 그 7배(−0.29).
- 해석: "해석 신호가 학습 상태 신호보다 약하다는 H-C22와 같은 모양".
- 등록 규칙(결과 전): "P1·P3 참이면 cov 가중 v1, P2 거짓이면 ent_weight를 같은 seed로 함께" (1468).

###### H-A28 (TrustMask v1@29 Aircraft + ent_weight@29) — lines 1463, 1465, 1467–1468
- 등록 commit 640cbec (H-A27 해석 규칙 그대로).
- TrustMask v1 = selectors/trustmask_v1.py (lateroll 토큰 + kd_weight = cov/배치 평균, parent trustfilt). run: aircraft_final_trustmask_v1_k29_s1_1103_083809_92a4, aircraft_final_trustmask_v1_k29_s2_1103_083818_f341, aircraft_final_trustmask_v1_k29_s3_1103_083822_5bcd. 비해석 갈래 ent_weight@29: aircraft_final_ent_weight_k29_s1_1103_083827_9ace, aircraft_final_ent_weight_k29_s2_1103_083831_e884, aircraft_final_ent_weight_k29_s3_1103_083836_6aea.
- 판정 R1–R3 (라운드 249, 1465, harness.compare): v1@29 = 66.71/67.86/66.57 (평균 67.05, 13.35 GFLOPs/img). R1 v1 − maskedkd = +1.76 [−2.50, +6.03] → 높은 경향, 불확실. R2 v1 − lateroll = +0.76 [−2.54, +4.06] (seed 3이 대부분). R3 v1 − trustfilt = +1.48 [−1.09, +4.04]. 맥락: v1 − rollout = +0.62 [−1.17, +2.41]. 등록 해석대로 "v1을 잠정 기준 TrustMask로 둔다(확정 아님)".
- R4 (라운드 250, 1463, 기록만): ent_weight@29 Aircraft = 66.86/67.71/64.86 (평균 66.48). v1 − ent_weight = +0.57 [−1.91, +3.06] 불확실(토큰 규칙도 달라 혼입). QUEUE 18:40 기준으로 v1은 CUB 결과가 없어 "아직 채택이 아니다" → RESULTS 버전 표 수정.
- 결정(1468): v1 신뢰 신호로 엔트로피 대신 cov 사용 — 결과 보고 신호 바꾸면 사전 등록 위반(QUEUE 11-01 보충: "결과를 보고 신호를 고르지 마라"). lateroll 토큰 + 엔트로피 가중 변형은 H-A28 결과 본 뒤 별도 항목. ent_weight 기준선은 토큰 규칙(MaskedKD CLS)도 달라 혼입.
- 1466: 엔트로피 변형은 R4 결과 본 뒤 별도 항목(H-A28 규칙).

###### H-A29 (TrustMask v1@12 Aircraft, T1–T4) — lines 1432, 1439–1440, 1459, 1461, 1465–1466
- 등록 commit 40acac9 (라운드 249). QUEUE 17:15 "MaskedKD가 무너지는 낮은 K가 TrustMask가 이길 수 있는 곳". final_refs가 trustfilt@12 3개와 tome@12 s2·s3도 냄 (8 job).
- 중간 기록: 라운드 251 (1461) trustmask_v1@12 s1 = 65.00, trustfilt@12 s1 = 64.86, 둘 다 10.431 GFLOPs/img. 라운드 252 (1459) s2 = 64.43.
- 판정 (라운드 262, 1439, harness.compare): aircraft_final_trustmask_v1_k12_s3_1103_093025_7076 = 63.00 → v1@12 = 65.00/64.43/63.00 (64.14), 10.43 GFLOPs/img. T1 v1 − maskedkd@12 = +1.52 [−0.97, +4.02] → 높은 경향, 불확실; K=29(+1.76)보다 작아 "K가 작을수록 이득이 크다"는 예측과 안 맞음. T2 v1 − CE = −2.29 [−5.32, +0.75], 평균 < 0 참 → K=12에서는 v1로도 CE 아래(FLOPs 효율 주장 불가). T4 − rollout@12 +1.52 [−0.84, +3.89], − random@12 +1.00 [+0.65, +1.35].
- T3 (라운드 266, 1432): trustfilt@12 s2 = 64.57 (aircraft_final_trustfilt_k12_s2_1103_093020_1091, 10.431 GFLOPs/img) → trustfilt@12 = 64.86/64.57/62.29 (63.90). v1@12 − trustfilt@12 = +0.24 [−0.85, +1.32] (같은 비용) → 평균 > 0 예측은 맞지만 불확실. "H-A29의 T1~T4는 모두 기록됐다." (trustfilt@12 s3 = 62.29는 라운드 263, 1437)
- 결정(1440): K=12 결과 보고 K=49 더 내지 않음(등록상 별도 항목, 동결 전 GPU 여유 없음). 1466: K=49 대신 K=12 먼저 냄.

###### H-A30 (TrustMask v1@29 CUB) — lines 1453–1459, 1463
- 등록·제출 (라운드 250, 1463): v1@29를 CUB final seed 1·2·3에 같은 sha로; final_refs가 parent trustfilt@29 CUB final 3개 함께 냄.
- 기록: 라운드 252 (1459): final_trustmask_v1_k29_s1_1103_095834_2518 = 81.50, parent final_trustfilt_k29_s1_1103_095835_0073 = 80.67, 둘 다 13.3425 GFLOPs/img; 같은 seed maskedkd@29 s1 = 81.33, rollout 81.33, lateroll 82.33. 라운드 253 (1457): final_trustmask_v1_k29_s2_1103_095842_a161 = 81.00, 13.3425; 같은 seed maskedkd@29 s2 = 79.17, rollout 79.33, lateroll 80.33. 라운드 254 (1455): final_trustfilt_k29_s2_1103_095842_42fd = 80.83, 13.3425 (같은 seed v1 = 81.00); "라운드 253의 'epoch 89'는 잘못 읽은 것"(실제 epoch 75).
- 판정 (라운드 255, 1453, harness.compare): v1 = 81.50/81.00/81.33 (81.28), 13.34 GFLOPs/img. v1 − maskedkd@29 = +1.06 [−1.03, +3.14], v1 − trustfilt@29 = +0.39 [−0.57, +1.35], v1 − lateroll@29 = −0.11 [−1.98, +1.76]. 등록 해석대로 "두 데이터셋 모두 높은 경향, 차이는 불확실" → **v1은 채택 아님, 잠정 기준 유지.** "CUB에서 maskedkd 대비 이득은 토큰 규칙(lateroll)에서 오고 cov 가중치에서 오지 않는다." 데이터셋별: Aircraft v1 − maskedkd +1.76 [−2.50, +6.03], CUB +1.06 [−1.03, +3.14]. 가중치 기여(v1 − lateroll)는 Aircraft +0.76, CUB −0.11로 방향 다름. RESULTS 버전 표·PROPOSALS H-A30.

###### H-A31 (TrustMask v2 = v1 + 이미지별 토큰 수; 대조 v2r, rand_alloc) — lines 1430, 1432, 1435, 1437, 1439, 1445–1446, 1449, 1451, 1453, 1463–1464
- 등록·제출 (라운드 250, 1463): selectors/trustmask_v2.py. 캐시 teacher 지도의 엔트로피를 배치 안에서 순위 매겨 셋으로 나누고 2/3·1·4/3 K 할당(`allocate` kmin 1, 평균 K); 실제 개수 약 19.7/29/38.3. 이미지 안 선택과 가중은 v1 그대로. 대조군 v2r(같은 코드, 무작위 셋)과 rand_alloc. 두 데이터셋(CUB, Aircraft) × seed 1·2·3로 18 job (id는 PROPOSALS H-A31).
- 판정 규칙: 두 데이터셋 모두 v2 − maskedkd > 0이고 하나 이상에서 CI 하한 > 0이며, v2 − v2r > 0이 두 데이터셋 모두일 때만 채택.
- 결정(1464): (a) v2r를 주 대조로 직접 만듦 — rand_alloc은 이미지 안 토큰을 MaskedKD CLS로 고르고 개수도 0~2K 연속 무작위라 "v2 − rand_alloc"에 이미지 안 규칙 차이 섞임; rand_alloc은 QUEUE가 적었으므로 같은 seed로 냈지만 기록만. (b) v1 CUB 결과 전에 v2 함께 냄(QUEUE 18:40이 v2 이미지 안 선택을 "지금 기준 버전"(=v1 잠정)으로 고정). (c) 집중도 측정은 사람 노트 예시 중 엔트로피(exp(H)와 순위 동일); 상위 질량 방식은 상수가 하나 더 필요해서 뺌. (d) CPU 단위 확인 스크립트 실행 승인 안 남; validate 통과.
- 1454: v2의 2/3·1·4/3 K 셋은 사람이 QUEUE 18:40에서 "가장 단순한 형태"로 직접 정한 값(Waterbirds 결과로 고른 값 아님).
- CUB 기록: 라운드 256 (1451) CUB v2 s1 final_trustmask_v2_k29_s1_1103_095927_e7db = 81.00, 13.3445 GFLOPs/img (같은 seed v1 81.50, maskedkd 81.33). 라운드 257 (1449): final_trustmask_v2_k29_s2_1103_095932_58e7 = 80.33, final_trustmask_v2_k29_s3_1103_095936_ddb7 = 82.17 (s1 81.00, 평균 81.17), 13.3445 GFLOPs/img. harness.compare (CUB, seed 1·2·3): v2 − maskedkd@29 = +0.94 [−1.99, +3.88], v2 − v1@29 = −0.11 [−2.15, +1.93], v2 − rollout@29 = +0.72 [−1.63, +3.08] — 셋 다 불확실. v2r: final_trustmask_v2r_k29_s1_1103_095941_713b = 82.50, final_trustmask_v2r_k29_s2_1103_095946_94d8 = 79.33. 라운드 259 (1445): v2r s3 final_trustmask_v2r_k29_s3_1103_095950_3bf0 = 82.00, 13.3445. harness.compare (CUB): v2 − v2r = −0.11 [−3.27, +3.05], v2r − maskedkd@29 = +1.06 [−1.03, +3.14]. "V2(신호의 효과) 예측은 CUB에서 평균 ≤ 0".
- CUB rand_alloc (라운드 263, 1437): rand_alloc@29 = 80.33/81.33/80.00 (80.56), − maskedkd@29 +0.33 [−3.74, +4.41], − v2r −0.72 [−6.58, +5.14]. 둘 다 불확실(RESULTS).
- Aircraft: 라운드 264 사람이 pending에서 지움(QUEUE 23:30); v2@29 s1·s2는 이미 실행 중(14:14~14:24 UTC 시작)이라 끝까지 둠. 라운드 267 (1430): Aircraft v2@29 s1 = 66.00 (aircraft_final_trustmask_v2_k29_s1_1103_095851_4cd0), s2 = 67.71 (aircraft_final_trustmask_v2_k29_s2_1103_095900_c4a8), 13.35 GFLOPs/img. harness.compare n=2: v2 − maskedkd@29 = +1.29 [−24.13, +26.70], v2 − v1 = −0.43 [−4.06, +3.20].
- 최종 상태: "s3·v2r·rand_alloc은 사람이 지웠으므로 H-A31 Aircraft는 '미실행'이고 판정하지 않는다." (1430, 1435). RESULTS TrustMask 버전 표 v2 줄.
- 1446: CUB v2 − v2r 음수를 보고 v3 설계를 미리 바꾸지 않음(판정 전 결과로 다음 구성요소 고르면 안 됨).

###### H-A32 (신호 2 진단: 가린 teacher 오답 이력, Aircraft) — lines 1441–1442, 1461–1462
- 등록 commit 9c1eb81 (라운드 251). 분석 id: analysis_aircraft_signal2_fixable_1103_101502_53d0.
- 설계: v1@29 Aircraft student의 epoch 25·50 오답 이력이 final 오답을 예측하는지; 평균 K 29 고정, 이력 상위 ⅓에 39·하위 ⅓에 19를 주면 가린 teacher 정확도·충실도가 uniform·무작위 셋보다 오르는지; full teacher가 맞힌 부분집합 따로.
- 판정 (라운드 261, 1441, 등록 규칙 그대로): P1 참 (가린 teacher 오답 이력 지속, Spearman 0.93 [0.91, 0.95]). P2 거짓 (sig2 배분 − uniform의 가린 teacher 정확도 −0.042 [−0.063, −0.021]). P3 거짓 (sig2 − random −0.013 [−0.027, +0.002]). P4·P2b 거짓.
- 해석: "오답은 지속되지만 토큰을 더 줘도 고쳐지지 않는다 → 신호 2로 토큰을 옮기지 않는다(v3 후보에서 뺌)". 같은 대리 지표에서 random·sig1 배분도 고정 K보다 낮음(오목성: 하위 ⅓ 손실 0.276 > 상위 ⅓ 이득 0.150). 대리 지표일 뿐, H-A31(학습) 판정을 대신하지 않음.
- 결정(1462): v3(신호 2 배분 학습) 등록·제출 안 하고 진단만 — H-A31 등록 규칙 "신호 2와 연속 배분은 H-A31 결과를 본 뒤 별도 항목으로만 등록"; QUEUE 17:25 "약점 진단 먼저". 1454: H-A32 CUB 버전은 Aircraft P1 결과 전이라 안 냄.

###### H-A33 (후보 동결 규칙 + Caltech-256 held-out 판정) — lines 1437, 1441–1449, 1451–1452
- 등록 commit fadd7be (라운드 256, 결과 전; 사람 커밋 43870f9 = QUEUE 20:50 "마감 계획 + Caltech-256 held-out" 반영; 라운드 255는 반영 못 했음).
- 규칙: 동결 시각 11/4 02:00 UTC(늦어도 03:00 UTC). 후보 = CUB·Aircraft 둘 다 K=29 final seed 1·2·3이 있는 TrustMask 버전. 채택 기준 통과 버전 있으면 가장 최근 버전; 없으면 min(Aircraft, CUB)(v − maskedkd@29)가 가장 큰 버전을 "미채택 후보". 동결 직후 Caltech에 후보·maskedkd·rollout@29 seed 1·2·3과 CE·Full seed 2·3을 `--priority 5`로. 판정 QUEUE 문구 그대로(평균 > 0 → 같은 방향, CI 하한 > 0 → 확인). 게이트 Full − CE ≤ +1.0이면 참고용. 당시 숫자로는 v1(min +1.06)이 v0보다 앞섬; v2 결과 없음.
- 결정(1452): "가장 좋은 버전" = 두 데이터셋 중 작은 쪽 평균 차이(QUEUE 18:40 범용성 기준에 가장 가깝고 보수적).
- Caltech 게이트: 사람 커밋 d8a30c1 (Caltech-256 teacher val 92.6, student lr 설정), 12:31 UTC 게이트 CE·Full·MaskedKD@98 s1 제출 (1449). 기록: caltech256_final_ce_k0_s1_1103_123120_2db8 = 83.31 (20 epoch, 7.6423 GFLOPs/img) (1447); caltech256_final_full_k196_s1_1103_123120_d6de = 84.35, 42.77 GFLOPs/img → Full − CE = +1.04 (seed 하나, 참고용 조건 +1.0 겨우 넘음) (1443); caltech256_final_maskedkd_k98_s1_1103_123120_9e43 = 83.81, 25.04 GFLOPs/img (1441). 관문식 MaskedKD@98 ≥ Full − 0.5 (83.85)에 0.04 모자람; seed 하나뿐; H-A33 게이트 조건은 seed 2·3 합친 평균으로 봄.
- 결정(1442, 1444): 게이트 0.04 모자람은 기록만, H-A33 규칙(Full − CE 평균 기준) 바꾸지 않음; Full − CE가 +1.0에 가까운 것 보고 규칙 바꾸지 않음.
- 최종: 라운드 264 QUEUE 23:30으로 "동결과 Caltech 제출은 보류한다" (1435). 판정 안 됨.

###### H-A34 (`trustmask_v1m`@29) — lines 1435–1437
- 등록 commit b374883 (라운드 263; PROPOSALS H-A34·35·36, H-A33 후보 집합에 v1m 한 줄 추가). QUEUE 23:15 "동결 전 세 실험" A.
- 내용: MaskedKD 토큰 + v1 cov 가중치, parent maskedkd. CUB·Aircraft seed 1·2·3.
- 결과: QUEUE 23:30(225fd25)에 따라 시작 전 queue/pending에서 지움 → PROPOSALS에 "철회, 판정 안 함" (라운드 264, 1435–1436).

###### H-A35 (v1@20 · maskedkd@20) — lines 1435–1438
- QUEUE 23:15 B. 두 데이터셋 seed 1·2·3. "같다" 기준: v1@20 − maskedkd@29 평균 ≥ −0.5, 확인은 CI 하한 ≥ −0.5.
- 결정(1438): CLI 제출 시 final_refs가 같은 seed의 rollout·tome·grid·center·random·trustfilt@20을 자동으로 붙임(CUB 18 + Aircraft 9 = 27개, 약 30 GPU-시간) → 시작 전 pending에서 지움, maskedkd@20은 남김. 이유: QUEUE B는 12 job, 분석용이라 CLAIM_REFS 불필요, 11:00 동결·Caltech 제출 밀림. ref 없이 make_job 직접 부르는 `python -c`는 승인 거부.
- 결과: 라운드 264 철회, 판정 안 함.

###### H-A36 (`trustmask_v1s`@29) — lines 1435–1437
- QUEUE 23:15 C. v1 가중치를 배치 안에서 randperm. 두 데이터셋.
- 결과: 라운드 264 철회, 판정 안 함. (A·B·C 합계 24 job, id는 PROPOSALS)

###### H-A37 (게이트 1, Waterbirds final, P1/P2) — lines 1361, 1363, 1374–1375, 1378–1382, 1385–1389, 1392–1393, 1396–1397, 1401–1402, 1406–1407
- 사전 등록: PROPOSALS "세 게이트" 절에 H-A37(게이트 1), H-A38(게이트 3), H-A39(게이트 2)를 QUEUE 규칙 그대로; 제출 전 커밋 12c8069 (라운드 277, 1406).
- 예측: P1 v1 > teacher_topk (v1 − teacher_topk), P2 v1 − maskedkd. 해석 틀: P1 거짓이면 "뻔한 수정도 된다, 노벨티 없음".
- 등록 문구는 "test WGA"였으나 판정은 val WGA(test_eval은 사람 전용) — PROPOSALS에 적음 (1380).
- run (priority 9): waterbirds_final_trustmask_v1_k29_s1_1103_170855_2e3c, ..._s2_1103_170951_279c, ..._s3_1103_170956_fdca, waterbirds_final_teacher_topk_k29_s1_1103_170914_f015, ..._s2_1103_170918_4535, ..._s3_1103_170923_d12a, waterbirds_final_maskedkd_k29_s2_1103_170931_92bd, ..._s3_1103_170935_907a, waterbirds_final_rollout_k29_s2_1103_170940_2b72, ..._s3_1103_170944_dd2c. 기존 maskedkd@29 s1·rollout@29 s1(10/31), Full s1·2·3, K=12 기준선(10/30) 재사용.
- 중간(라운드 278, 1401): v1 s1 WGA 61.65 / acc 90.24; teacher_topk s1 64.66 / 89.74, s2 63.91 / 89.49, s3 64.66 / 89.91; 기존 s1 maskedkd@29 37.59, rollout@29 63.16. s1 짝: v1 − teacher_topk −3.0, v1 − maskedkd +24.1, v1 − rollout −1.5 (방향만); P1은 s1에서 반대 방향. GFLOPs/img: v1@29 13.35 (teacher 5.36, selector 0.43, 캐시 상각 0.36, student 7.55) (1402).
- 라운드 279 (1396): maskedkd s2 37.59 / 87.66, s3 40.60 / 88.32 (12.99 GFLOPs/img, selector 0). maskedkd 37.59/37.59/40.60 (평균 38.59), teacher_topk 64.66/63.91/64.66 (64.41). 기록: teacher_topk − maskedkd 짝 평균 +25.8.
- 라운드 280 (1392): rollout s2 59.40 / 88.82, s3 63.91 / 89.99 (12.99 GFLOPs/img, selector 0.17). rollout@29 = 63.16/59.40/63.91 (평균 62.16). 기록: teacher_topk − rollout 짝 평균 +2.25, rollout − maskedkd 짝 평균 +23.6.
- 판정 (라운드 281, 1386–1387; val WGA, 같은 seed 짝, 95% t CI df 2, 손 계산; acc는 harness.compare): v1 s2 WGA 60.90 / acc 90.24, s3 64.66 / 91.33 (13.35 GFLOPs/img). **P1 v1 − teacher_topk = −2.01 [−6.32, +2.31] → 불성립 → "뻔한 수정도 된다, 노벨티 없음".** **P2 v1 − maskedkd = +23.81 [+22.73, +24.88] → 성립.** 기록: v1 − rollout +0.25 [−3.65, +4.14] → "처방은 rollout이지 신뢰 가중치가 아니다". acc: v1 − maskedkd +2.86 [+2.27, +3.46], v1 − teacher_topk +0.89 [−0.29, +2.07], v1 − rollout +1.03 [−0.47, +2.53]. RESULTS.md "final" 절 첫 줄.
- 정정 (라운드 282, 1379): P2 CI 상한 +24.88 → [+22.73, +24.89] (판정 불변). 짝 차이 +24.06/+23.31/+24.06, se 0.25, 4.303×0.25 = 1.076. P1 [−6.32, +2.31], v1 − rollout [−3.65, +4.14] 재계산 맞음.
- 감사: P2 FAIL, P1 NEEDS-MORE ×2 (5절). P1 문구 정정: "CI는 동등도 teacher_topk 우위도 보이지 않는다, 'v1 우위 없음'만 지지됨" (1374).
- K=12 기록용 (priority 7; 판정 아님): teacher_topk@12 s1 waterbirds_final_teacher_topk_k12_s1_1103_171046_0a7d WGA 57.14 / acc 88.74 (10.44 GFLOPs/img) (1376); s2 waterbirds_final_teacher_topk_k12_s2_1103_171051_3651 WGA 54.89 / acc 88.41, s3 waterbirds_final_teacher_topk_k12_s3_1103_171055_5959 WGA 60.90 / acc 89.24 → 평균 WGA 57.64 (10.44) (1369). v1@12: waterbirds_final_trustmask_v1_k12_s1_1103_171059_cd8d 39.85, ..._s2_1103_171104_150e 48.87, ..._s3_1103_171109_331a 45.86 (평균 WGA 44.86, 10.43 GFLOPs/img). 짝 WGA: v1 − teacher_topk −12.78 [−27.60, +2.03], v1 − maskedkd +22.55 [+14.00, +31.10], v1 − rollout −6.02 [−18.95, +6.92]. RESULTS.md (1363).
- 결정(1389): P1 거짓이므로 남은 K=12·trustfilt job은 기록용으로만, v1을 고치거나 seed 더하지 않음.

###### H-A38 (게이트 3, "고리": online maskedkd vs frozen) — lines 1372–1373, 1375, 1383, 1390, 1393, 1406–1407
- 등록: 12c8069 (세 게이트). run (priority 8): waterbirds_final_maskedkd_frozen_k29_s1_1103_171021_f885, ..._s2_1103_171026_2b13, ..._s3_1103_171031_b65e.
- 중간(라운드 282, 1383): frozen s1 WGA 58.65 / acc 89.24, s2 61.65 / 88.49. 총 15.36 GFLOPs/img (selector 2.36 = step-0 스냅샷 forward). online − frozen 짝: s1 −21.06, s2 −24.06. s3 epoch 40(중간 val WGA 44.36). (라운드 280, 1393: frozen s1 epoch 15, val WGA 57.1 중간값)
- 판정 (라운드 283, 1372–1373): s3 waterbirds_final_maskedkd_frozen_k29_s3_1103_171031_b65e WGA 63.91 / acc 89.66. **online maskedkd − frozen = −22.81 [−26.69, −18.93] → CI 상한 < 0 → "고리" 성립.** 기록: frozen − rollout −0.75 [−9.30, +7.80] (불확실). acc: online − frozen −1.39 [−2.85, +0.07]. frozen 비용 15.36 vs 12.99 GFLOPs/img (같은 비용 비교 아님, 메커니즘 시험). RESULTS.md·PROPOSALS H-A38.
- 감사: 감사 요청에 넣지 않음 — 주 지표 WGA 단독이라 P2와 같은 이유로 FAIL 예상 (1375).

###### H-A39 (게이트 2, cub_lt) — lines 1361–1362, 1367, 1404, 1406, 1409
- 등록 12c8069. 18 job 예정, priority 4.
- 미제출: `.venv/bin/python -m harness.prepare_data --datasets cub_lt`가 무인 모드 권한에서 거부(1회); data/cub_lt 없음 → "18 job을 내면 실패" (1409). 이후 매 라운드 "data/cub_lt 여전히 없음 → STUCK 그대로(재시도·재요청 안 함)". 판정 없음.

###### TrustMask v0 = trustfilt (method) — lines 1361, 1364–1365, 1407–1408, 1432, 1437, 1439, 1454, 1465, 1467, 1469
- 정의: H-C14 출처 필터 폭 1.5K (1454: "Aircraft·CUB 결과로 따로 정당화되지 않았다. 그래서 이후 버전에서는 필터를 쓰지 않는다(v1 이후는 이미 쓰지 않음)"). parent lateroll (1408: "lateroll@29·@12(trustfilt의 parent)").
- Aircraft: H-A25 (위). K=12: trustfilt@12 = 64.86/64.57/62.29 (63.90) (H-A29 T3).
- CUB: parent run final_trustfilt_k29_s1_1103_095835_0073 = 80.67, final_trustfilt_k29_s2_1103_095842_42fd = 80.83; v1 − trustfilt@29 = +0.39 [−0.57, +1.35] (H-A30).
- Waterbirds final (priority 6, 기록용): trustfilt@29 s1·2·3 (…171121_24be, …171126_b33d, …171130_db65), trustfilt@12 s1·2·3 (…171135_cb3a, …171139_aea5, …171144_fdb5). 라운드 284(1364): waterbirds_final_trustfilt_k29_s1_1103_171121_24be WGA 72.18 / acc 91.49 — seed 1에서 rollout(63.16)·v1(61.65)·teacher_topk(64.66)보다 높음(방향만). 1361: "v0@29가 다른 방법보다 높게 나왔지만 등록상 기록이므로 v0에 seed·K·lateroll 대조군을 더하지 않는다". 사람 판단 요청: v0 결과가 게이트 1 해석("teacher가 고르면 더 나쁘다")과 어긋나니 해석 틀을 볼 것. 필터 몫을 나누는 lateroll@29 Waterbirds는 사람이 정할 일.
- H-A33 동결 비교: v1(min +1.06)이 v0보다 앞섬 (1451).

###### TrustMask v1 (method) — 위 H-A28 (Aircraft K=29), H-A29 (Aircraft K=12), H-A30 (CUB), H-A37 (Waterbirds). 상태: Aircraft 후 "잠정 기준"(1465) → QUEUE 18:40 기준 CUB 결과 없어 "아직 채택 아님"(1463) → H-A30 후 "채택 아님, 잠정 기준 유지"(1453) → Waterbirds P1 불성립 "노벨티 없음"(1387).

###### TrustMask v2 / v2r (method) — 위 H-A31. selectors/trustmask_v2.py; v2r = 같은 코드, 무작위 셋.

###### TrustMask v3 (후보, 미등록) — lines 1440, 1442, 1444, 1446, 1449, 1451, 1456, 1458, 1460–1463, 1465
- 1465: 다음 약점 후보는 H-A27 엔트로피 신호(ρ +0.68)를 v1 가중에 더하는 v2 (R4 뒤 등록) — 이것이 결국 H-A31 v2(엔트로피 기반 토큰 수)로.
- 1463: 그다음은 신호 2(teacher_ok 이력) 연속 배분, H-A31 본 뒤 별도 등록.
- 1449/1451: v3 등록 여부는 "두 데이터셋 6 job이 동결 전에 끝날 수 있을 때만".
- 1442: H-A32 결과로 신호 2 배분 v3는 근거 없어 등록 안 함. 다른 v3 후보는 H-A31 판정 뒤 (라운드 251 결정).
- 1454: 앞으로 v3 등은 노트의 수치를 가져오지 않고 비율·순위만.
- 결과: 등록되지 않음.

###### trustmask_v1m, trustmask_v1s — H-A34, H-A36 참고 (철회).

###### ent_weight@29 (비해석 갈래, Aircraft) — H-A28 R4 참고: 66.86/67.71/64.86 (66.48).

###### rand_alloc (하네스 대조) — H-A31: CUB 80.33/81.33/80.00 (80.56); Aircraft는 사람이 지워 미실행.

###### maskedkd_frozen (H-A38 메커니즘 시험) — 위 H-A38.

###### teacher_topk (기준선) — Aircraft H-A25 (65.48); Waterbirds H-A37 (K=29 64.41, K=12 57.64).

###### 언급만 된 id (이 범위에서 판정 없음)
- H-C22 (1467): H-A27 결과가 "해석 신호가 학습 상태 신호보다 약하다는 H-C22와 같은 모양".
- H-C14 (1454): trustfilt 필터 폭 1.5K의 출처.
- H-C2b (1483): analysis_cub_rollout_depth_1031_100143_a4b6 (H-C2b) 출력이 감사 묶음에서 53003자 잘림.
- H-A4·H-A5 (1494): "Aircraft K=12 seed 2·3·rollout@49는 H-A4·H-A5가 '더하지 않는다'고 적어 내지 않았다" (라운드 235; 이후 라운드 239·243에 H-A22·H-A24로 결국 냄).
- Codex IDEA 1·2 (1494): 새 선택기라 QUEUE 08:50 금지로 내지 않음.
- analysis_cub_lateroll_decomp_1101_070348_b793 (1483): 감사 묶음에서 21270자 잘림.

---------------------------------------------------------------------
##### 2. SETTINGS / PIVOTS

- 라운드 234 (1495): QUEUE 08:50의 1·3번 끝, 2번(감사) STUCK, 4번(Aircraft lateroll) 감사 PASS 전이라 막힘. 사람 판단 요청: 감사 묶음 잘림 STUCK(라운드 185), 비용 단위(GFLOPs만 vs 시간 비율, 라운드 222), 감사 막힌 동안 GPU 용도.
- 라운드 236 (1491): report.py final 허용 오차 0.36 → 0.25 %p (Primary metric에서 lateroll 최소 K 29 → 49). 사람 판단 요청 (4): CUB final을 주 판정 무대로 계속 쓸지.
- 라운드 237–238 (1489, 1487): CUB final의 KD 이득 측정 한계(H-A19) vs Aircraft 측정력(H-A21) → "데이터셋 변경은 사람 결정으로 남긴다"(1490). 이후 실제 작업 무대가 Aircraft final로 이동(H-A20, H-A22~H-A29).
- 라운드 238 (1487): QUEUE 11:50 (감사 STUCK 풀고 lateroll@29 재감사), QUEUE 12:10 (H-A20 Aircraft lateroll@29 final).
- 라운드 245 (1473): 사람 커밋 a5e2e91 + QUEUE 16:10 → stage2_rule kd_only, 감사 묶음 한도 400k로 상향.
- 라운드 246 (1471): H-A20로 rollout 대비 lateroll 주장 범위를 CUB로 축소("CUB 특화").
- 라운드 247 (1469): QUEUE 16:50(f4ef803) "TrustMask 강화", Aircraft `stage2_explore` → 방향 전환: lateroll 방향 닫힘(1434), TrustMask(v0=trustfilt → v1...) 강화 루프 시작. 할 일 1~5(노벨티 표, 기준 재현, 진단, 강화 시도, 아침 요약).
- 라운드 248 (1467): QUEUE 17:25 절차(약점 진단 → 구성요소 하나 → 같은 seed 짝 비교). RESULTS에 "TrustMask 버전" 표 신설.
- 라운드 249 (1465–1466): QUEUE 17:15 "MaskedKD가 무너지는 낮은 K" → K=12 먼저(H-A29).
- 라운드 250 (1463): 사람 커밋 2756ce1, ebb41bd + QUEUE 18:40 "범용성 채택 기준"(두 데이터셋) + "이미지별 토큰 수는 사람 노트 방식 그대로", `Feedback.teacher_ok` 추가 → CUB를 두 번째 데이터셋으로 추가(H-A30, H-A31).
- 라운드 255 (1453–1454): QUEUE 20:20 "Waterbirds 한정 방식 금지" 점검; v0 필터 폭 1.5K(H-C14 출처)는 이후 버전에서 쓰지 않음; v3 등은 노트 수치 대신 비율·순위만.
- 라운드 256 (1451): QUEUE 20:50(43870f9) "마감 계획 + Caltech-256 held-out" → H-A33 동결 규칙(동결 11/4 02:00 UTC). Caltech 데이터 stage2_boot 다운로드, teacher 미세조정 약 1시간.
- 라운드 257 (1449): 사람 커밋 d8a30c1 Caltech-256 teacher(val 92.6)·student lr; Caltech 게이트 20 epoch.
- 라운드 263 (1437): QUEUE 23:15 "동결 전 세 실험"(H-A34~36), 23:30 "Waterbirds 폐기"(이력 한 줄만, 하네스가 제출 거부).
- 라운드 264 (1435): QUEUE 23:30 "일시 정지"(225fd25) — 새 job·새 등록 금지, 실행 중인 것은 끝까지, 할 일은 기록과 PROGRESS 갱신뿐; 동결·Caltech 제출 보류.
- 라운드 277 (1405): QUEUE 11-04 01:40 KST (사람 커밋 f633170) "새 연구 틀과 세 게이트" → 정지 해제, Waterbirds final로 복귀, 주 지표 val WGA (게이트 판정), 새 선택기 금지, 스냅샷 분석은 "GPU가 빈 뒤". (주: 23:30에 "Waterbirds 폐기"였는데 01:40에 Waterbirds 세 게이트로 돌아옴.)
- 라운드 282 (1380): H-A37 등록은 "test WGA"였으나 판정은 val WGA (test_eval 사람 전용).
- 라운드 282 (1382): 주 지표 충돌: AUDIT_PROMPT(잠금) "Worst-group accuracy is a diagnostic: a claim built on it alone is not a claim about this research question" vs QUEUE 01:40 새 질문(주 지표 WGA).
- 에폭: Aircraft final 100 epoch (1473, 1477), CUB 100 epoch (1463), Caltech 20 epoch (1447).
- 비용 측정 메모: ToMe@12 teacher 비용 약 1.9 GFLOPs 더 큼(1499); tome@12 비용 x2.69(1478); frozen 15.36 vs 12.99 (같은 비용 아님) (1373).

---------------------------------------------------------------------
##### 3. HUMAN INTERVENTIONS (QUEUE entries, human commits)

- QUEUE 08:50 (참조 1471–1500): 새 selector 탐색 금지; 할 일 1~4 (1·3 끝, 2=감사, 4=Aircraft lateroll).
- QUEUE 14:30 (참조 1434, 1474, 1483–1484, 1491–1500): "이번에도 묶음 구성 때문에 막히면 다시 내지 말고 무엇이 빠졌는지 적어라" — 감사 재제출 금지.
- QUEUE 11-01 보충 (1468): "결과를 보고 신호를 고르지 마라".
- 사람 커밋 3e6a774 (묶음 순서 수정), dd2ba98, 4aa3817 (STAGE2_PREAUDIT) + QUEUE 11-03 11:50·12:10 (라운드 238, 1487): 11:50 = 감사 STUCK 풀고 lateroll@29 재감사; 12:10 = H-A20 Aircraft lateroll@29.
- QUEUE 12:10 (1472): "결과를 보고 K·seed를 더하지 않는다".
- 사람 커밋 a5e2e91 + QUEUE 16:10 (라운드 245, 1473): `submit.stage2_rule`이 `kd_only` 관문 사용; 감사 묶음 한도 400k로 상향. 라운드 238 (2) 관문과 라운드 240 묶음 잘림에 대한 답.
- QUEUE 16:50 (f4ef803, 라운드 247, 1469): TrustMask 강화, Aircraft `stage2_explore`; lateroll 방향 닫음 (1434).
- QUEUE 17:15 (1465–1466): 낮은 K(MaskedKD 무너짐) 지정.
- QUEUE 17:25 (1467, 1462): 약점 진단 → 구성요소 하나 → 같은 seed 짝 비교; "약점 진단 먼저".
- 사람 커밋 2756ce1, ebb41bd + QUEUE 18:40 두 절 (라운드 250, 1463): "범용성 채택 기준", "이미지별 토큰 수는 사람 노트 방식 그대로" (v2의 2/3·1·4/3 K를 "가장 단순한 형태"로 지정, 1454), `Feedback.teacher_ok` 추가.
- QUEUE 20:20 (라운드 255, 1453): "Waterbirds 한정 방식 금지".
- 사람 커밋 43870f9 = QUEUE 20:50 "마감 계획 + Caltech-256 held-out" (라운드 256 반영, 1451).
- 사람 커밋 d8a30c1 (라운드 257, 1449): Caltech-256 teacher(val 92.6)와 student lr 설정.
- QUEUE 23:15 (라운드 263, 1437): "동결 전 세 실험" A/B/C (H-A34/35/36).
- QUEUE 23:30 (225fd25; 14:25 UTC 도착, 1435): "Waterbirds 폐기"(1437, 이력 한 줄만, 하네스 제출 거부) / "일시 정지": 새 job·새 등록 금지, 23:15 A·B·C는 등록했더라도 제출하지 않음, 실행 중인 것은 끝까지, 할 일은 기록·PROGRESS 갱신뿐. 사람이 Aircraft pending(H-A31 s3·v2r·rand_alloc 등)을 지움; tome@12 s3, trustfilt@12 s2, v2@29 s1·s2는 이미 실행 중(14:14~14:24 UTC).
- QUEUE 11-04 01:40 KST (사람 커밋 f633170, 라운드 277, 1405): "새 연구 틀과 세 게이트" — 정지 해제; 게이트별 job 목록 정함; 새 선택기 금지; 스냅샷 분석은 GPU가 빈 뒤; "결과를 보고 seed·K·방법을 더하지 않는다"(1361).
- 사람에게 요청된(미해결) 조치들: 감사 묶음 test_eval 증거(evidence.py), 비용 단위(라운드 222), CUB final 무대(라운드 236), rebase 마무리, 정지 해제/새 계획, 라운드 프롬프트의 GPU 유휴 문구 제거, cub_lt 준비/명령 허용(1409), AUDIT_PROMPT 주 지표 문장 수정 또는 P2 감사 제외(1382), v0 결과 vs 게이트 1 해석 틀 검토 및 lateroll@29 Waterbirds 결정(1361).

---------------------------------------------------------------------
##### 4. INFRA / HARNESS PROBLEMS

- 감사 묶음 잘림 (라운드 240, 1483): agent/logs/audit_20261103_024203.log (210k자)에서 analysis_cub_lateroll_decomp_1101_070348_b793 출력 21270자 잘림(2968행), analysis_cub_rollout_depth_1031_100143_a4b6 (H-C2b) 53003자 잘림(4064행), PROPOSALS·ideas·past locks 근처 4곳(73116·46626·42633·17731자 잘림, 4254·4584·4738·4946행). 분석 출력 JSON 큼(rollout_depth 약 55k자) → 3e6a774 순서 변경 뒤에도 절별 한도에 걸림. → 사람이 a5e2e91로 한도 400k 상향(1473).
- 감사 묶음 test_eval 증거 누락 (1434, 06:59): harness/evidence.py 잠금 파일이라 연구자가 못 고침; (a) harness/test_eval.py 원본 발췌(출력 경로 `final/test_<timestamp>.json`), (b) `ls final`(디렉터리 없음), (c) `git log --all -- final`(0개) 누락.
- 감사 묶음 P1 run별 selector_sha 잘림 (라운드 282, 1378).
- 감사 기준 충돌: AUDIT_PROMPT(잠금) WGA 진단용 문장 vs 새 QUEUE 주 지표 WGA (1382, 1375).
- stage2 관문 (라운드 238, 1487): submit.py stage2_rule이 kd_only=True 없이 gate 호출 → H-A20 세 job 거절 (MaskedKD@98 67.43 vs Full 68.05 FAIL). 라운드 239–244 막힘. a5e2e91로 해결 (1473).
- 라운드 237 요약의 "사람 커밋·QUEUE 변경 없음"이 시점 차이로 틀림 (1487); 라운드 239 요약의 "감사 답 없음"이 틀림(02:43에 이미 답 있었음) (1483); 라운드 255가 사람 커밋 43870f9를 반영 못 함 (1451); 라운드 253 epoch 오독("epoch 89" → 실제 75) (1455).
- 승인 거부: `python -c` (손 계산으로 대체, 1479); ref 없이 make_job 직접 부르는 `python -c` (1438); CPU 단위 확인 스크립트 실행 승인 안 남 (1464); `.venv/bin/python -m harness.prepare_data --datasets cub_lt` 무인 모드 권한 거부 (1409).
- data/cub_lt 없음 → 게이트 2(H-A39) STUCK (1409, 1404, 1367, 1362, 1361 앞).
- final_refs 자동 부착: H-A35 v1@20 제출 시 27 job(약 30 GPU-시간) 자동 부착 → pending에서 삭제 (1438); 세 게이트 제출 시 tome·grid·center·random@29, lateroll@29·@12, priority 3 trustfilt 자동 부착 → 삭제 (1408). H-A29에서 trustfilt@12 3개·tome@12 s2·s3 부착 (1465). H-A30에서 parent trustfilt@29 CUB 3개 부착 (1463).
- 정지 직전 경쟁: QUEUE 23:30이 14:25 UTC 도착, 라운드 263이 14:27 UTC에 24 job 제출 → 라운드 264에 삭제 (1435).
- git rebase STUCK (1411; 해소 라운드 277): 루프의 `git pull --rebase --autostash`(라운드 263 뒤)가 225fd25 위에서 충돌로 멈춤("interactive rebase in progress; onto 225fd25", 마지막 pick 14bce17 round 7 autosave). 충돌 파일 queue/running/ json 4개: aircraft_final_tome_k12_s3_1103_093025_0e5e, aircraft_final_trustfilt_k12_s2_1103_093020_1091, aircraft_final_trustmask_v2_k29_s1_1103_095851_4cd0, aircraft_final_trustmask_v2_k29_s2_1103_095900_c4a8 (사람 커밋은 pending에서 지웠고 로컬 스케줄러는 14:14~14:24 UTC에 running으로 옮김). 루프 다음 pull 못 함 → 새 QUEUE 못 들어옴. 라운드 264 커밋 "unmerged files"로 실패. PROGRESS·PROPOSALS 변경과 pending 24개 삭제는 작업 트리에만. 라운드 265: 충돌 풀림, "No commands remaining, editing a commit"; 커밋은 detached HEAD(d25d04e 위)에 쌓이고 branch main 갱신 안 됨. 연구자는 rebase 금지(memory). 라운드 266 (1433): trustfilt s2 queue/running→done 이동 파일은 충돌 파일이라 add/rm 안 하고 metrics.json만 커밋. 라운드 268–271 원격 확인: FETCH_HEAD = HEAD = 32913e7 (round 11 autosave) (1428), f58ff69 (round 12) (1426), cf980bd (round 13) (1424), fffaad9 (round 14) (1422). 라운드 277: git status 정상(branch main, origin/main과 같음) → 해소 (1405).
- GPU 유휴 (정지 기간): 라운드 267–276 GPU 0% (84 MiB), 실행·대기 0. 라운드 프롬프트가 "GPU가 30/36/42/48/54/60/65/71/77/83분째 놀고 있으니 반드시 작업이나 분석을 큐에 넣어라" (1431 30분, 1429 36, 1427 42, 1425 48, 1423 54, 1421 60, 1419 65, 1417 71, 1415 77, 1413 83) → 매번 QUEUE 23:30 우선으로 거부. 사람 요청: 정지 중 GPU 유휴 문구 빼 달라.
- 정지 전 GPU 유휴: 라운드 235 (30분+, 1493), 237 (30분+, 1489), 238 (40분+, 1487), 239 (50분+, 1485), 241 (30분+, 1481), 243 (30분+, 1477), 246–247 job 0 (1471, 1472).
- 스케줄러: 라운드 252 회수 대기 프로세스 1개(memory: sched-zombie-slots), 손대지 않음 (1460). 라운드 257: nvidia-smi에 GPU 하나만 보이지만 좀비 없음 (1450). 라운드 260, 262: 좀비 없음.
- 우선순위: CUB final은 FINAL_PRIORITY(3)라 Aircraft(−10)보다 먼저 돔; 하네스 규칙이라 바꾸지 않음 (1437–1438).
- 처리 시간 추정: Aircraft run 4 동시 약 1시간(v1@29: 08:38 제출 → 09:36 끝) (1449); CUB rand_alloc epoch당 약 43초 (1443); Aircraft trustfilt epoch당 약 24초 (1469); Waterbirds final 1 run 약 19분(10/31 maskedkd 1147 s) (1410), 4 동시 약 29분(v1 s1 1724 s) (1403).

---------------------------------------------------------------------
##### 5. AUDIT EVENTS

- 라운드 185 이후 감사 STUCK (묶음 잘림) — 라운드 232–237 "감사 STUCK 그대로", "새 감사(마지막 12:32)" (1489–1500).
- 라운드 238 (1487–1488): QUEUE 11:50에 따라 STUCK 풀고 lateroll@29 감사 재요청(agent/AUDIT_REQUEST.md; 주장·run은 12:32 요청과 같음; caveat에 허용 오차 0.25 → 최소 K 49와 H-C33·H-A19 추가).
- 02:43 (라운드 240에 발견, 1483): NEEDS-MORE (AUDIT.md 끝, agent/logs/audit_20261103_024203.log.final). 숫자 비교 지지, 과거 잠금 6개 모두 MATCH, 하지만 "locked-file diff, H-C2b outputs, all-runs table remain truncated" → 무결성·근거·탐색 확인 못 함. 추가 요구: (a) harness.test_eval 미사용 증거, (b) caveat 수정 (+0.94, "+0.50"은 오류), (c) 노벨티 약함(인정). → 다시 내지 않고 STUCK 복귀. 사람 조치 요청(묶음).
- 라운드 245 (1473): 한도 400k 상향 → STUCK 지우고 lateroll@29 감사 재요청(caveat +0.94, test_eval 미사용 증거: `final/` 디렉터리 없음, `git log --all -- final` 0개).
- 06:59 (라운드 246, 1471, 1434): NEEDS-MORE (agent/logs/audit_20261103_065927.log.final). 숫자·설정·과거 잠금 모두 지지; "test_eval 미사용은 AUDIT_REQUEST의 주장일 뿐, 독립 수집 증거에 없다". 묶음 구성 문제, 결과 문제 아님. QUEUE 14:30대로 재제출 안 함 → STUCK (사람이 evidence.py에 test_eval 미사용 확인 넣어야 풀림). 라운드 247 QUEUE 16:50이 lateroll 방향 닫아 이 감사는 막는 일 없음.
- 라운드 247–276: "감사된 결과는 아직 없다" (매 라운드).
- 라운드 281 (1388): 감사 요청 agent/AUDIT_REQUEST.md (H-A37 P2 주장 + P1 음성 결과, run 9개).
- 11-03 18:49 (라운드 282, 1378): **P2 FAIL** (이유 둘: CI 상한 반올림 오류 +24.88 → 바른 값 +24.89; "WGA 단독은 이 연구 질문(FLOPs 효율)의 주장이 아니다"). **P1 NEEDS-MORE** (묶음에 run별 selector_sha가 잘림). → 1379 정정, 1381 P1만 재요청(run 6개, run별 selector_sha 표 — metrics.json과 queue/done sha 같음을 Grep으로 확인). 1382: P2는 재제출 안 함, "감사 전" 상태로 둠; 사람 조치 요청.
- 11-03 18:56 (라운드 283, 1374): P1 NEEDS-MORE — "CI는 동등도 teacher_topk 우위도 보이지 않는다, 'v1 우위 없음'만 지지됨". RESULTS.md H-A37 문구 정정, P1만 고친 문구로 재요청.
- 1375: H-A38 게이트 3은 감사 요청에 넣지 않음 (P2와 같은 이유 FAIL 예상).
- 19:15 (라운드 284, 1368): P1 다시 NEEDS-MORE → STUCK. 숫자·설정·해석 문구는 감사자가 지지("support the stated arithmetic and cautious interpretation").

---------------------------------------------------------------------
##### 6. UNFINISHED (pending / not judged)

- H-A39 (게이트 2, cub_lt): 미제출, data/cub_lt 없음, STUCK (1409, 1362).
- H-A31 Aircraft: "미실행", 판정하지 않음 (v2 s1·s2만, n=2) (1430). H-A31 전체 판정 미완 (CUB 부분만 기록).
- H-A33: 동결·Caltech 제출 보류 (1435); Caltech 게이트 seed 1만(MaskedKD@98 0.04 부족), seed 2·3 없음.
- H-A34, H-A35, H-A36: 철회, 판정 안 함 (1435).
- TrustMask v3: 등록 안 됨.
- H-A37 P1·P2 감사: P2 FAIL 후 미재제출("감사 전"), P1 NEEDS-MORE STUCK (1368, 1382).
- H-A38: 감사 미요청 (1375).
- lateroll@29 CUB 감사: NEEDS-MORE STUCK (1434).
- Waterbirds 기록용 job (라운드 285 시점 1365): 실행 4개(trustfilt@29 s2·s3, @12 s1·s2), 대기 1개(trustfilt@12 s3), 남은 5 job ≈ 1시간. trustfilt@29 s2·s3 epoch 18 근처 (1364).
- QUEUE 01:40 스냅샷 분석: "GPU가 빈 뒤" — 아직 안 냄 (1366, 1371, 1377).
- 09:00 KST(00:00 UTC) 아침 요약: 작성 예정으로 반복 언급 (1366, 1371, 1377, 1390, 1398 등); 라운드 249 "아직 쓰지 않았다" (1465).
- lateroll@29 Waterbirds (필터 몫 나누기): 사람 결정으로 남김 (1361).
- 사람 판단 요청 미해결: 비용 단위(라운드 222), CUB final 무대(라운드 236), 감사 막힌 동안 GPU 용도.
- H-A32 CUB 버전: 내지 않음 (1454).
- H-A29 K=49: 내지 않음 (1440).

---------------------------------------------------------------------
##### 7. POSITIVE OR NEUTRAL findings

- H-A38 (Waterbirds): online maskedkd − frozen = −22.81 [−26.69, −18.93] → "고리" 성립 (CI 상한 < 0) (1373). (같은 비용 아님: 15.36 vs 12.99)
- H-A37 P2 (Waterbirds): v1 − maskedkd = +23.81 [+22.73, +24.89(정정)] 성립 (1387, 1379) — 그러나 감사 P2 FAIL (WGA 단독은 연구 질문 주장 아님). acc v1 − maskedkd +2.86 [+2.27, +3.46]. teacher_topk − maskedkd +25.8, rollout − maskedkd +23.6 (기록).
- Waterbirds v0(trustfilt)@29 s1 WGA 72.18로 다른 방법보다 높음(방향만, seed 1) (1364).
- Waterbirds K=12: v1 − maskedkd +22.55 [+14.00, +31.10] (기록, 판정 아님) (1363).
- H-A21: Aircraft Full − CE +1.62 [+0.29, +3.05] (KD 이득 측정 가능), R4 KL −0.13~−0.16 (1487).
- H-A19: KL(T‖S) Full이 CE보다 0.13 낮음(약 23%), 세 seed CI 0 밖 (분포 수준 전달 뚜렷) (1489).
- H-A23: rollout@29 − random@29 +3.19 [+1.59, +4.79]; maskedkd@29 − random@29 +2.05 [+1.15, +2.94] (1479).
- H-A24: rollout@49 − random +2.62 [+1.19, +4.05] (1475).
- H-A29 T4: v1@12 − random@12 +1.00 [+0.65, +1.35] (CI 0 밖) (1439).
- H-A32 P1: 오답 이력 지속 Spearman 0.93 [0.91, 0.95] (1441).
- H-A27 P1 (cov ρ −0.18 [−0.25, −0.10]), P3 참 (1467).
- 중립/불확실 방향 일치: v1 − maskedkd Aircraft +1.76 [−2.50, +6.03], CUB +1.06 [−1.03, +3.14] (1453); v2 CUB − maskedkd +0.94 [−1.99, +3.88] (1449); lateroll Aircraft − maskedkd +1.00 [−3.97, +5.97] (1471); H-C32 E2/E3 불확실 (1495).
- 노벨티 표: 본질적으로 같은 방법은 못 찾음 (1469).
- Caltech 게이트 Full − CE = +1.04 (seed 1) (1443).

(Negative highlights for reference: H-A37 P1 불성립 "노벨티 없음" (1387); H-A22 K=12 KD < CE (1483); H-A29 T2 v1@12 < CE (1439); H-A20 lateroll Aircraft ≤ rollout "CUB 특화" (1471); H-A26 gap 방향 닫음 (1469); H-A32 P2·P3 거짓 (1441); H-A25 trustfilt 이득 rollout 대비 안 보임 (1467); H-A30 v1 채택 아님 (1453); H-C33 C1 CUB KD 이득 불확실 (1491).)

### 부록 C-B (PROGRESS 641–1360)

#### notes_B — PROGRESS.md lines 641-1360 (inclusive), fully read
Source: /Users/choejihu/R2E/Loop-Research-for-MaskedKD/PROGRESS.md
Time span covered: round 286 (Nov 3, 20:25 UTC) → round 391 (Nov 4, 17:50 UTC). The file is newest-first, so line 641 = R391 and line 1360 = R286.
All times are UTC as written in PROGRESS. KST = UTC+9; QUEUE entries are referred to by KST time (e.g. "QUEUE 09:15" = 11-04 09:15 KST = 11-04 00:15 UTC).
Notation: "[a, b]" = 95% CI as written. "WGA / acc / GFLOPs" = val_wga_last / clean acc / total GFLOPs per img. On cub_lt, the "tail" metric is stored in val_wga_last.
Conventions used in PROGRESS: paired same-seed diffs, hand-computed t CI with df 2 (training runs); analyses use image bootstrap unless noted. v0 = `trustfilt` (TrustMask filter = teacher region + lateroll); v1 = `trustmask_v1` (blocks 6..11 rollout + coverage KD weight). The global "첫 줄 STUCK" (first line of PROGRESS, outside this range, seen via grep only) says: gate-1 P1 audit re-requested in R304 after the 064cef4 bundle fix, AUDIT.md (00:06 UTC) again NEEDS-MORE ×3, REASON doesn't say what is missing, apparent conflict between AUDIT_PROMPT (mean accuracy as main metric) and the WGA audit criterion in QUEUE 08:50, so no re-request until the human aligns AUDIT_PROMPT.

---------------------------------------------------------------------
##### 1. HYPOTHESES / METHODS (in id order)
---------------------------------------------------------------------

###### GATE 1 = H-A37 (Waterbirds final K=29, val WGA). Final verdict restated in the 09:00 KST morning summary (R305, 00:15 UTC), L1278-1279
- 3 seeds, judged once. P1: v1 − teacher_topk −2.01 [−6.32, +2.31] → **불성립** ("v1의 우위가 보이지 않음, 차이는 불확실"). P2: v1 − maskedkd +23.81 [+22.73, +24.89] → **성립**.
- 기록: v1 − rollout +0.25 [−3.65, +4.14] → "처방은 rollout이지 신뢰 가중치가 아니다".
- Mean WGA: v0 72.68, Full 67.42, teacher_topk 64.41, v1 62.40, rollout 62.16, frozen 61.40, maskedkd 38.59.
- Post-hoc (unregistered, not a claim): v0 (trustfilt) − teacher_topk +8.27 [+6.41, +10.13]; − rollout +10.52 [+5.58, +15.47]; − Full +5.26 [+3.40, +7.12] (cost 0.31×) → v0 becomes the candidate. To be confirmed by a new seed 4·5·6 batch plus a lateroll control (H-A57).
- R286 (L1357): v0@29 records (not a verdict): waterbirds_final_trustfilt_k29_s2_1103_171126_b33d 72.18, waterbirds_final_trustfilt_k29_s3_1103_171130_db65 73.68 (s1 72.18) → mean WGA 72.68, 13.35 GFLOPs/img. Paired WGA: v0 − rollout +10.52 [+5.58, +15.47], v0 − v1 +10.28 [+7.42, +13.14], v0 − teacher_topk +8.27 [+6.41, +10.13], v0 − Full@196 +5.26 [+3.40, +7.12] (acc −0.22 [−1.27, +0.82], cost 0.31×). This is the opposite direction to QUEUE 01:40's "v0 필터가 v1보다 나빴다" (CUB·Aircraft). The H-A37 P1 verdict does not change. With no lateroll@29 Waterbirds run, the filter's share cannot be separated.
- R286 (L1358): v0@12 records: waterbirds_final_trustfilt_k12_s1_1103_171135_cb3a 61.65, waterbirds_final_trustfilt_k12_s2_1103_171139_aea5 62.41.
- R287 (L1353): v0@12 s3 waterbirds_final_trustfilt_k12_s3_1103_171144_fdb5 66.17 / acc 90.41 → mean WGA 63.41, 10.43 GFLOPs/img. Paired WGA: v0 − rollout +12.53 [+2.23, +22.83], v0 − v1 +18.55 [+7.61, +29.49], v0 − teacher_topk +5.77 [+1.88, +9.66], v0 − maskedkd +41.10 [+35.40, +46.81]. acc (harness.compare): v0 − rollout +1.95 [−0.76, +4.65], v0 − v1 +2.11 [+0.19, +4.04], v0 − teacher_topk +1.25 [+0.89, +1.61]. Same direction as K=29. Written to RESULTS.md.
- Audit: gate-1 P1 was re-requested in R304 (L1301) → NEEDS-MORE (L1288; first-line STUCK).
- Follow-ups: the v0 confirmation H-A59 failed (not reproduced on seeds 4·5·6).

###### GATE 3 = H-A38 (Waterbirds, K=29, online maskedkd vs frozen step-0 student). Morning summary L1280
- online maskedkd − frozen −22.81 [−26.69, −18.93] → **"고리" 성립**. frozen − rollout −0.75 [−9.30, +7.80] (difference uncertain). frozen costs 1.18× (mechanism test).
- Later replication on cub_lt (H-A66) found no loop there ("물려받음에 가깝다").

###### GATE 2 = H-A39 (cub_lt final K=29, tail acc, 24 jobs). Submitted R304 (Nov 3 23:50), verdict R321 (Nov 4 02:15 UTC), L1192-1198, L1299
- Registration addendum commit f7a2ba3 (adds v0 P3: v0 − maskedkd tail CI lower bound > 0; tome is record-only). 24 jobs = {ce, full@196, maskedkd, rollout, teacher_topk, trustmask_v1, trustfilt, tome} × s1·2·3, priority 4.
- Verdict (once; tail = val_wga_last; t 95% CI df 2; hand-computed):
  - P1 **성립**: v1 − maskedkd +6.33 [+1.72, +10.94].
  - P2 **성립 (mean > 0)**: v1 − teacher_topk +4.22 [−0.63, +9.08], CI includes 0.
  - P3 **불성립**: v0 − maskedkd +3.33 [−3.44, +10.11] (uncertain).
  - 기록: tome − maskedkd −14.67 [−16.86, −12.48]; Full − CE +8.11 [+4.66, +11.57] ("KD 이득은 tail").
  - Mean tail: v1 50.33 > rollout 48.78 > v0 47.33 > full 46.33 ≈ teacher_topk 46.11 > maskedkd 44.00 > ce 38.22 > tome 29.33. Status: "감사 전".
- Per-run values (tail / overall / GFLOPs):
  - rollout s1 49.33/64.83/12.99 (cub_lt_final_rollout_k29_s1_1103_234609_8382); s2 47.33/63.67/12.99 (..._s2_1103_234647_9b4c); s3 49.67/65.17/12.99 (..._s3_1103_234704_0edf).
  - tome s1 29.67/54.83/12.00 (cub_lt_final_tome_k29_s1_1103_234609_6b58); s2 28.33/54.17/12.00 (..._s2_1103_234647_6467); s3 30.00/54.83/12.00 (..._s3_1103_234704_41ee).
  - maskedkd s1 44.00/62.83/12.99 (cub_lt_final_maskedkd_k29_s1_1103_234609_76d1); s2 44.00/61.83/12.99 (..._s2_1103_234647_0c6c); s3 44.00/62.33/12.99 (..._s3_1103_234704_b28b).
  - trustfilt (v0) s1 50.33/66.83/13.34 (cub_lt_final_trustfilt_k29_s1_1103_234609_dbe3); s2 46.67/63.33/13.34 (..._s2_1103_234647_43e9); s3 45.00/63.83/13.34 (..._s3_1103_234704_8732).
  - full@196 s1 49.33/65.33/42.77 (cub_lt_final_full_k196_s1_1103_234609_88d5); s2 44.00/62.33/42.77 (..._s2_1103_234647_7b36); s3 45.67/63.83/42.77 (..._s3_1103_234704_3d84).
  - teacher_topk s1 47.33/64.50 (cub_lt_final_teacher_topk_k29_s1_1103_234627_9ef0); s2 48.00/64.00/13.35 (..._s2_1103_234655_cfa0); s3 43.00/61.67/13.35 (..._s3_1103_234716_6d91).
  - trustmask_v1 s1 52.33/67.50 (cub_lt_final_trustmask_v1_k29_s1_1103_234609_10df); s2 50.00/65.33/13.34 (..._s2_1103_234647_4e79); s3 48.67/64.67/13.34 (..._s3_1103_234704_d748).
  - ce s1 41.67/61.17 (cub_lt_final_ce_k0_s1_1103_234642_ee32); s2 37.00/58.33/7.64 (..._s2_1103_234700_71de); s3 36.00/59.17/7.64 (..._s3_1103_234720_e74b).
  - Lines L1201-L1266. maskedkd s1 showed tail 44.33 at epoch 80, which was not recorded (L1246).
- Decision (L1196): the compare CLI reports only overall accuracy, so the registered main metric (tail) was hand-computed from val_wga_last, as for gate 1. No gate-2 audit request, because the first-line STUCK persists. It will be submitted after the human aligns AUDIT_PROMPT.

###### H-A40 (R286, Nov 3 20:25) L1359; morning-summary line 1 at L1283
- prereg 24e1b3c → analysis_wb_feedback_snapshots_1103_202250_390b (41 s). Waterbirds maskedkd@29 and v1@29, s1·2·3, at e25·e50·final: per-group masked-teacher accuracy, coverage, KL. No FG/BG labels (left to the human).
- P1 참: final masked-teacher accuracy maskedkd − v1: group 1 −0.069 [−0.094, −0.044], group 2 −0.281 [−0.353, −0.211]; masked-teacher group minimum 0.213 vs 0.494.
- P2 거짓: coverage difference ≤ 0.006 (group 1 includes 0).
- P3 거짓: minority-group DiD −0.005 [−0.026, +0.017]; the difference is already −0.261 at e25 → if a "고리" (loop) exists, it closes within epochs 0~25.
- No audit request (analysis, not a claim; the WGA audit-criterion STUCK persists).

###### H-A41 (R288, 21:10) L1349-1350; morning-summary line 2
- prereg eea5744 → analysis_wb_method_targets_1103_210529_5746 (48 s). The five gate-1 methods @29 (maskedkd, rollout, teacher_topk, v1, v0) × s1-3; each run's token rule is applied and the masked teacher's per-group accuracy measured.
- P1 거짓: rank correlation between masked-teacher group-min accuracy and student WGA is 0.30 (teacher_topk's masked teacher is low at 0.436, yet its WGA ranks 2nd).
- P2 거짓: v0 − teacher_topk masked-teacher accuracy, minority group 1 +0.123 [+0.083, +0.164], group 2 +0.140 [+0.065, +0.218] → v0's targets are more correct. v0 also has higher overlap with where the student looks (salign) → the two cannot be separated.
- Decision: the round instruction to fill the GPU plus QUEUE 01:40 (no new selectors; no adding methods/seeds after seeing results) → analysis only. A lateroll@29 Waterbirds training run (to split the filter's share) is left to the human. Human-judgment request (same as R286): look at the gate-1 interpretation frame given v0 and H-A41.

###### H-A42 (R289, 21:20) L1346
- prereg feed515 → analysis_wb_frozen_attention_1103_211510_4fc9. Gate-3 mechanism: maskedkd@29 vs maskedkd_frozen@29, s1-3, e25·e50·final; each student's own last-block CLS top 29 masks the teacher.
- P1 거짓: final online − frozen masked-teacher accuracy, group 1 −0.001 [−0.021, +0.020] (uncertain), group 2 −0.198 [−0.261, −0.143].
- P2 거짓: e25 has the same shape (group 2 −0.193).
- 읽기: online training turning student attention into a bad teacher input appears only in group 2 and forms before e25.

###### H-A43 (R290, 21:30) L1343
- prereg 5d362f6 → analysis_wb_own_attention_rank_1103_212511_cb38 (20 s). 21 Waterbirds final runs (7 methods × s1-3, ce included); the same rule (student's own last-block CLS top 29) masks the teacher.
- P1 참 (point estimate): worst-group masked-teacher accuracy vs run WGA ρ 0.514 [0.069, 0.838].
- P2 참: maskedkd lowest (0.213). Excluding maskedkd, ρ 0.228 [−0.305, 0.666] (uncertain) → the correlation is mostly made by maskedkd alone.

###### H-A44 (R291, 21:40) L1340; morning-summary line 2
- prereg 2f2b09e → analysis_wb_kd_pull_1103_213452_8fe8. Five gate-1 methods @29 × s1-3; each run's token rule applied to the e25 student; minority-group KD pull = p_T^mask(y) − p_S(y).
- P1 거짓: pull vs run WGA ρ −0.468 [−0.618, 0.000] (opposite to the predicted ≥ 0.5; sign uncertain).
- P2 거짓: largest pull is v1 (+0.106), trustfilt −0.043. The top-2 WGA methods (trustfilt, teacher_topk) give targets in the minority group where the masked teacher is less confident than the student (pull < 0). The normalization hypothesis cannot be separated (ps confound).

###### H-A45 (R292, 21:50) L1337-1338
- prereg 15ccb99 → analysis_wb_student_place_probe_1103_214434_3809. Waterbirds final 7 methods × s1-3 = 21 students; within-class place probe on pre-logit features (same ridge as H-W7).
- P1 거짓: place_bacc vs run WGA ρ −0.181 [−0.518, +0.260] (uncertain).
- P2 거짓: maximum is teacher_topk 0.949, maskedkd 0.944. All students are 0.92–0.95 (teacher 0.953), near the ceiling → maskedkd's WGA collapse is not explained by the amount of background information in features (it stays on the classifier side).
- Aggregate statement (L1338): H-A41~45 show that the four paths (target accuracy, own attention, KD pull, feature background information) do not explain between-method WGA order (except maskedkd).

###### H-A46 (R293, 21:58) L1334-1335; morning-summary line 3
- prereg e10da1d → analysis_wb_head_refit_1103_215422_2d0d. Same 21 student features; only the last linear layer is refit with group-balanced ridge (DFR, val 2-fold CV).
- P1 참: sd of seven-method mean WGA 10.86 → 0.99 (class balance alone 0.88).
- P2 참: largest gain is maskedkd +47.62 (38.59 → 86.22); refit WGA for all methods 86.2–88.9, teacher features 89.47. → between-method WGA differences (including the maskedkd collapse) lie in how the original head uses features, not in the features.
- Caveat: val is less skewed than train, so the refit may benefit from that distribution; refit WGA is a held-out value on the val half.

###### H-A47 (R294, 22:08) L1331-1332
- prereg 3fca53a → analysis_wb_head_threshold_1103_220306_9e71. Same 21 students; head direction kept, only the logit-difference threshold moved to class balance (no group labels, val 2-fold CV).
- P1 참: seven-method mean WGA sd 10.86 → 1.64.
- P2 참: largest gain maskedkd +32.51 (38.59 → 71.10). In every run the threshold moves toward waterbird (t < 0), maskedkd the most (−0.62 sd). Threshold-only WGA 71–76 is 13–15 %p below full refit (86–89). → between-method WGA difference is mostly one head logit bias; the remaining common part is decision direction.

###### H-A48 (R295, 22:15) L1328-1329; morning-summary line 3
- prereg 33678ed → analysis_wb_target_prior_1103_221139_759f. Five gate-1 methods @29 × s1-3; masked teacher's mean p(waterbird) qT under each run's token rule.
- P1 참: ρ(qT_25, final student mean p(waterbird)) +0.882 [+0.650, +0.979].
- P2 참: qT_25 lowest for maskedkd, 0.198. But maskedkd's target ≈ the unmasked teacher (0.202). The high-WGA methods teacher_topk (0.327) and trustfilt (0.309) skew targets further toward the minority class. ρ is effectively a five-method cluster ranking.

###### H-A49 (R296, 22:25) L1325-1326; morning-summary line 4
- prereg fbb503b → analysis_wb_v1_weight_prior_1103_222054_e137. Does v1's coverage KD weight upweight waterbird images and raise minority-class mass in targets?
- P1 거짓: v1 e25 waterbird/landbird mean weight ratio 0.991–0.993; all three seeds' CIs include 1.
- P2 거짓: weighted target qTw_25 0.205 (unweighted 0.208, rollout 0.231). → v1 weights are class-neutral and do not explain the gap left by H-A48 ("v1 target skew ≈ maskedkd, yet WGA 62 vs 39").

###### H-A50 (R297, 22:35) L1322-1323; morning-summary line 4
- prereg 11b05de → analysis_wb_v1_weight_trust_1103_223000_7c97. Does v1's coverage KD weight trust images with wrong masked-teacher targets less?
- P1 참 (small): v1 e25 Spearman(w, p_T^mask(y)) +0.07~+0.12; all three seeds have CI lower bound > 0.
- P2 거짓: minority group weighted − unweighted target accuracy, seed mean −0.0036. Minority-group mean weight is 0.94× the majority's. The same weights on maskedkd tokens give nearly the same value (rho +0.09). Minority-group target accuracy v1 0.833 vs maskedkd 0.721 → the difference comes from the token rule, not the weights (±0.4 %p).
- Summary line: v1 > maskedkd (WGA 62 vs 39) in gate 1 is due to the token rule (blocks 6..11 rollout), consistent with v1 ≈ rollout (62.4 vs 62.2).

###### H-A51 (R298, 22:45) L1319-1320; morning-summary line 5
- prereg 8f201f9 → analysis_wb_kept_set_shape_1103_223942_aae1. Gate-3 mechanism: why the online maskedkd vs frozen student's own-attention top 29 is a bad teacher input in group 2.
- P1 참 (small): group 2 online − frozen Jaccard with the teacher rollout top 29 −0.013 [−0.022, −0.004].
- P2 거짓: Jaccard does not separate per-image masked-teacher p(y) better than coverage (−0.023 [−0.094, +0.057]); both ρ ≈ 0.1.
- 기록: online kept tokens are more scattered (disp +0.37 patch; within group 2 ρ(disp, pt) −0.20). The group-2 pt difference −0.16 is too large to be explained by overlap with the teacher map (mass −0.5 %p, set −1.3 %p).

###### H-A52 (R299, 22:55) L1316-1317; morning-summary line 5
- prereg 222bfdf → analysis_wb_token_swap_1103_224939_ca8c. Set decomposition on same-seed pairs: O (online), F (frozen), I = O∩F, D_O = O\F, D_F = F\O; masked-teacher p(y).
- P1 참: group 2 pt(D_O) − pt(D_F) −0.185 [−0.223, −0.152].
- P2 참: group 2 pt(O) − pt(I) −0.144 [−0.176, −0.110], while pt(F) − pt(I) +0.012 [−0.016, +0.042] (uncertain). → the group-2 drop (−0.156) is almost entirely the harmful addition of online-only tokens (~12 tokens), which give landbird (majority-class) evidence in all four groups.

###### H-A53 (R300, 23:05) L1313-1314
- prereg ac79cbf → analysis_wb_self_confirm_1103_225942_0b94 (28 s). Do online-only tokens D_O pull the masked teacher toward the online student's own prediction (self-confirmation)?
- P1 참 (by rule): val overall conf_O +0.069 [+0.058, +0.080], control conf_F −0.053. But per group this is not self-confirmation: in group 3 online predicts waterbird 93% of the time, yet conf_O −0.065 [−0.095, −0.034]. D_O points to landbird (majority) regardless of group or prediction; the overall + comes from the 78% landbird share.
- P2 거짓: group-2 harm is not concentrated where online is wrong (wrong − right +0.048 [−0.021, +0.119], uncertain).
- Interpretation: "online 토큰의 해로움은 student 자기 예측을 따르는 고리가 아니라 다수 클래스 쪽 쏠림이다."

###### H-A54 (R301, 23:15) L1310-1311
- prereg 6c3d49d → analysis_wb_pull_growth_1103_230949_88eb (71 s). Does D_O's landbird skew grow during training? Online/frozen student pairs at the same epoch (e25·e50·final). Verdict registered per group (val is 78% landbird).
- P1 거짓: final − e25 grew in only one group (group 1 +0.026); group 2 −0.059 [−0.094, −0.025] (decreased); final − e50 uncertain in all four groups.
- P2 참: e25 group 2 land +0.244 [+0.210, +0.278]; all four groups > 0 already at e25. → the skew is present at e25 and does not grow; a loop, if any, forms before e25 (no step-0 snapshot in the API).

###### H-A55 (R302, 23:30) L1307-1308; morning-summary line 5
- prereg c66cdc1 → analysis_wb_rule_vs_student_1103_231927_bae0. Within the same student, do set-difference tokens of the last-block CLS rule (L) vs the blocks 6..11 rollout rule (R) pull the masked teacher toward landbird? maskedkd- and v1-trained students s1-3 (e25 verdict).
- P1 참: maskedkd student, group 2 land +0.236 [+0.192, +0.278].
- P2 참: v1 student, group 2 land +0.150 [+0.106, +0.195]. → the skew is mainly a property of the last-block rule and is larger in maskedkd-trained students (+0.086 [+0.051, +0.122], final +0.175). Group 1 (water-background landbird) is negative for both → consistent with a pull toward the background-side class (hypothesis only, no FG/BG labels).

###### H-A56 (R303, 23:35) L1304-1305; morning-summary line 5
- prereg f952a8e → analysis_wb_block_depth_pull_1103_232920_8f0a. Is the H-A55 skew last-block-only? Each of blocks 6..11 (CLS top 29) is compared with rollout top 29 in the same student.
- P1 참: maskedkd e25 group 2 land_11 − mean(land_6..10) +0.127 [+0.095, +0.158].
- P2 참 (point estimate): maximum at block 11 (+0.236, overlapping block 10 +0.220). But per-block land values are +0.177, +0.194, +0.046, −0.090, +0.220, +0.236, not increasing with depth; the v1 student has the same shape (max at block 7). → "most single-block CLS attentions (except block 9) pick more landbird-side tokens than rollout; the last block is largest but not uniquely so." Both P1 and P2 are written up conservatively.

###### H-A57 (Waterbirds lateroll control; prereg in R305, commit 91a3caf). Re-submitted R322; K=29 recorded R324; K=12 recorded R325. L1168-1190, L1271-1272, L1291
- Purpose (QUEUE 09:10): v0 = teacher region + lateroll, so the region's share needs a lateroll-alone control. Record item: v0 − lateroll WGA K=29 CI, plus an interpretation rule.
- First submission R305 (runs ..._1104_001050_b396 etc.) was deleted in R306 (missed QUEUE 09:15; see section 3). Resubmitted R322 as: waterbirds_final_lateroll_k29_s1_1104_025003_b396, _k29_s2_1104_025008_c94e, _k29_s3_1104_025012_629b, waterbirds_final_lateroll_k12_s1_1104_025017_463f, _k12_s2_1104_025021_d386, _k12_s3_1104_025026_0de9.
- Results (WGA / acc / GFLOPs): @29 s1 65.41/90.99/12.99; s2 61.65/90.41/12.99; s3 64.66/90.74/12.99. @12 s1 43.61/88.16/10.07; s2 45.11/88.07/10.07; s3 50.38/88.82/10.07.
- K=29 record (once, hand t CI df 2): v0 − lateroll WGA +8.77 [+4.07, +13.47] → per the rule "teacher 영역이 lateroll 위에 더한다". clean acc +0.22 [−0.41, +0.86] (uncertain). lateroll − rollout +1.75 [−0.40, +3.90] (uncertain). lateroll − maskedkd +25.31 [+19.92, +30.71]. RESULTS got a new item, and the gate-1 post-hoc paragraph was fixed. v0 is still a post-hoc observation (before confirmation seeds); no audit (first-line STUCK).
- K=12 record: v0 − lateroll WGA +17.04 [+14.19, +19.89] (larger than K=29's +8.77), clean acc +1.70 [+1.03, +2.36]; lateroll − rollout −4.51 [−17.60, +8.58] (uncertain); lateroll − maskedkd +24.06 [+15.92, +32.21].

###### H-A58 (CelebA preregistration) R307, 00:27 UTC, L1267-1268 (also L1197, L1295 "H-A4x")
- Written to PROPOSALS: QUEUE 08:58·09:03·09:10 list, 37 jobs; P1·P2·P3, decomposition rule, predictions. **Never submitted** in this range, because CelebA data preparation failed (00:08 UTC). Trigger: submit when BOOT_STATUS shows "celeba gate submitted".

###### H-A59 (gate-1 v0 confirmation, Waterbirds K=29, seeds 4·5·6). prereg e2c7790; submitted R326 (04:14); verdict R329 (05:04). L1138-1166
- This is the core of QUEUE 08:58 (4). Runs: waterbirds_screen_trustfilt_k29_s4_1104_041245_3797, _s5_1104_041250_8224, _s6_1104_041254_004f; waterbirds_screen_teacher_topk_k29_s4_1104_041258_c453, _s5_1104_041303_2db2, _s6_1104_041307_d108. full@196 s4·5·6 = existing Waterbirds screen runs (same teacher_sha·lr·epoch; the harness blocked a resubmit as a duplicate).
- Registered verdict (QUEUE verbatim): v0 − teacher_topk WGA CI lower bound > 0 AND v0 − full mean > 0 → the gate-1 v0 result may be used as a claim.
- Per-run (WGA / acc / GFLOPs): trustfilt s4 69.92/90.16/13.35; s5 69.92/90.74/13.35; s6 68.42/91.16/13.35. teacher_topk s4 65.41/90.58/13.36; s5 60.90/89.41/13.36; s6 63.91/89.41/13.36. s4 and s5 both show WGA 69.92 because of the same group-2 correct count — not a bug (L1151).
- **VERDICT**: v0 − teacher_topk WGA +6.01 [−0.46, +12.48] (+4.51, +9.02, +4.51) → **불성립**; v0 − full +3.00 [−9.25, +15.26] → mean > 0 성립. → **"게이트 1의 v0 우위는 seed 4·5·6에서 재현되지 않았다."** clean acc v0 − teacher_topk +0.89 [−1.97, +3.75], v0 − full +0.03 [−2.25, +2.30] (all uncertain). No audit request (first-line STUCK).
- Tier: submitted as tier screen because FINAL_SEEDS only accepts seeds 1·2·3 (see section 4).

###### H-A60 (v0 decomposition, Waterbirds screen seeds 4·5·6, QUEUE 09:03). prereg f307515; submitted R329 (05:04); verdict R335 (06:26). L1096-1144
- 9 jobs: waterbirds_screen_trustfilt_attn_k29_s4_1104_050310_43e0, _s5_1104_050317_860f, _s6_1104_050321_808a; waterbirds_screen_trustfilt_pure_k29_s4_1104_050326_25d1, _s5_1104_050330_15c1, _s6_1104_050334_db07; waterbirds_screen_trustfilt_k20_s4_1104_050339_b2dd, _s5_1104_050343_9a6d, _s6_1104_050347_3cfa. No baseline runs were auto-attached.
- Decision: H-A59 did not reproduce, so this is a mechanism record, not a method claim. It was submitted because the CelebA boot was STOPPED. Running the human's already-requested batch was judged more conservative than an idle GPU.
- Per-run (WGA / acc / GFLOPs):
  - attn@29: s4 66.92/90.66/13.34; s5 65.41/89.74/13.34; s6 65.41/90.16/13.34. All below same-seed v0 (69.92, 69.92, 68.42).
  - pure@29: s4 63.91/89.49/10.17 (teacher 2.19; mean_kept 10.90; tokens 9.4 → 11.4 during training); s5 65.41/89.99/10.29 (teacher 2.30; mean_kept 11.22); s6 64.66/90.16/10.21 (teacher 2.23; mean_kept 10.94).
  - trustfilt@20: s4 67.67/90.41/11.80 (teacher 3.81; mean_kept 20.0); s5 69.17/90.24/11.80; s6 66.92/90.16/11.80.
- **VERDICT**: (a) attn − v0 WGA −3.51 [−5.67, −1.35] → "lateroll도 필요". (b) pure − v0 WGA −4.76 [−7.61, −1.91] → not "같은 강건성을 더 싸게" (pure 10.22 GFLOPs).
- 기록: v0@20 − v0@29 −1.50 [−3.36, +0.36] (uncertain); v0@20 − pure +3.26 [+1.11, +5.41]. Since v0 did not reproduce in H-A59, this is a mechanism record only. Closed.

###### H-A61 (R336, 07:10) L1086-1094
- prereg 8f52216 → analysis_wb_decomp_targets_1104_065923_a58a. H-A59·60's 15 runs (s4-6), final students; each run's token rule; masked-teacher per-group accuracy.
- P1 참: v0 − teacher_topk t_acc, group 1 +0.109 [+0.070, +0.149], group 2 +0.143 [+0.070, +0.221] (reproduces H-A41).
- P2 거짓 (main): v0 − attn group 2 +0.053 [−0.005, +0.113] → uncertain; "lateroll도 필요" cannot be explained by target accuracy.
- P3 참: run-level Spearman(masked-teacher group-min t_acc, val WGA) 0.68 (H-A41: 0.30).
- Not a claim (v0 is post-hoc). No audit (STUCK).

###### H-A62 (R337, 07:15) L1077-1084
- prereg 9679d48 → analysis_cub_lt_tail_targets_1104_070927_c7e1 (16.6 s). Gate 2's 15 runs (cub_lt K=29 s1-3), final students; each run's token rule; masked-teacher head/tail target accuracy.
- P1 참 (main): v1 − maskedkd tail t_acc +0.111 [+0.074, +0.147]. But head is also +0.128 [+0.090, +0.166] → not a tail-only mechanism.
- P2 참 (borderline): run-level Spearman(tail t_acc, val tail acc) 0.52 (arm 0.70). teacher_topk has the least correct targets (tail 0.523), yet its tail accuracy is above maskedkd's.

###### H-A63 (R338, 07:25) L1068-1075
- prereg 5d43ef6 → analysis_cub_lt_head_pull_1104_071941_5e0e. On H-A62's 15 runs, the change in the masked teacher's head-class probability mass (hpull).
- P1 참 (main): maskedkd − v1 tail hpull +0.039 [+0.022, +0.056]. P2 참: run Spearman(tail hpull, tail acc) −0.56.
- But the same difference on head images is −0.078 → mostly directionless flattening; weak evidence of a Waterbirds-style majority pull. teacher_topk is pulled most (tail 0.171).

###### H-A64 (R339, 07:35) L1059-1066
- prereg 235c3a7 → analysis_cub_lt_target_timing_1104_072913_cb08. cub_lt maskedkd and v1, 6 runs, e25·e50·final; masked-teacher target accuracy.
- P1 참 (main): e25 v1 − maskedkd tail t_acc +0.110 [+0.072, +0.148].
- P2 거짓: tail difference final − e25 +0.001 [−0.031, +0.033] → the target difference is present at e25 and does not grow (same shape as Waterbirds H-A54).
- 기록: the student tail accuracy difference widened afterwards, e25 +0.029 → final +0.067 (time order only, not causal).

###### H-A65 (R340, 07:45) L1050-1057
- prereg 7164fce → analysis_cub_lt_target_to_student_1104_073756_af4a. H-A64's 6 runs, e25·final, per-image v1 − maskedkd differences.
- P1 참 (main, weak): tail r(e25 target p(label) diff, final student acc diff) +0.152 [+0.034, +0.262].
- P2 거짓: final student difference split by the sign of the e25 target-accuracy difference, −0.009 [−0.159, +0.122] (uncertain).
- 기록: the e25 target difference does not predict the student difference increment (final − e25) (r −0.024 [−0.150, +0.102]). Same-time correlations (e25 0.21, final 0.18) are about the same size → weak grounds to read H-A64's time order as an image-level mechanism.

###### H-A66 (gate 3 on cub_lt: online maskedkd − frozen). prereg 5138a20; submitted R341 (07:47); verdict R344 (08:15). L1020-1048
- Reason: QUEUE 08:58 CelebA list item (2) contains `maskedkd_frozen` → the human wants P3 on a second bias stage. CelebA cannot start; cub_lt is ready. Existing selector, default args.
- Runs: cub_lt_final_maskedkd_frozen_k29_s1_1104_074618_8245 (tail 43.33), _s2_1104_074622_647c (40.67), _s3_1104_074627_dd2d (41.33). Online maskedkd tail = 44.00 on all three seeds.
- Registered verdict: maskedkd − frozen tail CI upper bound < 0 → "cub_lt에서도 고리".
- **VERDICT**: P1 (main) online − frozen tail +2.22 [−1.22, +5.66] → **불성립** (difference uncertain). Mean ≥ 0 → per the registered wording "cub_lt에서 MaskedKD의 tail 손실은 물려받음에 가깝다". Prediction (mean < 0) wrong.
- 기록: frozen − rollout tail −7.00 [−10.00, −4.00]; overall acc online − frozen +1.22 [+0.59, +1.85]; head +0.23 [−2.17, +2.62]; frozen 15.36 vs online 12.99 GFLOPs/img (mechanism test, not equal cost). A line was added to the 14:00 summary, item 3. No audit (STUCK).

###### H-A67 (cub_lt lateroll@29 control). prereg 603e950; submitted R345 (08:43); verdict R348 (09:10). L990-1018
- Reason: QUEUE 09:10 ("v0 = teacher 영역 + lateroll이라 lateroll 단독 없이는 영역의 몫을 잴 수 없다"); cub_lt gate 2 had no lateroll.
- Runs: cub_lt_final_lateroll_k29_s1_1104_084157_2b15 (tail 51.67), _s2_1104_084204_9f09 (49.33), _s3_1104_084209_a3f8 (48.33).
- **Record**: v0 − lateroll tail −2.44 [−4.96, +0.07] → per the registered wording "cub_lt에서 v0와 lateroll의 차이는 불확실". Prediction (mean > 0) wrong; all three seeds negative.
- 기록: lateroll − rollout tail +1.00 [−4.05, +6.05]; lateroll − maskedkd tail +5.78 [+1.52, +10.04]; overall acc v0 − lateroll −0.61 [−3.52, +2.30], lateroll − maskedkd +2.94 [+0.90, +4.99]; GFLOPs/img v0 13.34, lateroll 12.99.
- 읽기: on Waterbirds the teacher region added on top of lateroll (H-A57); on cub_lt there is no such evidence. A line was added to the 14:00 summary, item 4. No audit (STUCK).

###### H-A68 (Waterbirds lateroll@29 seeds 4·5·6 control). prereg 093bd61; submitted R349 (09:39); recorded R351 (10:10). L968-988
- Reason: the only missing piece was s4-6 lateroll (no pair for H-A59 v0 s4-6). QUEUE 09:10·09:15 said to submit Waterbirds lateroll together with the confirmation batch. H-A57 (+8.77) vs cub_lt H-A67 (−2.44) point in opposite directions, so a new-seed pair is the most informative. Screen tier.
- Runs: waterbirds_screen_lateroll_k29_s4_1104_093813_f1e8 (WGA 60.15), _s5_1104_093818_1d16 (62.41), _s6_1104_093822_07aa (62.41).
- **Record**: v0 − lateroll WGA +7.76 [+3.06, +12.47] → per the registered wording "seed 4·5·6에서도 teacher 영역이 lateroll 위에 더한다". Prediction (mean > 0) right.
- 기록: lateroll − teacher_topk −1.75 [−10.18, +6.68] (uncertain); trustfilt_attn − lateroll +4.26 [−1.15, +9.66] (uncertain); clean acc v0 − lateroll −0.06 [−1.53, +1.41] (uncertain); GFLOPs/img v0 13.35, lateroll 12.99.
- 읽기: on Waterbirds, both seed batches show the teacher region adding WGA on top of lateroll; not on cub_lt (H-A67). A line was added to the 14:00 summary, item 2. No audit request ("첫 줄 STUCK; WGA 주 지표 주장은 AUDIT_PROMPT와 충돌").

###### H-A69 (cub_lt trustfilt_attn@29). prereg dcacb79; submitted R352 (10:40); recorded R355 (11:10). L939-966
- Reason: QUEUE 09:03 decomposition; cub_lt lacked it. Since H-A67 showed no evidence that the region adds on top of lateroll, the remaining question is whether the region adds on top of MaskedKD selection. pure and @20 were not submitted, to limit job count.
- Runs: cub_lt_final_trustfilt_attn_k29_s1_1104_103757_81f3 (tail 50.00), _s2_1104_103804_0d6e (47.33), _s3_1104_103809_befb (44.33); 13.34 GFLOPs/img.
- (R1) attn − maskedkd tail +3.22 [−3.83, +10.27] → "차이는 불확실" (all three pairs ≥ 0). Prediction direction (mean > 0) right.
- (R2) attn − v0 tail −0.11 [−1.83, +1.60] → within ±3 → per the registered rule **"영역이 전부"**. This differs from Waterbirds H-A60 (−3.51, "lateroll도 필요").
- 기록: overall acc attn − maskedkd +1.22 [−1.69, +4.13], attn − v0 −1.11 [−3.15, +0.93] (uncertain).
- Bookkeeping: an H-A68 result sentence wrongly appended to the end of the PROPOSALS H-A69 submission line got a memo (not deleted) (L943).

###### H-A70 (cub_lt trustfilt_pure@29 and trustfilt@20). prereg 62fd0dc; submitted R356 (11:37); recorded R359 (12:25). L911-937
- Reason: the two v0 decompositions from QUEUE 09:03 missing on cub_lt. ~21 min/run, 4 concurrent, ~45 min.
- Runs: cub_lt_final_trustfilt_pure_k29_s1_1104_113513_79a8 (tail 46.67), _s2_1104_113520_6b99 (39.00), _s3_1104_113525_690f (41.00) — mean_kept 12.80, 10.54 GFLOPs/img. cub_lt_final_trustfilt_k20_s1_1104_113537_fc0c (44.00), _s2_1104_113550_3620 (42.00), _s3_1104_113600_d7c8 (42.67) — 11.80 GFLOPs/img.
- Recording rule (QUEUE 09:03): pure − v0 tail mean ≥ −2 AND pure GFLOPs/img < 12.99 → "같은 tail을 더 싸게".
- **Record**: pure − v0 −5.11 [−10.63, +0.41] → mean < −2, so NOT "같은 tail을 더 싸게" (GFLOPs 10.54 < 12.99 holds). The prediction was right on GFLOPs and wrong on tail (low confidence).
- 기록: v0@20 − pure +0.67 [−6.70, +8.03]; v0@20 − v0@29 −4.44 [−9.44, +0.55] (both uncertain). Overall acc pure − v0 −3.11 [−3.35, −2.87]; v0@20 − v0@29 −3.33 [−6.23, −0.43]. Same direction as Waterbirds H-A60.

###### H-A71 (R360, 13:05) L903-909
- prereg ebc3673 → analysis_cub_lt_decomp_targets_1104_125901_660e (17 s). Out-of-sample re-measure of H-A62's link (masked-teacher tail target accuracy ↔ run tail accuracy) on the 12 cub_lt v0-decomposition runs trained after H-A62.
- P1 참: new 12 runs Spearman 0.814 (18 runs 0.571). P2 참: pure − v0 tail t_acc −0.260 [−0.309, −0.212].
- 단서: much of the link comes from the number of kept tokens (pure ~13, v0@20 = 20). Among K=29 arms, the teacher region (v0, attn) lowers target accuracy (v0 − lateroll −0.138, attn − maskedkd −0.049) but does not lower tail accuracy (four-arm Spearman 0.40, hand-computed).

###### H-A72 (R361, 13:15) L894-901
- prereg 169e191 → analysis_cub_lt_head_offset_1104_130910_e961. cub_lt version of Waterbirds H-A47: add one scalar b to tail-class logits (2-fold CV, head/tail balanced accuracy); does the tail difference across the 30 gate-2 method runs vanish?
- P1 거짓: tail method-mean sd 6.42 → 4.07 (criterion ≤ half; excluding ToMe 3.95 → 3.10).
- P2 거짓: largest adjusted gain is ToMe (+19.33); maskedkd +11.78 is in the middle.
- All methods' heads are similarly biased toward head classes (b +1.2~+1.9). Shifting raises every tail by +10~13, but ranking is unchanged (Spearman 0.91). v1 − maskedkd tail +6.33 → adj +5.33 [−2.56, +13.23] (uncertain); Full − CE +8.11 → +7.22 [+3.13, +11.32].
- 읽기: cub_lt tail differences are mostly in representation/decision direction, not bias. The mechanism differs from the Waterbirds MaskedKD collapse (which one threshold recovers).

###### H-A73 (R362, 13:25) L886-892
- prereg 71d782b → analysis_cub_lt_feature_ncm_1104_131813_75ad. Features only: the head is removed and replaced by a val leave-one-out mean-cosine classifier; does the gate-2 30-run tail difference remain?
- P1 거짓: tail method-mean sd 6.42 → 3.04 (ratio 0.47; criterion ≥ 0.5).
- P2 거짓: v1 − maskedkd ncm tail −1.56 [−8.98, +5.86].
- KD methods' feature tail clusters at 54.9~57.6, with maskedkd highest (57.56). Only ToMe 47.8 and CE 51.7 are low. 읽기: tail differences among KD methods on cub_lt are in the head's per-class direction, not features (same shape as Waterbirds H-A46; not causal; coarse because there are 3 val images per class).

###### H-A74 (R363, 13:35) L878-884
- prereg 54861ae → analysis_cub_lt_head_norm_1104_132734_2add. If head rows are set to unit norm (τ-normalization, Kang 2020, no fitting), does the gate-2 30-run tail difference vanish?
- P1 거짓: tail method-mean sd 6.43 → 6.08.
- P2 참: Spearman(norm_ratio, orig tail) 0.57 [0.19, 0.81], but driven by ToMe (other KD methods have norm_ratio 0.927~0.932).
- 기록: Spearman(align_tail, orig tail) 0.90 [0.74, 0.97]; v1 − maskedkd align_tail +0.020 [+0.014, +0.025], norm_ratio −0.003 (uncertain).
- 읽기 (H-A72+73+74 combined): MaskedKD's low cub_lt tail is not bias, features, or norm, but the direction of tail-class head rows (alignment with that class's features) (not causal).

###### H-A75 (R364, 13:40) L870-876
- prereg 777858f → analysis_cub_lt_target_purity_1104_133739_6b04 (18 s). Does the tail-class column purity of masked-teacher soft labels follow tail head-row alignment? (K=29, 21 runs + full.)
- P1 참: Spearman(purity_tail, align_tail) 0.78 [0.44, 0.94]. P2 참: v1 − maskedkd purity_tail +0.118 [+0.061, +0.174].
- 단서: row-side t_acc_tail is also 0.80 (little new information). Teacher-region rules (teacher_topk, v0, attn) have lower purity than maskedkd but not lower tail (purity vs val tail 0.45). Only among student-side rules does "purity → head row alignment → tail" line up (not causal, measured on val).

###### H-A76 (R365, 13:50) L862-868
- prereg 8992bbf → analysis_cub_lt_offtarget_fidelity_1104_134712_6b8a (15 s). Is the remaining H-A75 mismatch due to off-target class relation preservation (off-target KL to full teacher)? (K=29, 21 runs.)
- P1 거짓 (opposite): teacher_topk − maskedkd off_kl_tail +0.452 [+0.279, +0.625] → the teacher region preserves off-target relations less.
- P2 거짓: Spearman(−off_kl_tail, val tail) 0.46 [0.06, 0.79].
- 기록: −off_kl_tail vs q_y_tail 0.98 → same information as correct-class probability. No val summary of masked-teacher output (correct prob, column purity, off-target distribution, total KL) explains the teacher-region rule's tail. The mismatch is left open; val-based digging stops here (the remaining candidate is the train/augmentation side).

###### H-A77 (R366, 14:00) L853-860
- prereg 2586f64 → analysis_cub_lt_aug_targets_1104_135628_0c83. Does the teacher-region rule's masked-teacher target deficit shrink under the training view (RandomResizedCrop 0.08–1 + flip, 2 fixed views per image, teacher map warped like the cache), applied to val images? (K=29, 21 runs.)
- P1 참: (teacher_topk − maskedkd q_y_tail) aug − clean +0.080 [+0.056, +0.104] (clean −0.105 → aug −0.025). v0 − maskedkd flips to +0.028 [+0.002, +0.054] under aug.
- P2 참: Spearman(q_y_tail_aug, val tail) 0.69 [0.42, 0.89] vs clean 0.44; difference +0.25 [−0.01, +0.59] (uncertain).
- 읽기: much of the H-A71~76 mismatch is a view difference. Under the training view, maskedkd's masked-teacher correct probability drops most (0.528 → 0.400). Limits: partial augmentation, 2 views, val images. Policy (L860): future masked-teacher analyses use the training view as well as clean.

###### H-A78 (R367, 14:10) L844-851
- prereg 54350b6 → analysis_cub_lt_aug_targets_all_1104_140518_2466 (27 s). Moves H-A77 to the main metric (mean accuracy): does all-class masked-teacher correct probability rank run val accuracy?
- P1 참: Spearman(q_y_all_aug, val_acc) 0.70 [0.45, 0.89] > clean 0.56; difference +0.13 [−0.02, +0.33] (uncertain).
- P2 참: (teacher_topk − maskedkd q_y_head) aug − clean +0.049 [+0.010, +0.088] → the view difference is not limited to tail.
- 기록: rollout's (all blocks) advantage shrinks under the training view (aug − clean −0.038 [−0.064, −0.013]). val_acc − maskedkd: v1 +3.50 [+0.60, +6.40], lateroll +2.94 [+0.90, +4.99]. Limit: teacher_topk's masked teacher is seed-independent, so the paired CI reflects only maskedkd variance.

###### H-A79 (R368, 14:20) L835-842
- prereg 870ce4f → analysis_wb_aug_targets_1104_141452_e3d5. Waterbirds K=29 s1-3, 6 arms, 18 runs.
- P1 참: Spearman(worst-group q_y aug, val WGA) 0.65 [0.24, 0.94] > clean 0.44; difference +0.21 [−0.12, +0.71] (uncertain).
- P2 참: v0 − teacher_topk worst-group q_y aug +0.062 [+0.038, +0.086] (smaller than clean +0.131).
- 기록: v0 − lateroll worst-group q_y clean +0.044 (uncertain) → aug +0.231 [+0.167, +0.295], consistent with v0's WGA advantage over lateroll (H-A57). Teacher-region rules rise under aug; student-side rules (rollout, v1, lateroll) fall. Main-metric Spearman(q_y_all, val_acc) is clean 0.38, aug 0.32, both weak.

###### H-A80 (R369, 14:30) L826-833
- prereg 3de1535 → analysis_aircraft_aug_targets_1104_142404_36f5. Aircraft K=29 s1-3, 6 arms, 18 runs ("범용성 기준 데이터셋").
- P1 거짓: Spearman(q_y_all aug, val_acc) 0.51 [−0.02, 0.84] < clean 0.57; difference −0.06 [−0.23, +0.07] (uncertain) → the training-view ranking advantage was seen only on cub_lt; not used as a general rule.
- P2 참: (teacher_topk − maskedkd q_y_all) aug − clean +0.054 [+0.012, +0.097] → the teacher-region rule's deficit shrinkage has the same direction in all three stages.
- 기록: maskedkd's masked-teacher correct probability drops most under the training view (0.418 → 0.292). Per-arm val_acc − maskedkd all have CIs including 0. The training-view line (H-A77~80) is closed.

###### H-A81 (R370, 14:40) L818-824
- prereg 664e808 → analysis_aircraft_feedback_snapshots_1104_143412_446a. Aircraft final s1-3 maskedkd@29·full@196·ce, 9 runs × e25·e50·final; the MaskedKD rule (last-block CLS top 29) is applied to all students. Gate-3 question (loop vs inherited) at representation level, without training.
- P1 거짓 (opposite direction): final maskedkd − full cov +0.014 [−0.012, +0.039] (uncertain).
- P2 거짓: difference final − e25 −0.001 [−0.027, +0.024].
- 읽기: on Aircraft, self-selection training does not detach attention from teacher evidence → "물려받음" side (like cub_lt). 기록: at e25 the maskedkd side has higher cov and masked-teacher t_acc (+0.015, +0.071; CIs exclude 0). Only ce moves away from the evidence during training (−0.019 [−0.033, −0.006]).

###### H-A82 (R371, 14:45) L810-816
- prereg 43fdbc7 → analysis_cub_lt_feedback_snapshots_1104_144312_9be8. cub_lt final s1-3 maskedkd@29·maskedkd_frozen@29·full@196·ce, 12 runs × e25·e50·final (CUB has no K=29 final, hence cub_lt).
- P1 거짓: final maskedkd − frozen cov +0.0014 [−0.0022, +0.0049] (uncertain).
- P2 거짓: difference final − e25 −0.0023 [−0.0087, +0.0040].
- 읽기: "inherited" at representation level too; same direction as H-A66 and the same answer as Aircraft H-A81. 기록: maskedkd − full cov +0.0038 [+0.0032, +0.0043], q_y +0.049 [+0.022, +0.075]. Limit: all arms have cov 0.176~0.183 (uniform 0.148) → the last-layer rule does not strongly follow teacher evidence in any student. The representation-level feedback line (H-A81·82) is closed.

###### H-A83 (R372, 14:55) L802-808
- prereg ca22080 → analysis_wb_feedback_cov_1104_145250_e90f (28.8 s). Positive control on Waterbirds (where the behavioral loop existed): final s1-3 maskedkd@29·maskedkd_frozen@29·full@196·ce, 12 runs × e25·e50·final.
- P1 참: final maskedkd − frozen cov overall −0.0052 [−0.0077, −0.0027].
- P3 참: group 2 −0.0051 [−0.0075, −0.0027].
- P2 거짓: difference final − e25 −0.0002 [−0.0090, +0.0085].
- 읽기: the measurement can see the loop → the "inherited" reading of H-A81·82 is kept (cub_lt CI width is similar, so a −0.005 effect would have been visible). 기록: group-2 masked-teacher t_acc maskedkd − frozen −0.198 [−0.237, −0.159], already present at e25 (−0.193); the loop forms before e25 (same side as H-A54).

###### H-A84 (R373, 15:05) L794-800
- prereg cf57201 → analysis_wb_cov_adjusted_gap_1104_150123_719c. Same 6 maskedkd@29·frozen@29 final runs as H-A83.
- P1 참: group-2 cov-adjusted q_y difference −0.152 [−0.207, −0.097], ≈ raw −0.156 (adjusted − raw +0.004 [−0.002, +0.011]).
- P2 참: within maskedkd runs Spearman(cov, q_y) 0.113 [0.032, 0.193] (weak).
- 읽기: the loop changes the content of kept tokens, not the teacher-evidence mass → caveat on the H-A81·82 "no cov difference → inherited" reading (the cub_lt conclusion stands, because masked-teacher t_acc is also higher on the maskedkd side). The two students' 29-token Jaccard is 0.36~0.52.

###### H-A85 (R374, 15:15) L786-792
- prereg c8f9488 → analysis_wb_swap_marginal_1104_151017_a32a. Same 6 runs.
- P1 참: group-2 marginal contribution of online-only tokens d_M −0.144 [−0.157, −0.131].
- P2 거짓: frozen-only tokens d_F +0.012 [−0.040, +0.064] (uncertain).
- 읽기: tokens pulled in by the loop carry opposite-class evidence in the minority group (active harm). In group 0 the same-side tokens help more than frozen-side ones (d_F − d_M −0.030). Consistent with "background tokens", but unconfirmed (no FG/BG labels).

###### H-A86 (R375, 15:25) L778-784
- prereg 3f441e7 → analysis_wb_swap_position_1104_151937_1606. Same 6 runs. Grid center distance is used as a proxy (the analysis API has no file access to CUB bounding boxes; the proxy is used in statistics only, not in masks).
- P1 참: group 2 dist(M∖F) − dist(F∖M) +0.135 [+0.070, +0.201].
- P2 참: group 2 Spearman(dist(M∖F), d_M) −0.201 [−0.327, −0.076].
- 읽기: loop-pulled tokens sit toward the edges, consistent with background (proxy). The outward shift is largest in majority group 0 (+0.229), where the same tokens help the teacher → consistent with the shortcut (background) reading. The H-A83~86 Waterbirds loop-content line is closed.

###### H-A87 (R376, 15:35) L770-776
- prereg 9b98c84 → analysis_cub_lt_swap_position_1104_152849_2393. Negative control on cub_lt (no loop there); same 6 cub_lt runs as H-A82.
- P1 참: overall dist(M∖F) − dist(F∖M) −0.020 [−0.057, +0.016] (uncertain).
- P2 참: tail −0.050 [−0.117, +0.018].
- 읽기: the outward shift is large only on Waterbirds, where the loop existed → the H-A86 background reading is kept. On cub_lt, online-only tokens also help the teacher (d_M +0.112). The Waterbirds loop-content line (H-A83~87) is closed.

###### H-A88 (R377, 15:45) L762-768
- prereg c8f3e5e → analysis_wb_selector_position_1104_153811_20e4. Same 18 Waterbirds K=29 runs as H-A79.
- P1 거짓: Spearman(group-2 dist, val WGA) −0.31 [−0.70, +0.26] (uncertain).
- P2 참: v0 − maskedkd group-2 dist −0.094 [−0.140, −0.047].
- 읽기: center distance does not set selector ranking. teacher_topk keeps as many outer tokens as maskedkd (0.547 vs 0.574), yet WGA 64.4. v0 − lateroll has no distance difference (+0.003), yet WGA +8.77. → the teacher-region filter's share is not about position. The position-proxy line (H-A86~88) is closed.

###### H-A89 (R378, 15:55) L754-760
- prereg 64525c7 → analysis_wb_filter_marginal_1104_154650_cd6f. v0@29 and lateroll@29 final s1-3, 6 students.
- P1 거짓 (opposite): in the v0 student, the lateroll tokens that the filter removes raise group-2 masked-teacher q_y (d_L +0.128 [+0.096, +0.160]).
- P2 거짓 (opposite): the filter's harm d_V − d_L is larger in group 2 than group 0 (−0.096 [−0.131, −0.060]).
- Outside the three cases of the registered interpretation rule → facts only: the filter lowers masked-teacher correct probability rather than preserving it, yet v0 has the highest WGA → v0's gain is not explained by q_y preservation. Unregistered record: applying the unfiltered lateroll rule to the v0 student gives group-2 q_L +0.175 [+0.104, +0.246] above the lateroll student → v0 training seems to change student attention itself (추정).

###### H-A90 (R379, 16:05) L746-752
- prereg 3972a60 → analysis_wb_filter_snapshots_1104_155628_6d71. Same 6 runs × e25·e50·final.
- P1 참: group-2 q_L difference (v0 student − lateroll student) is already +0.097 [+0.044, +0.150] at e25.
- P2 거짓: final − e25 +0.078 [+0.052, +0.104] → the difference grows (mainly e25→e50; e50 +0.169).
- 읽기: v0 training changes student attention before e25, and the gap grows later. The lateroll student's group-2 q_L falls during training (0.559 → 0.510), while the v0 student's holds (0.656 → 0.685). The students' own group-2 accuracy difference is e25 −0.028 (uncertain), final +0.088 [+0.041, +0.135] → the attention difference appears before the accuracy difference (direction only).

###### H-A91 (R380, 16:20) L738-744
- prereg 076ac16 → analysis_cub_lt_filter_snapshots_1104_160528_ffe5. cub_lt v0@29 (3) and lateroll@29 (3), e25·e50·final.
- P1 거짓 (opposite, small): tail q_L difference (v0 − lateroll) final −0.011 [−0.020, −0.003].
- P2 참: smaller than Waterbirds group 2's +0.175.
- 읽기: the attention effect of v0 training is dataset-dependent. The teacher-ward shift appears only on Waterbirds, where v0 raised WGA — consistent with the behavioral result (H-A67).

###### H-A92 (R381, 16:20) L730-736
- prereg d0081f9 → analysis_aircraft_filter_snapshots_1104_161434_157c. Aircraft v0@29 (3) and lateroll@29 (3), e25·e50·final, val 700.
- P1 참: overall q_L difference (v0 − lateroll student) final +0.001 [−0.036, +0.038] (uncertain).
- P2 참: less than half of the Waterbirds group-2 +0.175.
- 읽기: H-A90's difference appears only on Waterbirds; across the three stages, the attention effect of v0 training is tied to shortcut data (direction only). **For the main question (mean accuracy + FLOPs), v0 adds nothing over lateroll.** The v0 attention line (H-A89~92) is fully closed.

###### H-A93 (R382, 16:35) L722-728
- prereg ec6484b → analysis_aircraft_inverted_u_1104_162332_2b9a. Revisits the mentor question from QUEUE 11-01 2단계 (inverted U) on Aircraft, outside CUB (H4). Aircraft CE·Full@196 final s1-3, 6 students, val 700.
- P1 참 (not an inverted U): KD gain by quintile of CE student–teacher rollout agreement [2.62, 0.71, 3.10, −0.48, 2.62]%p; middle − Q1 −1.51 [−5.48, +2.24], middle − Q5 −1.51 [−4.79, +1.82] (both uncertain). Spearman(agreement, gain) −0.008.
- 읽기: same as CUB H4 — on two accuracy datasets, attribution agreement does not predict per-image KD gain.

###### H-A94 (R383, 16:40) L713-720
- prereg a7b52bd → analysis_aircraft_gain_teacher_conf_1104_163219_24af. Same CE·Full@196 s1-3 students as H-A93, val 700.
- P1 거짓: KD gain by teacher max-probability quintile [−0.24, 3.81, 2.14, 1.19, 1.19]%p; Q1 − Q5 −1.43 [−4.89, +1.95] (uncertain); Spearman −0.037.
- 기록: gain on teacher-correct images +1.97 %p, on wrong images +0.42 %p. Val acc differs from H-A93 by a few images (apparently an attention-path difference).
- 읽기: "teacher 확신 분위 양 끝의 KD 이득 차이는 불확실하다"; single-image values (agreement, confidence) cannot predict where the gain comes from.

###### H-A95 (R384, 16:50) L704-711
- prereg 6d449ea → analysis_aircraft_mask_cost_fidelity_1104_164143_f8c7. Aircraft maskedkd@29·Full@196·CE final s1-3, 9 runs, val 700. Question: does the masked teacher's KD-signal loss become accuracy loss?
- P1 참: loss (Full − maskedkd) by masked-teacher KL quintile [−1.43, 1.67, 5.00, 3.81, 4.76]%p; Q5 − Q1 +6.19 [+1.72, +11.12] (image bootstrap).
- 단서: mainly Q1 (masked teacher 93% correct) vs the rest; not monotone. Spearman +0.043 [−0.014, +0.128] and per-seed t +7.38 [−7.71, +22.47] both uncertain. KL is confounded with teacher confidence (Spearman −0.33).
- 기록: KD gain (Full − CE) is flat across quintiles (~1.9 %p), so in Q3~Q5 maskedkd is below CE (direction only). KD seems harmful when the masked teacher gives wrong soft labels (추정).

###### H-A96 (R385, 16:55) L696-702
- prereg d52f439 → analysis_aircraft_lateroll_cost_fidelity_1104_165052_3d58. maskedkd@29·lateroll@29·Full@196 final s1-3, 9 runs, val 700. Does same-cost lateroll@29 shrink H-A95's loss quintiles?
- P1 거짓: gain (lateroll − maskedkd) by maskedkd masked-teacher KL quintile [−2.14, 3.10, −0.71, 5.00, −0.71]%p; Q5 − Q1 +1.43 [−2.95, +5.89] (uncertain); per-seed t +4.05 [−1.08, +9.17] (uncertain).
- 기록: in Q5, lateroll's masked teacher is far more faithful (39.5% vs 9.8% correct), yet the student gain is −0.71 %p → per-image teacher-signal recovery does not carry over to same-image student accuracy (direction only). By lateroll's own KL quintile, loss Q5 − Q1 is +5.00 [+0.40, +9.85] (same shape as H-A95); may be confounded with image difficulty.

###### H-A97 (R386, 17:05) L687-694
- prereg 6f45bc1 → analysis_cub_mask_cost_fidelity_1104_165915_959e. CUB maskedkd@29·Full@196·CE final s1-3, 9 runs (all dataset = cub confirmed), val 600. Replication of H-A95 on a second accuracy dataset.
- P1 참: loss by quintile [−0.83, −0.83, −0.28, 4.44, 5.00]%p; Q5 − Q1 +5.83 [+0.37, +11.62] (image bootstrap) → H-A95 reproduced on CUB.
- 단서: Spearman +0.069 [−0.005, +0.160] and per-seed t +5.56 [−4.86, +15.98] uncertain. KL is confounded with teacher confidence (Spearman −0.46). In Q4·Q5 the maskedkd student is below CE (direction only, as on Aircraft).
- 읽기: on two accuracy datasets, MaskedKD's loss sits on images where the masked teacher gives wrong soft labels. Because same-cost lateroll did not move that location (H-A96), it may be confounded with image difficulty (추정).

###### H-A98 (R387, 17:15) L678-685
- prereg 07eadfd → analysis_cub_mask_cost_fidelity_strat_1104_170817_ab9d. Same CUB 9 runs, val 600. Removes the difficulty confound from H-A97.
- P1 참: within Full-teacher confidence terciles, MaskedKD@29 loss of the high-KL half − low-KL half, stratum-mean D = +5.00 [+1.92, +8.14]%p (image bootstrap). Per stratum +8.33, +5.67, +1.00. Confidence is nearly equal across the halves.
- Same direction: per-seed t +5.89 [+3.23, +8.55]; CE-correct strata D +7.23 [+0.68, +13.82]. Uncertain: partial Spearman +0.077 [−0.008, +0.152].
- 읽기: H-A97's coupling is not explained by teacher confidence (difficulty) alone; the masked teacher's soft-label loss itself couples with MaskedKD loss (추정, not causal).

###### H-A99 (R388, 17:20) L669-676
- prereg 663b9ce → analysis_aircraft_mask_cost_fidelity_strat_1104_171636_5a44. The H-A95 9 Aircraft runs, val 700 (H-A98 stratification on Aircraft).
- P1 거짓: stratum-mean D = +3.26 [−0.19, +6.65]%p (uncertain). Per stratum +0.60, +6.61, +2.56.
- Uncertain: per-seed t +2.50 [−11.60, +16.59] (seed 3 −1.98); partial Spearman +0.025 [−0.025, +0.126]. Auxiliary CE-correct strata D +4.97 [+0.13, +9.67] (기록).
- 읽기: whether the H-A98 CUB result reproduces on Aircraft is unknown (same direction). "이 결합 줄(H-A95~99)은 두 데이터 결과가 갈려 여기서 멈춘다."

###### H-A100 (R389, 17:30) L660-667
- prereg 59ce071 → analysis_cub_lateroll_cost_fidelity_1104_172528_2a3c. CUB maskedkd@29·lateroll@29·Full@196 final s1-3, 9 runs (lateroll dataset = cub confirmed), val 600. H-A96 on CUB.
- P1 거짓: gain (lateroll − maskedkd) by KL quintile [−0.28, −0.56, 0.83, 2.78, 2.50]%p; Q5 − Q1 +2.78 [−1.86, +7.72] (uncertain); Spearman +0.038 [−0.078, +0.090] (uncertain).
- 기록: per-seed t +2.78 [+0.39, +5.17] (above 0). In Q5, lateroll's masked-teacher accuracy is 43.1% vs maskedkd's 8.9%. The direction leans more toward high-KL images than on Aircraft (+1.43).
- 읽기: on both datasets, per-image fidelity cannot locate the lateroll gain.

###### H-A101 (R390, 17:40) L651-658
- prereg 35027f4 → analysis_cub_lt_lateroll_cost_fidelity_1104_173507_2b0e. cub_lt maskedkd@29 and lateroll@29 final s1-3, 6 runs, val 600 (tail 300).
- P1 거짓: within tail, gain (lateroll − maskedkd) by maskedkd masked-teacher KL quintile [+5.56, −2.22, +9.44, +5.56, +10.56]%p; Q5 − Q1 +5.00 [−3.12, +12.76] (uncertain).
- 기록: per-seed t +6.11 [+3.72, +8.50] (above 0); tail − head mean gain +5.67 [+2.33, +8.89] (head gain +0.11); the tail gain is still +5.56 in Q1 (masked teacher 98% correct).
- 읽기: across three datasets, per-image fidelity cannot locate the lateroll gain. The lateroll gain-location line (H-A96·100·101) is closed.

###### H-A102 (R391, 17:50) L642-649
- prereg 854769c → analysis_cub_lt_lateroll_tail_feature_1104_174430_706d. Same 6 cub_lt runs as H-A101, val 600 (tail 300); NCM uses leave-one-out (3 val images per class). Question: does the tail gain come from student features?
- P1 거짓: tail mean LOO-NCM gain (lateroll − maskedkd) 0.00 [−2.33, +2.56]%p (uncertain).
- 기록 (not a registered claim): logit tail gain on the same images +5.78 [+3.22, +8.44]; logit − NCM +5.78 [+2.00, +9.33]; tail NCM accuracy 54.67 vs 54.67; tail logit accuracy 44.00 vs 49.78; share of tail-image predictions landing on tail classes 68.2% vs 71.3%.
- 읽기 (추정): lateroll's cub_lt tail gain fits a tail bias of the linear head better than a feature difference. This does not claim there is no feature difference (NCM is coarse).
- Next candidate (unregistered): the same probe on CUB (balanced) maskedkd@29 / lateroll@29.

###### Other ids referenced (no new content in range)
- H-W7: ridge place-probe method reused in H-A45 (L1337).
- H4 (CUB inverted-U analysis): H-A93 reproduces it on Aircraft (L724, L727).
- "H-A4x" (L1295): placeholder for the CelebA registration that became H-A58.

###### Off-registration baseline runs (record only, never compared)
- cub_lt_final_grid_k29_s1_1104_074618_a6a8: val acc 58.00, tail 38.0, head 78.0, 13.003 GFLOPs/img (L1031).
- cub_lt_final_center_k29_s1_1104_084157_57ad: acc 61.83, tail 43.33 (L995).
- cub_lt_final_random_k29_s1_1104_103758_b521: val acc 55.83, tail 36.0, head 75.67, 13.003 GFLOPs/img (L950).
- cub_lt_final_grid_k29_s2_1104_113520_5a1e: val acc 54.50, tail 33.0, head 76.0, 13.003 GFLOPs/img (L927).
- Waterbirds tome@29 s2·s3 (R306, L1273): tome@29 WGA 51.38 / acc 90.21 (s1 48.87, s2 54.89, s3 50.38). Recorded (not a verdict): v0 − tome WGA +21.30 [+12.67, +29.93], acc +0.72 [−2.11, +3.55]; maskedkd − tome WGA −12.79 [−22.68, −2.90]. Run ids from submission: waterbirds_final_tome_k29_s2_1103_234725_3539, waterbirds_final_tome_k29_s3_1103_234734_fbbf (L1299).

---------------------------------------------------------------------
##### 2. SETTINGS / PIVOTS
---------------------------------------------------------------------
- R286–R287 (Nov 3 20:25–20:35, L1352-1360): all jobs on the gate-1 and gate-3 registered lists finished; the queue is empty and the GPU at 0%. Remaining: gate 2 (STUCK, cub_lt missing) and the 09:00 KST morning summary. Decision: no new selectors (QUEUE 01:40). A lateroll@Waterbirds control is treated as "adding a method after results" and left to the human.
- R288–R303 (Nov 3 21:10–23:35): **pivot to training-free analyses** using only finished runs (H-A41…H-A56), one per round, because the round instruction says to fill the GPU while QUEUE 01:40 forbids new selectors and adding methods or seeds after results (L1350, L1347, ... L1305).
- R304 (Nov 3 23:50, L1298-1300): **dataset pivot back to training** — QUEUE 08:50: the human prepared cub_lt; gate 2 (H-A39) was submitted with v0 and tome added, plus Waterbirds tome s2·s3.
- R305 (00:15, L1290-1293): QUEUE 08:58·09:03·09:10 arrive; the lateroll control (H-A57) is submitted; RESULTS gets the "게이트 1 사후 관찰" paragraph and the switch to candidate v0 (per QUEUE 08:50).
- R306 (00:20, L1271-1272): **order fix** from QUEUE 09:15 — CelebA first; Waterbirds lateroll after CelebA together with the confirmation batch; the queue must be empty for the CelebA boot. The H-A57 pending jobs were deleted.
- R321 (02:15, L1196): the gate-2 main metric (tail) is hand-computed from val_wga_last because the compare CLI only gives overall accuracy.
- R322 (02:52, L1189): since the CelebA boot failed and won't start with an empty queue, claude deviates from the QUEUE 09:15 order to run H-A57 (the smallest already-registered non-CelebA batch).
- R326 (04:14, L1164-1165): the confirmation batch (H-A59) runs before CelebA for the same reason. Seeds 4·5·6 are submitted as tier "screen" because the harness FINAL_SEEDS only allows 1·2·3 (Waterbirds screen = final recipe, 100 epochs).
- R329 (05:04, L1140-1142): **v0 candidate fails confirmation** (H-A59 불성립) → the decomposition H-A60 is downgraded to a "mechanism record, not a method claim".
- R335–R340 (06:26–07:45): queue kept empty; one cub_lt analysis per round (H-A61…H-A65). L1057: the same analysis family is now 5 rounds old; a decision about running QUEUE 08:58 (4)·(5) before CelebA is flagged.
- R341 (07:47, L1044): **pivot from a 6th same-family analysis back to training**: gate 3 is replicated on cub_lt (H-A66), justified by `maskedkd_frozen` appearing in the QUEUE 08:58 CelebA list.
- R345–R356: cub_lt and Waterbirds control/decomposition training (H-A67 cub_lt lateroll; H-A68 WB lateroll s4-6; H-A69 cub_lt trustfilt_attn; H-A70 cub_lt pure/@20). R355 first left cub_lt pure/@20 as a "human candidate" (L945); R356 submitted them anyway, citing the instruction to queue GPU work and the QUEUE 09:03 list (L934).
- R360 onward (13:05 → 17:50): **training-free analyses only** (H-A71…H-A102), shifting through:
  - cub_lt head/feature analyses (H-A71–76);
  - the training-view / augmented masked-teacher target line (H-A77–80) → policy at L860: measure with the training view as well as clean;
  - representation-level feedback/loop (H-A81–84; Aircraft, cub_lt, Waterbirds);
  - Waterbirds loop content and position (H-A85–88);
  - v0 attention (H-A89–92) → conclusion that **for the main question (mean accuracy + FLOPs), v0 adds nothing over lateroll** (L735);
  - **shift of focus to the main metric (mean accuracy) and accuracy datasets Aircraft/CUB** (H-A92–H-A100). Aircraft is described as the "주 지표(평균 정확도) 데이터" (L732) and the "범용성 기준 데이터셋" (L828);
  - lateroll gain location on CUB/cub_lt (H-A100–102).
- Metric conventions in range: Waterbirds = val WGA (val_wga_last); cub_lt = tail accuracy (stored as val_wga_last); Aircraft/CUB = mean val accuracy. GFLOPs/img are reported per run (lateroll 12.99, maskedkd 12.99, v0/trustfilt 13.34–13.35, teacher_topk 13.35–13.36, full 42.77 (cub_lt), ce 7.64, tome 12.00, K=12 lateroll 10.07, v0@12 10.43, pure ~10.2–10.5, @20 11.80).
- Epochs: 100 epochs ("epoch x/100") for all runs. No epoch change in range.

---------------------------------------------------------------------
##### 3. HUMAN INTERVENTIONS REFERENCED
---------------------------------------------------------------------
- QUEUE 11-04 01:40 KST ("세 게이트"): defined gates 1/2/3; forbids new selectors; "결과를 보고 seed·K·방법을 더하지 않는다". Allows an "분석" (analysis). It also states "v0 필터가 v1보다 나빴다" on CUB/Aircraft (L1357). This is the last QUEUE entry for R286–R303.
- QUEUE 11-01 2단계: the mentor question (inverted U) is revisited in H-A93 (L724).
- QUEUE 11-04 08:50 KST (seen R304, L1298): the human prepared cub_lt (data/cub_lt); submit gate 2 now plus v0 and tome; Waterbirds tome s2·s3; fix the evidence bundle and re-request the gate-1 audit. The audit WGA criterion (WGA main metric, separating registered P1/P2 from post-hoc v0) is used in the caveat. Human commit **064cef4** (audit selector_sha / evidence bundle fix) and data/cub_lt resolved the two earlier STUCK lines (cub_lt prep, audit selector_sha). Per QUEUE 08:50, RESULTS got the "게이트 1 사후 관찰(등록 밖, 주장 아님)" section and the switch to candidate v0 (L1293).
- QUEUE 11-04 08:58 KST: CelebA list (37 jobs with QUEUE 09:03·09:10); item (2) includes `maskedkd_frozen` (P3 on a second bias stage); item (4) = confirmation experiment, Waterbirds K=29 seeds 4·5·6 (→ H-A59); item (5) = Waterbirds tome@29 s2·s3 (finished in round 306). Order: CelebA after gate 2.
- QUEUE 11-04 09:03 KST: v0 decomposition (`trustfilt_attn`, `trustfilt_pure`, `trustfilt`@20) on the CelebA/Waterbirds lists → H-A60 (WB), H-A69/H-A70 (cub_lt). Recording rule: pure − v0 tail ≥ −2 AND pure GFLOPs < 12.99 → "같은 tail을 더 싸게".
- QUEUE 11-04 09:10 KST: the missing control lateroll ("v0 = teacher 영역 + lateroll이라 lateroll 단독 없이는 영역의 몫을 잴 수 없다") → H-A57, H-A67, H-A68.
- QUEUE 11-04 09:15 KST (commit f4efa3d): order fix — CelebA first; Waterbirds lateroll after CelebA together with the confirmation batch; keep the queue empty so the CelebA boot starts. Missed by round 305 (the f4efa3d commit preceded the round-305 commit) → fixed in R306 by deleting the 6 H-A57 pending jobs. Later deviated from in R322/R326/R329/R341/R345/R349/R352/R356, citing the stalled CelebA boot. Later rounds cite "마지막 QUEUE 커밋 09:07 KST" (R336–R379) and "QUEUE 마지막 항목은 09:15 KST" (R380–R391, R347). No new human QUEUE entry after 09:15 KST through R391 (17:50 UTC). L996 says "QUEUE·AUDIT.md 마지막 커밋 00:18 UTC".
- Human-judgment requests by claude: R286/R288 — look at the gate-1 interpretation frame given v0 and H-A41; the lateroll@Waterbirds training decision is left to the human (L1350, L1355). From R305 on, claude repeatedly asks for human action on CelebA data and AUDIT_PROMPT alignment.

---------------------------------------------------------------------
##### 4. INFRA / HARNESS PROBLEMS
---------------------------------------------------------------------
- **CelebA data preparation failure** (the main blocker for this whole range):
  - The loop attempted the CelebA boot at 00:08 UTC Nov 4: "celeba data preparation failed" (BOOT_STATUS); stage2_boot.log's last line is a failure during the HF parquet download → boot STOPPED (L1288, L1187, L1161, L1275).
  - harness.prepare_data is blocked in unattended runs, so claude cannot rerun it (L1295, L1268, L1275, L1161).
  - CelebA was still absent from data/ and the boot still STOPPED through R391 (17:50 UTC) (L643).
  - Consequences: H-A58 (37 jobs) was never submitted; the GPU sat idle for long stretches.
- **GPU idle**:
  - Nov 3: R287 GPU 0%; R288 32 min → R303 177 min idle (L1348 … L1303).
  - Nov 4: R322 >30 min; R326 31 min; R335–R336 queue empty; R336 31 → R341 80 min (L1043); R345 31 min; R349 31 min; R351 empty; R352 31 min; R355 0%; R356 33 min; R359 0%; R360 30 min → R391 315 min (L643).
  - R351 (L974): "GPU를 놀리게 되지만 지시 밖 job을 만드는 것보다 보수적이다."
- **Harness auto-attaching off-registration baseline ("final ref") runs** on submit, which claude deleted before start:
  - R304: 9 pending (grid, center, random) deleted (L1300).
  - R305: 8 (center·grid@29 s1-3, random@29 s2·s3) deleted; rollout/full/random s1 already done (L1292).
  - R322: 8 deleted (L1188).
  - R341: 9 attached (grid·center·random@29 s1–3); 8 deleted; grid s1 already running (L1046).
  - R345: 7 deleted; center s1 already running (L1017).
  - R352: 6 (center·grid·random s2·s3) deleted; random s1 already running (L965).
  - R356: off-registration pending deleted; grid s2 already running (L936).
  - R329/R349: none attached (L1141, L987).
  - Center is called a position-prior rule that the human removed.
- **Harness duplicate block**: re-submitting full@196 s4·5·6 was blocked as a duplicate (same teacher_sha·lr·epoch) → existing screen runs were used (L1162).
- **FINAL_SEEDS restriction**: final tier only accepts seeds 1·2·3 → seeds 4·5·6 run as tier "screen". The human would need to change FINAL_SEEDS for final tier (L1165).
- **Compare CLI limitation**: it outputs overall accuracy only → tail/WGA paired CIs are hand-computed (t, df 2) (L1196; repeated).
- **Analysis API limits**:
  - No file access, so CUB bounding boxes (data/raw/CUB_200_2011/bounding_boxes.txt) can't be read in Waterbirds val order → center-distance proxy (L780, L784).
  - No FG/BG labels (L791, L1307, L1359).
  - No step-0 snapshot (L1310).
  - Only val is exposed, so training augmentation is simulated on val (L855).
- **"무인 라운드에서는 백그라운드 대기가 막혀 있다"** — unattended rounds cannot block-wait on jobs, so verdicts slip to the next round (L952, L958, L980, L1004).
- **Pending jobs / zombie slots**: R341, the 3 frozen jobs were still pending at commit time (only grid s1 running, GPU 89%); plan to check zombie slots with `ps aux` (L1047). Later rounds note "좀비 슬롯 없음" (L1008, L956, L978).
- **H-A57 pending-json deletion** in R306 because QUEUE 09:15 was missed due to commit ordering (f4efa3d before the round-305 commit) (L1271-1272).
- **Bookkeeping error**: an H-A68 result sentence was wrongly appended to the PROPOSALS H-A69 submission line; a memo was added, not deleted (L943).
- Note (not a bug): identical WGA 69.92 for trustfilt s4 and s5 comes from the same group-2 correct count (L1151).
- Val acc differs by a few images between H-A93 and H-A94 (attention path difference) (L718).
- Timing quirk: the R313 timestamp is written "01:3x UTC" (L1235).
- Training speeds noted (not problems): 9.2–27 s/epoch. pure was slow at 27 s/epoch (mean_kept ≈ 11, variable per image) (L1128).

---------------------------------------------------------------------
##### 5. AUDIT EVENTS
---------------------------------------------------------------------
- Before R304: two STUCK lines (cub_lt prep, audit selector_sha) — unchanged and not retried R286–R303 ("위 두 STUCK 그대로(재시도·재요청 안 함)"). Both resolved at R304 by human action (data/cub_lt, 064cef4) and removed (L1298).
- R304 (Nov 3 23:50 UTC, L1301): **gate-1 P1 audit re-request** (H-A37 v1 − teacher_topk −2.01 [−6.32, +2.31], negative) to AUDIT_REQUEST, with the QUEUE 08:50 criterion in the caveat. P2 and v0 were not submitted (AUDIT_PROMPT rejects WGA-only claims before human alignment).
- Result: AUDIT.md (00:06 UTC) → **NEEDS-MORE** (×3 per the first line; L1288 "게이트 1 P1 재요청 → NEEDS-MORE (위 STUCK)"). Becomes the first-line STUCK: no re-request until the human aligns AUDIT_PROMPT (mean accuracy main metric vs WGA criterion conflict).
- R311 (L1247): "AUDIT 마지막 23:50 UTC". R345 (L1014): "AUDIT.md 마지막은 여전히 P1 NEEDS-MORE". L1009: "AUDIT.md 마지막 변경 00:18 UTC".
- R321 (L1196): **no gate-2 audit request**, because of the STUCK (WGA/mean-accuracy criterion conflict); it waits for the human's AUDIT_PROMPT alignment.
- No audit requests for H-A40–56, H-A57 (L1177), H-A59 (L1140), H-A60 (L1100 "STUCK(게이트 1 P1 감사)도 그대로라 감사 요청은 내지 않는다"), H-A61–65, H-A66, H-A67, H-A68 (L972), or later analyses. The stated reason is either "analysis, not a claim" or "첫 줄 STUCK".
- No PASS in range (the first line of the file says "감사 PASS는 아직 없다", from grep).
- Every round from R336 to R391 reports "AUDIT.md 변경 없음".

---------------------------------------------------------------------
##### 6. UNFINISHED / PENDING (not judged in range)
---------------------------------------------------------------------
- **H-A58 CelebA gate** (37 jobs: QUEUE 08:58·09:03·09:10 lists; P1·P2·P3·decomposition) — registered but never submitted; blocked by the CelebA data failure. Every round through R391 waits for "celeba gate submitted".
- **Gate-1 P1 audit** — NEEDS-MORE / STUCK pending the human's AUDIT_PROMPT alignment.
- **Gate-2 (H-A39) audit** — never requested ("감사 전").
- **AUDIT_PROMPT alignment** (WGA vs mean accuracy) — waiting on the human.
- **H-A86 label re-check** — would need FG/BG labels or bounding boxes via the analysis API (L784, L792).
- **Unregistered next candidates** left open:
  - the H-A102 NCM probe on CUB (balanced) maskedkd@29 / lateroll@29 (L649);
  - cub_lt K=12 training (rejected, L896);
  - the H-A76 mismatch, explicitly "열린 채로 둔다" (L867).
- **v0 claim**: not confirmed (H-A59 불성립), so it stays a post-hoc observation; v0 is never promoted to a claim.
- **R355 candidate**: cub_lt pure/@20 "left for human" — executed in R356 anyway.

---------------------------------------------------------------------
##### 7. POSITIVE OR NEUTRAL FINDINGS (held / 성립 / 참)
---------------------------------------------------------------------
- **Gate 1 P2**: v1 − maskedkd WGA +23.81 [+22.73, +24.89] 성립 (Waterbirds). v1 ≈ rollout (+0.25) → "처방은 rollout".
- **Gate 3**: online maskedkd − frozen −22.81 [−26.69, −18.93] → "고리" 성립 on Waterbirds (i.e. online MaskedKD is much worse than the frozen-student selector).
- **Gate 2**:
  - P1 v1 − maskedkd tail +6.33 [+1.72, +10.94] 성립;
  - P2 v1 − teacher_topk +4.22 (mean > 0 성립, CI includes 0);
  - Full − CE +8.11 [+4.66, +11.57];
  - rollout-family (v1, rollout) best tail on cub_lt.
- **v0 on Waterbirds** (post-hoc, seeds 1-3): v0 − teacher_topk +8.27 [+6.41, +10.13], − rollout +10.52, − Full +5.26 at 0.31× cost. Also at K=12: v0 − maskedkd +41.10 etc. (L1353, L1357). Not reproduced on seeds 4-6 (H-A59).
- **Teacher region on top of lateroll (Waterbirds)**:
  - H-A57: v0 − lateroll +8.77 [+4.07, +13.47] (K=29), +17.04 [+14.19, +19.89] (K=12);
  - H-A68: s4-6 +7.76 [+3.06, +12.47];
  - not on cub_lt (H-A67 −2.44).
- **lateroll vs maskedkd** (strong, same cost 12.99 GFLOPs):
  - Waterbirds WGA +25.31 [+19.92, +30.71] (K=29), +24.06 [+15.92, +32.21] (K=12);
  - cub_lt tail +5.78 [+1.52, +10.04], cub_lt overall acc +2.94 [+0.90, +4.99];
  - cub_lt val_acc − maskedkd: lateroll +2.94 [+0.90, +4.99], v1 +3.50 [+0.60, +6.40] (H-A78);
  - CUB per-seed t +2.78 [+0.39, +5.17] (H-A100);
  - cub_lt tail per-seed t +6.11 [+3.72, +8.50] (H-A101).
- **cub_lt region**: H-A69 attn − v0 −0.11 [−1.83, +1.60] → "영역이 전부" on cub_lt.
- **Waterbirds region**: H-A60 attn − v0 −3.51 → lateroll is also needed.
- **Rollout beats last-layer attention / mechanism findings (Waterbirds)**:
  - H-A40: the masked teacher under MaskedKD tokens is 0.21 correct vs 0.49 (v1) in group 2;
  - H-A52/H-A55/H-A56: the last-block CLS rule picks ~12 tokens that pull the teacher toward landbird (+0.236), and rollout pulls less;
  - H-A46: DFR head refit removes method WGA differences (sd 10.86 → 0.99; maskedkd 38.59 → 86.22);
  - H-A47: a threshold alone gives sd → 1.64;
  - H-A48: ρ +0.88 between target skew and student head skew.
- **Masked-teacher target accuracy ↔ student tail**: H-A62 (Spearman 0.52), H-A71 (0.814 out-of-sample), H-A75 purity-alignment 0.78, H-A61 P3 0.68.
- **Training-view analysis**: H-A77/78/79 P1/P2 참; H-A80 P2 참 (teacher-region deficit shrinks under aug in all three stages).
- **Masked-teacher fidelity ↔ MaskedKD loss coupling**: H-A95 (Aircraft) Q5 − Q1 +6.19 [+1.72, +11.12]; H-A97 (CUB) +5.83 [+0.37, +11.62]; H-A98 (CUB, stratified) +5.00 [+1.92, +8.14]; not on Aircraft stratified (H-A99).
- **Loop measurement validity**: H-A83 (positive control) — cov sees the Waterbirds loop; group-2 t_acc maskedkd − frozen −0.198 already at e25.
- **"Inherited" (not loop) on cub_lt and Aircraft**: H-A66 verdict, H-A81, H-A82.
- **Neutral/negative but informative**:
  - inverted-U not present (H-A93);
  - teacher confidence does not predict KD gain (H-A94);
  - on cub_lt the tail difference sits in head-row direction (H-A72–74);
  - the lateroll cub_lt tail gain is in the head, not NCM features (H-A102);
  - v0 adds nothing over lateroll for mean accuracy + FLOPs on Aircraft (H-A92).
- **Cost-saving variants failed**: pure (WB −4.76, cub_lt −5.11 tail) and @20 (cub_lt v0@20 − v0@29 overall acc −3.33 [−6.23, −0.43]) do not keep robustness more cheaply.

### 부록 C-A (PROGRESS 1–640)

#### notes_A — PROGRESS.md lines 1–640 (inclusive), full read
Source: /Users/choejihu/R2E/Loop-Research-for-MaskedKD/PROGRESS.md (2951 lines total). All 640 lines read with sed in ~40-line pieces; nothing skipped.

##### 0. Orientation (important for the reader)
- The file is REVERSE-CHRONOLOGICAL. L1 = STUCK banner; L3–10 = "14:00 KST 중간 요약" (round 327, written 04:45 UTC, for a 16:00 presentation — it summarizes gates 1/2/3 and H-A57..H-A70 whose detailed entries are BELOW line 640); L12 onward = per-round summaries from round 468 (07:45 UTC 11-05) backward to round 392 (17:55 UTC 11-04) at L632–640.
- Rounds in range: 468 → 392 (77 rounds, one summary each). Rounds 392–424 are UTC 11-04 evening (17:55–23:50 UTC); rounds 425–468 are UTC 11-05 (00:00–07:45 UTC). (UTC→KST +9: e.g. round 468 = 16:45 KST 11-05; round 392 = 02:55 KST 11-05.)
- Throughout this whole range the GPU training queue is EMPTY (idle 325 min at round 392 → ~1151 min at round 468), CelebA boot is STOPPED (00:08 UTC 11-04 "celeba data preparation failed"), no new human QUEUE instruction after 09:15 KST 11-04, AUDIT.md unchanged. Every round the agent submits only a short pre-registered ANALYSIS (no training), citing: new selectors banned (QUEUE 01:40 / 09:15), adding K/seed after seeing results banned, CelebA list cannot be submitted before boot, short analyses don't block CelebA boot.
- Standard statistics: same-seed paired differences, t 95% CI (df 2) for training results; analyses mostly image-bootstrap CIs. Main metric: val WGA on Waterbirds, tail accuracy on cub_lt.
- Every analysis entry follows the pattern "사전 등록(커밋 X) 뒤에 제출 … 결과는 한 번만 기록 … RESULTS '분석에서 배운 것'과 PROPOSALS에 적었다".
- Common symbols: v0 = trustfilt (teacher-region filter + lateroll); v1 = registered candidate (rollout-family); lateroll = late-block (6–11) rollout of student; maskedkd = student last-block CLS attention (MaskedKD); teacher_topk = teacher's own top-K; frozen = MaskedKD with mask from a non-updating student; K=29 ≈ 12.99 GFLOPs (stated in H-A67); G = masked-teacher signal fidelity; dG/dS = signal/student differences; C = image-level contrast; iso-KL budget = tokens MaskedKD needs to match lateroll@29 KL.

====================================================================
##### 1. HYPOTHESES / METHODS (ascending id; every id that has a result/claim in L1–640)
====================================================================

###### 1a. Training-gate hypotheses (only in the L3–10 mid-summary, round 327; detailed records are below L640)

**H-A37 — Gate 1 (Waterbirds final K=29, 3/3 seed)** — L1, L5
- P1: v1 − teacher_topk WGA −2.01 [−6.32, +2.31] → 불성립 (차이는 불확실).
- P2: v1 − maskedkd +23.81 [+22.73, +24.89] → 성립.
- MaskedKD WGA 38.6; other selections (rollout, teacher_topk, v1) 62~64.
- Audit: P1 claim is the STUCK audit item (see §5).

**Gate 1 post-hoc (등록 밖, 주장 아님) — v0 = trustfilt** — L6
- v0 WGA 72.68. v0 − teacher_topk +8.27 [+6.41, +10.13]; v0 − Full@196 +5.26 [+3.40, +7.12] (GFLOPs 0.31× of Full); v0 − tome +21.30 [+12.67, +29.93].

**H-A57 — v0 vs lateroll (Waterbirds)** — L6
- v0 − lateroll K=29 +8.77 [+4.07, +13.47]; K=12 +17.04 [+14.19, +19.89] → v0's share is the teacher-region filter, not lateroll.

**H-A59 — confirmation of v0 (Waterbirds seed 4·5·6)** — L6 (6/6 done; verdict 05:05 UTC update)
- v0 − teacher_topk WGA +6.01 [−0.46, +12.48] (all three seeds positive, CI lower < 0); v0 − full +3.00 [−9.25, +15.26].
- Verdict: 불성립 → registered wording "게이트 1의 v0 우위는 seed 4·5·6에서 재현되지 않았다". v0 stays a post-hoc observation.

**H-A60 — v0 decomposition (Waterbirds)** — L6 (9/9, judged round 335)
- attn − v0 −3.51 [−5.67, −1.35] → "lateroll도 필요"; pure − v0 −4.76 [−7.61, −1.91] → not the same robustness more cheaply.

**H-A68 — lateroll control (Waterbirds seed 4·5·6)** — L6 (3/3, round 351, 기록)
- v0 − lateroll WGA +7.76 [+3.06, +12.47] → teacher region adds on top of lateroll at seeds 4–6 too (same direction as H-A57); clean acc diff −0.06 [−1.53, +1.41] (불확실).

**H-A38 — Gate 3 (Waterbirds K=29, 3/3): online vs frozen MaskedKD ("고리"/loop)** — L7
- online maskedkd − frozen −22.81 [−26.69, −18.93] → "고리" 성립 (following the student's last-layer attention during training creates the minority-group collapse).
- frozen − rollout −0.75 [−9.30, +7.80] (불확실). frozen costs 1.18× → mechanism test only.

**H-A66 — Gate-3 retest on cub_lt** — L7 (3/3, updated round 344)
- online − frozen tail +2.22 [−1.22, +5.66] → 불성립 (불확실), mean ≥ 0 → registered wording "cub_lt에서는 물려받음에 가깝다".
- frozen − rollout tail −7.00 [−10.00, −4.00]. Conclusion: "고리" seen only on Waterbirds.

**H-A39 — Gate 2 (cub_lt final K=29, 24/24, tail accuracy)** — L8
- P1 v1 − maskedkd +6.33 [+1.72, +10.94] → 성립.
- P2 v1 − teacher_topk +4.22 [−0.63, +9.08] → "평균 > 0으로 성립(CI 0 포함)".
- P3 v0 − maskedkd +3.33 [−3.44, +10.11] → 불성립 (불확실) → v0 post-hoc observation not reproduced on cub_lt.
- Full − CE tail +8.11 [+4.66, +11.57].

**H-A67 — lateroll control (cub_lt)** — L8 (3/3, round 348, 기록)
- v0 − lateroll tail −2.44 [−4.96, +0.07] → 불확실 (mean negative; opposite direction to Waterbirds H-A57 +8.77).
- lateroll − maskedkd +5.78 [+1.52, +10.04] (same 12.99 GFLOPs).

**H-A69 — v0 decomposition (cub_lt)** — L8 (3/3, round 355, 기록)
- trustfilt_attn − v0 tail −0.11 [−1.83, +1.60] → "영역이 전부" (±3 rule); attn − maskedkd +3.22 [−3.83, +10.27] (불확실).

**H-A70 — v0 decomposition (cub_lt)** — L8 (6/6, round 359, 기록)
- pure − v0 tail −5.11 [−10.63, +0.41] (10.54 GFLOPs/img) → not "same tail cheaper"; v0@20 − pure +0.67 [−6.70, +8.03] (불확실).

**Two-stage direction summary** — L9: "MaskedKD가 소수/꼬리 그룹에서 가장 나쁘다" same direction on Waterbirds and cub_lt; best method differs (Waterbirds v0, cub_lt v1).

###### 1b. Referenced-only ids (mentioned in range, result recorded elsewhere/below L640)
- H-A33: Caltech-256 held-out submission; not submitted because human put candidate freeze on hold (QUEUE 11-03 23:30) — L257.
- H-A102: cub_lt tail logit-vs-NCM probe; its direction (logit-side gain on cub_lt tail) is cited as opposite to H-A103/H-A104 — L628, L637, L639 (its own entry is L644, outside range).
- H-A100: cited for "+2.78" which was actually its Q5 − Q1 seed t (correction in H-A103) — L638; also source runs for H-A103.
- H-A97 / H-A95: logit Q5 − Q1 reproduced in H-A109/H-A110 (L588–589); H-A97 runs reused by H-A105.
- H-A96: runs reused by H-A104. H-A103·104 lateroll − maskedkd NCM +2.6·+2.5 (lower>0) — L601.
- H-C2b (CUB start-block sweep; reason not to redo block sweep, L14; no sink exclusion/no-product average, L105); H-C10 (CUB sink explanation, L137/L140); H-C11 (sinkfree did not translate to accuracy on CUB; also a training selector, L140, L460); H-C20·W23 (Codex IDEA 1 concept coverage already closed there, L322); H-C4/H-C8 (21-run correlation; H-C4 screen seed 0 only, L375, L487); H-C1a·C2a~c (L347); H-C5·C6 (patch-level, L388, L392, L402); H-C14·15 (L415); H-A14 (CUB student closeness / T=1 lateroll NCKD, L217, L505); H-A77 (training crop+flip view; cub_lt picture changed on training view, L177, L241, L244); H-A77~80 (q_y·t_acc, L241); H-A62·H-A71 (cub_lt run-level t_acc, L269, L371); H-A78 (q_y, L257); H-A8·H-A9 (L161); H-A42 (K=29 one-point accuracy, L32); H-A53, H-A51·52, H-A85, H-A40~55 coverage (L406, L442, L397, L456); H-A64·82·91 snapshots (L225); H-A93·98·99 (teacher confidence; overlap reason to drop candidate, L532, L379); H-A101 (cub_lt KL quantile split, L323); H-A2 (Aircraft seed 1 run-level, L371); H-A27 ent (output entropy, L460).

###### 1c. Analysis hypotheses H-A103 … H-A204 (all are ANALYSES on existing runs, not training; verdict wording quoted)

**H-A103 (CUB)** — L632–640; round 392 (17:55 UTC 11-04); commit 5886e7c
- Run: analysis_cub_lateroll_feature_ncm_1104_175316_2b69 (CUB maskedkd@29·lateroll@29 final seed 1·2·3, 6 runs = H-A100 runs, val 600).
- P1 (logit gain − NCM gain) −1.44 [−3.22, +0.22]%p → 거짓 (불확실).
- Record: NCM gain +2.61 [+1.22, +4.00], logit gain +1.17 [−0.22, +2.44]; direction opposite to cub_lt tail (H-A102).
- Correction: registration said "H-A100 logit 이득 +2.78" but +2.78 was H-A100 Q5 − Q1 seed t; real logit gain +1.17; irrelevant to verdict.
- Interp: cub_lt tail logit gain fits long-tail head bias; balanced CUB lateroll features slightly better. Feature/head stem (H-A102·103) closed.

**H-A104 (Aircraft)** — L623–630; round 393 (18:05 UTC); commit 7c68268
- Run: analysis_aircraft_lateroll_feature_ncm_1104_180122_bdc4 (H-A96 runs, 6, val 700).
- P1 logit gain − NCM gain −1.52 [−3.52, +0.38]%p → 거짓 (불확실).
- Record: NCM gain +2.52 [+1.05, +4.10], logit gain +1.00 [−0.52, +2.43]; same as CUB H-A103, opposite to cub_lt tail H-A102.
- Main contrast uncertain all three times → no claim. Stem H-A102~104 closed.

**H-A105 (CUB) — multi-view hypothesis: does Full KD give features something masking loses** — L613–621; round 394 (18:15 UTC); commit 474b509
- Run: analysis_cub_kd_gain_feature_ncm_1104_181011_af48 (H-A97 runs: maskedkd@29·Full@196·CE seed 1·2·3, 9 runs, val 600).
- P1 true: KD gain (Full − CE) NCM +1.78 [+0.39, +3.22]%p. P2 true: masking loss (Full − maskedkd@29) NCM +2.83 [+1.17, +4.56]%p.
- Caveat: seed t CIs include 0 (seed 3: −0.17, 0.00); logit diffs +0.50, +1.50 (CI ∋ 0).
- Reading: NCM maskedkd 66.95 < CE 68.00 < Full 69.78. Not a claim.

**H-A106 (Aircraft)** — L603–611; round 395 (18:25 UTC); commit 8e3e085
- Run: analysis_aircraft_kd_gain_feature_ncm_1104_181920_0135 (9 runs, val 700).
- P1 true: Full − CE NCM +2.05 [+0.62, +3.52]%p (seed t includes 0; seed 3 +0.57). P2 true: Full − maskedkd@29 +3.67 [+1.95, +5.53]%p, seed t [+1.92, +5.42] (all seeds ≥ +2.9).
- Verdict with H-A105: "두 데이터에서 같은 방향". Reading: maskedkd@29 < CE < Full on both datasets.

**H-A107 (CUB) / H-A108 (Aircraft) — lateroll@29 vs CE feature probe** — L594–601; round 396 (18:35 UTC); commit 1d5d4ba
- H-A107 analysis_cub_lateroll_ce_feature_ncm_1104_182901_6742: P1 거짓 lateroll − CE NCM +1.56 [−0.06, +3.28] (seed t [+0.22, +2.89] excludes 0, record only); P2 거짓 Full − lateroll +0.22 [−1.39, +1.84].
- H-A108 analysis_aircraft_lateroll_ce_feature_ncm_1104_182905_5b28: P1 거짓 +0.90 [−0.76, +2.62]; P2 거짓 Full − lateroll +1.14 [−0.38, +2.71]; logit Full − lateroll +1.76 [+0.24, +3.33] (record).
- Not writing "두 데이터에서 lateroll은 특징 이득을 지킨다". lateroll NCM between CE and Full, does not drop below CE (unlike MaskedKD@29). H-A105~108 closed.

**H-A109 (CUB) / H-A110 (Aircraft) — where is feature gain lost (masked-teacher KL quantiles)** — L584–592; round 397 (18:45 UTC); commit 04640da
- H-A109 analysis_cub_mask_loss_ncm_fidelity_1104_183949_19d2: P1 거짓 NCM loss Q5 − Q1 +1.39 [−4.00, +7.25]; logit Q5 − Q1 +5.83 [+0.44, +11.57] (reproduces H-A97).
- H-A110 analysis_aircraft_mask_loss_ncm_fidelity_1104_183953_bf51: P1 거짓 −0.24 [−5.67, +4.95]; logit +6.19 [+1.46, +10.96] (reproduces H-A95).
- Reading: feature NCM loss flat +2~5%p across quantiles; only logit loss concentrates where masked teacher wrong. H-A105~110 closed. Bug: summary verdict logit label string had NCM name (meaning in PROPOSALS; verdict unaffected).

**H-A111 (CUB) / H-A112 (Aircraft) — class margin / NC1** — L575–582; round 398 (18:55 UTC); commit 5eaf6b1
- H-A111 analysis_cub_feature_class_margin_1104_185131_3307: P1 true Full − maskedkd margin(×100) +2.93 [+2.36, +3.49]; P2 true maskedkd − CE −1.45 [−2.00, −0.88]; seed t CIs exclude 0; NC1 maskedkd < CE, vs Full uncertain.
- H-A112 analysis_aircraft_feature_class_margin_1104_185136_2f8a: P1 +3.94 [+3.36, +4.47]; P2 −3.02 [−3.56, −2.49]; NC1 maskedkd largest.
- "두 데이터에서 같은 방향": masked KD@29 shrinks feature class margin below CE. Analysis only.

**H-A113 (CUB) / H-A114 (Aircraft) — feature nearest-other-class vs teacher 2nd class** — L566–573; round 399 (19:10 UTC); commit ba6e92f
- H-A113 analysis_cub_feature_confuser_teacher_1104_190158_17f1: P1 true Full − maskedkd overlap(×100) +2.67 [+0.61, +4.67]; P2 uncertain Full − CE +1.06 [−0.50, +2.61].
- H-A114 analysis_aircraft_feature_confuser_teacher_1104_190202_3ec8: P1 true +3.52 [+1.67, +5.38]; P2 true +2.38 [+0.86, +3.95].
- P1 "두 데이터에서 같은 방향". Masked teacher 2nd class matches full teacher ~30%; maskedkd features stay CE level; CE overlap 40–50%; KD share 1~2%p.

**H-A115 (CUB) / H-A116 (Aircraft) — does lateroll@29 keep confusion structure** — L557–564; round 400 (19:20 UTC); commit eb047c8
- H-A115 analysis_cub_lateroll_confuser_teacher_1104_191217_b588: P1 uncertain Full − lateroll +1.61 [−0.17, +3.50]; P2 uncertain lateroll − maskedkd +1.06 [−0.67, +2.83].
- H-A116 analysis_aircraft_lateroll_confuser_teacher_1104_191222_cc64: P1 true +2.19 [+0.48, +3.91] (lateroll also loses part); P2 uncertain +1.29 [−0.43, +2.91].
- Not writing "lateroll은 전달을 지킨다". Record: logit overlap lateroll − maskedkd +4.2·+4.1 (lower>0). Stem H-A113~116 closed.

**H-A117 (CUB) / H-A118 (Aircraft) — calibration (NLL·ECE)** — L548–555; round 401 (19:30 UTC); commit 925c9e8
- H-A117 analysis_cub_mask_calibration_1104_192252_d0b4: P1 true maskedkd − Full NLL +0.240 [+0.214, +0.267]; P2 true ECE×100 +12.43 [+10.15, +13.72].
- H-A118 analysis_aircraft_mask_calibration_1104_192256_9dbb: P1 +0.280 [+0.251, +0.310]; P2 +10.16 [+7.20, +11.33].
- "두 데이터에서 같은 방향"; seed t CI excludes 0. Masked student worse NLL/ECE than CE; lateroll@29 recovers ~2/3 of NLL loss (maskedkd − lateroll +0.167, lower>0); all students underconfident, maskedkd worst.

**H-A119 (CUB) / H-A120 (Aircraft) — held-out 2-fold temperature scaling** — L539–546; round 402 (19:40 UTC); commit 8603926
- H-A119 analysis_cub_mask_tempscale_1104_193308_c994: P1 true calibrated maskedkd − Full NLL +0.075 [+0.037, +0.115] (31% remains); P2 uncertain ECE×100 −0.82 [−1.86, +1.29].
- H-A120 analysis_aircraft_mask_tempscale_1104_193313_0d08: P1 +0.142 [+0.106, +0.177] (51% remains); P2 −0.78 [−2.09, +1.28].
- P1 same direction; P2 ∋ 0 → not called "모양 손실". All 24 runs T < 1, maskedkd T smallest. All predictions correct. Calibration stem H-A117~120 closed.

**H-A121 (CUB) / H-A122 (Aircraft) — calibration vs K (12·29·49·98)** — L530–537; round 403 (19:50 UTC); commit a67e256
- Candidate "stratify by teacher confidence" dropped (overlap H-A93·98·99).
- H-A121 analysis_cub_mask_k_calibration_1104_194351_020e: P1 true maskedkd@49 − Full NLL +0.039 [+0.020, +0.058] (acc diff −0.06%p uncertain); P2 true @12 − @49 +0.633 [+0.606, +0.661].
- H-A122 analysis_aircraft_mask_k_calibration_1104_194355_c417: P1 uncertain maskedkd@98 − Full +0.004 [−0.011, +0.021]; P2 +0.580 [+0.548, +0.611].
- P2 "두 데이터에서 같은 방향(용량-반응)"; loss boundary between K 49 and 98; CUB @98 seed 1 only.

**H-A123 (CUB) / H-A124 (Aircraft) — calibration across K=29 selectors** — L521–528; round 404 (20:00 UTC); commit 070e387
- Candidate lateroll@49·@98 dropped (runs don't exist).
- H-A123 analysis_cub_selector_calibration_1104_195453_bfaa: P1 maskedkd − rollout NLL +0.123 [+0.105, +0.143] (acc diff −0.22%p uncertain); P2 maskedkd − v1 +0.167 [+0.149, +0.186].
- H-A124 analysis_aircraft_selector_calibration_1104_195457_64c2: P1 +0.122 [+0.100, +0.144]; P2 +0.185 [+0.164, +0.206].
- "두 데이터에서 같은 방향". All K=29 selectors NLL > Full; order v1 < rollout·trustfilt < maskedkd < random < tome; tome most underconfident.

**H-A125 (CUB) / H-A126 (Aircraft) — selector NLL after temperature** — L512–519; round 405 (20:10 UTC); commit 10b0384
- H-A125 analysis_cub_selector_tempscale_1104_200538_5777: P1 maskedkd − rollout +0.053 [+0.021, +0.083] (0.43 remains); P2 maskedkd − v1 +0.068 [+0.044, +0.095].
- H-A126 analysis_aircraft_selector_tempscale_1104_200542_1624: P1 +0.056 [+0.026, +0.086] (0.46 remains); P2 +0.096 [+0.067, +0.126].
- Same direction. tome loss ≈ global temperature; CUB calibrated rollout·v1 − Full uncertain; ECE diffs uncertain.

**H-A127 (CUB) / H-A128 (Aircraft) — non-target shape after calibration** — L503–510; round 406 (20:25 UTC); commit 0806796
- H-A127 analysis_cub_selector_nontarget_shape_1104_201641_fa41: P1 maskedkd − rollout non-target KL +0.120 [+0.093, +0.149]; P2 maskedkd − v1 +0.152 [+0.124, +0.181].
- H-A128 analysis_aircraft_selector_nontarget_shape_1104_201645_aeb1: P1 +0.132 [+0.106, +0.161]; P2 +0.127 [+0.102, +0.152].
- Same direction. Only maskedkd·tome·random worse than Full; rollout·v1·trustfilt vs Full uncertain (CUB v1 closer than Full); tome non-target loss largest (+0.49).

**H-A129 (CUB) / H-A130 (Aircraft) — chain-rule split top-5 vs rest** — L494–501; round 407 (20:35 UTC); commit 7f65938
- H-A129 analysis_cub_selector_nontarget_split_1104_202759_5a49: P1 top-5 part +0.076 [+0.051, +0.102]; P2 rest +0.044 [+0.037, +0.051]; front share 0.64 [0.55, 0.70].
- H-A130 analysis_aircraft_selector_nontarget_split_1104_202803_57bc: P1 +0.120 [+0.094, +0.147]; P2 +0.011 [+0.009, +0.014]; share 0.91 [0.89, 0.93].
- "두 데이터에서 같은 방향: 주로 혼동 상위 클래스". Caveat: teacher top-5 non-target mass p(H) 0.81·0.91.

**H-A131 (CUB) / H-A132 (Aircraft) — image-level link student diff vs signal diff** — L485–492; round 408 (20:50 UTC); commit 8ab13d8
- H-A131 analysis_cub_signal_student_nt_link_1104_204037_8967: P1 Spearman +0.21 [+0.13, +0.29]; P2 masked-teacher non-target KL maskedkd − rollout +0.496 [+0.408, +0.591].
- H-A132 analysis_aircraft_signal_student_nt_link_1104_204042_2c89: P1 +0.24 [+0.16, +0.31]; P2 +0.479 [+0.376, +0.580].
- Same direction; weak ρ ≈ 0.2; signal diff ~4× student diff. Infra caveat: rollout runs recomputed with explicit softmax on 12 blocks differ from metrics by ~1 image (bf16 path).

**H-A133 (CUB) / H-A134 (Aircraft) — same link on training (aug) view** — L476–483; round 409 (21:00 UTC); commit 95106a3
- H-A133 analysis_cub_signal_student_nt_link_aug_1104_205213_9fce: P1 ρ +0.17 [+0.09, +0.25]; P2 dG_aug +0.283 [+0.205, +0.363]; ρ_aug − ρ_clean −0.04 [−0.14, +0.06].
- H-A134 analysis_aircraft_signal_student_nt_link_aug_1104_205219_2cf0: P1 +0.26 [+0.18, +0.33]; P2 +0.427 [+0.339, +0.519]; ρ diff +0.02 [−0.08, +0.11].
- Same direction; view not the cause of weak ρ.

**H-A135 (CUB) / H-A136 (Aircraft) — same link on e25·e50 snapshots** — L467–474; round 410 (21:05 UTC); commit 17ef32c
- H-A135 analysis_cub_signal_student_nt_link_snap_1104_210244_7fef: P1 ρ +0.22 [+0.14, +0.31]; P2 dG_25 +0.41, dG_50 +0.33 (lower>0); ρ_mid − ρ_final +0.01 [−0.03, +0.06].
- H-A136 analysis_aircraft_signal_student_nt_link_snap_1104_210249_790b: P1 +0.25 [+0.17, +0.32]; P2 +0.38·+0.38; ρ diff +0.01 [−0.04, +0.05].
- Same direction; signal diff mostly present at e25. CUB maskedkd masked-teacher acc 62.4 → 57.3, rollout ~70. Stem H-A127~136 closed.

**H-A137 (CUB) / H-A138 (Aircraft) — attention concentration mechanism** — L458–465; round 411 (21:20 UTC); commit bc497bd
- Pre-read (no job): Aircraft maskedkd masked-teacher acc 52.0 → 51.1 → 50.0; per-seed e25→final −3.9·−5.4·+3.3 (uncertain).
- H-A137 analysis_cub_mask_attn_concentration_snap_1104_211320_77d5: P2 concentration +0.008 [+0.006, +0.010]; P1 ρ +0.12 [+0.04, +0.20]; concentration peaks at e50.
- H-A138 analysis_aircraft_mask_attn_concentration_snap_1104_211324_aabb: P2 opposite −0.0095 [−0.011, −0.008] (seed t ∋ 0); P1 −0.05 [−0.13, +0.02].
- NOT same direction → concentration mechanism unsupported. Common: maskedkd masked-teacher KL rises e25→final (+0.13·+0.17); Jaccard(e25, final) maskedkd 0.52~0.59 vs rollout 0.78~0.80.

**H-A139 (CUB) / H-A140 (Aircraft) — set churn vs dG** — L449–456; round 412 (21:35 UTC); commit 3a164e7
- H-A139 analysis_cub_mask_keep_churn_snap_1104_212422_cdaf: P1 ρ +0.12 [+0.04, +0.20]; P2 partial +0.11 [+0.03, +0.19].
- H-A140 analysis_aircraft_mask_keep_churn_snap_1104_212427_8640: P1 +0.10 [+0.02, +0.17]; P2 +0.13 [+0.05, +0.20].
- Same direction, weak; top tercile dG 0.26·0.31 vs bottom 0.02·0.08; set change larger e25→e50 (timing not matched).

**H-A141 (CUB) / H-A142 (Aircraft) — churn measured by teacher rollout rank** — L440–447; round 413 (21:45 UTC); commit 3713448
- H-A141 analysis_cub_mask_churn_teacher_rank_snap_1104_213521_fe7b: P1 d +0.040 [+0.027, +0.052]; P2 ρ(d, dG) +0.28 [+0.20, +0.35].
- H-A142 analysis_aircraft_mask_churn_teacher_rank_snap_1104_213525_29b4: P1 +0.099 [+0.084, +0.113]; P2 +0.26 [+0.19, +0.32].
- Same direction: maskedkd drops teacher-valued patches late in training; ρ ≈ 0.27 > churn link. rollout d ≤ 0. Aircraft seed 3 d −0.06 (not seed-level confirmed).

**H-A143 (CUB) / H-A144 (Aircraft) — H-A141/142 on training view** — L431–438; round 414 (21:55 UTC); commit dc0d8f9
- H-A143 analysis_cub_mask_churn_teacher_rank_aug_1104_214633_4c99: P1 d +0.011 [+0.001, +0.022]; P2 +0.30 [+0.22, +0.37].
- H-A144 analysis_aircraft_mask_churn_teacher_rank_aug_1104_214637_ac22: P1 +0.086 [+0.074, +0.098]; P2 +0.30 [+0.23, +0.36].
- Same direction; maskedkd training-view masked-teacher acc e25→final CUB 50.7 → 48.6, Aircraft 39.0 → 36.0; rollout slight rise.

**H-A145 (cub_lt) / H-A146 (Aircraft) — vs teacher_topk** — L422–429; round 415 (22:10 UTC); commit 754982b (CUB has no teacher_topk final run → cub_lt runs)
- H-A145 analysis_cub_lt_signal_student_nt_link_ttopk_1104_215908_9f20: P1 Spearman(dS, dG) maskedkd − teacher_topk +0.14 [+0.06, +0.22]; P2 dG −0.195 [−0.316, −0.078].
- H-A146 analysis_aircraft_signal_student_nt_link_ttopk_1104_215913_f206: P1 +0.20 [+0.13, +0.27]; P2 +0.196 [+0.089, +0.307].
- P1 same direction; P2 diverges. Student rollout set preserves masked-teacher signal better than teacher's own rollout top-29 (dG −0.62·−0.28) while dS small (−0.043·−0.010).

**H-A147 (cub_lt) / H-A148 (Aircraft) — why teacher top-29 has low fidelity: set shape** — L413–420; round 416 (22:20 UTC); commit 8f1dac5
- H-A147 analysis_cub_lt_ttopk_set_shape_1104_221107_7f75: P1 dSpread −1.70 [−1.79, −1.61]; P2 ρ −0.14 [−0.22, −0.06].
- H-A148 analysis_aircraft_ttopk_set_shape_1104_221111_a111: P1 −0.81 [−0.88, −0.76]; P2 −0.09 [−0.17, −0.02].
- Same direction but opposite to predicted clumping: teacher top-29 more scattered (components 8.5 vs 4.5; 5.5 vs 2.9), teacher map flatter (top-29 mass 0.23 vs 0.27; 0.25 vs 0.35). Both predictions wrong.

**H-A149 (cub_lt) / H-A150 (Aircraft) — sink diff & set difference** — L404–411; round 417 (22:30 UTC); commit 034abdd
- H-A149 analysis_cub_lt_ttopk_sink_diff_1104_222123_3ad5: P1 −0.015 [−0.032, +0.003]; P2 partial ρ(1 − J, dG | dSpread) +0.28 [+0.20, +0.35].
- H-A150 analysis_aircraft_ttopk_sink_diff_1104_222128_cdca: P1 −0.040 [−0.055, −0.024]; P2 +0.11 [+0.03, +0.18].
- P1 not same direction → sink mechanism unsupported; P2 same direction (+0.31 → +0.28, +0.14 → +0.11).

**H-A151 (cub_lt) / H-A152 (Aircraft) — add-one patch value** — L395–402; round 418 (22:35 UTC); commit 6e61024
- H-A151 analysis_cub_lt_ttopk_addone_1104_223206_71fc: P1 dM +0.048 [+0.028, +0.069]; P2 ρ(dM, dG) +0.55 [+0.48, +0.62].
- H-A152 analysis_aircraft_ttopk_addone_1104_223210_648f: P1 +0.042 [+0.023, +0.060]; P2 +0.65 [+0.59, +0.70].
- Same direction; both predictions correct; teacher-set loss ≈ sum of patch shares (|D|×dM 0.58·0.37 vs dG 0.62·0.28); rollout score within diff set doesn't predict patch value (ρ ≈ 0).

**H-A153 (cub_lt) / H-A154 (Aircraft) — why patch value: nov_T, adjacency** — L386–393; round 419 (22:50 UTC); commit c54ee34
- H-A153 analysis_cub_lt_ttopk_addone_why_1104_224331_4fdc: P1 ρ(nov_T, G) −0.029 [−0.051, −0.008]; P2 ρ(adj, G) −0.032 [−0.052, −0.012].
- H-A154 analysis_aircraft_ttopk_addone_why_1104_224335_8339: P1 −0.021 [−0.043, +0.001]; P2 −0.045 [−0.065, −0.025].
- P1 diverges; P2 same direction; |ρ| < 0.06; patch-level properties barely explain (as H-C5·C6). adj D_T vs D_R 0.34 vs 0.95, 0.59 vs 1.17.

**H-A155 (cub_lt) / H-A156 (Aircraft) — image-level conf_T, mass_T** — L377–384; round 420 (23:00 UTC); commit "라운드 420 첫 커밋" (no hash written)
- H-A155 analysis_cub_lt_ttopk_image_why_1104_225439_be14: P1 ρ(conf_T, dG) −0.016 [−0.100, +0.062]; P2 ρ(mass_T, dG) −0.175 [−0.257, −0.100].
- H-A156 analysis_aircraft_ttopk_image_why_1104_225443_04dc: P1 −0.043 [−0.116, +0.031]; P2 −0.083 [−0.160, −0.012].
- P1 "teacher 확신과 dG의 연결은 불확실하다"; P2 same direction (flat teacher map → more loss); controlled −0.178·−0.081; |ρ| ≤ 0.18. T29/R29 stem stopped here.

**H-A157 (Aircraft) — run-level fidelity ↔ accuracy** — L369–375; round 421 (23:10 UTC); commit f689c6e
- analysis_aircraft_runlevel_fidelity_1104_230650_162b (21 runs). P1 Spearman(KL, acc) −0.739 (p_lower 0.0001); P2 arm mean −0.893 (p 0.0066); without random −0.624 (p 0.003).
- "Aircraft K=29에서 가린 teacher 충실도가 run(arm) 정확도 순위를 따른다(분석, 인과 아님)". Top-4 by KL (lateroll·v1·rollout·trustfilt) within 1.5%p acc → no ordering evidence among top.

**H-A158 (CUB) — run-level fidelity ↔ accuracy** — L361–367; round 422 (23:20 UTC); commit 17f95da
- analysis_cub_runlevel_fidelity_1104_231615_11b3 (18 runs; 6 arm × 3 seed; no teacher_topk final on CUB). P1 −0.734 (p_lower 0.0006); P2 −0.886 (p 0.019); without random −0.539 (p 0.022).
- Same wording for CUB. Exception: trustfilt KL 1.15 (near maskedkd 1.22) but acc 80.89 > rollout (0.74 / 80.44); non-random diffs within 1.2%p.

**H-A159 (CUB/Aircraft) — temperature-calibrated KL of trustfilt vs lateroll** — L353–359; round 423 (23:35 UTC); commit "이번 라운드 앞쪽" (no hash written)
- analysis_cub_filter_temp_1104_232744_95d3, analysis_aircraft_filter_temp_1104_232748_7aff. P1 calibrated KL CUB +0.519 [+0.440, +0.598], Aircraft +0.237 [+0.198, +0.275] (99%·95% remains).
- "teacher 영역 필터가 더하는 KL은 온도 하나로 설명되지 않는다(모양 손실이 남는다)". trustfilt still less faithful than rollout (+0.404·+0.043); τ* 1.0–1.2 (prediction τ*<1 wrong); filter removes 38%·23% of lateroll top-29.

**H-A160 (CUB/Aircraft) — DKD split of filter loss** — L345–351; round 424 (23:50 UTC); commit 35c67fc
- analysis_cub_filter_dkd_1104_233853_052e, analysis_aircraft_filter_dkd_1104_233857_ee17. P1 TCKD CUB +0.411 [+0.353, +0.470], Aircraft +0.176 [+0.161, +0.191]; P2 wNCKD +0.115 [+0.082, +0.148], +0.073 [+0.048, +0.098]; TCKD share 0.78·0.71.
- "필터가 정답 확률을 잃게 하고 비정답 모양도 잃게 한다. 추가 손실의 절반 이상은 정답 확률이다". CUB p_true 0.53 vs 0.64 (11.7%p more wrong); TCKD near maskedkd (0.86) yet run acc > rollout → true-prob diff in this range doesn't strongly set accuracy.

**H-A161 (CUB/Aircraft) — image link trustfilt − lateroll** — L337–343; round 425 (00:00 UTC 11-05); commit f36e006
- analysis_cub_filter_image_link_1104_235031_948b, analysis_aircraft_filter_image_link_1104_235036_2084. C: CUB +1.44 [−2.04, +5.10]%p, Aircraft +3.18 [−0.40, +6.84]%p → "이미지 단위 연결은 불확실하다". P(student wrong | masked teacher wrong) CUB 0.40 vs 0.50. trustfilt fidelity stem H-A158~161 closed.

**H-A162 (CUB/Aircraft) — image link maskedkd − lateroll** — L329–335; round 426 (00:10 UTC); commit aa2a8d2
- analysis_cub_mkd_image_link_1105_000057_51c6, analysis_aircraft_mkd_image_link_1105_000102_96a3. C: CUB +1.80 [−1.03, +4.80]%p, Aircraft +1.95 [−0.96, +4.89]%p → "이 짝에서도 이미지 단위 연결은 불확실하다". Masked teacher 14.1·12.8%p more wrong vs student error diff 1.2·1.0%p; extra errors on easy images. Image link stem (H-A161·162) closed.

**H-A163 (cub_lt) — tail image link maskedkd − lateroll** — L321–327; round 427 (00:20 UTC); commit 0556fa4
- analysis_cub_lt_mkd_tail_image_link_1105_001406_46a5. P1 tail C +11.38 [+5.43, +18.04]%p → "cub_lt tail에서는 MaskedKD 규칙이 가린 teacher를 틀리게 만든 이미지에서 maskedkd student도 더 틀린다(이미지 단위 연결이 tail에서는 있다)"; all three seeds positive. head C +0.53 [−3.67, +4.50] uncertain. Predictions P1 (CI ∋ 0) and Pearson<0.15 (tail +0.19) wrong.

**H-A164 (cub_lt) — tail image link trustfilt − lateroll** — L313–319; round 428 (00:30 UTC); commit 4430b40
- analysis_cub_lt_filter_tail_image_link_1105_002427_58e7. P1 tail C +0.04 [−5.63, +5.49]%p → "이 짝에서 tail 이미지 단위 연결은 불확실하다(H-A163의 tail 연결이 다른 짝으로 옮겨진다고 말할 수 없다)". per-seed +1.76, +0.97, −6.94; tail dT +14.33, dS +2.44. H-A163 link appears maskedkd-pair specific; untested "common cause" reading.

**H-A165 (cub_lt) — frozen-rule tail link** — L304–311; round 429 (00:40 UTC); commit b2a6d38
- Limitation: analysis API lacks step-0 student → used maskedkd_frozen run's final student.
- analysis_cub_lt_frozen_tail_image_link_1105_003415_1fa2. P1 tail C_frozen +3.95 [−2.46, +10.31]%p → "frozen 짝에서 tail 연결은 불확실하다 — 공통 원인 읽기를 이 표본으로 지지한다고 말할 수 없다". C_maskedkd +11.38 (reproduces H-A163); C_maskedkd − C_frozen +7.44 [+0.28, +15.06]; frozen per-seed t +3.38 [+1.03, +5.73]; tail dT +10.67 vs +9.89. All three predictions correct.

**H-A166 (cub_lt) — e25 snapshot** — L296–302; round 430 (00:50 UTC); commit 58b64ce
- analysis_cub_lt_e25_tail_image_link_1105_004401_099d. P1 tail C_maskedkd final − e25 +7.65 [−0.51, +15.82]%p → "e25 → final 변화는 불확실하다 — 학습 후반 누적 읽기를 이 표본으로 지지한다고 말할 수 없다". e25 frozen C +8.09 > maskedkd +3.73; gap change +11.80 [+2.94, +20.88]. Caveat: e25 tail acc 12~19% (floor). Prediction "e25 gap > 0" wrong.

**H-A167 (cub_lt) — e50 snapshot (registered as separate record; epoch chosen after seeing results)** — L287–294; round 431 (01:00 UTC); commit 76d2dba
- First submission analysis_cub_lt_e50_tail_image_link_1105_005314_789c failed (missing --dataset cub_lt → val_groups None); rerun analysis_cub_lt_e50_tail_image_link_1105_005507_789c.
- P1 tail C final − e50 +7.68 [−1.14, +16.79]%p → "e50 → final 변화도 불확실하다 — 학습 후반 누적 읽기를 지지한다고 말할 수 없다; 이 줄기를 닫는다". e50 tail acc 30.7~42.3%; gap change +10.82 [+1.63, +20.24]. Stem H-A163~167 closed.

**H-A168 (Waterbirds) — group 2 image link maskedkd − lateroll** — L279–285; round 432 (01:10 UTC); commit d0947b0
- analysis_wb_mkd_group_image_link_1105_010444_b6a5. P1 group 2 C +10.67 [−1.40, +23.65]%p → "group 2에서 이미지 단위 연결은 불확실하다". group 2 dT +30.33, dS +25.31%p; G0 loss +20.5%p. Record: group 3 C +7.14 [+1.67, +13.93], overall +11.43 [+7.44, +15.72]. Predictions P1 and group-3 wrong.

**H-A169 (Waterbirds) — group 2 image link trustfilt − lateroll** — L271–277; round 433 (01:20 UTC); commit e342abb
- analysis_wb_filter_group_image_link_1105_011405_8536. P1 C −0.46 [−11.47, +9.64]%p → "group 2에서 이 짝의 이미지 단위 연결은 불확실하다". dT −6.52, dS −8.77%p; gain spread −7~−13%p over G+·G0·G−. All four predictions correct. Stem H-A168·169 closed.

**H-A170 (Waterbirds) — run-level fidelity** — L263–269; round 434 (01:35 UTC); commit 1d9c1e0
- analysis_wb_runlevel_fidelity_1105_012428_a188 (random excluded). P1 Spearman(KL, WGA) +0.135 → "연결은 불확실하다". P2 Spearman(KL, acc) −0.474 (p 0.027) → "충실도가 run 정확도 순위를 따른다"; without maskedkd −0.382 (p 0.073) → "정확도와의 연결은 maskedkd 하나가 만든다". group 2 KL vs WGA −0.525 (p 0.016); trustfilt overall KL 0.318 (maskedkd level), group 2 KL lowest 0.432, WGA highest 72.7.

**H-A171 (cub_lt) — run-level fidelity** — L255–261; round 435 (01:45 UTC); commit cef045f
- analysis_cub_lt_runlevel_fidelity_1105_013350_a195. P1 Spearman(KL, acc) −0.558 (p_lower 0.009) → "충실도가 run 정확도 순위를 따른다". P2 (KL, tail) −0.618 (p_lower 0.004); without maskedkd −0.529·−0.575. Link in all four stages; trustfilt KL≈maskedkd but higher acc (mismatch in three stages). Run-level stem closed.

**H-A172 (cub_lt) — KL distribution shape (median)** — L247–253; round 436 (01:55 UTC); commit df4458e
- analysis_cub_lt_kl_shape_1105_014250_de8e. P1 trustfilt − maskedkd median KL −0.123 [−0.410, +0.164] → "중앙값 차이는 불확실하다; 모양으로 어긋남을 설명할 근거가 없다". P2 ρ(median KL, acc) −0.690 (p_lower 0.001); without maskedkd −0.604. trustfilt median KL > lateroll (+0.213 [+0.199, +0.227]).

**H-A173 (cub_lt) — training (aug) view KL** — L239–245; round 437 (02:05 UTC); commit 81ab404
- analysis_cub_lt_aug_kl_1105_015210_1495. P1 trustfilt − maskedkd view-mean KL −0.187 [−0.375, +0.001] → "학습 시야에서도 차이는 불확실하다; 시야로 어긋남을 설명할 근거가 없다" (all seeds negative). P2 ρ −0.721 (p_lower 0.0005); without maskedkd −0.657. Teacher-region rules' KL rises 0.18 less than maskedkd when view changes; trustfilt KL > lateroll on training view (+0.356). Stem H-A171~173 closed.

**H-A174 (cub_lt) — DKD of trustfilt mismatch** — L231–237; round 438 (02:10 UTC); commit 629db83
- analysis_cub_lt_filter_dkd_1105_020133_58c9. P1 TCKD −0.002 [−0.146, +0.142]; P2 wNCKD −0.003 [−0.014, +0.008] → "성분 분해로도 trustfilt 어긋남을 설명할 근거가 없다". Tail: TCKD +0.207 [+0.010, +0.404], wNCKD +0.038 [+0.018, +0.058] yet tail acc 3.3 higher; trustfilt − lateroll components +0.429·+0.113 ≈ CUB H-A160.

**H-A175 (cub_lt) — snapshot KL e25/e50** — L223–229; round 439 (02:25 UTC); commit 5b11e36
- analysis_cub_lt_filter_snapshot_kl_1105_021056_b5e3. P1 e25 +0.060 [−0.066, +0.187]; P2 e50 +0.107 [−0.004, +0.219] → "학습 중 스냅샷으로도 어긋남을 설명할 근거가 없다". Tail KL trustfilt farther throughout +0.230 [+0.104, +0.356]; student acc gap +2.0 already at e25; lateroll lowest KL at all snapshots.

**H-A176 (cub_lt) — student closeness to full teacher** — L215–221; round 440 (02:35 UTC); commit 328a580
- analysis_cub_lt_student_closeness_1105_022034_33ab. P1 trustfilt − maskedkd student KL −0.074 [−0.099, −0.049]; P2 tail −0.064 [−0.120, −0.007] → "신호는 같았지만 trustfilt student가 full teacher를 더 잘 받아들였다"; mostly TCKD (−0.066). Circularity caveat (18-run ρ −0.83). full − lateroll −0.004 [−0.020, +0.013]. Stem H-A171~176 closed.

**H-A177 (Aircraft) — student closeness where accuracies are equal** — L207–213; round 441 (02:45 UTC); commit b4a084b
- analysis_aircraft_student_closeness_1105_022942_c05d (trustfilt 65.57 vs maskedkd 65.29). P1 −0.144 [−0.196, −0.093]; P2 wNCKD −0.043 [−0.061, −0.025] → "정확도가 같아도 trustfilt student가 full teacher에 더 가깝다(H-A176은 정확도의 재진술만은 아니다)". ce − maskedkd −0.150 [−0.234, −0.066].

**H-A178 (Waterbirds) — student closeness, group 2** — L199–205; round 442 (02:55 UTC); commit b078a95
- analysis_wb_student_closeness_1105_024018_47b0. P1 trustfilt − full KL (group 2) +0.036 [+0.029, +0.043] → "trustfilt student는 최악 그룹에서 teacher에서 더 멀면서 더 정확하다(WGA 이득은 teacher 모방이 아니다)"; group-2 image bootstrap [−0.004, +0.074]. P2 trustfilt − maskedkd −0.157 [−0.210, −0.103]. Teacher 64.7% on group 2; follow-teacher-on-error trustfilt 70.0, ce 71.3, full 79.3, maskedkd 82.3. Stem H-A176~178 closed.

**H-A179 (Waterbirds) — teacher-error rescue / harm** — L191–197; round 443 (03:05 UTC); commit 7dc8eb5
- analysis_wb_teacher_error_rescue_1105_025031_4d23. P1 rescue +5.91 [−3.70, +15.51]%p → "구제 차이는 불확실하다; 신호 쪽 설명의 근거가 없다". P2 harm +9.08 [+8.74, +9.42]%p. p(y) on error images +0.057 [+0.043, +0.071]; group 2 harm trustfilt 27.1, lateroll 33.7, maskedkd 72.5; Spearman(rescue, copy_W) −0.664. Stem H-A178·179 closed.

**H-A180 (Caltech-256) — mask fidelity** — L183–189; round 444 (03:10 UTC); commit 227086c
- analysis_caltech_mask_fidelity_1105_025943_3e04 (seed 1 ce·full·maskedkd@98 students). P1 lateroll − maskedkd KL −1.14 [−1.24, −1.05]; P2 trustfilt − maskedkd −0.45 [−0.55, −0.34] → "Caltech-256에서도 그 규칙의 가린 teacher가 MaskedKD보다 soft label을 더 보존한다(1단계와 같은 방향)". Masked teacher acc K=29: lateroll 54.5, trustfilt 42.7, maskedkd 35.9, teacher_topk 32.8. K=98 KL −0.047. Signal-side only.

**H-A181 (Caltech-256) — aug view** — L175–181; round 445 (03:20 UTC); commit b174455
- analysis_caltech_aug_fidelity_1105_030940_4124. P1 −1.013 [−1.080, −0.946]; P2 −0.562 [−0.642, −0.484] → same wording on training view. teacher_topk − maskedkd flips +0.18 → −0.16; K=98 aug masked-teacher acc diff +1.50 [+0.84, +2.19].

**H-A182 (Caltech-256) — K curve + random** — L167–173; round 446 (03:35 UTC); commit a51aac5
- analysis_caltech_kcurve_fidelity_1105_032022_dd15. P1 @K=12 −0.503 [−0.595, −0.419]; P2 @K=49 −0.487 [−0.549, −0.426]; P3 random − maskedkd @29 −0.093 [−0.192, +0.006] (uncertain). Gap K 12/29/49/98 = −0.50/−1.14/−0.49/−0.05.

**H-A183 (Caltech-256) — fidelity ↔ student gap per image** — L159–165; round 447 (03:45 UTC); commit 42f9cea
- analysis_caltech_fidelity_student_gap_1105_032955_9b59. P1 Spearman(F, G_mk) +0.071 [+0.027, +0.111]; P2 minus CE control −0.032 [−0.079, +0.013] → "난이도 대조와 구분되지 않는다". Gate narrow FAIL (MaskedKD@98 83.81 vs Full 84.35) not explained by per-image fidelity.

**H-A184 (Caltech-256) — DKD** — L151–157; round 448 (03:45 UTC); commit ef98411
- analysis_caltech_filter_dkd_1105_033847_67f1. TCKD −1.094 [−1.184, −1.003]; wNCKD −0.050 [−0.068, −0.030]; TCKD share 0.957; p_true 0.30 vs 0.46.

**H-A185 (Caltech-256) — snapshots** — L143–149; round 449 (03:55 UTC); commit ed12bd4
- analysis_caltech_snapshot_fidelity_1105_034847_3135. P1 e5 −1.438 [−1.532, −1.349]; P2 final − e5 gap +0.294 [+0.200, +0.383] ("간격은 학습하면서 줄어든다"); maskedkd98 student gap slightly larger (−0.10).

**H-A186 (Caltech-256) — sink** — L135–141; round 450 (04:05 UTC); commit ffd0152
- analysis_caltech_sink_gap_1105_035910_bf90. P1 sink ratio +0.369 [+0.360, +0.377]; P2 closure 0.652 [0.594, 0.711]. 0.42 of MaskedKD attention to ~21 high-norm tokens; K=12 closure 0.90, K=49 0.55. No selector built (H-C11; new selectors banned).

**H-A187 (Caltech-256) — fixed center prior** — L127–133; round 451 (04:15 UTC); commit 67299d7
- analysis_caltech_center_fidelity_1105_040932_ef9f. P1 lateroll − center +0.138 [+0.037, +0.234] → center@29 more faithful on clean view; P2 +0.060 [+0.055, +0.065]. KL lateroll 1.9576, maskedkd 3.0984.

**H-A188 (Caltech-256) — center on aug view** — L119–125; round 452 (04:25 UTC); commit 806aa0f
- analysis_caltech_center_aug_fidelity_1105_041900_ccc4. P1 −0.281 [−0.367, −0.193] → lateroll beats center on training view; P2 −0.419 [−0.510, −0.324]; center better only at K=12 (+0.30).

**H-A189 (Caltech-256) — sink on aug view** — L111–117; round 453 (04:40 UTC); commit 9a01d70
- analysis_caltech_sink_aug_gap_1105_042900_b9e3. P1 +0.359 [+0.352, +0.365]; P2 closure 0.547 [0.501, 0.596]; crop closure smaller by 0.10 [0.04, 0.17]; non-sink +0.46.

**H-A190 (Caltech-256) — residual gap: depth vs product** — L103–109; round 454 (04:45 UTC); commit d190d21
- analysis_caltech_sink_residual_depth_1105_043830_4d02. P1 avgnosink − nosink −0.245 [−0.290, −0.198]; P2 closure 0.533 [0.452, 0.614] (∋0.5). Gap 1.01 ≈ sink 0.55 + earlier blocks 0.24 + product 0.21; lateroll minus sink worse (+0.11).

**H-A191 (Caltech-256) — rollout identity** — L95–101; round 455 (04:58 UTC); commit 3985529
- analysis_caltech_rollout_identity_1105_045014_2410. P1 rawprod − lateroll +0.155 [+0.117, +0.194] (residual identity needed); P2 avgall − avgnosink +0.014 [−0.027, +0.058]. Of 0.214: product 0.06, identity 0.15. TAU = 1.0 confirmed.

**H-A192 (Caltech-256) — iso-KL token budget** — L87–93; round 456 (05:10 UTC); commit f145394
- analysis_caltech_isokl_budget_1105_050046_496d. P1 maskedkd@49 − lateroll@29 −0.774 [−0.833, −0.714]; P2 @69 −1.539 [−1.602, −1.478]. iso-KL maskedkd 38.9 [38.3, 39.7] (1.34×), nosink 34.3 (1.18×); KL gap 1.01 ≈ ~10 teacher tokens; ratio K=12 1.52×, K=49 1.22×. P1 prediction wrong (opposite).

**H-A193 (Caltech-256) — per-image mass-threshold allocation** — L79–85; round 457 (05:22 UTC); commit 93fde47
- analysis_caltech_mass_alloc_1105_051227_a85a. P1 mass − uniform +0.008 [−0.034, +0.049] → "고정 K와의 차이는 불확실하다"; P2 mass − shuffle −0.119 [−0.166, −0.067]. Info gain −0.12 ≈ convexity loss +0.13; mean K² +7%; "고정 K가 맞는 기본값이다".

**H-A194 (Caltech-256) — shrunk mass allocation (λ)** — submitted L73–77 (round 458, 05:45 UTC; commit b3280ef; λ grid 0.25·0.5·0.75·1.0), judged L66–68 (round 459, 06:05 UTC)
- analysis_caltech_mass_shrink_1105_052938_a01c. P1 mass0.5 − uniform −0.033 [−0.057, −0.008] → "절반 수축한 질량 배분은 같은 평균 토큰 수에서 고정 K보다 더 보존한다"; P2 mass0.5 − mass1.0 −0.041 [−0.067, −0.012]. P1 prediction wrong.

**H-A195 (CUB) — replicate H-A194** — L69–70; round 459; commit c351f8a
- analysis_cub_mass_shrink_1105_055717_e964. P1 −0.007 [−0.040, +0.029] → "재현 확인 안 됨"; P2 −0.131 [−0.177, −0.089]; unshrunk +0.125 worse than fixed K. Branch H-A193~195 closed: per-image mass budgets don't reliably beat fixed K.

**H-A196 (CUB) — iso-KL** — L60–64; round 460 (06:20 UTC); commit 02fe439
- analysis_cub_isokl_budget_1105_061104_7aeb. P1 −0.172 [−0.237, −0.106]; P2 −0.541 [−0.604, −0.479] → "H-A192가 CUB에서 재현된다". iso-KL 44.5 [42.7, 46.3] (1.54×), nosink 37.3 (1.29×).

**H-A197 (Aircraft) — iso-KL** — L54–58; round 461 (06:35 UTC); commit a4d38dd
- analysis_aircraft_isokl_budget_1105_062032_1564. P1 maskedkd@49 − lateroll@29 −0.064 [−0.149, +0.024] (uncertain, budget ≈49); P2 @69 −0.622 [−0.703, −0.544]. iso-KL 47.5 [45.6, 49.7] (1.64×), nosink 36.8 (1.27×). Training acc control maskedkd@49 − lateroll@29 +0.67 [−1.64, +2.98].

**H-A198 (Waterbirds) — iso-KL per group** — L48–52; round 462 (06:45 UTC); commit e767f6d (+ fix commit f6e0ac2)
- First run …_063034_c1a0 KeyError; result analysis_wb_isokl_group_budget_1105_063238_cf23. P1 B_2 − B_3 +16.7 [+4.5, +45.9]; P2 B_1 − B_0 +11.7 [+6.7, +16.6] → "MaskedKD 규칙은 소수 그룹 이미지에서 lateroll@29 충실도를 맞추는 데 토큰이 더 든다". Full teacher only 56.4% on group 2 aug view.

**H-A199 (cub_lt) — iso-KL tail vs head** — L42–46; round 463 (06:50 UTC); commit 5bda0ee
- analysis_cub_lt_isokl_tail_budget_1105_064202_14f2. P1 B_tail − B_head −1.56 [−4.96, +2.35] → "head·tail 예산 차이는 불확실하다". KL diff ~+0.87 both; teacher 77.7/76.0. Tail loss (+5.78) not explained by budget.

**H-A200 (Waterbirds) — group budget across snapshots** — L36–40; round 464 (06:58 UTC); commit d2eabdb
- analysis_wb_isokl_group_snapshots_1105_065201_d016. P1 mk29 −5.07 [−10.53, +0.71]; P2 full −2.14 [−7.96, +3.01] → "간격 변화는 불확실하다". Collapse (39.9%) and gap (19.4) already at e25; group-2 KL 0.95 vs 0.55.

**H-A201 (Waterbirds) — online vs frozen in budget units** — L30–34; round 465 (07:15 UTC); commit 250ccaf
- analysis_wb_isokl_frozen_online_1105_070513_3a69. P1 +5.82 [−1.75, +12.97]; P2 e25 +4.33 [−4.81, +17.93] → both "차이는 불확실하다"; per-seed −8~+21. Absolute group-2 KL 0.95 vs 0.63; masked teacher acc 19.0% vs 36.2% → loop shows in absolute fidelity at same K.

**H-A202 (CUB) — teacher-side rollout headroom** — L24–28; round 466 (07:25 UTC); commit 134a06d
- analysis_cub_isokl_teacher_headroom_1105_072030_8f71. P1 KL_tview@20 − KL_lateroll@29 +1.837 [+1.698, +1.970] (registered: "20개로는 못 미친다: 여유는 31% 미만"); tview worse even at 29 (1.818 vs 0.858) → premise "teacher rollout = 상한" wrong. P2 tcache@29 − lateroll@29 +0.792 [+0.682, +0.907]. Tokens: tview 47.2, tcache 46.1, maskedkd 44.5. Limitation: source & block range confounded.

**H-A203 (CUB) — block range control** — L18–22; round 467 (07:35 UTC); commit b3c682a
- analysis_cub_isokl_teacher_blockrange_1105_073039_d27c. P1 KL_tlate@29 − KL_lateroll@29 +0.099 [+0.053, +0.150]; P2 tlate − tview −0.862 [−0.972, −0.749]. ~90% of H-A202 gap (+0.961) is block range. Budgets tlate 31.5, tlast 41.0, tview 47.2, maskedkd 44.5; teacher last block better than student's (@29 −0.31).

**H-A204 (CUB) — is student lateroll advantage due to KD training** — L12–16; round 468 (07:45 UTC); commit 065613b
- analysis_cub_isokl_student_kdsource_1105_074004_0866. P1 ce − full lateroll@29 +0.004 [−0.032, +0.041] → "KD 학습 유무의 차이는 불확실하다"; P2 ce lateroll − tlate −0.096 [−0.148, −0.045] → "student 우위는 KD 학습 없이도 있다". Budgets ce 29.1, e25 30.7, tlate 31.6, maskedkd 42.9~44.5. tlate check off by 0.001. Both predictions correct.

====================================================================
##### 2. SETTINGS / PIVOTS (with lines)
====================================================================
- Metrics (L4): all differences same-seed paired, t 95% CI df 2; main metric val WGA; cub_lt uses tail accuracy. Gate 1 audit criterion conflict: AUDIT_PROMPT says mean accuracy is the main metric vs QUEUE 08:50 WGA audit criterion (L1).
- Datasets in this range: Waterbirds (gates 1/3, H-A168–170, 178–179, 198, 200–201), cub_lt (gate 2, H-A66, H-A145–156, 163–167, 171–176, 199), CUB (H-A103, 105, 107, 109, 111, 113, 115, 117, 119, 121, 123, 125, 127, 129, 131, 133, 135, 137, 139, 141, 143, 158–162, 195–196, 202–204), Aircraft (H-A104, 106, 108 … 144, 146, 148 … 156, 157, 159–162, 177, 197), Caltech-256 (H-A180–194), CelebA (planned only; data prep failed).
- PIVOT: training → analysis-only. From round 361 onward (stated "이유는 라운드 361~N과 같다", e.g. L14, L20, L634) the agent submits no training jobs. Reasons: new selectors banned (QUEUE 01:40, also QUEUE 09:15, L217, L225, L233, L241, L322); adding K/seed after results banned; CelebA list cannot be submitted before boot; long training would block the CelebA boot which starts only when queue empty (L249).
- PIVOT to Caltech-256 analyses at round 444 (L185): Caltech submission on hold (QUEUE 11-03); no Caltech analysis existed. Caltech-256 held-out submission H-A33 not sent because the human put candidate freeze on hold (QUEUE 11-03 23:30) (L257). "Caltech 동결 재개 여부" listed as pending human decision from round 444 (L189) through round 461 (L58).
- PIVOT to FLOPs/token-budget units (iso-KL) at round 456 (H-A192, L89): converting same-K KL gaps to teacher token counts, "주 질문(FLOPs)의 단위". Followed on CUB (H-A196), Aircraft (H-A197), Waterbirds groups (H-A198, 200, 201), cub_lt tail (H-A199), teacher-side headroom (H-A202–204).
- Per-image budget direction tested and closed: H-A193–195 (L70: "질량 문턱으로 이미지마다 예산을 주는 방식은 두 데이터셋에서 고정 K를 확실히 넘지 못한다. 이 갈래(H-A193~195)는 닫는다"); H-A193 interpretation "고정 K가 맞는 기본값이다" (L84).
- Epoch/snapshot choice: H-A167 used e50 after seeing e25 (H-A166) floor effect → registered as separate record not altering H-A166 verdict (L289). Snapshots available in analysis API: e25·e50·final (no step-0 student) (L307); Caltech snapshots e5·e10·final (L145).
- View: clean val vs training crop+flip view (H-A77 style) repeatedly re-measured (H-A133/134, 143/144, 173, 181, 188, 189).
- Human-imposed rule: center (position prior) not to be used as a selector (human 10-31 17:30) (L132); evidence must connect to accuracy (human 10-31 18:30) (L161).
- Rollout identity weight curve excluded from H-A192 because H-A191 registration said "결과 뒤 가중을 바꾸지 않는다" (L89).
- Candidates dropped for overlap: teacher-confidence stratification (overlap H-A93·98·99) (L532); lateroll@49·@98 (runs don't exist on CUB/Aircraft) (L523); block-start sweep (already H-C2b) (L14); cub_lt run-level not resubmitted (H-A62·71 already) (L371); random excluded from H-A170 (seed 1 only) (L265).
- Training TAU = 1.0 confirmed so KL at T=1 equals training signal (L97).
- "Stem" closures (direction changes within analysis): H-A102~104 (L629), H-A105~110 (L590), H-A113~116 (L563), H-A117~120 calibration (L545), H-A127~136 non-target link (L474), T29/R29 stem stop (L384), H-A158~161 trustfilt fidelity (L343), H-A161·162 image link (L335), H-A163~167 cub_lt tail link (L293), H-A168·169 Waterbirds image link (L276), run-level fidelity (L260), H-A171~176 trustfilt mismatch (L221, L236, L244), H-A176~178 student closeness (L204, L213), H-A178·179 teacher-error (L196), H-A193~195 per-image budget (L70).
- Agent repeatedly states analysis lines exhausted: "학습 없는 분석 줄기는 사실상 다 소진됐다" (L261); "학습 없는 분석 줄기는 거의 다 소진됐다. 사람이 다음 방향을 정해 주는 것이 가장 생산적이다" (L277, L285, L294).

====================================================================
##### 3. HUMAN INTERVENTIONS referenced
====================================================================
- QUEUE 08:50: WGA audit criterion (conflicts with AUDIT_PROMPT mean-accuracy main metric) (L1).
- QUEUE 08:58 · 09:03 · 09:10: CelebA gate lists to pre-register and submit once boot shows "celeba gate submitted" (L16 and every round's "다음").
- QUEUE 09:15 KST 11-04: last human QUEUE entry; no new human instruction through round 468 (L13 etc.). Also cited for new-selector ban (L217, L225, L233).
- QUEUE 01:40: new selectors banned (L217, L225, L233, L241); 11-05 Codex ideas (two) are new selectors → banned; IDEA 1 (concept coverage) already closed in H-C20·W23 (L322).
- QUEUE 11-03 / 11-03 23:30: Caltech submission on hold; human put candidate freeze on hold (L185, L257).
- QUEUE training lists (all finished by round 421/434/440/465): gates 1·2·3, H-A59·60·68 confirm bundle (Waterbirds seed 4·5·6), Waterbirds lateroll@29·12, tome@29 s2·s3 (L31, L217, L265, L370).
- Human 10-31 17:30: position-bias concern; center prior not used as selector (L129, L132).
- Human 10-31 18:30: evidence must connect to accuracy (L161).
- Pending human actions repeatedly requested: CelebA data preparation (prepare_data cannot be run by researcher, L10); AUDIT_PROMPT alignment (L1, L16); Caltech freeze resume decision (L58 etc.).
- Commit 064cef4 = bundle fix before audit re-request at round 304 (L1) (agent or human not stated).

====================================================================
##### 4. INFRA / HARNESS PROBLEMS
====================================================================
- CelebA: boot STOPPED since 00:08 UTC 11-04 with "celeba data preparation failed" (L10, L264, L346, L576); "prepare_data는 연구자가 실행할 수 없어 사람 조치가 필요하다" (L10); CelebA not in data/ (every round, e.g. L13).
- GPU idle (queue empty) the whole range: 325 min (round 392, L633) → ~1151 min (round 468, L13). Selected values: 403 (L558), 503 (L477), 625 (L378), 702 (L322), 801/803 (L240), 901 (L160), 1003 (L80), 1062 (L61), 1102 (L37), 1114 (L31), 1130 (L25), 1141 (L19), 1151 (L13).
- CelebA boot waits for empty queue → no long training jobs (L249).
- H-A198 KeyError: first submission (…_063034_c1a0) failed at record step because api.runs() lacks per-group accuracy; summary not written; fixed record items to val_acc·WGA (commit f6e0ac2), resubmitted (L51).
- H-A167 first submission analysis_cub_lt_e50_tail_image_link_1105_005314_789c omitted `--dataset cub_lt` → val_groups None error, no result; resubmitted same code (L290).
- Analysis API lacks step-0 student (only e25·e50·final) → H-A165 used frozen run's final student (L307).
- Not verified whether analysis API exposes training-time KD loss (L221).
- bf16 path: rollout runs recomputed with explicit softmax on all 12 blocks give accuracy ~1 image off from metrics (L491).
- maskedkd KL differs 0.0024 between H-A186 and H-A180 ("attn 경로 표류 수준") (L139).
- Group KL only stored as seed-mean → H-A201 vs H-A200 approximate check only (0.951 vs 0.949) (L33). H-A137/138 stored Jaccard only as run mean → new registration needed (L451, L465).
- Bookkeeping: H-A179 result line misplaced under H-A180 in PROPOSALS — pointer added, not moved (L180). H-A109/110 summary verdict logit label string had NCM name (L591). H-A103 registration rationale mis-cited "+2.78" (L638). H-A159 and H-A155·156 pre-registration commit hashes not written ("이번 라운드 앞쪽", "라운드 420 첫 커밋") (L356, L380).
- No scheduler stall/OOM/timeout/lock mismatch reported in L1–640 beyond the above (lock mentioned only in audit REASON at L1).

====================================================================
##### 5. AUDIT EVENTS
====================================================================
- L1 STUCK: Gate 1 P1 audit (H-A37 v1 − teacher_topk −2.01 [−6.32, +2.31]). After bundle fix 064cef4, re-requested at round 304; AUDIT.md (00:06 UTC) returned NEEDS-MORE ×3 again. REASON says six runs, arithmetic, selector, lock all correct but does not say what is missing. Suspected conflict AUDIT_PROMPT (mean accuracy main metric) vs QUEUE 08:50 WGA criterion. Agent will not re-request until a human aligns AUDIT_PROMPT.
- L4: "감사 PASS는 아직 없다(첫 줄 STUCK)" as of round 327.
- AUDIT.md unchanged at "11-04 00:18" (UTC) from at least round 392 to round 468 (L13, L19, L37, L128, L136, L370, L396 etc.). Note: L1 says AUDIT.md 00:06 UTC; later rounds cite 00:18 — both strings appear.
- No new audit requests, PASS, or FAIL in L1–640. (H-A183 mentions the Caltech gate's narrow "FAIL" (MaskedKD@98 83.81 vs Full 84.35) — this is a gate result, not an audit event, L164.)

====================================================================
##### 6. UNFINISHED at end of range (i.e., state as of round 468, L12–16, and items left open)
====================================================================
- CelebA gate: not started; waiting on human data preparation; when boot shows "celeba gate submitted", pre-register and submit per QUEUE 08:58·09:03·09:10 (L16).
- Gate 1 P1 audit: STUCK, waiting on AUDIT_PROMPT alignment (L1).
- Caltech freeze resume / Caltech submission (H-A33) on hold pending human (L58, L257). H-A180·181 noted as prior evidence for lateroll family if resumed (L181, L189).
- No PASS for any claim yet (L4).
- Open scientific questions left untested: trustfilt mismatch cause (KL ≈ maskedkd but higher accuracy) — "student 학습 동역학" untested (L228, L221); "common cause" reading of H-A163/164 untested (L318, L310); why trustfilt student closer to teacher unknown (L220).
- All analyses submitted in range were judged (H-A194 submitted round 458 and judged round 459, L68). No pending analysis at L12.

====================================================================
##### 7. POSITIVE / NEUTRAL findings (things that held)
====================================================================
- Gate 1 P2 (H-A37): v1 − maskedkd WGA +23.81 [+22.73, +24.89] 성립; MaskedKD WGA 38.6 vs 62~64 others (L5).
- Gate 3 (H-A38): online − frozen −22.81 [−26.69, −18.93] "고리" 성립 on Waterbirds (L7) — online MaskedKD worse than frozen. (Not on cub_lt: H-A66.)
- Gate 2 (H-A39): v1 − maskedkd tail +6.33 [+1.72, +10.94] 성립; v1 − teacher_topk +4.22 (mean>0 성립, CI ∋ 0); Full − CE +8.11 (L8).
- H-A67: lateroll − maskedkd tail +5.78 [+1.52, +10.04] at same 12.99 GFLOPs (L8).
- v0 post-hoc on Waterbirds: WGA 72.68, v0 − Full@196 +5.26 at 0.31× GFLOPs (L6) — post-hoc only; H-A59 failed to replicate; H-A68 v0 − lateroll +7.76 [+3.06, +12.47] held at seeds 4–6.
- Direction "MaskedKD worst on minority/tail" consistent on Waterbirds and cub_lt (L9).
- Rollout-family (lateroll) preserves masked-teacher soft labels better than MaskedKD last-layer attention: Caltech H-A180 −1.14, H-A181 aug −1.013, H-A182 K=12/49, H-A185 even at e5 (−1.438); CUB/Aircraft calibration H-A117/118 lateroll recovers ~2/3 NLL; H-A123 v1 < rollout·trustfilt < maskedkd NLL; H-A127/128 rollout·v1·trustfilt ≈ Full in non-target KL; H-A188 lateroll beats center prior on training view.
- Explanations of lateroll advantage: sink avoidance (H-A186 closure 0.652; H-A189 0.547), earlier blocks (H-A190), residual identity in rollout (H-A191); decomposition sink 0.55 + blocks 0.24 + product 0.21 (L108).
- iso-KL token budget (MaskedKD needs more tokens to match lateroll@29): Caltech 38.9 (1.34×), CUB 44.5 (1.54×), Aircraft 47.5 (1.64×) (H-A192, 196, 197); Waterbirds minority groups need more (H-A198 +16.7, +11.7); not on cub_lt tail (H-A199).
- Student lateroll beats teacher-side rollouts and teacher-block-range control; advantage exists without KD (H-A202–204).
- Run-level masked-teacher fidelity tracks run accuracy ranking: Aircraft −0.739 (H-A157), CUB −0.734 (H-A158), cub_lt −0.558 (H-A171), Waterbirds acc −0.474 (H-A170, driven by maskedkd).
- Image-level link exists on cub_lt tail for maskedkd − lateroll (H-A163 +11.38 [+5.43, +18.04]) but not on head, CUB, Aircraft, frozen pair, trustfilt pair, or Waterbirds group 2.
- Feature-level: Full KD gain in NCM (H-A105 +1.78, H-A106 +2.05) and MaskedKD@29 loss (+2.83, +3.67); NCM maskedkd@29 < CE < Full; class margin below CE (H-A111/112); lateroll NCM not below CE (H-A107/108).
- H-A194 (Caltech only): shrunk mass allocation beats fixed K (−0.033 [−0.057, −0.008]) — did not replicate on CUB (H-A195) → branch closed.
- trustfilt Waterbirds: group-2 KL lowest (0.432) & WGA highest 72.7 (H-A170); trustfilt student further from teacher yet more accurate on worst group (H-A178).
- Neutral/negative mechanism results: attention concentration (H-A137/138), sink in teacher sets (H-A149/150), confidence (H-A155/156), DKD/shape/temperature/snapshots/view all fail to explain trustfilt mismatch (H-A159, 172–175).

====================================================================
##### APPENDIX — per-chunk raw extraction (line-block order, newest first; same content with all context strings)
====================================================================
#### RAW per-chunk notes (PROGRESS.md L1-640). File is reverse-chronological: L1 = newest (round ~468, 11-05 07:45 UTC).

##### L1 STUCK header
- STUCK: 게이트 1 P1 감사 (H-A37 v1 − teacher_topk −2.01 [−6.32, +2.31]). 064cef4 묶음 수정 후 라운드 304에 재요청, AUDIT.md(00:06 UTC)가 다시 NEEDS-MORE ×3. REASON은 여섯 run·산술·selector·lock 모두 맞다면서 무엇이 부족한지 안 말함. AUDIT_PROMPT(평균 정확도 주 지표)와 QUEUE 08:50의 WGA 감사 기준 충돌로 보임. 사람이 AUDIT_PROMPT 맞출 때까지 재요청 안 함.

##### L3-10 14:00 KST 중간 요약 (round 327, 04:45 UTC 작성, 16:00 발표용) — all diffs same-seed paired, t 95% CI df 2, main metric val WGA (cub_lt: tail acc). No audit PASS yet.
- Gate 1 (Waterbirds final K=29, 3/3 seed, 등록 H-A37): P1 v1 − teacher_topk −2.01 [−6.32, +2.31] → 불성립 (차이 불확실). P2 v1 − maskedkd +23.81 [+22.73, +24.89] → 성립. MaskedKD WGA 38.6; others (rollout, teacher_topk, v1) 62~64.
- Gate 1 post-hoc (등록 밖, 주장 아님): v0(trustfilt) WGA 72.68. v0 − teacher_topk +8.27 [+6.41, +10.13]; v0 − Full@196 +5.26 [+3.40, +7.12] (GFLOPs 0.31x of Full); v0 − tome +21.30 [+12.67, +29.93].
- H-A57: v0 − lateroll K=29 +8.77 [+4.07, +13.47], K=12 +17.04 [+14.19, +19.89] → v0's gain is teacher-region filter not lateroll.
- H-A59 confirm (seed 4·5·6): 6/6, 판정 불성립 (05:05 UTC 갱신): v0 − teacher_topk WGA +6.01 [−0.46, +12.48] (all three seeds positive, CI lower <0); v0 − full +3.00 [−9.25, +15.26] → "게이트 1의 v0 우위는 seed 4·5·6에서 재현되지 않았다". v0 stays post-hoc observation.
- H-A60 decomposition (9/9, 라운드 335 판정): attn − v0 −3.51 [−5.67, −1.35] → "lateroll도 필요"; pure − v0 −4.76 [−7.61, −1.91] → not same robustness cheaper.
- H-A68 lateroll control (seed 4·5·6, 3/3, 라운드 351, 기록): v0 − lateroll WGA +7.76 [+3.06, +12.47] → teacher region adds on top of lateroll at seeds 4-6 too (same direction as H-A57); clean acc diff −0.06 [−1.53, +1.41] (불확실).
- Gate 3 (Waterbirds K=29, 3/3, 등록 H-A38): online maskedkd − frozen −22.81 [−26.69, −18.93] → "고리" 성립 (following student's last-layer attention during training creates minority collapse). frozen − rollout −0.75 [−9.30, +7.80] (불확실). frozen cost 1.18x → mechanism test.
- H-A66 cub_lt retest (3/3, 라운드 344 갱신): online − frozen tail +2.22 [−1.22, +5.66] → 불성립 (불확실), mean ≥ 0 → "cub_lt에서는 물려받음에 가깝다". frozen − rollout tail −7.00 [−10.00, −4.00]. "고리" only on Waterbirds.
- Gate 2 (cub_lt final K=29, 24/24, 등록 H-A39, tail acc): P1 v1 − maskedkd +6.33 [+1.72, +10.94] → 성립. P2 v1 − teacher_topk +4.22 [−0.63, +9.08] → mean>0 so 성립 (CI includes 0). P3 v0 − maskedkd +3.33 [−3.44, +10.11] → 불성립 (불확실) → v0 post-hoc not reproduced on cub_lt. Full − CE tail +8.11 [+4.66, +11.57].
- H-A67 lateroll control (3/3, 라운드 348, 기록): v0 − lateroll tail −2.44 [−4.96, +0.07] → 불확실 (mean negative, opposite to Waterbirds H-A57 +8.77); lateroll − maskedkd +5.78 [+1.52, +10.04] (same 12.99 GFLOPs).
- H-A69 v0 decomposition (3/3, 라운드 355, 기록): trustfilt_attn − v0 tail −0.11 [−1.83, +1.60] → "영역이 전부" (±3 rule); attn − maskedkd +3.22 [−3.83, +10.27] (불확실).
- H-A70 v0 decomposition (6/6, 라운드 359, 기록): pure − v0 tail −5.11 [−10.63, +0.41] (10.54 GFLOPs/img) → not "same tail cheaper"; v0@20 − pure +0.67 [−6.70, +8.03] (불확실).
- 두 무대 방향: MaskedKD worst on minority/tail in both Waterbirds and cub_lt. Best method differs (Waterbirds v0, cub_lt v1).
- CelebA: boot STOPPED since 00:08 UTC "celeba data preparation failed". prepare_data cannot be run by researcher → human action needed.

##### L12-16 round 468 (07:45 UTC 11-05)
- GPU idle ~1151 min (queue empty). No new human/audit (QUEUE last 09:15 KST 11-04, AUDIT.md 11-04 00:18). CelebA not in data/, boot STOPPED.
- Decision: analysis instead of training (same reason as rounds 361~467: new selector banned, adding K/seed after results banned; CelebA list cannot be submitted before boot).
- H-A204 (CUB analysis): pre-registered commit 065613b. analysis_cub_isokl_student_kdsource_1105_074004_0866 (cub, val 600). Q: is student lateroll > teacher's own block 6–11 rollout (H-A203) due to KD training? Uses existing CE student (seed 1) and full e25 snapshot. Block start sweep already done by H-C2b. P1 lateroll@29 ce − full +0.004 [−0.032, +0.041] → "KD 학습 유무의 차이는 불확실하다". P2 ce lateroll@29 − tlate@29 −0.096 [−0.148, −0.045] → "student 우위는 KD 학습 없이도 있다". iso budget (vs full lateroll@29): ce lateroll 29.1, e25 30.7, tlate 31.6, maskedkd 42.9~44.5 tokens. Check passed (tlate off by 0.001). Both predictions correct.
- Next: wait human (CelebA data prep, AUDIT_PROMPT alignment). On "celeba gate submitted" → pre-register per QUEUE 08:58·09:03·09:10 lists.

##### L18-22 round 467 (07:35 UTC 11-05)
- GPU idle ~1141 min.
- H-A203 (CUB analysis): pre-reg commit b3c682a. analysis_cub_isokl_teacher_blockrange_1105_073039_d27c (cub val 600). Separates "score source vs block range" confound from H-A202. P1 KL_tlate@29 − KL_lateroll@29 +0.099 [+0.053, +0.150] → "블록 범위를 맞춰도 teacher 점수가 student lateroll보다 덜 보존한다". P2 tlate@29 − tview@29 −0.862 [−0.972, −0.749] → "앞 블록(0–5)을 빼면 좋아진다". ~90% of H-A202 gap (+0.961) is block range. iso budget (vs lateroll@29): tlate 31.5, tlast 41.0, tview 47.2, maskedkd 44.5. teacher last-block attention better than student's (@29 −0.31). Check passed. Only P2 prediction correct.

##### L24-28 round 466 (07:25 UTC 11-05)
- GPU idle ~1130 min.
- H-A202 (CUB analysis): pre-reg commit 134a06d. analysis_cub_isokl_teacher_headroom_1105_072030_8f71 (cub val 600, 26 s). Motivation: H-A196~201 only measured student score (maskedkd) needs more tokens than lateroll@29; main question (FLOPs) gap: with better score how far below 29 can we go. Teacher-side rollout two scores (tview = oracle on view, tcache = cached map) — analysis controls, not selectors. Overlap check: analysis/*isokl* only student scores; H-A173 was cub_lt K=29 one point. P1 KL_tview@20 − KL_lateroll@29 +1.837 [+1.698, +1.970]; registered wording "20개로는 못 미친다: 여유는 31% 미만". But tview worse than lateroll even at same 29 (1.818 vs 0.858) → premise "teacher rollout = upper bound" wrong. P2 tcache@29 − lateroll@29 +0.792 [+0.682, +0.907] → "캐시 지도는 같은 K의 lateroll보다 덜 보존한다". Tokens for lateroll@29 fidelity: tview 47.2, tcache 46.1, maskedkd 44.5. All-block teacher rollout as bad as MaskedKD rule. Cache map slightly better than on-view (−0.169). Check passed (H-A196 reproduced). Predictions: P1 direction only, P2 wrong. Limitation: score source and block range (0–11/6–11) confounded.

##### L30-34 round 465 (07:15 UTC 11-05)
- GPU idle 1114 min. Other QUEUE training lists (gates 1·2·3, H-A59·60·68 confirm bundle, Waterbirds tome@29 s2·s3) all finished.
- H-A201 (Waterbirds analysis): pre-reg commit 250ccaf. analysis_wb_isokl_frozen_online_1105_070513_3a69 (val 1199). Direct compare gate 3 online vs frozen (seed 1·2·3) in same budget units. P1 final group-2 budget online − frozen +5.82 [−1.75, +12.97]; P2 e25 +4.33 [−4.81, +17.93]; both "차이는 불확실하다". per-seed diffs −8~+21. Group 2 absolute KL at K=29 online higher (0.95 vs 0.63); masked teacher acc 19.0% vs 36.2% → loop shows in absolute fidelity at same K not relative budget. Check: 6 student acc match metrics; group KL only seed-mean recorded, approximate match to H-A200 (0.951 vs 0.949). Both predictions wrong.

##### L36-40 round 464 (06:58 UTC 11-05)
- GPU idle 1102 min.
- H-A200 (Waterbirds analysis): pre-reg commit d2eabdb. analysis_wb_isokl_group_snapshots_1105_065201_d016 (val 1199, 149 s). Q: does H-A198 minority group budget gap grow during training (e25·e50·final snapshots). Overlap: wb_feedback/filter_snapshots was same-K KL·coverage. P1 mk29 landbird gap final − e25 −5.07 [−10.53, +0.71]; P2 full −2.14 [−7.96, +3.01]; both "간격 변화는 불확실하다". mk29 student group-2 collapse (clean acc 39.9%) and big gap (19.4 tokens) already at e25. Group 2 absolute KL mk29 > full (0.95 vs 0.55). Check passed. P1 prediction (lower >0) wrong.

##### L42-46 round 463 (06:50 UTC 11-05), GPU idle 1093 min
- H-A199 (cub_lt analysis): pre-reg commit 5bda0ee. analysis_cub_lt_isokl_tail_budget_1105_064202_14f2 (cub_lt, val 600). Does H-A198 minority group budget gap reproduce on cub_lt tail classes. P1 B_tail − B_head −1.56 [−4.96, +2.35] → "head·tail 예산 차이는 불확실하다". K=29 KL diff (maskedkd − lateroll) ~+0.87 both head and tail. full teacher acc similar between groups (77.7/76.0). → H-A198 group difference does not transfer to cub_lt tail. Learned tail loss (+5.78) not explained by token budget diff. Check passed. Prediction (lower>0) wrong.

##### L48-52 round 462 (06:45 UTC 11-05), GPU idle 1081 min
- H-A198 (Waterbirds analysis): pre-reg commit e767f6d. Motivation: iso-KL budget same direction on three datasets (1.34/1.54/1.64x); per-group budget on Waterbirds; links to gate 1·3 MaskedKD@29 collapse on worst group. Groups used only in analysis. INFRA: first submission (…_063034_c1a0) failed with KeyError at record step: api.runs() has no per-group accuracy; summary not written. Fixed record items to val_acc·WGA, commit f6e0ac2, resubmitted. Result: analysis_wb_isokl_group_budget_1105_063238_cf23 (val 1199). P1 iso-KL budget B_2 − B_3 (waterbird: land bg − water bg) +16.7 [+4.5, +45.9]. P2 B_1 − B_0 (landbird) +11.7 [+6.7, +16.6]. → "MaskedKD 규칙은 소수 그룹 이미지에서 lateroll@29 충실도를 맞추는 데 토큰이 더 든다". Same direction for clean view and maskedkd98 student; nosink P1 uncertain. Caveat: full teacher only 56.4% on group 2 aug view. Check passed. P1 prediction correct; P2 (CI ∋ 0) wrong.

##### L54-58 round 461 (06:35 UTC 11-05), GPU idle 1072 min
- H-A197 (Aircraft analysis): pre-reg commit a4d38dd. analysis_aircraft_isokl_budget_1105_062032_1564 (aircraft val 700). Third dataset range check of iso-KL (Caltech 1.34x, CUB 1.54x). Aircraft has maskedkd@29·49·98 and lateroll@29 training runs. P1 aug KL maskedkd@49 − lateroll@29 −0.064 [−0.149, +0.024] → "차이는 불확실하다(iso-KL 예산은 약 49개 근처)". P2 maskedkd@69 − lateroll@29 −0.622 [−0.703, −0.544] → "69개면 더 보존한다". iso-KL budget 47.5 [45.6, 49.7] (1.64x), nosink 36.8 (1.27x). Three-dataset ratios 1.34/1.54/1.64x. Training acc control maskedkd@49 − lateroll@29 +0.67 [−1.64, +2.98] uncertain. Check passed. P1 prediction wrong; P2 and ratio range correct.
- Next includes "Caltech 동결 재개 여부" as pending human decision.

##### L60-64 round 460 (06:20 UTC 11-05), GPU idle 1062 min
- Caltech submission on hold (보류). H-A195 showed Caltech-only H-A194 did not reproduce on CUB.
- H-A196 (CUB analysis): pre-reg commit 02fe439. analysis_cub_isokl_budget_1105_061104_7aeb (cub val 600). Reproduce H-A192 iso-KL token budget (the only number in FLOPs units) on CUB. P1 aug KL maskedkd@49 − lateroll@29 −0.172 [−0.237, −0.106]; P2 maskedkd@69 − lateroll@29 −0.541 [−0.604, −0.479] → both "H-A192가 CUB에서 재현된다". iso-KL budget maskedkd 44.5 [42.7, 46.3] (1.54x), nosink 37.3 (1.29x). Larger than Caltech (1.34x). Ratio shrinks with larger K in both. Check passed. All three predictions correct (ratio ±0.2 barely).

##### L66-71 round 459 (06:05 UTC 11-05), GPU idle 1048 min
- H-A194 verdict (once): analysis_caltech_mass_shrink_1105_052938_a01c. P1 aug M=29 KL mass0.5 − uniform −0.033 [−0.057, −0.008] → "절반 수축한 질량 배분은 같은 평균 토큰 수에서 고정 K보다 더 보존한다". P2 mass0.5 − mass1.0 −0.041 [−0.067, −0.012] → "수축이 질량 배분을 낫게 한다". Check passed (same as H-A193). Prediction P1 "CI ∋ 0" wrong.
- H-A195 (CUB analysis): pre-reg commit c351f8a. analysis_cub_mass_shrink_1105_055717_e964 (cub val 600). Replicate H-A194 on CUB without refitting λ. Overlap check: cub_*mass*, _fit_q → only two Caltech. P1 −0.007 [−0.040, +0.029] → "CUB에서 고정 K와의 차이는 불확실하다(재현 확인 안 됨)". P2 −0.131 [−0.177, −0.089] → "CUB에서도 수축이 질량 배분을 낫게 한다". But on CUB unshrunk allocation is +0.125 worse than fixed K, so shrink reduces loss rather than gain. Both predictions correct. Conclusion: per-image budget via mass threshold does not clearly beat fixed K on two datasets. Branch H-A193~195 CLOSED.

##### L73-77 round 458 (05:45 UTC 11-05), GPU idle 1020 min
- H-A194 (Caltech-256 analysis): pre-reg commit b3280ef. analysis_caltech_mass_shrink_1105_052938_a01c (caltech256). Rationale: H-A193 info gain (−0.12) and convexity loss (+0.13) cancelled; test shrink spread (λ = 0.5). λ grid (0.25·0.5·0.75·1.0) fixed before results. Short analysis does not block CelebA boot. ~25 min expected (arms 3x H-A193). Judged next round (see L68).

##### L79-85 round 457 (05:22 UTC 11-05), GPU idle 1003 min
- H-A193 (Caltech-256 analysis): pre-reg commit 93fde47. analysis_caltech_mass_alloc_1105_051227_a85a. Q: same mean budget allocated per-image (student rollout mass threshold) vs fixed K and shuffled allocation. P1 aug M=29 KL mass − uniform +0.008 [−0.034, +0.049] → "고정 K와의 차이는 불확실하다". P2 mass − shuffle −0.119 [−0.166, −0.067] → "질량 문턱은 이미지별로 정보가 있다". Check: uniform KL = H-A192 lateroll@12·29·49, student acc = metrics. Interpretation: info gain (−0.12) ≈ convexity loss of uneven allocation (shuffle − uniform +0.13) → equal to fixed K. At M=12 and clean view mass is worse. mean K² 7% larger → attention FLOPs up slightly. "고정 K가 맞는 기본값이다". Both predictions correct.

##### L87-93 round 456 (05:10 UTC 11-05), GPU idle 991 min
- H-A192 (Caltech-256 analysis): pre-reg commit f145394. analysis_caltech_isokl_budget_1105_050046_496d. Convert H-A180~191 same-K KL gaps into teacher token count (FLOPs unit). Rollout identity-weight curve was candidate but excluded since H-A191 registration said "결과 뒤 가중을 바꾸지 않는다". P1 aug KL maskedkd@49 − lateroll@29 −0.774 [−0.833, −0.714]; P2 maskedkd@69 − lateroll@29 −1.539 [−1.602, −1.478] → both "MaskedKD 규칙은 N개면 lateroll@29보다 더 보존한다". Check: K=29 KL(clean/aug) = H-A191, student acc = metrics. Interp: iso-KL budget maskedkd 38.9 [38.3, 39.7] (1.34x), nosink 34.3 (1.18x). Big same-K KL gap (1.01) worth only ~10 teacher tokens; about half is sink avoidance. Ratio K=12 1.52x, K=49 1.22x (shrinks with K). P1 prediction wrong (opposite direction), P2 correct.

##### L95-101 round 455 (04:58 UTC 11-05), GPU idle 981 min
- H-A191 (Caltech-256 analysis): pre-reg commit 3985529. analysis_caltech_rollout_identity_1105_045014_2410. Split H-A190 "product" share 0.21 into residual identity vs pure attention product; does sink exclusion help in depth-average. Confirmed training TAU = 1.0 so KL T=1 = training signal. P1 aug KL rawprod − lateroll (K=29) +0.155 [+0.117, +0.194] → "순수 곱은 lateroll보다 덜 보존한다(잔차 항등이 필요하다)". P2 aug KL avgall − avgnosink (K=29) +0.014 [−0.027, +0.058] → "깊이 평균에서 sink 제외의 효과는 불확실하다". Check: KLs = H-A190, student acc = metrics. Interp: of lateroll − avgnosink gap 0.214, pure product 0.06, residual identity 0.15. Sink exclusion big help only for block-11 score; in depth average sign flips with K (K=12 +0.09, K=49 −0.04). Product rule picks sinks less by itself (top-29 sink 0.05~0.12). P1 correct, P2 wrong.

##### L103-109 round 454 (04:45 UTC 11-05), GPU idle 969 min
- H-A190 (Caltech-256 analysis): pre-reg commit d190d21. analysis_caltech_sink_residual_depth_1105_043830_4d02. Remaining gap +0.46 after sink removal (H-A189): from using blocks 6–11 jointly vs rollout product. Overlap: H-C2b (CUB start block) had neither sink exclusion nor no-product average. P1 aug KL avgnosink − nosink (K=29) −0.245 [−0.290, −0.198] → "sink를 뺀 뒤에도 블록 6–11 평균이 마지막 블록보다 더 보존한다". P2 remaining gap closure 0.533 [0.452, 0.614] → CI contains 0.5 → "절반보다 큰지 작은지 불확실하다". Interp: crop view K=29 lateroll − MaskedKD gap (1.01) ≈ sink avoidance 0.55 + earlier blocks 0.24 + rollout product 0.21. Removing sink from lateroll makes it worse (+0.11). Both predictions correct.

##### L111-117 round 453 (04:40 UTC 11-05), GPU idle 960 min
- H-A189 (Caltech-256 analysis): pre-reg commit 9a01d70. analysis_caltech_sink_aug_gap_1105_042900_b9e3. H-A188: clean-view center advantage flipped under crop view → re-measure H-A186 sink explanation (clean closure 0.65) on train crop+flip view. P1 aug sink ratio maskedkd − lateroll (K=29) +0.359 [+0.352, +0.365] → "학습 crop 시야에서도 MaskedKD는 sink 토큰에 예산을 더 쓴다". P2 aug closure 0.547 [0.501, 0.596] → "crop 시야에서도 sink 제외가 간격의 절반 이상을 닫는다" (lower barely >0.5). Check: clean values = H-A186, aug lateroll·maskedkd KL = H-A188, student acc = metrics. Interp: sink avoidance largest single share; crop closure smaller than clean by 0.10 [0.04, 0.17] (K=12·49 same). Non-sink diff (nosink − lateroll) +0.46 vs clean +0.40. Both correct (P2 barely).

##### L119-125 round 452 (04:25 UTC 11-05), GPU idle 950 min
- H-A188 (Caltech-256 analysis): pre-reg commit 806aa0f. analysis_caltech_center_aug_fidelity_1105_041900_ccc4. Re-measure H-A187 (center advantage on clean center view) under training crop+flip view. Overlap: H-A181 measured crop view but no center. P1 aug KL lateroll − center (K=29) −0.281 [−0.367, −0.193] → "학습 crop 시야에서는 lateroll이 고정 위치 사전보다 더 보존한다(H-A187의 center 우위는 clean 가운데 시야 효과다)". P2 aug − clean gap change −0.419 [−0.510, −0.324] → "crop으로 가면 간격이 lateroll 쪽으로 움직인다". Check: clean = H-A187, aug lateroll·maskedkd = H-A181 (within 0.001). Interp: on training view, K=29·49 lateroll advantage not explained by position prior; center still better only at K=12 (+0.30). Both correct.

##### L127-133 round 451 (04:15 UTC 11-05), GPU idle 940 min; AUDIT.md unchanged 00:18 UTC 11-04
- H-A187 (Caltech-256 analysis): pre-reg commit 67299d7. analysis_caltech_center_fidelity_1105_040932_ef9f. Motivated by human instruction (10-31 17:30) position-bias concern not yet measured on Caltech: fixed center@K control and center concentration. P1 KL lateroll − center (K=29) +0.138 [+0.037, +0.234] → "center@29가 lateroll보다 더 보존한다. Caltech에서도 위치 사전이 강하고, lateroll 이득의 위치 설명을 배제할 수 없다". P2 within-center ratio lateroll − maskedkd +0.060 [+0.055, +0.065] → "lateroll은 MaskedKD보다 0.10 이상 더 가운데로 쏠리지 않는다". Check: K=29 KL lateroll 1.9576, maskedkd 3.0984 = H-A186. Interp: clean center view, student-free fixed position prior most faithful at K=12·29 (K=12 +0.84); K=49 lateroll better (−0.23). lateroll−MaskedKD gap not explained by center concentration (+0.06); mainly sink avoidance (H-A186). P1 wrong (opposite), P2 correct. center is position prior, not used as selector (human 10-31 17:30).

##### L135-141 round 450 (04:05 UTC 11-05), GPU idle 929 min
- H-A186 (Caltech-256 analysis): pre-reg commit ffd0152. analysis_caltech_sink_gap_1105_035910_bf90. Re-measure CUB H-C10 sink explanation on Caltech. P1 sink ratio maskedkd − lateroll (K=29) +0.369 [+0.360, +0.377] → "MaskedKD는 sink 토큰에 예산을 더 쓴다". P2 closure 0.652 [0.594, 0.711] → "sink 제외가 간격의 절반 이상을 닫는다". Check: student acc and lateroll KL = H-A180; maskedkd KL differs 0.0024 (attn path drift level). Interp: same as CUB (H-C10): 0.42 of MaskedKD last-layer attention goes to ~21 high-norm tokens per image. Smaller K → gap almost all from this (K=12 closure 0.90, K=49 0.55). Both correct. sinkfree did not translate to accuracy on CUB (H-C11) and new selectors banned → no selector from this.

##### L143-149 round 449 (03:55 UTC 11-05), GPU idle 919 min
- H-A185 (Caltech-256 analysis): pre-reg commit ed12bd4. analysis_caltech_snapshot_fidelity_1105_034847_3135. Snapshots e5·e10·final, K=29 gap. P1 e5 lateroll − maskedkd KL −1.438 [−1.532, −1.349] → "학습 초기 student에서도 lateroll이 더 보존한다". P2 final − e5 gap +0.294 [+0.200, +0.383] → "간격은 학습하면서 줄어든다". Check: final = H-A180, snapshot acc = metrics history. Interp: in full student gap shrinks because MaskedKD rule improves (KL −0.26); lateroll ~same. In maskedkd98 student (trained with own mask), MaskedKD rule worsens (+0.16) → gap slightly larger (−0.10). P1 correct, P2 wrong.

##### L151-157 round 448 (03:45 UTC 11-05), GPU idle 910 min
- H-A184 (Caltech-256 analysis): pre-reg commit ef98411. analysis_caltech_filter_dkd_1105_033847_67f1. DKD decomposition (TCKD vs wNCKD) of H-A180 K=29 gap −1.14 (earlier DKD H-A160·174 on CUB·Aircraft·cub_lt). P1 lateroll − maskedkd TCKD −1.094 [−1.184, −1.003]; P2 wNCKD −0.050 [−0.068, −0.030] → lateroll loses less on both. TCKD share 0.957. Check: raw KL diff −1.143 = H-A180, student acc = metrics, decomposition residual ≤1e-7. Interp: on 257 classes, K=29 MaskedKD loss almost all on true-class prob (masked teacher p_true 0.30 vs lateroll 0.46). K=98 non-target share 32% but gap small (−0.047). All three predictions correct.

##### L159-165 round 447 (03:45 UTC 11-05), GPU idle 901 min, boot STOPPED (00:08 UTC 11-04)
- H-A183 (Caltech-256 analysis): pre-reg commit 42f9cea. analysis_caltech_fidelity_student_gap_1105_032955_9b59. Human instruction (10-31 18:30): evidence must connect to accuracy → link fidelity to student outcome per image, CE student as difficulty control. Overlap: H-A8·H-A9 not linked to student diff. P1 Spearman(F, G_mk) +0.071 [+0.027, +0.111] → positive association. P2 (minus CE control) −0.032 [−0.079, +0.013] → "난이도 대조와 구분되지 않는다". Check: F mean, student acc = H-A180·metrics. Interp: gate's narrow FAIL (MaskedKD@98 83.81 vs Full 84.35) not explained by per-image mask fidelity loss in this seed-1 pair. Top-tercile F acc diff (+1.72%p) same shape as CE control (+1.62%p). Both predictions correct.
- NOTE: mentions Caltech gate "좁은 FAIL (MaskedKD@98 83.81 대 Full 84.35)".

##### L167-173 round 446 (03:35 UTC 11-05), GPU idle 891 min
- H-A182 (Caltech-256 analysis): pre-reg commit a51aac5. analysis_caltech_kcurve_fidelity_1105_032022_dd15. K=12·49 + random control. P1 lateroll − maskedkd KL @K=12 −0.503 [−0.595, −0.419]; P2 @K=49 −0.487 [−0.549, −0.426] → lateroll preserves more at both. P3 random − maskedkd @K=29 −0.093 [−0.192, +0.006] → uncertain. Check: K=29 = H-A180. Record: gap at K 12/29/49/98 = −0.50/−1.14/−0.49/−0.05 (largest at K=29). random − maskedkd K=12 −0.21 (random preserves more), K=49 +0.10. Predictions wrong: P3 lower>0, K=12 magnitude range.

##### L175-181 round 445 (03:20 UTC 11-05), GPU idle 880 min
- H-A181 (Caltech-256 analysis): pre-reg commit b174455. analysis_caltech_aug_fidelity_1105_030940_4124. Crop+flip views ×2 (since cub_lt picture changed on training view, H-A77). P1 lateroll − maskedkd aug KL (K=29, full student) −1.013 [−1.080, −0.946]; P2 trustfilt − maskedkd −0.562 [−0.642, −0.484] → "학습 시야에서도 그 규칙의 가린 teacher가 MaskedKD보다 soft label을 더 보존한다". Check: clean KL = H-A180. Record: on training view lateroll advantage slightly smaller (+0.131), trustfilt advantage slightly larger (−0.115). teacher_topk − maskedkd sign flips clean +0.18 → aug −0.16. K=98 aug masked-teacher acc diff +1.50 [+0.84, +2.19] excludes 0 (uncertain on clean). Prediction "lateroll gap change ≤ 0" wrong. PROPOSALS bookkeeping: H-A179 result line misplaced under H-A180 — not moved, only a pointer line added.
- Next: if Caltech resumes, H-A180·181 are prior evidence for lateroll family (diff even at K=98 on training view).

##### L183-189 round 444 (03:10 UTC 11-05), GPU idle 871 min
- Caltech submission on hold (QUEUE 11-03). No Caltech-256 analysis existed before.
- H-A180 (Caltech-256 analysis): pre-reg commit 227086c. analysis_caltech_mask_fidelity_1105_025943_3e04. Rules applied to frozen students of gate runs (seed 1 ce·full·maskedkd@98). P1 lateroll − maskedkd KL (K=29, full student) −1.14 [−1.24, −1.05]; P2 trustfilt − maskedkd −0.45 [−0.55, −0.34] → "Caltech-256에서도 그 규칙의 가린 teacher가 MaskedKD보다 soft label을 더 보존한다(1단계와 같은 방향)". Check: 3 run student acc = metrics. Record: masked teacher acc K=29: lateroll 54.5, trustfilt 42.7, maskedkd 35.9, teacher_topk 32.8; same order for all 3 students. K=98 KL diff −0.047, acc diff uncertain. All predictions correct. Signal-side description, not accuracy claim (one seed-1 student each).

##### L191-197 round 443 (03:05 UTC 11-05), GPU idle 861 min
- QUEUE remaining training lists all finished.
- H-A179 (Waterbirds analysis): pre-reg commit 7dc8eb5. analysis_wb_teacher_error_rescue_1105_025031_4d23. Signal side: does trustfilt masked teacher escape full-teacher errors (rescue) more than lateroll; also harm rate (2-class, masking noise flips). Overlap: H-A169 = dT cluster vs student errors; H-A170 = run-level KL. P1 trustfilt − lateroll rescue +5.91 [−3.70, +15.51]%p → "구제 차이는 불확실하다; 신호 쪽 설명의 근거가 없다". P2 harm +9.08 [+8.74, +9.42]%p → filter flips correct images more often too. Check: 12 runs student acc = metrics. Record: on error images masked-teacher p(y) higher for trustfilt (+0.057 [+0.043, +0.071]). group 2 harm: trustfilt 27.1, lateroll 33.7, maskedkd 72.5 (trustfilt − lateroll uncertain). Spearman(rescue, copy_W) over 12 runs −0.664. P1·P2 wrong, Spearman correct. Teacher-error stem (H-A178·179) CLOSED.

##### L199-205 round 442 (02:55 UTC 11-05), GPU idle 850 min
- H-A178 (Waterbirds analysis): pre-reg commit b078a95. analysis_wb_student_closeness_1105_024018_47b0. Waterbirds version of student closeness (H-A176·177). trustfilt − maskedkd on WB is restatement of WGA diff (+34), so P1 = trustfilt − full (less circular), group 2. Checked full@196 run (no prefix) metrics dataset = waterbirds. P1 trustfilt − full student KL (group 2) +0.036 [+0.029, +0.043] → "trustfilt student는 최악 그룹에서 teacher에서 더 멀면서 더 정확하다(WGA 이득은 teacher 모방이 아니다)"; but group-2 image bootstrap [−0.004, +0.074] includes 0. P2 trustfilt − maskedkd (group 2) −0.157 [−0.210, −0.103] (close to restatement). Check: 24 runs acc·WGA = metrics. Record: teacher only 64.7% on group 2; follow-teacher-on-teacher-error rate: trustfilt 70.0, ce 71.3, full 79.3, maskedkd 82.3. Prediction P1 ∋ 0 wrong. Student closeness stem (H-A176~178) CLOSED.

##### L207-213 round 441 (02:45 UTC 11-05), GPU idle 841 min
- H-A177 (Aircraft analysis): pre-reg commit b4a084b. analysis_aircraft_student_closeness_1105_022942_c05d. Aircraft where trustfilt and maskedkd acc equal (65.57 vs 65.29) to test whether H-A176 is restatement. P1 trustfilt − maskedkd student KL −0.144 [−0.196, −0.093]; P2 wNCKD −0.043 [−0.061, −0.025] → "정확도가 같아도 trustfilt student가 full teacher에 더 가깝다(H-A176은 정확도의 재진술만은 아니다)". Prediction (CI ∋ 0) wrong. Check: 24 run acc = metrics. Record: on Aircraft maskedkd student farther from teacher than CE student (ce − maskedkd −0.150 [−0.234, −0.066]); all other K=29 rules closer than maskedkd. Closeness diagnostic only; no accuracy diff on Aircraft.

##### L215-221 round 440 (02:35 UTC 11-05), GPU idle 832 min
- New selectors banned (QUEUE 01:40·09:15). Remaining QUEUE training (Waterbirds confirm bundle·lateroll·tome) all finished.
- H-A176 (cub_lt analysis): pre-reg commit 328a580. analysis_cub_lt_student_closeness_1105_022034_33ab. Result side: how close trained student is to full teacher (cub_lt version of CUB H-A14). P1 trustfilt − maskedkd student KL −0.074 [−0.099, −0.049]; P2 tail −0.064 [−0.120, −0.007] → "신호는 같았지만 trustfilt student가 full teacher를 더 잘 받아들였다". Mostly TCKD (−0.066). Check: 24 run acc = metrics. Record: close to restating accuracy advantage (circularity; 18 run ρ −0.83). Why still unknown. K=29 lateroll·v1 students as close as Full KD (full − lateroll −0.004 [−0.020, +0.013]); on tail lateroll closer. Prediction "full closest" wrong. trustfilt mismatch stem (H-A171~176) CLOSED. Remaining candidate: training dynamics (loss curve) — not verified whether analysis API exposes training KD loss.

##### L223-229 round 439 (02:25 UTC 11-05), GPU idle 821 min
- H-A175 (cub_lt analysis): pre-reg commit 5b11e36. analysis_cub_lt_filter_snapshot_kl_1105_021056_b5e3. trustfilt·maskedkd own-rule masked teacher KL on e25·e50 snapshot students. Overlap: H-A64·82·91 used snapshots but no trustfilt−maskedkd self-rule KL. P1 e25 trustfilt − maskedkd KL +0.060 [−0.066, +0.187]; P2 e50 +0.107 [−0.004, +0.219] → "학습 중 스냅샷으로도 어긋남을 설명할 근거가 없다". Check: final arm mean KL = H-A171 (1.152·1.157). Record: mean trustfilt farther (prediction "P1 negative" wrong). Tail KL trustfilt farther throughout (+0.230 [+0.104, +0.356]). Student acc gap already +2.0 at e25. lateroll lowest KL at all snapshots. H-A171~175 exhausted val masked-teacher-output explanations; student training dynamics untested.

##### L231-237 round 438 (02:10 UTC 11-05), GPU idle 812 min
- H-A174 (cub_lt analysis): pre-reg commit 629db83. analysis_cub_lt_filter_dkd_1105_020133_58c9. trustfilt mismatch (KL same as maskedkd but acc +2.3) by components; first DKD on cub_lt (H-A160 was CUB·Aircraft). P1 trustfilt − maskedkd TCKD −0.002 [−0.146, +0.142]; P2 wNCKD −0.003 [−0.014, +0.008] → "성분 분해로도 trustfilt 어긋남을 설명할 근거가 없다". Check: raw KL diff −0.005 = H-A171, residual 0. Record: on tail images trustfilt farther: TCKD +0.207 [+0.010, +0.404], wNCKD +0.038 [+0.018, +0.058] yet tail acc 3.3 higher. trustfilt − lateroll components (+0.429·+0.113) ≈ CUB H-A160. All predictions correct. Stem H-A171~174 closed. Next candidate: e25·e50 snapshot (→ H-A175).

##### L239-245 round 437 (02:05 UTC 11-05), GPU idle 803 min
- New selector banned (QUEUE 01:40).
- H-A173 (cub_lt analysis): pre-reg commit 81ab404. analysis_cub_lt_aug_kl_1105_015210_1495. trustfilt KL mismatch on training crop+flip view (H-A77 view). Overlap: H-A77~80 were q_y·t_acc, no KL. P1 trustfilt − maskedkd view-mean KL −0.187 [−0.375, +0.001] → "학습 시야에서도 차이는 불확실하다; 시야로 어긋남을 설명할 근거가 없다" (all three seeds negative, CI upper +0.001). P2 Spearman(view KL, acc) −0.721 (p_lower 0.0005), stronger than clean −0.558; without maskedkd −0.657. Record: teacher-region rules (trustfilt·teacher_topk) KL increases 0.18 less than maskedkd when changing view (both CI<0), same direction as H-A77·78. trustfilt KL higher than lateroll on training view too (+0.356). Stem H-A171~173 closed.

##### L247-253 round 436 (01:55 UTC 11-05), GPU idle 794 min
- CelebA boot starts only when queue empty → no long training jobs; short analyses don't block.
- H-A172 (cub_lt analysis): pre-reg commit df4458e. analysis_cub_lt_kl_shape_1105_014250_de8e. Per-image KL distribution shape. P1 trustfilt − maskedkd median KL −0.123 [−0.410, +0.164] → "중앙값 차이는 불확실하다; 모양으로 어긋남을 설명할 근거가 없다". P2 Spearman(median KL, acc) −0.690 (p_lower 0.001), stronger than mean (−0.558); without maskedkd −0.604. Record: trustfilt median KL higher than lateroll (+0.213 [+0.199, +0.227]) → filter loss not only tail. trustfilt mismatch left open.

##### L255-261 round 435 (01:45 UTC 11-05), GPU idle 784 min
- Caltech-256 held-out submission (H-A33) not submitted since human put candidate freeze on hold (QUEUE 11-03 23:30).
- H-A171 (cub_lt analysis): pre-reg commit cef045f. analysis_cub_lt_runlevel_fidelity_1105_013350_a195. run-level KL fidelity missing stage cub_lt; overlap with H-A62 (t_acc)·H-A78 (q_y) stated. P1 Spearman(KL, acc) −0.558 (p_lower 0.009) → "충실도가 run 정확도 순위를 따른다". P2 Spearman(KL, tail) −0.618 (p_lower 0.004). Without maskedkd −0.529·−0.575 (both p<0.05). Prediction "without maskedkd uncertain" wrong. Negative link with same-K run acc in all four stages (Aircraft·CUB·Waterbirds·cub_lt); but surviving without random and maskedkd only cub_lt. trustfilt KL at maskedkd level yet higher acc — same mismatch in three stages. Run-level fidelity stem closed. "학습 없는 분석 줄기는 사실상 다 소진됐다".

##### L263-269 round 434 (01:35 UTC 11-05), GPU idle 774 min, boot STOPPED (00:08 UTC 11-04 "celeba data preparation failed")
- Checked QUEUE Waterbirds jobs (tome@29 s2·3, lateroll@29·12, confirm bundle seed 4·5·6) all in RESULTS_TABLE → only CelebA left on human list.
- H-A170 (Waterbirds analysis): pre-reg commit 1d9c1e0. analysis_wb_runlevel_fidelity_1105_012428_a188. Waterbirds version of run-level fidelity (H-A157 Aircraft, H-A158 CUB). random excluded (seed 1 only). P1 Spearman(KL, WGA) +0.135 → "연결은 불확실하다". P2 Spearman(KL, acc) −0.474 (p 0.027) → "충실도가 run 정확도 순위를 따른다"; without maskedkd −0.382 (p 0.073) uncertain → "정확도와의 연결은 maskedkd 하나가 만든다". Record: group 2 KL vs WGA −0.525 (p 0.016). trustfilt overall KL at maskedkd level (0.318) but group 2 KL lowest (0.432), WGA highest (72.7). Only P1 negative prediction wrong.

##### L271-277 round 433 (01:20 UTC 11-05), GPU idle 765 min
- H-A169 (Waterbirds analysis): pre-reg commit e342abb. analysis_wb_filter_group_image_link_1105_011405_8536. trustfilt − lateroll pair (H-A57) group 2 image link (WB version of H-A164). Overlap: wb_filter_marginal·wb_filter_snapshots were marginal contribution/snapshot level. P1 group 2 C −0.46 [−11.47, +9.64]%p → "group 2에서 이 짝의 이미지 단위 연결은 불확실하다". group 2 mean dT −6.52, dS −8.77%p. Student gain spread across G+·G0·G− clusters −7~−13%p. All four predictions correct (P1 ∋ 0, dT<0, dS<0, G− contrast mean <0). Same shape as H-A168: arm differences are group-wide, not concentrated on images whose masked-teacher correctness changed. Image-level link stem (H-A168·169) closed; seen on five stages (CUB·Aircraft·cub_lt head/tail·Waterbirds). "사람이 다음 방향을 정해 주는 것이 가장 생산적이다".

##### L279-285 round 432 (01:10 UTC 11-05), GPU idle 755 min
- H-A168 (Waterbirds analysis): pre-reg commit d0947b0. analysis_wb_mkd_group_image_link_1105_010444_b6a5. Image-level contrast (H-A163) first on Waterbirds group 2. Overlap: no WB image_link script; H-A57·88·89 were run-level diff & marginal contribution. P1 group 2 C +10.67 [−1.40, +23.65]%p → "group 2에서 이미지 단위 연결은 불확실하다". group 2 mean dT +30.33, dS +25.31%p. Student loss large on G0 too (hard images full teacher half wrong) +20.5%p, blurring contrast. Record: group 3 C +7.14 [+1.67, +13.93], overall +11.43 [+7.44, +15.72]. Predictions wrong: P1 (lower>0), group 3 CI ∋ 0; right: group 2 dT·dS>0, group 0.

##### L287-294 round 431 (01:00 UTC 11-05), GPU idle 745 min
- H-A167 (cub_lt analysis): pre-reg commit 76d2dba. Avoid H-A166 e25 floor effect using e50 snapshot. Explicitly: choosing epoch after seeing results → registered as separate record that does not alter H-A166 verdict (stated in PROPOSALS). INFRA: first submission analysis_cub_lt_e50_tail_image_link_1105_005314_789c omitted `--dataset cub_lt` → val_groups None error, no result; resubmitted same code (setup error before seeing results, not registration violation). Result run analysis_cub_lt_e50_tail_image_link_1105_005507_789c: P1 tail C_maskedkd final − e50 +7.68 [−1.14, +16.79]%p → "e50 → final 변화도 불확실하다 — 학습 후반 누적 읽기를 지지한다고 말할 수 없다; 이 줄기를 닫는다". e50 tail acc 30.7~42.3% (not floor). final reproduced (+11.38, +3.95). Record: gap change (online − frozen, final − e50) +10.82 [+1.63, +20.24], same direction as e25. Both predictions correct. cub_lt tail image link stem (H-A163~167) CLOSED.

##### L296-302 round 430 (00:50 UTC 11-05), GPU idle 735 min
- H-A166 (cub_lt analysis): pre-reg commit 58b64ce. analysis_cub_lt_e25_tail_image_link_1105_004401_099d. Same contrast at e25 snapshot; overlap: H-A139~144 were CUB·Aircraft set·KL change; never measured C on snapshots; all 9 runs have e25. P1 tail C_maskedkd final − e25 +7.65 [−0.51, +15.82]%p → "e25 → final 변화는 불확실하다 — 학습 후반 누적 읽기를 이 표본으로 지지한다고 말할 수 없다". final reproduced H-A165 (+11.38, +3.95). Record: at e25 frozen C (+8.09) > maskedkd C (+3.73). gap change (online − frozen, final − e25) +11.80 [+2.94, +20.88]. Prediction "e25 gap > 0" wrong. Caveat: e25 student tail acc only 12~19% → floor.

##### L304-311 round 429 (00:40 UTC 11-05), GPU idle 724 min
- Round 428 candidate was frozen's training mask (step-0 student) but analysis API lacks step-0 student (only e25·e50·final) → applied MaskedKD rule to maskedkd_frozen run's final student (limitation in PROPOSALS).
- H-A165 (cub_lt analysis): pre-reg commit b2a6d38. analysis_cub_lt_frozen_tail_image_link_1105_003415_1fa2. P1 tail C_frozen +3.95 [−2.46, +10.31]%p → "frozen 짝에서 tail 연결은 불확실하다 — 공통 원인 읽기를 이 표본으로 지지한다고 말할 수 없다". Same resample C_maskedkd +11.38 reproduces H-A163. Record C_maskedkd − C_frozen +7.44 [+0.28, +15.06]. frozen per-seed C all small positive (t +3.38 [+1.03, +5.73]). All three predictions correct. Reading (untested): two self-masks make masked teacher similarly wrong (tail dT +10.67 vs +9.89), but student error concentration on those images ~3x larger in online student.

##### L313-319 round 428 (00:30 UTC 11-05), GPU idle 715 min
- H-A164 (cub_lt analysis): pre-reg commit 4430b40. analysis_cub_lt_filter_tail_image_link_1105_002427_58e7. Same tail contrast for trustfilt − lateroll pair. Overlap: H-A67 run-level tail diff; H-A69·70 v0 decomposition. P1 tail C +0.04 [−5.63, +5.49]%p → "이 짝에서 tail 이미지 단위 연결은 불확실하다(H-A163의 tail 연결이 다른 짝으로 옮겨진다고 말할 수 없다)". per-seed C +1.76, +0.97, −6.94. P1 (lower>0) wrong; tail dT>0 (+14.33), dS>0 (+2.44), head CI ∋ 0 correct. Filter makes masked teacher wrong more on tail than maskedkd pair but trustfilt student tail loss not concentrated there → H-A163 tail link maskedkd-pair specific. Untested reading: maskedkd mask = student self-attention, common cause with student state. Next candidate: frozen rule (H-A66 cub_lt frozen run).

##### L321-327 round 427 (00:20 UTC 11-05), GPU idle 702 min
- 11-05 Codex ideas (two) are new selectors → banned (QUEUE 01:40). IDEA 1 (concept coverage) already closed in H-C20·W23.
- H-A163 (cub_lt analysis): pre-reg commit 0556fa4. analysis_cub_lt_mkd_tail_image_link_1105_001406_46a5. maskedkd − lateroll image-level link on cub_lt tail. Overlap: H-A101 split by KL quantile, never by correctness diff. P1 tail C +11.38 [+5.43, +18.04]%p → "cub_lt tail에서는 MaskedKD 규칙이 가린 teacher를 틀리게 만든 이미지에서 maskedkd student도 더 틀린다(이미지 단위 연결이 tail에서는 있다)". All three seeds positive. head C +0.53 [−3.67, +4.50] uncertain (same shape as CUB·Aircraft). Predictions wrong: P1 (CI ∋ 0), Pearson <0.15 (tail +0.19); right: mean dT>0, dS>0. Interp: data-rich classes student resists masked teacher wrong signal; tail it transfers to student errors. (POSITIVE: image-level link exists on tail)

##### L329-335 round 426 (00:10 UTC 11-05), GPU idle 692 min
- H-A162 (CUB·Aircraft analysis, 2 analyses one registration): pre-reg commit aa2a8d2. analysis_cub_mkd_image_link_1105_000057_51c6, analysis_aircraft_mkd_image_link_1105_000102_96a3. maskedkd − lateroll image link. Overlap: H-A96·100 KL quantiles. P1 contrast C: CUB +1.80 [−1.03, +4.80]%p, Aircraft +1.95 [−0.96, +4.89]%p → "이 짝에서도 이미지 단위 연결은 불확실하다". All three predictions correct. MaskedKD rule makes masked teacher wrong 14.1·12.8%p more, student error rate diff only 1.2·1.0%p. Extra errors concentrated on easy images full teacher gets right (same shape as H-A161). Image link stem (H-A161·162) CLOSED.

##### L337-343 round 425 (00:00 UTC [11-05]), GPU idle 680 min
- H-A161 (CUB·Aircraft analysis): pre-reg commit f36e006. analysis_cub_filter_image_link_1104_235031_948b, analysis_aircraft_filter_image_link_1104_235036_2084. Image-level link masked-teacher correctness vs student correctness, trustfilt − lateroll. Overlap: H-A97~100·109 KL quantiles. P1 contrast C: CUB +1.44 [−2.04, +5.10]%p, Aircraft +3.18 [−0.40, +6.84]%p → "이미지 단위 연결은 불확실하다". Predictions (both CI ∋ 0, Pearson positive <0.15) correct. Record: P(student wrong | masked teacher wrong) lower for trustfilt (CUB 0.40 vs 0.50). Filter's extra errors on easy images full teacher gets right. trustfilt fidelity stem (H-A158~161) CLOSED: at run and image levels, masked-teacher error increase hardly transfers to student errors.

##### L345-351 round 424 (23:50 UTC [11-04]), GPU idle 669 min, boot STOPPED (00:08 "celeba data preparation failed")
- H-A160 (CUB·Aircraft analysis): pre-reg commit 35c67fc. analysis_cub_filter_dkd_1104_233853_052e, analysis_aircraft_filter_dkd_1104_233857_ee17. Exact TCKD/NCKD decomposition of where filter-removed mass goes. Overlap: H-C1a·C2a~c used seed-1 student & other scores; never trustfilt and final K=29 self student. P1 trustfilt − lateroll TCKD CUB +0.411 [+0.353, +0.470], Aircraft +0.176 [+0.161, +0.191]. P2 wNCKD +0.115 [+0.082, +0.148], +0.073 [+0.048, +0.098]. TCKD share 0.78·0.71. → "필터가 정답 확률을 잃게 하고 비정답 모양도 잃게 한다. 추가 손실의 절반 이상은 정답 확률이다". All four predictions correct. CUB filter masked teacher 11.7%p more wrong (p_true 0.53 vs 0.64). TCKD closer to maskedkd (0.86). Yet run acc higher than rollout → in this range true-class-prob diff doesn't strongly determine student acc (arm diff at seed-noise level).

##### L353-359 round 423 (23:35 UTC [11-04]), GPU idle 657 min
- H-A159 (CUB·Aircraft analysis): pre-reg commit "이번 라운드 앞쪽" (no hash given). analysis_cub_filter_temp_1104_232744_95d3, analysis_aircraft_filter_temp_1104_232748_7aff. Why trustfilt violates KL order; temperature-calibrate masked teacher. Overlap: H-A127·128 student output non-target shape. P1 trustfilt − lateroll calibrated KL CUB +0.519 [+0.440, +0.598], Aircraft +0.237 [+0.198, +0.275]; 99%·95% of raw KL diff remains → "teacher 영역 필터가 더하는 KL은 온도 하나로 설명되지 않는다(모양 손실이 남는다)". After calibration trustfilt still less faithful than rollout (+0.404·+0.043) → H-A158 CUB order violation not due to temperature. Arm acc diff within 1.2%p (seed noise). τ* 1.0–1.2 (prediction τ*<1 wrong). Filter removes 38%·23% of lateroll top-29.

##### L361-367 round 422 (23:20 UTC [11-04]), GPU idle 647 min
- H-A158 (CUB analysis): pre-reg commit 17f95da. analysis_cub_runlevel_fidelity_1104_231615_11b3 (18 runs, dataset cub; 6 arm × 3 seed; teacher_topk final not on CUB). P1 run-level Spearman(KL, acc) −0.734 (p_lower 0.0006). P2 arm mean −0.886 (p 0.019). Without random −0.539 (p 0.022). → "CUB K=29에서 가린 teacher 충실도가 run(arm) 정확도 순위를 따른다(분석, 인과 아님)". Same direction as Aircraft H-A157. Predictions P1·P2 correct; without-random wrong (negative not uncertain). Exception: trustfilt KL 1.15 (near maskedkd 1.22) but acc 80.89 > rollout (0.74 / 80.44). Non-random acc diffs within 1.2%p.

##### L369-375 round 421 (23:10 UTC [11-04]), GPU idle 636 min; AUDIT.md unchanged (00:18); QUEUE training lists (Waterbirds confirm bundle, lateroll, tome s2·s3) all have runs.
- H-A157 (Aircraft analysis): pre-reg commit f689c6e. analysis_aircraft_runlevel_fidelity_1104_230650_162b (21 runs, dataset aircraft). Round 420 proposed stopping T29/R29 stem. Overlap: cub_lt already H-A62·H-A71 run-level (not resubmitted); Aircraft only H-A2 (seed 1); H-A124·126·128 student side. P1 run-level Spearman(KL, acc) −0.739 (p_lower 0.0001). P2 arm mean −0.893 (p 0.0066). Without random −0.624 (p 0.003). → "Aircraft K=29에서 가린 teacher 충실도가 run(arm) 정확도 순위를 따른다(분석, 인과 아님)". Predictions: P1 wrong (it was clear), P2 correct, random prediction wrong. Top-4 by KL (lateroll·v1·rollout·trustfilt) acc within 1.5%p → no evidence on order among top. H-C4 only screen seed 0.

##### L377-384 round 420 (23:00 UTC [11-04]), GPU idle 625 min
- H-A155 (cub_lt) & H-A156 (Aircraft) analyses, one registration (pre-reg "라운드 420 첫 커밋", no hash). Image-level properties: teacher confidence conf_T, teacher map flatness mass_T vs dG. Overlap: H-A147 mass mean only; H-A98·99 confidence for acc loss. Runs same as H-A147~154.
  - H-A155 analysis_cub_lt_ttopk_image_why_1104_225439_be14: P1 CI ∋ 0, Spearman(conf_T, dG) −0.016 [−0.100, +0.062]. P2 upper<0, Spearman(mass_T, dG) −0.175 [−0.257, −0.100].
  - H-A156 analysis_aircraft_ttopk_image_why_1104_225443_04dc: P1 CI ∋ 0, −0.043 [−0.116, +0.031]. P2 upper<0, −0.083 [−0.160, −0.012].
  - P1 both "teacher 확신과 dG의 연결은 불확실하다"; P2 "두 데이터에서 같은 방향": flat teacher map images → teacher's own top-29 loses more. Controlled for confidence nearly same (−0.178·−0.081). Small (|ρ| ≤ 0.18). P1 prediction wrong, P2 right. Mean dG reproduces H-A147·148.
  - T29/R29 stem: only weak correlations at patch & image level (|ρ| ≤ 0.18 except Spearman(dM, dG)) → stop here. Next candidate: run-level G vs student acc (→ H-A157).

##### L386-393 round 419 (22:50 UTC [11-04]), GPU idle 613 min
- H-A153 (cub_lt) & H-A154 (Aircraft): pre-reg commit c54ee34. Explain diff-patch value by teacher feature novelty (nov_T) and 4-adjacency to intersection (adj). Overlap: H-C6 student feature novelty on CUB random·lateroll baseline; H-C15 set components. Runs as H-A147~152.
  - H-A153 analysis_cub_lt_ttopk_addone_why_1104_224331_4fdc: P1 upper<0, within-image Spearman(nov_T, G) −0.029 [−0.051, −0.008]. P2 upper<0, Spearman(adj, G) −0.032 [−0.052, −0.012].
  - H-A154 analysis_aircraft_ttopk_addone_why_1104_224335_8339: P1 CI ∋ 0, −0.021 [−0.043, +0.001]. P2 upper<0, −0.045 [−0.065, −0.025].
  - P1 datasets diverge; P2 "두 데이터에서 같은 방향" (patches adjacent to intersection restore signal slightly more). P1 half right, P2 wrong. |ρ| < 0.06 tiny. Patch-level properties barely explain add-one value (same as H-C5·C6). Record: D_T patches less adjacent to intersection than D_R (adj 0.34 vs 0.95, 0.59 vs 1.17).

##### L395-400 round 418 (22:35 UTC [11-04]), GPU idle 602 min; AUDIT.md (00:18)
- H-A151 (cub_lt) & H-A152 (Aircraft): pre-reg commit 6e61024. Contribution of each diff patch one at a time. Overlap: H-A85 added whole diff set for Waterbirds online/frozen; H-C5 single-token value per student score. Runs as H-A147~150.
  - H-A151 analysis_cub_lt_ttopk_addone_1104_223206_71fc: P1 lower>0, dM (one D_T patch − one D_R patch added to intersection, G) +0.048 [+0.028, +0.069]. P2 lower>0 Spearman(dM, dG) +0.55 [+0.48, +0.62].
  - H-A152 analysis_aircraft_ttopk_addone_1104_223210_648f: P1 +0.042 [+0.023, +0.060], P2 +0.65 [+0.59, +0.70].
  - (L401) H-A151·152 verdict: "두 데이터에서 같은 방향". Both predictions correct. Teacher-set loss lives at patch level, ~sum of patch shares (|D| × dM 0.58·0.37 vs dG 0.62·0.28, not a verdict). Rollout score within diff set doesn't predict patch value (ρ ≈ 0). Closed.

##### L404-411 round 417 (22:30 UTC [11-04]), GPU idle 592 min
- H-A149 (cub_lt) & H-A150 (Aircraft): pre-reg commit 034abdd. Overlap: H-C10·11 student sink only; H-A53 Waterbirds online/frozen sets. Runs as H-A147·148.
  - H-A149 analysis_cub_lt_ttopk_sink_diff_1104_222123_3ad5: P1 CI ∋ 0: teacher sink ratio diff (teacher-only patches − student-only patches) −0.015 [−0.032, +0.003]. P2 lower>0: partial Spearman(1 − J, dG | dSpread) +0.28 [+0.20, +0.35].
  - H-A150 analysis_aircraft_ttopk_sink_diff_1104_222128_cdca: P1 upper<0 −0.040 [−0.055, −0.024]. P2 lower>0 +0.11 [+0.03, +0.18].
  - P1 not same direction (uncertain/negative) → sink mechanism unsupported on either dataset. P2 "두 데이터에서 같은 방향": set difference ↔ signal loss persists controlling spread (+0.31 → +0.28, +0.14 → +0.11). ~half teacher last-block CLS attention goes to sink but both rollout sets similar sink ratio. P1 wrong, P2 right.

##### L413-420 round 416 (22:20 UTC [11-04]), GPU idle 581 min
- H-A147 (cub_lt) & H-A148 (Aircraft): pre-reg commit 8f1dac5. Why teacher's own rollout top-29 has low fidelity. Overlap: H-C14·15 student-set spread only; H-A137·138 maskedkd attention concentration. Runs: H-A145·146 rollout@29 seed 1·2·3.
  - H-A147 analysis_cub_lt_ttopk_set_shape_1104_221107_7f75: P1 upper<0 dSpread(student − teacher) −1.70 [−1.79, −1.61]. P2 upper<0 Spearman(dSpread, dG) −0.14 [−0.22, −0.06].
  - H-A148 analysis_aircraft_ttopk_set_shape_1104_221111_a111: P1 −0.81 [−0.88, −0.76], P2 −0.09 [−0.17, −0.02].
  - "두 데이터에서 같은 방향" but opposite of predicted clumping: teacher top-29 more scattered (components 8.5 vs 4.5, 5.5 vs 2.9) because teacher map flatter (top-29 mass 0.23 vs 0.27, 0.25 vs 0.35). More scattered → more signal lost (within-teacher ρ +0.29·+0.20). Both predictions wrong.

##### L422-429 round 415 (22:10 UTC [11-04]), GPU idle 569 min
- H-A145 (cub_lt) & H-A146 (Aircraft): pre-reg commit 754982b. teacher_topk comparison. CUB has no teacher_topk final run → cub_lt runs (same CUB val·teacher). Overlap: H-A131~136 only maskedkd − rollout pair.
  - H-A145 analysis_cub_lt_signal_student_nt_link_ttopk_1104_215908_9f20: P1 true Spearman(dS, dG) (maskedkd − teacher_topk) +0.14 [+0.06, +0.22]. P2 upper<0: dG −0.195 [−0.316, −0.078] → on cub_lt teacher_topk masked teacher loses more non-target shape than maskedkd.
  - H-A146 analysis_aircraft_signal_student_nt_link_ttopk_1104_215913_f206: P1 true +0.20 [+0.13, +0.27]. P2 true +0.196 [+0.089, +0.307].
  - P1 "두 데이터에서 같은 방향"; P2 diverges. Record: both datasets student rollout set preserves masked-teacher signal better than teacher's own rollout top-29 (dG −0.62·−0.28, upper<0) but student-side diff (dS) small (−0.043·−0.010). P1 right, P2 half, rollout − teacher_topk prediction wrong.

##### L431-438 round 414 (21:55 UTC [11-04]), GPU idle 557 min
- H-A143 (CUB) & H-A144 (Aircraft): pre-reg commit dc0d8f9. Training view. Overlap: H-A133·134 training view student non-target only, not teacher map rank. Runs = H-A141·142 (snapshots e25·final only).
  - H-A143 analysis_cub_mask_churn_teacher_rank_aug_1104_214633_4c99: P1 true d +0.011 [+0.001, +0.022] (smaller than clean +0.040). P2 true Spearman(d, dG) +0.30 [+0.22, +0.37].
  - H-A144 analysis_aircraft_mask_churn_teacher_rank_aug_1104_214637_ac22: P1 true +0.086 [+0.074, +0.098]. P2 true +0.30 [+0.23, +0.36].
  - "두 데이터에서 같은 방향". Image-level link (ρ ≈ 0.30) holds on training input. CUB mean shift weak. On training view maskedkd masked-teacher acc e25 → final drops (CUB 50.7 → 48.6, Aircraft 39.0 → 36.0); rollout rises slightly. Aircraft seed 3 opposite again. Both predictions correct.

##### L440-447 round 413 (21:45 UTC [11-04]), GPU idle 545 min
- H-A141 (CUB) & H-A142 (Aircraft): pre-reg commit 3713448. Training-time set change viewed via teacher map (first). Overlap: H-A51·52 Waterbirds online − frozen set diff; coverage family were selectors. Runs = H-A139·140.
  - H-A141 analysis_cub_mask_churn_teacher_rank_snap_1104_213521_fe7b: P1 true: teacher rollout rank diff (dropped − added patches) d +0.040 [+0.027, +0.052]. P2 true Spearman(d, dG) +0.28 [+0.20, +0.35].
  - H-A142 analysis_aircraft_mask_churn_teacher_rank_snap_1104_213525_29b4: P1 true +0.099 [+0.084, +0.113]. P2 true +0.26 [+0.19, +0.32].
  - "두 데이터에서 같은 방향". maskedkd drops teacher-valued patches late in training; images drifting from teacher map have worse signal. ρ ≈ 0.27 > churn link (≈ 0.1). rollout d ≤ 0, ρ uncertain. Aircraft seed 3 per-seed d −0.06 → not confirmed at seed level. Both predictions correct.

##### L449-456 round 412 (21:35 UTC [11-04]), GPU idle 535 min
- H-A139 (CUB) & H-A140 (Aircraft): pre-reg commit 3a164e7. Overlap: H-A137·138 stored Jaccard only as run mean. Runs = H-A137·138.
  - H-A139 analysis_cub_mask_keep_churn_snap_1104_212422_cdaf: P1 true Spearman(churn, dG) +0.12 [+0.04, +0.20]. P2 true partial Spearman (control G_e25·dconc) +0.11 [+0.03, +0.19].
  - H-A140 analysis_aircraft_mask_keep_churn_snap_1104_212427_8640: P1 true +0.10 [+0.02, +0.17]. P2 true +0.13 [+0.05, +0.20].
  - "두 데이터에서 같은 방향". Weak (ρ ≈ 0.1). Uncertain for rollout. Top churn tercile dG 0.26·0.31, bottom 0.02·0.08. Set change larger at e25 → e50 so timing not fully matched. Both predictions correct.

##### L458-465 round 411 (21:20 UTC [11-04]), GPU idle 524 min
- Read round-410 candidate without job: Aircraft maskedkd masked-teacher acc seed mean 52.0 → 51.1 → 50.0; per-seed e25 → final −3.9·−5.4·+3.3 uncertain; smaller than CUB 62.4 → 57.3.
- H-A137 (CUB) & H-A138 (Aircraft): pre-reg commit bc497bd. Mechanism "attention concentrates on few patches". Overlap: H-A27 ent = output entropy; H-C11 training selector. Runs = H-A135·136.
  - H-A137 analysis_cub_mask_attn_concentration_snap_1104_211320_77d5: P2 true concentration +0.008 [+0.006, +0.010]. P1 true ρ +0.12 [+0.04, +0.20]. But concentration peaks at e50; during e50 → final (signal worsening) concentration slightly drops.
  - H-A138 analysis_aircraft_mask_attn_concentration_snap_1104_211324_aabb: P2 opposite: concentration −0.0095 [−0.011, −0.008] (seed t ∋ 0). P1 −0.05 [−0.13, +0.02] uncertain.
  - NOT "두 데이터에서 같은 방향" → concentration mechanism unsupported (CUB weak only, timing off). Common to both: maskedkd masked-teacher KL rises e25 → final (+0.13·+0.17, lower>0); rollout uncertain. maskedkd selection set Jaccard(e25, final) 0.52~0.59, rollout 0.78~0.80. Predictions right on CUB, wrong on Aircraft.

##### L467-474 round 410 (21:05 UTC [11-04]), GPU idle 513 min
- H-A135 (CUB) & H-A136 (Aircraft): pre-reg commit 17ef32c. Overlap: prior snapshot analyses were Waterbirds group acc or raw KL. Runs = H-A131·132.
  - H-A135 analysis_cub_signal_student_nt_link_snap_1104_210244_7fef: P1 true ρ (e25·e50 student-chosen signal vs final student loss) +0.22 [+0.14, +0.31]. P2 true dG_25 +0.41, dG_50 +0.33 (both lower>0). ρ_mid − ρ_final +0.01 [−0.03, +0.06] uncertain.
  - H-A136 analysis_aircraft_signal_student_nt_link_snap_1104_210249_790b: P1 true +0.25 [+0.17, +0.32]. P2 true +0.38·+0.38. ρ diff +0.01 [−0.04, +0.05] uncertain.
  - "두 데이터에서 같은 방향". Link not just final selection; signal diff mostly already at e25. Record: CUB maskedkd masked-teacher acc 62.4 → 57.3; rollout ~70. final = H-A131·132. All three predictions correct. Non-target-shape link stem (H-A127~136) CLOSED (view and timing limitations both checked).

##### L476-483 round 409 (21:00 UTC [11-04]), GPU idle 502 min
- H-A133 (CUB) & H-A134 (Aircraft): pre-reg commit 95106a3. Image-level link on augmented (training) view (first). Overlap: H-A77·79 between-run rank only. Runs = H-A131·132.
  - H-A133 analysis_cub_signal_student_nt_link_aug_1104_205213_9fce: P1 true training-view ρ +0.17 [+0.09, +0.25]. P2 true dG_aug +0.283 [+0.205, +0.363]. ρ_aug − ρ_clean −0.04 [−0.14, +0.06] uncertain.
  - H-A134 analysis_aircraft_signal_student_nt_link_aug_1104_205219_2cf0: P1 true +0.26 [+0.18, +0.33]. P2 true +0.427 [+0.339, +0.519]. ρ diff +0.02 [−0.08, +0.11] uncertain.
  - "두 데이터에서 같은 방향". View difference not the cause of weak ρ. Clean re-measure = H-A131·132. All three predictions correct.

##### L485-492 round 408 (20:50 UTC [11-04]), GPU idle 489 min
- H-A131 (CUB) & H-A132 (Aircraft): pre-reg commit 8ab13d8. Image-level link of selector run pairs (first). Overlap: H-C4·H-C8 correlation across 21 runs; suff_teacher_align = one common student originals. Runs: H-A129·130's maskedkd@29·rollout@29 seed 1·2·3.
  - H-A131 analysis_cub_signal_student_nt_link_1104_204037_8967 (CUB val 600): P1 true per-image Spearman(student diff, signal diff) +0.21 [+0.13, +0.29]. P2 true masked teacher non-target KL diff maskedkd − rollout +0.496 [+0.408, +0.591].
  - H-A132 analysis_aircraft_signal_student_nt_link_1104_204042_2c89 (Aircraft val 700): P1 true +0.24 [+0.16, +0.31]. P2 true +0.479 [+0.376, +0.580].
  - "두 데이터에서 같은 방향". Weak (ρ ≈ 0.2). Signal diff ~4x student diff. Mean dS = H-A127·128. INFRA caveat: three rollout runs re-run with explicit softmax path on all 12 blocks: re-measured acc differs from metrics by ~one image (likely bf16 path difference). Both predictions correct.

##### L494-501 round 407 (20:35 UTC [11-04]), GPU idle 478 min
- H-A129 (CUB) & H-A130 (Aircraft): pre-reg commit 7f65938. Chain-rule decomposition of non-target KL (first). Overlap: H-A113~116 binary top-1-excluding-true agreement; H-A127·128 overall non-target KL & top-5 overlap. Runs & temperature method = H-A127·128 (21 each).
  - H-A129 analysis_cub_selector_nontarget_split_1104_202759_5a49 (CUB val 600): P1 true maskedkd − rollout top-5 part (mass + inner shape) +0.076 [+0.051, +0.102]. P2 true rest +0.044 [+0.037, +0.051]. Front share 0.64 [0.55, 0.70].
  - H-A130 analysis_aircraft_selector_nontarget_split_1104_202803_57bc (Aircraft val 700): P1 true +0.120 [+0.094, +0.147]. P2 true +0.011 [+0.009, +0.014]. Share 0.91 [0.89, 0.93].
  - "두 데이터에서 같은 방향: 주로 혼동 상위 클래스". Decomposition sum = H-A127·128 (residual 0). Caveat: teacher top-5 non-target mass already large (p(H) 0.81·0.91) so share reflects teacher concentration. On CUB per-mass tail loss not small. All three predictions correct.

##### L503-510 round 406 (20:25 UTC [11-04]), GPU idle 467 min
- H-A127 (CUB) & H-A128 (Aircraft): pre-reg commit 0806796. Student non-target distribution after temperature calibration on K=29 selector axis. Overlap: H-A14 T=1 CUB lateroll NCKD; H-C1a·H-C8 masked teacher NCKD. Runs = H-A125·126 (21 each).
  - H-A127 analysis_cub_selector_nontarget_shape_1104_201641_fa41 (CUB val 600): P1 true calibrated maskedkd − rollout non-target KL +0.120 [+0.093, +0.149]. P2 true maskedkd − v1 +0.152 [+0.124, +0.181].
  - H-A128 analysis_aircraft_selector_nontarget_shape_1104_201645_aeb1 (Aircraft val 700): P1 true +0.132 [+0.106, +0.161]. P2 true +0.127 [+0.102, +0.152].
  - "두 데이터에서 같은 방향". Record: after calibration, K=29 selectors worse than Full on non-target KL: only maskedkd·tome·random. rollout·v1·trustfilt vs Full uncertain (CUB v1 closer to teacher than Full). tome NLL loss mostly temperature, but non-target shape loss largest (+0.49). All three correct.

##### L512-519 round 405 (20:10 UTC [11-04]), GPU idle 457 min
- H-A125 (CUB) & H-A126 (Aircraft): pre-reg commit 10b0384. Does NLL diff among K=29 selectors (H-A123·124) vanish with one global temperature. Method = H-A119·120; runs = H-A123·124 (21 each).
  - H-A125 analysis_cub_selector_tempscale_1104_200538_5777 (CUB val 600): P1 true calibrated maskedkd − rollout NLL +0.053 [+0.021, +0.083] (0.43 of T=1 diff remains). P2 true maskedkd − v1 +0.068 [+0.044, +0.095].
  - H-A126 analysis_aircraft_selector_tempscale_1104_200542_1624 (Aircraft val 700): P1 true +0.056 [+0.026, +0.086] (0.46 remains). P2 true +0.096 [+0.067, +0.126].
  - "두 데이터에서 같은 방향". tome's big loss nearly all global temperature (calibrated maskedkd − tome uncertain both). CUB calibrated rollout·v1 − Full uncertain. Calibrated ECE diffs all uncertain. All three correct.

##### L521-528 round 404 (20:00 UTC [11-04]), GPU idle 445 min
- Round 403 candidate lateroll@49·@98 dropped (runs don't exist on CUB·Aircraft); widened calibration to selector axis.
- H-A123 (CUB) & H-A124 (Aircraft): pre-reg commit 070e387. 21 final runs each.
  - H-A123 analysis_cub_selector_calibration_1104_195453_bfaa (CUB val 600): P1 true maskedkd − rollout NLL +0.123 [+0.105, +0.143]; acc diff −0.22%p uncertain. P2 true maskedkd − v1 +0.167 [+0.149, +0.186].
  - H-A124 analysis_aircraft_selector_calibration_1104_195457_64c2 (Aircraft val 700): P1 true +0.122 [+0.100, +0.144]. P2 true +0.185 [+0.164, +0.206].
  - "두 데이터에서 같은 방향". All K=29 selectors higher NLL than Full (lower>0). Order v1 < rollout·trustfilt < maskedkd < random < tome. tome acc similar to maskedkd but most underconfident. Both correct.

##### L530-537 round 403 (19:50 UTC [11-04]), GPU idle 434 min
- Round 402 candidate (stratify by teacher confidence) dropped: overlaps H-A93·98·99. Widened calibration on cost (K) axis.
- H-A121 (CUB) & H-A122 (Aircraft): pre-reg commit a67e256.
  - H-A121 analysis_cub_mask_k_calibration_1104_194351_020e (CUB val 600): P1 true maskedkd@49 − Full NLL +0.039 [+0.020, +0.058]; acc diff −0.06%p uncertain. P2 true @12 − @49 +0.633 [+0.606, +0.661].
  - H-A122 analysis_aircraft_mask_k_calibration_1104_194355_c417 (Aircraft val 700): P1 uncertain maskedkd@98 − Full +0.004 [−0.011, +0.021]. P2 true +0.580 [+0.548, +0.611].
  - P2 "두 데이터에서 같은 방향(용량-반응)". P1 K differs per dataset → not called same direction. Record: both K=49 loss lower>0; K=98 uncertain. CUB @98 seed 1 only. Loss boundary between K 49 and 98.

##### L539-546 round 402 (19:40 UTC [11-04]), GPU idle 424 min
- H-A119 (CUB) & H-A120 (Aircraft): pre-reg commit 8603926. Does calibration loss vanish with held-out 2-fold single temperature.
  - H-A119 analysis_cub_mask_tempscale_1104_193308_c994 (CUB val 600): P1 true calibrated maskedkd − Full NLL +0.075 [+0.037, +0.115]; 31% of T=1 diff remains. P2 uncertain temp ECE ×100 −0.82 [−1.86, +1.29].
  - H-A120 analysis_aircraft_mask_tempscale_1104_193313_0d08 (Aircraft val 700): P1 true +0.142 [+0.106, +0.177] (51% remains). P2 uncertain −0.78 [−2.09, +1.28].
  - P1 "두 데이터에서 같은 방향"; P2 ∋ 0 → not called "모양 손실". Record: all 24 runs T < 1, maskedkd T smallest. Remaining NLL diff includes acc diff. All three predictions correct. Calibration stem H-A117~120 CLOSED.

##### L548-555 round 401 (19:30 UTC [11-04]), GPU idle 413 min
- H-A117 (CUB) & H-A118 (Aircraft): pre-reg commit 925c9e8. New question after confusion-structure stem (H-A113~116) closed: does masking lose output calibration (NLL·ECE) beyond top-1. No prior calibration analysis.
  - H-A117 analysis_cub_mask_calibration_1104_192252_d0b4 (CUB val 600): P1 true maskedkd − Full NLL +0.240 [+0.214, +0.267]. P2 true ECE ×100 +12.43 [+10.15, +13.72].
  - H-A118 analysis_aircraft_mask_calibration_1104_192256_9dbb (Aircraft val 700): P1 true +0.280 [+0.251, +0.310]. P2 true +10.16 [+7.20, +11.33].
  - "두 데이터에서 같은 방향"; seed t CI also excludes 0. Record: masked student worse NLL·ECE than even CE. Same-cost lateroll@29 recovers ~2/3 of NLL loss (maskedkd − lateroll +0.167 both datasets, lower>0). All students underconfident (conf < acc), maskedkd worst. (POSITIVE for lateroll)

##### L557-564 round 400 (19:20 UTC [11-04]), GPU idle 403 min
- H-A115 (CUB) & H-A116 (Aircraft): pre-reg commit eb047c8. Does same-cost lateroll@29 keep teacher confusion-structure overlap (H-A107·108 lateroll runs).
  - H-A115 analysis_cub_lateroll_confuser_teacher_1104_191217_b588 (CUB val 600): P1 uncertain Full − lateroll overlap (×100) +1.61 [−0.17, +3.50]. P2 uncertain lateroll − maskedkd +1.06 [−0.67, +2.83].
  - H-A116 analysis_aircraft_lateroll_confuser_teacher_1104_191222_cc64 (Aircraft val 700): P1 true +2.19 [+0.48, +3.91] (lateroll also loses part of transfer). P2 uncertain (+1.29 [−0.43, +2.91]).
  - Not writing "lateroll은 전달을 지킨다" per registration. Record: logit overlap lateroll − maskedkd +4.2·+4.1 both, lower>0. Feature overlap between maskedkd and Full. Stem H-A113~116 CLOSED. No next candidate.

##### L566-573 round 399 (19:10 UTC [11-04]), GPU idle 393 min
- H-A113 (CUB) & H-A114 (Aircraft): pre-reg commit ba6e92f. Does student feature nearest other class overlap teacher's 2nd class.
  - H-A113 analysis_cub_feature_confuser_teacher_1104_190158_17f1 (CUB val 600): P1 true Full − maskedkd overlap (×100) +2.67 [+0.61, +4.67]. P2 uncertain Full − CE +1.06 [−0.50, +2.61].
  - H-A114 analysis_aircraft_feature_confuser_teacher_1104_190202_3ec8 (Aircraft val 700): P1 true +3.52 [+1.67, +5.38]. P2 true +2.38 [+0.86, +3.95].
  - P1 "두 데이터에서 같은 방향": masking reduces teacher confusion structure transferred to features. Record: masked teacher's 2nd class matches full teacher only ~30%; maskedkd student features don't follow masked teacher 2nd, stay at CE level. CE overlap 40–50%; KD share 1~2%p small.

##### L575-582 round 398 (18:55 UTC [11-04]), GPU idle 382 min, boot STOPPED since 00:08 UTC
- H-A111 (CUB) & H-A112 (Aircraft): pre-reg commit 5eaf6b1. Flat feature loss from global geometry? Per-image continuous class margin (main), NC1 ratio (record).
  - H-A111 analysis_cub_feature_class_margin_1104_185131_3307 (CUB val 600): P1 true Full − maskedkd margin (×100) +2.93 [+2.36, +3.49]. P2 true maskedkd − CE −1.45 [−2.00, −0.88]. seed t CIs exclude 0. NC1: maskedkd lower than CE, vs Full uncertain.
  - H-A112 analysis_aircraft_feature_class_margin_1104_185136_2f8a (Aircraft val 700): P1 true +3.94 [+3.36, +4.47]. P2 true −3.02 [−3.56, −2.49]. NC1: maskedkd largest (most spread).
  - "두 데이터에서 같은 방향": masked KD@29 reduces student feature class margin below CE. Analysis, not method claim.

##### L584-592 round 397 (18:45 UTC [11-04]), GPU idle 370 min
- H-A109 (CUB) & H-A110 (Aircraft): pre-reg commit 04640da. Where feature gain lost; stratified by masked-teacher KL quantile (as H-A97·95).
  - H-A109 analysis_cub_mask_loss_ncm_fidelity_1104_183949_19d2 (CUB val 600): P1 false NCM loss (Full − maskedkd@29) Q5 − Q1 +1.39 [−4.00, +7.25] uncertain. Same-run logit Q5 − Q1 +5.83 [+0.44, +11.57] reproduces H-A97.
  - H-A110 analysis_aircraft_mask_loss_ncm_fidelity_1104_183953_bf51 (Aircraft val 700): P1 false NCM Q5 − Q1 −0.24 [−5.67, +4.95] uncertain. logit +6.19 [+1.46, +10.96] reproduces H-A95.
  - Reading (estimate): feature NCM loss flat +2~5%p across KL quantiles; only logit loss concentrates on images where masked teacher wrong. H-A105~110 stem CLOSED.
  - BUG note: summary verdict logit label string wrongly has NCM name; meaning in PROPOSALS; not affecting verdict.

##### L594-600 round 396 (18:35 UTC [11-04]), GPU idle 359 min
- H-A107 (CUB) & H-A108 (Aircraft): pre-reg commit 1d5d4ba. Same probe lateroll@29 vs CE. Registration notes seed-mean NCM already known (same run); new = image-pair CI.
  - H-A107 analysis_cub_lateroll_ce_feature_ncm_1104_182901_6742 (CUB val 600): P1 false: lateroll − CE NCM +1.56 [−0.06, +3.28] (uncertain; seed t [+0.22, +2.89] excludes 0, record only). P2 false: Full − lateroll NCM +0.22 [−1.39, +1.84] (uncertain).
  - H-A108 analysis_aircraft_lateroll_ce_feature_ncm_1104_182905_5b28 (Aircraft val 700): P1 false lateroll − CE NCM +0.90 [−0.76, +2.62]. P2 false Full − lateroll +1.14 [−0.38, +2.71]. logit Full − lateroll +1.76 [+0.24, +3.33] (record).
  - Not writing "두 데이터에서 lateroll은 특징 이득을 지킨다". Reading: lateroll@29 feature NCM between CE and Full, both diffs uncertain; unlike MaskedKD@29 (below CE) doesn't drop below CE. H-A105~108 closed.

##### L601 (round 396 next): lateroll − maskedkd NCM already +2.6·+2.5 (lower>0) in H-A103·104; next Q "어떤 이미지에서" feature gain lost.

##### L603-611 round 395 (18:25 UTC [11-04]), GPU idle 350 min
- H-A106 (Aircraft): pre-reg commit 8e3e085. analysis_aircraft_kd_gain_feature_ncm_1104_181920_0135. Aircraft maskedkd@29·Full@196·CE final seed 1·2·3 (9 runs; CE·Full 6 dataset=aircraft, done confirmed), val 700. Final has seeds 1~3 only → replicate across data not seed. P1 true KD gain (Full − CE) feature NCM diff +2.05 [+0.62, +3.52]%p (image bootstrap); seed t includes 0 (seed 3 +0.57). P2 true masking loss (Full − maskedkd@29) NCM +3.67 [+1.95, +5.53]%p, seed t [+1.92, +5.42] excludes 0 (all seeds ≥ +2.9). With CUB H-A105 both lower>0 → "두 데이터에서 같은 방향". Analysis not method claim. Reading: NCM maskedkd@29 < CE < Full on both datasets; 29-token masking loses what Full KD gives features (maskedkd − CE CI not measured).

##### L613-621 round 394 (18:15 UTC [11-04]), GPU idle 341 min
- Round 393 closed lateroll stem → new Q: does Full teacher give something to features that masking loses (multi-view hypothesis).
- H-A105 (CUB): pre-reg commit 474b509. analysis_cub_kd_gain_feature_ncm_1104_181011_af48. Same CUB maskedkd@29·Full@196·CE final seed 1·2·3 runs as H-A97 (9 runs), val 600. P1 true KD gain (Full − CE) feature NCM +1.78 [+0.39, +3.22]%p. P2 true masking loss (Full − maskedkd@29) NCM +2.83 [+1.17, +4.56]%p. Caveat: seed t CIs both include 0 (seed 3: −0.17, 0.00). logit diffs +0.50, +1.50 (both CI ∋ 0). Reading: MaskedKD@29 loses what Full KD transfers to features (NCM maskedkd 66.95 < CE 68.00 < Full 69.78). Not a claim.

##### L623-630 round 393 (18:05 UTC [11-04]), GPU idle 333 min
- H-A104 (Aircraft): pre-reg commit 7c68268. analysis_aircraft_lateroll_feature_ncm_1104_180122_bdc4. Same Aircraft maskedkd@29·lateroll@29 final seed 1·2·3 as H-A96 (6 runs, dataset=aircraft), val 700. P1 false: mean logit gain − NCM gain −1.52 [−3.52, +0.38]%p (uncertain). Record (not claim): NCM gain +2.52 [+1.05, +4.10], logit gain +1.00 [−0.52, +2.43]. Direction same as balanced CUB (H-A103), opposite to cub_lt tail (H-A102). Reading: on two balanced datasets lateroll gain slightly larger on feature NCM side; main contrast uncertain all three times → no claim. Stem H-A102~104 CLOSED. No next candidate.

##### L632-640 round 392 (17:55 UTC [11-04]), GPU idle 325 min, boot STOPPED since 00:08 UTC
- H-A103 (CUB): pre-reg commit 5886e7c. analysis_cub_lateroll_feature_ncm_1104_175316_2b69. Same CUB maskedkd@29·lateroll@29 final seed 1·2·3 as H-A100 (6 runs), val 600. P1 false: mean logit gain − NCM gain −1.44 [−3.22, +0.22]%p (uncertain). Record: NCM gain +2.61 [+1.22, +4.00], logit gain +1.17 [−0.22, +2.44]. Direction opposite to cub_lt tail (H-A102). CORRECTION: registration rationale said "H-A100 logit 이득 +2.78" but +2.78 was H-A100's Q5 − Q1 seed t; same-run logit gain is +1.17; unrelated to verdict rule; noted in PROPOSALS. Reading: cub_lt tail logit-side gain fits long-tail head bias; balanced CUB lateroll features slightly better. No general claim. Feature/head stem (H-A102·103) closed. Next: Aircraft (→ H-A104).

### 부록 C-G (git log 630–1258)

#### notes_G — gitlog.txt lines 630-1258 (older half: 2026-10-29 → 2026-11-03 05:20 UTC)

Source: /private/tmp/claude-501/-Users-choejihu-R2E/ecf8bc29-2e9c-449a-9a5d-e26ab3e7db08/scratchpad/gitlog.txt lines 630-1258 (629 lines, all read).
Note: the range actually runs up to 2026-11-03 05:20 UTC (line 630 = 3de06ee4, round 243), not only to Nov 2.
All times below are as written in the log; [claude]/boot commits are +0000 (UTC); cjh commits are +0900 (KST) — UTC equivalents given where useful.
Round numbers = the "[claude] round N:" counter (agent rounds). "autosave round N" is a separate counter (see §5).
Numbers copied exactly from subjects. Waterbirds numbers are "acc/WGA" pairs (WGA = worst-group accuracy).

##### 0. Phase timeline (orientation)

| Phase | Start commit | Rounds | Hyp ids |
|---|---|---|---|
| Harness built (cjh) | 892df538 2026-10-29 16:50 +0900 "Harness and agent loop for interpretability-based MaskedKD token selection" | – | – |
| Setting A: CIFAR gate (boot) | 251bad4b 10-29 23:37 "boot: teacher, bench, epochs"; 068b3835 10-30 00:24 "boot: CIFAR gate passed, baselines queued"; 678ef8da 00:25 loop started | rounds 1-3 (10-30 00:31 → 01:46) | H1-H5 |
| Setting B: DeiT-B teacher / ImageNet-pretrained DeiT-Ti student | 2d0791d9 (cjh 10-30 11:30 +0900) + f35d497a 10-30 02:35 "reset: new setting (DeiT-B teacher, pretrained DeiT-Ti student); old results in archive/20261030_0235" | none (boot only: 367494a3 teacher/bench/epochs 03:08; 3cde5bf4 boot stopped 04:57; 7cc35cbe boot status 05:10; 6a2727b8 boot stopped 05:10) | – |
| Setting C: Waterbirds (search) + CUB (generalization), "aim-lab-test-5 recipe" | cad1d94d (cjh 10-30 20:56 +0900) + 606c5a72 10-30 11:57 "reset: new setting; old results in archive/20261030_1156"; 3e6f22a6 boot teacher/recipe/bench 12:37; 13bbb177 gate passed 13:59; 0671ec21 loop started 13:59 | rounds 1-67 (10-30 14:07 → 10-31 10:30) | H-W1..H-W34 |
| Replan to CUB search (human) | eb0e3ff0 (cjh 10-31 17:01 +0900) "Replan: search on CUB, decide on mean accuracy + FLOPs, CE lr sweep"; adopted by agent round 57 (3c4522f4 10-31 08:13) | rounds 57-67 do CUB analyses (H-C1..H-C2d) while harness still Waterbirds | H-C1.. |
| Setting D: CUB stage 1 | fd1f96f3 10-31 10:39 "switch: stage 1 = waterbirds"; 2263735f boot stopped 10:39; 85a0f776 10:46 "switch: stage 1 = cub"; 40acab61 11:09 "boot: student lr sweep"; 66fccbe0 13:01 gate passed; b62e1de2 13:01 loop started | rounds 68-201 (10-31 13:03 → 11-02 17:07) | H-C3..H-C33 |
| Stage 2 = FGVC-Aircraft | 8f67ca56 (cjh 11-02 12:35 +0900 = 03:35 UTC) "Stage 2 -> FGVC-Aircraft: data split + banner trim, per-dataset stage2_boot started by the loop; QUEUE: close per-image budget, lateroll + Aircraft transfer check"; ab116376 11-02 12:30 "stage2: aircraft teacher and student lr" | Aircraft gate/baselines recorded rounds 185-209; H-A ids from round 202 (11-02 17:38) to 243 (11-03 05:20) | H-A1..H-A24 |

##### 1. HYPOTHESIS RESULTS FROM COMMIT SUBJECTS

###### 1a. Setting A (CIFAR), rounds 1-3 — H1..H5
- H1-H3: 598ced12 2026-10-30 00:31 round 1 — "signal-fidelity analysis queued, proposals H1-H3". No individual verdict for H1-H3 in subjects.
- (round 2) 433a45b3 10-30 01:33 — "seed sigma 0.31 (threshold 0.62), gradattn selector drafted (trysel ok, not queued)". Method gradattn: drafted, not queued.
- H4: 9134e8d5 10-30 01:42 round 3 — "fix signal_fidelity grad bug and priority, add entropy-attribution signals (H4)".
- H5: 06f35f20 10-30 01:46 round 3 — "signal-fidelity analysis done (center >> toknorm > random > maskedkd), H5 toknorm drafted".
- Setting then reset (f35d497a 02:35) — no further results for H1-H5.

###### 1b. Setting C (Waterbirds), rounds 1-67 — H-W ids and methods (acc/WGA)
- H-W1..3: 72f98dac 10-30 14:07 round 1 — "Waterbirds group-fidelity analysis queued, hypotheses H-W1..3, lock note". No explicit H-W1/2/3 verdict in subjects; related results:
  - ca776278 10-30 15:07 round 2 — "group fidelity shows block-9 CLS attention keeps masked-teacher WGA (72 vs 47 at K=49); midattn selector, register_tokens analysis drafted".
  - f635ee4c 10-30 15:24 round 2 — "group fidelity complete (5 students); L9 > L11 everywhere, L9 masked teacher beats full teacher WGA".
- midattn (method, block-9 attention): 7a2b6ae4 10-30 15:32 round 3 "midattn@49 screen + register_tokens analysis queued; center@49 beats maskedkd WGA (60.15 vs 51.88)"; d88bae97 10-30 16:31 round 5 "midattn@49 89.91/57.89 not promoted (below rollout/center WGA)"; 48ad1c9f 10-30 17:32 round 8 "midattn closed (K=12 30.08 WGA)". → closed.
- H-W6 (register tokens): 1daea679 10-30 16:02 round 4 — "register tokens do not explain MaskedKD WGA loss (H-W6 rejected); K=29 proxy ranking matches student; shortcut_probe analysis queued". → rejected.
- H-W7: d88bae97 10-30 16:31 round 5 — "place probe supports H-W7 at teacher level; train_condition_gap analysis (H-W8) queued". → supported at teacher level.
- H-W8 (train condition): queued d88bae97 round 5; 29b043d8 10-30 17:12 round 7 — "H-W8 train-condition hypothesis rejected (cause is selector->student attention feedback; self proxy ranks K=49 correctly)". → rejected.
- H-W9 (window fidelity): c6bcafda 10-30 16:55 round 6 — "K=12 baselines in (center 88.74/56.39 > rollout 45.11 > maskedkd 23.31 WGA); window_fidelity analysis (H-W9) queued"; 29b043d8 round 7 — "H-W9 window rejected". → rejected.
- H-W10 (proxy validation): queued 29b043d8 round 7 ("proxy_validation (H-W10) + midattn@12 queued"); 48ad1c9f 10-30 17:32 round 8 — "H-W10 self worst-group KL is best proxy (|rho| 0.94)". → supported.
- H-W11 (student sufficiency disc): queued 48ad1c9f round 8 ("H-W11 student-sufficiency disc analysis + suffdisc@12 screen queued"); 3117ea62 10-30 17:44 round 9 — "H-W11 student sufficiency only weakly transfers to teacher (rho 0.25-0.30, no WGA gain); H-W12 centre-prior rollout analysis queued".
- H-W12 (centre-prior rollout = priorroll): 3117ea62 round 9 queued; c81f4dc4 10-30 17:52 round 10 — "H-W12 supported (centre-prior rollout lowers worst-group teacher KL vs center and rollout at K 12/29/49); priorroll@12,@29 screens queued"; e6ae7b72 10-30 18:28 round 11 — "priorroll (H-W12) rejected at K=29 (60.15 vs rollout 65.41) and ties center at K=12"; 55c8fda9 10-30 19:00 round 14 — "K=29 seed-1 replications confirm rollout lead (63.16 vs priorroll 60.90, center 57.89); proxy failures are real; K=12 seed-1 replications queued (center, suffdisc, priorroll)"; 9d21815d 10-30 20:00 round 18 — "priorroll closed at K=12". → analysis supported, method rejected/closed.
- H-W13: e6ae7b72 round 11 — "self-KL proxy fails out of sample (H-W13)". → fails.
- H-W14: e6ae7b72 round 11 — "cutmix/mixup fidelity does not explain it (H-W14)". → rejected.
- suffdisc (student-sufficiency discriminative selector) early: e6ae7b72 round 11 "suffdisc@12 below parent threshold"; 9d21815d 10-30 20:00 round 18 "suffdisc@12 s1 89.91/63.91 (2-seed +1.25/+7.14 over center, seed-0 parent check still UNPROVEN) ... jitdisc@12 s0/s1 random-shift replacement control queued for suffdisc".
- H-W15 (shortcut inheritance / position diversity): 640cc086 10-30 18:36 round 12 queued ("fix_fw on full-teacher-wrong images, selection entropy"); 602af697 10-30 18:43 round 13 — "H-W15 shortcut-inheritance rejected (fix_fw rho 0.64, K=29 order wrong); gradroll (Chefer gradient-weighted rollout, parent rollout) screens queued at K=29,12". → rejected.
- gradroll (Chefer gradient-weighted rollout):
  - bbb71738 10-30 19:28 round 15 — "gradroll@29 unproven vs parent rollout (63.91 vs 65.41)".
  - 4e0f0e99 10-30 19:39 round 16 — "gradroll@12 88.16/60.90 beats rollout (+15.79 WGA) and center (+4.51) at K=12; pre-promotion decomposition queued (gradroll_decomp analysis, gradrep@12 replacement control)".
  - a7d67066 10-30 19:46 round 17 — "gradroll_decomp done — gradroll@12 teacher-level gain comes from non-MaskedKD gradroll tokens (rep 51.88->25.56), not centre placement (cdist 4.68) or high-norm avoidance; final held until gradrep@12 screen finishes".
  - c8d2fc9d 10-30 20:18 round 19 — "gradrep@12 87.99/54.89 (-6.01 vs gradroll; center margin comes from gradroll-unique tokens) -> gradroll@12 final seed 1 queued with refs".
  - 16a9d659 10-30 21:00 round 21 — "gradroll@12 final s1 87.99/63.16 (vs maskedkd +42.11, rollout +11.28, tome WGA +14.29 but acc -1.67); suffdisc_decomp passes readings a/b (train/eval agree 0.34-0.43, centre_frac 0.03); seed 2 held until center final s1".
  - 69b749ec 10-30 21:22 round 22 — "center final s1 88.32/54.89 -> gradroll@12 final s1 beats center by +8.27 WGA (acc -0.33, in threshold), grid +27.82; gradroll final seed 2 submitted with refs; tome acc caveat remains".
  - fc9b8500 10-30 21:28 round 23 — "random final s1 84.57/37.59 -> gradroll@12 s1 beats all 5 matched refs (+25.57 WGA vs random); seed 3 held (pending cap); report regen blocked by approval".
  - b25175d8 10-30 21:44 round 24 — "full@196 final s1 91.33/66.92 -> gradroll@12 s1 is -3.34/-3.76 vs Full (outside tolerance; claim limited to same-K WGA wins); seed 3 held (pending 4)".
  - d4437ec9 10-30 21:55 round 25 — "maskedkd@12 final s2 84.24/23.31 (2-seed 84.20/22.18, stable); gradroll seed-3 condition corrected to pending=0 (refs add 8 jobs)".
  - cabf1505 10-30 22:04 round 26 — "gradroll@12 final s2 88.41/62.41 (2-seed 88.20/62.79); Core: WIN vs maskedkd (acc+WGA) and rollout (WGA +10.90, CI excl 0); seed 3 held (pending 1)".
  - e0a66e27 10-30 22:10 round 27 — "tome@12 final s2 89.74/51.13 (gradroll vs tome 2-seed: acc -1.50, WGA +12.78, both n.s.; acc caveat kept); gradroll@12 final seed 3 submitted with 7 refs (pending 8)".
  - 10f6a1b8 10-30 22:21 round 28 — "grid@12 final s2 83.40/35.34 -> gradroll vs grid 2-seed WGA +27.44 WIN (acc n.s.)".
  - 3e3afb6b 10-30 22:33 round 29 — "center/random@12 final s2 done -> gradroll@12 2-seed WGA WIN vs maskedkd/rollout/grid/center/random (tome n.s.)".
  - f307d104 10-30 22:53 round 30 — "full@196 final s2 90.58/67.67 -> gradroll@12 vs full 2-seed -2.75/-4.51 (n.s., outside tolerance; claim stays same-K WGA wins)".
  - ba990999 10-30 22:59 round 31 — "maskedkd@12 final s3 84.24/22.56 (3-seed 84.21/22.31, stable); gradroll s3 e93; verdicts unchanged (seeds 1,2)".
  - b14a656c 10-30 23:06 round 32 — "gradroll@12 final s3 87.57/51.88 (WGA drop; 3-seed 87.99/59.15); maskedkd 3-seed WIN holds, center/rollout/tome verdicts pending comparator s3".
  - cb9dc97b 10-30 23:23 round 33 — "rollout@12 s3 89.32/48.87, tome@12 s3 90.49/52.63 -> gradroll 3-seed loses rollout WGA WIN (n.s.), tome n.s.; only maskedkd WIN holds; seed-instability analysis gradroll_seeds submitted".
  - c68d0a09 10-30 23:31 round 34 — "center@12 s3 88.57/51.88, grid s3 82.15/35.34 -> gradroll@12 3-seed fails CLAIM_REFS (center/rollout/tome n.s.; wins only maskedkd, grid); H-W21: seed 3 hard for all methods; suffdisc vs center screen seeds 2,3 submitted".
  - eb4a174b 10-31 00:07 round 35 — "gradroll@12 3-seed comparators complete (random WIN, full acc LOSS; CLAIM_REFS fail unchanged)". → gradroll@12 fails CLAIM_REFS at 3 seeds.
- adaroll = H-W17 (entropy-adaptive per-image budget rollout): bbb71738 round 15 "H-W17 adaroll ... screen queued at K=49"; c8d2fc9d round 19 "adaroll@49 UNPROVEN vs rollout, closed". → closed.
- gradrep (replacement control): see gradroll round 16/19 — gradrep@12 87.99/54.89.
- H-W19 (jitter control, jitdisc): 9d21815d round 18 queued jitdisc; 4b2b04bb 10-30 20:27 round 20 — "jitdisc@12 2-seed 88.53/53.01 (= center; suffdisc 61.28 gain is not position jitter, H-W19 rejected); suffdisc_decomp analysis queued; suffdisc promotion held until gradroll final s1". → rejected.
- H-W20 (suffdisc student sufficiency ↔ teacher faithfulness alignment): analysis suff_teacher_align submitted 0c7bc4ec 2026-10-31 00:34 round 37 ("conceptcov@12 s0 81.82/27.07 <= rollout 45.11 -> family closed (H-W23); suffdisc final s1-s3 running; H-W20 alignment analysis suff_teacher_align submitted"); judged 48963286 10-31 00:42 round 37 — "H-W20 supported (suffdisc student sufficiency aligns with teacher faithfulness on worst group, rho +0.03..+0.09 vs center, rises e25->final); suffdisc final s1-s3 still running". → supported.
- H-W21: c68d0a09 10-30 23:31 round 34 — "H-W21: seed 3 hard for all methods" (seed-instability analysis gradroll_seeds submitted in cb9dc97b round 33).
- H-W22 (suffdisc vs center screen, 4-seed): ea2b3b26 10-31 00:26 round 36 — "H-W22 pass (suffdisc vs center screen 4-seed paired +1.35/+10.15, all seeds positive; s2 90.24/62.41, s3 89.99/68.42) -> suffdisc@12 final s1-s3 submitted (comparators reused); conceptcov s0 running". → pass.
- H-W23 (conceptcov, DFF concept coverage): eb4a174b 10-31 00:07 round 35 — "new family conceptcov (DFF concept coverage) screen K=12 s0 submitted"; 0c7bc4ec 10-31 00:34 round 37 — "conceptcov@12 s0 81.82/27.07 <= rollout 45.11 -> family closed (H-W23)". → closed.
- suffdisc@12 final (main Waterbirds claim):
  - 60941863 10-31 01:16 round 38 — "suffdisc@12 final 3-seed 89.63/62.40 beats all CLAIM_REFS (WGA WIN x6, no acc LOSS) -> AUDIT_REQUEST written; caveat-reducing screens submitted (suffdisc r=1 @12 s0/s1 cost-matched 11.86 GFLOPs, suffdisc@29 s0)".
  - c3f2291c 10-31 02:56 round 44 — "2/4 requested (suffdisc@12 vs maskedkd@12 final: acc +5.42, WGA +40.10, overlap 0.11-0.14)".
  - 3078e904 10-31 04:05 round 47 — "audit NEEDS-MORE found final seeds 1-3 were screened before promotion (harness seeds identically across tiers) -> claim 1 withdrawn, H-W30 preregistered and fresh-seed replication suffdisc/maskedkd@12 screen s4-s6 submitted".
  - Status after replan: 3c4522f4 10-31 08:13 round 57 "adopt human replan (CUB search, mean acc + FLOPs; suffdisc family not a claim)".
- H-W24 (suffdisc r=1, cost-matched): 7e6c3748 10-31 01:55 round 40 — "H-W24 suffdisc r=1 closed (vs center WGA +1.88 < 2.45, cost caveat stays)". → closed.
- H-W25 (suffdisc@29 s0): 34849eaf 10-31 02:10 round 41 — "H-W25 suffdisc@29 s0 90.16/61.65 below rollout/center by threshold -> K=12-only caveat confirmed; H-W27 jitdisc@12 s2,s3 submitted".
- H-W26 (suffdisc@49): 560feb87 10-31 01:26 round 39 "H-W26 suffdisc@49 s0 screen submitted"; a7cbd278 10-31 02:19 round 42 — "H-W26 suffdisc@49 s0 90.24/60.90 below rollout@49 by 3.76 WGA -> K=12-only caveat confirmed".
- H-W27 (jitdisc vs suffdisc): 34849eaf round 41 submitted jitdisc@12 s2,s3; 9db50b0b 10-31 02:27 round 43 — "H-W27 supported (jitdisc vs suffdisc WGA all 4 seeds negative, mean -9.03); H-W28 suffdisc@29 s1 submitted". → supported.
- H-W28 (suffdisc@29 s1): 9db50b0b round 43 submitted; c3f2291c 10-31 02:56 round 44 — "H-W28 suffdisc@29 s1 91.74/71.43 beats center/rollout by >2.45 WGA -> K=29 now undecided; H-W29 K=29 s2/s3 x3 methods submitted".
- H-W29 (K=29 s2/s3 suffdisc/center/rollout):
  - d672e3eb 10-31 03:35 round 45 — "center@29 s2 89.49/62.41, s3 89.91/60.15 (H-W29 pending suffdisc/rollout)".
  - c0fe5be9 10-31 03:55 round 46 — "H-W29 center side: suffdisc@29 vs center WGA -0.76/+13.54/+1.50/+5.26 (mean +4.89) -> consistent, rollout pending".
  - 3078e904 10-31 04:05 round 47 — "H-W29 rollout side: suffdisc-rollout@29 WGA mean +2.44 < 2.45 -> K=29 indistinguishable from rollout".
- H-W30 (fresh-seed replication suffdisc vs maskedkd @12, seeds 4-6):
  - registered 3078e904 10-31 04:05 round 47 ("H-W30 preregistered and fresh-seed replication suffdisc/maskedkd@12 screen s4-s6 submitted").
  - 4e5db31e 10-31 04:38 round 48 — "H-W30 maskedkd@12 s4 84.49/20.30, s5 84.74/18.80, suffdisc s4-s6 still running".
  - 4719276f 10-31 05:12 round 49 — "H-W30 replicated on fresh seeds 4-6 (suffdisc-maskedkd @12 acc/WGA +5.50/+37.59, +5.42/+45.86, +4.17/+35.34) -> 2/4 re-requested on fresh-seed evidence". → replicated.
  - adb9fb82 10-31 06:09 round 50 — "analysis_seed_ledger shows seed>=4 first used by H-W30 and only the 6 cited suffdisc/maskedkd runs exist on s4-6".
- H-W31 (fresh-seed CLAIM_REFS replication @12, seeds 4-6):
  - registered 4719276f round 49 ("H-W31 preregistered, fresh-seed rollout/center/tome @12 screen baselines submitted"); 31c61e03 10-31 05:12 round 49 — "note H-W31 prereg commit came after submit (before any result)".
  - adb9fb82 round 50 — "H-W31 rollout side replicated (acc/WGA mean +1.72/+10.52); grid s4-6, tome s6, random s4 submitted".
  - 08114865 10-31 06:18 round 51 — "H-W31 center side replicated (acc/WGA mean +1.11/+5.26); tome s4-5 in, s6 running; random s5-6 submitted".
  - 16cf9645 10-31 06:41 round 52 — "H-W31 tome (acc/WGA mean -0.08/+10.53, WGA-only) and grid (+5.14/+24.56) replicated on seeds 4-6; H-W32 cost-matched maskedkd@49/center@49 s4-6 submitted; random s4-6 running".
  - edd7556e 10-31 07:08 round 53 — "H-W31 random side replicated on seeds 4-6 (acc/WGA mean +5.37/+27.32) -> all 6 CLAIM_REFS replicated (audit still STUCK on history completeness)". → replicated.
- H-W32 (cost-matched suffdisc@12 vs maskedkd@49/center@49, s4-6):
  - registered 7a7bb66d 10-31 06:40 round 52.
  - 203713d6 10-31 07:15 round 54 — "H-W32 maskedkd@49 s4 in (suffdisc@12 +2.00/+9.77 at lower cost, 1 seed, no verdict)".
  - 405816e3 10-31 07:37 round 55 — "H-W32 judged — suffdisc@12 beats maskedkd@49 at lower cost (mean +0.92/+10.27), no same-cost win over center@49 (s4 -0.92/-6.77); H-W33 remaining 3 jobs submitted; H-W34 idea logged".
  - c9a9091a 10-31 07:45 round 56 — "center@49 s5 also ahead of suffdisc@12 (-0.75/-5.26, verdict unchanged)".
  - f9de4eed 10-31 08:11 round 57 — "H-W32 complete — center@49 s6 90.49/62.41 also ahead of suffdisc@12 (-1.58/-3.76; 3-seed mean -1.08/-5.26), verdict unchanged".
- H-W33 (suffdisc@29 vs full@196, s4-6):
  - registered edd7556e 10-31 07:08 round 53 ("preregister H-W33 (suffdisc@29 vs full@196 s4-6)").
  - 203713d6 round 54 — "H-W33 suffdisc@29 s4-5 + full@196 s4 submitted (queue at 8)".
  - 491f447e 10-31 08:28 round 58 — "full@196 s4 91.16/71.43 recorded".
  - bc5c86dc 10-31 08:39 round 59 — "suffdisc@29 s4 90.99/65.41 recorded (vs full@196 s4 -0.17/-6.02, not a claim)".
  - 3c34b463 10-31 08:49 round 60 — "suffdisc@29 s5 90.08/62.41 recorded (pair full@196 s5 still running, not a claim); waiting on H-C1a, no new submits".
  - 372cdfcd 10-31 08:55 round 61 — "full@196 s5 89.99/61.65 recorded (vs suffdisc@29 s5 +0.09/+0.76, not a claim)".
  - 53c45f72 10-31 09:21 round 63 — "record last Waterbirds runs (H-W33 s6, H-W34 s0; not claims)".
- H-W34 (suffstride@12, 9-candidate strided suffdisc, 11.86 GFLOPs): idea logged 405816e3 round 55; registered 09757960 10-31 07:44 round 56; submitted c9a9091a round 56 ("H-W34 suffstride@12 s0 submitted (11.86 GFLOPs/img)"); recorded 53c45f72 round 63 ("not claims"). No verdict.

###### 1c. CUB analyses under replan (rounds 57-67, harness still Waterbirds stage 1) — H-C1 .. H-C2d
- H-C1: 3c4522f4 10-31 08:13 round 57 — "H-C1 analysis design logged". (Later referenced by H-A6: "CUB H-C1과 비교".)
- H-C1a (CUB soft-label fidelity, DKD split, position-free token scores): registered 654d26d6 10-31 08:27 round 58; submitted 491f447e round 58; still running bc5c86dc round 59 / 3c34b463 round 60 / 372cdfcd round 61; judged 680bb32b 10-31 09:02 round 62 — "H-C1a judged — P1 false (CUB loss mostly TCKD), P2 true but rollout matches gxi at no backward cost; gxi not registered as method, H-C2 idea logged; no new submits".
- H-C2: idea logged 680bb32b round 62.
- H-C2a (CUB TCKD analysis, patch-token logit lens vs rollout): registered a553d04e 10-31 09:21 round 63 ("preregistered but not submitted (python blocked by session permissions)", 53c45f72); submitted a63961a0 10-31 09:53 round 64 "(analysis_cub_tckd_scores_1031_095253_a64e) via .venv python; no CUB train screens (locked files still reverted)"; judged 79fd73ce 10-31 10:01 round 65 — "H-C2a judged (P1 false)". → P1 false.
- H-C2b (CUB rollout start-block sweep): registered 79fd73ce round 65; judged 95bab8fd 10-31 10:04 round 65 — "H-C2b judged (late-block rollout keeps CUB TCKD better than rollout/center/maskedkd on all 9 students, no centre bias); lateroll selector + H-C3 registered, not submitted (CUB is stage 2 in reverted harness)"; analysis outputs added in 9c7e836c 10-31 10:05 round 65 ("add H-C2b analysis outputs"). (Later: 00d62b4c round 185 audit STUCK because bundle had "H-C2b 항목 없음".)
- lateroll selector: born from H-C2b (95bab8fd round 65).
- H-C2c (roll6 vs all CLAIM_REFS incl. grid/tome, paired bootstrap CI): registered 701ad911 10-31 10:13 round 66; a5a2db9a 10-31 10:14 round 66 — "H-C2c v1 CIs void (non-uniform hash bootstrap); fix with seeded numpy rng before v2 submit"; judged 7e1f2088 10-31 10:16 round 66 — "H-C2c judged (roll6 beats maskedkd/grid/center/random/tome on CUB TCKD with paired CIs at all K; vs rollout only K=12 certain); H-C3 primary moved to K=12".
- H-C2d (CUB TCKD fidelity vs student accuracy, rollout/maskedkd/random@12 baselines s2-s3): registered 72b6984c 10-31 10:29 round 67; submitted b1f6c0a9 10-31 10:30 round 67; interim ed1352c1 10-31 13:04 round 68 "(rollout@12 s2 79.00 > maskedkd 78.00, random 76.00)"; judged 0df2d13b 10-31 13:27 round 69 — "judge H-C2d (rollout-maskedkd@12 +0.33, uncertain)" / dcfc5aaf round 69 "H-C2d judged uncertain +0.33". → uncertain.

###### 1d. CUB stage 1 (rounds 68-201) — H-C3 .. H-C33
- H-C3 (lateroll CUB screen, @12 primary, @29/@49 descriptive, seed 0): registered (first) 95bab8fd round 65 (not submitted); registered 4c0ab158 10-31 13:03 round 68; submitted ed1352c1 round 68 "lateroll@12/29/49 CUB screen s0". Seed-0 results: fc459faf 10-31 16:29 round 89 "lateroll@12 s0 78.33"; 97b28df9 10-31 16:39 round 90 "lateroll@29 s0 81.33; wait for lateroll@49 before H-C4". Verdict: 4bb0f582 10-31 16:53 round 91 "record H-C4 result and H-C3 rejection"; 45d3fdb0 round 91 "H-C4 supported; H-C3 rejected". → rejected (primary was K=12).
- Seed-0 CUB screen grid recorded rounds 70-90 (all "PROGRESS (record X; wait for seed-0 grid before H-C4)"):
  - 3d26daff r70 maskedkd@49 s0 80.50; 58d52f1f r71 rollout@49 s0 81.67; 1d6ddad1 r72 random@49 s0 78.83; 594d9724 r73 grid@49 s0 77.33; a21b96d8 r74 center@49 s0 80.17; aaa4f28b r75 tome@49 s0 79.00; 8073010f r76 maskedkd@29 s0 79.17; 1ae82191 r77 rollout@29 s0 80.83; eeb410ac r78 random@29 s0 74.00; dbd20c3c r79 grid@29 s0 74.50; b232f248 r80 center@29 s0 79.00; 8072e68b r81 tome@29 s0 79.67; 1d27ad92 r82 maskedkd@12 s0 76.00; 62f2eebb r83 rollout@12 s0 78.33; 76943d53 r84 random@12 s0 75.33; e73170a9 r85 grid@12 s0 74.33; b0f3bda7 r86 center@12 s0 76.00; e020c314 r87 tome@12 s0 78.17; e2e8ad59 r88 oracle@12 s0 76.33 ("seed-0 grid done, wait for lateroll before H-C4"); fc459faf r89 lateroll@12 s0 78.33; 97b28df9 r90 lateroll@29 s0 81.33.
- H-C4 (CUB proxy validation analysis): registered 0df2d13b 10-31 13:27 round 69 ("preregister H-C4 CUB proxy validation analysis before submit"; dcfc5aaf: "submit after seed-0 grid finishes"); result 4bb0f582 round 91; 45d3fdb0 10-31 17:04 round 91 "H-C4 supported". → supported.
- H-C5 (token marginal TCKD): registered 4bb0f582 10-31 16:53 round 91; 99d2ba5d round 91 "H-C5 analysis fix (bf16 to numpy cast; no design change)"; a1679748 10-31 16:57 round 91 "record H-C5 (rejected), prereg H-C6 (token novelty)". → rejected.
- H-C6 (token novelty): registered a1679748; e75b0cf6 10-31 17:00 round 91 "record H-C6 (rejected), prereg H-C7 (per-image budget)". → rejected.
- H-C7 (per-image budget): registered e75b0cf6; b5447c7c 10-31 17:02 round 91 "record H-C7 (rejected), prereg H-C8 (NCKD proxy)". → rejected.
- H-C8 (NCKD proxy): registered b5447c7c; 45d3fdb0 round 91 "H-C5..C8 analyses all rejected; next H-C9". → rejected.
- H-C9 (confident-wrong soft label): registered f7e21910 10-31 17:22 round 92 (with K=49 baseline noise seeds); 9496f5ec 10-31 17:24 round 92 "record H-C9 (P1 rejected, P2 held), queue K=49 baseline noise seeds".
- H-C10 (student high-norm sink tokens vs rollout gap) + ToMe r=0 check: registered a624b9f8 10-31 17:42 round 93; 2cd7e7d6 10-31 18:06 round 93 "record H-C10 (P1,P2 held; ToMe r=0 ok)"; d9c6e661 round 93 "H-C10 supported"; 0f24bf92 10-31 22:27 round 102 "DAILY fix (H-C10 held, not rejected)". → supported/held.
- H-C11 (sinkfree selector): registered 2cd7e7d6 round 93; 1cee6e35 10-31 18:07 round 93 "prereg sinkfree spatial decomposition"; d9c6e661 round 93 "sinkfree screens + spatial decomposition queued"; 8fd86730 10-31 18:35 round 94 "record H-C11 (P1,P2 wrong, no promotion), spatial decomp; register K=29 baseline noise seeds"; c4260e45 round 94 "H-C11 not supported, sinkfree stopped". → not supported.
- H-C12 (lateroll@49 noise seeds 4,5 for primary metric): registered 0ff238e9 10-31 18:47 round 95; 38f24d49 round 95 "H-C12 lateroll@49 seeds 4,5 queued"; 53b3b514 10-31 19:36 round 99 "H-C12 result (P1,P2 hold)"; a40e2c3a 10-31 19:38 round 99 "H-C12 supported (lateroll@49 3-seed 82.11 within tolerance), H-C13 rejected, no promotion (parent check)". → supported, no promotion.
- K=29 / K=49 CUB baseline noise seeds (s4,s5): 38f24d49 r95 "rollout@29 s4 recorded"; 17714724 r96 "rollout@29 s5 = 80.67 recorded; K=29 rollout 3-seed mean 80.94"; 5f2f6777 r97 "maskedkd@29 s4 = 79.67"; ddfebd4f r98 "maskedkd@29 s5 = 80.17; K=29 baseline 3-seed means recorded".
- H-C13 (rollout fixed component analysis): registered 53b3b514 round 99; a40e2c3a round 99 "H-C13 rejected". → rejected.
- H-C14 (teacher map pick vs filter, TrustMask single-run rule): registered a7900dcd 10-31 20:20 round 100; submitted 5e6698a9 10-31 20:22 round 100 ("trustfilt selector ready, teacher_topk@29 baseline queued; scheduler down"); 920e9c2e round 101 "waiting on H-C14"; 416d2983 11-01 05:12 round 109 "H-C14 result recorded, rule (c) trustfilt default prereg before submit"; 4bb00a07 11-01 05:20 round 109 "H-C14 rejected (rule c), trustfilt@29 s0 submitted". → rejected.
- H-C15 (rollout smoothing/clustering mechanism): registered 6059daf2 10-31 22:27 round 102 "not submitted (scheduler down)"; f2a70c53 11-01 05:23 round 109 "H-C15 analysis submitted (prereg 6059daf)"; 819adba3 11-01 05:41 round 110 "H-C15 verdict, trustfilt@29 s0 recorded, H-C16 prereg". Verdict content not given in subject.
- H-C16 (TrustMask / trustfilt): registered 819adba3 round 110; 7b350424 11-01 05:42 round 110 "H-C16 trustfilt@29 s4/s5 submitted (prereg 819adba)"; 80fdb7eb 11-01 05:58 round 111 "H-C16 P3 comparison runs (lateroll/teacher_topk@29 s4/s5) submitted"; 92ea1b19 11-01 06:17 round 112 "H-C16 rejected (TrustMask line ends)". → rejected; TrustMask line ended.
- H-C17 (mask average analysis): registered 92ea1b19 round 112; 381fd46f round 112 "H-C17 analysis submitted (prereg 92ea1b1)"; 075db772 11-01 06:40 round 114 "H-C17 analysis bug fix (None attn of unrequested blocks), prereg unchanged"; 997a4f3f round 114 "H-C17 resubmitted (analysis_cub_mask_average_1101_064019_340d), lateroll@29 s4 recorded"; 1e6049f2 11-01 06:52 round 115 "H-C17 rejected (P1/P2 false), lateroll@29 3-seed mean 82.00 recorded". → rejected.
- H-C18 (lateroll decomposition): registered 717e29ee 11-01 07:03 round 116; be61b112 11-01 07:05 round 116 "H-C18 lateroll decomposition (P1/P2/P4 true, P3 false), STUCK on CUB parent-check threshold".
- H-C19 (rollout-only tokens vs random): registered 6603dc53 11-01 07:17 round 117; submitted acebe539 round 117 (analysis_cub_rollout_only_1101_071727_7bcc); 864d066d 11-01 07:24 round 118 "H-C19 rejected (P1 false)". → rejected.
- K=29 center/tome screen s4,s5: 2aee2007 r119 submitted; 1b2de039 r120 wait; aaf9e150 11-01 08:13 r121 "K=29 center/tome s4,s5 recorded (3-seed 79.61/80.39)".
- H-C20 (CLS-weighted concept coverage vs lateroll TCKD): registered b9224624 11-01 08:51 round 122; submitted e5fb4a30 round 122 (analysis_cub_concept_cover_1101_085134_5a45) + K=49 center/tome s4,s5 baselines; 4035bac3 11-01 08:58 round 123 "H-C20 rejected (P1 false, concept coverage worse than random)". → rejected.
- K=49 center/tome: 62cfa6f1 11-01 09:25 round 124 "center@49 s4 recorded (80.33)"; b042eb7a 11-01 09:31 round 125 "K=49 center s5, tome s4/s5 recorded (3-seed 80.44/79.83)".
- H-C21 (lateroll min-K probe at K=20): registered 3a7f8ee4 11-01 10:02 round 126; submitted c93dcccb round 126 "(lateroll/maskedkd/rollout/random @20 s0)"; ab158ef3 round 127 wait; a2be4f33 11-01 10:42 round 128 "H-C21 verdict"; fd860100 round 128 "H-C21 recorded". Verdict content not in subject.
- H-C22 (per-image budget stage-0 go/no-go): (human trigger 97b3249f cjh "Per-image teacher token budgets, allocation baselines, and the new research question"; 292ef47e cjh "QUEUE: the per-image budget signal is the core question; compare interpretability and non-interpretability signals on equal terms") registered a2be4f33 round 128; submitted fd860100 round 128 (analysis_cub_budget_gonogo_1101_104255_4a16); 2aa93145 11-01 12:28 round 130 "H-C22 verdict (H1 false 0/5, H3 true 5/5) -> per-image budget direction ended per prereg; Teachability summary in RESULTS; no new jobs". (H1/H3 here are H-C22 sub-predictions.) → per-image budget direction ended.
- CUB "final" K=29 refs (seeds 1-3) recorded rounds 131-147:
  - af02d991 r131 "final k29 s1 refs recorded (lateroll 82.33, maskedkd 81.33, tome 80.67), lateroll@29 final s2 submitted as fixed-K reference"; 9a7f3cab r132 "final rollout@29 s1 recorded (81.33)"; 69a3274a r133 "final k29 s1 refs recorded (center 78.33, grid 75.50, random 74.67)"; 4a7ec7ec r134 "final lateroll@29 s2 recorded (80.33)"; fdcc41cc r135 "final k29 s2 refs recorded (maskedkd 79.17, tome 78.67)"; db57c0df r136 "final rollout@29 s2 recorded (79.33), lateroll@29 final s3 submitted as fixed-K reference (queue 8 pending)"; 7a6a26cb r137 "final grid@29 s2 recorded (75.83), no new jobs (queue 7 pending)"; b81fac42 r138 "final k29 s2/s3 recorded (lateroll s3 81.50)"; 97f6e696 r139 "final full s2 recorded (79.83)"; 67f359c0 r140 "final maskedkd k29 s3 recorded (80.17)"; 9027c50c r141 "final rollout k29 s3 recorded (80.67)"; 6e837a74 r142 "final tome k29 s3 recorded (80.00)"; 4d347cc9 r143 "final grid k29 s3 recorded (74.67)"; 98786479 r144 "final center k29 s3 recorded (79.33)"; 4d05642d r145 "final random k29 s3 recorded (75.17)"; 71938185 r147 "final full s3 recorded (82.50)".
- H-C23 (dynkd vs rand_dyn vs maskedkd @29 screen; P3 at K=12): (human: faeb3cd4 cjh "Random all-or-nothing baseline, scheduler reaps lost-Popen jobs, QUEUE: test teacher concentration by training") registered 48898cad 11-01 14:55 round 138; submitted b81fac42 round 138 "dynkd/rand_dyn @29 screen s0,s4"; 97f6e696 r139 dynkd s5 submitted; 67f359c0 r140 rand_dyn s5 submitted; ca0b0953 r146 "dynkd k29 s0 recorded (80.33)"; 41254dc0 r148 "rand_dyn k29 s0 recorded (80.83)"; d6db4ff2 r149 "dynkd k29 s4 recorded (80.67)"; 04cae189 11-01 16:38 round 150 "H-C23 K=29 judged (P1 true, P2 false), P3 K=12 submitted"; b0b25616 r151 "rand_dyn k12 s0 recorded (79.50)"; 06a92f08 r152 "H-C23 K=12 results recorded"; dba357c4 r153 "dynkd k12 s4 recorded (81.00)"; 0667fd84 11-01 17:38 round 153 "H-C23 P3 judged true (K=12 rand_dyn - maskedkd +4.17), rand_dyn ~ CE recorded"; 8d95da71 r154 "dynkd k12 s5 recorded".
- K=12 rollout/lateroll s4,s5 refs: registered 2210ce33 r152; submitted 06a92f08 r152; defa68c5 r155 "rollout k12 s4 recorded (77.67), align_dyn smoke passed"; 0b8ccc6c r156 "K=12 rollout/lateroll s4,s5 refs recorded, kdhist smoke passed".
- H-C24 (align_dyn vs kdhist_dyn vs rand_dyn, all-or-nothing K=12): registered bf15ed24 11-01 17:47 round 154; 8d95da71 round 154 "H-C24 smoke + 6 screen jobs submitted"; a39689c1 r157 "H-C24 align_dyn/kdhist_dyn s0,s4 recorded, no new jobs"; 4e3e789d 11-01 19:05 round 158 "H-C24 judged (Q1/Q2 false, Q3 uncertain)".
- H-C25 (rand_dyn K=49/98): registered 4e3e789d round 158; submitted 10a76918 round 158 "(rand_dyn K=49/98 s0,4,5)"; 2233d6cc 11-01 20:02 round 159 "H-C25 judged (R1, R2 true), efficiency curve in RESULTS, await human direction".
- H-C26 (mk_halfkd@98, KD-weight dilution vs coverage): registered 1a2c6829 11-01 20:39 round 160; submitted 2d230a69 round 160 "(mk_halfkd@98 s0,4,5 + smoke)"; 2da11d7d r161 "H-C26 smoke passed, screens running"; 215df73f 11-01 21:13 round 162 "H-C26 recorded (uncertain: coverage vs KD-weight dilution)". → uncertain.
- H-C27 (seed 6,7 replication of efficiency-curve crossing; rand_dyn/maskedkd K=29,98): registered 3bf625b6 11-01 21:50 round 163; submitted 143488fb round 163; interim 2c401550 r164 (rand_dyn k29 s6), 314e8f0f r165 (maskedkd k29 s6), 857f42f8 r166 (k98 s6 pair), 870f3a9f r167 (rand_dyn k29 s7); dac93116 11-01 23:02 round 168 "H-C27 C1 판정"; 64671413 11-01 23:06 round 168 "H-C27 판정 (C1 재현 불확실, C2 재현)". → C1 replication uncertain, C2 replicated.
- H-C28 (CE/Full s6,7): registered dac93116 round 168; submitted 64671413 round 168; 3ecdab7c 11-01 23:32 round 169 "H-C28 E1 판정 (CE s6,7 기록)"; 955697c8 11-01 23:48 round 170 "H-C28 E2 판정 (Full s6,7 기록, KD 이득 재현)". → KD gain replicated.
- H-C29 (mix_dyn: half all-or-nothing + half fixed K, K=29·98): registered 4ec930f3 11-02 00:23 round 171; submitted a41c4124 round 171 "(mix_dyn K=29·98, seed 0·4·5)"; 246e578f 11-02 01:01 round 172 "H-C29 K=29 판정 (M1 거짓·반대, M2 mix < rand_dyn)"; 8928bf49 r173 "H-C29 K=98 seed 0 기록 (mix 81.33)"; 45031001 11-02 01:24 round 174 "H-C29 K=98 판정 (M3 앞 불확실·뒤 참, mix ≈ rand_dyn < maskedkd), H-C29 종료". → ended.
- H-C30 (rollout@98·lateroll@98 efficiency-curve cells): registered 2e17f9ef 11-02 02:01 round 175; submitted 00249c92 round 175 "(rollout@98·lateroll@98 screen s0·4·5)"; b9f7b3ab r176 "rollout@98 s0 기록 (81.17)"; 1fdf0f85 11-02 02:44 round 177 "H-C30 rollout@98 판정 (F2 거짓 81.39, maskedkd > rollout)"; a36e5825 11-02 03:15 round 178 "H-C30 lateroll@98 판정 (F1 참 82.50, F3 maskedkd와 차이 불확실), H-C30 종료".
- H-C31 (lateroll@49 final, seeds 1-3 + same-seed baselines):
  - registered 17ef8f5f 11-02 03:40 round 179 ("H-C31 사전 등록 (lateroll@49 final), lateroll@29 감사 요청, Teachability 결론").
  - 79fbf9ba r179 "H-C31 제출 7개 (lateroll@49 final s1 + 기준선)"; 84df10d2 r181 "H-C31 lateroll@49 final s2 제출"; 32ad12c7 r182 "H-C31 seed1 기준선 기록"; 5b80a027 r183 "H-C31 s2 lateroll@49 82.33 기록"; 20c2b6c6 r184 "H-C31 s2 기준선 기록"; 00d62b4c r185 "H-C31 s2 center 78.67"; 77d9da69 r186 "H-C31 s2 완료 기록 (random 78.83) ... seed 3 보류"; seed 3 held rounds 186-193; submitted 8856d265 r194 ("Aircraft 대기 0개라 H-C31 seed 3 제출").
  - 7f7d1b04 11-02 16:19 round 197 — "H-C31 판정 (CUB final K=49 seed 1·2·3): G1 +0.50 불확실, G2 lateroll@29−maskedkd@49 −0.28 예측 틀림(FLOPs 주장 없음), G3 틀림".
  - post-verdict baselines seed 3: ef530b01 r199 "rollout@49 83.00·tome@49 80.50 기록 (판정 밖)"; bbecf434 r200 "grid@49 78.50·center@49 80.33"; 6ad99b47 11-02 17:07 r201 "random@49 78.83 기록 (판정 밖), H-C31 종료, GPU 비어도 감사 STUCK 때문에 새 run 없음".
- H-C32 (CUB lateroll@12 final, low end of efficiency curve, not a claim target):
  - registered 0343e81a 11-02 22:50 round 226; submitted dc4b20a2 r226 (seed 1 + 6 same-seed baselines).
  - f372f158 r227 "seed 1 lateroll@12 끝 (val 78.83 ...)"; be2c6036 r228 "seed 2 제출 (lateroll·tome·grid·center@12, 나머지는 중복 건너뜀), seed 1 maskedkd 78.83·tome 80.00 기록만"; 0ab918d6 r229 "seed 1 rollout@12 끝 (val 78.83 ...), 큐가 차 있어 seed 3은 미룸"; ce74988f r230 "seed 3 제출 (lateroll·tome·grid·center·random@12), seed 1 center 76.00·grid 76.17·random 76.83 기록만"; 107a613a r231 "seed 2 lateroll@12 끝 (val 78.67 ...)"; 55599da3 r232 "seed 2 grid@12 75.17·tome@12 79.50 끝"; a58ab888 r233 "center@12 s2 76.33·lateroll@12 s3 78.83 끝 ...".
  - 2991cebc 11-03 00:59 round 234 — "H-C32 판정 (CUB K=12 final s1-3): E1 맞음 lateroll@12 78.78 < CE 81.00, E2 +0.50 [−0.60,+1.60]·E3 +0.28 [−1.68,+2.23] 차이 불확실; 새 run 없음, 감사 STUCK 유지".
- H-C33 (CUB CE final seed 2·3): registered c7dbafcf 11-03 01:36 round 235; submitted f1541907 round 235 ("허용 오차·H-C32 E1 기준점이 CE seed 1뿐"); c389bc12 11-03 01:51 round 236 — "H-C33 판정 (CUB CE final s1-3 평균 81.22): C1 Full−CE +0.50 [−3.04,+4.04] 차이 불확실, C2 맞음; 허용 오차 0.25로 lateroll 최소 K 29→49, 새 run 없음, 감사 STUCK 유지".

###### 1e. Aircraft (stage 2) — gate, baselines, H-A1 .. H-A24
Aircraft gate/baseline records (no H id):
- 00d62b4c 11-02 13:04 r185 "Aircraft 게이트 CE 66.00 기록"; a98b1904 r187 "Aircraft 게이트 Full KD 68.29 (CE +2.29) 기록, maskedkd@98 e90"; 67e85cf2 r188 "Aircraft 게이트 seed 1 기록 (MaskedKD@98 67.14 vs Full 68.29, KD 조건 통과), 기준선 15개 대기"; 883a6036 r189 "Aircraft CE seed 2 66.86"; b18cbd30 r190 "Aircraft 게이트 seed 2 기록 (Full 68.43, MaskedKD@98 68.14), seed 1·2 평균 −0.72"; 86d2c61b r191 "Aircraft CE seed 3 66.43, MaskedKD@29 seed 1 66.71"; f9e200bb 11-02 14:42 r192 "Aircraft 게이트 seed 3 기록 (Full 67.43, MaskedKD@98 67.00), 3-seed 평균 Full−CE +1.62, MaskedKD@98−Full −0.62 (CI 0 포함)"; 3b5e4578 r193 "Aircraft K=29 기준선 seed 1 기록 (MaskedKD 66.71, rollout 66.86, ToMe 66.00, random 64.29)"; 8856d265 r194 "Aircraft K=12 기준선 seed 1 일부 기록 (MaskedKD 62.43, random 64.14)"; 8c95ab36 r195 "Aircraft rollout@12 seed 1 기록 (62.43, MaskedKD@12와 같음)"; 7c6606d7 r196 "Aircraft ToMe@12 seed 1 기록 (65.57, 비용 맞춤 아님)"; 97f9d1f2 r198 "Aircraft oracle@12 seed 1 기록 (63.71, selector 35.13 GFLOPs/img로 비용 맞춤 아님)".
- H-A1 (Aircraft lateroll proxy replication analysis): registered 9cb3fefb 11-02 17:38 round 202; submitted d4f30677 round 202 (analysis_aircraft_lateroll_proxy_1102_173859_778c); judged 62a3ebc5 11-02 17:47 round 203 "H-A1 판정 (P1~P3 참)" / df0003ab "H-A1 판정 기록 (Aircraft 대리 재현 P1~P3 참)". → P1-P3 true.
- H-A2 (Aircraft proxy ↔ accuracy link): registered 62a3ebc5 round 203; submitted df0003ab round 203 (analysis_aircraft_proxy_validation_1102_174801_94bc); bfbaf898 11-02 17:55 round 204 "H-A2 판정 (Q1~Q3 예측대로, Aircraft K=12 충실도 순위 역전)".
- H-A3 (Aircraft cwrong proxy): registered bfbaf898 round 204; 59e67961 11-02 17:56 round 204 "H-A3 판정 (R1·R2 참, R3 거짓; K=12 순위는 엔트로피가 맞힘), GPU 유휴 해소 (analysis_aircraft_proxy_cwrong_1102_175553_169e)".
- H-A4 (Aircraft K=29 baselines seed 2·3 prefill, no verdict): registered e9a56b82 11-02 18:03 round 205; submitted 7abeed0b r205 (6 jobs); 7e32b7a6 r206 "MaskedKD@29 Aircraft seed 2 기록 (64.43, 판정 없음)"; 86dbc4e3 r207 "ToMe@29 Aircraft seed 2 기록 (66.57, 판정 없음)"; 950719ea r208 "rollout@29 Aircraft seed 2 기록 (66.57, 판정 없음)"; 370d71d9 11-02 19:03 r209 "H-A4 끝 — Aircraft K=29 기준선 seed 3 기록, 3-seed 평균·MaskedKD@29−CE 짝 CI (판정 없음)".
- H-A5 (Aircraft maskedkd@49 seeds 1-3, same-total-cost reference): registered bc126e1e 11-02 19:35 round 210; submitted 599ee174 r210; 9e6ebcfa r211 running; 025443fa 11-02 20:08 round 212 "H-A5 끝 — Aircraft maskedkd@49 평균 66.95, M1 맞음, M2 +0.52 (불확실)".
- H-A6 (Aircraft MaskedKD masked-teacher fidelity vs K, compared to CUB H-C1): registered f0da9859 11-02 20:40 round 213; a95d78a8 11-02 20:41 r213 "H-A6 끝 — Aircraft MaskedKD 가린 teacher 충실도가 같은 K에서 CUB보다 낮음 (F1·F2 참, K=12는 차이 없음)".
- H-A7 (MaskedKD fidelity by teacher-confidence bin): registered c002e69a 11-02 20:48 r214; cbb4ea1a 20:50 r214 "H-A7 끝 — teacher 확신 구간별로도 Aircraft MaskedKD 충실도가 CUB보다 낮음 (C1·C2 참)".
- H-A8 (MaskedKD score spread / outside-top-K mass vs fidelity): registered f7f9eaba 11-02 20:57 r215; 38673d31 21:00 r215 "H-A8 끝 — Aircraft MaskedKD 점수가 조금 더 퍼져 top-K 밖 질량이 큼, 이미지별 밖 질량-KL 양의 상관 (E1·E2 참)".
- H-A9 (student vs teacher attention top-98 overlap, fidelity by score source): registered f3a69812 11-02 21:07 r216; 1b2c4813 21:09 r216 "H-A9 끝 — teacher attention 마스크는 두 데이터셋에서 같은 충실도, Aircraft KL 차이는 student 점수 마스크에서 (S2 참), student-teacher top-98 겹침은 같음 (S1 거짓)".
- H-A10 (H-A9 replication on Aircraft seed 2·3 students): registered 9644ceb4 11-02 21:16 r217; c6e6740c 21:18 r217 "H-A10 끝 — Aircraft seed 2·3 student에서도 student 점수 마스크 KL이 teacher 자기 attention 마스크보다 큼 (R1·R2 두 seed 참)".
- H-A11 (maskedkd@29 students seeds 1-3, both datasets, student vs teacher mask KL): registered 51c71ed3 11-02 21:25 r218; 796d8d1f 21:28 r218 "H-A11 끝 — maskedkd@29 student 3개씩에서도 K=98 대비 유지 (Aircraft student 마스크 KL > teacher, CUB 아님; P1·P2·P3 참), K=29에서는 대비 없음".
- H-A12 (lateroll proxy prediction, roll6 vs roll11·roll0 KL): registered d38e93f8 11-02 21:35 r219; c3a3be9b 21:39 r219 "H-A12 끝 — K=29 student 3개씩에서 lateroll 마스크 KL < maskedkd 순위 (두 데이터셋, Q1 참), rollout 대비는 CUB seed 3 불확실 (Q2 거짓)".
- H-A13 (budget dependence of lateroll proxy advantage, K=12·29·49): registered d5bb1774 11-02 21:46 r220; 09e6c9c5 21:49 r220 "H-A13 끝 — roll11 대비 lateroll 대리 차이는 K=29→49에서 줄어듦 (6칸, B1 참), rollout 대비는 CUB seed 2·3 불확실 (B2 거짓), K=12 우위 유지 (B3 참)".
- H-A14 (trained CUB lateroll@29 student closeness to full teacher): registered 48b63b41 11-02 21:56 r221; 38a918e9 21:59 r221 "H-A14 끝 — 학습 끝난 CUB lateroll@29 student가 같은 seed maskedkd·rollout@29 student보다 full teacher에 가까움 (T1·T2 참, 세 seed CI 0 밖), 차이는 TCKD 쪽이 큼 (T3 거짓)".
- H-A15 (per-step GPU time vs total GFLOPs, CUB, 13 settings): registered f01820ee 11-02 22:06 r222; 304ca17b 22:10 r222 "H-A15 끝 — 학습 1스텝 GPU 시간은 GFLOPs만큼 줄지 않음 (maskedkd@29 0.53배 vs GFLOPs 0.30), lateroll@29는 maskedkd@29보다 14% 느리고 maskedkd@49보다도 4% 느림 (W1~W4 참)".
- H-A16 (is lateroll time cost due to harness computation; two cheap same-mask paths): registered d1bdaaf7 11-02 22:18 r223; 869c2ac7 22:20 r223 "H-A16 분석 고침 (autocast 캐시 때문에 값 0개로 실패, 마스크 비교를 타이밍 뒤로, 예측 그대로)"; ffdfbb50 22:23 r223 "H-A16 끝 — 같은 마스크의 싼 경로(lite)도 lateroll@29는 maskedkd@29보다 8% 느림 (L2 거짓), maskedkd@49와는 거의 같음 (L3 참, 잡음 수준), clsrow는 마스크 4.7% 다름 (L1 clsrow 거짓, lite 참)".
- H-A17 (lateroll signal advantage ↔ student outcome advantage on same images, CUB seeds 1-3): registered ed672e36 11-02 22:31 r224; 9beefa26 22:33 r224 "H-A17 끝 — lateroll 신호 우위와 student 결과 우위가 같은 이미지에서 이어짐 (Spearman +0.25~+0.31, 난이도 통제 뒤 +0.18~+0.23, seed 3/3, R1·R2 참), 정답 차이와는 상관 약 0".
- H-A18 (H-A17 link vs rollout + same-method different-seed null pair, CUB K=29): registered 78b88157 11-02 22:40 r225; f78d9582 22:42 r225 "H-A18 끝 — H-A17 고리는 방법 차이가 있을 때 더 큼 (귀무 짝 부분 Spearman 평균 +0.064 vs +0.20, N1 거짓·N2 참), rollout 대비도 같은 방향 (A1 참 3/3, A2 참 2/3)".
- H-A19 (CUB final CE·Full per-image KD gain power, teacher transfer): registered 842f2be8 11-03 02:29 r237; d5b1812f 02:31 r237 "H-A19 판정 (CUB final CE·Full 이미지별): R1 Full−CE +0.50 [−0.56,+1.56] 참, R2 거짓(같은 seed가 더 비슷), R3 teacher 일치 CI 0 포함 거짓, R4 KL −0.13 참; 감사 STUCK 유지".
- H-A20 (Aircraft lateroll@29 final s1-3, "QUEUE 12:10 감사 전 허용"): registered 2776f67d 11-03 02:38 r238 (follows human 4aa38178 cjh 11:32 +0900 "Stage 2: human pre-audit admission (config.STAGE2_PREAUDIT) for lateroll; QUEUE: run lateroll@29 on Aircraft seeds 1-3 now"); 2e01a9cf 02:39 r238 "H-A20 제출 거절 기록 (stage2 관문 MaskedKD@98)"; 44ab9fea 02:41 r238 "H-A20 Aircraft lateroll 제출은 stage2 관문(MaskedKD@98)에서 거절, 사람 조치 요청". → submission rejected by stage-2 gate; human action requested.
- H-A21 (Aircraft final CE·Full per-image): registered 2e01a9cf 11-03 02:39 r238; 44ab9fea 02:41 r238 "H-A21 판정 (Aircraft final CE·Full 이미지별): R1' +1.62 [+0.29,+3.05] 참, R2 참, R3 거짓, R4 참".
- H-A22 (Aircraft K=12 baselines seed 2·3: maskedkd·random·rollout): registered cc72a209 11-03 02:49 r239; submitted 82a05358 r239 (6 jobs); 2c9b684a 03:46 r240 "H-A22 판정 (Aircraft K=12 seed 1-3): maskedkd−CE −3.81 [−4.35,−3.27], rollout−CE −3.81 [−4.55,−3.07] 참; 감사 02:43 NEEDS-MORE(묶음 잘림) → STUCK 복귀, caveat 오류(+0.94) 기록".
- H-A23 (Aircraft random@29 final seed 2·3): registered 0776854b 11-03 04:22 r241; submitted d1b6edae r241 (2 jobs); c7264fe3 04:43 r242 "H-A23 판정 (Aircraft random@29 seed 1-3): rollout−random +3.19 [+1.59,+4.79] 참, maskedkd−random +2.05, random−CE −3.19 [−6.41,+0.03]; rollout@29 = CE 66.43".
- H-A24 (Aircraft rollout·random@49 final seed 1-3): registered 5dc9c48b 11-03 05:19 r243; submitted 3de06ee4 05:20 r243 (6 jobs). No verdict within range.

##### 2. DATASET / SETTING CHANGES
- 892df538 cjh 2026-10-29 16:50 +0900 — harness + agent loop for interpretability-based MaskedKD token selection.
- 6ae3120c cjh 10-29 17:54 +0900 — "Stage 2 on ImageNet-100, ToMe teacher baseline, smoke tier, FLOP self-check, figures".
- 068b3835 10-30 00:24 — "boot: CIFAR gate passed, baselines queued" (setting A = CIFAR stage 1).
- c5f14045 10-30 01:39 — "stage2: ImageNet-100 teacher and epochs".
- 2d0791d9 cjh 10-30 11:30 +0900 — "New setting: DeiT-B teacher, ImageNet-pretrained DeiT-Ti student; self-escalating gate; reset script"; f35d497a 10-30 02:35 reset, archive/20261030_0235.
- c7fb3216 cjh 10-30 13:54 +0900 — "Primary metric tolerance = min(1 %p, half the KD gain)".
- cad1d94d cjh 10-30 20:56 +0900 — "Switch to Waterbirds (search) and CUB (generalization), the aim-lab-test-5 recipe"; 606c5a72 10-30 11:57 reset, archive/20261030_1156.
- eb0e3ff0 cjh 10-31 17:01 +0900 — "Replan: search on CUB, decide on mean accuracy + FLOPs, CE lr sweep"; 9c99bbaf cjh 10-31 16:52 +0900 "Validity rules for claims; full job history for the auditor; seed and CUB gate fixes". Adopted by agent 3c4522f4 round 57 (10-31 08:13).
- fd1f96f3 10-31 10:39 "switch: stage 1 = waterbirds" → 85a0f776 10-31 10:46 "switch: stage 1 = cub"; 40acab61 11:09 "boot: student lr sweep"; 66fccbe0 13:01 gate passed.
- c43df77a/c284c025/24c85038 cjh 10-31 20:29-20:31 +0900 — QUEUE: multi-view direction / TrustMask lessons; "spend exactly one screen run on a TrustMask-derived selector, then back to the search" (→ H-C14/H-C16).
- 97b3249f / 292ef47e cjh 11-01 19:16/19:20 +0900 — per-image teacher token budgets as new research question (→ H-C22). Ended by agent 2aa93145 round 130.
- faeb3cd4 cjh 11-01 23:40 +0900 — "Random all-or-nothing baseline ... QUEUE: test teacher concentration by training" (→ H-C23 rand_dyn/dynkd).
- 8f67ca56 cjh 11-02 12:35 +0900 (03:35 UTC) — "Stage 2 -> FGVC-Aircraft: data split + banner trim, per-dataset stage2_boot started by the loop; QUEUE: close per-image budget, lateroll + Aircraft transfer check".
- bb22ead8 cjh 11-02 13:44 +0900 — "Aircraft HF mirror + curl connect timeout" (after 84df10d2 r181 "Aircraft 다운로드 실패 기록").
- ab116376 11-02 12:30 UTC — "stage2: aircraft teacher and student lr".
- 75d8a5c9 cjh 11-02 20:54 +0900 — stage2 teacher fine-tune waits for running jobs (OOM).
- 4aa38178 cjh 11-03 11:32 +0900 — "Stage 2: human pre-audit admission (config.STAGE2_PREAUDIT) for lateroll; QUEUE: run lateroll@29 on Aircraft seeds 1-3 now".
- Agent-side tolerance change: c389bc12 round 236 "허용 오차 0.25로 lateroll 최소 K 29→49".

##### 3. INFRA problems (from subjects)
- 65ff2ec7 cjh 10-30 08:25 +0900 — "Pin huggingface_hub below 1.0 so timm can load the pretrained teacher"; 8cf76df1 10-29 23:26 "boot: stopped (teacher)".
- 9134e8d5 10-30 01:42 round 3 — "fix signal_fidelity grad bug and priority".
- Boot stops: 3cde5bf4 10-30 04:57 / 6a2727b8 05:10 "boot: stopped" (setting B never ran rounds); 2263735f 10-31 10:39 "boot: stopped".
- 7ee8b8c5 cjh 10-30 20:48 +0900 "bootstrap: pull with --autostash"; a968d566 cjh 10-30 14:10 +0900 "bootstrap: pull before the push check"; 93079db8 cjh 11-01 05:11 +0900 "Loop pulls with --autostash so job results written between rounds do not block the pull".
- fc9b8500 10-30 21:28 round 23 — "report regen blocked by approval"; also "seed 3 held (pending cap)".
- d4437ec9 round 25 — "gradroll seed-3 condition corrected to pending=0 (refs add 8 jobs)".
- **Revert/TAMPER**: c5753fd2 10-31 08:13 = "[claude] round 55 autosave (20261031_081027)" — flagged by 491f447e 10-31 08:28 round 58: "flag c5753fd TAMPER revert of human commits 9c99bba/eb0e3ff (locked files left untouched, human must re-apply + relock)". Human fix 42906db5 cjh 10-31 19:42 +0900 "Restore the replan reverted in round 55; researcher may not pull or push". Consequences: 53c45f72 round 63 "python blocked by session permissions"; a63961a0 round 64 "via .venv python; no CUB train screens (locked files still reverted)"; 95bab8fd round 65 "not submitted (CUB is stage 2 in reverted harness)"; ed1352c1 round 68 "relock confirmed".
- a5a2db9a 10-31 10:14 round 66 — "H-C2c v1 CIs void (non-uniform hash bootstrap); fix with seeded numpy rng before v2 submit".
- 38efc2fb cjh 10-31 20:46 +0900 — "Cached teacher map for selectors; lock adopts harness updates pushed upstream".
- 4a6deb76 cjh 10-31 22:15 +0900 "Bootstrap goes on when only the MaskedKD@98 clause of the gate fails"; ce5b160e cjh 11-01 05:10 +0900 "Stage 2 goes on when only the MaskedKD@98 clause of its gate fails"; c655a44b 11-01 05:13 +0900 "Stage-2 baselines reuse runs that already exist; stage2_boot logs why a submit failed"; ab57bd97 05:16 +0900 "Report CLI test accepts the gate verdict once real CUB gate runs exist".
- 99d2ba5d 10-31 16:53 round 91 — "H-C5 analysis fix (bf16 to numpy cast; no design change)".
- **Scheduler down** (≈9 rounds, 10-31 20:22 → 11-01 05:20): 5e6698a9 round 100 (10-31 20:22) "scheduler down"; 920e9c2e r101 21:24 "STUCK (scheduler down twice)"; 6059daf2/8200e859 r102 22:27 "STUCK (scheduler down 3rd round)" + "H-C15 prereg'd not submitted"; 4cf720f3 r103 23:28 (4th); ecb683ca r104 11-01 00:32 (5th); 7b13bb0f r105 01:33 (6th); 4de45945 r106 02:34 (7th); 8a1788d0 r107 03:34 (8th); a7cb183a r108 04:35 (9th round). Human fix 63cc33bd cjh 11-01 14:04 +0900 (05:04 UTC) "Scheduler re-execs when harness code changes; loop restarts a missing scheduler session"; 4bb00a07 r109 11-01 05:20 "scheduler back". Rounds during outage ran ~hourly (vs. minutes otherwise).
- 075db772 11-01 06:40 round 114 — "H-C17 analysis bug fix (None attn of unrequested blocks)".
- be61b112 round 116 — "STUCK on CUB parent-check threshold".
- **Zombie pids**: 5348c91d 11-01 11:45 round 129 — "STUCK scheduler counts zombie job pids as running (alive() via kill 0), no jobs start; no new jobs". Human fix faeb3cd4 cjh 11-01 23:40 +0900 (14:40 UTC) "scheduler reaps lost-Popen jobs". (Gap between 11:45 r129 and 12:28 r130.)
- Queue pressure notes: db57c0df r136 "(queue 8 pending)", 7a6a26cb r137 "(queue 7 pending)", 9a7f3cab r132 "(queue 7 pending)", 203713d6 round 54 "(queue at 8)", 0ab918d6 r229 "큐가 차 있어 seed 3은 미룸".
- Aircraft download failure: 84df10d2 11-02 04:30 round 181 "Aircraft 다운로드 실패 기록"; fix bb22ead8 cjh 13:44 +0900 "Aircraft HF mirror + curl connect timeout".
- **OOM / locked-file pause**: 75d8a5c9 cjh 11-02 20:54 +0900 (11:54 UTC) — "stage2 teacher: hold new job starts and wait for running jobs before fine-tuning (OOM next to 4 jobs); on failure restore state/recipe.json (a locked file that paused the loop) and resume". Corresponds to the 7.37h loop silence 11-02 05:07 → 12:30 UTC (§5).
- GPU idle: 7abeed0b r205 / 59e67961 r204 / d4f30677 r202 / 599ee174 r210 "GPU 유휴 해소"; 6ad99b47 r201 "GPU 비어도 감사 STUCK 때문에 새 run 없음".
- 869c2ac7 11-02 22:20 round 223 — "H-A16 분석 고침 (autocast 캐시 때문에 값 0개로 실패 ...)".
- Stage-2 gate rejection of submission: 2e01a9cf / 44ab9fea round 238 (H-A20 rejected at "stage2 관문(MaskedKD@98)", "사람 조치 요청").
- Audit-bundle harness fixes by cjh: f778f5a8 10-30 13:22 +0900 "Codex without a shell: evidence in the prompt for audit and ideas"; 9c99bbaf "full job history for the auditor"; bb22ead8 "Audit evidence recomputes the lock of each cited run's commit (past locks)"; ec9225fa 11-02 14:20 +0900 "Audit evidence: full locked-file diff since the cited runs' commit, PROPOSALS entries and selector git history of cited agent methods"; 3e6a7748 11-03 11:28 +0900 "Audit bundle: cited analysis outputs and proposals first, bulky context last, job history limited to the cited methods (bundle fits 180k)"; dd2ba986 11:30 +0900 "test: evidence bundle job-history wording".

##### 4. AUDIT events
Waterbirds suffdisc claim:
- 60941863 10-31 01:16 round 38 — AUDIT_REQUEST written (suffdisc@12 final 3-seed 89.63/62.40 beats all CLAIM_REFS).
- 560feb87 10-31 01:26 round 39 — audit NEEDS-MORE (evidence bundle missed seed 2/3 comparators: shorthand ids + 120k cap) → re-request split into 3 parts.
- 7e6c3748 10-31 01:55 round 40 — audit 1/3 FAIL (rollout acc 'no loss' wording unproven, CI [-2.52,+5.58]) → reworded to 'acc difference uncertain', 1/3 re-requested.
- 34849eaf 10-31 02:10 round 41 — audit NEEDS-MORE (decomp output cut by 120k bundle cap: 13 run ids) → 1/3 rebuilt.
- a7cbd278 10-31 02:19 round 42 — audit NEEDS-MORE (config count 2 vs Search effort 3-4, history rows truncated) → re-split into 4 parts.
- 9db50b0b 10-31 02:27 round 43 — audit NEEDS-MORE 3rd time (RESULTS_TABLE truncated by locked evidence FILE_LIMIT) → STUCK recorded, 1/4 re-requested config-level only.
- c3f2291c 10-31 02:56 round 44 — audit 1/4 NEEDS-MORE 4th time (same locked FILE_LIMIT cause) → 1/4 dropped to caveat; 2/4 requested.
- d672e3eb 10-31 03:35 round 45 — audit 2/4 NEEDS-MORE traced to id regex (\b fails when a Korean particle follows the analysis id) → 2/4 re-requested.
- c0fe5be9 10-31 03:55 round 46 — 2/4 NEEDS-MORE again on truncated suffdisc history → analysis_run_ledger; 2/4 re-requested.
- 3078e904 10-31 04:05 round 47 — audit NEEDS-MORE found final seeds 1-3 were screened before promotion (harness seeds identically across tiers) → claim 1 withdrawn; overlap claim re-requested alone; "STUCK lifted (ledger workaround read by auditor)".
- 4e5db31e 10-31 04:38 round 48 — overlap-only claim NEEDS-MORE twice (values confirmed, nothing missing named) → STUCK.
- 4719276f 10-31 05:12 round 49 — 2/4 re-requested on fresh-seed evidence.
- adb9fb82 10-31 06:09 round 50 — 05:13 audit NEEDS-MORE (prereg content/omission not visible) → 2/4 re-requested without 'preregistered' wording.
- 08114865 10-31 06:18 round 51 — 06:10 audit NEEDS-MORE (ledger done-only, wants all-status history) → STUCK (api.runs() done-only; manual count: 0 failed train jobs, 116/116 metrics done).
- edd7556e 10-31 07:08 round 53 — "audit still STUCK on history completeness".
- 3c4522f4 10-31 08:13 round 57 — "STUCK lines resolved/retired" on adopting human replan.
- No PASS event for the Waterbirds claim in subjects.
CUB lateroll@29 claim:
- 17ef8f5f 11-02 03:40 round 179 — "lateroll@29 감사 요청".
- 8310c627 11-02 04:22 round 180 — "lateroll@29 감사 재요청 (maskedkd 비교로 좁힘, 과거 digest 설명)".
- 84df10d2 04:30 round 181 — "lateroll@29 감사 STUCK(과거 digest)".
- 32ad12c7 04:53 round 182 — "lateroll@29 감사 재요청 (past locks 절, 정확한 FLOPs) ... STUCK 해제".
- 5b80a027 05:07 round 183 — "lateroll@29 감사 STUCK (묶음에 diff 본문·PROPOSALS 없음)".
- 20c2b6c6 12:31 round 184 — "lateroll@29 감사 재요청 (ec9225f 묶음 보강 뒤), STUCK 해제".
- 00d62b4c 13:04 round 185 — "lateroll@29 감사 STUCK (묶음 잘림·H-C2b 항목 없음)".
- Rounds 186-237: "감사 STUCK 유지" / "H-C31 seed 3 보류" repeated (e.g. 59e67961 r204, 6ad99b47 r201 "GPU 비어도 감사 STUCK 때문에 새 run 없음", every H-A round 202-225, H-C32 rounds 226-234, H-C33 rounds 235-236, d5b1812f r237 "감사 STUCK 유지").
- 44ab9fea 11-03 02:41 round 238 — "lateroll@29 감사 재요청 (QUEUE 11:50)".
- 2c9b684a 11-03 03:46 round 240 — "감사 02:43 NEEDS-MORE(묶음 잘림) → STUCK 복귀, caveat 오류(+0.94) 기록".
- No PASS in range.

##### 5. ODD things
- **Round counter reset**: claude round 3 (06f35f20, 10-30 01:46, CIFAR) → round 1 (72f98dac, 10-30 14:07, Waterbirds) after reset 606c5a72. Thereafter rounds continue monotonically 1→243 across the Waterbirds→CUB→Aircraft transitions (no reset at CUB switch: round 67 → 68). Many rounds have multiple commits (e.g. round 91 has 6 commits; round 93 has 4; round 102 3; round 109 3; round 238 4 incl. two prereg).
- **Autosave counter** ("round N autosave (YYYYMMDD_HHMMSS)") is a separate counter that resets per loop session: resets at 9a83c2d9 10-30 01:50 (round 2 → 1, within CIFAR setting, no boot commit between); 8807cdca 10-30 14:07 (→1 after reset); dbb04028 10-30 15:32 (round 2 → 1 again, no boot commit between 1dea35eb 15:24 "round 2 autosave" and it); 8d6b6389 10-31 13:05 (65 → 1, after CUB boot); ec26c9e4 10-31 20:22 (32 → 1, no boot commit in log near it; human commits 38efc2fb/c43df77a are ~11:30-11:46 UTC); 75f8a23c 11-02 12:32 (84 → 1, after the 7.4h stall/OOM fix). Final autosave in range: d5164f15 round 59 (11-03 04:43).
- Autosave stamp vs commit-time lags (stamp earlier than commit by >10 min): 9a83c2d9 stamp 01:39:22 committed 01:50:58; 1dea35eb stamp 14:37:37 committed 15:24:52 (~47 min); dba52b52 stamp 18:12:46 committed 18:28:46; 476f7912 stamp 17:39:44 committed 18:08:48; 791aa244 stamp 18:18:49 committed 18:36:19; bbb47c28 stamp 19:27:20 committed 19:38:56; faab6861 stamp 05:43:37 committed 06:10:53; 2c0a8ae8 stamp 04:58:27 committed 05:13:34; c3eb9c16 stamp 00:31:32 committed 00:42:46; 99029acd stamp 20:52:38 committed 21:00:19; 2166796e stamp 05:11:26 committed 05:23:28; fbb3b841 stamp 05:28:31 committed 05:42:27; ef02c978 stamp 19:36:24 committed 20:02:41; 0d87e43e stamp 10:37:07 committed 10:44:00; 0fab968b stamp 10:10:29 committed 10:23:28 (claude round 66 commits 10:13-10:16 lie between stamp and commit); 5f0bd9fd stamp 03:36:38 committed 03:42:14; 9a2a54da stamp 03:15:27 committed 03:46:32 (~31 min).
- **Autosave that reverted human work**: c5753fd2 "[claude] round 55 autosave (20261031_081027)" 10-31 08:13 — flagged by agent as TAMPER revert of human commits 9c99bba/eb0e3ff (491f447e round 58); human restored via 42906db5 ("Restore the replan reverted in round 55; researcher may not pull or push").
- **Log-order vs timestamp inversions** (displayed dates appear to be author dates; loop commits likely rebased onto later-pushed human commits): 66fccbe0 boot gate passed (10-31 13:01 UTC) is listed after cjh ab57bd97 (11-01 05:16 +0900 = 10-31 20:16 UTC) and ce5b160e/93079db8/c655a44b (20:10-20:13 UTC) and 4a6deb76 (13:15 UTC) — i.e., in topology those human commits precede the boot commit despite later timestamps; similarly 3cde5bf4 boot stopped (10-30 04:57 UTC) listed after a968d566 cjh (10-30 14:10 +0900 = 05:10 UTC); 842f2be8 (11-03 02:29 UTC) listed after 4aa38178 cjh (11:32 +0900 = 02:32 UTC).
- **Time gaps > 3 h (all commits, UTC)**:
  1. 3.58 h: 10-29 08:54 UTC 6ae3120c cjh → 12:29 UTC dda58cb4 cjh (harness building, pre-loop).
  2. 8.93 h: 10-29 14:30 UTC 8b9703eb cjh → 23:25 UTC 65ff2ec7 cjh (pre-loop; 8cf76df1 "boot: stopped (teacher)" at 23:26).
  3. 6.63 h: 10-30 05:10 UTC 6a2727b8 "boot: stopped" → 11:48 UTC 7ee8b8c5 cjh (setting B abandoned; reset to Waterbirds/CUB at 11:57).
  4. 6.58 h: 11-02 05:20 UTC ec9225fa cjh → 11:54 UTC 75d8a5c9 cjh. Among loop (jeehoo0507) commits only: **7.37 h** from a78ae4b0 "round 84 autosave" 11-02 05:07 → ab116376 "stage2: aircraft teacher and student lr" 12:30 — loop paused; explained by 75d8a5c9 ("OOM next to 4 jobs ... restore state/recipe.json (a locked file that paused the loop)").
  - Other loop-only gaps >1.5 h: 10-30 03:08→04:57 (1.81 h, boot), 10-31 11:09→13:01 (1.87 h, CUB student lr sweep before gate).
  - Note: during scheduler outage (rounds 101-108, 10-31 21:24 → 11-01 04:35) rounds came ~every 60 min, no gap > 3 h.
- H-W31 prereg commit came after submit (31c61e03 round 49 self-note).
- Waterbirds final seeds 1-3 had been screened before promotion (3078e904 round 47) → claim 1 withdrawn.
- Agent noted its own caveat error: 2c9b684a round 240 "caveat 오류(+0.94) 기록".
- "H1 false 0/5, H3 true 5/5" in 2aa93145 (round 130) refers to H-C22 sub-predictions, not CIFAR H1/H3.
- H-W ids not seen in any subject: H-W4, H-W5, H-W16, H-W18 (H-W1..3 only as a range). H-C ids and H-A ids are contiguous (H-C3..H-C33; H-A1..H-A24).
- Language switch: agent subjects switch from English to Korean at round 168 (dac93116 "H-C27 C1 판정", 11-01 23:02); earlier rounds English.


##### 6. ID count
Distinct hypothesis ids recorded: 97 = H1-H5 (5) + H-W (30: H-W1, H-W2, H-W3 [as "H-W1..3"], H-W6-H-W15, H-W17, H-W19-H-W34) + H-C (38: H-C1, H-C1a, H-C2, H-C2a, H-C2b, H-C2c, H-C2d, H-C3-H-C33) + H-A (24: H-A1-H-A24).
Named methods without H ids also covered: gradattn, toknorm, midattn, priorroll, suffdisc, gradroll, gradrep, adaroll, jitdisc, conceptcov, suffstride, lateroll/roll6, trustfilt, teacher_topk, sinkfree, gxi, dynkd, rand_dyn, align_dyn, kdhist_dyn, mk_halfkd, mix_dyn, oracle.

### 부록 C-H (git log 1–629)

#### notes_H — extraction from gitlog.txt lines 1-629 (newer half)

Scope: every line 1-629 read. Actual time span of these lines: 28cf107f 2026-11-03 05:20:19 UTC (line 629) -> 070ba8ae 2026-11-05 16:43:16 +0900 (= 07:43 UTC, line 1). So this half covers Nov 3 05:20 UTC to Nov 5 (not Nov 2).
Analysis-round counter: round 244 (f18de172) -> round 468 (c79100ba). Autosave counter runs separately (see section 5).
Author tags: "[claude]" commits by jeehoo0507; human commits by cjh (+0900 timestamps, sorted inline). One non-[claude] jeehoo0507 commit: d8a30c1e 2026-11-03 12:30:39 UTC "stage2: caltech256 teacher and student lr".
Times below are UTC unless marked KST/+0900. Numbers copied verbatim from subjects. "reg" = 사전 등록 commit.
Gate mapping (from 12c80697): H-A37 = 게이트 1, H-A38 = 게이트 3, H-A39 = 게이트 2.

##### 1. HYPOTHESIS RESULTS FROM COMMIT SUBJECTS (ascending id ≈ chronological)

H-A20 (Aircraft lateroll@29 final seed 1-3): re-submitted 1a56e6cc 2026-11-03 06:59:08 (round 245: "H-A20 재제출 ... a5e2e91 관문 수정 뒤", lateroll@29 감사 재요청 (caveat +0.94 정정, test_eval 미사용 증거), STUCK 해제). Verdict 29495a10 07:32:45 (round 246): vs maskedkd +1.00 [-3.97,+5.97] 불확실, vs rollout -0.14 → CUB 특화; 감사 NEEDS-MORE(test_eval 증거 묶음 누락) STUCK.
H-A24 (Aircraft K=49 seed 1-3): verdict f18de172 2026-11-03 06:26:34 (round 244): rollout−CE +1.71 [−0.61,+4.04] 불확실, rollout−random +2.62 [+1.19,+4.05] 참, rollout−maskedkd +1.19.
H-A25 (Aircraft trustfilt·teacher_topk@29 final seed 1-3, TrustMask 기준 재현): reg 365fff34 2026-11-03 07:45:17 (round 247). Submit id e79420c3. Running cb5a5d9d ("H-A25 6 job 실행 중"). Q1·Q3 f68a97d3 08:35:49: trustfilt − rollout −0.86. Trustfilt 판정 9c9677a2 08:40:02: vs rollout −0.86, vs maskedkd +0.29 불확실. Q2·Q4 8e80e9a1 08:51:43: trustfilt − teacher_topk +0.10 불확실, teacher_topk − random +2.24.
H-A26 (Aircraft trust·gap 진단 분석): reg e79420c3 07:49:21 (round 247, with "노벨티 표 (TrustMask)"). Result cb5a5d9d 08:26:35: Aircraft K=29: student 단독이 trustfilt보다 충실, 전환점 없음, gap은 충실도↓ → gap 방향 닫음.
H-A27 (Aircraft): reg f68a97d3 08:35:49 (round 248: teacher 지도를 신뢰 가중치로: cov가 가린 teacher 충실도를 예측하나). Result 640cbec7 08:38:02: cov는 충실도를 약하게 예측 ρ−0.18, 엔트로피 ρ+0.68. (Result 2 min after registration.)
H-A28 (trustmask_v1 = lateroll 토큰 + teacher 지도 신뢰 가중, ent_weight 함께; Aircraft): reg 640cbec7 2026-11-03 08:38:02 (round 248). 6 job 9c9677a2 08:40:02 (trustmask_v1·ent_weight@29; TrustMask 버전 표). R1~R3 verdict a64b703a 09:29:33 (round 249): v1 − maskedkd +1.76 불확실, v1 − trustfilt +1.48 → v1 잠정 기준. R4 record 3eef98df 09:58:30.
H-A29 (TrustMask v1@12 Aircraft final seed 1-3): reg 405175e9 2026-11-03 09:30:06 (round 249). Submit 2db80866 09:30:45 (v1@12 + trustfilt@12·tome@12 final_refs). Records 2541c8de (s1), 28b4786d (s2). Verdict ce9722a7 13:55:11 (round 262): v1@12 − maskedkd@12 +1.52, 차이는 불확실; CE 아래. Later: 6b80fff8 14:41:48 (round 265: Aircraft ToMe@12 s3 기록 (65.86, 3-seed 65.43)); 4a9f8647 14:58:03 (round 266: Aircraft trustfilt@12 s2 기록 (64.57, 3-seed 63.90), H-A29 T3 v1@12 − trustfilt@12 +0.24 [−0.85, +1.32]).
H-A30 (v1 CUB final @29): reg 3eef98df 09:58:30. Submit 393e1a15. Records 28b4786d 10:46:30 (round 252: H-A30 s1), 5ac1a331 11:07:42 (round 253: s2), 5288de9e 11:13:37 (round 254: trustfilt s2). Verdict 1c0d2d8e 11:24:41 (round 255): CUB v1@29: maskedkd 대비 +1.06, 차이는 불확실 → 채택 아님.
H-A31 (TrustMask v2 이미지별 토큰 수 + v2r 대조): reg 3eef98df 2026-11-03 09:58:30 (round 250). Submit ids 393e1a15 10:01:15 (v2/v2r/rand_alloc 두 데이터셋; 버전 표). Records: 56b5461b 11:49:24 (round 256: CUB v2 s1 기록; "QUEUE 20:50 반영"); 2243b968 12:33:13 (round 257: CUB v2 s2·s3 기록, H-A31 판정은 Aircraft 대기); d25c9693 13:05:17 (round 259: CUB v2r s3 기록, H-A31 CUB 쪽 비교); 76e1f93d (CUB rand_alloc 기록); 18523027 15:34:38 (round 267: Aircraft v2@29 s1·s2 기록 (66.00, 67.71; H-A31 Aircraft 미실행, 판정 없음)). -> Never judged (pause).
H-A32 (round 251, 신호 2 진단): reg 9c1eb81c 2026-11-03 10:14:49 (가린 teacher 오답 이력의 지속성·토큰으로 고쳐지는지). Submit id 2541c8de 10:25:26 and 0be5c731 10:25:33 (제출 id를 PROPOSALS에). Verdict 0de15e58 13:18:23 (round 261): 신호 2 이력은 지속되나 토큰으로 고쳐지지 않음 → 배분 안 함.
H-A33 (round 256): reg fadd7be6 2026-11-03 11:49:11 (후보 동결 규칙 + Caltech-256 held-out 판정 규칙, 결과 전). Caltech gate records: 457a5708 12:54:17 (round 258: Caltech 게이트 CE s1 기록), eb054fdb 13:11:10 (round 260: Full s1), 0de15e58 13:18:23 (round 261: Caltech 게이트 MaskedKD@98 기록). cc259b49: "H-A33 후보에 v1m 추가". Human 225fd25d: "hold the freeze and Caltech". No H-A33 verdict in range.
H-A34/H-A35/H-A36 (round 263, pre-freeze experiments): reg cc259b49 2026-11-03 14:24:30 (v1m, v1@20·maskedkd@20, v1s; "H-A33 후보에 v1m 추가"). Submitted 76e1f93d 14:27:36 ("동결 전 세 실험 제출 (H-A34 v1m, H-A35 v1@20·maskedkd@20, H-A36 v1s; 24 job)", CUB rand_alloc 기록). Human b0e849b4 (23:13 KST = 14:13 UTC) queued them ("three pre-freeze experiments (trust weight on MaskedKD, v1 at K=20, shuffled-weight control)"); human 225fd25d (23:25:10 KST = 14:25:10 UTC) "Pause: drop pending jobs ... withdraw the 23:15 experiments". ODD: agent's submit commit 76e1f93d (14:27:36 UTC) is ~2.5 min AFTER the human pause commit. No results recorded in range -> withdrawn/abandoned.
H-A37 = 게이트 1 (Waterbirds teacher-select vs student-select+trust, WGA): reg 12c80697 17:08:48. Submitted c2f5ef14 17:12:29 (round 277, "일시 정지 해제 → 게이트 1·3 Waterbirds final 25 job 제출"). Records: 1a00f982 17:44:03 (round 278: 게이트 1 K=29 4 run 기록(s1 짝 방향만)); 3b6d0afe 18:10:04 (round 279: maskedkd@29 s2·s3 기록(3 seed 완료), v1 s2·s3 대기 중 판정 보류); 75de2cdf 18:21:11 (round 280: rollout@29 s2·s3 기록, v1 s2·s3 실행 중 판정 보류). Verdict 958e8feb 18:48:24 (round 281): P1 v1−teacher_topk WGA −2.01 불성립 → 노벨티 없음, P2 v1−maskedkd +23.81 성립; 감사 요청. Audit: ecb105eb (P2 FAIL: CI 반올림 +24.89 정정, WGA 주 지표 충돌 → 사람 조치 요청; P1 selector_sha 보강 재요청), 74cd5338 (P1 감사 문구 정정 재요청), 3cb4b3f2 19:22:27 (감사 P1 두 번째 NEEDS-MORE(selector_sha 잘림) → STUCK), 135e218d 23:49:02 (게이트 1 P1 감사 재요청, 064cef4 묶음 수정 뒤), 352f6d69 2026-11-04 00:12:57 (감사 P1 NEEDS-MORE 재발 → STUCK). Additional gate-1-table records: 3cb4b3f2 teacher_topk@12 seed 1·2·3 WGA 57.64; 9be46714 19:49:31 (round 285: v1@12 seed 1·2·3 WGA 44.86, v1 − teacher_topk −12.78 [−27.60, +2.03]; trustfilt@29 s1 72.18); 86c45ac1 20:24:59 (round 286: v0@29 seed 1·2·3 WGA 72.68, v0 − rollout +10.52); 19e94680 20:32:32 (round 287: v0@12 seed 1·2·3 WGA 63.41, v0 − teacher_topk +5.77 [+1.88, +9.66]); 352f6d69 (round 305: "게이트 1 사후 관찰(v0 후보) RESULTS"); 906e98d9 (round 306: WB tome@29 s2·s3 게이트 1 표 기록 (v0 − tome WGA +21.30)). Human 3d08f22e (08:37 KST Nov 4): "v0 is the candidate after gate 1".
H-A38 = 게이트 3 (Waterbirds frozen-selector loop test): reg 12c80697 17:08:48. Submitted with gate 1 (c2f5ef14 17:12:29, "게이트 1·3 Waterbirds final 25 job 제출"). Records ecb105eb 18:56:13 ("게이트 3 frozen s1·s2 기록"). Verdict 74cd5338 19:15:15 (round 283): online maskedkd − frozen WGA −22.81 [−26.69, −18.93] → 고리 성립.
H-A39 = 게이트 2 (cub_lt final K=29): reg 12c80697 2026-11-03 17:08:48 (round 277, "세 게이트 사전 등록 (H-A37 게이트1, H-A38 게이트3, H-A39 게이트2), 제출 전"). Waiting: c2f5ef14 17:12:29 "게이트 2는 cub_lt 준비 권한 거부로 대기"; 1a00f982 17:44:03 "cub_lt 준비 2회 거부 → STUCK"; 3b6d0afe, 75de2cdf "cub_lt STUCK 유지". Registration amendment 12eb350e 23:46:00 (round 304: "H-A39 게이트 2 사전 등록 보탬 (QUEUE 08:50: v0·tome 추가, P3 v0 − maskedkd tail CI 하한 > 0, tome 기록), 제출 전"). Submitted 135e218d 23:49:02 (cub_lt final K=29 × 8 방법 × s1·2·3 = 24 job, QUEUE 08:50) + Waterbirds tome s2·s3. Progress records (Nov 4): 9ffddef0 00:26 3/24; 69c9ba1f 00:32 5/24 (ce s3, teacher_topk s2); b8e11ae1 00:37 7/24 (ce s2, v1 s2); 15e8e954 00:54 9/24 (teacher_topk s3, v1 s3); 1740c409 01:09 11/24 (full s1·s2); 89fb7ec6 01:15 13/24 (maskedkd s1, tome s2); 60257fe1 01:26 14/24 (tome s3); 1a0cef96 01:32 15/24 (maskedkd s3); 08d585bd 01:37 16/24 (trustfilt s1); e6ae650d 01:43 17/24 (full s3); 62dfb057 01:49 18/24 (trustfilt s3); 471febcc 01:54 19/24 (trustfilt s2); 630e30ee 02:00 20/24 (maskedkd s2); b322062b 02:06 21/24 (rollout s2). Verdict 27e1128f 2026-11-04 02:13:51 (round 321): "게이트 2 판정 (H-A39 24/24) — P1·P2 성립, P3 불성립" (no numbers in subject). (Note: 21/24 -> 24/24 jump in one round.)
H-A40 (round 286, Waterbirds): reg 24e1b3c5 20:22:43 (스냅샷별 그룹별 KD 목표 품질, MaskedKD vs v1). Result in 86c45ac1 20:24:59: P1 참, P2·P3 거짓.
H-A41 (round 288, Waterbirds): reg eea57441 21:05:23 (다섯 방법의 그룹별 KD 목표 품질 vs 게이트 1 WGA 순서). Result 9d8dcb3b 21:07:57: P1 거짓 ρ 0.30, P2 거짓 v0 − teacher_topk 가린 teacher 정확도 소수 그룹 +0.12/+0.14.
H-A42 (round 289, Waterbirds): reg feed515d 21:15:04 (online vs frozen MaskedKD student 자신의 attention을 teacher 입력으로 쓸 때 그룹별 KD 목표 품질). Result 01e611f9 21:17:34: P1·P2 거짓, online − frozen 자기 attention 가린 teacher 정확도 그룹 2 −0.198, 그룹 1 차이 불확실.
H-A43 (round 290, Waterbirds): reg 5d362f68 21:25:05 (일곱 방법 final student 자신의 attention으로 가린 teacher 최악 그룹 정확도 vs WGA 순위). Result f398bffa 21:27:31: P1 참 ρ 0.51 [0.07, 0.84], P2 참 maskedkd 최저; maskedkd 빼면 ρ 0.23 차이는 불확실.
H-A44 (round 291, Waterbirds): reg 2f2b09e6 21:34:39 (다섯 방법 e25 student에서 소수 그룹 KD 끌림 p_T^mask(y) − p_S(y) vs WGA 순위). Result 76df54f9 21:37:14: P1·P2 거짓, e25 소수 그룹 KD 끌림 vs WGA ρ −0.47 [−0.62, 0.00] 반대 방향, 부호 불확실.
H-A45 (round 292, Waterbirds): reg 15ccb991 21:44:27 (일곱 방법 final student 특징의 클래스 안 place 탐침 균형 정확도 vs WGA 순위). Result 5409b35c 21:46:53: P1·P2 거짓, student 특징 place 탐침 vs WGA ρ −0.18 [−0.52, +0.26] 차이는 불확실, 전 방법 0.92–0.95 천장.
H-A46 (round 293, Waterbirds): reg e10da1d5 21:54:14 (일곱 방법 final student 마지막 층 그룹 균형 재학습(DFR) 뒤 방법 사이 WGA 퍼짐). Result 2778fae1 21:56:19: P1·P2 참, 머리만 그룹 균형 재학습하면 방법 사이 WGA sd 10.86 → 0.99, maskedkd gain +47.62 최대.
H-A47 (round 294, Waterbirds): reg 3fca53a1 22:02:57 (일곱 방법 final student 원래 머리의 문턱만 클래스 균형으로 옮길 때 방법 사이 WGA 퍼짐). Result 967f37a4 22:05:00: P1·P2 참, 원래 머리 문턱만 옮겨도 방법 사이 WGA sd 10.86 → 1.64, maskedkd gain +32.51 최대.
H-A48 (round 295, Waterbirds): reg 33678edb 22:11:31 (다섯 방법 가린 teacher 목표의 waterbird 확률 vs final student 머리 치우침 순위). Result 1273ebc3 22:13:50: P1·P2 참, 가린 teacher 목표 p(waterbird) vs student ρ 0.88 [0.65, 0.98], maskedkd 최저 0.198 ≈ 안 가린 teacher 0.202.
H-A49 (round 296, Waterbirds): reg fbb503b2 22:20:41 (v1 KD 가중치가 가린 teacher 목표의 waterbird 질량을 옮기는가). Result 8da4dd33 22:23:00: P1·P2 거짓, v1 KD 가중치의 waterbird/landbird 비 0.99 — 클래스 중립, 가중 목표 0.205 < 0.231.
H-A50 (round 297, Waterbirds): reg 11b05de3 22:29:47 (v1 KD 가중치가 가린 teacher 목표가 틀린 이미지의 가중을 낮추는가). Result 9fc7e10e 22:32:19: P1 참·작음 ρ 0.07–0.12, P2 거짓 소수 그룹 가중 목표 정확도 −0.004 — v1 가중치는 소수 그룹 신뢰 선택 아님.
H-A51 (round 298, Waterbirds): reg 8f201f9f 22:39:38 (그룹 2에서 남긴 토큰 집합의 teacher top-K 겹침이 가린 teacher 정확도를 coverage보다 잘 가르는가). Result d174e1d9 22:42:04: P1 참·작음 그룹 2 Jaccard −0.013, P2 거짓 Jaccard가 coverage보다 가린 teacher p(y)를 더 잘 가르지 않음; online 토큰 더 흩어짐 +0.37.
H-A52 (round 299, Waterbirds): reg 222bfdf2 22:49:27 (그룹 2 online 집합 하락이 online만 고른 토큰 탓인가, frozen만 고른 토큰이 빠진 탓인가). Result 663045aa 22:52:34: P1·P2 참, 그룹 2 online만 고른 토큰 pt −0.185 vs frozen만 고른 토큰, 공통 핵에 더하면 −0.144 — 해로운 추가.
H-A53 (round 300, Waterbirds): reg ac79cbf0 22:59:36 (online만 고른 토큰이 가린 teacher를 online student 자신의 예측 쪽으로 끄는가). Result 71bec2f2 23:01:59: P1 규칙상 참 conf_O +0.069 이나 그룹 3 −0.065 — 자기 확인 아닌 다수 클래스 쏠림, P2 거짓.
H-A54 (round 301, Waterbirds): reg 6c3d49d7 23:09:42 (online만 고른 토큰의 landbird 쏠림이 e25 → final 학습을 따라 자라는가). Result eea114f8 23:12:23: P1 거짓 쏠림이 e25 → final 자라지 않음, 그룹 2는 −0.059; P2 참 e25 그룹 2 land +0.244 — 쏠림은 학습 초반에 이미 있다.
H-A55 (round 302, Waterbirds): reg c66cdc1a 23:19:15 (landbird 쏠림은 마지막 블록 규칙의 성질인가, maskedkd로 학습된 student의 성질인가 — 같은 student 2×2). Result a591b0d8 23:22:12: P1·P2 참, 같은 student 안에서 마지막 블록 규칙이 rollout보다 landbird 쪽으로 끔: maskedkd student 그룹 2 +0.236, v1 student +0.150.
H-A56 (round 303, Waterbirds): reg 198ad6db 2026-11-03 23:29:14 (H-A55의 landbird 쏠림은 마지막 블록만의 성질인가, 깊이를 따라 커지는가 — 블록 6..11 각각 vs rollout). Result 91567d50 23:39:01: P1·P2 참, 마지막 블록 쏠림 최대 +0.236이지만 블록 6·7·10도 비슷하고 블록 9만 음수 — 깊이를 따라 커지지 않음.
H-A57 (rounds 305-325, Waterbirds lateroll@29·12 s1·2·3, training): reg 59834164 2026-11-04 00:10:41 (QUEUE 09:10: Waterbirds lateroll@29·12 s1·2·3, v0 − lateroll 기록 규칙), 제출 전. Submitted 352f6d69 00:12:57 (round 305, "QUEUE 09:10"). Withdrawn 906e98d9 00:19:31 (round 306: "QUEUE 09:15 반영 — H-A57 Waterbirds lateroll pending 6개 철회(CelebA 먼저)"). Re-submitted 2e564a2f 02:50:49 (round 322, "등록 밖 기준 8개 제거"). 1/6 1dda6abe 03:21:35 (round 323: lateroll@29 s1 WGA 65.41). K=29 3e8ade9e 03:28:20 (round 324): v0 − lateroll WGA +8.77 [+4.07, +13.47], RESULTS/PROPOSALS/PROGRESS. K=12 b474f530 03:40:07 (round 325): v0 − lateroll WGA +17.04 [+14.19, +19.89]. (Note: K=29 verdict recorded only ~7 min after "1/6" record.)
H-A58 (round 307, CelebA): reg 9ffddef0 2026-11-04 00:26:07 ("H-A58 CelebA 사전 등록(37 job, 제출 전)"). Never run: 2e564a2f 02:50:49 (round 322) "CelebA boot STOPPED → H-A57 Waterbirds lateroll 6 job 제출". No result in range.
H-A59 (rounds 326-329, Waterbirds v0 확인 seed 4·5·6, training): reg e2c77907 2026-11-04 04:12:31. Submitted f675f66e 04:13:26 (6 job: Waterbirds trustfilt·teacher_topk@29 seed 4·5·6), PROGRESS/PROPOSALS. 1/6 c5e58800 04:44:51 (round 327: "14:00 KST 중간 요약", trustfilt@29 s4 WGA 69.92). 4/6 b0dd9d08 04:50:46 (round 328: trustfilt s5·s6, teacher_topk s4). Verdict f3075157 05:03:01 (round 329): v0 − teacher_topk +6.01 [−0.46, +12.48] 불성립; 85ee7c6c 05:04:13 "H-A59 판정 불성립 기록". (Verdict came at 4/6 records? subject says 4/6 at 04:50 then verdict 05:03 — no 5/6, 6/6 record commits visible.)
H-A60 (rounds 329-335, Waterbirds v0 분해 seed 4·5·6, training): reg f3075157 2026-11-04 05:03:01 (round 329, together with H-A59 verdict: "H-A60 사전 등록 (Waterbirds v0 분해 seed 4·5·6)"). Submitted 85ee7c6c 05:04:13 (9 job: trustfilt_attn·pure@29, trustfilt@20 seed 4·5·6). 1/9 26a794f5 05:30:41 (round 330: trustfilt_attn@29 s4 WGA 66.92). Further records/verdict in part 2 (rounds 331-335; verdict 10885625 06:25:52).
H-A60 (rounds ~?-335, Waterbirds v0 decomposition, training): partial records: aaf14d80 05:36:29 (round 331: 3/9 기록 trustfilt_attn@29 s5·s6 WGA 65.41); 6ca5e175 05:57:37 (round 332: 4/9 trustfilt_pure@29 s4 WGA 63.91, 10.17 GFLOPs); df47b575 06:08:37 (round 333: 5/9 trustfilt@20 s4 WGA 67.67, 11.80 GFLOPs); ef936a2e 06:19:30 (round 334: 7/9 trustfilt_pure@29 s5 65.41, s6 64.66 WGA). Verdict 10885625 06:25:52 (round 335): attn − v0 WGA −3.51 [−5.67, −1.35] lateroll도 필요; pure − v0 −4.76 [−7.61, −1.91]; "큐 비움" (queue emptied).
H-A61 (round 336): reg 8f522162 06:59:16 (v0 분해의 KD 목표 품질 분석). Result 52be4183 07:02:05: v0 − teacher_topk 소수 그룹 목표 정확도 재현, v0 − attn 불확실, run 수준 Spearman 0.68.
H-A62 (round 337, cub_lt): reg 9679d484 07:09:22 (tail 가린 teacher 목표 정확도 분석). Result 0094bf22 07:11:48: v1 − maskedkd 가린 teacher tail 목표 정확도 +0.111, head도 같은 크기; run Spearman 0.52.
H-A63 (round 338, cub_lt): reg 5d43ef61 07:19:30 (tail 가린 teacher의 head 쪽 끌림 분석). Result 204473af 07:21:49: maskedkd − v1 tail head 질량 +0.039, head 이미지 −0.078 → 대부분 평탄화; run Spearman −0.56.
H-A64 (round 339, cub_lt): reg 235c3a76 07:29:06 (v1 − maskedkd 목표 정확도 차이의 시점). Result 10b5d048 07:31:11: tail 목표 정확도 차이 e25 +0.110, final까지 자라지 않음; student tail 차이는 그 뒤 +0.029→+0.067.
H-A65 (round 340, cub_lt): reg 7164fcec 07:37:52 (e25 이미지별 목표 차이 → final student 차이, 제출 전). Result a4267eca 07:39:47: r +0.15, 증가분은 예측 못함.
H-A66 (rounds 341-344, cub_lt 게이트 3, training): reg 5138a202 07:46:09 (cub_lt 게이트 3 maskedkd − frozen tail, 제출 전). Submitted dafe7d42 07:47:09 (cub_lt maskedkd_frozen@29 s1·2·3, "등록 밖 기준 run 8개 삭제"). Progress 638e0d99 07:53:11 (epoch 15~30/100), a293446e 08:04:01 (epoch 65~80/100, "grid s1 끝남(기록만)"). Result 04d4855f 08:10:23 (round 344): maskedkd − frozen tail +2.22 [−1.22, +5.66], 불성립 → 물려받음에 가깝다.
H-A67 (rounds 345-348, cub_lt, training): reg 603e9504 08:41:48 (cub_lt lateroll@29 s1-3, v0 − lateroll tail). Submitted 60a4f7c4 08:42:36 ("등록 밖 기준 run 7개 삭제"). Progress 04000040 08:48:37 (epoch 13~29/100), 52cf9201 08:59:37 (epoch 64~80/100). Result 896f4eab 09:06:14 (round 348): v0 − lateroll tail −2.44 [−4.96, +0.07], 불확실; lateroll − maskedkd +5.78.
H-A68 (rounds 349-351, Waterbirds, training): reg 093bd61b 09:38:07 (Waterbirds lateroll@29 s4-6, v0 − lateroll 재현). Submitted eccff6c8 09:38:42. Progress 191049c6 09:44:32 (epoch 15~33/100). Result 38a5417a 10:06:34 (round 351): s4-6 v0 − lateroll WGA +7.76 [+3.06, +12.47].
H-A69 (rounds 352-355, cub_lt, training): reg dcacb79b 10:37:46 (cub_lt trustfilt_attn@29 s1-3). Submitted 357d8252 10:38:32. Progress 3af4e768 10:44:57 (epoch 17~34/100), 567cfa83 10:55:47 (epoch 45~62/100). Result f63004b4 11:03:43 (round 355): attn − v0 tail −0.11 [−1.83, +1.60] 영역이 전부; attn − maskedkd +3.22 불확실.
H-A70 (rounds 356-359, cub_lt, TRAINING jobs): reg 62fd0dc3 11:35:06 (cub_lt trustfilt_pure@29, trustfilt@20 s1-3). Submitted 65357879 11:36:28. Progress d87b1d9e 11:52:38 (round 357: 6개 job 진행 중 (4 running, 2 pending)); 4dd6ecae 12:08:24 (round 358: pure 거의 끝, @20 s2 진행·s3 pending). Result 6a11ca0b 12:21:29 (round 359): pure − v0 tail −5.11 [−10.63, +0.41] → 더 싸게 같은 tail 아님; v0@20 − pure +0.67 불확실.
H-A71 (round 360, cub_lt): reg ebc36732 12:58:55 (v0 분해 12 run에서 H-A62 목표 정확도 연결 표본 밖 재시험). Result 96eec911 13:01:51: 표본 밖 Spearman 0.81, 토큰 수 교란; K=29끼리는 teacher 영역이 목표 정확도를 낮추나 tail은 아님.
H-A72 (round 361, cub_lt 게이트 2): reg 169e1910 13:09:04 (방법 사이 tail 차이가 원래 머리의 tail logit 치우침인가). Result f9baff24 13:11:08: 하나로 설명되지 않음, sd 6.42→4.07; 모든 방법 b +1.2~+1.9, 순위 유지.
H-A73 (round 362, cub_lt): reg 71d782b6 13:18:08 (tail 차이가 특징에 있는가, LOO 평균 cosine). Result 16ccb64b 13:20:29: 특징만 보면 KD 방법 사이 tail 차이 대부분 사라짐, sd 6.42→3.04; maskedkd 특징 tail 최고 → 차이는 머리 방향.
H-A74 (round 363, cub_lt): reg 54861ae1 13:27:21 (머리 차이가 클래스별 가중치 norm인가, τ-정규화). Result 7b68597d 13:29:55: τ-정규화로도 방법 사이 tail 차이 남음, sd 6.43→6.08; 차이는 norm 아니라 tail 행 정렬, align Spearman 0.90.
H-A75 (round 364, cub_lt): reg 777858f4 13:37:24 (가린 teacher soft label 클래스 열 순도가 tail 머리 행 정렬을 따르는가). Result 054f2990 13:40:01: tail 열 순도 ↔ tail 머리 행 정렬 Spearman 0.78, v1 − maskedkd 순도 +0.118; teacher 영역 규칙은 순도 낮아도 tail 낮지 않음.
H-A76 (round 365, cub_lt): reg 8992bbfd 13:47:00 (teacher 영역 규칙이 정답 밖 클래스 관계를 보존하는가, off-target KL). Result 91566560 13:48:59: 덜 보존, teacher_topk − maskedkd off_kl_tail +0.452; P1·P2 거짓, 엇갈림 열린 채.
H-A77 (round 366, cub_lt): reg 2586f64a 13:56:22. Result 1066a343 13:58:15: teacher 영역 규칙의 목표 결손은 학습 crop+flip 시야에서 거의 사라짐, teacher_topk − maskedkd q_y_tail aug − clean +0.080; P1·P2 참.
H-A78 (round 367, cub_lt): reg 54350b6a 14:05:13. Result cdf2e6d3 14:07:34: 학습 시야 목표가 전체 val 정확도와 rho 0.70 > clean 0.56, 차이 불확실; teacher_topk head 결손도 축소 +0.049; P1·P2 참.
H-A79 (round 368, Waterbirds 게이트 1): reg 870ce4fd 14:14:47. Result 312d195c 14:16:38: 학습 시야 최악 그룹 목표가 WGA와 rho 0.65 > clean 0.44, 차이 불확실; v0 − teacher_topk aug +0.062; P1·P2 참.
H-A80 (round 369, Aircraft): reg 3de1535c 14:23:49 (학습 시야 가린 teacher 목표가 val 정확도 순위를 clean보다 잘 정하는가, teacher_topk 결손 축소). Result 03e78d3a 14:26:19: rho 0.51 < clean 0.57, 차이 불확실; teacher_topk 결손 축소 +0.054; P1 거짓·P2 참.
H-A81 (round 370, Aircraft): reg 664e8088 14:33:57. Result 2f11b334 14:36:02: full보다 teacher 근거를 덜 덮지 않음, cov +0.014 차이 불확실, 학습 따라 자라지 않음; P1·P2 거짓, 물려받음 쪽.
H-A82 (round 371, cub_lt): reg 43fdbc70 14:43:06 (자기 선택 학습 maskedkd student의 attention이 frozen·full·ce보다 teacher 근거를 덜 덮는가, 학습 따라 자라는가). Result 52a12027 14:45:06: cov +0.0014 차이 불확실, 학습 따라 자라지 않음; P1·P2 거짓, 물려받음 쪽, H-A66과 일치.
H-A83 (round 372, Waterbirds): reg ca22080f 14:52:44 (cov 측정이 게이트 3 고리를 보는가, H-A81·82 양성 대조). Result bd0eb6bb 14:54:38: maskedkd − frozen cov −0.0052 CI 0 밖, 그룹 2도; P1·P3 참, P2 거짓 → H-A81·82 물려받음 읽기 유지.
H-A84 (round 373, Waterbirds): reg cf57201c 15:01:18 (그룹 2 가린 teacher 붕괴를 cov가 설명하는가, cov 보정 차이). Result 8caca39f 15:03:30: cov로 설명되지 않음, 보정 q_y 차이 −0.152 CI 0 밖, 원 −0.156; P1·P2 참 → H-A81·82 cov 읽기에 단서. Bookkeeping a8c7679d 15:03:35: PROGRESS에 H-A84 사전 등록 커밋 id 기입.
H-A85 (round 374, Waterbirds): reg c8f94883 15:10:12 (그룹 2 고리가 바꾼 토큰의 한계 기여 d_M·d_F). Result 8ec7992d 15:12:32: online maskedkd만 남긴 토큰이 가린 teacher q_y를 −0.144 낮춤, 능동적 해; frozen 쪽 +0.012 불확실; P1 참 P2 거짓.
H-A86 (round 375, Waterbirds): reg 3f441e7e 15:19:27 (그룹 2 online만 남긴 토큰의 중심 거리, 배경 대리 지표). Result 2a28aa5b 15:22:01: 가장자리 쪽, 중심 거리 차이 +0.135, 바깥일수록 d_M 낮음 ρ −0.20; P1·P2 참, 배경 대리 지표.
H-A87 (round 376, cub_lt): reg 9b98c84c 15:28:43 (H-A86 음성 대조). Result ee255ad3 15:30:57: online만 남긴 토큰의 바깥 쪽 이동 없음, 중심 거리 차이 −0.020 불확실; P1·P2 참 → H-A86 배경 읽기 유지.
H-A88 (round 377, Waterbirds): reg c8f3e5e8 15:38:02 (게이트 1 선택기들의 그룹 2 중심 거리와 WGA 순위). Result b9403e97 15:40:01: 그룹 2 중심 거리는 WGA 순위를 정하지 못함 ρ −0.31 불확실; v0 − maskedkd dist −0.094, v0 − lateroll 차이 없음; P1 거짓 P2 참.
H-A89 (round 378, Waterbirds): reg 64525c7c 15:46:38 (teacher 영역 필터가 lateroll 선택에서 빼는 토큰의 한계 기여). Result 7d86626f 15:49:30: teacher 영역 필터는 가린 teacher q_y를 낮춘다: v0 student 그룹 2 d_V − d_L −0.128, 그룹 2 − 0 −0.096; P1·P2 거짓 반대 방향.
H-A90 (round 379, Waterbirds): reg 3972a60c 15:56:17 (v0 학습이 student attention을 바꾸는 시점, e25·e50·final 스냅샷). Result 4131df05 15:58:54: v0 student의 그룹 2 q_L 우위는 e25에 이미 +0.097, final까지 +0.078 자란다; P1 참 P2 거짓.
H-A91 (round 380, cub_lt): reg 076ac161 16:05:22. Result b07b2bbd 16:07:44: cub_lt에는 Waterbirds의 v0 attention 차이가 없다: tail q_L 차이 −0.011, 반대 방향이고 작다; P1 거짓 P2 참.
H-A92 (round 381, Aircraft): reg d0081f99 16:14:25 (Aircraft 대조: v0 학습이 student attention을 바꾸는가, e25·e50·final). Result a99cc1d6 16:16:15: Aircraft에도 Waterbirds의 v0 attention 차이가 없다: q_L 차이 +0.001 [−0.036, +0.038] 불확실; P1·P2 참.
H-A93 (round 382, Aircraft): reg ec6484bd 16:23:19 (멘토의 뒤집힌 U자 재시험: CE student–teacher rollout 일치도 5분위별 KD 이득). Result 8e40a7f4 16:25:12: Aircraft에서도 뒤집힌 U자 아님: 가운데 − Q1 −1.51 [−5.48, +2.24], 가운데 − Q5 −1.51 [−4.79, +1.82] 불확실; P1 참. (NOTE: "멘토" = mentor's inverted-U hypothesis; "Aircraft에서도" implies an earlier test elsewhere.)
H-A94 (round 383, Aircraft): reg a7b52bdd 16:32:13 (teacher 확신 5분위별 KD 이득). Result 8ee93a7b 16:34:36: KD 이득은 teacher 저확신 이미지에 몰리지 않음: Q1 − Q5 −1.43 [−4.89, +1.95] 불확실; P1 거짓.
H-A95 (round 384, Aircraft): reg 6d449ea2 16:41:36. Result 77e9d7bc 16:44:00: MaskedKD@29 손실은 가린 teacher KL 높은 이미지 쪽: Q5 − Q1 +6.19 [+1.72, +11.12]; P1 참, Spearman·seed t는 불확실.
H-A96 (round 385, Aircraft): reg d52f4399 16:50:46. Result 2718f0ef 16:52:39: lateroll@29 − maskedkd@29 이득은 maskedkd 가린 teacher KL 높은 이미지에 몰리지 않음: Q5 − Q1 +1.43 [−2.95, +5.89] 불확실; P1 거짓.
H-A97 (round 386, CUB): reg 6f45bc1c 16:59:03 (H-A95의 CUB 재현). Result a0924be7 17:00:55: H-A95가 CUB에서 재현: MaskedKD@29 손실은 가린 teacher KL 높은 이미지 쪽, Q5 − Q1 +5.83 [+0.37, +11.62]; P1 참, Spearman·seed t는 불확실.
H-A98 (round 387, CUB): reg 07eadfd8 17:08:06 (H-A97의 난이도 혼입 떼기). Result c7056883 17:10:02: D +5.00 [+1.92, +8.14]; P1 참, 부분 Spearman은 불확실.
H-A99 (round 388, Aircraft): reg 663b9ce0 17:16:29 (H-A98의 Aircraft 재현). Result 33386af7 17:18:24: teacher 확신 3분위 안 MaskedKD@29 손실의 KL 높은/낮은 반 차이는 불확실: D +3.26 [−0.19, +6.65]; P1 거짓, H-A98 재현 불명.
H-A100 (round 389, CUB): reg 59ce0719 17:25:21 (H-A96의 CUB 재현). Result 2ca0a394 17:27:56: lateroll@29 − maskedkd@29 이득의 KL Q5 − Q1 +2.78 [−1.86, +7.72] 불확실; P1 거짓.
H-A101 (round 390, cub_lt): reg 35027f40 17:35:01 (H-A100의 cub_lt tail 판). Result 6c9a5145 17:37:27: tail 이득의 maskedkd 가린 teacher KL Q5 − Q1 +5.00 [−3.12, +12.76] 불확실; P1 거짓.
H-A102 (round 391, cub_lt): reg 854769c2 17:44:23 (H-A101 다음: 같은 비용 lateroll@29 tail 이득이 student 특징(LOO NCM)에도 있는가). Result e2cbb98f 17:46:43: lateroll@29 − maskedkd@29 tail LOO-NCM 이득 0.00 [−2.33, +2.56] 불확실, logit 이득 +5.78; P1 거짓.
H-A103 (round 392, 균형 CUB): reg 5886e7c6 17:53:09. Result 339b48ad 17:54:58: logit − NCM 이득 −1.44 [−3.22, +0.22] 불확실, NCM 이득 +2.61; P1 거짓.
H-A104 (round 393, Aircraft): reg 7c682680 18:01:17 (H-A103 다음: lateroll@29 − maskedkd@29 logit 이득이 특징 LOO-NCM 이득보다 큰가). Result d6720d2f 18:03:30: logit − NCM 이득 −1.52 [−3.52, +0.38] 불확실, NCM 이득 +2.52; P1 거짓.
H-A105 (round 394, CUB): reg 474b509b 18:10:05 (KD 이득 Full − CE와 가림 손실 Full − maskedkd@29가 특징 LOO-NCM에도 보이는가). Result b4315d90 18:12:19: Full − CE 특징 NCM +1.78 [+0.39, +3.22], Full − maskedkd@29 NCM +2.83 [+1.17, +4.56]; P1·P2 참, seed t는 0 포함.
H-A106 (round 395, Aircraft): reg 8e3e0858 18:19:13 (H-A105의 Aircraft 재현). Result 4b3b5647 18:21:20: KD 이득 Full − CE 특징 NCM +2.05 [+0.62, +3.52], 가림 손실 Full − maskedkd@29 NCM +3.67 [+1.95, +5.53]; P1·P2 참, CUB와 같은 방향.
H-A107·H-A108 (round 396, CUB·Aircraft): reg 1d5d4ba3 18:28:54 (같은 비용 lateroll@29는 CE 위의 특징 NCM 이득을 지키는가, Full − lateroll 잔여 손실). Result 729a2329 18:31:46: lateroll@29 − CE 특징 NCM CUB +1.56 [−0.06, +3.28], Aircraft +0.90 [−0.76, +2.62]; Full − lateroll 둘 다 불확실; P1·P2 거짓.
H-A109·H-A110 (round 397, CUB·Aircraft): reg 04640dab 18:39:39 (가림이 잃는 특징 NCM 이득은 가린 teacher KL 높은 이미지에 몰리는가). Result 747c4462 18:43:38: 특징 NCM 손실 KL Q5 − Q1 CUB +1.39 [−4.00, +7.25], Aircraft −0.24 [−5.67, +4.95] 불확실; logit은 +5.83·+6.19 재현; P1 거짓.
H-A111·H-A112 (round 398, CUB·Aircraft): reg 5eaf6b17 18:51:17 (가림의 특징 손실은 클래스 여백 변화인가). Result ba8769b7 18:54:47: Full − maskedkd@29 특징 클래스 여백 CUB +2.93 [+2.36, +3.49], Aircraft +3.94 [+3.36, +4.47]; maskedkd − CE −1.45·−3.02 상한 < 0; P1·P2 참.
H-A113·H-A114 (round 399, CUB·Aircraft): reg ba6e92fc 19:01:52 (student 특징의 가장 가까운 다른 클래스가 teacher 2위 클래스인가, 가림이 그 전달을 잃는가). Result ec09b905 19:04:53: Full − maskedkd@29 특징 최근접 클래스 = teacher 2위 겹침 CUB +2.67 [+0.61, +4.67], Aircraft +3.52 [+1.67, +5.38]; P1 참, P2 Aircraft만 참.
H-A115·H-A116 (round 400, CUB·Aircraft): reg eb047c80 19:12:11 (같은 비용 lateroll@29는 teacher 혼동 구조의 특징 전달을 지키는가). Result 0264b038 19:15:21: Full − lateroll@29 특징 teacher 2위 겹침 CUB +1.61 [−0.17, +3.50] 불확실, Aircraft +2.19 [+0.48, +3.91]; lateroll − maskedkd 둘 다 불확실; '지킨다' 불성립.
H-A117·H-A118 (round 401, CUB·Aircraft): reg 925c9e8d 19:22:46 (가림 KD@29는 student 출력 보정 NLL·ECE를 잃는가, lateroll@29가 되돌리는가). Result e8fa6607 19:26:03: maskedkd@29 − Full NLL CUB +0.240 [+0.214, +0.267], Aircraft +0.280 [+0.251, +0.310]; ECE +12.43·+10.16 하한 > 0; P1·P2 참; lateroll이 NLL 손실 약 2/3 되돌림.
H-A119·H-A120 (round 402, CUB·Aircraft): reg 8603926e 19:33:02 (가림 KD@29의 보정 손실은 held-out 2-fold 온도 하나로 사라지는가). Result e6229471 19:36:15: 온도 보정 뒤 maskedkd@29 − Full NLL CUB +0.075 [+0.037, +0.115], Aircraft +0.142 [+0.106, +0.177]; 31%·51% 남음; 온도 ECE 차이 불확실; P1 참, P2 불확실.
H-A121·H-A122 (round 403, CUB·Aircraft): reg a67e2563 2026-11-04 19:43:45 (가림 KD의 NLL 손실은 K가 커지면 줄어드는가, 큰 K에서도 남는가). Result a181c700 19:46:55 (numbers on next entry).
H-A121·H-A122 (round 403, CUB·Aircraft): Result a181c700 2026-11-04 19:46:55: maskedkd − Full NLL은 K를 따라 줄어듦; CUB @49 +0.039 [+0.020, +0.058], Aircraft @98 +0.004 [−0.011, +0.021]; @12 − @49 두 데이터 하한 > 0; CUB P1 참, Aircraft P1 불확실, P2 참. (registration line is beyond line 200)
H-A123·H-A124 (round 404, CUB·Aircraft): reg 070e3878 19:54:39 (K=29 가림 KD의 NLL 손실은 student attention 규칙에만 있는가, rollout·v1·trustfilt·tome·random과 비교). Result 04a8dc52 19:58:36: maskedkd − rollout NLL CUB +0.123 [+0.105, +0.143], Aircraft +0.122 [+0.100, +0.144]; maskedkd − v1 +0.167·+0.185 하한 > 0; 모든 K=29 선택기 NLL > Full; P1·P2 참.
H-A125·H-A126 (round 405, CUB·Aircraft): reg 10b03845 20:05:30 (NLL 차이는 온도 보정 뒤에도 남는가). Result 72d8d1b2 20:08:55: maskedkd − rollout NLL CUB +0.053 [+0.021, +0.083], Aircraft +0.056 [+0.026, +0.086]; maskedkd − v1 +0.068·+0.096 하한 > 0; 차이의 40~50%가 남음; tome 손실은 거의 전역 온도; P1·P2 참.
H-A127·H-A128 (round 406, CUB·Aircraft): reg 08067962 20:16:34 (온도 보정 뒤 남는 K=29 선택기 차이는 비정답 클래스 분포 모양에 있는가). Result 8cbfddd6 20:20:24: 비정답 KL maskedkd − rollout CUB +0.120 [+0.093, +0.149], Aircraft +0.132 [+0.106, +0.161]; maskedkd − v1 +0.152·+0.127 하한 > 0; rollout·v1·trustfilt는 Full과 차이 불확실; tome 모양 손실 최대; P1·P2 참.
H-A129·H-A130 (round 407, CUB·Aircraft): reg 7f659384 20:27:46 (보정 뒤 maskedkd 비정답 모양 손실을 teacher 상위 5 혼동 클래스와 나머지로 연쇄 법칙 분해). Result 4d2aa515 20:31:18: 상위 5 쪽 CUB +0.076 [+0.051, +0.102], Aircraft +0.120 [+0.094, +0.147]; 나머지 +0.044·+0.011 하한 > 0; 비율 0.64·0.91 → 주로 혼동 상위 클래스; P1·P2 참.
H-A131·H-A132 (round 408, CUB·Aircraft): reg 8ab13d84 20:40:29. Result 244028ed 20:44:14: maskedkd − rollout 비정답 모양 손실과 신호 손실 Spearman CUB +0.21 [+0.13, +0.29], Aircraft +0.24 [+0.16, +0.31]; 신호 차이 +0.50·+0.48 하한 > 0; P1·P2 참.
H-A133·H-A134 (round 409, CUB·Aircraft): reg 95106a37 20:52:01 (학습 view crop+flip에서 maskedkd − rollout 비정답 모양 손실과 신호 손실 Spearman). Result 0683ee79 20:55:15: CUB +0.17 [+0.09, +0.25], Aircraft +0.26 [+0.18, +0.33]; 신호 차이 +0.28·+0.43 하한 > 0; ρ_aug − ρ_clean 불확실; P1·P2 참.
H-A135·H-A136 (round 410, CUB·Aircraft): reg 17ef32cb 21:02:38 (e25·e50 스냅샷 student가 고른 신호와 final student 비정답 모양 손실 Spearman). Result fedd1df8 21:05:44: CUB +0.22 [+0.14, +0.31], Aircraft +0.25 [+0.17, +0.32]; dG_25·dG_50 하한 > 0; ρ_mid − ρ_final 불확실; P1·P2 참.
H-A137·H-A138 (round 411, CUB·Aircraft): reg bc497bd7 21:13:13 (maskedkd 선택 점수의 e25 → final 집중도 변화와 신호 변화 Spearman). Result 1c692675 21:16:53: 집중도 CUB +0.008 [+0.006, +0.010]·Aircraft −0.010 [−0.011, −0.008] 반대 방향; 이미지별 ρ CUB +0.12, Aircraft 불확실 → 집중 기전 지지 안 됨; 가린 teacher KL 증가 +0.13·+0.17 하한 > 0, 선택 집합 Jaccard maskedkd 0.52~0.59 대 rollout 0.78~0.80.
H-A139·H-A140 (round 412, CUB·Aircraft): reg 3a164e75 21:24:15 (maskedkd 선택 집합 e25 → final churn과 신호 변화 Spearman·부분 Spearman). Result ba04a45f 21:27:26: Spearman CUB +0.12 [+0.04, +0.20]·Aircraft +0.10 [+0.02, +0.17], 부분 Spearman +0.11·+0.13 하한 > 0; rollout 불확실; 같은 방향, 약함.
H-A141·H-A142 (round 413, CUB·Aircraft): reg 37134488 21:35:05. Result d088634a 21:38:38: 버린 − 넣은 patch teacher rollout 순위 차이 CUB +0.040 [+0.027, +0.052]·Aircraft +0.099 [+0.084, +0.113]; Spearman(d, 신호 KL 변화) +0.28·+0.26 하한 > 0; rollout 불확실; 같은 방향.
H-A143·H-A144 (round 414, CUB·Aircraft): reg dc0d8f99 21:46:25 (학습 view crop+flip에서 maskedkd e25 → final 버린 − 넣은 patch의 teacher rollout 순위 차이와 신호 변화 Spearman). Result c9512de5 21:50:37: CUB +0.011 [+0.001, +0.022]·Aircraft +0.086 [+0.074, +0.098]; Spearman +0.30·+0.30 하한 > 0; rollout 불확실; 두 데이터 같은 방향.
H-A145·H-A146 (round 415, cub_lt·Aircraft): reg 754982bc 21:59:01 (maskedkd − teacher_topk 짝에서 student 비정답 모양 손실과 가린 teacher 신호 손실의 이미지별 Spearman). Result 3e8e71a1 22:02:56: Spearman(dS, dG) cub_lt +0.14 [+0.06, +0.22]·Aircraft +0.20 [+0.13, +0.27] 하한 > 0; 신호 차이 dG는 갈림 −0.195·+0.196; 두 데이터 모두 student rollout 집합이 teacher top-29보다 가린 teacher 신호를 더 지킴.
H-A147·H-A148 (round 416, cub_lt·Aircraft): reg 8f1dac5d 22:10:54 (teacher 자기 rollout 상위 29개가 student rollout 집합보다 공간적으로 뭉쳐 있는가 + Spearman). Result 8dcba305 22:14:08: dSpread cub_lt −1.70·Aircraft −0.81 상한 < 0 (teacher가 더 흩어져 있음); Spearman(dSpread, dG) −0.14·−0.09 → 흩어진 이미지일수록 신호 손실 큼; 뭉침 예측과 반대, 두 데이터 같은 방향.
H-A149·H-A150 (round 417, cub_lt·Aircraft): reg 034abdd3 22:21:12 (teacher 집합에만 있는 patch가 teacher 고노름 sink인가, 집합 차이의 spread 통제 부분 Spearman). Result 48ed6055 22:24:21: sink 비율 차 cub_lt −0.015 CI ∋ 0, Aircraft −0.040 상한 < 0 → sink 기전 지지 안 됨; 부분 Spearman(1 − J, dG | dSpread) +0.28·+0.11 하한 > 0 → 집합 차이 연결은 spread 통제 뒤에도 남음.
H-A151·H-A152 (round 418, cub_lt·Aircraft): reg 6e61024e 22:32:00 (teacher 집합에만 있는 patch를 교집합에 하나씩 더할 때 student 집합 patch보다 신호를 덜 되돌리는가, 이미지 단위 Spearman). Result 388f8056 22:35:02: dM cub_lt +0.048·Aircraft +0.042 하한 > 0; Spearman(dM, dG) +0.55·+0.65 → 집합 손실은 patch 수준, 대략 몫의 합; 차이 집합 안 rollout 점수는 patch 가치와 무관.
H-A153·H-A154 (round 419, cub_lt·Aircraft): reg c54ee347 22:43:23 (T29/R29 차이 patch 하나의 가치가 teacher 특징 새로움 nov_T 또는 교집합 4-인접 adj와 연결되는가). Result 582bfb9c 22:46:50: nov_T: cub_lt −0.029 상한 < 0, Aircraft −0.021 CI ∋ 0; 4-인접: −0.032·−0.045 상한 < 0 → 붙은 patch가 조금 더 되돌림, 두 데이터 같은 방향, |ρ| < 0.06로 매우 약함.
H-A155·H-A156 (round 420, cub_lt·Aircraft): reg 31c141a4 22:54:20 (T29/R29 신호 손실 차이 dG가 이미지 단위로 teacher 확신 conf_T 또는 teacher rollout 지도 평평함 mass_T와 연결되는가). Result fbd1d4ad 22:57:59: dG와 teacher 확신: cub_lt −0.016·Aircraft −0.043 CI ∋ 0; mass_T: −0.175·−0.083 상한 < 0 → 지도가 평평한 이미지에서 teacher 자기 top-29가 더 잃음, 두 데이터 같은 방향, |ρ| ≤ 0.18.
H-A157 (round 421, Aircraft): reg f689c6e3 23:06:44 (final K=29 7 arm·21 run에서 자기 규칙 가린 teacher 충실도가 run 정확도 순위를 따르는가). Result 7abc74b4 23:08:50: 21 run: Spearman −0.739 p 0.0001, arm −0.893 p 0.0066, random 빼도 −0.624 → 충실도가 정확도 순위를 따름, 상위 넷 차이는 seed 잡음 수준.
H-A158 (round 422, CUB): reg 17f95da0 23:16:08 (final K=29 6 arm·18 run에서 자기 규칙 가린 teacher 충실도가 run 정확도 순위를 따르는가). Result 1fb2b8bb 23:18:39: 18 run: KL ↔ run 정확도 Spearman −0.734 p 0.0006, arm −0.886 p 0.019, random 빼도 −0.539 → Aircraft와 같은 방향; trustfilt는 KL 높은데 정확도 상위로 순서를 어김.
H-A159 (round 423, CUB·Aircraft): reg 8ee9bec5 23:27:37 (teacher 영역 필터가 더하는 가린 teacher KL이 온도 하나로 설명되는가). Result 18d35f56 23:31:17: 온도 보정 뒤에도 남는다: trustfilt − lateroll KL_cal CUB +0.519 [+0.440, +0.598], Aircraft +0.237 [+0.198, +0.275], 원 차이의 99%·95% → 모양 손실; CUB 순서 어김은 온도로 설명되지 않음.
H-A160 (round 424, CUB·Aircraft): reg 35c67fc8 23:38:47 (teacher 영역 필터의 가린 teacher 추가 KL을 TCKD·NCKD로: K=29 lateroll·trustfilt·rollout·maskedkd 12 run씩). Result 6dc97cf2 23:42:29: 추가 KL의 78%·71%는 정답 확률 손실: trustfilt − lateroll TCKD CUB +0.411 [+0.353, +0.470], Aircraft +0.176 [+0.161, +0.191], wNCKD +0.115·+0.073; CUB 가린 teacher 정확도 −11.7%p인데 run 정확도는 rollout보다 높음.
H-A161 (round 425, CUB·Aircraft): reg f36e006a 2026-11-04 23:50:24 (필터가 가린 teacher를 틀리게 만든 이미지에서 trustfilt student도 더 틀리는가: K=29 lateroll·trustfilt 6 run씩). Result 3c668ba5 23:53:43: 불확실: C CUB +1.44 [−2.04, +5.10]%p, Aircraft +3.18 [−0.40, +6.84]%p; 가린 teacher 오답 시 student 오답 확률은 trustfilt가 더 낮음.
H-A162 (round 426, CUB·Aircraft): reg aa2a8d21 2026-11-05 00:00:51 (MaskedKD 규칙이 가린 teacher를 틀리게 만든 이미지에서 maskedkd student도 더 틀리는가: K=29 lateroll·maskedkd 6 run씩). Result 156719e4 00:04:20: 불확실: C CUB +1.80 [−1.03, +4.80]%p, Aircraft +1.95 [−0.96, +4.89]%p; 약한 이미지 단위 연결은 필터 특유가 아님.
H-A163 (round 427, cub_lt): reg 0556fa42 00:13:52 (tail에서 MaskedKD 규칙이 가린 teacher를 틀리게 만든 이미지에서 maskedkd student도 더 틀리는가: lateroll·maskedkd K=29 6 run). Result b7b657ce 00:16:35: tail C +11.38 [+5.43, +18.04]%p → maskedkd student가 더 틀림; head는 불확실 +0.53 [−3.67, +4.50].
H-A164 (round 428, cub_lt): reg 4430b40d 00:24:03 (tail에서 teacher 영역 필터가 가린 teacher를 틀리게 만든 이미지에서 trustfilt student도 더 틀리는가: lateroll·trustfilt K=29 6 run). Result dfd8f2bd 00:26:27: tail C +0.04 [−5.63, +5.49]%p 불확실; H-A163의 tail 연결은 maskedkd 짝 특유로 보임.
H-A165 (round 429, cub_lt): reg b2a6d388 00:34:08 (공통 원인 읽기 시험: tail에서 maskedkd_frozen final student의 자기 attention 마스크로도 이미지 단위 연결이 보이는가: lateroll·frozen·maskedkd K=29 9 run). Result 93db9e89 00:36:43: C +3.95 [−2.46, +10.31]%p 불확실; maskedkd 짝 +11.38 재현, 차이 +7.44 [+0.28, +15.06] 기록 → 공통 원인 읽기는 지지 못함.
H-A166 (round 430, cub_lt): reg 58b64cee 00:43:53 (tail에서 online maskedkd의 이미지 단위 연결이 e25 스냅샷보다 final에서 큰가: lateroll·frozen·maskedkd K=29 9 run × e25·final). Result b61fbd22 00:46:35: 불확실: +7.65 [−0.51, +15.82]%p; e25 tail 정확도 12~19%로 바닥 효과; online − frozen 간격 변화 +11.80 [+2.94, +20.88] 기록.
H-A167 (round 431, cub_lt): reg 76d2dba6 00:53:09 (H-A166의 e50 판: e25 바닥 효과를 피해 tail 이미지 단위 연결이 e50 → final에서 커지는가, 결과 뒤 epoch 변경이라 별도 기록). Result 46619c4b 00:57:01: e50 → final 증가는 불확실: +7.68 [−1.14, +16.79]%p; e50 tail 정확도 31~42%로 바닥 아님; 간격 변화 +10.82 [+1.63, +20.24] 기록; "H-A163~167 줄기 닫음". NOTE: post-hoc epoch change flagged by agent itself ("결과 뒤 epoch 변경이라 별도 기록").
H-A168 (round 432, Waterbirds): reg d0947b0b 01:04:37 (H-A163의 Waterbirds 판: MaskedKD 규칙이 가린 teacher를 틀리게 만든 val group 2 이미지에서 maskedkd student도 더 틀리는가: lateroll·maskedkd K=29 6 run). Result 3daeb36c 01:07:05: 연결은 불확실: C +10.67 [−1.40, +23.65]%p; group 2 손실은 G0 어려운 이미지에도 퍼짐; group 3 +7.14 [+1.67, +13.93] 기록.
H-A169 (round 433, Waterbirds): reg e342abbc 01:13:59 (H-A164의 Waterbirds 판: teacher 영역 필터가 가린 teacher를 틀리게 만든 val group 2 이미지에서 trustfilt student도 더 틀리는가: lateroll·trustfilt K=29 6 run). Result e2c3b5fd 01:16:25: 연결은 불확실: C −0.46 [−11.47, +9.64]%p; student 이득은 무리 전체에 퍼짐; "H-A168·169 줄기 닫음".
H-A170 (round 434, Waterbirds): reg 1d9c1e07 01:24:22 (H-A157·158의 Waterbirds 판: final K=29 6 arm·18 run에서 가린 teacher 충실도 KL이 run WGA·정확도 순위를 따르는가, random 없음). Result d62f5d01 01:26:22: 전체 KL과 WGA 순위의 연결은 불확실 ρ +0.135; 정확도 순위는 따름 ρ −0.474 p 0.027, maskedkd를 빼면 불확실; group 2 KL–WGA −0.525 기록; trustfilt는 전체 KL은 maskedkd 수준, group 2 KL은 가장 낮음.
H-A171 (round 435, cub_lt): reg cef045f6 01:33:38 (H-A157·158·170의 cub_lt 판: final K=29 6 arm·18 run에서 가린 teacher KL이 run 정확도·tail 정확도 순위를 따르는가). Result d4b46635 01:35:41: 가린 teacher KL이 run 정확도 ρ −0.558 p 0.009·tail ρ −0.618 p 0.004 순위를 따름, maskedkd를 빼도 남음; trustfilt는 KL이 maskedkd 수준인데 정확도 +2.3. Follow-up 01cacf08 01:35:48: PROGRESS에 H-A171 등록 커밋 id 기입 (bookkeeping fix).
H-A172 (round 436, cub_lt): reg df4458ed 01:42:44 (H-A171 후속: trustfilt 평균 KL = maskedkd인데 정확도 +2.3인 어긋남이 이미지별 KL 분포 모양(중앙값·꼬리) 차이인가). Result 09f03e01 01:44:40: 중앙값 KL −0.123 [−0.410, +0.164] 불확실 → 분포 모양으로 어긋남 설명 못함; 중앙값 KL–run 정확도 ρ −0.690 p 0.001, 평균판보다 강함.
H-A173 (round 437, cub_lt): reg 81ab404a 01:51:54 (H-A171·172 후속: trustfilt clean KL = maskedkd 어긋남이 시야 탓인가 — crop+flip 학습 시야 KL). Result d669b806 01:54:04: trustfilt − maskedkd KL −0.187 [−0.375, +0.001] 불확실 → 시야로 어긋남 설명 못함; 시야 KL–run 정확도 ρ −0.721 p 0.0005, clean판보다 강함.
H-A174 (round 438, cub_lt): reg 629db836 02:01:19 (H-A171~173 후속: trustfilt = maskedkd KL이 다른 성분(TCKD·wNCKD)으로 이루어졌는가, H-A160의 cub_lt 판). Result e992e162 02:03:25: TCKD −0.002 [−0.146, +0.142]·wNCKD −0.003 [−0.014, +0.008] 불확실 → 성분으로 어긋남 설명 못함; tail에서는 trustfilt가 더 멂; "H-A171~174 줄기 닫음" (line closed).
H-A175 (round 439, cub_lt): reg 5b11e362 02:10:50 (H-A174 후속: K=29 trustfilt·maskedkd 자기 규칙 가린 teacher KL을 e25·e50 스냅샷 student로). Result f59884c3 02:13:31: trustfilt − maskedkd KL e25 +0.060 [−0.066, +0.187]·e50 +0.107 [−0.004, +0.219] 불확실 → 학습 시점으로 어긋남 설명 못함; tail KL은 학습 내내 trustfilt가 더 멂; 정확도 간격은 e25에 이미 +2.0.
H-A176 (round 440, cub_lt): reg 328a580a 02:20:29 (H-A171~175 후속, 결과 쪽: K=29 trustfilt student가 같은 seed maskedkd student보다 full teacher에 더 가까운가 — KL·TCKD/wNCKD·top-1 일치, tail). Result 833c9cee 02:22:27: trustfilt − maskedkd student KL −0.074 [−0.099, −0.049]·tail −0.064 [−0.120, −0.007] → 신호는 같았지만 trustfilt student가 teacher에 더 가깝다, 주로 TCKD라 정확도 우위의 재진술에 가까움; lateroll·v1 student는 full만큼 가깝다.
H-A177 (round 441, Aircraft): reg b4a084b7 02:29:37 (H-A176 순환성 대조: K=29 정확도가 같은 trustfilt·maskedkd student의 full teacher 근접도 — KL·wNCKD). Result 078bbae4 02:32:07: 정확도 같음 +0.29 [−1.87, +2.44]: trustfilt − maskedkd student KL −0.144 [−0.196, −0.093]·wNCKD −0.043 [−0.061, −0.025] → 정확도가 같아도 trustfilt student가 teacher에 더 가깝다, H-A176은 재진술만은 아님; maskedkd student는 CE보다도 멂.
H-A178 (round 442, Waterbirds): reg b078a95e 02:40:11 (H-A176·177의 Waterbirds 판: K=29 최악 그룹에서 trustfilt student가 Full KD student보다 full teacher에 더 가까운가 — group 2 KL). Result 9450f260 02:43:18: group 2 trustfilt − full student KL +0.036 [+0.029, +0.043] → WGA가 높은 trustfilt student가 최악 그룹에서 teacher에서 더 멀다, teacher 오답 추종 70.0 대 full 79.3; trustfilt − maskedkd −0.157은 재진술.
H-A179 (round 443, Waterbirds): reg 7dc8eb52 02:50:25 (H-A178 신호 쪽 후속: K=29 trustfilt 가린 teacher가 full teacher 오답에서 lateroll보다 더 자주 벗어나는가 — 구제·해침). Result 28424db4 02:52:31: trustfilt − lateroll 구제 +5.9 [−3.7, +15.5] 불확실, 해침 +9.08 [+8.74, +9.42] → 선택적 교정 근거 없음; 오답 이미지 p(y) +0.057.
H-A180 (round 444, Caltech-256 FIRST analysis): reg 227086cd 02:59:39 (Caltech-256 첫 분석: K=29 lateroll·trustfilt 가린 teacher가 MaskedKD보다 full teacher에 가까운가, 고정 seed 1 student). Result 16cf8a57 03:02:14: lateroll − maskedkd −1.14 [−1.24, −1.05], trustfilt − maskedkd −0.45 [−0.55, −0.34] → 1단계와 같은 방향; K=98에서 −0.047로 작아짐.
H-A181 (round 445, Caltech-256): reg b1744559 03:09:34 (H-A180 학습 시야 판: crop+flip 시야에서 K=29 lateroll·trustfilt 가린 teacher가 MaskedKD보다 full teacher에 가까운가). Result 2ac74c9d 03:13:05: lateroll − maskedkd −1.01 [−1.08, −0.95], trustfilt − maskedkd −0.56 [−0.64, −0.48] → 학습 시야에서도 H-A180과 같은 방향; teacher_topk − maskedkd는 aug에서 −0.16으로 부호 바뀜.
H-A182 (round 446, Caltech-256): reg a51aac5c 03:20:16 (가린 teacher 충실도 예산 곡선: K=12·49 lateroll − maskedkd KL, K=29 random − maskedkd). Result ce2f7be5 03:22:45: lateroll − maskedkd K=12 −0.50 [−0.60, −0.42], K=49 −0.49 [−0.55, −0.43] → 간격은 K=29(−1.14)에서 가장 큼; random − maskedkd K=29 −0.09 [−0.19, +0.01] 불확실.
H-A183 (round 447, Caltech-256): reg 42f9cea2 03:29:43 (MaskedKD@98 가린 teacher 이미지별 충실도 vs maskedkd98 − full student teacher KL 간격, CE 난이도 대조). Result 4f1d67c4 03:31:44: Spearman +0.071 [+0.027, +0.111]; CE 난이도 대조를 빼면 −0.032 [−0.079, +0.013] → 난이도와 구분되지 않음.
H-A184 (round 448, Caltech-256): reg ef98411f 03:38:41 (K=29 lateroll − maskedkd 가린 teacher KL의 TCKD·wNCKD 분해). Result 541e6144 03:41:11: KL −1.14 중 TCKD −1.09 [−1.18, −1.00], wNCKD −0.05 [−0.07, −0.03] → 간격의 96%가 정답 확률 손실.
H-A185 (round 449, Caltech-256): reg ed12bd45 03:48:41 (K=29 lateroll − maskedkd 가린 teacher KL 간격의 학습 스냅샷 e5·e10·final 판). Result f2057600 03:51:10: 간격 e5 −1.44 [−1.53, −1.35] → 학습 초기에도 있음; final − e5 +0.29 [+0.20, +0.38] → full student에서는 줄어듦, maskedkd98 student에서는 −0.10으로 조금 커짐.
H-A186 (round 450, Caltech-256): reg ffd01522 03:58:58 (K=29 MaskedKD sink 토큰 비율과 sink 제외 closure). Result a1b3d8ae 04:01:39: MaskedKD top-29 중 sink 비율 − lateroll +0.369 [+0.360, +0.377]; sink 제외 closure 0.652 [0.594, 0.711] → sink가 간격의 절반 이상을 설명, CUB H-C10과 같음. (references H-C10 on CUB)
H-A187 (round 451, Caltech-256): reg 67299d7b 04:09:20 (K=29 lateroll 대 center@29 가린 teacher KL, 가운데 쏠림). Result e93e2d20 04:11:41: lateroll − center@29 가린 teacher KL +0.138 [+0.037, +0.234] → 고정 위치 사전이 더 보존한다; lateroll − maskedkd 가운데 비율 +0.060 → 간격은 가운데 쏠림이 아니라 주로 sink 회피.
H-A188 (round 452, Caltech-256): reg 806aa0f4 04:18:50 (crop+flip 시야 K=29 lateroll 대 center@29 가린 teacher KL). Result 454e7654 04:21:54: lateroll − center@29 가린 teacher KL −0.281 [−0.367, −0.193] → 학습 시야에서는 lateroll이 위치 사전보다 더 보존; clean→crop 간격 변화 −0.419.
H-A189 (round 453, Caltech-256): reg 9a01d703 04:28:54 (crop+flip 시야 K=29 MaskedKD sink 비율과 sink 제외 closure). Result 5f8dd29d 04:31:06: MaskedKD − lateroll sink 비율 +0.359 [+0.352, +0.365]; sink 제외 closure 0.547 [0.501, 0.596] → 학습 시야에서도 절반 이상, clean보다 −0.104 작음.
H-A190 (round 454, Caltech-256): reg d190d21b 04:38:25 (crop+flip 시야 K=29 sink 제외 뒤 남은 간격: 블록 6–11 평균 vs rollout 곱). Result 370d9791 04:42:33: avgnosink − nosink −0.245 [−0.290, −0.198]; 남은 간격 closure 0.533 [0.452, 0.614] → 간격 몫 sink 0.55·깊이 평균 0.24·rollout 곱 0.21.
H-A191 (round 455, Caltech-256): reg 3985529d 04:50:08 (crop+flip 시야 K=29 rollout 잔차 항등 vs 순수 곱, 깊이 평균 sink 제외). Result 76f40630 04:53:15: K=29 rawprod − lateroll +0.155 [+0.117, +0.194] → 곱 몫은 대부분 잔차 항등; avgall − avgnosink +0.014 [−0.027, +0.058] 불확실.
H-A192 (round 456, Caltech-256): reg f145394f 05:00:40 (crop+flip 시야 MaskedKD 규칙이 lateroll@29 충실도를 맞추는 teacher 토큰 예산). Result e43c844c 05:04:42: maskedkd@49 − lateroll@29 KL −0.774 [−0.833, −0.714] → MaskedKD 규칙은 약 38.9개(1.34배)면 lateroll@29 충실도에 닿는다; nosink 34.3개.
H-A193 (round 457, Caltech-256): reg 93fde47a 05:12:21 (crop+flip 시야, 같은 평균 teacher 토큰 수에서 rollout 질량 문턱 배분 대 고정 K 대 섞은 배분). Result a3d2aa06 05:22:08: M=29 rollout 질량 문턱 배분 − 고정 K KL +0.008 [−0.034, +0.049] 불확실; mass − shuffle −0.119 [−0.166, −0.067] → 이미지별 정보는 있으나 볼록성 손해와 상쇄.
H-A194 (round 458, Caltech-256): reg b3280efb 05:29:33 (crop+flip 시야, 질량 문턱 토큰 수를 고정 K 쪽으로 절반 수축한 배분 대 고정 K 대 수축 없는 배분). Submitted d2447846 05:40:14 (analysis_caltech_mass_shrink_1105_052938_a01c) — note: analysis run submitted as a job. Result c351f8a2 05:57:10 (round 459): λ=0.5 수축 질량 배분 − 고정 K KL −0.033 [−0.057, −0.008], − 수축 없음 −0.041 [−0.067, −0.012].
H-A195 (round 459, CUB 재현 of H-A194): reg in c351f8a2 05:57:10. Result 0450c85c 06:04:00: λ=0.5 수축 질량 배분 − 고정 K KL −0.007 [−0.040, +0.029] 불확실 → 재현 확인 안 됨; − 수축 없음 −0.131 [−0.177, −0.089].
H-A196 (round 460, CUB 재현): reg 02fe4393 06:10:58 (MaskedKD 규칙이 lateroll@29 충실도를 맞추는 teacher 토큰 예산). Result fad01461 06:13:46: maskedkd@49 − lateroll@29 KL −0.172 [−0.237, −0.106] → iso-KL 예산 44.5개(1.54배), Caltech 1.34배보다 큼.
H-A197 (round 461, Aircraft 재현): reg a4d38dd8 06:20:27 (iso-KL teacher 토큰 예산 + 학습 정확도 대조 기록). Result ac81858a 06:22:52: maskedkd@49 − lateroll@29 KL −0.064 [−0.149, +0.024] 불확실, iso-KL 예산 47.5개(1.64배); maskedkd@69 −0.622.
H-A198 (round 462, Waterbirds): reg e767f6da 06:30:28 (MaskedKD 규칙의 iso-KL teacher 토큰 예산 그룹 차이, 소수 − 다수 같은 클래스). Amendment f6e0ac21 06:32:34: 기록 항목 수정 (api.runs()에 그룹별 정확도 없음 → val_acc·WGA 짝 차이), 판정 그대로. Result bf63766d 06:34:37: 소수 − 다수 그룹 물새 +16.7 [+4.5, +45.9], 육지새 +11.7 [+6.7, +16.6] → 소수 그룹에서 토큰이 더 든다.
H-A199 (round 463, cub_lt): reg 5bda0ee9 06:41:56 (MaskedKD 규칙 iso-KL teacher 토큰 예산 tail − head). Result 5004fe98 06:43:46: iso-KL 예산 tail − head −1.56 [−4.96, +2.35] → 차이는 불확실, H-A198 그룹 차이는 꼬리로 옮겨지지 않음.
H-A200 (round 464, Waterbirds): reg d2eabdb7 06:51:55 (육지새 소수 그룹 iso-KL 예산 간격의 e25→final 변화, maskedkd@29 대 full student). Result 72e42a3e 06:56:11: final − e25, maskedkd@29 −5.07 [−10.53, +0.71], full −2.14 [−7.96, +3.01] → 둘 다 변화는 불확실, 붕괴는 e25 전에 이미 있음.
H-A201 (round 465, Waterbirds): reg 250ccaf6 07:04:54 (그룹 2 iso-KL 예산 online maskedkd@29 대 frozen, final·e25). Result 359e411f 07:11:49: 그룹 2 iso-KL 예산 online − frozen final +5.82 [−1.75, +12.97], e25 +4.33 [−4.81, +17.93] → 차이는 불확실, 같은 K 절대 KL은 online이 높음.
H-A202 (round 466, CUB): reg 134a06d2 07:20:24 (teacher 쪽 rollout 점수의 iso-KL 여유, tview@20·tcache@29 대 lateroll@29). Result 20500078 07:23:07: tview@20 − lateroll@29 KL +1.84 [+1.70, +1.97], tcache@29 − lateroll@29 +0.79 [+0.68, +0.91] → teacher 전 블록 rollout은 상한이 아니다, iso 예산 tview 47.2·tcache 46.1·maskedkd 44.5.
H-A203 (round 467, CUB): reg b3c682a0 07:30:32 (teacher 블록 6–11 rollout·마지막 블록 attention 대 student lateroll@29, 블록 범위 대 점수 출처). Result 33730a77 07:32:45: tlate@29 − lateroll@29 KL +0.099 [+0.053, +0.150], tlate@29 − tview@29 −0.862 [−0.972, −0.749] → teacher rollout 열세의 약 90%는 블록 범위, iso 예산 tlate 31.5·tlast 41.0.
H-A204 (round 468, CUB): reg 065613b3 2026-11-05 07:39:52 UTC (CE student 대 full KD student의 lateroll, teacher tlate 대비 — student 점수 우위가 KD 학습 덕인가). Result c79100ba 07:42:00: lateroll@29 ce − full KL +0.004 [−0.032, +0.041], ce lateroll@29 − teacher tlate@29 −0.096 [−0.148, −0.045] → lateroll 충실도는 KD 학습과 거의 무관, iso 예산 ce 29.1·e25 30.7·tlate 31.6. (LAST hypothesis of loop)

Referenced-only id: H-C10 — mentioned in a1b3d8ae (H-A186 result, 2026-11-05 04:01:39): "sink가 간격의 절반 이상을 설명, CUB H-C10과 같음". No H-C result commit in lines 1-629.
Ids NOT present in range: H-A21, H-A22, H-A23 (gap between H-A20 and H-A24); everything H-A24..H-A204 appears.

Method/version names appearing with results (cross-index):
- lateroll@29: H-A20 (Aircraft, → CUB 특화), H-A57 (Waterbirds, v0 − lateroll +8.77 / K=12 +17.04), H-A67 (cub_lt v0 − lateroll tail −2.44 불확실; lateroll − maskedkd +5.78), H-A68 (WB s4-6 v0 − lateroll +7.76), H-A100–H-A104, H-A107/108, H-A115/116, H-A117/118 (lateroll이 NLL 손실 약 2/3 되돌림), H-A180–H-A204 (Caltech/CUB/Aircraft iso-KL budget analyses).
- rollout: H-A24 (Aircraft K=49), H-A123–H-A134 comparisons.
- trustfilt (teacher 영역 필터): H-A25 (vs rollout −0.86, vs maskedkd +0.29 불확실), H-A26, H-A59, H-A60, H-A157–H-A179.
- trustfilt_attn / trustfilt_pure (v0 ablations; human e002d100): H-A60 (attn − v0 WGA −3.51; pure − v0 −4.76), H-A69 (cub_lt attn − v0 tail −0.11), H-A70 (cub_lt pure − v0 tail −5.11).
- TrustMask v1 (trustmask_v1 / v1): H-A28 (v1 잠정 기준), H-A29 (v1@12, CE 아래), H-A30 (CUB v1@29 +1.06 → 채택 아님), gate 1 (P1 v1−teacher_topk −2.01 → 노벨티 없음).
- TrustMask v2 / v2r / rand_alloc: H-A31 (never judged; Aircraft v2@29 s1·s2 66.00, 67.71).
- v1m, v1@20, v1s: H-A34/35/36 (submitted, withdrawn by pause).
- v0 (candidate after gate 1): v0@29 WGA 72.68 (86c45ac1), v0@12 WGA 63.41 (19e94680), H-A59 (v0 − teacher_topk +6.01 불성립), H-A60, H-A61, H-A67–H-A71, H-A88–H-A92.
- teacher_topk: H-A25, gate 1, teacher_topk@12 WGA 57.64 (3cb4b3f2), H-A59.
- tome / ToMe: Aircraft ToMe@12 s3 65.86 (3-seed 65.43) 6b80fff8; WB tome@29 (v0 − tome WGA +21.30) 906e98d9; gate 2 added tome.
- maskedkd_frozen: gate 3 (online − frozen −22.81), H-A66 (cub_lt maskedkd − frozen tail +2.22 불성립 → 물려받음), H-A165, H-A201.
- ent_weight: H-A28 (run alongside v1).

##### 2. DATASET / SETTING CHANGES visible in subjects

- 2026-11-03 06:54 UTC (15:54 KST) a5e2e919 [human]: Stage 2 admits agent methods on the KD-over-CE gate; audit bundle limits raised. -> 1a56e6cc (06:59) H-A20 재제출 "a5e2e91 관문 수정 뒤".
- 2026-11-03 07:41 UTC (16:41 KST) f4ef803d [human]: TrustMask direction: stage-2 explore mode on Aircraft (labelled stage2_explore), all 4 GPU slots.
- 16:46 KST a8c6fe33 [human]: prior art for TrustMask (LeaF NeurIPS 2025, MaskedKD curriculum claim, token-pruned pose distillation). e79420c3 (07:49 UTC) "노벨티 표 (TrustMask)".
- 17:13 KST 3b236f94 / 17:17 KST 82d1a6a9 [human]: TrustMask verdict against MaskedKD; iterate versions, keep a version table. Agent version tables: 9c9677a2 ("TrustMask 버전 표"), 393e1a15 ("버전 표").
- 17:52 KST 2756ce14 [human]: TrustMask must generalize (beat MaskedKD on both Aircraft and CUB). 18:25 KST ebb41bdf: Feedback.teacher_ok; per-image graded token counts -> H-A31 (v2), H-A32.
- 20:15 KST 4d73898b [human]: no Waterbirds-specific designs; TrustMask decisions on Aircraft and CUB only.
- 20:20 KST 43870f96 [human]: Caltech-256 as held-out check (final-only, frozen candidates); 11/4 deadline plan (freeze by 11:00-12:00, held-out results before 16:00 KST). Agent: fadd7be6 (11:49 UTC) H-A33 freeze + Caltech-256 판정 규칙; 56b5461b "QUEUE 20:50 반영"; d8a30c1e (12:30 UTC) "stage2: caltech256 teacher and student lr"; Caltech gate records CE s1 457a5708, Full s1 eb054fdb, MaskedKD@98 0de15e58.
- 23:11 KST d8680df3 [human]: Retire Waterbirds (config.RETIRED). 23:13 KST b0e849b4: three pre-freeze experiments. 23:25 KST 225fd25d: Pause — drop pending jobs, no new submissions, withdraw the 23:15 experiments, hold the freeze and Caltech.
- Pause period: rounds 265-276 (14:41-16:27 UTC Nov 3), see section 3.
- 2026-11-04 01:32 KST (16:32 UTC Nov 3) f633170f [human]: New frame: three gates (teacher-select vs student-select+trust on Waterbirds WGA, frozen-selector loop test, CUB long-tail); cub_lt dataset sharing the CUB teacher; frozen MaskedKD selector; Waterbirds back as the analysis bed. -> 12c80697 (17:08 UTC) gates H-A37/38/39 registered; c2f5ef14 (17:12) "일시 정지 해제".
- cub_lt preparation: c2f5ef14 "게이트 2는 cub_lt 준비 권한 거부로 대기"; 1a00f982 "cub_lt 준비 2회 거부 → STUCK"; 3d08f22e [human, 08:37 KST Nov 4] "gate 2 now (cub_lt prepared) with v0 and ToMe added; v0 is the candidate after gate 1; Waterbirds ToMe seeds 2-3".
- 08:59 KST Nov 4 0a4ef071 [human]: CelebA as a second spurious-correlation dataset (HF parquet mirror, official partition, 12% train, group-capped val/test); non-strict held-out datasets take any method; BOOT_WHEN_IDLE datasets only with empty queue. 09:02 KST e002d100: v0 ablation selectors trustfilt_attn / trustfilt_pure. 09:03 732fa500, 09:04 08a1945e (lateroll on Waterbirds before CelebA), 09:07 f4efa3d9 (CelebA before the Waterbirds lateroll runs).
- CelebA: 352f6d69 (00:12 UTC Nov 4) "CelebA 준비 실패 기록"; 906e98d9 (round 306) "QUEUE 09:15 반영 — H-A57 ... pending 6개 철회(CelebA 먼저)"; 9ffddef0 H-A58 CelebA 사전 등록(37 job, 제출 전); 2e564a2f (02:50 UTC) "CelebA boot STOPPED → H-A57 Waterbirds lateroll 6 job 제출". CelebA never produced results in range.
- Training jobs stop after H-A70 (result 6a11ca0b 12:21 UTC Nov 4). From round 360 (H-A71, 12:58 UTC Nov 4) to round 468, every round is a post-hoc analysis ("분석 스크립트"), ~10 min cadence; only exception H-A194 analysis submitted as a job (d2447846).
- Dataset sequence of analyses: Waterbirds/cub_lt/Aircraft (H-A41–H-A92), Aircraft/CUB/cub_lt (H-A93–H-A177), Waterbirds (H-A178–179), Caltech-256 begins with H-A180 (227086cd 2026-11-05 02:59 "Caltech-256 첫 분석") through H-A194; CUB/Aircraft 재현 H-A195–197; Waterbirds/cub_lt H-A198–201; CUB H-A202–204.
- 2026-11-05 16:43 KST 070ba8ae [human]: close the research loop (END_DATE 2026-11-05), no new jobs, write closing summary. Last agent commits c79100ba (07:42:00 UTC) / f4306855 (07:42:16 UTC) — ~1 min before the closing commit.

##### 3. INFRA problems visible in subjects

- 2026-11-03 05:20:19 -> 06:26:34 UTC: 1.10 h with no commits (28cf107f -> f18de172), the largest gap in range.
- a5e2e919 [human, 06:54 UTC Nov 3]: gate fix "Stage 2 admits agent methods on the KD-over-CE gate"; "audit bundle limits raised so nothing is cut (309k of 400k on the last request)". 1a56e6cc: H-A20 had to be re-submitted after this gate fix (implies earlier submission was blocked by the gate).
- Pause / GPU idle: human 225fd25d (14:25 UTC Nov 3) pause. Agent rounds 268-276 (00b86714 15:40, fc02826e, a3d596ea, 4a44b67e, b5a06076, 84842398, 057cd367, 87b2a62e, 06930c18 16:27) all "일시 정지 유지 (새 사람 지시 없음, GPU 유휴 지시와 충돌 → QUEUE 우선)"; also 6b80fff8 (265), 4a9f8647 (266), 18523027 (267) "일시 정지 유지". GPU idle ~14:27 -> 17:12 UTC Nov 3 (resumed c2f5ef14 "일시 정지 해제").
- Agent submitted 24 jobs (76e1f93d 14:27:36 UTC) ~2.5 min after human pause commit (225fd25d 14:25:10 UTC) — possible race / un-pulled pause.
- cub_lt prepare permission denied twice (c2f5ef14 17:12, 1a00f982 17:44 "cub_lt 준비 2회 거부 → STUCK"), STUCK kept in 3b6d0afe, 75de2cdf; resolved by human 3d08f22e ("cub_lt prepared", 08:37 KST Nov 4).
- Rebase/pull: human 2d9fdc9c (08:46 KST Nov 4 = 23:46 UTC Nov 3) "loop: abort a stuck rebase before pulling; on a failed rebase pull, keep local commits on a rescue branch and merge preferring origin". Coincides with autosave counter reset (round 54 autosave 2881e97c 23:50 UTC -> round 1 autosave d8ee7f76 00:13 UTC Nov 4) — likely loop restart.
- Audit bundle fix: human 064cef40 (08:38 KST Nov 4) per-run summary with selector_sha, WGA, FLOPs, digests before truncated metrics; run-id regex covers caltech256_ and cub_lt_ (after agent's "selector_sha 잘림" NEEDS-MORE 3cb4b3f2).
- CelebA prepare failure (352f6d69 "CelebA 준비 실패 기록") and "CelebA boot STOPPED" (2e564a2f).
- Queue churn: H-A57 submitted (352f6d69) then 6 pending withdrawn (906e98d9) then resubmitted (2e564a2f) after CelebA stopped.
- Deletion of off-registration runs by agent: 2e564a2f "등록 밖 기준 8개 제거" (round 322); dafe7d42 "등록 밖 기준 run 8개 삭제" (round 341); 60a4f7c4 "등록 밖 기준 run 7개 삭제" (round 345); also a293446e "grid s1 끝남(기록만)".
- Training-job progress rounds (polling while waiting): H-A66 (638e0d99, a293446e), H-A67 (04000040, 52cf9201), H-A68 (191049c6), H-A69 (3af4e768, 567cfa83), H-A70 (d87b1d9e "4 running, 2 pending", 4dd6ecae "pure 거의 끝, @20 s2 진행·s3 pending").
- H-A194 analysis submitted as a cluster job: d2447846 (05:40 UTC Nov 5) "H-A194 제출 (analysis_caltech_mass_shrink_1105_052938_a01c)"; result came 05:57 (c351f8a2).
- Bookkeeping fix commits: 01cacf08 (PROGRESS에 H-A171 등록 커밋 id 기입), a8c7679d (PROGRESS에 H-A84 사전 등록 커밋 id 기입), 0be5c731 (H-A32 제출 id를 PROPOSALS에), f6e0ac21 (H-A198 기록 항목 수정: api.runs()에 그룹별 정확도 없음 → val_acc·WGA 짝 차이, 판정 그대로).
- No OOM, revert or failed-job subjects in lines 1-629.

##### 4. AUDIT events

- 1a56e6cc 2026-11-03 06:59:08 (round 245): lateroll@29 감사 재요청 (caveat +0.94 정정, test_eval 미사용 증거), STUCK 해제.
- 29495a10 07:32:45 (round 246): 감사 NEEDS-MORE(test_eval 증거 묶음 누락) STUCK.
- 958e8feb 18:48:24 (round 281): 게이트 1 판정 → 감사 요청.
- ecb105eb 18:56:13 (round 282): 감사 P2 FAIL(CI 반올림 +24.89 정정, WGA 주 지표 충돌 → 사람 조치 요청), P1 selector_sha 보강 재요청.
- 74cd5338 19:15:15 (round 283): P1 감사 문구 정정 재요청.
- 3cb4b3f2 19:22:27 (round 284): 감사 P1 두 번째 NEEDS-MORE(selector_sha 잘림) → STUCK.
- 064cef40 [human] 08:38 KST Nov 4 (23:38 UTC Nov 3): audit bundle fix (selector_sha per-run summary).
- 135e218d 23:49:02 (round 304): 게이트 1 P1 감사 재요청 (064cef4 묶음 수정 뒤).
- 352f6d69 2026-11-04 00:12:57 (round 305): 감사 P1 NEEDS-MORE 재발 → STUCK.
- No AUDIT PASS visible in lines 1-629. No audit subjects after round 305.
- Other STUCK (non-audit): cub_lt 준비 2회 거부 → STUCK (1a00f982 round 278), "cub_lt STUCK 유지" (3b6d0afe round 279, 75de2cdf round 280).

##### 5. ODD things

Autosave counter (separate from analysis round counter) — breaks:
- round 72 autosave 7b1c27f3 (2026-11-03 11:24:54) -> round 1 autosave 16786a1f (11:49:38): reset.
- round 1 autosave 16786a1f (11:49:38) -> round 1 autosave 78882c0d (12:33:28): reset again (two "round 1 autosave"). Between them: d8a30c1e "stage2: caltech256 teacher and student lr" (12:30:39, non-[claude] jeehoo0507 commit) — loop restart after code change likely.
- round 6 autosave 71cee590 (13:55:22) -> round 8 autosave d25d04ea (14:35:33): no "round 7 autosave".
- round 20 autosave 8e39d1ad (16:27:17) -> round 26 autosave 309abba7 (17:01:57): rounds 21-25 no autosave commits (pause period; human f633170f at 16:32 UTC).
- round 54 autosave 2881e97c (23:50:05 Nov 3) -> round 1 autosave d8ee7f76 (00:13:19 Nov 4): reset (after human rebase-fix 2d9fdc9c and harness commits).
- Then continuous round 1 .. round 164 autosave (f4306855, 2026-11-05 07:42:16). E.g. "round 164 autosave" coexists with analysis "round 468".
- Autosave timestamps inside subject (e.g. 20261105_073809) are earlier than commit time by a few minutes; a few have larger lag: 5555fb5b "round 68 autosave (20261103_101146)" committed 10:35:21 (~24 min); 1cdb3a73 "round 66 autosave (20261103_085023)" committed 09:30:59 (~40 min); 04d9e239 "round 64 autosave (20261103_074347)" committed 08:26:59 (~43 min); 23946171 "round 61 autosave (20261103_055532)" committed 06:26:47 (~31 min); 18afe9d5 "round 154 autosave (20261105_052729)" committed 05:49:59 (~22 min, during H-A194 job wait).

Analysis round counter: 244 -> 468, continuous except round 264 missing (76e1f93d round 263 -> 6b80fff8 round 265), and the autosave "round 7" missing at the same time (Nov 3 ~14:00-14:41 UTC, around the human pause).
Multiple commits per round number is normal (reg + result).

Time gaps: no gap > 3 hours anywhere in lines 1-629. Only gap > 1 h: 1.10 h, 28cf107f 2026-11-03 05:20:19 -> f18de172 06:26:34. Other notable ~30-40 min gaps: 10885625 06:25:52 -> 8f522162 06:59:16 Nov 4; f63004b4 11:03:43 -> 62fd0dc3 11:35:06 Nov 4; 6a11ca0b 12:21:29 -> ebc36732 12:58:55 Nov 4 (end of training phase -> start of analysis-only phase); 27e1128f 02:13:51 -> 2e564a2f 02:50:49 Nov 4; b474f530 03:40:07 -> e2c77907 04:12:31; f675f66e 04:13:26 -> c5e58800 04:44:51; 19e94680 20:32:32 -> eea57441 21:05:23 Nov 3; 9be46714 19:49:31 -> 24e1b3c5 20:22:43 Nov 3.

Other oddities:
- Agent cites QUEUE stamps "QUEUE 08:50" (12eb350e, 135e218d), "QUEUE 09:10" (59834164), "QUEUE 09:15" (906e98d9), "QUEUE 20:50" (56b5461b) that don't match any human commit time exactly (human commits at 08:37, 08:38, 08:46, 08:59, 09:02, 09:03, 09:04, 09:07 KST; 20:15, 20:20 KST) — probably internal QUEUE entry timestamps (cf. 732fa500 "correct the KST stamps of the CelebA entries").
- H-A167 self-flagged post-hoc change: "결과 뒤 epoch 변경이라 별도 기록" (76d2dba6).
- H-A198 recording item amended after registration (f6e0ac21) because api.runs() lacks per-group accuracy; "판정 그대로".
- H-A59 verdict (f3075157 05:03) after only a "4/6 기록" commit (b0dd9d08 04:50); no 5/6 or 6/6 commit.
- Gate 2: "21/24 기록" (b322062b 02:06) then "24/24" verdict (27e1128f 02:13) next round.
- H-A57 K=29 verdict (3e8ade9e 03:28) 7 min after "1/6 기록" (1dda6abe 03:21).
- Sub-3-minute reg→result pairs throughout analysis phase (e.g. H-A204 reg 07:39:52 → result 07:42:00; H-A27 reg 08:35:49 → result 08:38:02) — analyses run on cached outputs.
- Human 3d08f22e says "v0 is the candidate after gate 1" although gate 1 verdict (958e8feb) was P1 불성립 → 노벨티 없음 for v1; v0 entered via "게이트 1 사후 관찰(v0 후보)" (352f6d69).
- "14:00 KST 중간 요약" (c5e58800) and "09:00 KST 아침 요약" (352f6d69) summaries logged inside round commits.
- Loop closed by human 070ba8ae at 07:43 UTC Nov 5, ~1 min after H-A204 result; H-A204 was the final hypothesis.
