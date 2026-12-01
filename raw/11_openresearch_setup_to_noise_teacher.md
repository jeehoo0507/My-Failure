# 11. OpenResearch 프로젝트 1: 하네스 구축, ImageNet-100 → CIFAR-100 게이트, 프런티어, 노이즈 teacher (2026-11-24 00:30 ~ 11-27 01:30 KST)

작성: Claude. 정리 전 원자료. 출처: OpenResearch 프로젝트 "upgrade MaskedKD"의 실험 노드 덤프(Exp0 ~ Exp13, 75개 노드), 주 대화 로그(`conv/2026-11-23T1530_43a46835`, `2026-11-25T0536_0fc06e34` 앞부분, `2026-11-25T0536_d1e1d9e0`, `2026-11-26T1205_b6348d31` 곁가지 대화), 프로젝트 상태 메모리(Claude 메모리, KST 시각 기록), artifacts(`artifacts/exp0/`, `artifacts/exp1/`, `artifacts/exp5/`, `artifacts/exp7/`, `artifacts/exp8/`, `artifacts/literature/`), 코드 레포 `upgrade-maskedkd`의 커밋과 브랜치별 `configs/exp1.json`.

> **읽는 법**
> - 시각은 모두 KST. 대화 로그는 UTC라 +9시간 해서 적었다. 메모리 시각과 대화 시각이 다르면 둘 다 적고 "불일치"로 표시.
> - 정확도는 어떤 값인지 밝혔다. IN-100 30 epoch 실험: "최종"(30 epoch 끝 값, 노드 신호값)과 "마지막 5 epoch 평균"(대화에서 쓴 비교값). Exp5·Exp7 이후: "last-3"(마지막 3회 평가 평균, 사전등록한 주 지표)과 "최종"(마지막 평가 1회). 짝지은 차이와 CI는 마지막 평가의 이미지별 예측으로 한 paired bootstrap(10k)이다.
> - 노드 id·run id는 앞 8자리. "기록 없음" = 원자료에 없음. "(추정)" = 내가 추론. "(미확인)" = 원자료끼리 대조 못 함.
> - 이 구간의 평가 데이터는 모두 test split이다(IN-100 test 5,000장, CIFAR-100 test 10,000장). val/test 분리 없이 test 곡선의 last-3로 비교했다. 이 점은 11-26 밤 Claude 스스로 "설정 선택을 test 데이터로 했다"고 지적했다(9절).

---

## 0. 이 구간 한눈에

| 시기 (KST) | 단계 | 핵심 결과 | 이후 판정 |
|---|---|---|---|
| 11-24 00:30 ~ 01:35 | 질문 설정, Exp0 (학습 없는 probe) | 마스킹된 teacher ≠ temperature로 부드럽게 한 teacher. T*≈1.05, KL의 77%가 엔트로피를 맞춰도 남음 | 계속 유지 |
| 11-24 03:05 ~ 16:00 | Exp1 (IN-100, 30 epoch, C0/C1/C2/C4/C6', T=4) | MaskedKD − KD +0.63 ± 0.46 (seed 3), KD − CE +1.14 뿐 | "잴 수 없는 크기의 효과를 쫓았다"(리뷰 시뮬 3차) |
| 11-24 20:00 ~ 11-25 00:30 | Exp3/Exp4 (75/90% 마스킹, shuffled teacher) | MaskedKD 90% = KD, random 90% = KD, shuffled teacher는 CE보다 −4.2 | "90%도 공짜"(C1)는 곧 착시로 판명 |
| 11-25 00:39 ~ 02:23 | Exp5 (IN-100 25% 데이터) | 게이트(KD−CE ≥ 3pp) 실패 2.29, random 90% R=0.22 | C1 기각 쪽 |
| 11-25 02:09 ~ 09:00 | Exp7 CIFAR-100 전환, 게이트, 프런티어 | KD−CE +4.23 게이트 통과. R90 R=0.29(C1 기각). MaskedKD 50% 61.28 > KD 59.99. 40% 이하 연산은 어떤 방법도 무너짐 | 논문 축 = 연산 대비 이득 유지율 |
| 11-25 09:00 ~ 19:45 | Exp8 사전등록(N1/N2), probe, 복제, held-out | N2(예측 지표) 실패, KL 역U 모델 기각. noise σ0.5 62.22 최고 | N1 통과(11-26) |
| 11-25 21:00 ~ 11-26 23:35 | Exp9~12 노이즈 teacher 대조군 | TH = KD(softening 아님), K4 ≈ 1회, R50N 62.36(48% 연산), SYM < KD, STU < CE | 11-26 21:15 선행연구 2611.11598이 대조군 대부분 선점 |
| 11-26 20:51 ~ | Exp13 IN-100 100 epoch, Exp10 Tiny 준비 | IN-100 KD last-3 62.44 (11-27 03:30에 끝남) | 다음 구간 |
| 11-26 21:17 ~ 11-27 01:30 | 사용자 재구성 결정, Loop 레포 위 노이즈 pilot, 분석 틀 탐색 | "MaskedKD 자체 설명 E1~E4 검증"으로 전환. CUB-LT/Aircraft pilot 31개 걸어 둠 | 01:30 H-mem 프레임으로 교체(다음 구간 12번 문서) |

---

## 1. 프로젝트 시작과 연구 질문 정하기 (11-24 00:30 ~ 01:14)

### 1.1 출발
- 코드 레포 첫 커밋: `115c124 Initialize OpenResearch project` (11-18 21:01 KST). 실제 작업 대화는 11-24 00:30 KST(UTC 11-23 15:30)에 시작.
- 첫 메시지는 codex 에이전트가 "아이디어를 물어볼게요"라고 시작했고, 곧 claude-code로 교체됨(OpenResearch 핸드오프 기록).
- 사용자 첫 문제 제기(00:30, 원문): "MaskedKd의 크게 2가지 문제가 있다고 생각해 1. student 마스킹이 최선인 이유를 그저 몇가지 실험을 통해 보여줌 2. 성능 상승의 원인이 명확하지 않음".
- Claude 답(00:32, MaskedKD 본문 직접 읽음, arXiv 2302.10494):
  - 1번 부분 동의: 비교 실험은 DeiT-B→DeiT-S, logit KD, 50%, seed 3, 기준 4개(Student/Teacher/DINO/Random)뿐(p.10). 논문 표현도 "the only masking criterion that achieves similar to or better accuracy than the vanilla logit distillation" = 최선이 아니라 기준선과 비슷함.
  - 2번 강하게 동의: 커리큘럼 설명은 상관 관찰("seems to be negatively correlated", "may be attributed", p.11). 후반 "다양한 view" 근거(Table 5)는 DINO 마스크+Random 실험이지 MaskedKD 자체가 아님. Random 마스크도 초기 이득이 큼("MaskedKD and Random are the worst in teacher accuracy, but best in terms of student accuracy", p.11).
  - Claude가 세운 경쟁 설명(추정으로 명시): 가려진 teacher logit이 평평해져 temperature/label smoothing과 같은 효과일 수 있음.
- 목표 선택지 (A) 분석 논문 / (B) 원인 → MaskedKD보다 정확도 높은 새 방법 / (C) 같은 정확도에서 teacher 비용 더 절감. 사용자 선택(00:33): "원인을 확실히 알아내서 단순히 하나의 데이터셋이 아닌 MaskedKD보다 논문으로 제시할만큼 '좋은' 새 방법 만들기" → (B).

### 1.2 기준과 자원
- Claude가 제안한 "좋은 방법" 기준(00:33): teacher FLOPs와 정확도를 함께, 마스킹 25/50/75% 각각에서 MaskedKD 우세, 같은 FLOPs에서 +0.5pp 이상(seed 3, 표준편차보다 확실히 큼), 데이터셋 3개 이상(ImageNet 포함) × teacher-student 조합 2개 이상.
- 사용자 "a6000한장?" → Claude 비용 표(추정): IN-1k DeiT-S→Ti 300ep 4~5일, 100ep 1.5일, IN-100 100ep 3~4시간. 원인 분해는 IN-100에서, IN-1k는 최종 2~4회.
- 사용자 "내년에 있을 학회" → Claude: ICML 2027 빠듯, ICCV 2027(3월 초 추정) 빠듯, NeurIPS 2027(5월 중순 추정)이 가장 현실적. 이후 계획 기준 NeurIPS 2027.
- 첫 연구 질문(00:38): "MaskedKD 이득은 (a) 가려진 teacher 출력이 부드러워지는 효과, (b) 마스크가 매번 달라 view가 다양해지는 효과, (c) student attention 선택 중 무엇인가? 그 원인을 직접 최적화하면 같은 teacher FLOPs에서 MaskedKD를 이길 수 있는가?"
- 처음 설계한 Exp1(실행 전 폐기·수정): C0 CE / C1 KD / C2 MaskedKD / C3 엔트로피 맞춘 KD / C4 random / C5 MaskedKD+엔트로피 되돌림, 6조건 × seed 3, IN-100 100 epoch. 판정 "seed 표준편차 2배 이상, 약 0.3pp 이상".

### 1.3 노벨티 논의와 첫 선행연구
- 사용자(00:44) "노벨티를 어떻게 가져야 할까?" → Claude 선행연구 확인:
  - 적응형 temperature 붐빔: CTKD 2211.16231, Logit Standardization 2403.01427, Instance Temperature KD 2407.00115, CIST 2605.20357(샘플별 temperature, ImageNet 포함).
  - Masters 2512.22238: VLM teacher **가중치** 마스킹 → 입력 마스킹과 축이 다름.
  - 결론: 원인이 (a)면 노벨티 거의 없음("CIST와 뭐가 다르냐"). 비싼 학습 전에 학습 없는 Exp0으로 먼저 가리자.
- 사용자(00:58) "마스킹을 막 변형하는게 노벨티적으로는 높다는거지?" → Claude "반대. 마스크 변형은 원 논문이 이미 함. 노벨티는 '왜 되는지 밝힌 발견 + 바로 나오는 설계'".
- 리뷰 시뮬 1차(00:56, `simulate-reviewers` 스킬, 일반 ML 4인): S1(모양 변화 + 새 마스크로 MaskedKD·CIST 모두 이김) 노벨티 3.5–4 / S2(temperature 효과) 2–2.5 / S3(재현 안 됨) 1.5–2. 수정 목록 1위 "Exp0 먼저", 2위 "CIST·Logit Standardization을 같은 FLOPs로 비교".

### 1.4 서버·저장소 확인 (00:46 ~ 01:02)
- loop 서버: RTX A5000 24GB. 확인 시점에 사용자의 다른 작업(Loop-Research-for-MaskedKD 레포의 `celeba_scale`)이 GPU 91%, 4.6GB 사용 중.
- ImageNet-100: loop 공유 저장소 `<shared>/imagenet100_parquet`(17GB, train parquet 30개 + test 2개, 클래스 이름 매핑 포함). IN-1k 없음. home 디스크 여유 41GB. 기본 python에 torch 없음 → uv venv.
- 저장소: 새 GitHub 레포 만들지 않음. 프로젝트 로컬 git에 커밋, 실행 시 커밋 스냅샷이 서버로 전송. GitHub 공개 설정 꺼짐.

---

## 2. 하네스 구축 (11-24 01:01 ~ 02:10, 이후 계속 확장)

### 2.1 Exp0 probe 코드 (커밋 `11fe41b` 01:14, `9e50162` 01:23, `d102594` 01:26)
- 파일: `maskedkd/exp0_probe.py`(본체), `maskedkd/metrics.py`(엔트로피 맞춤 temperature, shape 지표), `maskedkd/vit.py`(attention 추출, 토큰 제거 forward), `maskedkd/data.py`, `configs/exp0.json`, `run.sh`(고정 실행 명령, 실험마다 `configs/run.json`만 바꿈), `tests/test_exp0.py`.
- 토큰 제거 forward: MaskedKD와 같게 위치 임베딩을 더한 뒤 남길 패치 토큰만 teacher에 넣음.
- 마스크 기준: student 역할 DeiT-Ti 마지막 층 [CLS]→196 패치 attention 상위/하위 k. "학습된 student" = 공개 사전학습 DeiT-Ti(`stu_pre`), "학습 초기 student" = 무작위 초기화 DeiT-Ti seed 0(`stu_init`). 추가로 teacher 자기 attention 상위 k, random, 좌우 반전(마스킹 없음, 기준 변화량).
- 핵심 지표 shape KL = KL(p_mask ‖ softmax(z_full / T*)), T*는 샘플마다 이분 탐색으로 H(p_full^T*) = H(p_mask). 함께: 정답 아닌 클래스 Spearman, top-5 겹침, 마스킹 teacher 정확도, 같은 비율 random과의 샘플별 짝지은 차이.
- 테스트 4개(이후 5개): 마스킹 안 한 forward = timm 원래 출력, 직접 계산한 attention = timm 내부 attention, temperature만 바꾼 출력 넣으면 T 복원·shape KL 0, (OOM 뒤 추가) 비교 함수 입력에 grad 없음.
- 클래스 매핑: IN-100 100개 클래스를 IN-1k 인덱스로. 이름이 안 맞는 2개 수동 고정("rooster"→7 cock, "crane"→134 새). 모두 동물 클래스, 최대 인덱스 150.
- fp32, TF32 끔. IN-100 test 5,000장 × teacher 2(DeiT-S, DeiT-B) × (마스크 6종 × 비율 3 + 전체 + hflip) = 이미지당 teacher forward 40회.

### 2.2 학습 하네스 `maskedkd/train_kd.py` (커밋 `dde8c58` 01:48, 이후 거의 모든 실험이 이 파일을 확장)
- 커밋 메시지(원문): "uint8 image cache decoded once, GPU RandomResizedCrop+flip, AdamW cosine, bf16, kd_mode in {none, full, maskedkd, random, fixed}, per-epoch val acc and the student-guided mask's shape-KL probe (Exp0 metrics on 1024 test images)".
- `maskedkd/cache.py`: train 이미지를 한 번 디코딩해 uint8로 메모리·디스크에 둠(IN-100 약 19GB). CPU 병목 제거용. 3개 실행이 동시에 같은 캐시를 만들면 충돌 → 파일 락(`4d15776`, 02:10, 동시 빌드 3개 테스트 추가, 테스트 10개 통과).
- 증강: GPU에서 RandomResizedCrop + 좌우 반전만(약한 증강). mixup/cutmix/RandAug 없음. 이후 "weak recipe"라 부름.
- 기본 설정 (`configs/exp1.json`, Exp1-C1 브랜치): student `deit_tiny_patch16_224` scratch, teacher `deit_small_patch16_224.fb_in1k`(IN-1k 사전학습, logit 100개만 잘라 씀), epochs 30, warmup 3, bs 256, lr 5e-4, min_lr 1e-5, wd 0.05, drop_path 0.1, label_smoothing 0.1(CE에만), alpha 0.5, T 1, mask_ratio 0.5, probe_n 1024, seed 0.
- 손실: CE(label smoothing 0.1)와 KL을 alpha 0.5로 섞음.
- 기록: epoch마다 val_acc(test 5k), 학생 마스크 shape KL(`kl_shape_stu`), random 마스크 shape KL(`kl_shape_rand`), 마스킹 teacher 정확도(`acc_tmask_stu`, `acc_tmask_rand`), `t_star_stu`. 손실 NaN이면 자동 정지. 실험 카드에 부모 노드와 겹쳐 그리기.
- 테스트(`tests/test_train_kd.py`): GPU 증강 크기·범위, 두 출력 같으면 KD 손실 0, 학습 중 attention = 평가 때 attention이고 student grad 흐름을 끊지 않음, lr 스케줄. CPU에서 다섯 모드 끝까지 실행.
- 이후 확장(커밋 순):
  - `34ab875` 등(11-24 15:47): epoch마다 체크포인트(가중치, optimizer, 난수, 지표 기록) + 이어 돌리기. 저장 `~/upgrade-maskedkd-results/ckpt/<실험ID>/`. 한계: 이어 돌리면 데이터 순서를 새 seed로 섞어 소수점까지 같지는 않음. 사용자가 "어차피 오늘 저녁에 서버 멈추는디"라고 해서 추가.
  - `15beecf`(22:01): `kd_mode=shuffled`(배치 안에서 teacher logit 순열).
  - `edbc454`(11-25 00:39): `train_fraction`, `subset_seed`(클래스별 층화 추출), `eval_every`, 이미지별 최종 예측 저장(`test_preds.npy`) → paired bootstrap + McNemar. `classmean` 모드(`a7e3577`).
  - `87cd280`(11-25 01:16): `teacher_views`(K개 희소 view 확률 평균), `kd_mode=lowres`(teacher 저해상도 입력), teacher GFLOPs/img 해석적 계산 기록.
  - `07838a7`(11-25 02:09): 데이터 로딩 일반화(parquet subdir·열 이름, identity class map, test resize), `student_pretrained`, `teacher_ckpt`. teacher fine-tune도 같은 스크립트(`kd_mode=none`, student 자리에 DeiT-S)로.
  - `0c6e726`(11-25 10:59): `kd_mode=noise/blur`, 오프라인 teacher-view probe.
  - `4dfac3b`(11-25 21:10): `teacher_temp=match_noise`(전역 T를 시작 시 보정), 노이즈 다중 draw. `f2f5b26`: 노이즈를 GPU에서 뽑기(`noise_gpu_rng`).
  - `70fb695`/`ae36b93`(11-25 21:11): `run.sh`가 install/load 단계 총량 보고(OpenResearch 계측 경고 대응).
  - `4809638`(11-26 12:20): `num_classes`, `test_split`(Tiny-ImageNet 대비).
  - `4859c60`(11-26 14:06): `teacher_noise_extra`(lowres/random/maskedkd 위에 노이즈 추가).
  - `b30429f`(11-26 18:15): `student_noise`, `noise_symmetric`.
  - `e79ae9c`(11-26 21:10): IN-100을 loop 공유 parquet과 기존 캐시로(Colab GPU 불가).
- 계측: OpenResearch 실행 카드 stage(install/load/cache/train). 워처(Claude Haiku)가 로그 요약 문장을 달고, 이상하면 flag. 이 구간 flag 다수는 오탐(노드 brief를 부모에서 물려받아 "브리프는 ImageNet-100인데 실행은 CIFAR-100" 같은 경고. 11-25 14:40 메모리: Exp8C 노드가 Exp8A probe brief를 물려받아 학습 brief로 교체).

---

## 3. Exp0: 마스킹된 teacher vs 엔트로피를 맞춘 teacher (11-24 01:20 ~ 01:35)

### 3.1 실행 경위
- 사용자(01:20) "그럼 그냥 코랩으로 빠르게 돌리자" → Colab L4 세션(`maskedkd-exp0`). Colab에는 데이터가 없어 HF 허브의 공개 ImageNet-100 parquet test split(약 0.7GB)을 자동으로 받게 수정, uv 자동 설치(`9e50162`). ssh 설정에 이 세션용 호스트 추가(기존 다른 프로젝트 호스트는 건드리지 않고 원본 백업).
- 1차 run `dcbcb8c0`(01:25): 67초 만에 **CUDA OOM**(22GB 다 참). 원인: 좌우 반전 teacher forward `tm(torch.flip(...))`만 `no_grad` 밖 → DeiT-B activation이 그래프에 쌓임. 수정 `d102594`: 추론 루프 전체 `inference_mode`, 회귀 테스트 추가.
- 2차 run `72514ab4`(01:26 ~ 01:33, 6분 31초, 추론 372초). 결과 받은 뒤 Colab 세션 정지. Colab에서 별도 ssh 확인은 HTTP 429(런타임당 ssh 1개).
- 노드 `3adc0d08`(root). 결과 `artifacts/exp0/72514ab4/summary.csv`, `paired_vs_random.csv`, `per_sample.parquet`.

### 3.2 결과 (IN-100 test 5,000장, `summary.csv`)
- 마스킹 안 한 teacher: DeiT-S 88.54%, DeiT-B 89.76% (매핑 확인용, 기대 약 80% 이상 → 통과). 엔트로피 DeiT-S 0.481 nats, DeiT-B 0.397.

| teacher | 마스크 (50%) | 마스킹 teacher 정확도 | 엔트로피 | T* | KL(view‖full) | shape KL | 비표적 Spearman |
|---|---|---|---|---|---|---|---|
| DeiT-S | hflip(기준) | 89.10 | 0.479 | 0.997 | 0.017 | **0.0136** | 0.971 |
| DeiT-S | stu_pre_top (MaskedKD) | 86.86 | 0.604 | **1.055** | 0.127 | **0.0984** | 0.875 |
| DeiT-S | teacher_top | 86.32 | 0.633 | 1.067 | 0.151 | 0.108 | 0.864 |
| DeiT-S | random | 84.40 | 0.707 | 1.094 | 0.262 | 0.165 | 0.835 |
| DeiT-S | stu_init_top (초기 student) | 82.62 | 0.769 | 1.116 | 0.374 | 0.233 | 0.806 |
| DeiT-S | stu_init_bottom | 77.94 | 0.917 | 1.177 | 0.645 | 0.380 | 0.739 |
| DeiT-S | stu_pre_bottom | 53.74 | 1.755 | 1.482 | 2.172 | 1.038 | 0.473 |
| DeiT-B | stu_pre_top | 88.46 | 0.473 | 1.036 | 0.088 | 0.0619 | 0.869 |
| DeiT-B | random | 86.86 | 0.532 | 1.057 | 0.197 | 0.135 | 0.839 |

- 75%: DeiT-S stu_pre_top 72.92% / random 59.16% / teacher_top 69.72%, shape KL 0.483 / 0.771 / 0.533. 25%: stu_pre_top 88.70% / random 87.62%.
- 대화에서 정리한 해석(01:35):
  1. 마스킹은 거의 부드럽게 만들지 않음. T* 1.05, KL 0.127 중 77%(0.098)가 엔트로피 맞춘 뒤에도 남음 = hflip 기준(0.014)의 약 7배. 예측 1위가 안 바뀐 샘플만 봐도 shape KL 0.039(기준 약 3배). → 원인 (a) "softening"은 신호 단계에서 거의 배제. 이후 이 결론은 이 구간 내내 "튼튼한 출발점"으로 유지됨.
  2. 예상 밖: MaskedKD 마스크는 teacher를 **가장 덜 바꿈**. random 대비 shape KL −0.067 ± 0.017, 정확도 +2.5pp. teacher 자기 attention과 거의 같음 → "새 정보를 주는" 마스크가 아니라 "teacher 출력을 보존하는" 마스크.
  3. 원 논문 커리큘럼 설명과 같은 방향: 초기 student 마스크는 random보다 teacher를 더 바꿈(shape KL +0.069 ± 0.026, 정확도 −1.8pp).
- 이때 세운 가설(추정으로 명시): student 마스크의 모양 변화량이 학습 초기엔 크고 후기엔 작아지는 것이 이득의 원인 → "shape KL을 목표값으로 제어하는 마스크 스케줄"이 방법 후보.
- 한계(당시 명시): 두 시점(사전학습/무작위 초기화)만, test split 하나, 비표적 Spearman에 극소 확률 클래스 섞임.

### 3.3 Exp1 설계 수정
- (a)가 배제되어 C3, C5 제거. C6 "고정 마스크" 추가 → 리뷰 시뮬 2차(01:37)에서 R2가 "C6를 IN-1k 사전학습 DeiT-Ti로 만들면 외부 지식 누출"이라 지적 → **C6'**: 이 프로젝트의 C1로 학습한 student 체크포인트로 고정 마스크. C7(random 마스크에 비율 스케줄로 C2의 shape KL 곡선만 따라가기) 제안 → 구현·실행 기록 없음. epoch마다 shape KL 기록은 반영.
- 리뷰 시뮬 2차 방향 점수: D1 모양 변화 커리큘럼(노벨티 3–3.5, 타당성 2 → Exp1 성공 시 3.5) 주 방향, D2 분석은 그 근거 절, D3 효율(샘플별 비율)은 대안. 선행: Dynamic Temperature Scheduler 2511.13767, Progressive distillation implicit curriculum 2410.05464와 비교 필요.
- 사용자(01:36) "커리큘럼 만들기로써의 논문 방향은 별로임?" → Claude "약한 버전(커리큘럼이라 된다)은 원 논문이 이미 말함. 강한 버전(커리큘럼의 실체는 분포 모양 변화량, 그걸 직접 제어)은 중상".

---

## 4. Exp1: IN-100, 30 epoch (11-24 01:39 ~ 16:00)

### 4.1 Colab 시도 실패와 loop 예약
- 사용자(01:39~01:44) "실험 얼마나 걸림? 짧으면 바로" / "L4 말고 다른거 잡아서 30분 안에" → Claude: 100 → 30 epoch(커리큘럼 가설은 초반에 관한 주장이라), 3조건 동시, H100이면 약 25~30분(추정). 사용자 "그냥 무리 말고 코드 부터".
- 01:50 사용자 "코랩에서 돌리자 3개 ㄱㄱ" → H100 "Service Unavailable", A100은 3개 중 1개(`maskedkd-c1`)만 생성, 나머지 생성 도중 끊김. A100 시간당 6.73 unit. 세션 정지, 잔액 300.93 unit. `colab stop --all`은 다른 프로젝트 세션까지 멈출 수 있어 거절됨 → 이름으로 개별 정지.
- 02:08 사용자 "안되면 지금 loop 에서 도는거 3시쯤이면 완전히 끝날테니까 그때 돌리도록 예약해" → 03:05 KST에 C1/C2/C4 동시 실행 예약(`celeba_scale`이 돌면 2분마다 확인, 03:40엔 무조건 실행. GPU 메모리 실행당 약 5GB 추정).
- 02:12 사용자: "오픈리서치 켜고 잘테니까 돌리고 결과 이상하면 가설 새로 세우고 돌려줘. 내일 한 7시 좀 넘어서 확인". Claude: OpenResearch 끄면 예약 안 됨, 유료 자원 안 씀, 결과 나온 실험 코드는 건드리지 않고 새 시도는 새 노드로.

### 4.2 실행 중 인프라 문제
- 03:47 KST 무렵: C2 첫 시도 `e4744472`, C4 첫 시도 `d4798b30` 실패(exit 2, 300초). 원인 "Failed to download `torch==2.15.0` / Failed to acquire lock on the distribution cache" = 세 실행이 동시에 uv 설치를 하며 캐시 락 경합. 다시 실행(C2 `f56f3c2b`, C4 `140ccae2`). C1 `b6097ddc`는 설치 5분, 로드 4분, 캐시 생성 35분, 학습 2시간.
- 07:01 ~ 08:20 KST: seed 1 배치 세 실행(`520c1146`, `a7bee72c`, `b34ece01`) "unreachable (Connection timed out)" 후 복구. 학습은 계속됨.
- 09:47 KST: C0 첫 시도 `a04762c3` OOM(29초). GPU에 4개 프로세스(6.15/6.08/6.43/4.66GB). 이후 "loop는 동시 3개까지, 4번째는 OOM"이 규칙이 됨(메모리 첫 줄).

### 4.3 결과
설정 공통: IN-100 train 약 12.7만 장, test 5,000장, DeiT-S(IN-1k) → DeiT-Ti scratch, 30 epoch(13,710 step), T=1(T4 제외), alpha 0.5, 50% 마스킹. 출처: 노드 신호(최종), `artifacts/exp1/val_acc_by_epoch_all.csv`(마지막 5 epoch 평균은 이 CSV로 재계산해 대화 숫자와 일치 확인).

| 조건 | seed | 노드 / run | 최종 | 마지막 5 epoch 평균 |
|---|---|---|---|---|
| C0 CE만 | 0 | 71cb9355 / d4261b03 | 56.12 | 55.63 |
| C0 CE만 | 1 | 5355f544 / fb960923 | 55.5 (신호) | 기록상 2 seed 평균 55.50 → seed 1 약 55.37 (추정) |
| C1 KD | 0 | 29a74212 / b6097ddc | 56.88 | 56.76 |
| C1 KD | 1 | 349f5af8 / 520c1146 | 57.24 | 56.86 |
| C1 KD | 2 | c6d3e48c / 6402a7d0 | 56.42 | 56.30 |
| C2 MaskedKD 50% | 0 | b0c40cc0 / f56f3c2b | 58.30 | 57.92 |
| C2 MaskedKD 50% | 1 | b533d4cc / a7bee72c | 57.36 | 57.30 |
| C2 MaskedKD 50% | 2 | 6000b329 / bb6bfbb9 | 56.80 | 56.59 |
| C4 random 50% | 0 | 066ce4c9 / 140ccae2 | 57.04 | 56.97 |
| C6' 고정 마스크(C1 seed0 student) | 0 | 4e9d9ffe / b34ece01 | 57.22 | 56.88 |
| C6' 고정 마스크 | 1 | 34be6701 / 718244ba | 57.68 | 57.54 |
| C1-T4 KD T=4 | 0 | de9efb7e / 71e99cce | 57.6 (신호) | 57.35 |
| C2-T4 MaskedKD T=4 | 0 | bbc5e3e5 / 011ad549 | 58.1 (신호) | 57.70 |

- seed 0 첫 보고(06:30 KST, 영어로 답함): C2가 epoch 6~30 매 epoch C1보다 앞섬(최소 +0.52). 차이 epoch 1–5 +0.35, 6–15 +1.21, 16–30 +1.41. C4는 C1과 거의 같음(최종 +0.16) → "이득은 student attention 선택에서". 학생 마스크 shape KL이 학습 중 약 0.25 → 0.10으로 줄지만 C1·C4에서도 똑같이 줄어 "MaskedKD가 만드는 커리큘럼"이 아니라 student attention 성숙일 뿐 → 커리큘럼 가설 약함. 이때 "공동 적응(co-adaptation) 가설 H"를 세우고 seed 1 + C6' 실행.
- seed 1 보고(09:44): C2 − C1(epoch 16–30 평균 차) seed 0 +1.41, seed 1 +0.28. seed만 바꿔도 C2가 −0.82 움직임. test 5,000장이라 평가 1회 오차 약 ±0.7pp. "seed 0의 +1.4는 일부 운"으로 정정. "MaskedKD로 학습한 student 마스크가 후반에 teacher를 더 바꾼다"는 해석은 seed 1에서 반대 + seed마다 probe 이미지 집합이 달라 비교 불가 → **철회**.
- 3 seed 보고(13:24): MaskedKD − KD(마지막 5 epoch) +1.16 / +0.45 / +0.30 = **+0.63 ± 0.46pp**. KD − CE(seed 0) **+1.14pp**(teacher 88.5%, student 56%인데). C6' − C2: −1.04(s0), +0.24(s1) → 방향 반대 → **공동 적응 가설 기각**.
- 사용자 지적(09:46, 원문): "다른 데이터셋 써야하는거 아님? 작은 데이터셋은 KD가 안좋던데 작은 셋중에서 KD>CE인거 써야하는거 아닌가" → 이 때 C0(CE)를 처음 추가. 리뷰 시뮬 3차에서 Claude 스스로 "CE 기준선이 사용자가 지적하기 전까지 없었다"고 기록.
- T=4(15:30 보고): KD − CE T1 +1.26 → T4 +1.85(C0 2 seed 평균 55.50 기준). MaskedKD − KD T1 +1.16 → T4 +0.35. 판정: temperature는 주원인 아님, KD 약한 원인은 student 쪽(30 epoch 끝까지 epoch당 약 0.3pp 상승 중, 미수렴; CE만 seed에 따라 중반 최대 1.6pp 흔들림) (추정).
- 사용자 질문(13:26~13:27): "그게 논문에서 나온거고 그게 틀려서 실제 방향을 찾는중임?", "논문에서 부드럽게 만든다는게 틀린다는거임?" → Claude: 원 논문은 "masking makes the teachers less accurate, making it easier for the students to mimic"(p.11)라고만 했고 "부드럽게"라고 직접 주장한 적 없음. softening은 우리 후보 가설 (a)였고 Exp0로 기각. 원 논문의 결과(효율, 손실 없음)는 재현, 설명(커리큘럼)은 우리 설정에서 지지 안 됨.
- 사용자 피드백: "한국어로"(09:45, 13:25 등 여러 번). 13:25 이후 모든 답 한국어로 하기로 함(메모리 `reply-in-korean`).

### 4.4 Exp2(100 epoch)를 만들고 안 돌린 이유
- 15:30 Claude가 100 epoch(C0, C1-T4, C2-T4, 7~9시간 추정) 제안하고 확인 요청. 사용자(15:45) "어차피 오늘 저녁에 서버 멈추는디" → 체크포인트·이어 돌리기 추가, Exp2-C0/C1/C2 노드 커밋(15:47). **실행 안 됨.**
- 16:01 리뷰 시뮬 3차 "실험이 계속 '실패'하는 이유": 원 논문 표 재확인 → DeiT-S→Ti IN-1k 300 epoch에서 KD − CE +3.0(72.0 → 75.0), MaskedKD − KD **+0.2**(75.0 → 75.2). 저자 문장 "although with a very small boost"(p.9). seed 표준편차 0.46으로 0.2pp를 가리려면 seed 약 40개(근사, 조건당 GPU 60시간 이상). Claude 자기 정정: "원 논문의 이득이 작으니 확인이 필요하다고 적어 놓고도 표의 숫자를 확인하지 않고 설계했다", "효과 크기를 미리 계산하지 않고 15회(약 30 GPU시간)", "T=4는 원 논문이 τ {1,2,3,4}로 이미 탐색"(p.18).
- 이에 따라 "차이가 큰 영역(높은 마스킹)"으로 이동 → Exp3. Exp2는 이후 다시 거론되지 않음(추정: 방향 전환으로 폐기).

---

## 5. Exp3·Exp4: 75/90% 마스킹과 shuffled teacher (11-24 19:58 ~ 11-25 00:30)

### 5.1 동기와 사전 판정 기준
- 사용자(19:58) "그거 돌리면 방향성 잡히는거 맞음? 지금 노벨티 엄청 가지고 엄청 없거나 인데 잘 해봐".
- Claude(20:00) 근거: seed 노이즈 0.46 → 1.5pp 이상이면 seed 1개로 판정. Exp0 75%에서 student 마스크 72.9% vs random 59.2%(14pp 차). 원 논문은 DeiT-S→Ti 60~75%까지만(60%에서 약 −0.3pp).
- 미리 정한 판정: A. MaskedKD 90% ≈ KD(1pp 이내) → "teacher 지도는 매우 중복적", 노벨티 높음 / B. 75%에서 MaskedKD − random ≥ 1.5 그리고 90% 붕괴 → 선택 방법 개선(중상) / C. 75%에서 MaskedKD ≈ random → 낮음.
- 사전 등록 문구(Exp3 노드 설명): ">=1.5pp = decisive (seed sd of gaps 0.46pp)".

### 5.2 인프라: OpenResearch 연결 끊김
- 17:02 KST loop 워크스페이스 에이전트 연결 끊김 → OpenResearch 연결 "needs authentication". 16:00에 올린 3개가 시작 못 함. 서버 자체는 정상(Claude의 직접 ssh는 됨, GPU idle). Claude가 submit 대기 중이던 이전 시도 3개 취소(서버에 프로세스 없음 확인), 새로 큐잉. 사용자에게 Connect 요청 → 사용자 20:18 "지금도 안됨?" 후 연결(정확한 Connect 시각 기록 없음).
- 23:32 KST 다시 끊김. Exp4 세 실행은 서버에서 끝났고 Claude가 결과 파일을 ssh로 직접 받아 보고(카드는 "실행 중"으로 남음).

### 5.3 결과 (IN-100, 30 epoch, T=1, seed 0 기본. 마지막 5 epoch 평균, 괄호는 최종)

| 마스킹 | 노드 / run | student | 마스킹 teacher 정확도(학생/무작위 마스크) |
|---|---|---|---|
| 0% KD | 29a74212 / b6097ddc | 56.76 (56.88) | 88.5 |
| MaskedKD 50% | b0c40cc0 / f56f3c2b | 57.92 (58.30) | 86.2 / 85.1 |
| random 50% | 066ce4c9 / 140ccae2 | 56.97 (57.04) | |
| MaskedKD 75% | 5026d16a / 8bccb1f3 | **57.87** (58.2 신호) | 72.6 / 58.8 |
| random 75% | 536e476e / 2cab4e27 | 56.94 (57.6 신호) | |
| MaskedKD 90% s0 | 3ead90c0 / 96c2d931 | **56.76** (57.1 신호) | 30.7 (T* 2.47) |
| MaskedKD 90% s1 | c5f41c39 / 64a12dcd | 56.15 (56.32) | 25.8 |
| random 90% s0 | 0ec2bf93 / e09d15bd | 56.86 (57.18) | 19.6 |
| shuffled teacher | 92433dd6 / e7bfa72c | **51.30** (51.36) | 전체 입력, 다른 이미지 logit |
| CE | 71cb9355 | 55.63 | |

- 22:00 판정 **A**: MaskedKD 90%가 KD와 같음(−0.00). "student는 teacher가 얼마나 좋은지 거의 모름: 마스킹 teacher 30~88%인데 student는 56.8~57.9". 선택 효과 50% +0.96, 75% +0.93(사전 기준 1.5 미달이라 미확정, 그러나 seed 노이즈의 2배, 비율 간 같은 방향). 75% MaskedKD = 50%(57.87 vs 57.92).
- 00:27 Exp4: shuffled −5.5 vs KD, **CE보다 −4.2** → "KD는 단순 정규화가 아니다, 이미지별 정보를 배운다"(C2). random 90%(56.86) ≈ MaskedKD 90%(56.76) → 90%에선 선택 무관. 2 seed 평균 MaskedKD 90% − KD −0.35.
- 이때 세운 새 주장(00:27): "student가 배우는 건 정답이 아니라 이미지마다 다른 오답 클래스 관계". 가제(리뷰 시뮬 4차) "teacher는 10%만 보면 된다".
- 노드 구조 메모: Exp4 shuffled 노드는 Exp3 MaskedKD 75% 노드의 자식으로 만들어졌지만 kd_mode=shuffled(전체 teacher). 워처 flag "Train loss 4.087, 1.491 worse than the parent"는 설계상 예상(KD 항이 다른 이미지 목표).

### 5.4 같은 시기의 리뷰 시뮬(4~6차, 00:30 ~ 01:10)
- 사용자(00:30) "KD>CE인 연구들 기반으로 더 검증해봐야 하나 ... 학회에 제출할만한 발견과 방식을 만들어보자" → 4차: "네, KD > CE가 확실한 설정에서 검증해야". 후보: IN-100 일부 데이터(Dataset Size 연구 2510.15516: 데이터 5~30%에서 KD 효과 최대, "preserved but amplified"), IN-1k(원 논문 +3.0), DeiT-B teacher.
- 사용자(00:36) "실험 ㄱㄱ해 그러면 가장타당하게 해서" → 5차: Exp5 설계(25% 층화, 같은 step 수 13.6k, class-mean 대조군 CM 추가, 이미지별 예측 저장, 사전등록 `artifacts/exp5/preregistration.md`).
- 사용자(01:01) "지금 실험 방향성고 앞으로의 방향성 그리고 노벨티" → 6차: C1(90%에서 이득 유지) 중간, C2(이미지별) 중간(CM 없음), C3(선택 무관) 약함, C4(같은 연산에서 이김) **없음**. Exp5 20 epoch 중간값 KD 31.2 / CE 30.8 / R90 31.0.
- 사용자(01:12) "할꺼해" → P2 코드(다중 view, 저해상도, GFLOPs 기록, 테스트 17개)와 Exp6 노드 5개(01:16).

---

## 6. Exp5: IN-100 25% 데이터 게이트 (11-25 00:39 ~ 02:23)

### 6.1 사전등록 (`artifacts/exp5/preregistration.md`, "written before any Exp5 result")
- IN-100 train 층화 25%(subset_seed 0, 클래스당 약 317장), test 5,000장. DeiT-S(IN-1k, 고정, logit 100개) → DeiT-Ti scratch, T=1, alpha 0.5, 111 epoch(약 13.6k step = 전체 데이터 30 epoch와 같은 step), bs 256, AdamW cosine, warmup 11, 4 epoch마다 평가.
- 주 지표: 마지막 3회 평가 평균. paired bootstrap 10k + McNemar.
- 게이트: KD − CE ≥ 3.0pp. 미달이면 C1~C3 검증 안 함.
- C1 유지율 R = (R90 − CE)/(KD − CE), R ≥ 0.8 지지, R < 0.5 기각. C2: SHUF < CE이면 label smoothing 아님, R90 − CM ≥ 1.0(CI가 0 제외)이면 클래스 수준 아님. C3: |M90 − R90| < 1.0.
- 배치 1 = KD, CE, R90. 배치 2(게이트 통과 시) = SHUF, CM, M90. 이후 seed 1.

### 6.2 결과 (`artifacts/exp5/*_metrics.jsonl`, `*_final.json`)

| run | 노드 / run | last-3 | 최종 | 학습 시간 |
|---|---|---|---|---|
| CE | 2d7d43cc / f411d64f | 40.53 | 40.48 | 4,742 s |
| KD | 7628b934 / 0fe4b3fd | 42.82 | 42.84 | 6,041 s |
| random 90% | 616eff2b / be50bddd | 41.04 | 41.06 | 5,103 s |

- 짝지은 비교(최종 예측): KD − CE **+2.36 [+1.40, +3.32]** (McNemar χ² 22.3), R90 − CE +0.58 [−0.54, +1.68] n.s., KD − R90 **+1.78 [+0.70, +2.86]** (χ² 10.0).
- 게이트: last-3 기준 KD − CE = 2.29 < 3 → **실패**. (메모리의 "+2.36"은 최종 예측 paired 값, 2.29는 last-3 값. 지표 차이이며 둘 다 기록.)
- R = 0.22 → 사전 기준이면 C1 기각 쪽. 게이트 실패라 공식적으로는 "검증 안 함"이지만 숨기지 않고 보고(02:23).
- 해석: 전체 데이터(KD 이득 +1.3)에서는 random 90%가 거의 다 유지했지만, 이득이 +2.3으로 커지자 대부분 잃음 → "90%도 공짜"는 **KD 효과가 약한 테스트베드의 착시**였을 가능성. shuffled −5.5는 약한 설정에서도 컸으므로 C2 쪽은 살아 있음.
- 중간 관찰(02:02): 세 실험 모두 약 50 epoch부터 정체. 데이터가 적어 CE가 과적합되는 건 예상했는데 KD도 같이 멈춤.
- 배치 2(SHUF `dda3bb98`, CM `0a967e55`, M90 `1c233dab`)와 Exp6 노드 5개는 규칙대로 **실행 안 함**.
- 질문 재정의(02:23): "teacher 연산을 줄였을 때 KD 이득을 얼마나 지킬 수 있나? 같은 연산에서 가장 잘 지키는 방법은?" → 프런티어 축.
- 사용자(02:28, 원문): "내일 한 7시쯤 일어나는데 그때까지 계속 실험돌려줘 결과나오는게 완전 우리 논문 축이될때까지".

---

## 7. Exp7: CIFAR-100으로 전환, 게이트, teacher FLOPs 프런티어 (11-25 02:09 ~ 11:45)

### 7.1 왜 CIFAR-100인가
- Exp5 중간(02:02)에 실패를 예상하고 후보 제시: CIFAR-100(224px 업샘플, teacher를 먼저 fine-tune) / IN-1k / 세밀 분류. 근거(추정으로 명시): 작은 데이터로 scratch ViT는 약하므로 IN-1k 사전학습 teacher의 지식이 크게 도움.
- 당시 Claude가 이미 단 단서: "32px 이미지를 224로 키우면 '어떤 패치를 가리느냐'가 다른 의미"(11-24 09:47). 이 우려는 11-26에 다시 제기됨(9절).

### 7.2 teacher fine-tune
- Exp7-T `8bffa1d8` / run `26e23a86`: IN-1k DeiT-S를 CIFAR-100 224px로 10 epoch, lr 1e-4, min_lr 1e-6, warmup 1, bs 256, 헤드 100클래스로 초기화. 14분 40초. test **86.94%**. 체크포인트 `~/upgrade-maskedkd-results/exp1/26e23a86-.../student.pt`. (CE에 label smoothing 0.1 적용됐을 것 (추정, config 기본값).)
- Exp7-TB `4b454c67` / run `70c80ee1`: DeiT-B fine-tune. 처음 bs 128은 다른 두 실행 옆에서 **OOM** → bs 64(`5d68d86`, 04:29). 1시간 16분, test **89.27%**(신호 89.3%).
- 데이터: HF `uoft-cs/cifar100`, `fine_label`, identity class map, test resize 224. student DeiT-Ti scratch, 100 epoch(19.5k step), warmup 5, 4 epoch마다 평가, T=1, alpha 0.5, 약한 증강. 게이트·R 규칙은 Exp5와 같음.

### 7.3 게이트 (05:20 ~ 05:34 KST, `artifacts/exp7/gate_results.md`)

| run | 노드 / run | last-3 | 최종 | CE 대비 (최종 예측 paired) |
|---|---|---|---|---|
| CE | 44eefe0e / 57255d14 | 55.75 | 55.83 | — |
| KD (DeiT-S 전체) | 1843c44b / 16a14b15 | 59.99 | 60.06 | **+4.23 [+3.49, +4.97]** |
| random 90% | 836b66d8 / 3561e957 | 56.96 | 56.95 | +1.12 [+0.31, +1.93] |

- 게이트 KD − CE 4.24 ≥ 3 → **통과**.
- R = 0.29(최종 예측 bootstrap 0.26, CI [0.08, 0.43]) < 0.5 → **C1 "90% 마스킹은 공짜" 기각**(사전 규칙). KD − R90 +3.11 [+2.30, +3.92]. IN-100 25%(R 0.22)와 같은 결론.
- 사용자에게 보고(05:34) "이번에는 논문의 축을 결정할 만한 결과". 축 = teacher 연산 대비 KD 이득 유지율 프런티어.

### 7.4 프런티어 (seed 0, last-3, CI는 최종 예측 paired)

| run | 노드 / run | teacher GFLOPs/img | 연산 비율 | last-3 | 최종 | R | KD 대비 |
|---|---|---|---|---|---|---|---|
| CE | 44eefe0e / 57255d14 | 0 | 0% | 55.75 | 55.83 | 0.00 | −4.23 |
| random 90% (DeiT-S) | 836b66d8 / 3561e957 | 0.91 | 10% | 56.96 | 56.95 | 0.29 | −3.11 [−3.92, −2.30] |
| low-res 80px (DeiT-S, 25 패치) | 52c13a66 / 6c3d3c7a | 1.13 | 12% | 56.77 | 56.88 | 0.24 | −3.18 [−3.98, −2.36] |
| DeiT-B random 90% (teacher 89.3%) | c28c7db0 / 8fd2417f | 3.61 | 39% | **54.47** | 54.34 | **−0.30** | −5.72 [−6.53, −4.88] |
| 4 × random 10% view 평균 (DeiT-S) | 784d4b5e / da0588d7 | 3.65 | 40% | 57.24 | 57.34 | 0.35 | −2.72 [−3.53, −1.92] |
| random 75% | 79a7ec70 / f56984d3 | 2.20 | 24% | 60.36 | 60.38 | | +0.32 [−0.45, +1.07] |
| MaskedKD 75% | a39ec1b5 / 5d60f6ba | 2.20 | 24% | 61.24 | 61.32 | | +1.26 [+0.46, +2.06] |
| random 50% | 5c5d488e / f89540e0 | 4.44 | 48% | 60.96 | 60.99 | | +0.93 [+0.28, +1.57] |
| **MaskedKD 50%** | 1401aff8 / c91fc423 | 4.44 | 48% | **61.28** | 61.11 | **1.30** | **+1.05 [+0.31, +1.78]** (McNemar χ² 7.5) |
| KD 전체 | 1843c44b / 16a14b15 | 9.20 | 100% | 59.99 | 60.06 | 1.00 | — |

- MaskedKD 50% − KD 차이의 epoch별: 24 +0.3, 36 +1.2, 60 +0.9, 84 +1.9, 100 +1.0 → **중반 이후 벌어짐, 초반 아님**(IN-100과 같은 모양).
- 50/75 분해(11:45): random 50% − KD +0.93 [+0.28, +1.57], MaskedKD 50% − random 50% **+0.12 [−0.56, +0.82] n.s.**, MaskedKD 75% − random 75% +0.94 [+0.20, +1.69], random 75% − KD +0.32 n.s. 당시 읽기(seed 0만): "부분 view 자체가 도움. 선택은 75%에서만 의미".
- 08:57 보고 해석: (1) 절반 연산으로 KD보다 좋음, (2) 40% 이하로 줄이면 어떤 방법도 무너짐. 10% view 4개를 모아도 50% view 하나에 못 미침 → **view 하나당 정보량이 중요, view 수로 보충 안 됨**, (3) 큰 teacher를 10%만 보이면 오히려 해로움(CE보다 −1.28 = 54.47 − 55.75).
- 메모리(09:00): "Sparse views can't be rescued by more views or bigger teacher; per-view information matters. Candidate method: per-sample adaptive mask budget keeping teacher fidelity (shape KL) above a threshold."
- 07:20 보고에서 2611.11598(LM 사전학습 KD에서 teacher 입력 perturbation이 도움)을 처음 인용함(관련 연구로만, 대조군 겹침은 11-26에 확인).
- 워처 flag: S90x4 "다른 실험(exp1) 로그 줄이 섞여 있어", M75/R75/R50 "No progress for 17m"(연결 문제로 추정), LR80/M75/R75/R50 "브리프는 ImageNet-100인데 이 런은 CIFAR-100" → 모두 "kept going by the agent".

### 7.5 사용자 제동: 방법보다 현상 먼저 (09:00)
- 사용자(원문): "'teacher에게 부분 입력을 주면 ... 이미지마다 그 경계를 지키는 방법을 제안한다.' 방법을 마구 생산하기 보다는 타당한 현상을 먼저 관측후에 해야하는거 아님?"
- Claude(09:01): "맞아요. 제가 앞서 나갔어요. 지금은 seed 1개, 데이터셋 1개 관찰." 현상 확정 순서: ① 재현(CE/KD/M50/R50 seed 1·2, 기준 "M50 − KD가 3 seed 모두 양수 + pooled CI 0 제외"), ② 곡선 모양(0/25/50/75/90%), ③ 대안 설명 배제.
- 사용자(09:14) "노벨티 마련해서 다음 실험 기획" → Exp8 사전등록.

---

## 8. Exp8: 비대칭 teacher view 사전등록, probe, 복제, held-out 예측 (11-25 09:20 ~ 11-26 11:00)

### 8.1 사전등록 (`artifacts/exp8/preregistration.md`, 09:20 KST, Exp8 데이터 전)
- 위치 설정: Wang et al. NeurIPS 2022(2012.02909)는 대칭 증강에서 teacher-only 통계 T.stddev(낮을수록 좋음)로 좋은 증강 예측. SAKD 2607.11557(teacher feature 공간 가상 view). 2611.11598(LM teacher 입력 perturbation). MaskedKD(효율). 빈 곳 = "student 전체, teacher만 정보를 줄인 **비대칭** view"를 여러 열화 계열에서 + 언제 도움 되는지 예측 지표.
- N1(현상): teacher 입력만 열화하면 student 정확도가 역U. 2개 이상 계열, seed 복제.
- N2(예측 지표): teacher-only 오프라인 통계가 학습 없이 KD 이득을 Spearman ρ ≥ 0.8로 예측하고, held-out 2개를 ±1.0pp 안으로. 후보 고정: (a) T.stddev (b) 열화 teacher 정확도 (c) KL(p_full‖p_deg) (d) top-1 일치 (e) 엔트로피 (f) gain ~ b1·다양성 − b2·불충실.
- N3(방법): N1, N2가 서야만.
- 판정: N1 = M50 − KD가 3 seed 모두 양수·pooled CI 0 제외 AND 두 번째 계열(noise/blur/low-res)이 KD + 0.5 이상(CI 0 제외). N2 = ρ 바 + held-out 바. 실패하면 분석 논문(N1만).

### 8.2 Exp8A 오프라인 probe (노드 `17b7e7db`, run `d44ce602`, 1시간 39분, 11-25 12:55 완료)
- 학습 없음. CIFAR train 이미지에 학습 증강을 적용한 view 96,000개(640 × 150 배치). 22개 view. 학생 마스크는 Exp7-M50 최종 student(c91fc423)를 고정 대리로.
- 결과(`artifacts/exp8/probe_seed0.json`, teacher 정확도 / KL(full‖deg)): full 83.7 / 0, random25 81.9 / 0.056, random50 76.6 / 0.227, random60 71.2 / 0.414, random75 52.4 / 1.144, random90 19.5 / 2.703, student50 74.7 / 0.303, student75 49.5 / 1.269, lowres160 80.9 / 0.114, lowres128 73.9 / 0.352, lowres112 65.3 / 0.677, lowres96 46.8 / 1.433, lowres80 23.5 / 2.58, noise0.25 74.2 / 0.342, noise0.5 62.1 / 0.794, noise1.0 32.8 / 2.031, blur1 83.6 / 0.002, blur2 83.2 / 0.013, blur4 80.7 / 0.085, random90x4 24.4 / 2.412, DeiT-B random90 17.8 / 2.875, DeiT-B full 85.4 / 0.
- Addendum A(12:50, 학습 전): 학습된 seed-0 view 9개(gain = acc − 55.75)와 Spearman: teacher_acc +0.73, KL −0.73, agree +0.73, T.stddev +0.58, entropy −0.58, 두 요인 모형 LOO +0.50 → **ρ ≥ 0.8 없음, N2 불충족**. **Wang의 방향이 뒤집힘**(T.stddev가 낮을수록 이득도 낮음, ρ +0.58). 비단조(전체 view KL 0 이득 4.24 < random50 KL 0.23 이득 5.21).
- 새 모형(탐색에서 나왔으니 표본 밖 검증 필요라고 명시): gain = 4.589 + 2.208·KL − 1.402·KL², 정점 KL 0.79, 잔차 sd 0.60. held-out 예측(`artifacts/exp8/quadKL_predictions.json`): noise0.5 61.21, lowres112 61.19, noise1.0 59.04, lowres96 60.62, blur4 60.52, random60 61.01. 통과 = 모든 held-out |관측 − 예측| ≤ 1.0 AND 순서 noise0.5 > KD 59.99 > noise1.0.

### 8.3 Exp8B 복제 (N1)

| run | 노드 / run | last-3 | 비고 |
|---|---|---|---|
| KD s1 | c8cf4a10 / 46d91100 | 60.04 | 워처 flag "kd_mode가 full로 기록, 노트의 maskedkd 기대와 다름"(오탐) |
| KD s2 | caa0b9c4 / 9af88d74 | 60.45 | |
| MaskedKD 50% s1 | a857faf6 / 4d79e744 | 61.33 | |
| MaskedKD 50% s2 | 698d2fe9 / 5acbaf87 | 61.10 | |
| CE s1 | 24c9a3fd / 3d4b2f60 | 55.28 | s0 대비 −0.47 [−1.30, +0.36]. 연결 문제로 Connect까지 "submitting" 대기 |
| CE s2 | 8e5fa7f5 | 실행 안 됨 | |
| MaskedKD 75% s1 | 5989bd9f / 3d256344 | **59.87** | s0 61.24. 11-26 14:40 |
| MaskedKD 75% s2 | 05ad1dfc | 실행 안 됨 | |

- 14:40(11-25) seed 1: M50 − KD +1.46 [+0.75, +2.17] → seed 0 재현.
- **N1 판정(11-26 10:55 보고, 11:00 메모리): 통과.** M50 − KD seed별 +1.05 / +1.46 / +0.96 [+0.23, +1.67], pooled **+1.16 [+0.74, +1.58]**. 두 번째 계열 lowres112 +0.90 [+0.14, +1.65], noise0.5도.
- M75 s1(11-26 14:40): vs KD s1 +0.12 [−0.67, +0.91] n.s., vs M50 s1 −1.34 [−2.12, −0.58]. pooled M75 − KD(2 seed) +0.69 [+0.10, +1.28]. "M75 ≈ M50을 절반 연산으로"는 **재현 안 됨**, 75%는 seed에 취약. seed 0의 75% 선택 효과(M75 − R75 +0.94)는 R75 seed 1 전에는 주장 불가(R75 seed 1은 이 구간에서 안 돌림).

### 8.4 Exp8C held-out (`artifacts/exp8/heldout_results.md`)

| config | 노드 / run | 연산 | 예측 | last-3 | 최종 | |관측−예측| | KD 대비 (paired) |
|---|---|---|---|---|---|---|---|
| lowres112 | 2e1ceaca / 866b2f91 | 2.20 GF (24%) | 61.19 | 60.84 | 60.96 | 0.35 PASS | +0.90 [+0.14, +1.65], McNemar p=0.023 |
| noise σ0.5 | 0182bafb / 67b499b9 | 100% | 61.21 | **62.22** | 62.48 | 1.01 FAIL(0.01 차이) | **+2.42 [+1.66, +3.18]**, p<1e-4 |
| noise σ1.0 | 5d6095a2 / c97ada10 | 100% | 59.04 | 60.83 | 61.11 | 1.79 FAIL | +1.05 [+0.25, +1.86], p=0.012 |
| lowres96 | d64f4004 | 18% | 60.62 | 실행 안 됨 | | | |
| blur4 | 415d6362 | 100% | 60.52 | 실행 안 됨 | | | |
| random60 | 35c7135b | 38% | 61.01 | 실행 안 됨 | | | |

- noise는 정규화된 입력 공간에서 x + σ·N(0,1), 매 step 새로 뽑음, teacher만.
- 16:25(11-25) lowres112 PASS → N1 두 번째 계열 바 충족(seed 0). 해상도도 역U(112px 49토큰 60.84 vs 80px 25토큰 56.77).
- **판정(11-25 19:40 KST 문서, 대화 보고는 21:11 KST — 불일치(문서 작성 vs 보고 시각))**: 순서 바 실패(noise1.0 60.83 > KD 59.99). KL 역U 모형이 noise를 1.0~1.8 과소예측 → **N2(KL 모형) 기각**.
- noise0.5가 지금까지 최고: vs MaskedKD50 +1.37 [+0.62, +2.13] (p=0.0005), vs lowres112 +1.52 [+0.75, +2.30], vs noise1.0 +1.37 [+0.63, +2.14].
- noise1.0 teacher는 train-aug view에서 32.8%만 맞는데 student는 KD보다 높음. random90(19.5%), lowres80(23.5%)은 약 57로 붕괴 → "view당 teacher 정확도(충실도)로는 noise 계열 설명 불가".
- 이후 초점(메모리 19:45): "why teacher-input Gaussian noise helps".

### 8.5 인프라 (11-25 오후 ~ 11-26 오전)
- 11-25 16:10 KST부터 OpenResearch SSH 연결 `needs_auth`. 로그 원문: "SSH connection closed: version mismatch: client v2.35.1+..., server v2.38.11+...; send disconnect: Broken pipe". 실행은 서버에서 계속 돌았고 Claude는 `ssh loop`로 metrics를 직접 읽음.
- 완료 알림이 안 와서 GPU가 놀았음: 11-25 18:30 ~ 19:25 KST, 11-26 약 02:00 ~ 11:00 KST(약 9시간). 메모리 교훈: "poll if notices are late".
- 사용자: 11-25 16:56 "결과 나옴/", 21:33 "잘돌고 있음?", 11-26 12:03 "잘 나옴?", 12:15 "결과 나옴? 다음 실험 ㄱㄱ". Connect는 사용자가 눌러야 했음(정확한 시각 기록 없음).

---

## 9. Exp9 ~ Exp12: 노이즈 teacher의 기제와 대조군 (11-25 21:05 ~ 11-26 23:35)

### 9.1 실험과 결과 (CIFAR-100, weak recipe, 100 epoch, last-3. 출처 `artifacts/exp8/heldout_results.md`, 메모리)

| 노드 / run | 무엇 | 왜 (그때의 가설) | last-3 | 핵심 비교 | 판정 |
|---|---|---|---|---|---|
| Exp9-N05s1 ab27e1f0 / c87f24fa | noise0.5 seed 1 | 복제 | **61.86** | vs KD s1 +1.99 [+1.23, +2.74] | 재현 |
| Exp10-N05s2 a87ab3be / 63de7934 | noise0.5 seed 2 (GPU에서 노이즈) | 3번째 seed | **62.34** | 3 seed pooled: noise − KD **+2.21 [+1.75, +2.68]**, noise − M50 **+1.05 [+0.59, +1.52]**, 모든 seed 양수 | 재현 |
| Exp9-TH 531e457c / 8a3baf87 | teacher 전체 view, logit을 전역 T=1.256으로 나눔(엔트로피 1.125 → 2.073, noise0.5와 맞춤) | "noise = softer target"? | **59.93** | vs KD −0.02 [−0.59, +0.55] (p=0.97); noise0.5 − TH +2.44 [+1.68, +3.21] | **softening 기각** |
| Exp9-N05K4 e6d30383 / 23f1809d | noise0.5 target을 매 step 4 draw 평균(분산 1/4, teacher 연산 4배, 6시간 39분) | 평활화된 기대 target인가, target 무작위성인가 | **61.90** | vs noise0.5 s0 −0.48 [−1.08, +0.10] (p=0.12) n.s.; vs KD +1.94 | 처음(19:05): "이득은 기대 target E[p(x+ε)]가 운반, 무작위성 불필요(≤0.5 몫은 배제 못 함)" → 21:15에 2611.11598을 읽고 Claude가 "'평활화 교사' 해석 철회, 무작위성 쪽에 가깝다"로 바꿈(근거 숫자는 같음, n.s.). **해석 변경 기록** |
| Exp11-LR112N 924eb41f / ee1fe2dc | lowres112 + noise0.5 (24% 연산) | 싸게 noise 이득 얻기 | **60.77** (60.85, 60.56, 60.89) | vs lowres112 −0.07 n.s.; noise0.5 − LR112N +1.59 [+0.82, +2.35] | **저해상도엔 안 붙음** |
| Exp11-R50N c74d9898 / 14633155 | random 50% + 남은 패치에 noise0.5 (48% 연산) | 싸게 noise 이득 | **62.36** (62.35, 62.23, 62.50) | vs random50 +1.51 [+0.76, +2.27]; vs KD +2.44; vs M50 **+1.39 [+0.63, +2.16]** (p=0.0004); vs 전체 noise0.5 +0.02 n.s. | **마스킹 view엔 완전히 붙음** |
| Exp11-R50Ns1 e8215891 / b66501e2 | R50N seed 1 | 복제 | **62.25** | vs M50 s1 +1.01 [+0.26, +1.75]; pooled R50N − M50(2 seed) **+1.20 [+0.64, +1.75]** | 재현 |
| Exp12-SYM eddd187e / adb707b7 | student·teacher 모두 같은 x+ε (CE도 x+ε) | "그냥 noise 데이터 증강"? | **58.56** (58.76, 58.47, 58.45) | < KD 59.99, < teacher-only 62.22. 중간값(ep56) 56.04 vs KD 57.75 | **비대칭이 핵심**(탐색적, weak recipe) |
| Exp12-STU a421e341 / e2e2c7de | student만 x+ε, teacher clean | student 쪽 증강? | **55.12** (55.36, 54.86, 55.15) | < KD, < CE 55.75 | student 쪽 noise는 해로움 |
| Exp10-N025 2d96f62e | noise σ0.25 | 강도 곡선 완성 | 실행 안 됨 | probe: teacher 74.2%, KL 0.34 | |
| Exp11-M50N 94a47460 | 학생 선택 50% + noise0.5 | 물체가 국소적인 데이터용 "범용" 후보 | 실행 안 됨 | CIFAR에선 R50N과 같을 것으로 예상, IN-100에서 비교 예정이었음 | |

- 메모리 흐름: 14:10(11-26) TH ep52 57.35 ≈ KD 57.31(noise 58.94) → 15:30 TH 최종 = KD → softening 기각. 17:00 LR112N = lowres112. 18:15 R50N 62.36 "noise gain transfers to masked view, not to low-res". 19:05 K4 61.90. 21:10 noise0.5 s2 62.34. 21:20 R50N s1 62.25. 23:35 STU 55.12.
- 리뷰 시뮬(18:12 KST, 사용자 "지금 가설이랑 결과들 정리해줘 노벨티 있나"): 가장 큰 위험 = "그냥 teacher 쪽 증강 아니냐" → SYM, STU 추가. 할 일 목록: logit-noise 대조군(1610.09650, 노이즈 teacher 증류 논문 (추정)), 고정 노이즈 대조군, R50N seed 2, Tiny(디스크 허락 필요). 이 셋은 이 구간에서 실행 기록 없음.
- 20:49 리뷰 시뮬 범위: 가제 *"Why Masking the Teacher Helps: Asymmetric Smoothed Teachers for Efficient ViT Distillation"*. C1 원인 규명(student 선택도, softening도, 무작위성도, 증강도 아니라 teacher 입력만 흔든 평활화 teacher), C2 경계 조건, C3 방법.

### 9.2 Exp10: Tiny-ImageNet 준비와 디스크 문제
- Exp10-T `2f33e7ba`(11-26 12:20 커밋): HF `zh-plus/tiny-imagenet`(train 100k / valid 10k, 200클래스, 64px). 64px 캐시를 GPU RRC로 224 업샘플, test resize 256 + center crop 224, teacher 레시피는 Exp7-T와 같음(10 epoch, lr 1e-4, bs 256). **실행 안 됨.**
- **디스크 문제(11-26 12:40 ~ 13:32 KST)**: loop `/home/coder` 99%, 남은 공간 4.4GB(대화) / 4.6GB(메모리) — 불일치(측정 시점 차 추정). 디스크 241GB 중 이 프로젝트 약 56GB: 옛 IN-100 캐시 `~/maskedkd-cache/train_224_224.npy` 17GB + test 0.7GB(CIFAR 전환 후 미사용), `~/.cache/uv` 18GB, `~/.cache/pip` 6.4GB. Tiny 다운로드·캐시에 약 3GB 필요, 체크포인트 저장 실패 위험. Claude는 지우기 전에 허락 요청(여러 번 반복). 사용자 답 기록 없음.
- 21:20 KST: IN-100을 두 번째 데이터셋으로 정하면서(11절) 그 캐시가 다시 필요 → **삭제 요청 철회**("do NOT delete IN-100 cache"). 새 데이터는 1.3TB 빈 `/shared`에 두기로.

### 9.3 Exp13: IN-100 100 epoch 게이트 (Colab 시도 → loop)
- 노드 `34719d2b`(KD), `d7a0e8a6`(CE), 제목에 "(Colab A100)"이 남아 있지만 실제로는 loop에서 돌았다. 11-26 21:20: Colab A100, H100, G4, L4 모두 "Service Unavailable", CPU 세션만 생성돼 테스트 후 바로 종료(잔액 약 300 unit). → `e79ae9c` "IN-100 on loop: shared parquet data and existing caches".
- 설정: IN-100 117k train / 5k test, IN-1k DeiT-S teacher(100클래스 slice), DeiT-Ti scratch, 100 epoch(45,700 step), warmup 5, 4 epoch마다 평가, weak recipe. 게이트 KD − CE ≥ 2pp.
- KD run `6f014afe`(21:20 시작, 6시간 17분): 11-27 03:30 KST 완료, **last-3 62.44, 최종 62.60**. acc_tmask_stu 0.872 vs acc_tmask_rand 0.858(50%에서 IN-100은 학생 마스크가 teacher 정확도를 더 보존). 이 실행은 OpenResearch 연결 문제로 한동안 연락 불가였지만 계속 돌았음(메모리 11-27 01:35).
- CE run `f53e6bbe`: 11-26 23:35 KST 무렵 **취소**(epoch 32/100, 14,880 step, val 55.5%). 취소 사유 원문: "Freeing GPU for the CUB-LT/Aircraft pilot needed by tomorrow morning; weak-aug IN-100 recipe is being replaced by the official MaskedKD recipe anyway". 그래서 IN-100 100 epoch 게이트(KD − CE)는 이 구간에서 판정 못 함.

---

## 10. 선행연구 확인과 그 영향 (11-26 21:14 ~ 21:15)

- 사용자(21:14, 원문): "선행 연구도 보면서 연구해줘 지금 방향성이 맞는걸까…. 주제는 의미가 있는거 같은데 결과가 별로넴".
- Claude(21:15, 메모리에는 21:40 "LIT CHECK" — 불일치): **arXiv 2611.11598 "Perturbing Inputs Improves Pretraining Distillation"(2026-11-08, LM 사전학습 KD)** 이 우리 대조군과 거의 1:1.

| 그들(LM) | 우리(ViT, CIFAR) |
|---|---|
| teacher 입력만 noise → 이득의 약 90% | teacher만 noise +2.21 ✓ |
| student 입력만 noise → 약 1/3 | STU < CE ✗ 다름(그때는 진행 중) |
| 엔트로피 맞춘 temperature·label smoothing → 이득 없음 | TH = KD ✓ |
| 약한 teacher로 시작(커리큘럼) → 이득 없음 | 커리큘럼 기각 ✓ |
| noise 4 draw 평균 < 1 draw → 무작위성이 도움 | K4 −0.48 n.s., 방향 같음 |
| 둘 다 noise ≈ teacher만 noise | SYM < KD ✗ 다름 |

  - → "softening도 커리큘럼도 아니고 teacher 쪽 입력 변형이 원인"이라는 기제 주장은 **이미 나와 있음**. 남는 차별점: 비전/ViT로 옮김, SYM 차이, 저해상도와 결합 안 되는 점, MaskedKD 고유 질문(비용, 패치 선택), R50N(같은 48% 연산에서 MaskedKD보다 +1.20).
- 함께 확인: TeKAP(ICLR 2025, teacher logit/feature에 noise, SAKD 논문에서 인용), SAKD 2607.11557. CIFAR-100 R32x4→R8x4 표준 CNN 벤치마크 숫자 KD 73.33, TeKAP 74.79, SAKD 75.54, DKD 76.32 → "teacher 쪽을 흔들면 좋아진다"는 이미 알려짐, 우리 +1~2pp는 그 분야의 평범한 크기.
- 결과가 "별로"로 보이는 이유(Claude): 비표준 설정(scratch DeiT-Ti 약 62%, 32px → 224px)이라 문헌 숫자와 비교 불가.
- 제안(실행 안 됨): CIFAR-100 R32x4→R8x4 240 epoch 표준 CNN 벤치마크(KD / teacher 입력 noise / 둘 다 noise), logit noise(TeKAP식) vs 입력 noise, IN-100 R50/M50/R50N/M50N.
- 과정 메모: 2611.11598은 11-25 07:20 보고와 09:20 Exp8 사전등록에서 이미 "관련 연구"로 인용돼 있었다. 그 논문의 대조군 내용과 우리 Exp9~12 대조군이 겹친다는 확인은 TH/K4/SYM/STU를 설계·실행한 뒤인 11-26 21:15에야 했다.
- 같은 날 측면 대화(곁가지 채팅, 21:06 ~ 21:13 KST)에서 다른 Claude 세션이 Beyer et al. 2022("A good teacher is patient and consistent", 2106.05237)와의 충돌을 지적: 일관된 view가 좋다는 기존 결과와 비대칭 view 이득의 관계 해명 필요(세부 기록은 곁가지 대화 로그에만).

---

## 11. 사용자 재구성 결정과 연구실 측 연락 (11-26 20:40 ~ 22:00)

### 11.1 MaskedKD 설명 vs 우리 설명 (20:40 ~ 20:50)
- 사용자(20:40) "결과 어때 논문에서의 설명과 우리설명" → Claude 표(20:43).
- 사용자(20:44, 원문): "① 학생 attention으로 고르는 것만 KD와 같거나 더 낫고, 무작위 마스킹은 더 나쁘다 (Fig. 3) / 50%에서 MaskedKD 61.28 ≈ 무작위 60.96 ... 데이터셋이 달라서 그럴텐데 이걸 제시하면서 범용적으로 가능하게 하는 방법을 잡을까 초반 커리큘럼 문제일텐데 아마도".
- Claude(20:47): 데이터셋 차이 판단엔 찬성, "초반 커리큘럼"은 데이터와 맞지 않음. IN-100 30 epoch 옛 기록 재확인: KD 56.88/57.24/56.42, MaskedKD 58.30/57.36/56.80, random s0 57.04 → seed 0 M − R **+1.26**(CIFAR는 +0.12). 차이는 epoch 10 이후, 1~5 epoch엔 없음. 원인 후보 = "물체가 이미지 어디에 있느냐"(CIFAR는 화면을 채움, IN-100은 국소). 계획: Tiny 대신 IN-100을 두 번째 데이터셋으로, 범용 방법 후보 M50N.
- 사용자(20:50) "실험 일단 계속 돌려".

### 11.2 재구성 결정 (21:17 대화, 메모리 21:55 — 불일치)
- 사용자(21:17, 원문): "교사 쪽 입력 변형이 KD보다 낫다 noise +2.21 (seed 3개), MaskedKD +1.16 (seed 3개) △ 데이터셋 1개, 비표준 설정 이건 애초에 잘못 방향성이네ㅔ…… 논문은 이미지넷 기준 설명인데 그럼 우린 데이터셋 여러개를 하든 해서 모든 거에서 나타나는게 아니라 그 설명이 틀린 이유를 설명하겠다 뭐 이렇게 해야지".
  - 직전 Claude의 soundness 리뷰(21:17)가 주장 A~D의 근거 상태를 표로 보임: A teacher 쪽 변형 > KD(△ 데이터셋 1개, 비표준), B 학생 선택 불필요(✗ seed 1개, ImageNet 미확인), C softening 아님(△ seed 1개), D 커리큘럼 아님(✗ 직접 검증 없음).
- Claude(21:18): "맞습니다. noise나 R50N은 그 검증에 쓰는 도구이지 주인공이 아닙니다." MaskedKD가 실제로 내세운 설명 4개(5.1·5.3절):
  - **E1** 학생 attention으로 골라야 한다, 무작위는 KD보다 나쁘다 → 데이터셋마다 MaskedKD vs 무작위 vs teacher attention.
  - **E2** 초반 커리큘럼(덜 정확한 teacher가 따라 하기 쉬움) → 전환 실험(초반만/후반만 마스킹), TH 같은 대조군.
  - **E3** 후반엔 다양한 view가 증강 역할 → 다양성 조절.
  - **E4** teacher를 가려라, student는 가리지 마라.
  - 데이터셋은 물체 국소성이 다른 것으로(CIFAR 화면 채움, IN-100 국소, 세밀 분류 작은 물체).
- 메모리 기록(원문 요지): "paper is NOT 'teacher-input perturbation beats KD'. It is: test MaskedKD's own explanation (E1~E4) in its own ImageNet setting AND across datasets; show where/why it fails. Noise/R50N = supporting controls, not headline."

### 11.3 연구실 측 연락과 답장 초안 (21:06 ~ 21:31)
- 곁가지 대화(21:06, 다른 Claude 세션): 사용자가 쓴 사수(멘토)/교수님께 보낼 메시지 초안을 검토받음. 지적: 숫자 결과 1~2줄 필요, 원하는 도움(미팅/원고/공저/GPU) 명시, "재현성 한계"는 과장(CIFAR에선 MaskedKD > KD +1.16) → "효과가 데이터셋·조건에 따라 달라짐", 목표 학회 빠짐. 수정안에 TH/noise/R50N/SYM 숫자를 넣음.
- 같은 곁가지 대화(21:12~21:13) 사용자 "지금 하는 연구 어느정도 타당한거 같음?" / "접근하는 방식은 좋은데 아직 명확한게 없는거지?" → 답: "방향은 타당. 지금 증거로는 'CIFAR-100에서만 성립하는 흥미로운 현상' 단계", 외적 타당성(데이터셋 1, 모델 쌍 1)이 가장 큰 문제, CIFAR 32px 업샘플 특수성.
- 21:20 사용자가 연구실 측 연락 상대의 답을 붙여 넣음(원문 요지): "어떤 연구 주제인지 말씀해주실 수 있나요? 다만 AI 심화연구반 활동과 별개로 진행하는 거에 대해 판단할 수 없어서 교수님과 상의해야 할 것 같습니다. 목표로 하는 학회나 저널은?"
- 21:23 "ICCV가 뉴럴립스보다 높음? 너는 어디를 추천해" / "답변 짧게" → 학회 리뷰 시뮬(21:22): CVPR 2027 마감 2026-11-16 이미 지남(verified-live), ICCV 2027 2027-03-08쯤(추정, needs-verification), NeurIPS 2027 2027-05 중순(추정).
- 사용자 답장 초안(21:26, 21:31 수정, 원문 일부): "주제는 MaskedKD가 왜 성능을 올리는지, 그 원인을 밝히고, 이를 바탕으로 개선된 증류 방식을 만드는 연구입니다. 원 논문에서는 ImageNet 실험으로 '학생 attention으로 고른 패치와 초반 커리큘럼 효과'를 근거로 드는데 저희 실험에서는 데이터셋에 따라 이 설명이 성립하지 않았습니다. ... 목표는 NeurIPS 2027 혹은 ICCV 2027". 실제 발송 여부·시각 기록 없음.
- 21:58 사용자가 상대의 추가 질문을 붙여 넣음: "논문으로 만들만한 메인 실험 결과나 파일럿은 혹시 있는 상황인가요?" + 사용자 메모 "엄 비상 아직 없잖아 뭐라해 ... 이미지넷 검증은 서버 들어오는대로 하겠다고 할까 지금 확정된게 뭐있지". → 이것이 Loop 레포 위 노이즈 pilot의 직접 동기.

---

## 12. 방향 재점검: 옛 결과, 교란 변수, 자기 비판 (11-26 21:28 ~ 22:11)

### 12.1 옛 Loop 레포 결과 다시 보기 (21:28 ~ 21:29)
- 사용자(21:28): "Loop-Research-for-MaskedKD(레포) 결과 더 있었던거 같은디".
- Claude가 옛 결과 표에서 뽑은 것(옛 조건: teacher DeiT-B, student DeiT-Ti ImageNet 사전학습, 100 epoch, 대부분 seed 3; 출처는 Loop 레포 결과 표, 원본 줄 번호는 이 대화에 없음):

| 데이터셋 | 남긴 토큰 | MaskedKD | 무작위 | 차이 |
|---|---|---|---|---|
| CUB-200 | 29 (15%) | 80.22 | 74.94 | +5.3 |
| CUB-200 | 49 (25%) | 81.67 | 78.33 | +3.3 |
| Aircraft | 29 | 65.29 | 63.24 | +2.1 |
| Aircraft | 49 | 66.95 | 65.52 | +1.4 |
| Waterbirds | 29 | 87.74 | 81.57 (seed 1) | +6.2 |
| CUB-LT | 29 | 62.33 | 55.83 (seed 1) | +6.5 |
| CIFAR-100 (이번) | 98 (50%) | 61.28 | 60.96 | +0.3 |

  - 당시 읽기: E1은 물체가 화면 일부에만 있는 데이터에서 맞고 CIFAR에선 틀림. MaskedKD 50% > Full KD는 CIFAR에서만(+1.2), Aircraft −0.6, Waterbirds −0.7, Caltech256 −0.5.
  - 빈 곳: 세밀 분류엔 50% 무작위 결과 없음, 학습 조건이 다름, 옛 실험은 KD 이득 자체가 +0.5~1.6(CUB-LT만 +4.3).

### 12.2 사용자의 기존 논문 환경 (21:43 ~ 21:44)
- 사용자(21:43, 리뷰 시뮬 요청): "차라리 내가 기존에 쓴 논문에 있는걸로 해야하나 이게 Kd>CE인게 작은 데이터셋 규명이 힘들어…. 지금 나온 방식 재점검 하고 후에 할꺼 설명좀" (기존 논문 원고 hwpx 첨부).
- Claude(21:44): 그 환경(CUB-LT, Aircraft, Waterbirds)이 낫다. KD > CE 확실(CUB-LT +9.5 = 58.7 → 68.2, Aircraft +2.9). 토큰 25%에서 attention 선택 > 무작위(CUB-LT +4.9, Waterbirds +4.6, Aircraft +2.1) → E1이 실제로 성립하는 기준점. 한 실험 약 8분(463초), val로 설정 고르고 test는 한 번만.
  - 불일치 메모: 12.1 표(Loop 결과 표)와 12.2(사용자 논문)의 CUB-LT/Waterbirds 선택 차이 숫자가 다름(+6.5 vs +4.9, +6.2 vs +4.6). 출처(표 vs 논문)와 토큰 수가 다른 것으로 보임(추정). (미확인)

### 12.3 교란 변수 지적과 자기 비판 (21:47 ~ 21:50)
- 사용자(21:47, 원문): "그럼 패치 개수나 이런게 데이터셋마다 다른다는거 아님? 비판적으로 전체 분석좀 해봐 원인 분석이 타당하지 않은거 같아".
- Claude(21:47): "지적이 맞습니다. 지금의 원인 분석은 교란 변수가 너무 많아 타당하지 않습니다." CIFAR(이번) vs CUB/Aircraft(예전) 차이: 남긴 패치 98(50%) vs 29·49(15~25%), student scratch vs IN 사전학습, teacher DeiT-S vs DeiT-B, 증강 RRC+flip vs RandAug+Mixup+CutMix+RandomErasing, 원본 32px(패치 하나가 원본 약 2px) vs 원본 해상도, **설정 선택 test vs val**. → "데이터셋 때문"이라 말할 근거 없음. 다른 후보: 패치 수(많이 가릴수록 선택이 중요해 보임), 증강, 사전학습 여부.
- 사용자(21:49, 리뷰 시뮬 요청) "그래서 원인 분석 어캐할껀데… 아니 왜 그러냐 대체".
- Claude(21:49) 자기 비판 3가지(원문 요지): "① 실험 환경을 중간에 바꿨고, 조건이 전혀 다른 예전 실험(CUB)과 숫자를 나란히 놓고 결론 냈다. ② 잘 나온 결과(noise)를 쫓았다. ③ seed 1개와 test로 고른 설정으로 원인을 단정했다." 재설계 원칙: MaskedKD가 직접 주장한 설명을 검증, 실험 코드 하나로 고정(옛 Loop 코드: val/test 분리, FLOPs 실측), 실험당 변수 하나, 예측 사전 기록, seed ≥ 3, 이미지 단위 짝 비교. E1 개입: ① 자기 마스크 ② **같은 배치 다른 이미지의 학생 마스크**(마스크 모양·공간 사전은 유지) ③ 무작위.
- 사용자(21:50, 원문): "지금 너무 이상함 원인 분석 -> 새 방식 제시인데 이게 전혀 타당하지 않고 예전에 LOOP search 저건 실패햇단 말이야 에이전트가 작업하다가 그냥 그 데이터셋에만 한정되는걸 만들어서".
- Claude(21:50): "방법을 만들고 확인하는 데이터가 같으면 그 데이터에서만 통하는 방법이 나온다. R50N도 CIFAR에서 만들고 CIFAR에서 확인했으니 같은 위험." 구조: A 원인 분석(개발용 IN-100, CIFAR-100) → B 방법 설계 후 코드·하이퍼파라미터 동결 → C 한 번도 안 본 검증용 3개 이상(CUB, Aircraft, Flowers 등) + 다른 teacher-student 쌍 1개, 지는 결과도 보고. 학습 조건은 MaskedKD 공식 코드 조건(DeiT 학습법, 강한 증강, scratch student)으로 통일.

### 12.4 분석 논문 형태 (21:51 ~ 22:11)
- 사용자: "구글에서 공개한 paper 오케스트란가 그거 써볼까"(21:51, 후속 기록 없음), "너는 어떤거 같아 그 데이터셋을 쓰는게 좋은 거 같아?", "본론적으로 어디서 제시를 해야하는지 모르겟어 비전 KD를 이미지넷에서만 하는게 되는거 아닐까"(21:54), "저스트 GRPO 처럼 잘하고 싶은데 ... 이미지넷 검증은 한 열흘 정도 뒤에나 할 수 있음 아니면 코랩으로 해야함"(21:57), "아니 원인 -> 개선 아이디어 엿잖아"(21:59), "CIFAR만 하면 너무 어의없고 저 무작위 변형이 맞는지도 모르겠어 ... 내일 중으로는 답변 드리고 싶은데"(22:00).
- Claude(21:56): GRPO 분석 논문(예 2603.18756 "Are complicated loss functions necessary for teaching LLMs to reason?")이 타당해 보이는 이유 = 원 방법 공식 코드·원 벤치마크, 구성 요소를 하나씩 뺌, 결론이 곧 단순한 방법. 제안 = **"MaskedKD 구성 요소 분해 연구"**: ① 토큰 줄이기(0/25/50/75%) ② 학생 attention으로(무작위 / 다른 이미지 학생 마스크) ③ 매 step 갱신(고정 마스크) ④ 학습 전체(초반만/후반만) ...
- Claude(22:06): "원인 검증은 ImageNet에서." 22:11 데이터셋 리뷰 시뮬: "설계 IN-100, 확정 IN-1k, 범위 확인 CIFAR·CUB·Aircraft". R1 "어떤 100클래스인지 밝혀라", R2 "IN-1k 몇 epoch? 원 논문 300. teacher-student 쌍이 하나뿐", R3 "32px CIFAR 업샘플이 본문에 있으면 'ViT에 안 맞는 설정'으로 오해".
- 사용자(22:07, 원문): "원인 판정이 지금 잘된게 없는거 같기도 신기한 접근이 아예 안나오네 어캐할지 내일 파일럿 보고 '타당하게' 되게끔 설계좀".
- 메모리(23:10) 방향 결정: "component-ablation study of MaskedKD (GRPO-analysis style), dev=IN-100 official recipe, IN-1k ~10 days later".

---

## 13. Loop 레포 위 노이즈 pilot (교수님 답신용, 11-26 22:00 ~ 11-27 01:30)

### 13.1 동기와 설계
- 동기: 연구실 측이 "메인 실험 결과나 파일럿 있나요?"라고 물음(11.3) + 사용자 "CIFAR만 하면 너무 어의없고 저 무작위 변형이 맞는지도 모르겠어 ... 내일 중으로는 답변".
- Claude(22:00): CIFAR 말고 데이터셋 2개를 오늘 밤 확인. 사용자 기존 논문 실험 환경(강한 증강, IN 사전학습 student, DeiT-B teacher)에 teacher 입력 noise만 추가. 답하는 질문 ① 조건이 완전히 다른 곳에서도 teacher noise > KD? ② 50%에서도 MaskedKD > 무작위?(기존 결과는 25% 이하뿐).
- 구현(메모리 23:10): 서버에 git worktree `~/loopkd-noise`(브랜치 `pilot-teacher-noise`, Loop 레포 커밋 `57bfba9a`에서 분기, data/state/.venv는 심볼릭 링크, 원본 레포는 안 건드림). `harness/train.py`에 job 키 `teacher_noise`(teacher만 가우시안 노이즈). 작업 31개 `~/loopkd-noise/pilot/*.json` = smoke 1 + {cub_lt, aircraft} × seed 1~3 × {full, maskedkd98, random98, full+tn0.5, random98+tn0.5}(98 토큰 = 50%). 순차 runner `pilot/run_all.sh`, 로그 `pilot/run.log`, 결과 `~/loopkd-noise/runs/<id>/metrics.json`(val acc; test는 끝에 `harness.test_eval`로 한 번).
- 22:02 작업 생성 스크립트 오타로 재시작. 22:03 "파일럿 실험을 걸어 두었습니다"(STU가 끝나는 자정쯤부터, 한 실험 약 10분, 새벽 5~6시 끝 예상).
- 22:04 사용자 "실험 끝나면 바로바로 너가 /simulate-reviewers 로 평가해서 계속 돌려줄 수 있나" → 감시 프로세스(결과 6개 또는 전체 끝나면 깨움, 최대 약 1시간 45분마다). 다음 실험 규칙을 미리 고정: 두 데이터셋에서 noise > KD → 무작위·MaskedKD + noise를 25%에서도 / 한쪽만 또는 둘 다 짐 → noise 노선 접고 MaskedKD 구성 요소 분해로 전환 / MaskedKD 50% > 무작위 50% → 분해 실험에서 "다른 이미지 마스크" 최우선.
- 사용자 질문들(22:11 ~ 22:47): "파일럿은 확실히 나온다는건가 노이지가 뭐임", Claude 설명을 붙여 넣고 "노벨티는 잇는건가", "내일 파일럿을 낼 수 있는건가", "노트북은 닫아도되는건가?", "코랩 연결은 아직도 안됨?", "내일 파일럿 결과 어떤식으로 나옴". (Claude의 noise 설명 원문 일부: "학생은 깨끗한 원본을 보고, 교사는 잡음 섞인 이미지를 보고 답을 냅니다 ... σ=0.5는 픽셀 밝기 표준편차의 절반 정도 ... 매 step마다 잡음이 새로 뽑힙니다".)

### 13.2 실행 중 문제
- 23:30 사용자 요청(메모리): 파일럿 후(아침) (1) 파일럿 결과, (2) artifacts에 엄밀한 사전등록 설계 문서(E1~E3 가설, 개입, 예측, 판정 규칙, IN-100 설계 / IN-1k 확정 / 기타 범위, 통계, 연산), (3) 그 설계의 리뷰 시뮬. 후보 새 각도: 다른 이미지 학생 마스크(이미지별 안내 vs 학습된 공간 사전), 마스킹 teacher 충실도 역설, 패치 중복도로 선택이 중요할 때 예측. 백그라운드 watcher 작업이 파일럿 진행 시 깨움.
- 23:35: smoke rc=0. 공유 GPU에서 작업당 약 29분(예상 8~10분보다 훨씬 느림) → IN-100 CE `f53e6bbe` 취소(9.3), 파일럿을 2개 병렬 worker(`pilot/worker.sh 0|1`, 끝난 것 건너뜀)로, job 01 뒤부터.
- 교훈(메모리 원문): "pkill -f pattern inside ssh bash -c kills the ssh shell itself" (ssh 안에서 `pkill -f`로 runner를 죽이려다 ssh 셸 자체가 죽음).
- 01:30(11-27): 31개 중 9개 완료, ETA 약 05:30. IN-100 KD OpenResearch run은 연락 불가지만 계속 도는 것으로 추정.

### 13.3 결과 (다음 구간에서 나옴, 참고로만)
- 메모리 11-27 03:50: Aircraft pilot 중단(seed 1 일부만), CUB-LT 3 seed: noise − full **+1.28**(모든 seed 양수), mkd − random **+1.22**(모든 seed 양수), random+noise − random **−0.83**. 자세한 것은 다음 구간 문서.

---

## 14. 분석 틀 탐색: Registers식 해부 (11-27 01:03 ~ 01:30, 구간 끝)

- 사용자(01:03, 원문): "meta가 dino v2에서 나오는 문제를 you need vision 레지스터엿나 그논문으로 해부했잖아? 우리도 그런 고차원적 접근을 하는건 힘들까...".
- Claude(01:04): 가능, 더 맞을 수 있음. Registers(2309.16588, ICLR 2024): 현상(큰 ViT attention의 배경 high-norm 토큰) → 해부(이미지 전체 정보 임시 저장소) → 최소 수정(register 토큰). MaskedKD가 바로 그 attention으로 패치를 고르므로 "남기는 패치가 물체인가, high-norm 배경인가"를 순전파만으로 볼 수 있음. Xiao et al. "Noise or Signal: The Role of Image Backgrounds in Object Recognition"(배경 교체 실험; `artifacts/literature/xiao-backgrounds-fig1.png`, arXiv id는 대화에 없음 (미확인))도 함께 제시.
- 사용자(01:09) "아 그런식의 같은 접근이 아니라 큰 접근 틀을 가지고 가자는거엿는데" → Claude(01:10) 세 틀 리뷰 시뮬: **A 해부형**(덜 보는 = 덜 정확한 teacher가 더 잘 가르치는 역설의 원인 해부 + 최소 수정; 출발 현상: noise1.0에서 teacher 84 → 33%인데 student > KD, MaskedKD Fig.2에도 있음) 새로움 4 / 타당성 3 / **B 재검토형**(GRPO 분석식 구성 요소 분해) / **C 법칙형**(마스킹이 도움 될 때 미리 예측하는 지표; 사전등록 KL 지표는 실패).
- 사용자(01:13, 원문): "저런 해부를 해야 노벨티도 생기고 하지 않나? 5시에 끝나면 바로 갈래? 지금 그냥 여러개 돌리는건 의미 없는거 같아서 이런 분석논문 더 꼼꼼히 찾아보고".
- `artifacts/literature/analysis_frames.md`(01:14 작성): Registers(구조, 측정 가능한 기준 하나, 수정은 "현상이 사라지고 지표가 좋아지는가"로 판정), Ren·Guo·Sutherland ICLR 2022(2203.02485, 좋은 감독 신호 = p*(y|x)에 가까운 target, 수렴한 teacher는 자기 학습 샘플에서 거의 one-hot), Lu & Liu "Strong Teacher Not Needed?"(2605.23857, 약한 teacher가 도움, 이득은 어려운 샘플에 집중), Cai et al. 2611.11598(대조군이 우리 TH/SYM/STU/K4와 같음, LM에서 선점), Stanton et al. 2106.05945(충실도와 일반화가 갈라짐).
- 사용자(01:29) "어캐됨 접근 방식좀 지금보다 좋으면 바로 갈아끼고" → 01:30 Claude가 **H-mem 가설**(teacher가 자기가 학습한 이미지를 라벨링 → 깨끗한 target은 외운 답, 마스킹/노이즈가 외움을 깨서 p*에 가까워짐)로 교체. 여기서 이 구간 끝. 첫 probe(CIFAR teacher 학습/처음 본 이미지 정확도 격차 clean +6.6 → mask +5.0 → noise +3.1)와 이후는 다음 구간 문서.

---

## 15. 이 구간의 실패·인프라 문제 목록

| 시각 (KST) | 문제 | 영향 | 대처 |
|---|---|---|---|
| 11-24 01:25 | Exp0 1차 CUDA OOM (hflip forward가 no_grad 밖) | 67초 만에 실패 | `inference_mode`, 회귀 테스트 |
| 11-24 01:50 | Colab H100 Service Unavailable, A100 3개 중 1개만 | Exp1 Colab 동시 실행 불가 | 세션 정지(잔액 300.93), loop 03:05 예약 |
| 11-24 03:47 | uv 캐시 락 경합 "Failed to acquire lock on the distribution cache" (3개 동시 설치) | C2, C4 첫 시도 실패 | 재실행 |
| 11-24 07:01~08:20 | OpenResearch → 실행 unreachable(Connection timed out) | 알림 지연, 학습은 계속 | 자동 복구 |
| 11-24 09:47 | C0 첫 시도 OOM (GPU에 4개) | 실패 | 동시 3개 제한 규칙 |
| 11-24 ~16:00 | 효과 크기 사전 계산 없이 30 GPU시간 사용, CE 기준선 누락, T=4는 원 논문이 이미 탐색 | IN-100 30ep 결과가 판정 불가 수준 | 리뷰 시뮬 3차에서 자기 정정, 높은 마스킹으로 이동 |
| 11-24 17:02 | loop 워크스페이스 에이전트 끊김 → needs auth | 16:00에 올린 Exp3 시작 못 함 | 사용자 Connect |
| 11-24 23:32 | OpenResearch 연결 다시 끊김 | 카드가 "실행 중"으로 남음 | ssh로 결과 직접 수거 |
| 11-25 04:29 | Exp7-TB DeiT-B fine-tune bs 128 OOM(다른 두 실행 옆) | 재실행 | bs 64 |
| 11-25 16:10 ~ 11-26 | OpenResearch SSH needs_auth: client v2.35.1 vs server v2.38.11 버전 불일치 | 완료 알림 안 옴 → GPU idle 11-25 18:30~19:25, 11-26 약 02:00~11:00 | `ssh loop`로 직접 읽기, 사용자 Connect, "알림 늦으면 폴링" 교훈 |
| 11-25 | 워처 brief 상속(Exp8C가 Exp8A probe brief 물려받음 등)으로 오탐 flag 다수 | 혼란 | brief 교체(14:40) |
| 11-26 12:40 | loop home 디스크 99%(4.4~4.6GB 남음) | Tiny-ImageNet 시작 불가 | 삭제 허락 요청 → 21:20 철회(IN-100 캐시 재사용) |
| 11-26 21:20 | Colab A100/H100/G4/L4 모두 Service Unavailable | IN-100 Colab 계획 불가 | loop에서 실행 |
| 11-26 22:02 | pilot 작업 생성 스크립트 오타 | 재시작 | 수정 |
| 11-26 23:35 | pilot 작업당 약 29분(공유 GPU) | 아침까지 못 끝날 위험 | IN-100 CE 취소, 2 worker 병렬 |
| 11-26 23:35 무렵 | ssh 안 `pkill -f`가 ssh 셸 자체를 죽임 | 명령 중단 | 교훈 기록 |
| 11-25 ~ 11-26 | 2611.11598을 인용하고도 대조군 겹침을 늦게 확인 | TH/K4/SYM/STU 노벨티 상당 부분 선점 | 21:15 재평가 |
| 11-26 전체 | test로 설정 선택, seed 1로 원인 단정, 조건 다른 옛 실험과 숫자 비교 | 원인 분석 타당성 결여(사용자 지적) | 21:49 자기 비판, 개발/검증 분리 구조 제안 |

---

## 16. 이 구간에서 세웠다 버린 주장·가설 (시간순)

| 주장/가설 | 누가 | 언제 세움 | 결과 | 언제 |
|---|---|---|---|---|
| (a) 마스킹 = softening(temperature) | Claude(경쟁 설명) | 11-24 00:32 | 기각(Exp0, T*≈1.05, 77% 잔존). CIFAR TH로도 기각 | 11-24 01:35 / 11-26 15:30 |
| student 마스크의 모양 변화 커리큘럼(D1) | Claude | 11-24 01:35 | 지지 안 됨: shape KL 감소가 C1·C4에도, 이득은 초반 아닌 중반 | 11-24 06:30 |
| "MaskedKD student 마스크가 후반에 teacher를 더 바꾼다" | Claude | 11-24 06:30 | 철회(seed 1 반대, probe 이미지 집합 다름) | 09:44 |
| 공동 적응(co-adaptation) H | Claude | 11-24 06:30 | 기각(C6' − C2 −1.04 / +0.24) | 13:24 |
| T=1이 KD 약함의 원인 | Claude | 11-24 13:24 | 기각(T4 KD−CE +1.85) | 15:30 |
| C1 "teacher 90% 마스킹은 공짜" | Claude | 11-24 22:00 / 11-25 00:27 | 기각(IN-100 25% R 0.22, CIFAR R 0.29) | 11-25 02:23 / 05:34 |
| C3 "90%에선 선택 무관" | Claude | 11-25 00:27 | 검증 안 함(Exp5 배치 2 미실행) | — |
| "per-view 정보량이 중요, view 수·큰 teacher로 보충 불가" | Claude | 11-25 08:57 | 유지(seed 1, 이후 재검 기록 없음) | — |
| 샘플별 적응 마스크 예산(충실도 임계) 방법 후보 | Claude | 11-25 09:00 | 사용자 제동("현상 먼저"), 보류 | 09:00 |
| N1 비대칭 열화 역U 현상 | Claude(사전등록) | 11-25 09:20 | 통과(M50−KD 3 seed +1.16, lowres112 +0.90) | 11-26 11:00 |
| N2 teacher-only 통계가 이득 예측 | Claude(사전등록) | 11-25 09:20 | 실패(ρ 최대 0.73), Wang 방향 반전 | 11-25 12:55 |
| KL 역U 모형(Addendum A) | Claude | 11-25 12:50 | 기각(noise 과소예측, 순서 실패) | 11-25 19:40 |
| "M75 ≈ M50을 절반 연산으로" | Claude(seed 0) | 11-25 11:30 | 재현 안 됨(M75 s1 59.87) | 11-26 14:40 |
| noise 이득 = 기대 평활 target, 무작위성 불필요(K4) | Claude | 11-26 19:05 | Claude가 "무작위성 쪽"으로 해석 변경(숫자는 n.s.) | 11-26 21:15 |
| noise 이득 = 데이터 증강 | 리뷰 시뮬 위험 | 11-26 18:30 | 기각(SYM < KD, STU < CE, 탐색적) | 11-26 21:10 / 23:35 |
| "teacher 쪽 입력 perturbation이 원인" 기제 주장의 노벨티 | Claude | 11-26 20:49 | 2611.11598에 선점 | 11-26 21:15 |
| "데이터셋(물체 국소성) 때문에 E1이 달라진다" | 사용자 가설, Claude 지지 | 11-26 20:44 | 교란 변수 많아 근거 없음(사용자·Claude 함께) | 11-26 21:47 |
| 논문 = "teacher 입력 변형이 KD를 이긴다" | Claude | 11-26 | 사용자 결정으로 폐기 → MaskedKD 자체 설명 E1~E4 검증 | 11-26 21:17 |

---

## 17. 이 구간에서 읽은 선행연구와 영향

| arXiv / 출처 | 언제 | 무엇 | 결론에 준 영향 |
|---|---|---|---|
| 2302.10494 MaskedKD (p.9, 10, 11, 13, 18, Table 5) | 11-24 00:32, 16:01, 11-26 21:18 | 설명 E1~E4, 이득 +0.2pp, τ 탐색 | 연구 질문의 대상. 16:01에 효과 크기 재확인 → IN-100 30ep 전략 폐기. 21:18 E1~E4 재구성 |
| 2211.16231 CTKD, 2403.01427 Logit Standardization, 2407.00115 ITKD, 2605.20357 CIST | 11-24 00:44 | 적응형 temperature | (a)면 노벨티 없음 → Exp0 먼저 |
| 2512.22238 Masters | 11-24 00:44 | teacher 가중치 마스킹 | 축이 다름 |
| 2511.13767 Dynamic Temperature Scheduler, 2410.05464 Progressive distillation implicit curriculum | 11-24 01:37 | temperature/중간 checkpoint 커리큘럼 | D1 커리큘럼 방향의 비교 대상 |
| 2510.15516 Dataset Size and KD | 11-25 00:30 | 데이터 5~30%에서 KD 효과 최대 | Exp5(25% 데이터) 설계 → 게이트 실패 |
| 2012.02909 Wang et al. (T.stddev) | 11-25 09:20 | 대칭 증강 KD 예측 지표 | N2 후보 (a). 비대칭에선 방향 반전 |
| 2607.11557 SAKD, TeKAP(ICLR 2025) | 11-25 09:20, 11-26 21:15 | teacher feature/logit 공간 변형 | "teacher 쪽 흔들기 이득"은 이미 알려짐, 표준 벤치마크 비교 필요 |
| 2611.11598 Perturbing Inputs Improves Pretraining Distillation | 11-25 07:20(인용), 11-26 21:15(정독) | LM teacher 입력 perturbation + 대조군 | 우리 TH/K4/SYM/STU 대조군 대부분 선점 → 재구성의 계기 중 하나 |
| 1610.09650 (노이즈 teacher 증류 (추정)) | 11-26 18:30 | logit noise 대조군 후보 | 할 일 목록에만, 미실행 |
| 2106.05237 Beyer et al. | 11-26 21:12(곁가지 대화) | 일관된 view, patient teacher | 비대칭 view 이득과의 충돌 해명 필요 |
| 2603.18756 GRPO 손실 분석 논문 | 11-26 21:56 | 구성 요소 분해형 분석 논문 | "MaskedKD 구성 요소 분해 연구" 틀 제안 |
| 2309.16588 Registers, 2203.02485 Ren et al., 2605.23857 Lu & Liu, 2106.05945 Stanton et al., Xiao et al. 배경 논문 | 11-27 01:03 ~ 01:30 | 해부형 분석 논문, 감독 신호 품질 | H-mem 프레임으로 교체(다음 구간) |

---

## 18. 사용자 결정·피드백 요약 (원문 인용 위주)

- 11-24 00:33 목표 (B) 선택: "원인을 확실히 알아내서 단순히 하나의 데이터셋이 아닌 MaskedKD보다 논문으로 제시할만큼 '좋은' 새 방법 만들기".
- 11-24 01:01 "코드 우선 짜봐", 01:44 "그냥 무리 말고 코드 부터 ㄱㄱ" → 빠른 결과보다 코드 먼저.
- 11-24 02:12 밤새 자율 실행 허락: "결과 이상하면 가설 새로 세우고 돌려줘".
- 11-24 09:45 등 "한국어로" 반복 → 이후 모든 답 한국어.
- 11-24 09:46 "KD>CE인 거 써야 하는 거 아닌가" → CE 기준선과 강한 KD 테스트베드로 이어짐.
- 11-24 15:45 "어차피 오늘 저녁에 서버 멈추는디" → 체크포인트/이어 돌리기.
- 11-24 19:58 "노벨티 엄청 가지고 엄청 없거나 인데 잘 해봐".
- 11-25 02:28 "결과나오는게 완전 우리 논문 축이될때까지" 계속 실행.
- 11-25 09:00 "방법을 마구 생산하기 보다는 타당한 현상을 먼저 관측후에 해야하는거 아님?" → 사전등록 Exp8.
- 11-26 14:01~14:02 "논문 설명만으로는 어렵다는게 아님?", "방법론 잘 안나오지?"
- 11-26 21:14 "주제는 의미가 있는거 같은데 결과가 별로넴".
- 11-26 21:17 재구성 결정(11.2).
- 11-26 21:47 "원인 분석이 타당하지 않은거 같아", 21:50 "예전에 LOOP search 저건 실패햇단 말이야 ... 그 데이터셋에만 한정되는걸 만들어서".
- 11-26 21:57 "저스트 GRPO 처럼 잘하고 싶은데".
- 11-26 22:07 "신기한 접근이 아예 안나오네 ... 내일 파일럿 보고 '타당하게' 되게끔 설계좀".
- 11-27 01:13 "지금 그냥 여러개 돌리는건 의미 없는거 같아서 이런 분석논문 더 꼼꼼히 찾아보고", 01:29 "지금보다 좋으면 바로 갈아끼고".

---

## 19. 이 구간의 결과 표 (실험 노드 전체, 75개)

표기: IN-100 30ep = 최종 / 마지막 5 epoch 평균. Exp5·Exp7 이후 = last-3 (최종). CIFAR 설정은 모두 DeiT-S(CIFAR fine-tune 86.94%) teacher → DeiT-Ti scratch, 100 epoch, weak recipe, T1, alpha 0.5, seed 0(따로 적지 않으면).

| 노드 이름 | 노드 id | run id | 설정 요약 | 결과 | 비고 |
|---|---|---|---|---|---|
| Exp0: masked teacher vs entropy-matched teacher | 3adc0d08 | 72514ab4 | 학습 없음, IN-100 test 5k, DeiT-S/B, 마스크 6종 × 25/50/75% + hflip, Colab L4 | DeiT-S 50% MaskedKD: T* 1.055, shape KL 0.098(hflip 0.014), acc 86.86 vs random 84.40 | 1차 run dcbcb8c0 OOM 실패 |
| Exp1-C1: vanilla KD (30 ep) | 29a74212 | b6097ddc | IN-100, DeiT-S(IN-1k)→Ti, 30ep, T1 | 56.88 / 56.76 | 기준 노드 |
| Exp1-C2: MaskedKD 50% | b0c40cc0 | f56f3c2b | 학생 attention 상위 50% | 58.30 / 57.92 | 첫 시도 e4744472 uv 락 실패 |
| Exp1-C4: random mask 50% | 066ce4c9 | 140ccae2 | 무작위 50% | 57.04 / 56.97 | 첫 시도 d4798b30 uv 락 실패 |
| Exp1-C1 seed 1 | 349f5af8 | 520c1146 | seed 1 | 57.24 / 56.86 | |
| Exp1-C2 seed 1 | b533d4cc | a7bee72c | seed 1 | 57.36 / 57.30 | |
| Exp1-C6': fixed mask from C1 student | 4e9d9ffe | b34ece01 | C1 seed0 학습 student로 고정 마스크 | 57.22 / 56.88 | 공동 적응 가설 시험 |
| Exp1-C6' seed 1 | 34be6701 | 718244ba | seed 1 | 57.68 / 57.54 | C6'−C2 방향 반대 → 기각 |
| Exp1-C1 seed 2 | c6d3e48c | 6402a7d0 | seed 2 | 56.42 / 56.30 | |
| Exp1-C2 seed 2 | 6000b329 | bb6bfbb9 | seed 2 | 56.80 / 56.59 | M50−KD 3 seed +0.63 ± 0.46 |
| Exp1-C0: CE only | 71cb9355 | d4261b03 | kd_mode none | 56.12 / 55.63 | 첫 시도 a04762c3 OOM. KD−CE +1.14 |
| Exp1-C1-T4 | de9efb7e | 71e99cce | KD T=4 | 57.6(신호) / 57.35 | KD−CE +1.85 |
| Exp1-C2-T4 | bbc5e3e5 | 011ad549 | MaskedKD T=4 | 58.1(신호) / 57.70 | M50−KD +0.35 |
| Exp1-C0 seed 1 | 5355f544 | fb960923 | CE seed 1 | 55.5(신호) / 약 55.37 (추정) | 2 seed 평균 55.50 |
| Exp2-C1: KD T=4, 100 epochs | 0ab854e4 | — | 100ep, 체크포인트/이어 돌리기 | 실행 안 됨 | 리뷰 시뮬 3차로 방향 전환 |
| Exp2-C2: MaskedKD T=4, 100 epochs | d56baafa | — | 100ep | 실행 안 됨 | 같음 |
| Exp2-C0: CE only, 100 epochs | 5354613e | — | 100ep | 실행 안 됨 | 같음 |
| Exp3: MaskedKD 75% | 5026d16a | 8bccb1f3 | 49패치 | 58.2(신호) / 57.87 | teacher 72.6% |
| Exp3: random 75% | 536e476e | 2cab4e27 | 49 무작위 | 57.6(신호) / 56.94 | 선택 효과 +0.93 (기준 1.5 미달) |
| Exp3: MaskedKD 90% | 3ead90c0 | 96c2d931 | 20패치 | 57.1(신호) / 56.76 | = KD, teacher 30.7%, 판정 A |
| Exp4: shuffled-teacher KD | 92433dd6 | e7bfa72c | 전체 teacher, 배치 내 logit 순열 | 51.36 / 51.30 | CE보다 −4.2 → 이미지별 정보 |
| Exp4: random mask 90% | 0ec2bf93 | e09d15bd | 20 무작위 | 57.18 / 56.86 | ≈ MaskedKD 90% |
| Exp4: MaskedKD 90% seed 1 | c5f41c39 | 64a12dcd | seed 1 | 56.32 / 56.15 | 2 seed 평균 KD 대비 −0.35 |
| Exp5-KD: 25% data | 7628b934 | 0fe4b3fd | IN-100 25% 층화, 111ep | last-3 42.82 (42.84) | 게이트 KD−CE 2.29 < 3 실패 |
| Exp5-CE: 25% data | 2d7d43cc | f411d64f | CE | 40.53 (40.48) | |
| Exp5-R90: 25% data | 616eff2b | be50bddd | random 90% | 41.04 (41.06) | R=0.22, KD−R90 +1.78 [+0.70,+2.86] |
| Exp5-M90 | 1c233dab | — | MaskedKD 90% | 실행 안 됨 | 게이트 실패 시 배치 2 미실행 |
| Exp5-SHUF | dda3bb98 | — | shuffled | 실행 안 됨 | 같음 |
| Exp5-CM | 0a967e55 | — | class-mean teacher | 실행 안 됨 | 같음 |
| Exp6-B90 | ea7ae7a8 | — | IN-100 25%, DeiT-B random 90% | 실행 안 됨 | CIFAR Exp7-B90으로 대체. 다중 view·저해상도 하네스 추가 노드 |
| Exp6-S90x4 | 94608d0e | — | DeiT-S 4 view | 실행 안 됨 | Exp7-S90x4로 대체 |
| Exp6-LR80 | e84a5cd1 | — | 80px teacher | 실행 안 됨 | Exp7-LR80으로 대체 |
| Exp6-Bfull | 7b53daa2 | — | DeiT-B 전체 | 실행 안 됨 | CIFAR 대응 실험 없음 |
| Exp6-M50 | afb2a28d | — | MaskedKD 50% | 실행 안 됨 | Exp7-M50으로 대체 |
| Exp7-T: DeiT-S teacher fine-tune | 8bffa1d8 | 26e23a86 | CIFAR-100 224px, 10ep, lr 1e-4 | test 86.94% | 이후 CIFAR teacher |
| Exp7-KD | 1843c44b | 16a14b15 | 전체 KD | 59.99 (60.06) | 게이트 KD−CE +4.23 [+3.49,+4.97] 통과 |
| Exp7-CE | 44eefe0e | 57255d14 | CE | 55.75 (55.83) | |
| Exp7-R90 | 836b66d8 | 3561e957 | random 90% (10% 연산) | 56.96 (56.95) | R=0.29 → C1 기각 |
| Exp7-TB: DeiT-B teacher fine-tune | 4b454c67 | 70c80ee1 | DeiT-B, 10ep, bs 64 | test 89.27% | bs 128 OOM 뒤 64 |
| Exp7-M50 | 1401aff8 | c91fc423 | MaskedKD 50% (48%) | 61.28 (61.11) | vs KD +1.05 [+0.31,+1.78], R 1.30 |
| Exp7-S90x4 | 784d4b5e | da0588d7 | 4 × 10% view (40%) | 57.24 (57.34) | R 0.35 |
| Exp7-LR80 | 52c13a66 | 6c3d3c7a | 80px (12%) | 56.77 (56.88) | R 0.24 |
| Exp7-B90 | c28c7db0 | 8fd2417f | DeiT-B random 90% (39%) | 54.47 (54.34) | R −0.30, CE보다 낮음 |
| Exp7-M75 | a39ec1b5 | 5d60f6ba | MaskedKD 75% (24%) | 61.24 (61.32) | vs R75 +0.94 [+0.20,+1.69] (seed 0) |
| Exp7-R75 | 79a7ec70 | f56984d3 | random 75% (24%) | 60.36 (60.38) | vs KD +0.32 n.s. |
| Exp7-R50 | 5c5d488e | f89540e0 | random 50% (48%) | 60.96 (60.99) | M50−R50 +0.12 n.s. |
| Exp8A: offline teacher-view probe | 17b7e7db | d44ce602 | 학습 없음, 22 view × 96k train-aug | ρ 최대 0.73 → N2 불충족, Wang 방향 반전 | Addendum A KL 역U 모형 등록 |
| Exp8B-KD seed 1 | c8cf4a10 | 46d91100 | KD s1 | 60.04 | |
| Exp8B-KD seed 2 | caa0b9c4 | 9af88d74 | KD s2 | 60.45 | |
| Exp8B-M50 seed 1 | a857faf6 | 4d79e744 | M50 s1 | 61.33 | vs KD s1 +1.46 [+0.75,+2.17] |
| Exp8B-M50 seed 2 | 698d2fe9 | 5acbaf87 | M50 s2 | 61.10 | N1 pooled +1.16 [+0.74,+1.58] 통과 |
| Exp8B-CE seed 1 | 24c9a3fd | 3d4b2f60 | CE s1 | 55.28 | Connect 대기 |
| Exp8B-CE seed 2 | 8e5fa7f5 | — | CE s2 | 실행 안 됨 | |
| Exp8B-M75 seed 1 | 5989bd9f | 3d256344 | M75 s1 | 59.87 | s0 61.24 → 75%는 seed 취약 |
| Exp8B-M75 seed 2 | 05ad1dfc | — | M75 s2 | 실행 안 됨 | |
| Exp8C-noise0.5 | 0182bafb | 67b499b9 | teacher 입력 σ0.5 노이즈 (100%) | 62.22 (62.48) | 예측 61.21, FAIL(1.01). vs KD +2.42 |
| Exp8C-lowres112 | 2e1ceaca | 866b2f91 | 112px (24%) | 60.84 (60.96) | 예측 61.19 PASS. vs KD +0.90 |
| Exp8C-noise1.0 | 5d6095a2 | c97ada10 | σ1.0 (teacher 32.8%) | 60.83 (61.11) | 예측 59.04 FAIL → KL 모형 기각 |
| Exp8C-lowres96 | d64f4004 | — | 96px (18%) | 실행 안 됨 | 예측 60.62 |
| Exp8C-blur4 | 415d6362 | — | blur σ4 | 실행 안 됨 | 예측 60.52 |
| Exp8C-random60 | 35c7135b | — | random 60% (38%) | 실행 안 됨 | 예측 61.01 |
| Exp9-N05s1 | ab27e1f0 | c87f24fa | noise0.5 seed 1 | 61.86 | vs KD s1 +1.99 |
| Exp9-TH | 531e457c | 8a3baf87 | 전체 view, 전역 T=1.256(엔트로피 매칭) | 59.93 | = KD → softening 기각 |
| Exp9-N05K4 | e6d30383 | 23f1809d | noise0.5 4 draw 평균 (400%) | 61.90 | vs noise0.5 −0.48 n.s. (해석 변경 있음) |
| Exp10-T: Tiny-ImageNet teacher | 2f33e7ba | — | Tiny 200클래스 64px→224 | 실행 안 됨 | 디스크 99% → IN-100으로 대체 |
| Exp10-N025 | 2d96f62e | — | noise σ0.25 | 실행 안 됨 | |
| Exp10-N05s2 | a87ab3be | 63de7934 | noise0.5 seed 2, GPU 노이즈 | 62.34 | 3 seed noise−KD +2.21 [+1.75,+2.68] |
| Exp11-LR112N | 924eb41f | ee1fe2dc | 112px + noise0.5 (24%) | 60.77 | = lowres112, 노이즈 안 붙음 |
| Exp11-R50N | c74d9898 | 14633155 | random 50% + noise0.5 (48%) | 62.36 | vs M50 +1.39 [+0.63,+2.16] |
| Exp11-R50Ns1 | e8215891 | b66501e2 | R50N seed 1 | 62.25 | pooled vs M50 +1.20 [+0.64,+1.75] |
| Exp12-SYM | eddd187e | adb707b7 | student·teacher 같은 x+ε | 58.56 | < KD → 비대칭 필요 |
| Exp12-STU | a421e341 | e2e2c7de | student만 x+ε | 55.12 | < CE |
| Exp11-M50N | 94a47460 | — | 학생 선택 50% + noise0.5 | 실행 안 됨 | IN-100 후보였음 |
| Exp13-IN100-KD | 34719d2b | 6f014afe | IN-100 전체, 100ep, weak recipe, loop | last-3 62.44 (62.60) | 11-27 03:30 완료. 제목 "(Colab A100)"은 실제와 다름 |
| Exp13-IN100-CE | d7a0e8a6 | f53e6bbe | IN-100 CE 100ep | 취소 (epoch 32, 55.5%) | pilot에 GPU 양보, IN-100 게이트 미판정 |

노드 밖 실행(OpenResearch 실험 노드 아님): Loop 레포 worktree `~/loopkd-noise` 노이즈 pilot 31개(CUB-LT, Aircraft, 11-26 23:35 시작). 결과는 13.3과 다음 구간 문서.

---

## 20. 확인 못 한 것 / 불일치 / 기록 없음

- **불일치**
  - 재구성 결정 시각: 대화 21:17 KST vs 메모리 21:55.
  - 선행연구(2611.11598) 확인 시각: 대화 21:15 vs 메모리 21:40.
  - Exp8C 판정 시각: 문서 19:40 vs 대화 보고 21:11.
  - Exp7-M50 결과 시각: `gate_results.md` "~06:10" vs 대화 보고 07:20.
  - 디스크 남은 공간: 대화 4.4GB vs 메모리 4.6GB.
  - Exp5 KD − CE: last-3 2.29 vs 최종 예측 paired +2.36 (지표 차이).
  - IN-100 30ep KD − CE: +1.14(seed 0 last-5), +1.26(CE 2 seed 평균), "+1.3"(대화 여러 곳). 지표 차이.
  - IN-100 30ep MaskedKD − KD seed 0: 최종 +1.42, last-5 +1.16, epoch 16~30 평균 +1.41. 지표 차이.
  - Loop 옛 결과 표(12.1)와 사용자 기존 논문 숫자(12.2)의 CUB-LT/Waterbirds 선택 효과 숫자가 다름(+6.5/+6.2 vs +4.9/+4.6). (미확인)
  - Exp13 노드 제목 "(Colab A100)" vs 실제 loop 실행.
- **(미확인)**
  - Exp1-C0 seed 1의 마지막 5 epoch 평균(2 seed 평균에서 역산).
  - Xiao et al. 배경 논문의 arXiv id.
  - 1610.09650의 정확한 제목.
  - Loop 옛 결과 표 숫자의 원본 파일·줄(이 대화에서 Claude가 표에서 뽑았다고만 함).
- **기록 없음**
  - 사용자가 OpenResearch Connect를 누른 정확한 시각들.
  - 디스크 삭제 요청에 대한 사용자 답(이후 철회).
  - 연구실 측에 보낸 실제 답장 내용·발송 시각.
  - 사용자가 언급한 "구글에서 공개한 paper 오케스트라" 후속.
  - C7(비율 스케줄 random) 구현, logit-noise 대조군, 고정 노이즈 대조군, R50N seed 2, R75 seed 1, CIFAR 표준 CNN 벤치마크(R32x4→R8x4) — 제안만 있고 이 구간 실행 기록 없음.
  - IN-100 100 epoch 게이트(KD − CE ≥ 2pp) 판정 — CE 취소로 이 구간에선 불가.
