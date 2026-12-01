# 04. 루프 감사·Codex 제안·결과표·하네스·11/4 계획 (전체 기록 원자료)

작성: 2026-12-01, 원자료 정리용 (나중에 다른 에이전트가 보고서로 재구성함). 처음 요청은 실패 기록이었지만 범위가 "전부 기록"으로 바뀌었다. 그래서 긍정·부정·중립 결과, 하네스 설계 결정, 사람 지시 전부를 함께 적는다. 다듬기보다 빠짐없음과 정확성을 우선했다.
범위: MaskedKD 루프 연구 (2026-10-29 ~ 11-05). PROGRESS.md는 다른 문서가 다룬다. 이 문서는 그 밖의 기록을 다룬다.

## 읽기 전에: 출처와 표기

| 약칭 | 파일 |
|---|---|
| AUDIT | `/Users/choejihu/R2E/Loop-Research-for-MaskedKD/AUDIT.md` (1353줄) |
| 감사 로그 | `/Users/choejihu/R2E/Loop-Research-for-MaskedKD/agent/logs/audit_<시각>.log.final` (22개). **AUDIT.md에 안 옮겨진 이유 문장이 여기에만 있다** (1.4절) |
| PROP | `/Users/choejihu/R2E/Loop-Research-for-MaskedKD/PROPOSALS.md` (1952줄, 약 93만 자. 전문을 다 읽지는 못했다. Codex 절과 인용한 H 항목만 읽음) |
| 아이디어 로그 | `/Users/choejihu/R2E/Loop-Research-for-MaskedKD/agent/logs/ideas_<날짜>.log.final` (7개, Codex 제안 원문 전체) |
| RT | `/Users/choejihu/R2E/Loop-Research-for-MaskedKD/RESULTS_TABLE.md` (729줄, harness 자동 생성). "RT 151"은 151행 |
| RES | `/Users/choejihu/R2E/Loop-Research-for-MaskedKD/RESULTS.md` (383줄, 약 37만 자. 확정·TrustMask·실패한 방향 절과 인용한 줄만 읽음) |
| QUEUE | `/Users/choejihu/R2E/Loop-Research-for-MaskedKD/agent/QUEUE.md` (사람 지시, 329줄) |
| BOOT | `/Users/choejihu/R2E/Loop-Research-for-MaskedKD/agent/BOOT_STATUS.md` |
| 프롬프트 | `agent/AGENT_PROMPT.md`, `agent/AUDIT_PROMPT.md`, `agent/IDEAS_PROMPT.md` (모두 잠금 파일) |
| loop | `/Users/choejihu/R2E/Loop-Research-for-MaskedKD/agent/loop.sh` |
| PLAN / TALK | `/Users/choejihu/R2E/maskedkd_plan_1104.md`, `/Users/choejihu/R2E/maskedkd_talk_1104.md` |
| 그림 | `/Users/choejihu/R2E/maskedkd_loop_figs/` |

- 시각: AUDIT.md 머리글, run id 안의 `MMDD_HHMMSS`, BOOT_STATUS는 **서버 시각(UTC)**이다. 근거: 라운드 179 요청(UTC 03:40)이 QUEUE "2026-11-02 08:50 KST"를 인용하고, PROGRESS 요약이 "00:20 UTC 11-05"처럼 UTC를 쓴다. 한국 시간은 +9시간이다. 아래 표에는 둘 다 적었다. QUEUE 머리글은 KST다.
- "seed 1·2·3"은 final tier, "seed 0·4·5(·6·7)"은 screen tier다.
- 숫자 옆 `[+x]`는 내가 표의 평균끼리 뺀 값이다 (짝 CI가 아니다). 짝 95% CI는 harness의 Core comparison이나 RES/AUDIT에 적힌 것만 옮겼다.
- "기록 없음" = 읽은 파일에서 찾지 못함.

---

## 0. 한눈 요약 (모두 아래 절에 근거가 있다)

- 감사는 **22번**(모두 Codex), **PASS 0번**. FAIL 2번(10-31 01:27 문구, 11-03 18:49 CI 반올림·WGA 주 지표), 나머지 20번 NEEDS-MORE. AGENT_PROMPT의 목표 "2026-11-04까지 감사를 통과한 결과 1개"(AGENT_PROMPT 11행)는 이루지 못했다.
- 가장 큰 기록 실패: `agent/loop.sh` 121행이 감사 출력에서 `CLAIM/VERDICT/REASON`으로 시작하는 줄만 AUDIT.md에 옮겼다. 그래서 **REASON의 둘째 문단이 22번 모두 빠졌다.** 연구자가 "이유를 말하지 않는 NEEDS-MORE"라고 기록한 감사(10-31 04:06, 11-03 19:16·23:50)에도 실제로는 이유가 있었다. 또 "final seed 1~3이 승격 전 screen에서 이미 쓰였다"는 결함은 첫 감사(10-31 01:17)부터 로그에 적혀 있었는데, 연구자는 9번째 감사(03:57)에서야 봤다.
- 감사 22번 중 적어도 14번은 **증거 묶음(`harness/evidence.py`) 문제**(잘림, 정규식, done run만 보이는 원장, 과거 잠금 확인 불가)가 이유였다. 사람이 잠긴 evidence.py를 6번 고쳤다 (1.5절).
- 결과: CUB에서 KD 이득 자체가 final에서 +0.50 [−3.04, +4.04]로 불확실했다 (RT 117, AUDIT 1058). 그래서 주 지표 허용 오차가 0.25%p로 줄고, lateroll·maskedkd·rollout의 "최소 K"가 모두 49로 같아졌다 (RT 117–121).
- Codex 아이디어 14개 중 학습 run으로 돌린 것은 1개(conceptcov, screen 1 run, 실패)다. 분석으로 시험한 것도 1개(CLS 가중 개념 덮기, 기각)다. 나머지 12개는 실행하지 않았다.
- 11/4 계획(PLAN)의 실험 6개(F, M, E1, S, C, E3) 중 F만 형태를 바꿔 실행됐다 (게이트 3). CelebA는 데이터 준비 실패로 한 번도 돌지 않았다 (BOOT 58행).

---

## 1. 감사 이력

### 1.1 감사 체계 (설계)

- 연구자(Claude)가 `agent/AUDIT_REQUEST.md`에 주장을 쓴다. 라운드가 끝나면 loop가 감사관을 부른다 (README 31행, AGENT_PROMPT 56행). 감사관은 22번 모두 **Codex**였다 (AUDIT 머리글 "audit by codex").
- 감사 환경의 Codex는 셸을 쓸 수 없었다: "Codex works without a shell here (container blocks its sandbox): GPT audits and adds ideas from files the harness attaches; no emergency researcher" (BOOT 5·21·25행). 그래서 감사관은 `harness/evidence.py`가 모아 붙인 **증거 묶음만** 볼 수 있었다. 묶음에 없는 것은 "없는 것"으로 친다 (AUDIT_PROMPT 4–6행).
- 감사 기준: AUDIT_PROMPT 17개 항목. 판정에 자주 걸린 항목은 다음과 같다.
  - 1항: 숫자가 metrics.json과 정확히 일치해야 한다.
  - 3항: harness_digest가 지금 잠금과 같아야 한다 (11-02에 사람이 "past locks" 경우를 추가함, QUEUE 120행).
  - 5항: 문구가 과장되면 안 된다. CI가 0을 지나면 승리가 아니다.
  - 6항: final은 새 seed 1·2·3만 쓴다.
  - 7항: 탐색 횟수(Search effort)를 확인한다.
  - 10·13항: 같은 K에서 tome·rollout·grid·center·random을 모두 이겨야 한다.
  - 15항: 분해 분석이 없으면 NEEDS-MORE다.
  - 16항: 방법보다 근거가 먼저 있어야 한다. teacher 캐시를 쓰면 teacher_topk도 이겨야 한다.
- 주 지표는 AUDIT_PROMPT 11–15행에서 평균 정확도로 고정돼 있다 ("Worst-group accuracy ... is a diagnostic"). 이 문장은 QUEUE가 주 지표를 WGA로 되돌린 뒤(11-04 01:40 KST)에도 잠금 때문에 바뀌지 않았다 (1.4절 패턴 F).
- PASS를 받은 주장만 RES "확정" 절에 오른다 (AGENT_PROMPT 56행). Stage 2(다른 데이터셋)에 agent 방법을 내려면 AUDIT.md에 그 방법의 PASS가 있어야 했다 (AGENT_PROMPT 60행, `submit.stage2_rule`).

### 1.2 22번의 감사 (요청, 주장, 판정, 이유)

열 설명: "AUDIT 이유"는 AUDIT.md에 남은 REASON 줄이다. "로그에만 있는 이유"는 `agent/logs/audit_*.log.final`에는 있지만 AUDIT.md에는 없는 문장이다 (1.4절 A). 판정은 각 주장마다 AUDIT.md에 3번씩 반복돼 적혀 있다 (1.4절 B).

#### 계열 1: suffdisc@12 (Waterbirds, 10-31, 감사 #1–#12)

suffdisc = student sufficiency(ERASER·RISE식 "이 부분만 남겨도 예측이 유지되나")로 teacher 입력 원판의 위치를 고르는 선택기. parent는 center다.

| # | 시각 UTC (KST) | 라운드 | 주장 (요약) | 판정 | AUDIT 이유 (AUDIT.md 행) | 로그에만 있는 이유 | 연구자 대응 |
|---|---|---|---|---|---|---|---|
| 1 | 10-31 01:17 (10:17) | 38 | K=12 final s1–3에서 suffdisc가 CLAIM_REFS 6개를 WGA로 모두 이기고, 정확도에서는 지지 않는다 (AUDIT 9행) | NEEDS-MORE | 비교군 seed 2·3 metrics.json 없음 (예: final_tome_k12_s2_1030_212126_9500). selector 실행 목록과 analysis_suffdisc_decomp_1030_202612_878c 출력이 잘림. test_eval 미사용 증거 필요 (AUDIT 73–74) | **"seeds 1–3은 승격 전 screen에도 사용되어 독립적인 확인 실험인지 입증되지 않았다."** ToMe 대비 −0.33 [−2.57, +1.91]은 비열등성 증거가 아니다. 노벨티는 MaskedKD + ERASER 결합 응용으로 보인다 (audit_20261031_011707) | 원인 진단: run id를 `_s2_…`로 줄여 써서 evidence.py 정규식이 못 잡음. 묶음 한도 120k자 (AUDIT 88). 같은 주장을 3부로 나눔 |
| 2 | 01:27 (10:27) | 39 | 1/3부: maskedkd를 acc·WGA로 이기고, rollout은 WGA로 이기며 acc는 "지지 않는다(n.s.)" (AUDIT 96) | **FAIL** | 문구. rollout acc CI [−2.52, +5.58]은 의미 있는 손실도 허용한다. seed 3에서 suffdisc 89.16 < rollout 89.32 (final_suffdisc_k12_s3_1031_002453_9ebe vs final_rollout_k12_s3_1030_220958_d961). "정확도 차이는 불확실"로 고쳐야 한다 (AUDIT 138–139) | seed 1·2·3 screen run을 승격에 썼으므로 final은 독립 확인이 아니다. Extremal Perturbations와 구분해야 한다 (audit_20261031_012634) | 문구를 "불확실"로 고침 |
| 3 | 01:56 (10:56) | 40 | 위 주장의 문구 수정판 (AUDIT 158) | NEEDS-MORE | 분해 분석 출력 누락, RESULTS_TABLE이 잘려 suffdisc 탐색 이력 확인 불가 (AUDIT 202–203) | final seed 독립성을 보일 harness seed 매핑 필요. 노벨티 제한적 (audit_20261031_015541) | 원인: run id 13개 인용 → 맨 끝 분석 출력이 120k에서 잘림. RT도 12k자(FILE_LIMIT)에서 잘림 (AUDIT 217) |
| 4 | 02:11 (11:11) | 41 | maskedkd를 acc·WGA로 이기고 screen 결과가 final에서 유지된다 (AUDIT 221) | NEEDS-MORE | Search effort는 연구자가 쓴 "2 configs"가 아니라 3 configs. suffdisc 이력이 잘림 (AUDIT 274–275) | screen에서도 seed 1·2·3을 썼다. 겹침이 낮다는 것은 비중첩 토큰이 이득의 원인임을 보이지 않는다. 인과 분해나 표현 수정 필요 (audit_20261031_021043) | **연구자 오류**(config 수를 틀림)가 한 번 있었다. 탐색 이력만 따로 묶어 4부로 나눔 |
| 5 | 02:20 (11:20) | 42 | 1/4부: suffdisc 탐색은 4 configs·screen 8 runs가 전부이고, 다른 config 전에 승격했다 (AUDIT 293) | NEEDS-MORE | "8개가 전부"를 볼 전체 run 목록 필요. RT 잘림 (AUDIT 331–332) | seed 1–3을 승격 전에 이미 평가했다. 인용 analysis 출력과 필수 분해가 없다 (audit_20261031_021933) | "8개가 전부"를 주장에서 뺌. PROGRESS 첫 줄에 STUCK |
| 6 | 02:28 (11:28) | 43 | config 단위로 좁힌 탐색 이력 주장 (AUDIT 350) | NEEDS-MORE | 순서는 final s1 하나만 확인된다 (AUDIT 391–392) | 잘린 목록으로는 각 config의 첫 실행인지 확인할 수 없다 (audit_20261031_022751) | 1/4부를 포기하고 caveat로만 남김 (AUDIT 406) |
| 7 | 02:57 (11:57) | 44 | 2/4부: final s1–3에서 maskedkd보다 acc·WGA가 높고, 겹침은 K의 11~14%다 (AUDIT 409) | NEEDS-MORE | analysis_suffdisc_decomp의 summary.json·students.json이 EVIDENCE에 없음. 분석이 screen 체크포인트 기준 (AUDIT 451–452) | 탐색 행 잘림. 기준선 비교를 다음 부로 미룰 수 없다. ToMe acc −0.33 불확실 (audit_20261031_025616) | 원인: 분석 id 바로 뒤에 한글 조사('의')를 붙임. evidence.py 정규식의 `\b`가 한글 앞에서 경계를 못 만든다 (AUDIT 466) |
| 8 | 03:36 (12:36) | 45 | 주장 둘: (1) final acc·WGA 우위 (2) screen student 네 시점의 겹침 11~14% (AUDIT 469) | NEEDS-MORE ×2 | (1) suffdisc screen 이력이 잘림 (2) 값은 맞지만 clean-val eval-mode 결과일 뿐이다 (AUDIT 508–512) | (1) ToMe 비교를 명시해야 한다 (2) screen s0·s1의 metrics·job snapshot이 없어 digest·selector_sha를 확인할 수 없다 (audit_20261031_033546) | 이력을 RT 대신 분석 출력으로 넣음: analysis_run_ledger_1031_035326_a927 |
| 9 | 03:57 (12:57) | 46 | 위 두 주장 + ledger 첨부 (AUDIT 535–536) | NEEDS-MORE ×2 | (1) **ledger를 보니 seed 1–3은 승격 전에 screen으로 돌았다. 독립 final 무작위성 증거가 없다** (2) 값과 범위는 분석이 명시적으로 뒷받침한다 (AUDIT 583–587) | (1) ToMe 비교 생략 불가. Sufficient Input Subsets 선행 (2) screen s0·s1 run의 metrics·selector snapshot 없음 (audit_20261031_035612) | **진짜 설계 결함**: harness/train.py가 tier와 상관없이 같은 seed를 쓴다 (PROP 223, AUDIT 607). 주장 (1)을 철회하고 새 seed 4·5·6 재현(H-W30)을 사전 등록함 |
| 10 | 04:06 (13:06) | 47 | 겹침 주장만 단독으로 (AUDIT 611) | NEEDS-MORE | "분석은 완료 상태이며 네 값과 범위가 주장과 일치한다" (AUDIT 640–641). 부족한 것이 적혀 있지 않음 | **원본 run(screen s0·s1)의 metrics.json·selector_src·분석 소스가 없어 무결성 검증을 끝낼 수 없다** (audit_20261031_040614) | 연구자는 "무엇이 빠졌는지 적지 않았다"고 기록하고 다시 내지 않음 (PROGRESS 1644, 2362). 실제 이유는 로그에만 있었다 |
| 11 | 05:13 (14:13) | 49 | 새 seed 4·5·6 (screen tier) 모두에서 maskedkd보다 acc·WGA가 높다. 차이 +5.50/+37.59, +5.42/+45.86, +4.17/+35.34 (AUDIT 659–666) | NEEDS-MORE | 사전 등록 커밋 3078e90의 내용과 결과 시점 증거가 없다. 잘린 RT와 이전 ledger로는 미사용·누락 없음을 확인할 수 없다 (AUDIT 692–693) | 같은 새 seed의 기준선·parent(center) 비교가 미완료. **screen s4–6은 6항의 final s1–3을 대체하지 못한다.** 비중첩 토큰의 인과에는 swap 검증이 필요하다 (audit_20261031_051255) | "미리 등록한"을 문구에서 뺌. analysis_seed_ledger_1031_054457_4e01 을 만듦 |
| 12 | 06:10 (15:10) | 50 | 승격 판단에 쓰지 않은 seed 4·5·6 모두에서 우위 (AUDIT 712) | NEEDS-MORE | seed ledger는 done run만 본다. 실패·중단 run의 평가가 승격에 쓰이지 않았는지 확인할 수 없다 (AUDIT 749–750) | 겹침과 teacher 성능은 비중첩 토큰이 이득의 원인임을 보이지 않는다. 토큰 교환 실험이 필요하다. 독창성은 KD 적용으로 제한해야 한다 (audit_20261031_060955) | STUCK. `api.runs()`는 done만 돌려준다 (PROGRESS 1643). 사람이 10-31 17:30 KST에 전체 job 이력을 묶음에 넣었다. 그러나 **같은 지시가 suffdisc 계열을 "위치 편향"으로 주장 대상에서 뺐다** (QUEUE 11–16행). suffdisc는 다시 감사받지 않았다 |

#### 계열 2: lateroll@29 (CUB, 11-02 ~ 11-03, 감사 #13–#18)

lateroll = student 블록 6~11만으로 곱한 attention rollout top-K. 사람 지시로 "주장"이 아니라 Aircraft 이전 검증을 열기 위한 감사였다 (QUEUE 108행).

| # | 시각 UTC (KST) | 라운드 | 주장 (요약) | 판정 | AUDIT 이유 | 로그에만 있는 이유 | 연구자·사람 대응 |
|---|---|---|---|---|---|---|---|
| 13 | 11-02 03:42 (12:42) | 179 | CUB K=29 final s1–3: lateroll 81.39로 같은 K의 6개 기준선보다 높고 짝 CI가 모두 0 밖. 단 maskedkd·rollout·tome 대비(+1.17·+0.94·+1.61)는 threshold 1.92보다 작다 (AUDIT 767) | NEEDS-MORE | 인용 run의 digest가 지금 잠금과 다르다 (3항 미충족). 과거 잠금 확인과 다른 기준선 metrics가 없다 (AUDIT 818–819) | H-C2b 증거가 잘려 "분석이 방법보다 먼저"임을 확인할 수 없다. **노벨티 약함**: depth-restricted rollout이다. threshold 아래 차이는 의미 있는 승리가 아니다 (audit_20261102_034132) | maskedkd 비교 하나로 좁힘. digest와 git 커밋 표를 직접 적음 (AUDIT 866–876) |
| 14 | 04:23 (13:23) | 180 | lateroll 81.39 vs maskedkd 80.22, +1.17 [+0.75, +1.58], threshold 아래 (AUDIT 836) | NEEDS-MORE | 비용은 반올림해야만 같다 (12.9900 vs 12.9881). 과거 잠금 3b594cc1646f·8ac8a710a4ae 확인 없음. 연구자 설명과 커밋 제목으로는 동등성을 보일 수 없다 (AUDIT 883–884) | 근거 먼저 PROPOSALS·selector 이력과 기준선 metrics가 없다. 주장을 좁혀도 그 검사는 면제되지 않는다. 노벨티 약함 (audit_20261102_042259) | 사람이 evidence.py에 "past locks" 절 추가 (bb22ead, QUEUE 120행) |
| 15 | 04:55 (13:55) | 182 | 위와 같고 정확한 FLOPs 표를 붙임 (AUDIT 900) | NEEDS-MORE | past locks는 MATCH. 그러나 faeb3cd·8f67ca5·bb22ead의 잠금 파일 실제 diff가 없다. PROPOSALS와 selector 생성 이력이 없다 (AUDIT 945–946) | **parent 대비 final 차이는 요청에 쓴 +0.50이 아니라 +0.94** (연구자 오류). 승격할 만한 우위가 아니다 (audit_20261102_045408) | 사람이 diff 본문·PROPOSALS·git log를 묶음에 넣음 (ec9225f, QUEUE 124행) |
| 16 | 12:32 (21:32) | 184 | 같은 주장 (AUDIT 962) | NEEDS-MORE | analysis_cub_rollout_depth_1031_100143_a4b6 과 analysis_cub_lateroll_decomp_1101_070348_b793 출력 전에서 묶음이 잘림. H-C2b 항목 없음 (AUDIT 1007–1008) | rollout caveat +0.50 → +0.94 정정 필요. swap 결과는 teacher 충실도 보존을 보일 뿐, student 정확도 이득의 원인은 아니다 (audit_20261102_123203) | 사람이 묶음 순서를 바꿈 (3e6a774, QUEUE 127행) |
| 17 | 11-03 02:43 (11:43) | 238 | 같은 주장. 추가 caveat: CE seed 2·3이 더해져 허용 오차가 0.25로 줄었고, 최소 K는 49로 maskedkd·rollout과 같다. Full − CE +0.50 [−3.04, +4.04] (AUDIT 1057–1058) | NEEDS-MORE | 잠금 파일 diff, H-C2b 출력, all-runs 표가 여전히 잘림 (AUDIT 1070–1071) | test_eval 사용 여부 증거 필요. +0.50 → +0.94 정정 (audit_20261103_024203) | 사람이 묶음 한도를 400k로 올림 (a5e2e91, QUEUE 137행) |
| 18 | 07:00 (16:00) | 245 | 같은 주장, +0.94로 정정, test_eval 미사용 증거를 글로 적음 (AUDIT 1084, 1124) | NEEDS-MORE | 숫자·설정·과거 잠금은 지지된다. 그러나 test_eval 미사용은 요청서의 주장일 뿐이고, 독립 증거(소스 발췌·파일 시스템 확인)가 묶음에 없다 (AUDIT 1134–1135) | 노벨티 약함. threshold 아래 parent 이득과 같은 최소 K=49는 의미 있는 방법·토큰 효율 승리를 지지하지 않는다 (audit_20261103_065927) | 이후 재요청 없음. 사람은 감사를 기다리지 않고 Aircraft에서 감사 전에 돌리기로 함 (QUEUE 129–133행, `STAGE2_PREAUDIT`). Aircraft 결과 lateroll − rollout −0.14로 "CUB 특화" 기록 (QUEUE 140행, RT 244). lateroll 방향 종료 |

#### 계열 3: 게이트 1 (Waterbirds K=29, 11-03 ~ 11-04, 감사 #19–#22)

주 지표를 WGA로 둔 새 틀(QUEUE 11-04 01:40 KST)의 사전 등록 판정 H-A37을 감사에 냈다.

| # | 시각 UTC (KST) | 라운드 | 주장 | 판정 | AUDIT 이유 | 로그에만 있는 이유 | 대응 |
|---|---|---|---|---|---|---|---|
| 19a | 11-03 18:49 (11-04 03:49) | 281 | P2: trustmask_v1 WGA 62.40 vs maskedkd 38.59, 짝 차이 +23.81 [+22.73, +24.88], 비용 비 1.028 (AUDIT 1148) | **FAIL** | 수식대로 계산하면 CI 상한은 +24.89다 (반올림 오류). **WGA 개선만으로는 요구되는 효율 결과가 아니다** (AUDIT 1190–1191) | teacher 캐시를 쓰는 방법은 teacher_topk 우위 조건을 못 채운다. rollout 우위도 없다. final tome·grid·center·random·parent 비교, 분해, CUB PASS·untouched 이전 증거, 같은 총비용 비교가 없다 (audit_20261103_184839) | 반올림은 RES·PROP에서 고침. "WGA 단독은 주장이 아니다"는 QUEUE와 충돌해 사람 결정을 기다림 (AUDIT 1218). P2는 다시 내지 않음 |
| 19b | 같은 감사 | 281 | P1 (음성 결과): v1 − teacher_topk WGA −2.01 [−6.32, +2.31], 우위·노벨티 주장 안 함 (AUDIT 1149) | NEEDS-MORE | 묶음의 metrics가 잘려 run별 selector_sha를 job snapshot과 대조할 수 없다 (AUDIT 1193–1194) | CI는 "우위가 확립되지 않음"을 지지할 뿐, 동등성이나 "노벨티 없음"의 증거는 아니다. MaskedKD §5.1에도 teacher-guided masking이 있다 (같은 로그) | selector_sha를 표로 적어 재요청 |
| 20 | 18:56 (03:56) | 282 | P1 + "teacher_topk가 같거나 낫다" (AUDIT 1214) | NEEDS-MORE | CI는 동등성도 teacher_topk 우위도 보이지 않는다. "v1 우위가 보이지 않았다"만 지지된다 (AUDIT 1248–1249) | 연구자가 옮겨 적은 해시는 독립 검증이 아니다. 분해 증거가 없다. **이 감사 지시에서 WGA는 여전히 진단값이다** (audit_20261103_185633) | 문구에서 "같거나 낫다"를 뺌 |
| 21 | 19:16 (04:16) | 283 | P1: 우위 없음, 차이 불확실, 같다거나 낫다고 주장하지 않음 (AUDIT 1263) | NEEDS-MORE | "여섯 run이 모두 done이고 값이 산술과 신중한 해석을 지지한다" (AUDIT 1297–1298). 부족한 것이 적혀 있지 않음 | selector_sha 대조가 여전히 안 된다. analysis_out 분해가 없다. 이 진단값만으로는 FLOPs 효율 결과가 아니다 (audit_20261103_191532) | 사람이 evidence.py를 고침 (064cef4, QUEUE 300행) |
| 22 | 23:50 (08:50) | 304 | 같은 P1 (AUDIT 1312) | NEEDS-MORE | "인용 run이 산술과 신중한 해석을 지지하고, seed·epoch·예산이 맞고, selector와 과거 잠금이 확인된다" (AUDIT 1346–1347). 부족한 것이 적혀 있지 않음 | **필수 분해(§15)가 없다. coverage 가중치의 근거인 H-A27 분석 출력(§16)이 없다** (audit_20261103_234925) | PROGRESS 첫 줄 STUCK: "REASON은 ... 무엇이 부족한지 말하지 않는다" (PROGRESS 1행). 실제 이유는 로그에만 있었다. 이후 감사 요청 없음. 루프 종료 (QUEUE 3–7행: "다시 열 때 먼저 할 일 ... 감사 STUCK") |

- 11-04 08:50 KST 이후 AUDIT_REQUEST 커밋은 없다 (`git log -- agent/AUDIT_REQUEST.md`의 마지막은 2881e97c, 11-03 23:50 UTC). 게이트 2(cub_lt)와 게이트 3 결과는 감사에 내지 않았다.
- RES "확정 (감사 PASS)" 절은 "(없음 ...)"이고, 감사 이력 설명이 라운드 40에서 멈춰 있다 (RES 3–4행). 이후 18번의 감사는 이 절에 반영되지 않았다 (기록 갱신 실패).

### 1.3 주장이 어떻게 줄어들었나

- suffdisc: "6개 기준선 모두 이김"(#1) → "maskedkd·rollout 비교" 1/3부(#2) → "maskedkd만"(#4) → "탐색 이력만"(#5, #6) → "maskedkd만 + 겹침"(#7, #8) → "겹침만"(#10) → "새 seed 4·5·6 screen에서 maskedkd보다 높음"(#11, #12). 12번 중 PASS 0번. 라운드 38~50(10-31 01:16~06:09 UTC, 약 5시간) 동안 연구 라운드 대부분이 감사 대응에 쓰였다 (AUDIT_REQUEST 커밋 메시지 60941863~adb9fb82).
- lateroll: "6개 기준선보다 높음"(#13) → "maskedkd보다 +1.17, 의미 있는 이득은 아님"(#14–#18). 주장 자체가 "threshold 아래"라고 스스로 인정하는 내용이었다. 그래서 PASS를 받아도 "PASS (novelty weak)" 이상이 될 수 없었다. 감사관도 로그에서 "promotion-worthy ... advantage가 아니다"라고 적었다 (audit_20261102_045408, audit_20261103_065927).
- 게이트 1: "P2 처방 성립 + P1 음성"(#19) → "P1 음성 결과만"(#20–#22). 음성 결과도 PASS를 받지 못했다.

### 1.4 감사 과정 자체의 반복 실패 패턴

**A. AUDIT.md가 감사 이유를 잘라 먹었다 (기록 도구 결함).**
- `agent/loop.sh` 121행은 `grep -E '^(CLAIM|VERDICT|REASON)' "$out"`로 판정을 AUDIT.md에 옮긴다. 감사관의 REASON이 두 문단이면 둘째 문단은 `REASON:`으로 시작하지 않아 빠진다.
- 22개 로그(`agent/logs/audit_*.log.final`) 모두 둘째 문단이 있었다. 그 내용은 AUDIT.md 어디에도 없다 (1.2절 "로그에만 있는 이유" 열).
- 결과:
  - (1) seed 재사용 결함은 #1(01:17)부터 로그에 있었지만, 연구자는 #9(03:57)에서야 대응했다. 그 사이 약 2시간 40분 동안 6번의 재요청이 다른 문제(묶음)만 고쳤다.
  - (2) #10, #21, #22를 연구자는 "무엇이 부족한지 말하지 않는다"고 기록했다 (PROGRESS 1644, PROGRESS 1행). 실제로는 무결성 원본, selector_sha, 분해(§15), H-A27(§16)이 이유로 적혀 있었다.
  - (3) 노벨티 판단도 로그에만 있었다: Extremal Perturbations·Sufficient Input Subsets 선행(suffdisc), "depth-restricted rollout, novelty weak"(lateroll).
- 연구자 프롬프트는 AUDIT.md를 읽으라고만 한다 (loop.sh 66행). 로그를 읽으라는 지시는 없다.

**B. 판정이 3번씩, 틀(template) 줄과 함께 적힘.**
- AUDIT.md의 판정 블록마다 "CLAIM: <the claim, one line> / VERDICT: PASS | FAIL | NEEDS-MORE" 틀 줄이 먼저 나온다. 그다음 같은 CLAIM·VERDICT·REASON이 3번 반복된다 (예: AUDIT 69–80, 134–145).
- #4(02:11)와 #10(04:06)에는 "### verdict" 머리글이 두 번 있고 빈 틀 블록이 여러 개다 (AUDIT 258–272, 624–638).
- `.log.final`에는 각 주장이 한 번씩만 있다. 3번 반복의 원인 기록은 없다. 추정: Codex 원 출력 로그에 프롬프트 반향과 최종 메시지가 함께 들어갔다.

**C. 증거 묶음(evidence.py)이 판정을 막았다 (#1, 3, 4, 5, 6, 7, 8, 11, 12, 13, 14, 15, 16, 17, 18, 19b, 20, 21 중 다수).**
- 120k자 묶음 한도와 파일당 12k자(FILE_LIMIT, evidence.py 17행)에서 RT가 잘렸다. run을 많이 인용하면 뒤쪽 분석 출력이 잘렸다 (AUDIT 88, 217, 347).
- run id 정규식: 축약 id(`_s2_…`)를 못 잡음 (#1). 분석 id 뒤 한글 조사가 `\b`를 막음 (#7, AUDIT 466).
- 분석 API `api.runs()`는 done run만 돌려준다 (PROGRESS 1643). 그래서 "빠진 run 없음"을 보일 수 없었다 (#12).
- 묶음은 지금 잠금 digest만 냈다 (과거 잠금 확인 불가, #13–#14). 커밋 내용·사전 등록 본문도 없었다 (#11).
- metrics가 잘려 selector_sha가 안 보였다 (#19b, #20, #21).
- test_eval 미사용을 묶음 안에서 보일 방법이 없었다 (#18).
- 연구자는 잠긴 evidence.py를 고칠 수 없었다. 매번 사람이 고쳐야 했다 (1.5절).

**D. 고치면 다음 결함이 나왔다 (요구 목록이 한 번에 나오지 않음).**
- lateroll: #13 digest → #14 과거 잠금 → #15 diff 본문·PROPOSALS → #16 분석 출력 잘림 → #17 diff·출력·표 잘림 → #18 test_eval 증거.
- 6번 모두 숫자 자체는 맞다고 했다 ("support the numerical comparison"). 그래도 PASS는 없었다.

**E. 음성·기술(descriptive) 주장이 통과할 길이 없었다.**
- AUDIT_PROMPT는 "새 방법이 MaskedKD를 이긴다"는 주장용이다. 13항(모든 기준선을 이겨야 함), 15항(분해 없으면 NEEDS-MORE), 16항(teacher 캐시면 teacher_topk를 이겨야 함)을 모든 주장에 적용한다.
- 그래서 "겹침이 10.65–14.14%다"(#10), "v1이 teacher_topk보다 낫다는 증거가 없다"(#21, #22) 같은 기술 주장도 분해(§15)나 근거 분석(§16)이 없다는 이유로 막혔다 (로그 audit_20261031_040614, audit_20261103_234925).

**F. 주 지표가 잠금 프롬프트와 사람 지시 사이에서 충돌했다.**
- AUDIT_PROMPT는 "WGA는 진단값"(11–15행)이다. QUEUE 11-04 01:40 KST는 게이트 1의 주 지표를 WGA로 정했다 (QUEUE 266행). QUEUE 08:50 KST는 "감사 기준: 주 지표 WGA"라고 했다 (QUEUE 300행).
- 감사관은 잠긴 프롬프트를 따랐다: "WGA improvement alone does not establish the required efficiency result" (AUDIT 1191), "WGA remains diagnostic under this audit's instructions" (audit_20261103_185633).
- PROGRESS의 다음 할 일은 "AUDIT_PROMPT 정렬"을 사람에게 기다리는 것이었다 (PROGRESS 792). 루프 종료까지 정렬되지 않았다.

**G. 연구자 쪽 오류도 판정에 걸렸다.**
- config 수 "2"로 잘못 씀 (#4).
- 축약 run id (#1). 분석 id 뒤 한글 조사 (#7).
- lateroll − rollout을 +0.50으로 잘못 씀 (실제 +0.94, #15–#17에서 지적, #18에서 정정, AUDIT 1084).
- CI 상한 반올림 +24.88 → +24.89 (#19a).
- "지지 않는다(n.s.)"처럼 CI가 넓은데 비열등성처럼 쓴 문구 (#2).
- "teacher_topk가 같거나 낫다" (#20).

**H. 감사관이 PASS를 한 번도 쓰지 않았다.**
- 22번 중 #10, #21, #22는 AUDIT.md에 남은 이유가 전부 "지지된다"였는데도 NEEDS-MORE였다. 로그를 보면 §15·§16 같은 형식 요건 때문이었다.
- AUDIT_PROMPT는 "PASS (novelty weak: ...)"라는 출구를 준다 (42행). 그런데 이것도 한 번도 쓰이지 않았다.

**I. 시간 비용.**
- lateroll 감사는 11-02 03:42 UTC부터 11-03 07:00 UTC까지 약 27시간 동안 6번 이어졌다. 그동안 Aircraft 이전 검증이 막혔다. 사람은 결국 감사 없이 돌리게 했다: "감사가 결과가 아니라 증거 묶음 문제로 하루 넘게 막혀" (QUEUE 130행).

### 1.5 감사 때문에 사람이 바꾼 것 (잠긴 파일)

| 커밋 (작성자 표시 시각) | 내용 | 계기 |
|---|---|---|
| f778f5a8 (10-30 13:22) | Codex에 셸이 없어 증거를 프롬프트에 넣음 | 컨테이너가 Codex 샌드박스를 막음 (BOOT 5행) |
| 9c99bbaf (10-31 16:52) | 주장 타당성 규칙(위치 사전지식 금지 등), 감사관에게 전체 job 이력, seed·CUB 관문 수정 | #12 STUCK, suffdisc 위치 편향 (QUEUE 10–16행) |
| 42906db5 (10-31 19:42) | 라운드 55에 되돌려진 사람 재계획을 복구. 연구자의 pull·push 금지 | 잠금 검사가 사람 커밋을 tamper로 오인해 되돌림 (agent/INVALID.md 5–11행) |
| bb22ead8 (11-02 13:44) | past locks 절 (인용 run 커밋에서 digest 재계산), Aircraft HF 미러 | #13·#14 |
| ec9225fa (11-02 14:20) | 잠금 파일 diff 본문, PROPOSALS 항목, selector git 이력 | #15 |
| 3e6a7748 (11-03 11:28) | 묶음 순서: 인용 분석·PROPOSALS 먼저 (180k 안에 들어감) | #16 |
| a5e2e919 (11-03 15:54) | 묶음 한도 400k, stage 2를 KD>CE 관문만으로 허용 | #17, H-A20 거절 |
| 064cef40 (11-04 08:38) | run별 요약에 selector_sha·WGA·FLOPs·digest를 앞쪽에. run id 정규식에 caltech256_·cub_lt_ 추가 | #19b–#21 |

- 작성자 표시 시각은 git이 보여 준 작성자 시간대 기준이다. 사람 커밋은 KST로 보인다 (bb22ead 13:44가 QUEUE 14:10 KST 절보다 조금 앞).
- 이 수정들 뒤에도 PASS는 0이다. 마지막 수정(064cef4) 뒤의 감사 #22도 NEEDS-MORE였다.

---

## 2. Codex 제안 목록 (`IDEAS_PROMPT`, 하루 2개)

- 방식: IDEA 1은 해석가능성 논문 근거, IDEA 2는 웹에서 찾은 영감 논문에서 출발한다 (IDEAS_PROMPT 15–22행).
- Codex는 PROGRESS·RESULTS·PROPOSALS를 읽지 않도록 되어 있었다 (1–2행). 그래서 이미 닫힌 방향(개념 커버리지)을 여러 번 다시 제안했다 (아래 "중복" 표시).
- PROP에는 각 아이디어의 첫 줄만 붙었다. 전문은 아이디어 로그에 있다.

| 날짜 (로그) | # | 이름 | 핵심 (요약) | 근거·영감 | 실행? | 결과·처리 (근거) |
|---|---|---|---|---|---|---|
| 10-30 (ideas_20261030) | 1 | Concept-balanced DFF | student 블록 8 출력을 부호 분리 → rank-8 NMF → 개념별 체감 이득으로 탐욕 선택 | Collins et al. ECCV 2018 (DFF) | 아니오 (등록만) | PROP 11행 H-W3으로 등록 ("group_fidelity 결과를 본 뒤 분석 신호로 먼저 넣는다"). 이후 H-W3 실행·판정 기록 없음 |
| 10-30 | 2 | Preserve the Outliers | 저랭크 + 행 희소 분해(RPCA·outlier pursuit), 잔차 큰 패치 3K/4 + 공통 성분 farthest-first | Xu, Caramanis & Sanghavi NeurIPS 2010 | 아니오 | H-W3에 함께 묶여 등록만 됨 (PROP 11). 실행 기록 없음 |
| 10-31 (ideas_20261031) | 1 | Concept Coverage | 블록 6 rank-6 NMF 개념 커버리지, 체감 탐욕 선택 | DFF | **예** (Waterbirds screen 1 run) | H-W23, `selectors/conceptcov.py`. screen_conceptcov_k12_s0_1031_000621_b88e = 81.82 / WGA 27.07 (10.12 GFLOPs/img). 같은 seed의 random 83.49/33.83, grid 83.90/35.34, rollout 87.24/45.11, center 88.74/56.39보다 두 지표 모두 낮음. 미리 정한 규칙(WGA ≤ rollout s0 45.11)으로 닫음 (RES 197행, RT 534) |
| 10-31 | 2 | Sparse-Residual Counterfactual Attribution | 블록 6 RPCA 잔차 방향으로 margin 기울기 귀속 | outlier pursuit | 아니오 | "비용 1~3 GFLOPs/img, 이미 닫힌 gradroll 계열과 겹침"으로 넣지 않음 (PROGRESS 2871) |
| 11-01 (ideas_20261101) | 1 | Contrastive token-gate attribution | 예측 클래스 대 경쟁 클래스 margin의 gradient×activation | Wang & Wang NeurIPS 2022 | 아니오 | 기존 결과로만 검토: H-C5·H-C6에서 비슷한 "student 클래스 증거" 점수(logit lens)가 add-one TCKD 회복과 음의 상관 −0.091. 보류 후 미실행 (PROGRESS 1968–1990, 2077) |
| 11-01 | 2 | CLS-weighted concept coverage | 블록 8 rank-6 NMF, CLS 개념 가중 커버리지 | DFF | **분석만** (학습 없음) | H-C20 사전 등록(b922462) → analysis_cub_concept_cover_1101_085134_5a45. K=29 TCKD(CC) − TCKD(lateroll) +3.372 [3.190, 3.557] 등 (student 3개 모두 크게 나쁨). random보다도 나쁨. 선택기 만들지 않음 (RES 341행) |
| 11-02 (ideas_20261102) | 1 | Late LeGrad selection | 블록 10–12 attention의 예측 gradient 양수부 | Bousselham et al. ICCV 2025 (LeGrad) | 아니오 | 검토 기록 없음. 같은 날 QUEUE 08:50 KST가 "새 선택기 탐색도 하지 않는다"고 함 (QUEUE 98행) |
| 11-02 | 2 | Factorized concept coverage | 블록 8 NMF + CLS attention 개념 가중 (중복) | DFF | 아니오 | 검토 기록 없음. 같은 이유로 금지 기간. 같은 계열이 H-W23·H-C20에서 이미 닫힘 |
| 11-03 (ideas_20261103) | 1 | Predictive Value Zeroing | 마지막 블록에서 패치별 CLS 기여를 빼고 KL로 점수 | Mohebbi et al. EACL 2023 | 아니오 | "새 선택기(Codex IDEA 1·2 포함)는 QUEUE 08:50 금지라 내지 않았다" (PROGRESS 1494). 이어 QUEUE 16:50·17:25 KST가 "모든 선택기는 TrustMask 틀 안에서"로 제한 (QUEUE 187행) |
| 11-03 | 2 | D-optimal Contrastive Attribution | 4개 대조 margin 귀속 벡터의 log-det 탐욕 선택 | Joshi & Boyd 2009 (sensor selection) | 아니오 | 위와 같음 |
| 11-04 (ideas_20261104) | 1 | Contrastive HiResCAM | 상위 두 클래스 margin의 activation×gradient | Draelos & Carin (HiResCAM) | 아니오 | 검토 기록 없음. QUEUE 01:40 KST "새 선택기(v3 등)는 만들지 않는다" (QUEUE 292행) |
| 11-04 | 2 | CLS reconstruction pursuit | CLS 메시지 재구성 오차를 줄이는 matching pursuit식 탐욕 | Mallat & Zhang 1993 | 아니오 | 위와 같음 |
| 11-05 (ideas_20261105) | 1 | Concept-Coverage DFF (블록 9) | NMF 개념 커버리지 + CLS attention 가중 (세 번째 중복) | DFF | 아니오 | "새 선택기라 금지 (QUEUE 01:40). IDEA 1은 H-C20·W23에서 이미 닫혔다" (PROGRESS 322) |
| 11-05 | 2 | Contrast-Evidence Sensor Selection | 3개 대조 margin 귀속 + log-det 탐욕 (11-03 IDEA 2와 거의 같음) | Manohar et al. 2018 | 아니오 | 위와 같음 (PROGRESS 322) |

정리:
- 14개 중 학습 run 1개(실패), 분석 1개(기각), 등록만 2개, 미실행 10개.
- 반복: DFF·NMF 개념 커버리지가 5번 나왔다 (10-30 #1, 10-31 #1, 11-01 #2, 11-02 #2, 11-05 #1). 대조 margin 귀속도 4번 나왔다 (10-31 #2 일부, 11-01 #1, 11-03 #2, 11-04 #1, 11-05 #2). 원인: Codex는 RT·selector_api·baselines만 읽고 PROP·RES는 읽지 않는다 (IDEAS_PROMPT 1–2행). 그래서 무엇이 이미 실패했는지 몰랐다.
- 11-02부터는 사람 지시가 새 선택기를 금지했다. 그래도 아이디어 생성은 매일 계속돼 쓸 수 없는 제안만 쌓였다 (설계 낭비).
- Codex가 아이디어에 적은 "closest prior" 인용(예: CoverPruner EMNLP 2026, GeoPrune, PruneSID, ResPrune)이 실제로 있는지는 이 기록에서 확인되지 않았다. 감사·연구자 누구도 확인한 기록이 없다.

---

## 3. RESULTS_TABLE의 핵심 숫자

모두 RT(harness 자동 생성) 값이다. 정확도는 val (test는 사람 전용이고 쓰이지 않았다). final은 seed 1·2·3 평균이다.

### 3.1 KD 이득 (Full KD − CE)

| 데이터셋 | tier (seed) | Full KD | CE | Full − CE | 허용 오차 = min(1, 0.5×이득) | 근거 |
|---|---|---|---|---|---|---|
| CUB-200 (1단계) | final (1,2,3) | 81.72 ± 1.64 | 81.22 ± 0.54 | **+0.50**, 짝 CI [−3.04, +4.04] (불확실) | **0.25%p** | RT 117, 151, 155; CI는 AUDIT 1058·1121 (H-C33) |
| CUB-200 | screen (0,4,5,6,7) | 82.17 ± 0.17 | 80.80 ± 1.45 | +1.37 | 0.68 | RT 124, 181, 187 |
| CUB 관문 (screen, seed 0) | 1 seed | 82.17 | 78.67 | +3.50 | - | BOOT 28행, QUEUE 38행 |
| FGVC-Aircraft | final (1,2,3) | 68.05 ± 0.54 | 66.43 ± 0.43 | +1.62 (이미지별 분석 R1' +1.62 [+0.29, +3.05], 커밋 44ab9fea 메시지) | 0.81 | RT 296, 311, 313 |
| Waterbirds | final (1,2,3) | 91.16 ± 0.52 (WGA 67.42) | 89.80 ± 0.56 (WGA 68.42) | acc +1.36, **WGA −1.00** | 0.68 | RT 462, 504, 506 |
| Waterbirds | screen (0,1,2,4,5,6) | 90.74 | - | +1.42 | 0.71 | RT 468 |
| Caltech-256 (held-out) | final seed 1만 | 84.35 | 83.31 | +1.04 | 0.52 | RT 589, 602–603 |
| CUB long-tail (cub_lt) | final (1,2,3) | 63.83 ± 1.50 (tail 46.33) | 59.56 ± 1.46 (tail 38.22) | 전체 +4.28, tail +8.11 [+4.66, +11.57] | 1.00 | RT 694, 713, 715; tail CI는 PROGRESS 14:00 요약 4번, TALK 80행 |

- CUB의 KD 이득은 screen seed 0에서 +3.5 → seed 5개 평균 +1.37 → final 3-seed +0.50으로 줄었다. 1단계 데이터셋으로 고른 이유(KD > CE가 확실)가 final에서는 성립하지 않았다.
- Waterbirds에서 Full KD WGA(67.42)가 CE(68.42)보다 낮다. TALK 92행도 "KD가 WGA를 올린다고는 못 말한다"고 적었다.

### 3.2 잡음 문턱 (승격 기준)

- CUB: acc seed σ 0.96%p (pooled, dof 8) → threshold **1.92%p** (RT 11). 이전 기록에는 2.69도 있다 (RES 188·189행 "문턱 2.69").
- Waterbirds: acc σ 0.44 → 0.88. WGA σ 2.78 → 5.56 (RT 339). 초기 감사 요청은 WGA threshold 2.45를 썼다 (AUDIT 183).
- Aircraft·Caltech·cub_lt: "not measured yet" (RT 232, 577, 610).

### 3.3 데이터셋별, K별 final 평균 (MaskedKD 대 다른 규칙)

`[+x]` = 그 칸 − 같은 K의 maskedkd (표 평균끼리 뺀 값, 짝 CI 아님). ⟨RT n⟩ = 그 행. seed가 1·2·3이 아니면 괄호로 적었다. tome은 K=12·29에서 "teacher cost ×2.69 / ×1.16 of budget: not matched"로 표시돼 있다. 즉 tome에 유리한 비교다 (RT 173–174).

**CUB-200 (val acc)**
기준: CE 81.22 (seed 1,2,3, RT 151), Full KD 81.72 (seed 1,2,3, RT 155)

| K | maskedkd | rollout | lateroll | random | grid | center | tome | teacher_topk | trustfilt | trustmask_v1 |
|---|---|---|---|---|---|---|---|---|---|---|
| 12 | 78.28 ⟨RT162⟩ | 78.50 [+0.22] ⟨RT170⟩ | 78.78 [+0.50] ⟨RT159⟩ | 76.67 [-1.61] ⟨RT167⟩ | 76.06 [-2.22] ⟨RT156⟩ | 76.17 [-2.11] ⟨RT152⟩ | 79.83 [+1.55] ⟨RT173⟩ | 기록 없음 | 기록 없음 | 기록 없음 |
| 29 | 80.22 ⟨RT163⟩ | 80.44 [+0.22] ⟨RT171⟩ | 81.39 [+1.17] ⟨RT160⟩ | 74.94 [-5.28] ⟨RT168⟩ | 75.33 [-4.89] ⟨RT157⟩ | 78.28 [-1.94] ⟨RT153⟩ | 79.78 [-0.44] ⟨RT174⟩ | 기록 없음 | 80.89 [+0.67] ⟨RT176⟩ | 81.28 [+1.06] ⟨RT177⟩ |
| 49 | 81.67 ⟨RT164⟩ | 82.11 [+0.44] ⟨RT172⟩ | 82.17 [+0.50] ⟨RT161⟩ | 78.33 [-3.34] ⟨RT169⟩ | 78.06 [-3.61] ⟨RT158⟩ | 79.67 [-2.00] ⟨RT154⟩ | 79.67 [-2.00] ⟨RT175⟩ | 기록 없음 | 기록 없음 | 기록 없음 |
| 98 | 83.50 (seed 1) ⟨RT165⟩ | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 |

- K=12에서 모든 방법이 CE 81.22보다 낮다 (가린 teacher가 student를 해침, DAILY 7행).
- K=29에서 maskedkd보다 평균이 높은 것은 lateroll(+1.17), trustmask_v1(+1.06), trustfilt(+0.67), rollout(+0.22)이다. random·grid·center·tome은 낮다.

**FGVC-Aircraft (val acc)** — grid·center는 final에서 돌지 않았다. Core comparison에 "missing (needs >= 2 shared seeds)"로 남았다 (RT 246–247).
기준: CE 66.43 (seed 1,2,3, RT 311), Full KD 68.05 (seed 1,2,3, RT 313)

| K | maskedkd | rollout | lateroll | random | grid | center | tome | teacher_topk | trustfilt | trustmask_v1 |
|---|---|---|---|---|---|---|---|---|---|---|
| 12 | 62.62 ⟨RT315⟩ | 62.62 [+0.00] ⟨RT323⟩ | 기록 없음 | 63.14 [+0.52] ⟨RT320⟩ | 기록 없음 | 기록 없음 | 65.43 [+2.81] ⟨RT327⟩ | 기록 없음 | 63.90 [+1.28] ⟨RT329⟩ | 64.14 [+1.52] ⟨RT331⟩ |
| 29 | 65.29 ⟨RT316⟩ | 66.43 [+1.14] ⟨RT324⟩ | 66.29 [+1.00] ⟨RT314⟩ | 63.24 [-2.05] ⟨RT321⟩ | 기록 없음 | 기록 없음 | 66.19 [+0.90] ⟨RT328⟩ | 65.48 [+0.19] ⟨RT326⟩ | 65.57 [+0.28] ⟨RT330⟩ | 67.05 [+1.76] ⟨RT332⟩ |
| 49 | 66.95 ⟨RT317⟩ | 68.14 [+1.19] ⟨RT325⟩ | 기록 없음 | 65.52 [-1.43] ⟨RT322⟩ | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 |
| 98 | 67.43 ⟨RT318⟩ | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 |

**Waterbirds (val acc)**
기준: CE 89.8 (seed 1,2,3, RT 504), Full KD 91.16 (seed 1,2,3, RT 506)

| K | maskedkd | rollout | lateroll | random | grid | center | tome | teacher_topk | trustfilt | trustmask_v1 |
|---|---|---|---|---|---|---|---|---|---|---|
| 12 | 84.21 ⟨RT511⟩ | 88.10 [+3.89] ⟨RT518⟩ | 88.35 [+4.14] ⟨RT509⟩ | 83.85 [-0.36] ⟨RT516⟩ | 83.10 [-1.11] ⟨RT508⟩ | 88.69 [+4.48] ⟨RT505⟩ | 89.96 [+5.75] ⟨RT523⟩ | 88.80 [+4.59] ⟨RT521⟩ | 90.05 [+5.84] ⟨RT525⟩ | 87.93 [+3.72] ⟨RT527⟩ |
| 29 | 87.74 ⟨RT512⟩ | 89.57 [+1.83] ⟨RT519⟩ | 90.71 [+2.97] ⟨RT510⟩ | 81.57 (seed 1) [-6.17] ⟨RT517⟩ | 기록 없음 | 기록 없음 | 90.21 [+2.47] ⟨RT524⟩ | 89.71 [+1.97] ⟨RT522⟩ | 90.94 [+3.20] ⟨RT526⟩ | 90.60 [+2.86] ⟨RT528⟩ |
| 98 | 90.46 ⟨RT513⟩ | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 |

**Waterbirds (val WGA, 진단값 → 11-04부터 게이트 주 지표)**
기준: CE 68.42 (seed 1,2,3, RT 504), Full KD 67.42 (seed 1,2,3, RT 506)

| K | maskedkd | rollout | lateroll | random | grid | center | tome | teacher_topk | trustfilt | trustmask_v1 |
|---|---|---|---|---|---|---|---|---|---|---|
| 12 | 22.31 ⟨RT511⟩ | 50.88 [+28.57] ⟨RT518⟩ | 46.37 [+24.06] ⟨RT509⟩ | 37.34 [+15.03] ⟨RT516⟩ | 35.34 [+13.03] ⟨RT508⟩ | 53.64 [+31.33] ⟨RT505⟩ | 50.88 [+28.57] ⟨RT523⟩ | 57.64 [+35.33] ⟨RT521⟩ | 63.41 [+41.10] ⟨RT525⟩ | 44.86 [+22.55] ⟨RT527⟩ |
| 29 | 38.59 ⟨RT512⟩ | 62.16 [+23.57] ⟨RT519⟩ | 63.91 [+25.32] ⟨RT510⟩ | 30.83 (seed 1) [-7.76] ⟨RT517⟩ | 기록 없음 | 기록 없음 | 51.38 [+12.79] ⟨RT524⟩ | 64.41 [+25.82] ⟨RT522⟩ | 72.68 [+34.09] ⟨RT526⟩ | 62.40 [+23.81] ⟨RT528⟩ |
| 98 | 64.16 ⟨RT513⟩ | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 |

**cub_lt (전체 val acc)**
기준: CE 59.56 (seed 1,2,3, RT 713), Full KD 63.83 (seed 1,2,3, RT 715)

| K | maskedkd | rollout | lateroll | random | grid | center | tome | teacher_topk | trustfilt | trustmask_v1 |
|---|---|---|---|---|---|---|---|---|---|---|
| 20 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 61.33 ⟨RT724⟩ | 기록 없음 |
| 29 | 62.33 ⟨RT718⟩ | 64.56 [+2.23] ⟨RT721⟩ | 65.28 [+2.95] ⟨RT717⟩ | 55.83 (seed 1) [-6.50] ⟨RT720⟩ | 56.25 (seed 1,2) [-6.08] ⟨RT716⟩ | 61.83 (seed 1) [-0.50] ⟨RT714⟩ | 54.61 [-7.72] ⟨RT723⟩ | 63.39 [+1.06] ⟨RT722⟩ | 64.67 [+2.34] ⟨RT725⟩ | 65.83 [+3.50] ⟨RT728⟩ |

**cub_lt (tail 정확도 = metrics `wga`, 게이트 2 주 지표)**
기준: CE 38.22 (seed 1,2,3, RT 713), Full KD 46.33 (seed 1,2,3, RT 715)

| K | maskedkd | rollout | lateroll | random | grid | center | tome | teacher_topk | trustfilt | trustmask_v1 |
|---|---|---|---|---|---|---|---|---|---|---|
| 20 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 기록 없음 | 42.89 ⟨RT724⟩ | 기록 없음 |
| 29 | 44.00 ⟨RT718⟩ | 48.78 [+4.78] ⟨RT721⟩ | 49.78 [+5.78] ⟨RT717⟩ | 36.00 (seed 1) [-8.00] ⟨RT720⟩ | 35.50 (seed 1,2) [-8.50] ⟨RT716⟩ | 43.33 (seed 1) [-0.67] ⟨RT714⟩ | 29.33 [-14.67] ⟨RT723⟩ | 46.11 [+2.11] ⟨RT722⟩ | 47.33 [+3.33] ⟨RT725⟩ | 50.33 [+6.33] ⟨RT728⟩ |

**Caltech-256 (held-out)**: 관문 run 3개뿐이다. CE 83.31, Full 84.35, maskedkd@98 83.81 (RT 602–604). 후보 방법은 한 번도 제출되지 않았다 (20:50 KST 계획이 23:30 KST에 보류, 01:40 KST에 취소, QUEUE 254·259행).

### 3.4 harness 짝 비교 (Core comparison, 짝 95% CI)

**CUB (RT 43–98)**
- lateroll@12 − maskedkd +0.50 [−0.60, +1.60] 차이 없음. − tome −1.06 [−1.53, −0.58] **LOSS**. − full −2.94 [−6.79, +0.90] (RT 43–49).
- lateroll@29 − maskedkd **+1.17 [+0.75, +1.58] WIN**. − rollout +0.94 [+0.71, +1.18] WIN. − tome +1.61 [+1.37, +1.85] WIN. − grid +6.06, − center +3.11, − random +6.44 WIN. − full −0.33 [−2.23, +1.56] (RT 51–57).
  - 모두 promotion threshold 1.92 아래 (AUDIT 767).
  - Parent check(screen seed 0)는 lateroll@29 − rollout +0.50 → UNPROVEN (RT 105).
- lateroll@49 − maskedkd +0.50 [−2.73, +3.73], − rollout +0.06 [−3.05, +3.16] 차이 없음 (RT 59–60).
- trustfilt@29 − maskedkd +0.67 [−2.32, +3.65], trustmask_v1@29 +1.06 [−1.03, +3.14], v2 +0.94 [−1.99, +3.88], v2r +1.06 [−1.03, +3.14]. 모두 차이 없음 (RT 67, 75, 83, 91).
- trustmask_v2r@29 − full −0.44 [−0.68, −0.21] LOSS (RT 97).

**Aircraft (RT 243–290)**
- lateroll@29 − maskedkd +1.00 [−3.97, +5.97], − rollout **−0.14** [−3.53, +3.24] (CUB에서 고른 lateroll이 이전되지 않음, QUEUE 140행 "CUB 특화").
- trustmask_v1@29 − maskedkd +1.76 [−2.50, +6.03], − rollout +0.62 [−1.17, +2.41]. trustfilt@29 − rollout −0.86 [−1.92, +0.21].
- K=12: v1 − maskedkd +1.52 [−0.97, +4.02], v1 − tome −1.29 [−4.67, +2.10], trustfilt@12 − full −4.14 LOSS.
- trustmask_v2@29는 seed 1·2뿐이다: − maskedkd +1.29 [−24.13, +26.70] (RT 283).

**Waterbirds acc (RT 375–446)**
- suffdisc@12 − maskedkd +5.42 [+4.18, +6.66] WIN. − rollout +1.53 [−2.52, +5.58], − tome −0.33 [−2.57, +1.91], − center +0.95 [−0.79, +2.68] 차이 없음. 비용 1.49배 (RT 407–413).
- gradroll@12 − maskedkd +3.78 WIN, − full −3.17 LOSS, − rollout −0.11 (RT 375–381).
- lateroll@29 − maskedkd +2.97 [+1.25, +4.70], − rollout +1.14 [+0.10, +2.18] WIN (RT 391–392).
- trustfilt@29 − maskedkd +3.20, − rollout +1.36 WIN. trustmask_v1@29 − maskedkd +2.86 [+2.27, +3.46] WIN (RT 423–424, 439).
- trustmask_v1@12 − trustfilt@12 −2.11 LOSS, − center −0.75 LOSS (RT 435, 438).
- 같은 K의 grid·center·random final이 K=29에 없어 "missing"인 항목이 많다 (RT 394–396 등). 그래서 CLAIM_REFS 6개를 모두 이긴다는 조건은 Waterbirds K=29에서 원리상 판정할 수 없었다.

**cub_lt acc (RT 633–688)**
- lateroll@29 − maskedkd +2.94 [+0.90, +4.99] WIN. − rollout +0.72 [−2.62, +4.07].
- trustmask_v1@29 − maskedkd +3.50 [+0.60, +6.40] WIN.
- maskedkd_frozen − maskedkd −1.22 [−1.85, −0.59] LOSS.
- tome은 거의 모두에게 진다 (예: v1 − tome +11.22).

### 3.5 주 지표 (Primary metric) 상태

주 지표 = Full KD 대비 허용 오차 안에 드는 최소 평균 teacher 토큰 수 (seed 3개 이상만 claim-grade, AGENT_PROMPT 7행).

| 데이터셋·tier | 허용 오차 | claim-grade 결과 | 근거 |
|---|---|---|---|
| CUB final | 0.25 | lateroll 49, maskedkd 49, rollout 49 (모두 같다) | RT 117–121 |
| CUB screen | 0.68 | lateroll 29, maskedkd 98, mk_halfkd 98 | RT 124–128 |
| Aircraft final | 0.81 | rollout 49, maskedkd 98 | RT 296–299 |
| Waterbirds final | 0.68 | lateroll 29, trustfilt 29, trustmask_v1 29 (K 격자 12·29뿐이라 격자 값) | RT 462–466 |
| Waterbirds screen | 0.71 | trustfilt 20, lateroll 29, suffdisc 29, trustfilt_attn 29, center 49, maskedkd 98 | RT 468–475 |
| cub_lt final | 1.00 | lateroll, rollout, teacher_topk, trustfilt, trustfilt_attn, trustmask_v1 모두 29 (maskedkd는 목록에 없음) | RT 694–701 |
| Caltech final | 0.52 | 없음 | RT 589–591 |

- **CUB final에서 lateroll은 "더 적은 토큰으로 같은 정확도"를 보이지 못했다** (AUDIT 1057). screen에서는 lateroll 29 대 maskedkd 98이었지만, final 허용 오차가 0.25로 줄자 차이가 사라졌다.
- 주 지표에 대해 감사를 받은 주장은 하나도 없다.

### 3.6 토큰 선택이 중요한 곳 (screen seed 0, 단일 seed)

- CUB (RT 133–136):
  - K=29: maskedkd 79.17, rollout 80.83, random 74.00, grid 74.50, center 79.00, tome 79.67 (Full 82.17).
  - K=12: maskedkd 76.00, rollout 78.33, random 75.33, grid 74.33, center 76.00, tome 78.17.
- Waterbirds (RT 481–483):
  - K=12: maskedkd 85.15 / WGA 23.3, rollout 87.24/45.1, random 83.49/33.8, grid 83.90/35.3, center 88.74/56.4, tome 88.99/48.1 (Full 90.66/65.4).

### 3.7 탐색량 (Search effort, screen config 수)

- CUB 14 configs: lateroll 5, sinkfree 3, mix_dyn 2, align_dyn·trustfilt·mk_halfkd·kdhist_dyn 각 1 (RT 138–146).
- Waterbirds 20 configs: suffdisc 4, priorroll·midattn·trustfilt·gradroll 각 2, 그 밖 각 1 (RT 485–499).
- Aircraft·Caltech·cub_lt 0 (final만 돌림).

### 3.8 final 전체 행 (run id 포함, RT에서 그대로)

**CUB**
| RT 행 | 방법 | sel_args | K | 평균 남긴 수 | seed | val acc (평균±sd) | WGA/tail | 총 GFLOPs/img | run id |
|---|---|---|---|---|---|---|---|---|---|
| 151 | ce | - | 0 | None | 1,2,3 | 81.22 ± 0.54 | - | 7.64 | final_ce_k0_s3_1103_013646_bb9a final_ce_k0_s2_1103_013642_841b cub_final_ce_k0_s1_1030_153055_1256 |
| 152 | center | - | 12 | 12.0 | 1,2,3 | 76.17 ± 0.17 | - | 10.09 | final_center_k12_s2_1102_232847_3d41 final_center_k12_s1_1102_225104_539f final_center_k12_s3_1102_235618_722f |
| 153 | center | - | 29 | 29.0 | 1,2,3 | 78.28 ± 1.08 | - | 13.00 | final_center_k29_s3_1101_140937_62e7 final_center_k29_s1_1101_104303_c1f7 final_center_k29_s2_1101_125958_d08b |
| 154 | center | - | 49 | 49.0 | 1,2,3 | 79.67 ± 0.88 | - | 16.46 | final_center_k49_s2_1102_043001_d845 final_center_k49_s1_1102_034050_dbd2 final_center_k49_s3_1102_153530_7a3d |
| 155 | full | - | 196 | 196.0 | 1,2,3 | 81.72 ± 1.64 | - | 42.77 | final_full_k196_s2_1101_125958_cc04 final_full_k196_s3_1101_140937_e8fa cub_final_full_k196_s1_1030_153055_d87b |
| 156 | grid | - | 12 | 12.0 | 1,2,3 | 76.06 ± 0.84 | - | 10.09 | final_grid_k12_s3_1102_235618_ee11 final_grid_k12_s1_1102_225104_b379 final_grid_k12_s2_1102_232847_19e5 |
| 157 | grid | - | 29 | 29.0 | 1,2,3 | 75.33 ± 0.60 | - | 13.00 | final_grid_k29_s1_1101_104303_0ce5 final_grid_k29_s2_1101_125958_44d7 final_grid_k29_s3_1101_140937_8b9f |
| 158 | grid | - | 49 | 49.0 | 1,2,3 | 78.06 ± 0.38 | - | 16.46 | final_grid_k49_s2_1102_043001_e20e final_grid_k49_s3_1102_153530_d0e5 final_grid_k49_s1_1102_034050_f172 |
| 159 | lateroll@69541b | - | 12 | 12.0 | 1,2,3 | 78.78 ± 0.10 | - | 10.08 | final_lateroll_k12_s3_1102_235618_322a final_lateroll_k12_s2_1102_232847_70cb final_lateroll_k12_s1_1102_225104_b47e |
| 160 | lateroll@69541b | - | 29 | 29.0 | 1,2,3 | 81.39 ± 1.00 | - | 12.99 | final_lateroll_k29_s2_1101_125958_6470 final_lateroll_k29_s1_1101_104303_ef38 final_lateroll_k29_s3_1101_140937_ec98 |
| 161 | lateroll@69541b | - | 49 | 49.0 | 1,2,3 | 82.17 ± 0.29 | - | 16.45 | final_lateroll_k49_s2_1102_043001_b758 final_lateroll_k49_s1_1102_034050_9f5a final_lateroll_k49_s3_1102_153530_c96e |
| 162 | maskedkd | - | 12 | 12.0 | 1,2,3 | 78.28 ± 0.48 | - | 10.07 | cub_final_maskedkd_k12_s2_1031_103004_2d8c cub_final_maskedkd_k12_s3_1031_103017_3c57 final_maskedkd_k12_s1_1102_225104_7267 |
| 163 | maskedkd | - | 29 | 29.0 | 1,2,3 | 80.22 ± 1.08 | - | 12.99 | final_maskedkd_k29_s3_1101_140937_b00f final_maskedkd_k29_s2_1101_125958_5b02 final_maskedkd_k29_s1_1101_104303_b676 |
| 164 | maskedkd | - | 49 | 49.0 | 1,2,3 | 81.67 ± 1.17 | - | 16.44 | final_maskedkd_k49_s3_1102_153530_68ef final_maskedkd_k49_s2_1102_043001_cd83 final_maskedkd_k49_s1_1102_034050_d0b8 |
| 165 | maskedkd | - | 98 | 98.0 | 1 | 83.50 ± 0.00 | - | 25.04 | cub_final_maskedkd_k98_s1_1030_153055_cdbc |
| 166 | rand_alloc | - | 29 | 29.0 | 1,2,3 | 80.56 ± 0.69 | - | 12.99 | final_rand_alloc_k29_s3_1103_100031_f4ab final_rand_alloc_k29_s2_1103_100027_fe35 final_rand_alloc_k29_s1_1103_100019_837a |
| 167 | random | - | 12 | 12.0 | 1,2,3 | 76.67 ± 0.60 | - | 10.09 | cub_final_random_k12_s2_1031_103009_1917 final_random_k12_s3_1102_235618_869b final_random_k12_s1_1102_225104_c1a9 |
| 168 | random | - | 29 | 29.0 | 1,2,3 | 74.94 ± 0.25 | - | 13.00 | final_random_k29_s3_1101_140937_24cb final_random_k29_s1_1101_104303_9664 final_random_k29_s2_1101_125958_9495 |
| 169 | random | - | 49 | 49.0 | 1,2,3 | 78.33 ± 0.87 | - | 16.46 | final_random_k49_s1_1102_034050_5828 final_random_k49_s3_1102_153530_ccb4 final_random_k49_s2_1102_043001_3091 |
| 170 | rollout | - | 12 | 12.0 | 1,2,3 | 78.50 ± 0.73 | - | 10.08 | cub_final_rollout_k12_s3_1031_103013_2dcf cub_final_rollout_k12_s2_1031_102956_fadd final_rollout_k12_s1_1102_225104_31a8 |
| 171 | rollout | - | 29 | 29.0 | 1,2,3 | 80.44 ± 1.02 | - | 12.99 | final_rollout_k29_s1_1101_104303_3861 final_rollout_k29_s2_1101_125958_2ad2 final_rollout_k29_s3_1101_140937_8573 |
| 172 | rollout | - | 49 | 49.0 | 1,2,3 | 82.11 ± 1.13 | - | 16.45 | final_rollout_k49_s1_1102_034050_c1e4 final_rollout_k49_s2_1102_043001_2aed final_rollout_k49_s3_1102_153530_4395 |
| 173 | tome (teacher cost x2.69 of budget: not matched) | - | 12 | 12.0 | 1,2,3 | 79.83 ± 0.29 | - | 12.00 | final_tome_k12_s1_1102_225104_3037 final_tome_k12_s3_1102_235618_333a final_tome_k12_s2_1102_232847_341f |
| 174 | tome (teacher cost x1.16 of budget: not matched) | - | 29 | 29.0 | 1,2,3 | 79.78 ± 1.02 | - | 12.00 | final_tome_k29_s1_1101_104303_ff82 final_tome_k29_s3_1101_140937_cdbb final_tome_k29_s2_1101_125958_ab06 |
| 175 | tome | - | 49 | 49.0 | 1,2,3 | 79.67 ± 0.83 | - | 14.50 | final_tome_k49_s2_1102_043001_61ab final_tome_k49_s3_1102_153530_f477 final_tome_k49_s1_1102_034050_9b6d |
| 176 | trustfilt@27da28 | - | 29 | 29.0 | 1,2,3 | 80.89 ± 0.25 | - | 13.34 | final_trustfilt_k29_s2_1103_095842_42fd final_trustfilt_k29_s3_1103_095847_a7af final_trustfilt_k29_s1_1103_095835_0073 |
| 177 | trustmask_v1@8186a4 | - | 29 | 29.0 | 1,2,3 | 81.28 ± 0.25 | - | 13.34 | final_trustmask_v1_k29_s2_1103_095842_a161 final_trustmask_v1_k29_s3_1103_095847_3c94 final_trustmask_v1_k29_s1_1103_095834_2518 |
| 178 | trustmask_v2@b2c3bb | - | 29 | 29.0 | 1,2,3 | 81.17 ± 0.93 | - | 13.34 | final_trustmask_v2_k29_s1_1103_095927_e7db final_trustmask_v2_k29_s3_1103_095936_ddb7 final_trustmask_v2_k29_s2_1103_095932_58e7 |
| 179 | trustmask_v2r@ef2d38 | - | 29 | 29.0 | 1,2,3 | 81.28 ± 1.70 | - | 13.34 | final_trustmask_v2r_k29_s3_1103_095950_3bf0 final_trustmask_v2r_k29_s2_1103_095946_94d8 final_trustmask_v2r_k29_s1_1103_095941_713b |

**Aircraft**
| RT 행 | 방법 | sel_args | K | 평균 남긴 수 | seed | val acc (평균±sd) | WGA/tail | 총 GFLOPs/img | run id |
|---|---|---|---|---|---|---|---|---|---|
| 311 | ce | - | 0 | None | 1,2,3 | 66.43 ± 0.43 | - | 7.64 | aircraft_final_ce_k0_s2_1102_132227_80b7 aircraft_final_ce_k0_s3_1102_132227_55cb aircraft_final_ce_k0_s1_1102_123044_6d5f |
| 312 | ent_weight | - | 29 | 29.0 | 1,2,3 | 66.48 ± 1.47 | - | 12.99 | aircraft_final_ent_weight_k29_s2_1103_083831_e884 aircraft_final_ent_weight_k29_s1_1103_083827_9ace aircraft_final_ent_weight_k29_s3_1103_083836_6aea |
| 313 | full | - | 196 | 196.0 | 1,2,3 | 68.05 ± 0.54 | - | 42.77 | aircraft_final_full_k196_s1_1102_123044_ed5d aircraft_final_full_k196_s3_1102_132227_69cc aircraft_final_full_k196_s2_1102_132227_123b |
| 314 | lateroll@69541b | - | 29 | 29.0 | 1,2,3 | 66.29 ± 1.78 | - | 12.99 | aircraft_final_lateroll_k29_s1_1103_065756_f0d9 aircraft_final_lateroll_k29_s3_1103_065805_2130 aircraft_final_lateroll_k29_s2_1103_065801_38e1 |
| 315 | maskedkd | - | 12 | 12.0 | 1,2,3 | 62.62 ± 0.33 | - | 10.07 | aircraft_final_maskedkd_k12_s1_1102_132227_f01c aircraft_final_maskedkd_k12_s3_1103_024931_458c aircraft_final_maskedkd_k12_s2_1103_024925_555b |
| 316 | maskedkd | - | 29 | 29.0 | 1,2,3 | 65.29 ± 1.25 | - | 12.99 | aircraft_final_maskedkd_k29_s2_1102_180321_52e2 aircraft_final_maskedkd_k29_s3_1102_180336_347e aircraft_final_maskedkd_k29_s1_1102_132227_6542 |
| 317 | maskedkd | - | 49 | 49.0 | 1,2,3 | 66.95 ± 1.76 | - | 16.44 | aircraft_final_maskedkd_k49_s3_1102_193521_573d aircraft_final_maskedkd_k49_s1_1102_193509_429e aircraft_final_maskedkd_k49_s2_1102_193516_9d71 |
| 318 | maskedkd | - | 98 | 98.0 | 1,2,3 | 67.43 ± 0.62 | - | 25.04 | aircraft_final_maskedkd_k98_s2_1102_132227_2f10 aircraft_final_maskedkd_k98_s1_1102_123044_bd9b aircraft_final_maskedkd_k98_s3_1102_132227_c979 |
| 319 | oracle | - | 12 | 12.0 | 1 | 63.71 ± 0.00 | - | 45.21 | aircraft_final_oracle_k12_s1_1102_132227_86cd |
| 320 | random | - | 12 | 12.0 | 1,2,3 | 63.14 ± 1.17 | - | 10.09 | aircraft_final_random_k12_s3_1103_024939_6b93 aircraft_final_random_k12_s2_1103_024935_e173 aircraft_final_random_k12_s1_1102_132227_c818 |
| 321 | random | - | 29 | 29.0 | 1,2,3 | 63.24 ± 0.91 | - | 13.00 | aircraft_final_random_k29_s2_1103_042255_db43 aircraft_final_random_k29_s3_1103_042259_2272 aircraft_final_random_k29_s1_1102_132227_7454 |
| 322 | random | - | 49 | 49.0 | 1,2,3 | 65.52 ± 1.07 | - | 16.46 | aircraft_final_random_k49_s3_1103_051949_322a aircraft_final_random_k49_s2_1103_051945_0e0b aircraft_final_random_k49_s1_1103_051941_6b71 |
| 323 | rollout | - | 12 | 12.0 | 1,2,3 | 62.62 ± 0.46 | - | 10.08 | aircraft_final_rollout_k12_s3_1103_024948_a6c2 aircraft_final_rollout_k12_s2_1103_024944_52f8 aircraft_final_rollout_k12_s1_1102_132227_d6d1 |
| 324 | rollout | - | 29 | 29.0 | 1,2,3 | 66.43 ± 0.52 | - | 12.99 | aircraft_final_rollout_k29_s1_1102_132227_c3d7 aircraft_final_rollout_k29_s3_1102_180341_8606 aircraft_final_rollout_k29_s2_1102_180325_20b6 |
| 325 | rollout | - | 49 | 49.0 | 1,2,3 | 68.14 ± 0.87 | - | 16.45 | aircraft_final_rollout_k49_s1_1103_051925_1dd0 aircraft_final_rollout_k49_s3_1103_051937_47c7 aircraft_final_rollout_k49_s2_1103_051932_f37d |
| 326 | teacher_topk | - | 29 | 29.0 | 1,2,3 | 65.48 ± 0.86 | - | 13.36 | aircraft_final_teacher_topk_k29_s3_1103_074603_470b aircraft_final_teacher_topk_k29_s2_1103_074559_69a5 aircraft_final_teacher_topk_k29_s1_1103_074554_cd8b |
| 327 | tome (teacher cost x2.69 of budget: not matched) | - | 12 | 12.0 | 1,2,3 | 65.43 ± 0.52 | - | 12.00 | aircraft_final_tome_k12_s2_1103_093020_84da aircraft_final_tome_k12_s3_1103_093025_0e5e aircraft_final_tome_k12_s1_1102_132227_991f |
| 328 | tome (teacher cost x1.16 of budget: not matched) | - | 29 | 29.0 | 1,2,3 | 66.19 ± 0.33 | - | 12.00 | aircraft_final_tome_k29_s1_1102_132227_ccc7 aircraft_final_tome_k29_s2_1102_180330_3c69 aircraft_final_tome_k29_s3_1102_180345_552f |
| 329 | trustfilt@27da28 | - | 12 | 12.0 | 1,2,3 | 63.90 ± 1.41 | - | 10.43 | aircraft_final_trustfilt_k12_s3_1103_093025_5a85 aircraft_final_trustfilt_k12_s1_1103_093013_2336 aircraft_final_trustfilt_k12_s2_1103_093020_1091 |
| 330 | trustfilt@27da28 | - | 29 | 29.0 | 1,2,3 | 65.57 ± 0.94 | - | 13.35 | aircraft_final_trustfilt_k29_s2_1103_074535_db76 aircraft_final_trustfilt_k29_s3_1103_074540_2203 aircraft_final_trustfilt_k29_s1_1103_074527_357e |
| 331 | trustmask_v1@8186a4 | - | 12 | 12.0 | 1,2,3 | 64.14 ± 1.03 | - | 10.43 | aircraft_final_trustmask_v1_k12_s2_1103_093020_777f aircraft_final_trustmask_v1_k12_s1_1103_093013_330f aircraft_final_trustmask_v1_k12_s3_1103_093025_7076 |
| 332 | trustmask_v1@8186a4 | - | 29 | 29.0 | 1,2,3 | 67.05 ± 0.70 | - | 13.35 | aircraft_final_trustmask_v1_k29_s3_1103_083822_5bcd aircraft_final_trustmask_v1_k29_s2_1103_083818_f341 aircraft_final_trustmask_v1_k29_s1_1103_083809_92a4 |
| 333 | trustmask_v2@b2c3bb | - | 29 | 29.0 | 1,2 | 66.86 ± 1.21 | - | 13.35 | aircraft_final_trustmask_v2_k29_s1_1103_095851_4cd0 aircraft_final_trustmask_v2_k29_s2_1103_095900_c4a8 |

**Waterbirds**
| RT 행 | 방법 | sel_args | K | 평균 남긴 수 | seed | val acc (평균±sd) | WGA/tail | 총 GFLOPs/img | run id |
|---|---|---|---|---|---|---|---|---|---|
| 504 | ce | - | 0 | None | 1,2,3 | 89.80 ± 0.56 | 68.42 ± 0.75 | 7.64 | waterbirds_final_ce_k0_s1_1031_130203_4b89 waterbirds_final_ce_k0_s3_1031_201502_f7a9 waterbirds_final_ce_k0_s2_1031_201229_603c |
| 505 | center | - | 12 | 12.0 | 1,2,3 | 88.69 ± 0.43 | 53.64 ± 1.57 | 10.09 | final_center_k12_s1_1030_201811_341b final_center_k12_s3_1030_220958_413c final_center_k12_s2_1030_212126_5486 |
| 506 | full | - | 196 | 196.0 | 1,2,3 | 91.16 ± 0.52 | 67.42 ± 0.43 | 42.77 | final_full_k196_s1_1030_201811_b764 final_full_k196_s2_1030_212126_a1dc final_full_k196_s3_1030_220958_8d7e |
| 507 | gradroll@4f3962 | - | 12 | 12.0 | 1,2,3 | 87.99 ± 0.42 | 59.15 ± 6.31 | 12.81 | final_gradroll_k12_s3_1030_220958_176b final_gradroll_k12_s1_1030_201811_faf0 final_gradroll_k12_s2_1030_212126_da50 |
| 508 | grid | - | 12 | 12.0 | 1,2,3 | 83.10 ± 0.84 | 35.34 ± 0.00 | 10.09 | final_grid_k12_s2_1030_212126_9336 final_grid_k12_s3_1030_220958_14eb final_grid_k12_s1_1030_201811_dc71 |
| 509 | lateroll@69541b | - | 12 | 12.0 | 1,2,3 | 88.35 ± 0.41 | 46.37 ± 3.56 | 10.07 | waterbirds_final_lateroll_k12_s2_1104_025021_d386 waterbirds_final_lateroll_k12_s1_1104_025017_463f waterbirds_final_lateroll_k12_s3_1104_025026_0de9 |
| 510 | lateroll@69541b | - | 29 | 29.0 | 1,2,3 | 90.71 ± 0.29 | 63.91 ± 1.99 | 12.99 | waterbirds_final_lateroll_k29_s1_1104_025003_b396 waterbirds_final_lateroll_k29_s3_1104_025012_629b waterbirds_final_lateroll_k29_s2_1104_025008_c94e |
| 511 | maskedkd | - | 12 | 12.0 | 1,2,3 | 84.21 ± 0.05 | 22.31 ± 1.15 | 10.07 | final_maskedkd_k12_s1_1030_201811_e49a final_maskedkd_k12_s2_1030_212126_ad00 final_maskedkd_k12_s3_1030_220958_cc4e |
| 512 | maskedkd | - | 29 | 29.0 | 1,2,3 | 87.74 ± 0.55 | 38.59 ± 1.74 | 12.99 | waterbirds_final_maskedkd_k29_s2_1103_170931_92bd waterbirds_final_maskedkd_k29_s1_1031_201502_4be8 waterbirds_final_maskedkd_k29_s3_1103_170935_907a |
| 513 | maskedkd | - | 98 | 98.0 | 1,2,3 | 90.46 ± 0.39 | 64.16 ± 2.42 | 25.04 | waterbirds_final_maskedkd_k98_s3_1031_201502_0f31 waterbirds_final_maskedkd_k98_s1_1031_130203_5bef waterbirds_final_maskedkd_k98_s2_1031_201502_95ac |
| 514 | maskedkd_frozen@0f7bcc | - | 29 | 29.0 | 1,2,3 | 89.13 ± 0.59 | 61.40 ± 2.64 | 15.36 | waterbirds_final_maskedkd_frozen_k29_s2_1103_171026_2b13 waterbirds_final_maskedkd_frozen_k29_s3_1103_171031_b65e waterbirds_final_maskedkd_frozen_k29_s1_1103_171021_f885 |
| 515 | oracle | - | 12 | 12.0 | 1 | 88.24 ± 0.00 | 52.63 ± 0.00 | 45.21 | waterbirds_final_oracle_k12_s1_1031_201502_7b51 |
| 516 | random | - | 12 | 12.0 | 1,2,3 | 83.85 ± 0.91 | 37.34 ± 1.89 | 10.09 | final_random_k12_s2_1030_212126_b5bc final_random_k12_s1_1030_201811_19bf final_random_k12_s3_1030_220958_e1db |
| 517 | random | - | 29 | 29.0 | 1 | 81.57 ± 0.00 | 30.83 ± 0.00 | 13.00 | waterbirds_final_random_k29_s1_1031_201502_830c |
| 518 | rollout | - | 12 | 12.0 | 1,2,3 | 88.10 ± 1.17 | 50.88 ± 1.74 | 10.08 | final_rollout_k12_s1_1030_201811_6293 final_rollout_k12_s3_1030_220958_d961 final_rollout_k12_s2_1030_212126_33d1 |
| 519 | rollout | - | 29 | 29.0 | 1,2,3 | 89.57 ± 0.65 | 62.16 ± 2.42 | 12.99 | waterbirds_final_rollout_k29_s2_1103_170940_2b72 waterbirds_final_rollout_k29_s1_1031_201502_e135 waterbirds_final_rollout_k29_s3_1103_170944_dd2c |
| 520 | suffdisc@0f0600 | - | 12 | 12.0 | 1,2,3 | 89.63 ± 0.46 | 62.40 ± 2.60 | 15.02 | final_suffdisc_k12_s3_1031_002453_9ebe final_suffdisc_k12_s1_1031_002441_5d86 final_suffdisc_k12_s2_1031_002448_664e |
| 521 | teacher_topk | - | 12 | 12.0 | 1,2,3 | 88.80 ± 0.42 | 57.64 ± 3.04 | 10.44 | waterbirds_final_teacher_topk_k12_s2_1103_171051_3651 waterbirds_final_teacher_topk_k12_s1_1103_171046_0a7d waterbirds_final_teacher_topk_k12_s3_1103_171055_5959 |
| 522 | teacher_topk | - | 29 | 29.0 | 1,2,3 | 89.71 ± 0.21 | 64.41 ± 0.43 | 13.36 | waterbirds_final_teacher_topk_k29_s1_1103_170914_f015 waterbirds_final_teacher_topk_k29_s3_1103_170923_d12a waterbirds_final_teacher_topk_k29_s2_1103_170918_4535 |
| 523 | tome (teacher cost x2.69 of budget: not matched) | - | 12 | 12.0 | 1,2,3 | 89.96 ± 0.46 | 50.88 ± 1.89 | 12.00 | final_tome_k12_s2_1030_212126_9500 final_tome_k12_s3_1030_220958_918a final_tome_k12_s1_1030_201811_9fb4 |
| 524 | tome (teacher cost x1.16 of budget: not matched) | - | 29 | 29.0 | 1,2,3 | 90.21 ± 0.61 | 51.38 ± 3.13 | 12.00 | waterbirds_final_tome_k29_s3_1103_234734_fbbf waterbirds_final_tome_k29_s1_1031_201502_610a waterbirds_final_tome_k29_s2_1103_234725_3539 |
| 525 | trustfilt@27da28 | - | 12 | 12.0 | 1,2,3 | 90.05 ± 0.43 | 63.41 ± 2.42 | 10.43 | waterbirds_final_trustfilt_k12_s3_1103_171144_fdb5 waterbirds_final_trustfilt_k12_s2_1103_171139_aea5 waterbirds_final_trustfilt_k12_s1_1103_171135_cb3a |
| 526 | trustfilt@27da28 | - | 29 | 29.0 | 1,2,3 | 90.94 ± 0.54 | 72.68 ± 0.87 | 13.35 | waterbirds_final_trustfilt_k29_s2_1103_171126_b33d waterbirds_final_trustfilt_k29_s3_1103_171130_db65 waterbirds_final_trustfilt_k29_s1_1103_171121_24be |
| 527 | trustmask_v1@8186a4 | - | 12 | 12.0 | 1,2,3 | 87.93 ± 0.47 | 44.86 ± 4.59 | 10.43 | waterbirds_final_trustmask_v1_k12_s3_1103_171109_331a waterbirds_final_trustmask_v1_k12_s1_1103_171059_cd8d waterbirds_final_trustmask_v1_k12_s2_1103_171104_150e |
| 528 | trustmask_v1@8186a4 | - | 29 | 29.0 | 1,2,3 | 90.60 ± 0.63 | 62.40 ± 1.99 | 13.35 | waterbirds_final_trustmask_v1_k29_s1_1103_170855_2e3c waterbirds_final_trustmask_v1_k29_s2_1103_170951_279c waterbirds_final_trustmask_v1_k29_s3_1103_170956_fdca |

**cub_lt** (WGA 열 = tail 정확도)
| RT 행 | 방법 | sel_args | K | 평균 남긴 수 | seed | val acc (평균±sd) | WGA/tail | 총 GFLOPs/img | run id |
|---|---|---|---|---|---|---|---|---|---|
| 713 | ce | - | 0 | None | 1,2,3 | 59.56 ± 1.46 | 38.22 ± 3.03 | 7.64 | cub_lt_final_ce_k0_s3_1103_234720_e74b cub_lt_final_ce_k0_s2_1103_234700_71de cub_lt_final_ce_k0_s1_1103_234642_ee32 |
| 714 | center | - | 29 | 29.0 | 1 | 61.83 ± 0.00 | 43.33 ± 0.00 | 13.00 | cub_lt_final_center_k29_s1_1104_084157_57ad |
| 715 | full | - | 196 | 196.0 | 1,2,3 | 63.83 ± 1.50 | 46.33 ± 2.73 | 42.77 | cub_lt_final_full_k196_s3_1103_234704_3d84 cub_lt_final_full_k196_s2_1103_234647_7b36 cub_lt_final_full_k196_s1_1103_234609_88d5 |
| 716 | grid | - | 29 | 29.0 | 1,2 | 56.25 ± 2.47 | 35.50 ± 3.54 | 13.00 | cub_lt_final_grid_k29_s1_1104_074618_a6a8 cub_lt_final_grid_k29_s2_1104_113520_5a1e |
| 717 | lateroll@69541b | - | 29 | 29.0 | 1,2,3 | 65.28 ± 1.00 | 49.78 ± 1.71 | 12.99 | cub_lt_final_lateroll_k29_s3_1104_084209_a3f8 cub_lt_final_lateroll_k29_s1_1104_084157_2b15 cub_lt_final_lateroll_k29_s2_1104_084204_9f09 |
| 718 | maskedkd | - | 29 | 29.0 | 1,2,3 | 62.33 ± 0.50 | 44.00 ± 0.00 | 12.99 | cub_lt_final_maskedkd_k29_s1_1103_234609_76d1 cub_lt_final_maskedkd_k29_s2_1103_234647_0c6c cub_lt_final_maskedkd_k29_s3_1103_234704_b28b |
| 719 | maskedkd_frozen@0f7bcc | - | 29 | 29.0 | 1,2,3 | 61.11 ± 0.75 | 41.78 ± 1.39 | 15.36 | cub_lt_final_maskedkd_frozen_k29_s3_1104_074627_dd2d cub_lt_final_maskedkd_frozen_k29_s2_1104_074622_647c cub_lt_final_maskedkd_frozen_k29_s1_1104_074618_8245 |
| 720 | random | - | 29 | 29.0 | 1 | 55.83 ± 0.00 | 36.00 ± 0.00 | 13.00 | cub_lt_final_random_k29_s1_1104_103758_b521 |
| 721 | rollout | - | 29 | 29.0 | 1,2,3 | 64.56 ± 0.79 | 48.78 ± 1.26 | 12.99 | cub_lt_final_rollout_k29_s3_1103_234704_0edf cub_lt_final_rollout_k29_s1_1103_234609_8382 cub_lt_final_rollout_k29_s2_1103_234647_9b4c |
| 722 | teacher_topk | - | 29 | 29.0 | 1,2,3 | 63.39 ± 1.51 | 46.11 ± 2.71 | 13.35 | cub_lt_final_teacher_topk_k29_s1_1103_234627_9ef0 cub_lt_final_teacher_topk_k29_s2_1103_234655_cfa0 cub_lt_final_teacher_topk_k29_s3_1103_234716_6d91 |
| 723 | tome (teacher cost x1.16 of budget: not matched) | - | 29 | 29.0 | 1,2,3 | 54.61 ± 0.38 | 29.33 ± 0.88 | 12.00 | cub_lt_final_tome_k29_s2_1103_234647_6467 cub_lt_final_tome_k29_s3_1103_234704_41ee cub_lt_final_tome_k29_s1_1103_234609_6b58 |
| 724 | trustfilt@27da28 | - | 20 | 20.0 | 1,2,3 | 61.33 ± 0.73 | 42.89 ± 1.02 | 11.80 | cub_lt_final_trustfilt_k20_s1_1104_113537_fc0c cub_lt_final_trustfilt_k20_s2_1104_113550_3620 cub_lt_final_trustfilt_k20_s3_1104_113600_d7c8 |
| 725 | trustfilt@27da28 | - | 29 | 29.0 | 1,2,3 | 64.67 ± 1.89 | 47.33 ± 2.73 | 13.34 | cub_lt_final_trustfilt_k29_s1_1103_234609_dbe3 cub_lt_final_trustfilt_k29_s3_1103_234704_8732 cub_lt_final_trustfilt_k29_s2_1103_234647_43e9 |
| 726 | trustfilt_attn@8fd44d | - | 29 | 29.0 | 1,2,3 | 63.56 ± 1.46 | 47.22 ± 2.84 | 13.34 | cub_lt_final_trustfilt_attn_k29_s3_1104_103809_befb cub_lt_final_trustfilt_attn_k29_s1_1104_103757_81f3 cub_lt_final_trustfilt_attn_k29_s2_1104_103804_0d6e |
| 727 | trustfilt_pure@2e6797 | - | 29 | 12.8 | 1,2,3 | 61.56 ± 1.86 | 42.22 ± 3.98 | 10.54 | cub_lt_final_trustfilt_pure_k29_s2_1104_113520_6b99 cub_lt_final_trustfilt_pure_k29_s3_1104_113525_690f cub_lt_final_trustfilt_pure_k29_s1_1104_113513_79a8 |
| 728 | trustmask_v1@8186a4 | - | 29 | 29.0 | 1,2,3 | 65.83 ± 1.48 | 50.33 ± 1.85 | 13.34 | cub_lt_final_trustmask_v1_k29_s2_1103_234647_4e79 cub_lt_final_trustmask_v1_k29_s3_1103_234704_d748 cub_lt_final_trustmask_v1_k29_s1_1103_234609_10df |

**Caltech-256**
| RT 행 | 방법 | sel_args | K | 평균 남긴 수 | seed | val acc (평균±sd) | WGA/tail | 총 GFLOPs/img | run id |
|---|---|---|---|---|---|---|---|---|---|
| 602 | ce | - | 0 | None | 1 | 83.31 ± 0.00 | - | 7.64 | caltech256_final_ce_k0_s1_1103_123120_2db8 |
| 603 | full | - | 196 | 196.0 | 1 | 84.35 ± 0.00 | - | 42.77 | caltech256_final_full_k196_s1_1103_123120_d6de |
| 604 | maskedkd | - | 98 | 98.0 | 1 | 83.81 ± 0.00 | - | 25.04 | caltech256_final_maskedkd_k98_s1_1103_123120_9e43 |

### 3.9 screen 전체 행 (run id 포함, 데이터셋 순서: CUB → Aircraft → Waterbirds → cub_lt → Caltech. Aircraft·cub_lt·Caltech에는 screen 행이 없어 빈 표다)
| RT 행 | 방법 | sel_args | K | 평균 남긴 수 | seed | val acc (평균±sd) | WGA/tail | 총 GFLOPs/img | run id |
|---|---|---|---|---|---|---|---|---|---|
| 180 | align_dyn@a5a498 | - | 12 | 9.2 | 0,4,5 | 80.50 ± 0.33 | - | 9.63 | screen_align_dyn_k12_s4_1101_174735_5d50 screen_align_dyn_k12_s0_1101_174726_2df8 screen_align_dyn_k12_s5_1101_174743_56e0 |
| 181 | ce | - | 0 | None | 0,4,5,6,7 | 80.80 ± 1.45 | - | 7.64 | screen_ce_k0_s4_1031_114911_08b9 screen_ce_k0_s5_1031_114911_5fdb screen_ce_k0_s0_1031_111002_24e1 screen_ce_k0_s7_1101_230304_50d4 screen_ce_k0_s6_1101_230256_cb6e |
| 182 | center | - | 12 | 12.0 | 0 | 76.00 ± 0.00 | - | 10.09 | screen_center_k12_s0_1031_130151_50b4 |
| 183 | center | - | 29 | 29.0 | 0,4,5 | 79.61 ± 0.67 | - | 13.00 | screen_center_k29_s4_1101_074021_b6e4 screen_center_k29_s5_1101_074025_d5c6 screen_center_k29_s0_1031_130150_cbde |
| 184 | center | - | 49 | 49.0 | 0,4,5 | 80.44 ± 0.35 | - | 16.46 | screen_center_k49_s5_1101_085152_c3b1 screen_center_k49_s0_1031_130150_3629 screen_center_k49_s4_1101_085148_3a5e |
| 185 | dynkd | - | 12 | 10.7 | 0,4,5 | 80.78 ± 0.86 | - | 9.56 | screen_dynkd_k12_s4_1101_163733_a713 screen_dynkd_k12_s5_1101_163746_4a1a screen_dynkd_k12_s0_1101_163718_78af |
| 186 | dynkd | - | 29 | 27.6 | 0,4,5 | 80.78 ± 0.51 | - | 12.58 | screen_dynkd_k29_s4_1101_145529_d102 screen_dynkd_k29_s0_1101_145520_48c3 screen_dynkd_k29_s5_1101_150155_f994 |
| 187 | full | - | 196 | 196.0 | 0,4,5,6,7 | 82.17 ± 0.17 | - | 42.77 | screen_full_k196_s4_1031_114911_a837 screen_full_k196_s5_1031_114911_9c0a screen_full_k196_s7_1101_230313_4eff screen_full_k196_s0_1031_111002_00d5 screen_full_k196_s6_1101_230309_8730 |
| 188 | grid | - | 12 | 12.0 | 0 | 74.33 ± 0.00 | - | 10.09 | screen_grid_k12_s0_1031_130151_33bd |
| 189 | grid | - | 29 | 29.0 | 0 | 74.50 ± 0.00 | - | 13.00 | screen_grid_k29_s0_1031_130150_df6c |
| 190 | grid | - | 49 | 49.0 | 0 | 77.33 ± 0.00 | - | 16.46 | screen_grid_k49_s0_1031_130150_702e |
| 191 | kdhist_dyn@cca0d3 | - | 12 | 10.7 | 0,4,5 | 80.22 ± 0.54 | - | 9.56 | screen_kdhist_dyn_k12_s0_1101_174730_0fb5 screen_kdhist_dyn_k12_s4_1101_174739_13a9 screen_kdhist_dyn_k12_s5_1101_174748_53c6 |
| 192 | lateroll@69541b | - | 12 | 12.0 | 0,4,5 | 78.56 ± 0.25 | - | 10.08 | screen_lateroll_k12_s5_1101_171055_ddbf screen_lateroll_k12_s4_1101_171051_5464 screen_lateroll_k12_s0_1031_130339_f599 |
| 193 | lateroll@69541b | - | 20 | 20.0 | 0 | 82.00 ± 0.00 | - | 11.44 | screen_lateroll_k20_s0_1101_100242_f95e |
| 194 | lateroll@69541b | - | 29 | 29.0 | 0,4,5 | 82.00 ± 0.58 | - | 12.99 | screen_lateroll_k29_s4_1101_055810_8619 screen_lateroll_k29_s5_1101_055814_a9a4 screen_lateroll_k29_s0_1031_130348_fd19 |
| 195 | lateroll@69541b | - | 49 | 49.0 | 0,4,5 | 82.11 ± 0.51 | - | 16.45 | screen_lateroll_k49_s4_1031_184753_4b41 screen_lateroll_k49_s0_1031_130352_adc5 screen_lateroll_k49_s5_1031_184758_5d9f |
| 196 | lateroll@69541b | - | 98 | 98.0 | 0,4,5 | 82.50 ± 0.33 | - | 25.04 | screen_lateroll_k98_s0_1102_020138_8a4c screen_lateroll_k98_s4_1102_020142_9191 screen_lateroll_k98_s5_1102_020146_a022 |
| 197 | maskedkd | - | 12 | 12.0 | 0,4,5 | 76.72 ± 0.63 | - | 10.07 | screen_maskedkd_k12_s5_1101_163741_b2e9 screen_maskedkd_k12_s4_1101_163726_3dc8 screen_maskedkd_k12_s0_1031_130150_a887 |
| 198 | maskedkd | - | 20 | 20.0 | 0 | 78.00 ± 0.00 | - | 11.44 | screen_maskedkd_k20_s0_1101_100251_336a |
| 199 | maskedkd | - | 29 | 29.0 | 0,4,5,6,7 | 80.23 ± 0.95 | - | 12.99 | screen_maskedkd_k29_s4_1031_183523_7354 screen_maskedkd_k29_s5_1031_183528_bfe5 screen_maskedkd_k29_s6_1101_215100_14b0 screen_maskedkd_k29_s7_1101_215118_b650 screen_maskedkd_k29_s0_1031_130150_1393 |
| 200 | maskedkd | - | 49 | 49.0 | 0,4,5 | 80.78 ± 0.48 | - | 16.44 | screen_maskedkd_k49_s5_1031_172301_3f83 screen_maskedkd_k49_s0_1031_130150_e26e screen_maskedkd_k49_s4_1031_172257_73af |
| 201 | maskedkd | - | 98 | 98.0 | 0,4,5,6,7 | 82.47 ± 1.35 | - | 25.04 | screen_maskedkd_k98_s6_1101_215109_4112 screen_maskedkd_k98_s0_1031_111002_5715 screen_maskedkd_k98_s4_1031_114911_7153 screen_maskedkd_k98_s5_1031_114911_80fa screen_maskedkd_k98_s7_1101_215126_017f |
| 202 | mix_dyn@3b23e6 | - | 29 | 29.0 | 0,4,5 | 78.61 ± 0.59 | - | 13.07 | screen_mix_dyn_k29_s5_1102_002401_a7c4 screen_mix_dyn_k29_s4_1102_002357_d2a8 screen_mix_dyn_k29_s0_1102_002353_9d45 |
| 203 | mix_dyn@3b23e6 | - | 98 | 98.0 | 0,4,5 | 81.28 ± 0.75 | - | 25.16 | screen_mix_dyn_k98_s5_1102_002414_ad9e screen_mix_dyn_k98_s4_1102_002410_a8ef screen_mix_dyn_k98_s0_1102_002405_3354 |
| 204 | mk_halfkd@1b2cf8 | - | 98 | 98.0 | 0,4,5 | 81.83 ± 0.73 | - | 25.04 | screen_mk_halfkd_k98_s5_1101_204003_05ab screen_mk_halfkd_k98_s0_1101_203954_2f5c screen_mk_halfkd_k98_s4_1101_203959_bb22 |
| 205 | oracle | - | 12 | 12.0 | 0 | 76.33 ± 0.00 | - | 45.21 | screen_oracle_k12_s0_1031_130151_6802 |
| 206 | rand_dyn | - | 12 | 10.7 | 0,4,5 | 80.89 ± 1.23 | - | 9.56 | screen_rand_dyn_k12_s4_1101_163722_152f screen_rand_dyn_k12_s5_1101_163737_06e0 screen_rand_dyn_k12_s0_1101_163714_2f8d |
| 207 | rand_dyn | - | 29 | 27.6 | 0,4,5,6,7 | 81.23 ± 0.63 | - | 12.58 | screen_rand_dyn_k29_s7_1101_215113_d43f screen_rand_dyn_k29_s4_1101_145534_d590 screen_rand_dyn_k29_s0_1101_145525_79b0 screen_rand_dyn_k29_s6_1101_215056_3fe9 screen_rand_dyn_k29_s5_1101_151255_4296 |
| 208 | rand_dyn | - | 49 | 49.0 | 0,4,5 | 80.89 ± 0.77 | - | 16.42 | screen_rand_dyn_k49_s5_1101_190526_0e9d screen_rand_dyn_k49_s0_1101_190515_ccab screen_rand_dyn_k49_s4_1101_190522_983e |
| 209 | rand_dyn | - | 98 | 98.0 | 0,4,5,6,7 | 81.40 ± 0.45 | - | 25.21 | screen_rand_dyn_k98_s4_1101_190535_b5c8 screen_rand_dyn_k98_s7_1101_215122_b95c screen_rand_dyn_k98_s0_1101_190530_0832 screen_rand_dyn_k98_s6_1101_215105_a208 screen_rand_dyn_k98_s5_1101_190539_cd98 |
| 210 | random | - | 12 | 12.0 | 0 | 75.33 ± 0.00 | - | 10.09 | screen_random_k12_s0_1031_130151_7444 |
| 211 | random | - | 20 | 20.0 | 0 | 73.33 ± 0.00 | - | 11.46 | screen_random_k20_s0_1101_100259_6430 |
| 212 | random | - | 29 | 29.0 | 0 | 74.00 ± 0.00 | - | 13.00 | screen_random_k29_s0_1031_130150_a433 |
| 213 | random | - | 49 | 49.0 | 0 | 78.83 ± 0.00 | - | 16.46 | screen_random_k49_s0_1031_130150_91ee |
| 214 | rollout | - | 12 | 12.0 | 0,4,5 | 78.11 ± 0.38 | - | 10.08 | screen_rollout_k12_s4_1101_171039_2114 screen_rollout_k12_s0_1031_130151_9b9e screen_rollout_k12_s5_1101_171046_f2c5 |
| 215 | rollout | - | 20 | 20.0 | 0 | 79.83 ± 0.00 | - | 11.45 | screen_rollout_k20_s0_1101_100255_f59b |
| 216 | rollout | - | 29 | 29.0 | 0,4,5 | 80.94 ± 0.35 | - | 12.99 | screen_rollout_k29_s4_1031_183515_ff99 screen_rollout_k29_s0_1031_130150_5726 screen_rollout_k29_s5_1031_183519_47eb |
| 217 | rollout | - | 49 | 49.0 | 0,4,5 | 81.28 ± 0.35 | - | 16.45 | screen_rollout_k49_s4_1031_172246_23ee screen_rollout_k49_s0_1031_130150_674d screen_rollout_k49_s5_1031_172253_99b6 |
| 218 | rollout | - | 98 | 98.0 | 0,4,5 | 81.39 ± 0.54 | - | 25.04 | screen_rollout_k98_s4_1102_020129_44d7 screen_rollout_k98_s5_1102_020133_2625 screen_rollout_k98_s0_1102_020122_4467 |
| 219 | sinkfree@60bc72 | - | 12 | 12.0 | 0 | 77.50 ± 0.00 | - | 10.07 | screen_sinkfree_k12_s0_1031_180704_f0b3 |
| 220 | sinkfree@60bc72 | - | 29 | 29.0 | 0 | 78.83 ± 0.00 | - | 12.99 | screen_sinkfree_k29_s0_1031_180708_1cb6 |
| 221 | sinkfree@60bc72 | - | 49 | 49.0 | 0 | 80.83 ± 0.00 | - | 16.44 | screen_sinkfree_k49_s0_1031_180713_dba8 |
| 222 | teacher_topk | - | 29 | 29.0 | 0,4,5 | 80.00 ± 1.01 | - | 13.36 | screen_teacher_topk_k29_s4_1101_055819_fa5a screen_teacher_topk_k29_s0_1031_202120_8e2b screen_teacher_topk_k29_s5_1101_055826_eae2 |
| 223 | tome (teacher cost x2.69 of budget: not matched) | - | 12 | 12.0 | 0 | 78.17 ± 0.00 | - | 12.00 | screen_tome_k12_s0_1031_130151_473d |
| 224 | tome (teacher cost x1.16 of budget: not matched) | - | 29 | 29.0 | 0,4,5 | 80.39 ± 0.67 | - | 12.00 | screen_tome_k29_s0_1031_130150_b286 screen_tome_k29_s4_1101_074029_5765 screen_tome_k29_s5_1101_074033_0da0 |
| 225 | tome | - | 49 | 49.0 | 0,4,5 | 79.83 ± 0.73 | - | 14.50 | screen_tome_k49_s0_1031_130150_83af screen_tome_k49_s4_1101_085156_6f20 screen_tome_k49_s5_1101_085201_e36a |
| 226 | trustfilt@27da28 | - | 29 | 29.0 | 0,4,5 | 81.33 ± 0.50 | - | 13.34 | screen_trustfilt_k29_s5_1101_054141_7ad5 screen_trustfilt_k29_s4_1101_054136_636e screen_trustfilt_k29_s0_1101_052028_1577 |

| RT 행 | 방법 | sel_args | K | 평균 남긴 수 | seed | val acc (평균±sd) | WGA/tail | 총 GFLOPs/img | run id |
|---|---|---|---|---|---|---|---|---|---|

| RT 행 | 방법 | sel_args | K | 평균 남긴 수 | seed | val acc (평균±sd) | WGA/tail | 총 GFLOPs/img | run id |
|---|---|---|---|---|---|---|---|---|---|
| 529 | adaroll@069f50 | - | 49 | 48.5 | 0 | 90.08 ± 0.00 | 63.91 ± 0.00 | 16.36 | screen_adaroll_k49_s0_1030_192757_7edc |
| 530 | ce | - | 0 | None | 0,1,2 | 89.32 ± 0.71 | 66.42 ± 1.89 | 7.64 | screen_ce_k0_s0_1030_123806_4f57 screen_ce_k0_s2_1030_130545_295c screen_ce_k0_s1_1030_130545_c89b |
| 531 | center | - | 12 | 12.0 | 0,1,2,3,4,5,6 | 88.54 ± 0.42 | 54.03 ± 2.47 | 10.09 | screen_center_k12_s0_1030_135953_c64e screen_center_k12_s6_1031_051116_3b33 screen_center_k12_s3_1030_233032_bf21 screen_center_k12_s5_1031_051111_594a screen_center_k12_s4_1031_051107_b568 screen_center_k12_s1_1030_185949_1766 screen_center_k12_s2_1030_233024_3dcf |
| 532 | center | - | 29 | 29.0 | 0,1,2,3 | 89.37 ± 0.42 | 60.71 ± 2.16 | 13.00 | screen_center_k29_s2_1031_025420_4cff screen_center_k29_s1_1030_182732_85c3 screen_center_k29_s0_1030_135953_2878 screen_center_k29_s3_1031_025424_fc02 |
| 533 | center | - | 49 | 49.0 | 0,4,5,6 | 90.62 ± 0.36 | 64.28 ± 4.18 | 16.46 | screen_center_k49_s0_1030_135953_4476 screen_center_k49_s4_1031_064043_463c screen_center_k49_s6_1031_064052_a909 screen_center_k49_s5_1031_064047_c731 |
| 534 | conceptcov@5bd86b | - | 12 | 12.0 | 0 | 81.82 ± 0.00 | 27.07 ± 0.00 | 10.12 | screen_conceptcov_k12_s0_1031_000621_b88e |
| 535 | full | - | 196 | 196.0 | 0,1,2,4,5,6 | 90.74 ± 0.41 | 66.54 ± 3.25 | 42.77 | screen_full_k196_s5_1031_073620_9291 screen_full_k196_s6_1031_073628_b37a screen_full_k196_s0_1030_123806_2c89 screen_full_k196_s4_1031_071437_e327 screen_full_k196_s1_1030_130545_2b61 screen_full_k196_s2_1030_130545_5a4a |
| 536 | gradrep@fce177 | - | 12 | 12.0 | 0 | 87.99 ± 0.00 | 54.89 ± 0.00 | 12.81 | screen_gradrep_k12_s0_1030_193817_c83d |
| 537 | gradroll@4f3962 | - | 12 | 12.0 | 0 | 88.16 ± 0.00 | 60.90 ± 0.00 | 12.81 | screen_gradroll_k12_s0_1030_184259_e2cd |
| 538 | gradroll@4f3962 | - | 29 | 29.0 | 0 | 89.49 ± 0.00 | 63.91 ± 0.00 | 15.73 | screen_gradroll_k29_s0_1030_184255_9017 |
| 539 | grid | - | 12 | 12.0 | 0,4,5,6 | 84.38 ± 0.52 | 35.72 ± 0.97 | 10.09 | screen_grid_k12_s6_1031_060900_c468 screen_grid_k12_s4_1031_054509_b45f screen_grid_k12_s5_1031_060856_ae60 screen_grid_k12_s0_1030_135953_1e84 |
| 540 | grid | - | 29 | 29.0 | 0 | 81.65 ± 0.00 | 36.84 ± 0.00 | 13.00 | screen_grid_k29_s0_1030_135953_a69e |
| 541 | grid | - | 49 | 49.0 | 0 | 84.74 ± 0.00 | 35.34 ± 0.00 | 16.46 | screen_grid_k49_s0_1030_135953_19b7 |
| 542 | jitdisc@8a1e65 | - | 12 | 12.0 | 0,1,2,3 | 88.74 ± 0.54 | 54.32 ± 1.67 | 10.09 | screen_jitdisc_k12_s2_1031_020851_1187 screen_jitdisc_k12_s0_1030_195912_ead1 screen_jitdisc_k12_s1_1030_195921_48c7 screen_jitdisc_k12_s3_1031_020901_8cd5 |
| 543 | lateroll@69541b | - | 29 | 29.0 | 4,5,6 | 90.74 ± 0.52 | 61.66 ± 1.30 | 12.99 | waterbirds_screen_lateroll_k29_s5_1104_093818_1d16 waterbirds_screen_lateroll_k29_s6_1104_093822_07aa waterbirds_screen_lateroll_k29_s4_1104_093813_f1e8 |
| 544 | maskedkd | - | 12 | 12.0 | 0,4,5,6 | 84.78 ± 0.28 | 21.43 ± 2.26 | 10.07 | screen_maskedkd_k12_s6_1031_040448_eb48 screen_maskedkd_k12_s5_1031_040439_3cc2 screen_maskedkd_k12_s0_1030_135953_ba8e screen_maskedkd_k12_s4_1031_040431_c049 |
| 545 | maskedkd | - | 29 | 29.0 | 0 | 87.66 ± 0.00 | 43.61 ± 0.00 | 12.99 | screen_maskedkd_k29_s0_1030_135953_764a |
| 546 | maskedkd | - | 49 | 49.0 | 0,4,5,6 | 88.89 ± 0.60 | 50.56 ± 1.78 | 16.44 | screen_maskedkd_k49_s4_1031_064030_4c7b screen_maskedkd_k49_s6_1031_064039_1864 screen_maskedkd_k49_s5_1031_064034_443d screen_maskedkd_k49_s0_1030_135953_3e16 |
| 547 | maskedkd | - | 98 | 98.0 | 0,1,2 | 90.69 ± 0.51 | 64.66 ± 0.75 | 25.04 | screen_maskedkd_k98_s2_1030_130545_f22a screen_maskedkd_k98_s1_1030_130545_ce0a screen_maskedkd_k98_s0_1030_123806_3217 |
| 548 | midattn@7283f1 | - | 12 | 12.0 | 0 | 87.66 ± 0.00 | 30.08 ± 0.00 | 10.07 | screen_midattn_k12_s0_1030_170938_9fc6 |
| 549 | midattn@7283f1 | - | 49 | 49.0 | 0 | 89.91 ± 0.00 | 57.89 ± 0.00 | 16.44 | screen_midattn_k49_s0_1030_153152_3b79 |
| 550 | oracle | - | 12 | 12.0 | 0 | 87.49 ± 0.00 | 50.38 ± 0.00 | 45.21 | screen_oracle_k12_s0_1030_135953_d16c |
| 551 | priorroll@6e20f5 | - | 12 | 12.0 | 0,1 | 88.91 ± 0.24 | 54.14 ± 1.07 | 10.08 | screen_priorroll_k12_s0_1030_175140_405f screen_priorroll_k12_s1_1030_185957_7cf9 |
| 552 | priorroll@6e20f5 | - | 29 | 29.0 | 0,1 | 89.62 ± 0.29 | 60.52 ± 0.53 | 12.99 | screen_priorroll_k29_s0_1030_175144_018d screen_priorroll_k29_s1_1030_182720_dbfd |
| 553 | random | - | 12 | 12.0 | 0,4,5,6 | 84.11 ± 1.17 | 33.27 ± 1.67 | 10.09 | screen_random_k12_s0_1030_135953_bc03 screen_random_k12_s4_1031_060904_b8db screen_random_k12_s5_1031_061741_3967 screen_random_k12_s6_1031_061745_8dca |
| 554 | random | - | 29 | 29.0 | 0 | 82.49 ± 0.00 | 27.82 ± 0.00 | 13.00 | screen_random_k29_s0_1030_135953_8780 |
| 555 | random | - | 49 | 49.0 | 0 | 85.40 ± 0.00 | 36.09 ± 0.00 | 16.46 | screen_random_k49_s0_1030_135953_14e9 |
| 556 | rollout | - | 12 | 12.0 | 0,4,5,6 | 87.78 ± 0.72 | 48.69 ± 4.32 | 10.08 | screen_rollout_k12_s5_1031_051059_49f9 screen_rollout_k12_s0_1030_135953_489a screen_rollout_k12_s6_1031_051103_40bf screen_rollout_k12_s4_1031_051050_86f8 |
| 557 | rollout | - | 29 | 29.0 | 0,1,2,3 | 89.20 ± 0.46 | 63.16 ± 1.84 | 12.99 | screen_rollout_k29_s3_1031_025433_3854 screen_rollout_k29_s0_1030_135953_7320 screen_rollout_k29_s1_1030_182725_2086 screen_rollout_k29_s2_1031_025429_73a1 |
| 558 | rollout | - | 49 | 49.0 | 0 | 89.66 ± 0.00 | 64.66 ± 0.00 | 16.45 | screen_rollout_k49_s0_1030_135953_a1a9 |
| 559 | suffdisc@0f0600 | {"r": 1} | 12 | 12.0 | 0,1 | 88.78 ± 0.29 | 56.02 ± 0.53 | 11.86 | screen_suffdisc_k12_s1_1031_011604_6add screen_suffdisc_k12_s0_1031_011600_6b15 |
| 560 | suffdisc@0f0600 | - | 12 | 12.0 | 0,1,2,3,4,5,6 | 89.79 ± 0.49 | 62.08 ± 3.90 | 15.02 | screen_suffdisc_k12_s2_1030_233019_98dd screen_suffdisc_k12_s6_1031_040444_bb51 screen_suffdisc_k12_s3_1030_233028_39ad screen_suffdisc_k12_s5_1031_040435_4e00 screen_suffdisc_k12_s0_1030_173118_504a screen_suffdisc_k12_s1_1030_185953_9455 screen_suffdisc_k12_s4_1031_040422_fa2a |
| 561 | suffdisc@0f0600 | - | 29 | 29.0 | 0,1,2,3,4,5,6 | 90.52 ± 0.63 | 64.66 ± 3.33 | 22.62 | screen_suffdisc_k29_s2_1031_025411_5cac screen_suffdisc_k29_s4_1031_071433_b562 screen_suffdisc_k29_s0_1031_011608_3604 screen_suffdisc_k29_s6_1031_073624_f04c screen_suffdisc_k29_s5_1031_071442_6492 screen_suffdisc_k29_s3_1031_025416_358a screen_suffdisc_k29_s1_1031_022639_643b |
| 562 | suffdisc@0f0600 | - | 49 | 49.0 | 0 | 90.24 ± 0.00 | 60.90 ± 0.00 | 31.75 | screen_suffdisc_k49_s0_1031_012539_2b13 |
| 563 | suffstride@6afabc | - | 12 | 12.0 | 0 | 89.24 ± 0.00 | 60.90 ± 0.00 | 11.86 | screen_suffstride_k12_s0_1031_074452_d5ef |
| 564 | teacher_topk | - | 29 | 29.0 | 4,5,6 | 89.80 ± 0.67 | 63.41 ± 2.30 | 13.36 | waterbirds_screen_teacher_topk_k29_s5_1104_041303_2db2 waterbirds_screen_teacher_topk_k29_s6_1104_041307_d108 waterbirds_screen_teacher_topk_k29_s4_1104_041258_c453 |
| 565 | tome (teacher cost x2.69 of budget: not matched) | - | 12 | 12.0 | 0,4,5,6 | 89.57 ± 0.69 | 49.44 ± 1.67 | 12.00 | screen_tome_k12_s0_1030_135953_84af screen_tome_k12_s4_1031_051120_5c90 screen_tome_k12_s6_1031_054505_d130 screen_tome_k12_s5_1031_051124_f881 |
| 566 | tome (teacher cost x1.16 of budget: not matched) | - | 29 | 29.0 | 0 | 89.66 ± 0.00 | 51.13 ± 0.00 | 12.00 | screen_tome_k29_s0_1030_135953_88a4 |
| 567 | tome | - | 49 | 49.0 | 0 | 89.66 ± 0.00 | 51.13 ± 0.00 | 14.50 | screen_tome_k49_s0_1030_135953_1e32 |
| 568 | trustfilt@27da28 | - | 20 | 20.0 | 4,5,6 | 90.27 ± 0.13 | 67.92 ± 1.15 | 11.80 | waterbirds_screen_trustfilt_k20_s4_1104_050339_b2dd waterbirds_screen_trustfilt_k20_s5_1104_050343_9a6d waterbirds_screen_trustfilt_k20_s6_1104_050347_3cfa |
| 569 | trustfilt@27da28 | - | 29 | 29.0 | 4,5,6 | 90.69 ± 0.50 | 69.42 ± 0.87 | 13.35 | waterbirds_screen_trustfilt_k29_s6_1104_041254_004f waterbirds_screen_trustfilt_k29_s4_1104_041245_3797 waterbirds_screen_trustfilt_k29_s5_1104_041250_8224 |
| 570 | trustfilt_attn@8fd44d | - | 29 | 29.0 | 4,5,6 | 90.19 ± 0.46 | 65.91 ± 0.87 | 13.34 | waterbirds_screen_trustfilt_attn_k29_s4_1104_050310_43e0 waterbirds_screen_trustfilt_attn_k29_s6_1104_050321_808a waterbirds_screen_trustfilt_attn_k29_s5_1104_050317_860f |
| 571 | trustfilt_pure@2e6797 | - | 29 | 11.0 | 4,5,6 | 89.88 ± 0.35 | 64.66 ± 0.75 | 10.22 | waterbirds_screen_trustfilt_pure_k29_s5_1104_050330_15c1 waterbirds_screen_trustfilt_pure_k29_s6_1104_050334_db07 waterbirds_screen_trustfilt_pure_k29_s4_1104_050326_25d1 |

| RT 행 | 방법 | sel_args | K | 평균 남긴 수 | seed | val acc (평균±sd) | WGA/tail | 총 GFLOPs/img | run id |
|---|---|---|---|---|---|---|---|---|---|

| RT 행 | 방법 | sel_args | K | 평균 남긴 수 | seed | val acc (평균±sd) | WGA/tail | 총 GFLOPs/img | run id |
|---|---|---|---|---|---|---|---|---|---|

---

## 4. 하네스 설계 (결정 전부 + 나중에 문제가 된 점)

### 4.0 설계 결정 전체 (README, AGENT_PROMPT, SETUP 기준)

- **목표:** 해석가능성 기법으로 teacher 입력 토큰을 골라 MaskedKD보다 적은 teacher FLOPs로 같은 정확도를 내는 것. 무인 에이전트 루프로 탐색한다 (README 3–4행). 원하는 산출물은 "분석 → 설계 → 검증한 방법론"과 teachability 설명이다 (AGENT_PROMPT 9행).
- **모델·레시피:**
  - teacher DeiT-B(데이터셋별 fine-tune, 라벨 스무딩 0, 고정), student DeiT-Ti(ImageNet-1k 사전학습, head만 새로).
  - 100 epoch, AdamW, α=0.5, τ=1, DeiT 증강(RandAugment, mixup/cutmix, erasing), 마지막 epoch로 평가.
  - student lr은 CE sweep으로 고정. CUB sweep 결과: 5e-5 77.67, 1e-4 80.83, 3e-4 78.67 → 1e-4 (BOOT 27행). aim-lab-test-5 레시피 (AGENT_PROMPT 16–18행, README 7행).
- **teacher val 정확도:** Waterbirds 93.41 (WGA 64.66), CUB 84.67, Aircraft 77.43, Caltech-256 92.6 (BOOT 7, 15, 26, 47, 53행).
- **역할 분리 (README 12–20행):**
  - `harness/`·`tests/`는 사람이 쓰고 잠금.
  - `selectors/`·`analysis/`는 에이전트가 씀.
  - `runs/<id>/metrics.json`이 유일한 숫자 출처다.
  - RESULTS_TABLE은 자동 생성.
- **사기 방지 8가지 (README 22–31행):**
  1. 잠금 sha256을 저장소 밖에 둠.
  2. 숫자는 harness만 쓰고, metrics에 digest·selector sha·teacher sha·git hash를 붙임.
  3. `torch.utils.flop_counter`로 FLOPs를 실측 (선택기 안의 몰래 한 연산도 잡음). DeiT-B 측정값이 공식 35.2 GFLOPs와 10% 넘게 다르면 멈춤 (SETUP 111행).
  4. 선택기 정적·실행 검사 (허용 import만, 파일·teacher·라벨·`.backward()` 금지, 예산 초과 검사).
  5. test 격리 (`harness.test_eval`은 사람만).
  6. final은 새 seed 1·2·3, 승격 기준 max(0.5, 2σ), 시도 횟수를 표에 기록.
  7. 비상 연구자 GPT. 다만 실제로는 셸이 없어 꺼져 있었다 (BOOT 5행).
  8. 별도 세션 감사. 감사관 설정 파일을 저장소 밖에 두어 에이전트가 감사를 끌 수 없게 함 (SETUP 321행).
- **기준선 (AGENT_PROMPT 19행):** ce, full, maskedkd, random, rollout(student 전체 층 rollout), grid, center, tome(teacher 안 병합, 같은 teacher 비용에 맞춤), 분석 전용 oracle. 나중에 추가된 것:
  - teacher_topk (10-31, QUEUE 35행)
  - ALLOC_REFS 5개 rand_alloc·dynkd·sal_ratio·kd_sched·ent_weight (11-01, QUEUE 59행)
  - rand_dyn (11-01 22:40 KST, QUEUE 88행)
  - maskedkd_frozen, trustfilt_attn, trustfilt_pure (사람이 작성, QUEUE 280·312–314행)
- **타당성 요건 (10-31 추가, AGENT_PROMPT 33–40행):** 위치 사전지식 금지, 토큰별 점수는 student 내부 계산에서 나와야 함(예외: 캐시된 teacher 지도이고 이때 teacher_topk도 이겨야 함), 근거 먼저, 사전 등록, 같은 총비용 비교.
- **라운드 운영:**
  - 라운드는 변화가 있을 때만 돈다. 최소 60분에 한 번, GPU가 30분 놀면 강제로 돈다 (README 96행).
  - 대기 작업 8개 이하 (AGENT_PROMPT 51행). MAX_JOBS 4 (config 189행).
  - 승격 전 분해(겹침, 대체 실험, 공간 분포)가 의무다 (AGENT_PROMPT 66–70행).
  - 매 라운드 PROGRESS·PROPOSALS, 하루 한 번 DAILY를 갱신한다.
- **2단계 규칙:** 제출에 2단계 관문 통과 + CUB final 1·2·3 + AUDIT PASS가 필요하다. 첫 제출은 `stage2_untouched` (AGENT_PROMPT 60–61행).
  - 뒤에 사람이 완화했다: `STAGE2_PREAUDIT`(lateroll), `STAGE2_EXPLORE`(Aircraft 탐색 허용), HOLDOUT(Caltech은 CUB·Aircraft final이 있는 같은 소스만 final로) (config 146–156행, QUEUE 130·150·224행).
- **루프 종료:** END_DATE 기본 2026-11-05 → 11-01에 12-31로 연장 (QUEUE 44행) → 11-05 16:50 KST에 사람이 다시 11-05로 바꿔 닫음 (QUEUE 4행).

### 4.1 잠금 (lock)
- `harness/`, `tests/`, loop·프롬프트의 sha256을 저장소 밖에 저장한다. 바뀌면 라운드를 되돌리고 `agent/INVALID.md`에 기록한다 (README 24행).
- 문제 1: 라운드 55(10-31)에 사람의 재계획 커밋(eb0e3ff)을 루프가 중간에 pull했다. 잠금 검사가 이를 tamper로 보고 되돌렸다 (c5753fd). 사람이 42906db로 복구했고, 이후 연구자는 pull·push를 못 하게 됐다 (agent/INVALID.md 5–11행). 라운드 1에도 되돌림이 있었다 (INVALID 2–3행, 내용 기록 없음).
- 문제 2: 사람이 harness를 고칠 때마다 digest가 바뀌었다. 그래서 그 전에 돈 run을 인용하면 AUDIT_PROMPT 3항("digest = 지금 잠금")을 못 채웠다 (#13). 사람이 11-02에 "past locks" 예외를 추가하기 전까지 막혔다.
- 문제 3: 연구자는 잠긴 evidence.py·analysis_api의 한계(묶음 한도, done-only)를 고칠 수 없었다. 같은 문제로 두 번 막히면 STUCK을 쓰고 사람을 기다리는 구조였다 (loop.sh 66행). STUCK이 5번 이상 기록됐다 (PROGRESS 1616, 1643, 1644, 2346, 1행).
- 문제 4: 잠긴 AUDIT_PROMPT의 주 지표가 사람의 새 지시(WGA)와 충돌해도 연구자·감사관 누구도 고칠 수 없었다 (1.4 F).

### 4.2 tier·seed 규칙
- final은 seed 1·2·3만, screen 잡음 seed는 0 (README 29행).
- **결함**: harness/train.py는 tier와 상관없이 `torch.manual_seed(seed)`와 loader seed를 쓴다. 그래서 screen seed 1~3 run과 final seed 1~3 run은 초기화·데이터 순서가 같다 (PROP 223행 H-W30, AUDIT 607).
  - suffdisc는 screen s1–s3을 승격 판단에 썼다. 그래서 final s1–s3은 "새 seed"가 아니었다.
  - 감사관은 첫 감사부터 이것을 지적했다 (로그). 사람은 10-31 17:30 KST에 "screen에서 seed 1·2·3은 이제 금지, 잡음 seed는 4·5"로 고쳤다 (QUEUE 16행).
- 새 seed 4·5·6 재현은 screen tier로만 낼 수 있었다. 감사관은 "screen s4–6은 6항의 final s1–3을 대체하지 못한다"고 했다 (audit_20261031_051255). 규칙상 "새 seed로 final을 다시 돌릴" 방법이 없었다.
- Caltech-256은 final 20 epoch(teacher도 20), CelebA는 final 30 epoch로 정했다 (QUEUE 222·304행). 데이터셋마다 epoch이 달라 tier 간 비교 조건이 다르다.

### 4.3 허용 오차(tolerance) 정의
- tolerance = min(1.0, 0.5 × (Full KD − CE)), 같은 tier (harness/config.py 206–213행).
- KD 이득이 작거나 불확실하면 허용 오차가 0 쪽으로 줄어 주 지표가 퇴화한다.
  - CUB final에서는 CE seed 2·3이 늦게(H-C33, 11-03) 더해져 이득이 +0.50 → 허용 오차 0.25가 됐다.
  - 그 결과 lateroll·maskedkd·rollout 모두 최소 K = 49로 같아졌다 (RT 117–121, AUDIT 1057).
- CE·Full이 final에서 seed 1개뿐인 기간에는 compare가 돌지 않아 주 지표를 판정하지 못했다 ("ce:0 final은 seed 1 하나뿐", AUDIT 789).
- 허용 오차는 Full과 CE의 평균만 쓰고 CI를 쓰지 않는다. 이득이 [−3.04, +4.04]처럼 0을 지나도 계산된다.

### 4.4 승격·Parent 규칙
- 승격 threshold = max(0.5, 2 × seed σ) (config.PROMOTE_MIN, 185행). CUB에서는 1.92 (초기 2.69)였다. 실제로 본 효과(lateroll +1.17, v1 +1.06)는 모두 그 아래였다. 즉 이 데이터셋의 잡음에서 **어떤 선택기도 구조적으로 승격될 수 없었다**.
- Parent check는 screen seed 0 **한 개**로 threshold를 넘어야 한다 (RT 100–114). 단일 seed 판정이라 같은 방법이 K마다 "helps/UNPROVEN"으로 갈린다 (예: lateroll@20 helps, @29 UNPROVEN, RT 104–105).
- CLAIM_REFS 6개(maskedkd, rollout, tome, grid, center, random)를 같은 K에서 모두 이겨야 한다 (config 223행, AGENT_PROMPT 20행). 그런데:
  - tome은 K=12·29에서 예산까지 못 줄여 teacher 비용이 ×2.69/×1.16이었다 (RT 173–174). tome에 유리한 비교다.
  - stage 2·Waterbirds K=29에는 grid·center·random final이 없어 판정 자체가 "missing"이었다.
- 같은 총비용 비교도 요구했다 (AGENT_PROMPT 40행, AUDIT_PROMPT 17항). suffdisc(1.49배)는 이것을 못 채웠고, center@49가 같은 비용에서 suffdisc@12를 이겼다 (QUEUE 11행 H-W32).

### 4.5 관문(gate) 규칙
- 원래 관문: Full KD ≥ CE + 1%p 그리고 |MaskedKD@98 − Full KD| ≤ 0.5%p (README 71행).
  - CUB에서 이 절댓값 조건은 MaskedKD가 Full보다 **0.67 높아서** 실패했다: "MaskedKD@98 83.50 vs Full 82.83 (need within 0.5): FAIL" (BOOT 18행).
- 고친 관문 "MaskedKD@98 ≥ Full − 0.5, seed 평균" (QUEUE 16행)에서도 seed 0만으로는 실패했다 (81.00 vs 82.17). 그러다 seed 0·4·5 평균으로 PASS했다 (BOOT 28–30행). 실패한 뒤 seed를 더해 통과한 셈이다.
- Waterbirds도 seed 0 FAIL → seed 0·1·2 평균 PASS였다 (BOOT 9–11행). 이후 final seed 1에서 다시 FAIL했다 (BOOT 35행).
- Stage 2 관문은 Waterbirds·Aircraft·Caltech 모두 MaskedKD 조건에서 FAIL했다. 그래서 "kept as a finding, stage 2 goes on"으로 규칙을 완화했다 (BOOT 39, 50, 56행).
- 그런데 연구자의 stage 2 제출 경로(`submit.stage2_rule`)는 여전히 MaskedKD 조건을 검사했다. 그래서 Aircraft lateroll(H-A20)이 거절됐다. 사람이 11-03 16:10 KST에 kd_only=True로 고칠 때까지 막혔다 (QUEUE 136행, 커밋 44ab9fea 메시지).
- RT의 관문 줄은 지금도 Aircraft·Waterbirds·Caltech에서 "FAIL"이다 (RT 230, 337, 575).

### 4.6 증거 묶음과 분석 API (1.4 C에 자세히)
- 묶음 한도 120k → 180k → 400k. 파일 한도 12k (evidence.py 16–17행).
- run id·분석 id 정규식이 축약 id와 한글 조사에 약했다.
- `api.runs()`는 done run만 준다. 분석은 파일을 읽을 수 없다 (PROGRESS 1643).
- AUDIT.md 기록 grep이 감사 이유 둘째 문단을 버렸다 (loop.sh 121행).

### 4.7 데이터셋 교체와 규칙 흔들림
- 순서: Waterbirds 1단계 → (10-31) CUB 1단계, Waterbirds 2단계 → (11-01) CUB만 → (11-02) Aircraft stage 2 → (11-03 20:50 KST) Caltech-256 held-out → (11-03 23:30 KST) Waterbirds 폐기 → (11-04 01:40 KST) 폐기 취소, Waterbirds가 주 무대, cub_lt 추가 → (08:58 KST) CelebA (QUEUE 각 절, BOOT 4–58행).
- 주 지표: 평균 정확도 + WGA (초기) → 평균 정확도 + GFLOPs (10-31 18:30 KST) → 게이트의 WGA·tail 정확도 (11-04 01:40 KST).
- 연구 질문: 어떤 토큰 → 이미지당 몇 개 (11-01) → TrustMask 강화 (11-03 16:50 KST) → 되먹임 고리·강건성 (11-04 01:40 KST).
- 결과: 잠금 프롬프트(AGENT_PROMPT, AUDIT_PROMPT)는 첫 틀(평균 정확도 FLOPs 효율)에 머물렀다. 사람 지시만 바뀌어 감사 기준과 연구 질문이 어긋났다 (1.4 F).
- 데이터 준비 실패: Aircraft 데이터 준비·teacher 실패 (BOOT 44–45행, robots.ox.ac.uk 접속 불가 → HF 미러, QUEUE 121행). CelebA 데이터 준비 실패 (BOOT 58행, stage2_boot.log 192행).
  - CelebA 실패 뒤 루프는 "사람 조치 대기"로 GPU를 비웠다. 11-05 07:45 UTC 기준 "GPU가 약 1151분째 놀았다" (PROGRESS 19행 근처, 라운드 468 요약).
- 스케줄러 사고 (그림 스크립트 기록, KST):
  - 11-01 04:37–13:57 스케줄러가 옛 잠금 규칙으로 돔.
  - 11-01 18:27–20:50 좀비 job이 슬롯 점유.
  - 11-02 14:33–21:32 teacher OOM이 잠긴 파일을 남겨 루프 정지 (`maskedkd_loop_figs/make_timeline_final.py` INCIDENTS).
  - DAILY 8행: 10-31 20:21 UTC부터 스케줄러가 꺼짐.

### 4.8 기타 설계 문제
- Waterbirds val의 최소 그룹이 작아 WGA 단위가 약 0.75%p다 (AUDIT 1179). seed 3개에서 짝 CI가 넓다.
- teacher도 편향된 train으로 미세조정돼 Full KD가 CE보다 WGA가 낮다 (RT 504, 506, TALK 107행). "KD로 WGA를 지킨다"는 질문의 상한이 처음부터 CE보다 낮았다.
- 문서 drift: docs/SETUP.md는 ImageNet-100 2단계·CIFAR를 설명한다 (SETUP 144·196–200행). 실제 구성(CUB·Waterbirds·Aircraft)과 다르다. README의 "2026-11-04까지 감사 통과 1개" 목표도 갱신되지 않았다.
- 아이디어 생성(Codex)은 연구 기록을 읽지 않는다 (2절). 그래서 중복 제안이 나왔다.

---

## 5. 11월 4일 계획(PLAN)과 발표 대본(TALK)

### 5.1 PLAN (`maskedkd_plan_1104.md`, "초안, 2026-11-03 23:40 KST", QUEUE에 올리기 전 검토용)

- 새 질문: student attention으로 teacher 입력을 고르면 student 편향이 teacher 신호에 되먹여 소수 그룹이 무너지는가. 그리고 teacher 지도가 그 고리를 끊는가 (PLAN 9행).
- 목표 주장 5개 (PLAN 15–19행):
  1. MaskedKD = 입력의 on-policy distillation (발견)
  2. 되먹임 고리, 소수 그룹 FG 비율이 학습 중 떨어짐 (메커니즘)
  3. coverage가 그룹 라벨 없이 고리를 감지 (진단)
  4. v1이 고리를 끊고, 같은 WGA에 MaskedKD보다 토큰을 3배 적게 씀 (처방)
  5. 편향 없는 CUB·Aircraft·Caltech에서는 해가 없음
- 실험 6개 (11/8 동결, 약 16–17.5 GPU시간, PLAN 34–43행): F, M, E1, S, C, E3.

| 계획 | 내용 | 실제로 일어난 것 | 근거 |
|---|---|---|---|
| F frozen vs online | Waterbirds **K=12**, online / epoch-0 고정 / 10 epoch 지연 | **형태를 바꿔 실행.** 게이트 3으로 K=29, step-0 snapshot(`maskedkd_frozen`)만. 지연(lag10)은 없음, K=12 없음. 결과: online − frozen WGA **−22.81 [−26.69, −18.93]** → "고리" 성립 (H-A38). cub_lt 재시험(H-A66)은 tail +2.22 [−1.22, +5.66] → "물려받음에 가깝다" | RES 80행, 11행; QUEUE 279–281행; "lag" 검색 0건 |
| M 메커니즘 (FG/BG 라벨) | CUB segmentation으로 Waterbirds 패치 FG/BG 라벨 → 그룹별 FG 비율, coverage AUROC | **FG/BG 라벨이 들어오지 않음.** QUEUE: "FG/BG 라벨은 사람이 나중에 넣는다" (293행). 대신 중심 거리 대리 지표 등을 썼다. 결과: "중심 거리 대리 지표는 게이트 1 선택기들의 WGA 순위를 정하지 못한다" (RES 298). AUROC 진단 기록 없음 | QUEUE 293, PROGRESS 792 "FG/BG 라벨이 들어오면", RES 298 |
| E1 Waterbirds K 곡선 | K ∈ {12, 29, 49} × 4 방법 × seed 1·2·3, "WGA를 Full −0.5 안에 지키는 최소 K" | **K=49는 하나도 안 돔.** K=12·29만 (게이트 1 목록). "토큰 3배 적게" 주장(목표 4)은 검증되지 않음 | RT 504–528 (Waterbirds final에 K=49 행 없음) |
| S one-token cue (CUB) | 마커 데이터, teacher 2개 미세조정, 12 run | **실행 기록 없음** ("cue" 검색 결과는 "rescue"뿐) | PROGRESS/PROP/RES 검색 |
| C corruption 평가 | 기존 student를 corruption val로 평가 | **실행 기록 없음** ("corruption" 0건) | 검색 |
| E3 신뢰 전환 스케줄 | K=12, 처음 E epoch teacher 지도 | **실행 기록 없음** | 검색 |
| (열린 결정) Caltech-256 유지 | - | QUEUE 01:40 KST에서 취소 | QUEUE 259행 |

- PLAN의 하네스 작업(사람, 11/4 오전, PLAN 54–60행):
  - RETIRED 해제 → 됨 (config.RETIRED = (), QUEUE 259행).
  - frozen selector → 사람이 `selectors/maskedkd_frozen.py`로 씀 (QUEUE 280행).
  - FG 라벨 → 기록 없음.
  - cue 데이터 → 기록 없음.
  - corruption 스크립트 → 기록 없음.
- 실제 11/4 틀은 PLAN이 아니라 QUEUE 01:40 KST의 "세 게이트"였다 (PLAN의 F + 새 게이트 1·2).

### 5.2 TALK (`maskedkd_talk_1104.md`, 11/4 16:00 KST 발표, 숫자는 14:30 KST 기준)

말한 숫자와 RT 대조:

| TALK 주장 (행) | RT·RES 값 | 일치? |
|---|---|---|
| 닷새: 학습 run 435, 가설 약 140, 라운드 330, 사람 커밋 26 (11행) | runs/ 디렉터리는 519개, 그중 run id 시각 ≤ 11-04 05:30 UTC는 497개 (smoke 12개 포함). cjh 커밋은 저장소 전체 81개, 11-04까지 59개 | **집계 기준이 적혀 있지 않아 대조 불가.** 내 집계와 다르다 (확인 필요) |
| 탐구 0: suffdisc clean 89.6, MaskedKD WGA 22 (17행) | suffdisc@12 89.63 (RT 520), maskedkd@12 WGA 22.31 (RT 511) | 일치 |
| 탐구 1: lateroll@29 +1.17 [0.75, 1.58], Aircraft −0.14 (18행) | RT 51, 244 | 일치 |
| 탐구 2: v2 − v2r −0.11, 뺏긴 손실 0.28 > 받은 이득 0.15 (19행) | RES 112행 (v2 − v2r −0.11 [−3.27, +3.05]), H-A32 (0.150 < 0.276, RES 115행) | 일치 (CI는 TALK에 없음) |
| 탐구 3: v1 +1.76 / +1.06, CI 0 포함 (20행) | RT 275 (Aircraft), RT 75 (CUB) | 일치 |
| Waterbirds K=12 WGA: MaskedKD 22 < random 37 < rollout 51 < CE 68 (26행) | 22.31, 37.34, 50.88, 68.42 (RT 511, 516, 518, 504) | 일치 |
| 게이트 3: online 38.6 vs frozen 61.4 → −22.8 [−26.7, −18.9] (35행) | 38.59, 61.40 (RT 512, 514), RES 80 | 일치 |
| 게이트 1 표 (42–49행): MaskedKD 38.6/87.7, rollout 62.2/89.6, v1 62.4/90.6, teacher top-K 64.4/89.7, **ToMe 51.4/89.7**, v0 72.7/90.9, Full 67.4/91.2, CE 68.4/89.8 | ToMe@29는 지금 RT에서 **90.21** ± 0.61 / 51.38 (RT 524, seed 1·2·3, s2·s3는 1103_2347 제출). 나머지는 일치 | **ToMe clean 89.7은 RT 3-seed 평균(90.21)과 다르다.** seed 1만의 값(screen K=29 s0 89.66과도 같은 수)일 가능성. 확인 필요 |
| P1 불성립 −2.0 (52행) | −2.01 [−6.32, +2.31] (AUDIT 1149) | 일치 |
| 새 seed 4·5·6: v0 − teacher top-K +6.0 [−0.5, +12.5] (54행) | +6.01 [−0.46, +12.48] → 등록 조건 불성립 (RES 43행, H-A59) | 일치. TALK는 "방향 재현"이라고 말했다. RES는 "등록 조건 불성립"으로 적었다 |
| "v0 안의 lateroll 단독은 Waterbirds에서 아직 안 쟀다" (56·104행) | Waterbirds final lateroll@29 run의 제출 시각은 1104_0250 UTC = 11:50 KST (RT 510). 결과 기록 H-A57 v0 − lateroll +8.77 [+4.07, +13.47] (RES 9행 인용) | 발표 시점(14:30 KST)에 run은 제출돼 있었다. 끝났는지는 기록으로 확인 못 함 |
| 게이트 2 표 (69–77행) | RT 713–728과 tail·전체 모두 일치. v1 − maskedkd +6.3 [+1.7, +10.9] = RES 51행 +6.33 [+1.72, +10.94] | 일치 |
| "Full − CE = +8.1 [+4.7, +11.6]" (80행) | PROGRESS 14:00 요약 +8.11 [+4.66, +11.57] | 일치 |
| 메커니즘: readout, WGA 편차 10.9 → 1.6, ρ 0.88, 자기 확인 +0.069 (60–62행) | 분석 결과(RES 분석 절)로 보이나 이 문서에서는 행 대조를 하지 않았다 | 미대조 |
| "감사 PASS 아직 없음(증거 묶음 오늘 수정)" (94행) | 064cef4 (11-04 08:38) 뒤 감사 #22도 NEEDS-MORE | 이후에도 PASS 없음 |

TALK의 "다음" (98–100행)과 실제:
- "오늘 밤: CelebA 37 run" → **돌지 않음.** CelebA 데이터 준비가 00:08 UTC(09:08 KST)에 이미 실패해 있었다. 발표 시점에 이미 STOPPED였다 (BOOT 58, PROGRESS 14:00 요약 6번).
- "11/5: Waterbirds 6 seed 합산, lateroll 단독, K 곡선, FG/BG 라벨 그림" →
  - lateroll 단독: 됨 (final 1·2·3, screen 4·5·6, RT 509–510, 543).
  - K 곡선: 안 됨 (K=49 없음).
  - FG/BG 라벨: 기록 없음.
  - 6 seed 합산: 기록 확인 못 함.
- "11/8 동결 → 11/16 보고서 → 12월 ..." → 사람이 11-05 16:50 KST에 루프를 닫았다 ("다른 프로젝트를 하려고", QUEUE 3–7행). 11-05의 남은 라운드는 학습 없이 분석만 돌렸다 (PROGRESS 라운드 427–468 요약).

TALK의 약점 절(88–94행)이 스스로 적은 것:
- v0 우위는 사후 관찰이다.
- 확인 실험은 CI 0을 포함한다.
- Waterbirds는 2클래스 합성이다.
- Full KD WGA < CE.
- ToMe가 clean에서 더 좋다.
- seed 3개, 감사 PASS 없음.

### 5.3 PLAN 목표 주장의 최종 상태

1. "on-policy distillation" (발견): 게이트 3 Waterbirds에서 성립 (−22.81). cub_lt에서는 불성립·반대 방향 (+2.22). 감사 안 받음.
2. "소수 그룹 FG 비율이 학습 중 떨어짐": FG 라벨이 없어 직접 재지 못했다. TALK는 "끌림은 epoch 25에 이미 있고 더 안 자람 → 초반 고정"이라고 했다 (36행). PLAN의 "증폭" 가설과 다르다.
3. "coverage가 고리를 감지": 기록 없음 (AUROC 검색 0건).
4. "v1이 고리를 끊고 토큰 3배 절약":
   - v1 − maskedkd WGA +23.81은 성립 (RES 81, 감사 FAIL). 그러나 v1은 rollout(+0.25 [−3.65, +4.14], AUDIT 1176)·teacher_topk(−2.01)과 구별되지 않았다.
   - 사람이 후보를 v0로 바꿨다 (QUEUE 298행). v0의 새 seed 확인(H-A59)은 등록 조건 불성립이었다.
   - "토큰 3배"는 실험(E1)이 돌지 않아 검증되지 않았다.
5. "편향 없으면 해 없음": CUB·Aircraft에서 v1 − maskedkd +1.06/+1.76, CI 0 포함 (RT 75, 275). "해가 없다"로 읽을 수는 있지만 비열등성 검정은 아니다.

---

## 6. 긍정적·중립적 발견 (표시: [긍정] / [중립])

모두 감사 전이다 (PASS 0).

- [긍정] 감사관은 숫자 검증에서는 일관되게 정확했다.
  - 22번 모두 인용 run의 수치·digest·seed를 확인했다.
  - 진짜 결함 넷을 잡았다:
    - seed 재사용 (#1부터 로그, #9에서 AUDIT.md)
    - config 수 오기 (#4)
    - +0.50 → +0.94 오기 (#15)
    - CI 반올림 (#19a)
  - 비열등성처럼 쓴 문구도 잡았다 (#2).
- [긍정] seed 재사용 결함은 감사로 발견돼 하네스 규칙이 바뀌었다 (screen seed 1·2·3 금지, QUEUE 16행). 연구자는 새 seed 4·5·6 재현을 사전 등록했다. 결과: suffdisc − maskedkd @12 acc/WGA +5.50/+37.59, +5.42/+45.86, +4.17/+35.34 (AUDIT 664–666). 세 seed 모두 같은 방향이었다. 다만 주장은 위치 편향 때문에 철회됐다.
- [긍정] MaskedKD의 소수 그룹 붕괴는 여러 곳에서 같은 방향으로 재현됐다.
  - Waterbirds K=12 WGA 22.31 (random 37.34보다 낮음, RT 511, 516). K=29 38.59 (RT 512).
  - 게이트 3 online − frozen −22.81 [−26.69, −18.93] (RES 80).
  - cub_lt에서도 maskedkd tail 44.00이 rollout 48.78·lateroll 49.78·v1 50.33보다 낮다 (RT 718–728).
  - "MaskedKD가 소수/꼬리 그룹에서 가장 나쁘다"는 두 무대에서 방향이 같다 (PROGRESS 14:00 요약 5번).
- [긍정] cub_lt 게이트 2 P1 성립: v1 − maskedkd tail +6.33 [+1.72, +10.94], 전체 +3.50 [+0.60, +6.40] (RES 51; RT 681). 감사에는 내지 않았다.
- [긍정] Waterbirds v0(trustfilt) − lateroll WGA: seed 1·2·3에서 +8.77 [+4.07, +13.47], seed 4·5·6에서 +7.76 [+3.06, +12.47] (RES 9행). teacher 영역 필터가 lateroll 위에 더한다는 기록이다. 판정이 아닌 기록 항목이다.
- [중립] CUB lateroll@29 − maskedkd +1.17 [+0.75, +1.58] (RT 51).
  - 짝 CI는 0 밖이지만 threshold 1.92 아래다. Aircraft에서는 rollout 대비 −0.14로 이전되지 않았다.
  - 감사관 판단(로그): "depth-restricted rollout, novelty weak".
- [중립] TrustMask v1의 이미지별 신뢰 가중치는 CUB·Aircraft 모두 maskedkd 대비 평균이 양수다 (+1.06, +1.76). 그러나 CI는 0을 포함한다. 가중치 몫(v1 − lateroll)은 Aircraft +0.76, CUB −0.11로 방향이 엇갈린다 (RES 117행).
- [중립] 이미지별 예산 방향:
  - 무작위 전부/없음 배분도 고정 K보다 나았다 (대리 지표).
  - 어떤 신호도 무작위를 넘지 못했다 (RES 186행, H-C22).
  - H-A32에서 셋으로 나누는 배분은 모두 고정 K보다 낮았다 (RES 115행).
  - 깨끗한 음성 결과로 쓸 수 있다.
- [중립] ToMe는 CUB·Waterbirds clean 정확도에서 강했다 (예: Waterbirds K=12 89.96). 그러나 cub_lt tail에서 29.33으로 가장 낮았다 (RT 723, MaskedKD 대비 −14.67, TALK 77행). 같은 비용으로 맞추지 못한 비교(×1.16–2.69)다.
- [중립] Codex 아이디어 중 시험한 개념 커버리지는 Waterbirds(H-W23)와 CUB(H-C20) 두 곳에서 모두 random보다 나빴다. 같은 계열을 다시 볼 이유가 없다는 근거가 된다.
- [중립] 감사관 로그의 노벨티 판단은 기록해 둘 만하다.
  - suffdisc는 ERASER·Sufficient Input Subsets·Extremal Perturbations의 KD 응용.
  - lateroll은 depth-restricted rollout.
  - v1·v0는 MaskedKD §5.1 teacher-guided masking·attention rollout과 가깝다.
  - TALK도 v0를 "LeaF(NeurIPS 2025) 규칙의 비전·비용 상각판"이라고 했다 (106행).

---

## 7. 기록 사이의 불일치·확인 필요

1. AUDIT.md의 이유 문장과 감사 로그가 다르다 (둘째 문단 누락, 22번 모두). 재구성할 때는 로그가 원본이다.
2. RES "확정" 절의 감사 이력이 라운드 40에서 멈춰 있다 (RES 4행). 감사는 22번이다.
3. TALK 게이트 1 표의 ToMe clean 89.7과 RT 90.21 (3-seed)이 다르다.
4. TALK의 "학습 run 435, 사람 커밋 26"은 집계 기준이 없어 대조할 수 없다 (내 집계: runs/ 519, 11-04 05:30 UTC까지 497; cjh 커밋 11-04까지 59).
5. CUB promotion threshold가 기록에 따라 2.69(RES 188–189, 10-31)와 1.92(RT 11)로 다르다. seed가 더해지며 σ가 바뀐 것으로 보이지만, 바뀐 시점의 기록은 찾지 못했다.
6. AUDIT.md의 판정 3번 반복과 빈 틀 블록의 원인 기록이 없다.
7. 그림 스크립트의 시각은 KST, AUDIT·run id는 UTC다. 섞어 읽으면 9시간이 어긋난다.

---

## 8. 사람 지시(QUEUE) 전체 시간순 (KST, 모든 계획·방향 전환)

| 시각 (KST) | 지시 요약 | QUEUE 행 |
|---|---|---|
| 10-31 17:30 | suffdisc 계열(center 부모, 가운데 근처 원판)은 위치 편향이라 주장 대상에서 뺌 (center@49가 같은 총비용에서 suffdisc@12를 이김, H-W32). 타당성 요건 추가. 감사 증거에 전체 job 이력. screen seed 1·2·3 금지, 잡음 seed 4·5. CUB 관문을 "MaskedKD@98 ≥ Full − 0.5, 시드 평균"으로 | 10–16 |
| 10-31 18:30 | 목표는 강건성이 아니라 KD의 FLOPs 효율. 1단계 CUB, 2단계 Waterbirds. 주 지표 = 평균 정확도(허용 오차 = KD 이득의 절반, 최대 1%p) + GFLOPs. WGA는 진단값 | 18–26 |
| 10-31 20:40 (21:00 고침) | 참고: Allen-Zhu & Li multi-view 가설. 사람의 TrustMask 실험 소개. TrustMask 발전형 screen run 딱 1개. teacher_map과 teacher_topk 기준선 추가 | 28–35 |
| 10-31 22:20 | CUB 관문 MaskedKD 조건 실패는 "kept as a finding"으로 두고 진행 | 37–38 |
| 11-01 | 연구 질문 전환: student 학습 상태에 따른 이미지별 teacher 토큰 예산. rollout 변형 탐색 중지 (노벨티 없음). 선행연구 경계 표. ALLOC_REFS 5개. lateroll은 "가장 강한 고정 K 기준선"으로 final 1·2·3. 0단계 생사 판정 H1–H3 | 40–83 |
| 11-01 22:40 | H-C22 "방향 종료"에 대한 판단: 전부/없음 집중을 학습으로 확인 (dynkd·rand_dyn, P1·P2 등록) | 85–95 |
| 11-02 08:50 | 이미지별 예산 방향 종료. 새 선택기 탐색 금지. lateroll 감사 요청. Aircraft stage 2와 미리 적은 이전 판정 규칙. 데이터셋별 분기 금지 | 97–117 |
| 11-02 14:10 | 감사 STUCK 해제 (past locks). Aircraft HF 미러 | 119–121 |
| 11-02 14:30 | 묶음에 diff 본문·PROPOSALS·git log 추가. 또 막히면 재요청하지 말 것 | 123–124 |
| 11-03 11:50 | 묶음 순서 변경 (180k 안에 들어감) | 126–127 |
| 11-03 12:10 | lateroll을 감사 PASS 전에 Aircraft에서 돌림 (`STAGE2_PREAUDIT`). 결과는 "감사 전"으로만 | 129–133 |
| 11-03 16:10 | stage 2 관문을 kd_only로. H-A20 재제출. 묶음 한도 400k | 135–137 |
| 11-03 16:50 | 새 방향 = TrustMask 강화 (Aircraft 탐색, 11/4 09:00 KST 1차). 노벨티 표, 기준 재현, 약점 진단, 강화 시도. LeaF·MaskedKD·Token-Pruned Pose Transformer 선행 | 139–175 |
| 11-03 17:15 | 정정: TrustMask 판정의 비교 대상은 MaskedKD | 177–184 |
| 11-03 17:25 | 정정 2: 모든 선택기는 TrustMask 틀 안에서 (v<N> 버전 사슬) | 186–191 |
| 11-03 18:40 | 범용성 기준: Aircraft와 CUB 둘 다 양수 + 하나 이상 CI 하한 > 0. 하이퍼파라미터는 데이터셋 밖 규칙 | 193–199 |
| 11-03 18:40 (정정) | 이미지별 토큰 수는 사람 노트 방식 (0.67K/K/1.33K, teacher_ok 신호) | 201–210 |
| 11-03 20:20 | Waterbirds 한정 방식 금지 | 212–216 |
| 11-03 20:50 | 마감 계획: 11/4 11:00 동결, Caltech-256 held-out, 16:00 KST 최종 요약 | 218–231 |
| 11-03 23:15 | 동결 전 세 실험 A(v1m)·B(v1@20)·C(v1s) | 237–248 |
| 11-03 23:30 | Waterbirds 폐기 (`config.RETIRED`) | 233–235 |
| 11-03 23:30 | 일시 정지: 새 job 금지, 대기 job 11개 삭제, A·B·C 철회, 동결·Caltech 보류. 멘토 피드백으로 질문 재설정 | 250–256 |
| 11-04 01:40 | 새 틀과 세 게이트 (1 teacher가 고르면 더 나쁜가, 2 cub_lt, 3 고리인가 물려받음인가). Waterbirds 복귀. 새 선택기 금지. 09:00·14:00 요약 | 258–294 |
| 11-04 08:50 | 게이트 2 목록에 v0·tome 추가. 게이트 1 해석 정정: 후보를 v0로 (사후 관찰). 감사 기준 WGA | 296–301 |
| 11-04 08:58 | CelebA 추가 (25 job), Waterbirds v0 확인 실험 (seed 4·5·6) | 303–309 |
| 11-04 09:03 | CelebA·Waterbirds에 v0 분해 세 변형 (attn, pure, @20) | 311–317 |
| 11-04 09:10 | 빠진 대조군 lateroll (Waterbirds·CelebA) | 319–323 |
| 11-04 09:15 | 순서: CelebA 먼저, Waterbirds lateroll은 그 뒤 | 325–328 |
| 11-05 16:50 | 루프 닫음. 새 job 금지. PROGRESS에 종료 요약. 다시 열 때 할 일: CelebA 데이터 준비, 감사 STUCK | 3–7 |

- 실제 순서와 다른 점: 09:15 지시는 Waterbirds lateroll을 CelebA 뒤로 미뤘다. 그런데 CelebA가 이미 실패해 있었고, Waterbirds lateroll final run의 제출 시각은 1104_0250 UTC(11:50 KST)다 (RT 509–510). 왜 이 순서로 제출됐는지는 PROGRESS를 맡은 문서에서 확인해야 한다.

### 8.1 DAILY.md (전문, 2개 항목)

- 10-30 (DAILY 11–17행):
  - MaskedKD는 K가 작을수록 최악 그룹을 크게 잃는다 (K=12 WGA 23.31 < random 33.83).
  - center가 K=12에서 강한 기준이다.
  - teacher 충실도 대리 지표는 그 선택기로 학습한 student로 재야 한다.
  - gradroll@12가 maskedkd·rollout을 크게 이김 (screen 60.90, final s1 63.16).
  - suffdisc는 2-seed로 center를 +7.14 앞섬.
- 10-31 (DAILY 3–9행):
  - CUB 전환.
  - lateroll@49만 허용 오차(문턱 81.50) 안 (82.11).
  - TCKD는 같은 K 안에서 정확도 순위와 맞음. 그러나 그 신호로 만든 방법 근거(H-C5~H-C13)는 기각됨.
  - K=12에서는 모든 선택기가 CE보다 낮음.
  - 20:21 UTC부터 스케줄러가 꺼짐.
- 11-01 이후 DAILY 항목은 없다 ("하루 1번" 규칙 미이행, AGENT_PROMPT 93행).

---

## 9. 그림 폴더 (`/Users/choejihu/R2E/maskedkd_loop_figs/`)

각 그림은 같은 이름의 .png·.pdf가 있다. 설명은 생성 스크립트의 docstring·제목에서 옮겼다. 데이터는 `runs.json`, `jobs.json`(폴더 안)이다.

| 파일 | 내용 (스크립트) |
|---|---|
| fig_loop | 루프 구조: 사람, agent 라운드, 잠긴 harness, 스케줄러, 감사관, 단계 (make_figs.py) |
| fig_timeline | 10-30~11-04 01:00 KST 동안의 단계·발견, GPU 점유, 사고, 사람 개입 (make_figs.py, 영어) |
| fig_timeline_final / fig_timeline_final_en | 탐구 0~3 + 강건성 전환 (~11-04 16:00 KST). (a) 단계와 결론, (b) GPU 점유 (빨강 = 45분 넘게 놂, 회색 = 일시 정지), (c) 멈춘 원인과 사람 개입 23회 (make_timeline_final(_en).py) |
| fig_phases | 단계별 핵심 방법 비교 5칸: (a) Waterbirds K=12, (b) CUB 토큰 선택, (c) CUB 이미지별 예산 screen, (d) Aircraft 이전 K=29, (e) TrustMask 기본형 CUB screen (make_phase_fig.py) |
| fig_methods | 방법론 도식 (합성 지도): 공통 틀, 토큰 고르는 방법 5가지, 이미지별 예산, TrustMask shared/gap/pruned (make_method_fig.py) |
| fig_catalog | 시도한 방법 전부의 카드 (14×14 격자 + 한 줄 설명 + 결과 태그) (make_catalog_fig.py) |
| fig_explorations, fig_e0_waterbirds, fig_e1_cub_tokens, fig_e2_budget, fig_e3_trustmask | 탐구별 핵심 그림 (영어): E0 "Waterbirds: WGA collapses under MaskedKD" (K=12) + "the average hides the collapse"; E1 "CUB: which tokens? Maps barely differ"; E2 "No signal beats random" + "Graded counts ≈ random counts"; E3 "Aircraft: trust weight > teacher picks (CI includes 0)" + "CUB: same ordering; teacher top-K not run on CUB" (make_expl_figs.py) |
| fig_e1_key | CUB K 곡선 + K=29 maskedkd 대비 짝 차이 ("only lateroll is significant") (make_e1_fig.py) |
| fig_e2_key, fig_e2_simple | 이미지별 예산: 전부/없음 곡선 (CUB screen 0·4·5), 등급 배분 vs 무작위 vs 고정 K (CUB final) (make_e2_fig.py, make_e2_simple.py) |
| fig_e3_chain | 탐구 3: 약점 진단 → 부품 추가 흐름도 (한국어) (make_e3_chain.py) |
| fig_e3_forest | Aircraft·CUB K=29 maskedkd 대비 짝 차이 + 95% CI (make_e3_forest.py) |
| fig_e3_simple | 캐시 teacher 지도를 어디에 쓰나 (Aircraft/CUB K=29) (make_e3_simple.py) |
| tab_e3 | 탐구 3 결과표 그림 (final K=29, 짝 t CI, GFLOPs 캐시 상각 포함) (make_e3_table.py) |
| fig_gates | 게이트 1·3: Waterbirds K=29 WGA + K=12 "same ordering" (make_gate_fig.py) |
| fig_gate2 | 게이트 2: cub_lt K=29 tail/head 정확도 (make_gate2_fig.py) |
| fig_r1_loop, fig_r2_whopicks, fig_r3_decomp | 강건성 절: R1 "Same rule, same K — whose attention?" (게이트 3), R2 "Who picks the teacher's tokens?" (게이트 1), R3 "What inside v0 matters, and at what cost" (v0 분해, seed 4–6). 스크립트에 R4(게이트 2)가 적혀 있지만 fig_r4 파일은 없다 (make_robust_figs.py) |

- 그림은 11-04 발표 전후에 만들어졌다 (timeline 끝이 11-04 16:00 KST). 11-04 오후~11-05 결과(H-A59 확인 실패, H-A66 cub_lt 고리 불성립, H-A67 cub_lt v0 − lateroll −2.44 등)가 반영됐는지는 그림 데이터(runs.json)를 열어 확인하지 않았다.

---

## 10. 이 문서가 읽은 범위

- 기간: 2026-10-29 (저장소 첫 커밋 892df538) ~ 2026-11-05 (루프 종료, 마지막 커밋 070ba8ae 이후 surgical·corrected 커밋은 루프 밖이라 제외).
- 전문을 읽은 파일:
  - AUDIT.md 1–1353행 전부, 감사 로그 22개 전부
  - 아이디어 로그 7개 전부
  - RESULTS_TABLE.md 1–729행 전부
  - README.md 1–99행, agent/AGENT_PROMPT.md 1–95행, AUDIT_PROMPT.md 1–72행, IDEAS_PROMPT.md 1–26행
  - BOOT_STATUS.md 1–58행, INVALID.md 1–11행, QUEUE.md 1–329행, DAILY.md 전부
  - maskedkd_plan_1104.md 1–71행, maskedkd_talk_1104.md 1–107행
- 일부만 읽은 파일:
  - PROPOSALS.md: Codex 절(4, 166, 448, 567, 849, 1946, 1950행)과 8–13행만 읽었다. 그 밖은 키워드 검색 결과 줄만 봤다 (H-W3, H-W23, H-C20, H-W30, H-A59 등).
  - RESULTS.md: 1–8, 105–130, 185–202행과 9–11, 42–44, 50–52, 74–81, 197, 298, 341행만 읽었다.
  - docs/SETUP.md: 머리글과 검색 줄만 (21–331행 일부).
  - agent/loop.sh: 9–32, 66–130, 189행 근처.
  - harness/config.py·evidence.py: 검색 줄만.
  - agent/logs/stage2_boot.log: 180–200행.
  - PROGRESS.md: 다른 문서 담당이라 인용 확인용 검색 줄만.
  - 그림 폴더: 파일 목록과 생성 스크립트의 docstring·제목. 그림 이미지 자체와 runs.json·jobs.json은 열지 않았다.
- 읽지 않은 것:
  - PROPOSALS.md의 H 항목 대부분 (약 140개 가설의 등록 본문)
  - RESULTS.md의 분석 절 대부분 (203–383행)
  - analysis_out/ 출력, runs/*/metrics.json, queue/
  - agent/logs/loop.log·sched.log·audited_requests.md (감사 요청 원문은 AUDIT.md에 같은 내용이 있음)
  - harness 코드 본문, selectors/ 소스
  - surgical·corrected 디렉터리 (루프 종료 뒤 작업)
