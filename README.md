# My-Failure: MaskedKD 기반 효율적 ViT 지식 증류 연구 전체 기록 (2026-09 ~ 12)

이 레포는 보고서를 쓰기 위한 **정리 전 원자료**다. 실패만이 아니라 시도한 설정, 실험, 결과(긍정·부정·중립), 설계 결정, 만든 도구, 계획을 빠짐없이 모으는 것이 목적이다. 정리·요약은 나중에 한다.

연구 주제: MaskedKD(Son et al., ECCV 2024, arXiv 2302.10494. student 마지막 블록 CLS attention 상위 K개 패치만 teacher에 넣어 teacher 연산을 줄이는 방법)를 출발점으로, ViT 지식 증류를 더 효율적으로 만들기. 멘토 방향은 "경량화를 경량화": 해석 가능성 기법으로 teacher 입력 토큰을 더 잘 줄이기(Efficiency, Teachability).

작성: 2026-12-01. Claude(Opus 5.5)와 하위 에이전트가 각 레포·기록을 읽고 작성. 모든 숫자에 출처(파일·줄·커밋·run id)를 달려고 했다. 추정은 "(추정)", 없는 것은 "기록 없음"으로 표시.

## 파일 목록

| 파일 | 다루는 기간 | 출처 | 크기 |
|---|---|---|---|
| `raw/01_sept_repos.md` | 09-20 ~ 09-29 | aim-lab-test-1, 2(원격 브랜치 3개 포함), 3, kshs-aimlab-benchmarks(브랜치 포함), HKD-with-MaskedKD, hkd-maskedkd | 450줄 |
| `raw/02_oct_repos.md` | 09-22 ~ 10-28 | aim-lab-test-4, 5(브랜치 7개, 결과는 `results-cv2`), 6, 777 | 493줄 |
| `raw/03_loop_progress.md` | 10-29 ~ 11-05 | Loop-Research-for-MaskedKD 자율 루프: PROGRESS.md 전체(2,951줄), agent/QUEUE.md, DAILY.md, 커밋 1,258개 | 약 5,500줄 |
| `raw/04_loop_audit_proposals.md` | 10-29 ~ 11-05 | 같은 레포: AUDIT.md, 감사 로그 22개, Codex 아이디어 로그, RESULTS_TABLE.md, 에이전트 프롬프트, 11-04 계획·발표 원고 | 941줄 |
| `raw/04b_loop_proposals_results_analysis.md` | 10-29 ~ 11-05 | 같은 레포: PROPOSALS.md 가설 271개, RESULTS.md 전체, 분석 작업 231개, 선택기 29개, 실행 519개 집계 | 약 6,000줄 |
| `raw/05_nov_paper_repos.md` | 11-16 ~ 11-25 | paper(커밋 28, PR 3), Efficient-KD-for-Vision(커밋 7, 발표 19장) | 994줄 |
| `raw/06_surgical_study.md` | 11-12 ~ 11-13 | Loop-Research-for-MaskedKD `surgical` 브랜치, 서지컬 계획 문서, 대화 기록 | 87줄 |
| `raw/07_corrected_distillation.md` | 11-13 ~ 11-16 | 같은 브랜치 `harness/twophase.py`, `corrected/`, `analysis/masked_teacher_dissection.py`, 직접 읽은 선행연구 | 70줄 |
| `raw/08_quick_colab_and_same_view.md` | 11-16 ~ 11-17 | 같은 브랜치 `quick/`, Claude 메모리 기록 | 95줄 |
| `raw/09_process_and_collaboration.md` | 전체 | 대화 기록, 메모리 | 44줄 |
| `raw/10_local_only_records.md` | 10-04, 11-18 | GitHub에 없는 로컬 폴더: 서베이 통제 실험 첫 설계(`aimlab`, 커밋 없음), TrustMask 그림 프롬프트(`aim lab test 4/output`) | 약 80줄 |
| `raw/11_openresearch_setup_to_noise_teacher.md` | 11-24 ~ 11-27 01:30 | OpenResearch 프로젝트 "upgrade MaskedKD": 실험 노드 Exp0~Exp13(75개), 대화 기록, 결과 문서(exp5/exp7/exp8), 코드 브랜치 | 721줄 |
| `raw/12_openresearch_anatomy.md` | 11-27 01:30 ~ 11-28 23:00 | 같은 프로젝트: Exp14~Exp28(76개 노드, 서버 큐로 실행), 학습 없는 probe 1~17, 사전등록 B~H, 서버 결과 백업 | 911줄 |
| `raw/13_openresearch_direction_search.md` | 11-28 23:00 ~ 12-01 | 같은 프로젝트: VFM 파일럿, 편향/분산 방향, 해석가능성 probe I1, 사수 피드백, 연속 학습·OOD·보정·연속 분할·캐시 attribution(T1), 모의 심사 | 770줄 |
| `raw/14_openresearch_high_project.md` | 11-29 ~ 12-01 | 별도 OpenResearch 프로젝트 "high": 실험 노드 76개(노드 설명, run 로그), 하위 에이전트 보고서, Claude 메모리. 가린 teacher(CIFAR-100 10%, ViT-B → ViT-Ti), PyCIL iCaRL, Mammoth DER++, ECD, SAMerging, 해석가능성 token 선택 | 297줄 |

| 폴더 | 내용 |
|---|---|
| `figures/` | 모든 MaskedKD 관련 레포와 로컬 폴더의 그림·발표 파일 418개(168MB, 680개 중 같은 내용 262개 제외). `figures/INDEX.md`에 파일마다 원래 레포·브랜치·경로와 같은 파일이 있던 다른 위치를 적었다. `loop_figs_1104/`는 11-04 루프 발표 그림과 생성 스크립트. paper 레포의 다른 저자 논문 PDF 62개는 저작권 때문에 제외. |
| `claude_memory/` | Claude 메모리 중 MaskedKD 관련 2개를 그대로 복사. Imagewoof 숫자의 유일한 출처. |
| `docs/` | 레포 밖 `~/R2E/`에만 있던 11-04 계획·발표 원고와 서지컬 계획 초안. |

03과 04b는 겹치는 부분이 있다(같은 가설을 PROGRESS와 PROPOSALS 양쪽에서 기록). 03은 진행·결과 흐름, 04b는 가설 등록 내용과 분석·실행 집계가 중심이다.

## 큰 흐름 (원자료 기준, 정리 전)

1. **9월 (01):** Waterbirds, COCO-10에서 scratch DeiT-Ti. KD가 CE를 못 이기거나 방법 간 차이가 잡음 수준. seed 하나의 이득이 다른 seed에서 뒤집힘. 마스킹해도 학습 속도는 그대로(데이터 로딩 병목, 약 152 img/s). ImageNet 초기화 student로 바꾸자 Waterbirds 바닥 문제가 사라짐.
2. **10월 (02):** aim-lab-test-5에서 처음으로 KD > CE 확립(CUB +1.62, DeiT-B teacher 미세조정 + 사전학습 DeiT-Ti). MaskedKD 15%는 Waterbirds 최악 그룹 −18.48, rollout은 −2.13. aim-lab-test-6(다중 충실도 보정)과 777(원인 분석)은 설계만.
3. **자율 루프 10-29 ~ 11-05 (03, 04, 04b):** 가설 약 280개, 학습 519회, 분석 231회, 감사 22회 중 통과 0. rollout 계열 > 마지막 층 attention, Waterbirds 되먹임(online 38.59 vs frozen 61.40), 이미지별 예산 실패, TrustMask CI가 0 포함.
4. **서지컬 11-12 ~ 13 (06):** Surgical Fine-Tuning 경향이 토큰 선택으로 옮겨오지 않음. 최적 블록은 이동 유형과 무관하게 9 근처.
5. **보정 증류 11-13 ~ 16 (07):** 가린 teacher를 드문 전체 패스로 비편향 보정. 하네스 코드는 만들었으나 서버 실행 기록 없음.
6. **하네스 밖 빠른 실험 11-16 ~ 17 (08):** 보정·캐시·머리 방법 전부 실패. 가린 teacher가 전체 teacher보다 좋은 선생(정규화 효과). same-view KD(sv25)만 양성.
7. **논문 11-16 ~ 25 (05):** 서베이 + 통제 실험("Efficient KD for Vision: 무엇을 아끼고 무엇을 잃는가")으로 전환. 11-24 랩미팅 발표.
8. **OpenResearch 1: 11-24 ~ 27 (11):** 새 하네스(DeiT-S → DeiT-Ti 로짓 KD, 캐시·GPU 증강·토큰 드롭 forward). ImageNet-100 30 epoch에서 KD 이득 자체가 작아(+1.1) CIFAR-100으로 옮김. CIFAR 게이트 통과(KD − CE +4.23). MaskedKD 50% 61.28 > KD 59.99(seed 4개 +1.22). teacher 연산 40% 이하는 어떤 방법도 이득을 못 지킴. teacher 입력 Gaussian noise 0.5가 최고(62.22), 온도 대조군은 KD와 같음. 대조군 대부분이 LM 쪽 선행연구 2611.11598에 이미 있음.
9. **OpenResearch 2: 11-27 ~ 28 (12):** "teacher 정확도는 떨어지는데 학생은 오른다"를 해부. 정답 확률 성분이 이득의 약 절반, DKD와 마스킹/노이즈 이득은 거의 더해짐(65.03). 방법 후보(DSC, 적응형 마스킹, 스케줄, 클래스 이동)는 모두 61.0~61.5에서 멈춤. 안 본 데이터 teacher(OOF)가 +0.99. mixup/cutmix에서 마스킹 이득이 사라짐(65.07 대 65.25) → 결론은 정규화 효과.
10. **OpenResearch 3: 11-28 ~ 12-01 (13):** 3일 동안 방향이 여덟 번 바뀜. VFM 특징 증류 파일럿(순위 = 목표 충실도 순위), view-marginal/편향·분산 정리(출력 쪽 선행연구 2503.16870 있음), 랩 과제로 재정렬, 해석가능성 probe(25% 이하에서 Chefer 등이 teacher를 훨씬 잘 보존). 사수 피드백(정규화는 기여 아님 / 안 해본 세팅 / 기존 논문 세팅 그대로) 뒤 연속 학습 게이트 실패, OOD 강건성 전달 없음(보정만 나빠지고 온도로 복구), 연속 분할 H1 기각. 캐시한 Chefer 맵이 12.5%에서 teacher 정확도 55.1(무작위 23.2)을 지켰지만, 학생 학습(T1)에서는 epoch 20까지 MaskedKD와 차이 없음(52.1 대 53.4) → 사용자 지시로 중단.

11. **OpenResearch 프로젝트 "high": 11-29 ~ 12-01 (14):** 13과 같은 시기의 별도 프로젝트. CIFAR-100 10%(ViT-B → ViT-Ti scratch)에서 random 25% 마스킹이 +1.85(label smoothing teacher) / +2.08(no LS teacher), 학생 attention 선택 = random 선택, softening·held-out view 가설 기각. 사수 피드백 뒤 기존 설정을 그대로 쓴 연속 학습(PyCIL iCaRL 65.50/49.34 재현, exemplar target 수리 전부 실패), DER++ view 정렬(buffer 200/500/2000에서 −7.0/−5.7/−1.1, 예측과 반대), evidence-conditioned distillation(효과 없음), SAMerging 재현(공개 설정 81.81 = 논문 부록, 본문 87.1과 불일치)으로 옮겼다가 랩 방향으로 복귀. 같은 teacher 정확도에서 경쟁 class 근거로 고르면 teacher의 경쟁 class 순위가 가장 잘 보존되지만(probe), 학생은 random 대비 +0.37(기준 +0.8 미달). 정답 근거 선택은 random보다 −0.78(seed 3개 모두). 사용자 판단으로 중단.

## 보고서에 쓰기 전에 확인할 것

- **원본이 레포에 없는 숫자:** 08의 Imagenette·Imagewoof 학습 결과(sv25 66.79 등)는 어느 레포에도 결과 파일이 없고 Claude 메모리(`claude_memory/maskedkd-loop-project.md`)에만 있다. 서버 `~/night_out`, `quick_corrected_out`, Colab 출력으로 다시 확인해야 한다.
- **결과가 없는 계획:** 11-17에 계획한 same-view 대조군(mkd25_aug, mkd50, sv25_cross, masksub25, mkd25_msub, imagenet20, ce_aug25, sv35/sv50/mkd15, sv25_rand, sv25_both, swap, DeiT-B teacher, τ1) 결과 기록 없음. 서지컬 CIFAR seed 2·3과 CelebA 최종 결과, `corrected/` 하네스 그리드 실행 여부도 기록 없음.
- **하위 에이전트가 만든 표:** 03의 2.2~2.8절과 부록 B, 04b의 대부분은 여러 하위 에이전트가 나눠 읽고 합친 것이다. 표본 대조는 했지만 모든 숫자를 줄 단위로 재확인하지는 않았다. 보고서에 넣을 숫자는 인용된 줄을 한 번 더 확인할 것. 03 부록 C는 원본 노트를 붙인 것이라 중복과 영어·한국어 혼용이 있다.
- **원자료 안의 불일치 (발견된 것):**
  - 11-04 발표의 ToMe 정확도 89.7 vs RESULTS_TABLE 90.21 (04).
  - "학습 435회 / 사람 커밋 26개"는 세는 기준이 없어 재현 불가. 실행 폴더는 519개(스모크 12 포함) + 보관된 CIFAR 45개 (03, 04, 04b).
  - PROPOSALS 안에서 스스로 정정된 기록 4건(H-A68, H-A179, H-A103 오기, gate 1이 test WGA로 등록되고 val WGA로 판정) (04b).
  - aim-lab-test-5의 gap=0 TrustMask 설정은 test 결과를 보고 고른 것이라는 기록 (02). 05의 CelebA 데이터 크기 실험도 test 결과를 본 뒤 설계.
  - 11-25 발표 대본이 발표 자료 메모보다 강하게 주장한 곳 3군데 (05).
  - 루프 종료 때 요청된 마감 요약은 작성되지 않음. 10-31 자동 저장 커밋이 사람 커밋 2개를 되돌림 (03).
- **감사 기록 손실:** 루프 스크립트가 감사 사유의 둘째 문단부터 AUDIT.md에 옮기지 않았다. 전체 사유는 `agent/logs/audit_*.log.final`에만 있다 (04).

- **11~13의 추가 주의 (각 파일 끝 절에 전체 목록):**
  - 11~13은 하위 에이전트 3개가 OpenResearch 실험 노드 덤프, 대화 기록(UTC → KST 변환), 결과 문서를 나눠 읽고 쓴 것이다. 대화 시각과 메모리·문서 머리말 시각이 10분~1시간 어긋나는 곳이 많다(둘 다 적음).
  - 12의 학습은 거의 전부 서버 큐 실행기(`~/offorx`)로 돌아 OpenResearch 노드에는 결과가 없다. 숫자는 서버 결과 백업에서 다시 계산했다. Exp23-INF-R50 최종값은 백업에 없음(ep72까지만).
  - Exp19-KDs1/M50s1은 이름은 seed 1이지만 실제 config는 seed 3.
  - 같은 비교가 지표에 따라 다른 값으로 남은 곳: Exp5 KD−CE 2.29(last-3) vs +2.36(짝지은 최종), DKD-M50 +0.65(최종) vs +0.35(last-3) 등.
  - 13의 T1 계획은 100 epoch + 전체 KD 조건이었으나 실제로는 50 epoch, 전체 KD 없음, epoch 15~20에서 취소. 하위 에이전트(GPT)가 인용한 논문 대부분은 본문 미확인.

## 그림

- `figures/12_cause_formation.png`: OpenResearch 프로젝트에서 만든 유일한 그림 파일 (12번 6절에 해석과 함께 넣음). 나머지 결과는 모두 표와 숫자로만 남아 있다.
- 올리지 않은 것: `literature/xiao-backgrounds-fig1.png`는 선행 논문(Xiao et al., 배경 의존성 연구)의 그림이라 저작권 때문에 올리지 않음. 실험 결과 대화형 차트 `interp/orx-chart.html`은 데이터가 비어 있는 틀이라 올리지 않음.
- 9~11월 다른 레포와 로컬 폴더의 그림·발표 파일 418개는 `figures/` 아래 레포별 폴더에 있다. 원래 위치는 `figures/INDEX.md`. 내용을 읽고 원자료 글에 반영하지는 않았다.

## 읽지 않은 것

- 그림은 `figures/`에 모두 올렸지만 내용을 읽고 원자료 글에 반영하지는 않았다. 이미지별 `*.csv.gz`, 대부분의 소스 코드(설정 확인용으로만 훑음), 실행별 `history.json`·로그·stdout.
- 01: aim-lab-test-2 삭제 방법 문서 3개 일부, aim-lab-test-3의 screen 외 설정, kshs의 epochs/mask_validation/per_class CSV.
- 02: aim-lab-test-4 문서 일부(RANDOM_ANNEAL, FULL_TO_MASKED_PILOT, STAGE1B_RUNBOOK 전체).
- 05: 문헌 PDF 62개, 축별 읽기 노트, 세부 감사 파일, 분류표·체크리스트 초안의 논문별 행.
- 루프 레포의 queue/, state/, archive/(일부 grep만).
- 서버와 Colab의 결과 파일, 랩미팅 이후 피드백, 멘토 Slack 대화 (접근 불가 또는 기록 없음).

## 다루지 않은 레포 (MaskedKD와 무관)

R-E, MoTT, mul-li, Upgrade-DiNO, YOLO-67, CTRL-Drive, cat-attribute-labeler, build-an-slm, GC, paper-crew, c3412, schding-img, AIX, code, paper-review, All-You-Need(빈 레포).
