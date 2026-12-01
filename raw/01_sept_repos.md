# 01. 2026년 9월 레포 원자료 기록 (aim-lab-test-1/2/3, kshs-aimlab-benchmarks, HKD-with-MaskedKD, hkd-maskedkd)

> 작성 목적: 나중에 다른 에이전트가 재구성할 **원자료**. 다듬기보다 완전성·정확성 우선.
> 범위 변경(작성 중 지시): 실패만이 아니라 **모든 실험·설정·결과(긍정/부정/중립)·설계 결정·만든 도구/인프라·계획**을 기록.
>
> 표기 규칙
> - 숫자 옆 괄호는 출처(파일 경로는 각 레포 루트 기준, 커밋은 짧은 해시).
> - **[실패]**, **[긍정]**, **[중립]**, **[버그/인프라]**, **[미완]** 태그 사용.
> - 레포가 직접 쓴 이유는 "레포 기록:"으로, 내가 추론한 것은 **(추정)**으로 표시.
> - 커밋 시각은 KST(+0900). 서버 export 폴더명(`reports/2026MMDD_HHMMSS_*`)은 aim-lab-test-2에서는 **UTC**(예: `20260923_035027` = 09-23 12:50 KST 커밋 5b184ff와 일치), aim-lab-test-1의 `reports/setup/<run_id>`는 KST.
> - 서버: `kebap-server`, NVIDIA RTX A5000 24GB(24564 MiB), driver 595.84, CPU Intel Xeon Gold 5218R 40 logical, RAM 125 GiB (aim-lab-test-1 `reports/setup/20260920_214256_4099535/01.log`; aim-lab-test-2 deletion tar `parallel_plan.json`). 사용자 경로 `/home/kebap/Desktop/workspace/34/...`.
> - "MaskedKD" = student 마지막 블록 CLS→patch attention(head 평균) top-K 패치만 teacher에 입력. 코드명 `student`.

## 0. 시간순 개요

| 순서 | 레포 | 기간(첫~마지막 커밋, KST) | 한 줄 요약 |
|---|---|---|---|
| 1 | aim-lab-test-1 | 2026-09-20 21:22 ~ 09-21 20:37 (15 commits) | Waterbirds, scratch DeiT-Tiny student. WGA ≈ 19–21%로 바닥(floor). FG rescue가 teacher 신호는 개선했으나 student WGA 개선은 3 seed에서 불확실 |
| 2 | aim-lab-test-2 (main) | 2026-09-22 02:17 ~ 09-24 11:04 (33 commits) | COCO 10-class single-label 서브셋, 7방법×2초기화×3seed=42 student. 방법 간 차이 전부 노이즈 수준. 후속 anneal/switch/adaptive 파일럿 |
| 2b | aim-lab-test-2 브랜치 `codex/random-low-sweep`, `codex/teacher-base-pilot`, `codex/deletion-server` | 2026-09-24 11:33 ~ 09-27 04:19 | adaptive Random→Low 재현 실패(seed1/2), DeiT-Base teacher 파일럿, DINO selector 파일럿, "audited deletion" 방법(매우 느림, 서버에서 중단) |
| 3 | aim-lab-test-3 | 2026-09-26 23:03 (1 commit) | token-budget(98/49/25) 실험 코드 + 후속 설계 문서. **결과 없음** |
| 4 | kshs-aimlab-benchmarks | 2026-09-27 00:48 ~ 14:55 (main 39 commits) + 브랜치 `codex/maskedkd-reference-runs` | 공유 벤치마크 저장소. COCO 서브셋 재정의, ImageNet-init MaskedKD 기준 결과(COCO/Waterbirds 3 seed) 공개 |
| 5 | HKD-with-MaskedKD | 2026-09-29 15:17 ~ 16:17 (3 commits, public) | DeiT-B → 보조 CNN → 학생 CNN HKD + teacher masking 파일럿 코드. **결과 없음** |
| 6 | hkd-maskedkd | 2026-09-29 15:17 ~ 16:04 (2 commits, private) | 위와 동일 코드의 중복 레포(README clone URL만 다름). **결과 없음** |

참고: scratchpad/repos에는 다른 에이전트가 받아 둔 aim-lab-test-4/5/6/777, Efficient-KD-for-Vision, paper도 있으나 **이 문서 범위 밖**. aim-lab-test-4의 첫 커밋 시각(09-22 02:17)이 aim-lab-test-2와 같아 test-2의 연장/포크로 보임(추정, 미확인).

---

## 1. aim-lab-test-1 — Waterbirds MaskedKD bottleneck 실험

### 1.1 기본 정보
- 기간: 2026-09-20 21:22 (d777cf7 "feat: add Waterbirds MaskedKD experiments") ~ 2026-09-21 20:37 (4570a7c "chore: add experiment results"). GitHub 생성 2026-09-20T12:21Z, public.
- 브랜치: main만.
- 목적/가설 (README.md 1–5행): "Student-guided masking이 teacher의 foreground 관측을 제한하는지 검증". 동일 98 patch budget에서 foreground rescue vs random rescue 비교. "새 selector나 loss를 제안하지 않습니다."
- 가설 구조(CONCLUSIONS.md 해석): student top-98 선택이 배경을 고르고 전경(새)을 놓치면 → teacher 신호 손상 → student 학습 병목. 전경을 되살리면(rescue) teacher 신호·student WGA가 좋아지는가.

### 1.2 설정 (README.md "실험 조건과 고정 규칙", configs/pilot.json)
- 데이터: Waterbirds `waterbird_complete95_forest2water2` + CUB segmentation(전경 마스크). split train 4,795 / val 1,199 / test 5,794 (명목). group_id = 2*y+place.
- 훈련 그룹 수: landbird/land 3,498, landbird/water 184, **waterbird/land 56**, waterbird/water 1,057 (experiment_results/20260920_waterbirds_seed0_scratch/CONCLUSIONS.md).
- Teacher: ImageNet pretrained DeiT-Small, 2-class head fine-tune 30 epochs, lr 5e-5.
- Student: DeiT-Tiny **scratch 초기화**(공식 MaskedKD 기본과 일치한다고 README에 기록), 100 epochs.
- 입력 224, patch 16, student 196 patch + CLS, masked teacher 98 patch + CLS.
- AdamW wd 0.05, lr 5e-4 × 유효배치/512 = **1.25e-4**(README 표), 5-epoch warmup + cosine, min lr 1e-6, label smoothing 0.1, KD alpha 0.5, T=1, KL(teacher||student)×T², drop_path 0.1, grad clip 1.0, AMP.
- batch 32 × accumulation 4 = 유효 128, num_workers 4, threads 4.
- 증강: paired random resized crop(scale 0.7–1.0) + hflip. Mixup/CutMix/RandErasing/RandAugment/repeated aug 제외.
- 평가: resize 256 → center crop 224. 지표: 그룹별 acc, WGA(주 지표), raw avg, train-group-weighted avg. 체크포인트: validation WGA 최대(동률 시 이른 epoch).
- 방법 8개: `ce`, `full`, `random`, `student`(MaskedKD), `foreground_rescue_5/10/20`, `random_rescue_10`(FG rescue와 같은 실제 교체 수로 무작위 교체 = matched).
- Probe: validation 그룹당 50장 = 200장 고정, 매 epoch attention/top-k/logits 저장; epoch 0,5,10,20,40,60,80,100에 counterfactual teacher(full/student/random/FG rescue/matched random rescue).
- 공식 MaskedKD 커밋 `96d052da...` 기준 PyTorch-only adaptation, parity test 포함 (README "공식 MaskedKD와의 관계").
- GPU: RTX A5000 1장, 순차 실행.

### 1.3 만든 도구/인프라 (전체 작업 기록)
- `setup.sh` / `scripts/setup_server.sh`: uv 기반 Python 3.11 venv, 사양확인→설치→CUDA 확인→pytest→CUDA smoke→실제 DeiT VRAM 측정→데이터 검사→(옵션) 학습→export. 단계별 PASSED/FAILED/REUSED 보고서 `reports/setup/<run_id>/`, 캐시 fingerprint, `--push-report`로 자동 commit/push.
- `waterbirds_kd/` 패키지: data, masking(rescue 규칙), probe, analysis(그림 7종 + rescue 그림), metrics, preflight, benchmark, synthetic, train(원자적 체크포인트·resume).
- `scripts/export_results.py`: 결과 CSV/PNG/history/manifest SHA256/disk_usage를 `reports/experiments/<시각>/`로 모아 push.
- 테스트: VALIDATION.md 기준 **47개 통과**(macOS CPU, 2026-09-20). upstream parity, rescue 예산, KL 방향, resume 동일성, CUDA device 회귀 5개, setup 스크립트 18개 등.
- VALIDATION.md: 합성 데이터 8조건 전체 학습 성공, 공식 DeiT-Tiny/Small 가중치 로딩 확인. "수행하지 않은 검증: A5000/CUDA/AMP 실측, 실제 Waterbirds 학습 성능 …".

### 1.4 서버 셋업 시도 이력 (버그/인프라)
| run_id (KST) | 커밋 | 결과 | 실패 단계/원인 (출처) |
|---|---|---|---|
| 20260920_212556_4035547 | d777cf7 | **FAILED** | CUDA smoke: `ValueError: Expected a torch.device with a specified index or an integer, but got:cuda` — `torch.cuda.set_device("cuda")` (reports/setup/20260920_212556_4035547/05.log) |
| — | 10a8358 "fix: resolve CUDA device index before selection" | 수정 | 번호 없는 `cuda`를 현재 장치 번호로 변환 (VALIDATION.md) |
| 20260920_214256_4099535 | 752294d | **FAILED** | 실제 데이터 검사: `FileNotFoundError: data/waterbird_complete95_forest2water2/metadata.csv` (데이터 미다운로드) (08.log). 이 회차에서 CUDA smoke PASSED, 실제 DeiT VRAM 측정 PASSED: peak_allocated 1.91 / 1.12 / 1.04 GiB (07.log) |
| 20260920_220102_4175560 | b93f649 | PASSED | `--download-data`로 데이터 준비 성공 |
| 20260920_220652_3875 | b93f649 | PASSED | `--train`: 전체 학습·분석·export 성공. 기록 시각 2026-09-20T19:16:41Z = 09-21 04:16 KST → seed 0 전체(teacher+8 student+분석) 약 6시간 10분 (추정: run_id 시작 22:06 KST 기준) |
- CUB segmentation 다운로드는 로컬에서 HTTP 403 (README.md 153행, VALIDATION.md 44행) → archive 직접 입력 경로 제공.
- GitHub 웹 업로드로 분석 압축 분할 파일(`analysis_upload.part-00/01`, 약 29MB)과 setup tar를 올렸다가(5ed45bc, cc10d6e, 1be6fc4) 3af3224 "chore: remove upload archives"로 삭제. (서버에서 push가 바로 안 됐던 흔적 — 추정)
- 체크포인트(.pt)는 export에 포함되지 않음 → 레포에 가중치 없음 (experiment_results/.../checkpoints/README.md).
- 디스크: uv cache 59.14 GiB, 전체 unique 64.37 GiB (reports/experiments/20260921_113737_379182/disk_usage.json).
- 3 seed export 크기 154.27 MiB (같은 폴더 README.md).

### 1.5 결과 — seed 0 (experiment_results/20260920_waterbirds_seed0_scratch/tables/final_metrics_with_wilson_ci.csv, CONCLUSIONS.md)
| 방법 | best epoch | Test acc | Test WGA | WGA Wilson 95% | student 대비 WGA |
|---|---:|---:|---:|---|---:|
| teacher | 11 | 88.80% | 77.38% (worst=landbird_water 1745/2255) | 75.61–79.06 | — |
| foreground_rescue_5 | 42 | 60.86% | 21.65% (139/642) | 18.64–25.00 | +1.25%p |
| foreground_rescue_20 | 61 | 58.75% | 20.72% (133/642) | 17.76–24.02 | +0.31%p |
| foreground_rescue_10 | 78 | 60.42% | 20.40% (131/642) | 17.47–23.69 | 0.00 |
| student (MaskedKD) | 28 | 57.80% | 20.40% (131/642) | 17.47–23.69 | 기준 |
| random | 31 | 58.65% | 19.94% (128/642) | 17.03–23.20 | −0.47%p |
| ce | 56 | 59.87% | 19.00% (122/642) | 16.16–22.22 | −1.40%p |
| full | 3 | 55.07% | 19.00% (122/642) | 16.16–22.22 | −1.40%p |
| random_rescue_10 | 50 | 59.29% | 19.00% (122/642) | 16.16–22.22 | −1.40%p |

- 모든 student의 최악 그룹 = waterbird_land.
- Baseline 4개 그룹별(CONCLUSIONS.md): CE avg 59.87 / LL 93.66 / LW 29.58 / WL 19.00 / WW 88.47; Full KD 55.07/89.62/22.84/19.00/83.02; Random 58.65/93.35/26.12/19.94/89.72; MaskedKD 57.80/93.30/23.59/20.40/90.65.
- train-weighted acc student ≈ 0.892, teacher 0.976 (final_metrics_with_wilson_ci.csv).
- Epoch 검토: best epoch 3–78, epoch 100이 best인 조건 없음 (CONCLUSIONS.md).

#### Teacher-signal probe (seed 0, epoch 100 attention, correction opportunity 65장 = full teacher 정답 & student 오답) (tables/probe_paired_tests.csv, probe_correction_opportunity_summary.csv)
| 비교 | teacher 정답률 차 | McNemar p | GT prob 차 | Wilcoxon p | KL 차 | Wilcoxon p |
|---|---:|---:|---:|---:|---:|---:|
| FG5 − random5 | +3.08%p | 0.625 | +0.0306 | 0.0676 | −0.0584 | 0.1752 |
| FG10 − random10 | +7.69%p | 0.0625 | +0.0754 | 4.7e-05 | −0.1197 | 0.0049 |
| FG20 − random20 | +9.23%p | 0.0313 | +0.0823 | 7.8e-05 | −0.1108 | 0.0667 |
- correction subset teacher 정답률: student mask 0.831, FG10 0.969, FG20 0.985, random_rescue 0.892.
- Bonferroni(3 dose) 후 correctness p=0.0313→0.094 탈락, FG10/20 GT prob 개선은 유지 (CONCLUSIONS.md).
- **[긍정]** "Foreground rescue가 student가 틀린 사례에서 teacher supervision을 개선한다는 증거는 확인" (CONCLUSIONS.md 핵심 결론).
- **[실패]** "한 개 seed의 최종 test WGA만으로는 foreground rescue가 student의 최종 성능을 유의하게 향상시켰다고 결론 내릴 수 없습니다." 8장 차이(131 vs 139), Wilson 구간 크게 겹침.

### 1.6 결과 — 3 seeds (reports/experiments/20260921_113737_379182/summary/results_per_seed.csv; 평균/SD는 내가 계산)
| 방법 | WGA seed0 / 1 / 2 | WGA 평균 ± SD | Acc 평균 |
|---|---|---|---:|
| teacher | 77.38 / 79.75 / 79.60 | 78.91 ± 1.32 | 90.89 |
| student (MaskedKD) | 20.40 / 16.04 / 20.56 | **19.00 ± 2.56** | 59.18 |
| ce | 19.00 / 17.13 / 22.27 | 19.47 ± 2.60 | 59.40 |
| full | 19.00 / 22.59 / 20.40 | 20.66 ± 1.81 | 58.03 |
| random | 19.94 / 19.16 / 18.85 | 19.31 ± 0.56 | 59.24 |
| foreground_rescue_5 | 21.65 / 20.87 / 19.94 | 20.82 ± 0.86 | 59.22 |
| foreground_rescue_10 | 20.40 / 21.03 / 20.72 | 20.72 ± 0.31 | 59.37 |
| foreground_rescue_20 | 20.72 / 23.21 / 20.25 | 21.39 ± 1.59 | 59.11 |
| random_rescue_10 | 19.00 / 21.18 / 18.54 | 19.57 ± 1.41 | 58.15 |
- paired WGA − student (summary/paired_wga_differences.csv): ce +0.47 (SD 1.65), full +1.66 (4.27), random +0.31 (2.51), FG5 +1.82 (2.77), FG10 +1.71 (2.83), FG20 +2.39 (4.15), random_rescue_10 +0.57 (3.97) %p.
- **[중립/실패]** MaskedKD(student) 평균 WGA 19.00%는 8개 student 중 최하위. Full KD(20.66)·CE(19.47)보다 낮음. FG rescue 평균 +1.7~2.4%p이나 SD가 더 큼.
- aim-lab-test-3 설계 문서가 이 결과를 재집계: "Random rescue−MaskedKD의 seed별 차이는 −1.40, +5.14, −2.02%p다. 평균 상승을 안정적인 개선으로 해석하기 어렵다."
- 3-seed 결과에 대한 별도 결론 문서는 aim-lab-test-1 안에 **없음**(CONCLUSIONS.md는 seed 0만). 3-seed export(4570a7c)는 해석 없이 올라감.

#### 3-seed probe 추가 관찰 (seed_*/student/analysis/teacher_rescue_final.csv; 200 probe 전체, epoch 100)
| seed | teacher 정답률: student mask | random mask | FG10 | FG20 | random_rescue_10 | KL student mask / random mask |
|---|---:|---:|---:|---:|---:|---|
| 0 | 0.835 | 0.900 | 0.895 | 0.925 | 0.855 | 0.114 / 0.050 |
| 1 | 0.810 | 0.795 | 0.875 | 0.895 | 0.815 | 0.225 / 0.161 |
| 2 | 0.790 | 0.835 | 0.880 | 0.890 | 0.790 | 0.266 / 0.147 |
- **[중립, 중요]** 학습 끝(epoch 100)에서도 student top-98 마스크의 teacher KL이 random 98 마스크보다 3 seed 모두 큼 → scratch student의 attention 선택이 random보다 teacher에 덜 유익. (데이터 직접 확인, 해석은 추정)
- Attention 관측 (seed_*/student/analysis/attention_overall.csv): FG 면적비 약 0.22–0.23, student 선택 중 FG 비율 epoch0→100: seed0 0.234→0.240, seed1 0.191→0.246, seed2 0.214→0.212. FG missing ratio epoch100: 0.460 / 0.447 / 0.522. 즉 **scratch student attention은 100 epoch 동안 전경 쪽으로 거의 이동하지 않고 선택 비율이 면적비 수준**(random 수준)에 머묾. (수치 직접, 해석 추정)

### 1.7 실패와 레포가 적은 이유
- **[실패] 절대 성능 바닥(floor effect)**: student WGA ≈ 19–21%, teacher 77–80%. 레포 기록: "절대 WGA가 낮은 주된 원인은 epoch 부족보다는 Waterbirds의 심한 그룹 불균형과 scratch DeiT-Tiny의 표현 학습 한계로 판단" (CONCLUSIONS.md). waterbird/land 훈련 이미지 56장.
- **[실패] teacher 신호 개선 → student 성능 미전이**: "foreground rescue가 teacher 신호를 더 유용하게 만든다는 근거는 있으나 최종 WGA 개선과는 아직 연결되지 않았습니다." (CONCLUSIONS.md)
- **[실패] MaskedKD 자체가 CE 대비 우위 없음**: "student-guided masking이 average accuracy를 개선하지 않았고 WGA에서는 아주 작은 증가만" (seed0), 3 seed 평균에선 최하위.
- 해석상 제한(CONCLUSIONS.md): 1 seed, per-image test prediction 미저장으로 paired test 불가, probe는 epoch100 attention인데 성능은 best ckpt, teacher/student 크기와 사전학습 여부가 동시에 다름(분리 불가), group-balanced sampler/DRO 없음.
- **[설정 실수 성격(추정)]** teacher는 ImageNet pretrained, student는 scratch → 비교 자체가 불공정한 바닥 조건. 레포도 "student_init: imagenet" 별도 실험을 다음 단계로 제안.
- **[설정 실수 성격(추정)]** per-image test 예측을 저장하지 않아 paired 유의성 검정을 원천적으로 못 함 (레포 기록 제한 2번).

### 1.8 다음 레포로 넘어간 이유
- CONCLUSIONS.md "다음 실험": (1) student/FG10/random_rescue_10만 seed 1,2 반복 → 실제로는 8조건 전부 3 seed 실행; (2) floor effect 해결 위해 `student_init: imagenet` seed0 pilot; (3) best ckpt probe + per-image test 예측 저장.
- aim-lab-test-2 README: "Waterbirds 실험 1과 별도 저장소", 검증 질문을 "일반 자연 이미지에서도…"로 확장. 즉 Waterbirds의 spurious-correlation/불균형 문제를 피해 자연 이미지(COCO)로 이동하고, scratch/ImageNet 초기화를 둘 다 넣음(추정: 위 제안 (2)·(3)을 반영).
- **[미완]** aim-lab-test-1 안에서는 ImageNet-init student Waterbirds pilot 미실행(나중에 kshs-aimlab-benchmarks에서 MaskedKD만 실행됨, §4).

---

## 2. aim-lab-test-2 — COCO 자연 이미지 실험 2 (main)

### 2.1 기본 정보
- 기간(main): 2026-09-22 02:17 (51f8fcc) ~ 2026-09-24 11:04 (8ebf7af "test"). GitHub 생성 2026-09-21T16:36Z, public.
- 검증 질문 (README.md): "일반 자연 이미지에서도 student가 선택한 teacher 입력의 정보 제한이 학습 후반까지 남는가? 선택을 바꾸면 teacher 출력뿐 아니라 student 오류 교정·학습 속도·최종 분류 성능도 좋아지는가?"
- 설계 문서 docs/EXPERIMENT_2.md (2026-09-22): "'Teacher가 덜 정확하면 증류가 나쁘다'를 전제로 삼지 않는다." 논문 §5.1의 curriculum 해석, Fig.5, Table5(DINO+random)를 이미 다룬다고 명시 → "초기 잘못된 선택의 발견 또는 random 추가만으로 새로운 가설이 입증되지는 않는다."
- 가설 판단 규칙(EXPERIMENT_2.md §6): 선택률 개선 + teacher 손상 회복 + student 오류 교정 가속 + val/test 개선이 반복되면 "정보 제한이 학습 병목" 가설 지지. 실패도 보고.

### 2.2 설정
- 데이터: COCO 2017 instances에서 **이미지의 모든 주석 category가 한 종류**인 이미지(같은 클래스 여러 객체 허용, mask는 합집합). 10 classes: giraffe, airplane, clock, zebra, train, bird, elephant, toilet, cow, bear. 후보 train2017 12,370 / val2017 533 (EXPERIMENT_2.md).
- split: train 600/class = 6,000, val 100/class = 1,000, probe = val 중 20/class = 200 (모든 seed 동일), test = val2017 QC 후 **533장**. split seed 20260922. QC: decode, decoded RGB SHA256 + dHash ≤4 중복 제거 → 후보 12,903 중 중복 24개 제거, invalid 0 (reports/20260923_035027_040693/dataset_quality_report.json). 총 7,533 이미지 (dataset_manifest.json).
- 전처리: 전체 이미지 224×224 resize, 학습 시 hflip만(random crop 안 씀 — crop으로 객체 소실 방지), ImageNet normalization.
- Teacher: ImageNet pretrained DeiT-S (10-way head 21,669,514 params) → 30 epoch fine-tune, val macro best freeze, seed별 1개(3개).
- Student: DeiT-Tiny (5,526,346 params), scratch와 ImageNet-pretrained 별도, 100 epochs.
- 7방법: ce, full, random, student(MaskedKD), random_rescue_10(top-98 중 무작위 10 제거 + 밖 무작위 10 추가), foreground_rescue_10(GT 사용 oracle, 최대 10 교체), low_score_rescue_10(top-98 중 attention 최하위 10 제거 + 밖 무작위 10).
- 총 7×2×3 = student 42개 + teacher 3개.
- 학습: AdamW wd .05, label smoothing .1, drop-path .1, grad clip 1, AMP, micro32×acc4=128, scratch peak lr 5e-4, pretrained/teacher 5e-5, warmup 5 + cosine floor 1e-6. **이전 코드의 batch 기반 lr scaling 제거**(README 마지막 문단 — aim-lab-test-1은 1.25e-4로 scaling했음). KD = .5 CE + .5 KL(T_masked||S), T=1.
- 주 지표: test macro accuracy. Primary contrast: Low10 vs MaskedKD. best(val macro) / last100 둘 다 보고.
- 분석 지표: teacher KL(T_full||T_actual), BSR/FMR(교체 전/후), 오류 교정(epoch0 교정 기회 집합 고정, 3 epoch 연속 정답), 학습 속도(val macro 80% 3 epoch 연속 첫 시점).
- GPU: A5000, 7개 병렬.

### 2.3 만든 도구/인프라 (전체 작업 기록)
- `coco_kd/` 패키지: prepare(COCO 다운로드·QC·고정 split), data, masking, models(공식 MaskedKD torch-only adaptation, parity 테스트), train(재개·원자적 저장), probe(매 epoch 200장 + counterfactual 6 mask × 5 repeat at 0/10/25/50/75/100), analysis, interim(학습 중 중간 보고서), export, benchmark(1~7 병렬 실측, 권장 jobs 계산), system, anneal, adaptive.
- `setup.sh` 서브커맨드: check / prepare / benchmark / pilot / run [--jobs auto] / evaluate / export --push / anneal / anneal-export / adaptive / adaptive-evaluate.
- 저장 정책 축소(7f59d06): student epoch50/best/final, teacher best/final, MaskedKD만 epoch50 full resume 상태 → 완료 시 약 3.8GB.
- 테스트 25개 통과(VALIDATION.md, 2026-09-22 macOS CPU). "Not yet validated on the server: CUDA… real COCO … convergence".
- 그림 스크립트: `scripts/plot_attention_maps.py`(probe 고정 이미지, ID 오름차순 — 결과로 고르지 않음), `scripts/plot_test_attention.py`(test 예시), summarize_* 스크립트.
- 결과 export: reports/20260923_035027_040693(본 실험), 20260923_092556_192697(anneal), 20260923_152152_732466(switch grid; 본 실험 포함 재export), 20260924_013417_876331(adaptive100 quick), interim 2개, attention_maps 갤러리, test_attention 예시 PNG 2장.

### 2.4 벤치마크 / 인프라 이슈
- 벤치마크 (reports/benchmark/latest.json = reports/20260923_035027_040693/benchmark.json; 커밋 0d6f4d4/a0c7e4f "data: add A5000 benchmark"):
  - 단독 실행 처리량 (img/s): teacher 151.7, ce 152.6, full 152.1, random 154.4, student 154.3, random_rescue_10 154.8, FG10 157.7, low10 153.0. epoch당 학습 시간 ≈ 38–39.5 s로 **방법 간 동일**.
  - **[중립/중요] teacher 98 패치 마스킹이 wall-clock을 전혀 줄이지 않음**(full 152.1 vs student 154.3 img/s). 레포에 원인 기록 없음. (추정: DeiT-S/Tiny 규모에서 데이터 로딩·student forward/backward·I/O가 병목이라 teacher 토큰 절감이 묻힘)
  - 병렬: 2 jobs 152.2/150.6, 4 jobs 139.5–151.4, 7 jobs 122.5–144.6 img/s/process. 권장 7 jobs. serial 예상 74.28h. peak reserved: teacher 2.11 GiB, student ≈1.2 GiB. 7 jobs 필요 여유 16.78 GiB, 측정 시 여유 18.52 GiB.
  - aim-lab-test-3 설계 문서: "짧은 benchmark는 전체42 student+3 teacher를 약13.2시간으로 투영"; 실제 MaskedKD seed0 scratch train 약 2.60h, probe 포함 약 3.07h.
- **[버그/인프라] DataLoader 중첩 multiprocessing 중단**: 65e55be "fix: avoid nested dataloader workers" — 벤치마크 worker(spawn 프로세스) 안에서 DataLoader worker를 또 만들면 "unstable under multi-job CUDA runs and multiply shared memory use" (coco_kd/benchmark.py 주석). 이후 병렬 실행은 모두 `num_workers=0`. 이후 문서들에 "DataLoader workers are fixed to zero per job to avoid the earlier multiprocessing abort" (docs/SWITCH_GRID.md).
- **[버그/인프라]** 3e64f6b "fix: cache pretrained weights before parallel run" — 병렬 시작 전에 사전학습 가중치 캐시(동시 다운로드 문제 회피, 추정).
- **[버그]** c48f5c2 "fix(kd): read legacy baseline mask history" — plot_test_attention이 옛 history 형식을 못 읽던 문제.
- 학습 진행: interim 20260922_155934(UTC, =09-23 00:59 KST) 시점 student 18/42 완료(complete 21 incl. teacher, incomplete 7, not_started 17); interim 20260923_033033(=09-23 12:30 KST) 42/42 완료 (reports/interim/*/progress.json). 즉 본 실험 약 22시간 (추정: 09-22 14:47 KST 3e64f6b 이후 시작 가정).
- 서버 push가 `fetch first`로 거절될 수 있다는 운영 메모(docs/RANDOM_ANNEAL.md).

### 2.5 결과 — 본 실험 42 student (reports/20260923_035027_040693/analysis/test_results.csv; 평균±SD는 내가 계산, macro)
Teacher test (seed_*/teacher/test_metrics.json): seed0 best acc 98.31 / macro 98.11 (ep22), seed1 98.69/98.56 (ep11), seed2 98.31/98.19 (ep17). n=533.

| 초기화 | ckpt | ce | full | random | student | random_rescue_10 | FG10 | low10 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| ImageNet | best | 96.85±0.14 | 96.63±0.40 | 96.92±0.65 | 96.92±0.71 | 96.70±1.14 | 96.68±0.25 | 96.75±0.37 |
| ImageNet | last | **97.05**±0.68 | 96.93±0.25 | 97.20±0.47 | 96.80±0.39 | 96.71±0.46 | 96.79±0.49 | **97.30**±0.40 |
| scratch | best | 57.76±1.38 | 58.40±2.63 | 59.65±0.40 | 59.82±1.28 | 59.17±0.79 | 59.88±0.63 | 59.44±1.05 |
| scratch | last | 59.69±0.61 | 59.03±2.61 | 59.72±0.32 | 59.95±0.79 | **60.77**±0.91 | 59.51±0.31 | 58.80±0.77 |

- paired seed 차 (analysis/paired_seed_differences.csv, 방법 − student, macro, 95% t 구간, "n=3 insufficient for strong claims"):
  - ImageNet last: random +0.40 [0.03, 0.77]; low10 +0.50 [−0.36, 1.36]; ce +0.25 [−1.21, 1.71].
  - scratch last: random_rescue_10 +0.81 [−0.007, 1.63] (seed별 +0.66, +0.59, +1.19); low10 −1.15 [−3.79, 1.48]; FG10 −0.44.
  - scratch best: ce −2.06 [−8.52, 4.41].
- **[실패] Primary contrast(Low10 vs MaskedKD)**: ImageNet last +0.50%p(구간 0 포함), scratch last −1.15%p. 방향조차 초기화마다 반대.
- **[실패]** 모든 방법 간 차이가 ±1%p 이내, seed SD와 비슷. ImageNet에서 CE-only(97.05)가 MaskedKD(96.80)보다 높음(설계 문서 지적: "새로운 KD 방법의 실용성은 CE와도 비교한다").
- **[중립]** best vs last 결론 불일치: "validation-best 기준에서는 같은 우위를 보이지 않는다. Best와 last 가운데 결과가 좋은 쪽을 사후 선택하지 않는다." (aim-lab-test-3 설계 문서 §1)
- Scratch 일반화 간극: seed0 scratch student epoch100 train acc 0.994, val 0.607 (seed_0/scratch/student/history.json). 설계 문서: "단순히 epoch가 부족한 모습보다는 큰 일반화 간극".

#### Probe / 메커니즘 (analysis/probe_curves.csv, counterfactual.csv; 3 seed 평균, 내가 집계)
- MaskedKD student raw 선택 (epoch 0 → 100):
  - ImageNet: BG ratio 0.706→0.715, FG missing 0.082→0.102, BG excess vs area −0.119→−0.110, teacher masked 정답 0.965→0.960 (full 0.978), KL 0.031→0.055.
  - scratch: BG 0.830→0.816, **FG missing 0.515→0.465, BG excess vs area +0.005→−0.008(≈0 = 면적비 수준, random과 동급)**, teacher masked 정답 0.882→0.902, KL 0.275→0.211.
- epoch100 학습 방법별 teacher 실제 입력 (probe_curves): scratch student 0.902 / random 0.952 / random_rescue_10 0.920 / low10 0.917 / FG10 0.945; ImageNet student 0.960 / random 0.952 / FG10 0.960.
- 같은 checkpoint(MaskedKD epoch100)에 mask만 바꾼 counterfactual: scratch top98 teacher 정답 0.902, KL 0.211 vs FG rescue 0.944/0.095, random 98 0.947/0.092, random_matched 0.912/0.177, low10 0.919/0.176; ImageNet top98 0.960 vs FG 0.962, random 0.947.
- aim-lab-test-3 설계 문서 재집계(seed3, random 5회 평균): scratch top98 teacher acc 90.17%, FG rescue 94.43%, top98 FG 누락률 46.50% → FG rescue 16.08%; ImageNet 96.00 / 96.20 / 10.23% / 3.36%; random-matched 대비에도 scratch 91.17→94.43.
- **[실패, 핵심]** "고정 checkpoint에서 FG를 보여주면 teacher 신호는 좋아지지만, FG rescue로 학습한 student의 last100 macro는 scratch 59.51%(MaskedKD 59.95%), ImageNet 96.79%(96.80%)" → "'foreground를 더 보여주면 teacher 신호가 좋아지고, 그래서 student도 크게 좋아질 것'이라는 전체 설명은 현재 결과로 충분히 뒷받침되지 않는다." (aim-lab-test-3/MaskedKD_후속실험_설계.md)
- 오류 교정 (analysis/error_correction.csv): ImageNet 모든 방법 교정 기회 185/186/166 중 epoch25까지 ≈99.3–99.5% 교정(천장). scratch end 교정률 0.748(student) ~ 0.783(full), 방법 간 차이 미미.
- **[실패: 지표 설계]** 학습 속도 지표(val macro 80% 3연속, analysis/convergence.csv): ImageNet 전 방법 epoch 2에 도달, scratch 전 방법 미도달 → **변별력 0**. (추정: 임계값을 pilot 전에 고정했는데 두 초기화의 성능대가 80%를 사이에 두고 갈려 버림)
- 레포 해석(설계 문서 "현재 해석"): ImageNet은 mask 간 의미 정보가 중복돼 개선 여지 작음; scratch는 teacher 손상은 실재하나 student 일반화로 전환되는 단계가 제약; "Logit KD는 teacher가 본 patch 위치를 직접 정답으로 주지 않는다… 동일 student 상태에서 teacher 출력 확률이 같으면 mask가 달라도 KD의 logit gradient는 같다"; "10/98 교체는 기존 teacher 입력 약90%를 유지".

### 2.6 후속 파일럿 (main 브랜치)

#### (a) Random 10→0 anneal vs MaskedKD — seed 0, 두 초기화 (docs/RANDOM_ANNEAL.md, reports/20260923_092556_192697/analysis/comparison.md; 커밋 3f2dbe6, 7234988)
- 일정: epoch 1–20 교체 10개, 21–79 선형 감소, 80–100 교체 0(=MaskedKD). teacher 재사용. 출력 `outputs/random_anneal`.
| Init | Method | best ep | Val best | Val last | Test best | Test last |
|---|---|---:|---:|---:|---:|---:|
| imagenet | MaskedKD | 10 | 96.900 | 96.400 | 97.318 | 96.360 |
| imagenet | Random 10→0 | 76 | 97.300 | 97.000 | 96.850 | 96.201 |
| scratch | MaskedKD | 35 | 62.000 | 60.700 | 58.563 | 59.066 |
| scratch | Random 10→0 | 72 | 62.700 | 61.600 | 59.316 | 59.303 |
- **[중립]** 1 seed, 차이 ±0.5%p 이내. 문서: "이 비교만으로 점진 감소가 Random 10 유지보다 낫다고 결론 낼 수는 없다." test는 이미 본 test(탐색적).

#### (b) Full/Random → MaskedKD switch grid — seed 0 scratch (docs/FULL_TO_MASKED_PILOT.md, RANDOM_TO_MASKED_PILOT.md, SWITCH_GRID.md; reports/20260923_152152_732466/analysis/switch_grid_seed_0_scratch.md; 커밋 7bcc6a0, c37c1d1, c4d0d3b, b1145e5)
| Method | best ep | Val best | Val last | Test best | Test last | Δlast vs MaskedKD |
|---|---:|---:|---:|---:|---:|---:|
| student | 35 | 62.00 | 60.70 | 58.56 | 59.07 | +0.00 |
| random | 74 | 60.60 | 59.40 | 60.11 | 59.73 | +0.66 |
| full | 51 | 60.40 | 58.90 | 57.86 | 57.73 | −1.33 |
| random_to_student_20 | 89 | 61.40 | 61.20 | 58.10 | 58.83 | −0.24 |
| random_to_student_50 | 93 | 61.30 | 60.90 | 60.45 | 59.93 | +0.87 |
| full_to_student_20 | 76 | 60.70 | 59.80 | 59.10 | 59.36 | +0.29 |
| full_to_student_50 | 98 | 61.70 | 61.50 | 59.66 | 59.21 | +0.14 |
- Prefix 검증: 4 run 모두 전환 시점 val이 기존 unswitched run과 정확히 일치(+0.00) **[긍정: 재현성/결정론 확인]**.
- **[중립/실패]** 모든 Δ가 ±1.3%p 이내 1 seed. "exploratory single-seed comparison on a previously inspected test set."
- **[미완]** `random_to_student_10`, `random_rescue_to_student_20` (RANDOM_TO_MASKED_PILOT.md): 결과 export 없음 → 실행 기록 없음. SWITCH_GRID.md가 "not among these four jobs"라고 명시.

#### (c) Adaptive 100-epoch quick (reliability-gated Random10→Low10 / →MaskedKD), seed 0 (docs/ADAPTIVE_100_QUICK.md, reports/20260924_013417_876331/analysis/quick_comparison.csv, gate_history.csv; 커밋 62b1e7e, 06a8e55, 278d435)
- 규칙: Random10으로 시작, 10 epoch마다 200 probe에서 후보 mask와 비교(같은 incoming 10). KL↓, GT logp↑, flip 비증가면 favorable. epoch 30 이후 2연속 favorable이면 다음 epoch부터 영구 전환. 학습 batch당 teacher forward 1회 유지.
| init | method | last macro | 전환 epoch | Δ vs MaskedKD | Δ vs Random10 |
|---|---|---:|---:|---:|---:|
| scratch | student | 59.07 | — | 0 | −0.66 |
| scratch | random_rescue_10 | 59.72 | — | +0.66 | 0 |
| scratch | low_score_rescue_10 | 58.50 | — | −0.57 | −1.23 |
| scratch | adaptive_random_to_low_10 | **61.29** | 70 | **+2.22** | +1.57 |
| scratch | adaptive_random_to_student | 59.72 | 없음 | +0.66 | 0 |
| imagenet | student | 96.36 | — | 0 | −0.35 |
| imagenet | random_rescue_10 | 96.71 | — | +0.35 | 0 |
| imagenet | low_score_rescue_10 | 96.95 | — | +0.59 | +0.23 |
| imagenet | adaptive_random_to_low_10 | 96.87 | 50 | +0.51 | +0.16 |
| imagenet | adaptive_random_to_student | 96.66 | 50 | +0.30 | −0.05 |
- **[긍정(잠정) → 후에 재현 실패]** scratch adaptive Random→Low +2.22%p vs MaskedKD (seed 0). 이 결과로 seed 1·2 sweep을 진행(§2.7a) → 재현 안 됨.
- **[중립, 메커니즘]** scratch에서 MaskedKD 후보는 gate 10회 모두 unfavorable(kl_gain 음수, 예: epoch10 −0.133, epoch100 −0.028) → 전환 0회, 결과가 Random10과 비트 단위 동일(0.597232…) (gate_history.csv). 즉 scratch student top-98은 학습 내내 Random10보다 teacher에 불리.
- gate 진단 비용 ≈ 3.3–3.9 s/회 (gate_history.csv).
- 예시 그림: test ID 189828(airplane, adaptive Low10이 교정), 56545(bird, 정답→오답) — "picked after inspecting test predictions… explanatory examples, not new evidence" (ADAPTIVE_100_QUICK.md). 커밋 8ebf7af "test"로 PNG 2장.
- **[미완]** ADAPTIVE_200.md (200-epoch, 5조건×2초기화, 800-image val subset으로 gate 이미지 분리) — configs/adaptive200.json 존재, **결과 export 없음 → 미실행**.

### 2.7 aim-lab-test-2 브랜치 작업 (2026-09-24 ~ 09-27)
`codex/deletion-server`가 나머지 두 브랜치를 모두 포함(상위집합).

#### (a) `codex/random-low-sweep`: Random10→Low10 일정 재현, seed 1·2 scratch (docs/RANDOM_LOW_SWEEP.md, reports/20260924_061357_361796/analysis/quick_comparison.csv; 커밋 9fd9a1e 09-24 11:33, 9b50325 11:55, c1cbe58 15:14)
- 6개 신규 run: 진단 gate 전환(adaptive_random_to_low_10), 고정 @70 전환(random_rescue_to_low_70), mixed(1–50 random10 / 51–70 low5+rand5 / 71–100 low8+rand2). 문서: "These schedules were chosen after inspecting seed-0 results".
- 9b50325 "fix(masking): run diagnostic low-score switch": 원래 계획(고정 @50/@70/mixed)에서 고정@50을 진단 gate로 교체, output_root 변경(`random_low_gate_sweep`), gate_interval 10 / min_epoch 30 / repeats 3 추가.
| seed | method | last macro | 전환 | Δ vs MaskedKD | Δ vs Random10 |
|---|---|---:|---:|---:|---:|
| 1 | student | 60.60 | | 0 | −0.59 |
| 1 | random_rescue_10 | 61.19 | | +0.59 | 0 |
| 1 | low_score_rescue_10 | 58.22 | | −2.38 | −2.97 |
| 1 | adaptive_random_to_low_10 | 59.11 | 50 | **−1.49** | −2.08 |
| 1 | random_rescue_to_low_70 | 60.98 | 70 | +0.38 | −0.21 |
| 1 | random_low_mixed_10 | 58.88 | | −1.72 | −2.31 |
| 2 | student | 60.19 | | 0 | −1.19 |
| 2 | random_rescue_10 | 61.38 | | +1.19 | 0 |
| 2 | low_score_rescue_10 | 59.67 | | −0.52 | −1.71 |
| 2 | adaptive_random_to_low_10 | 57.21 | 40 | **−2.98** | −4.17 |
| 2 | random_rescue_to_low_70 | 60.19 | 70 | +0.00 | −1.19 |
| 2 | random_low_mixed_10 | 58.23 | | −1.96 | −3.15 |
- **[실패]** seed 0의 adaptive Random→Low +2.22%p가 seed 1(−1.49), seed 2(−2.98)에서 반대 부호. 세 일정 모두 Random10을 못 이김. 레포에 명시적 결론 문서는 없음(결과 export만).
- **[중립]** Random10은 scratch에서 3 seed 모두 MaskedKD보다 높음(+0.66, +0.59, +1.19) — 레포 전체에서 가장 일관된 신호지만 구간이 0 근처.

#### (b) `codex/teacher-base-pilot`: DeiT-Base teacher (docs/TEACHER_BASE_PILOT.md, reports/20260924_204055_692914; 커밋 78515c0 09-25 00:46, 57a2512 05:41)
- ImageNet pretrained DeiT-Base/16 (non-distilled, 85,806,346 params) → COCO 30 epoch fine-tune. seed 0, scratch student, full/student/random_rescue_10 3개 병렬.
- Base teacher test: best macro 99.28% (acc 99.44, ep18), last 98.67% (seed_0/teacher/test_metrics.json).
- 벤치마크 (benchmark.json): teacher 66.0 img/s (peak reserved 4.83 GiB), full 66.5, student 65.4, random10 62.2 img/s — **또 마스킹 속도 이득 없음** [중립/중요].
| teacher | method | last macro | best macro | Δlast vs MaskedKD |
|---|---|---:|---:|---:|
| small | full | 57.73 | 57.86 | −1.33 |
| small | student | 59.07 | 58.56 | 0 |
| small | random10 | 59.72 | 58.31 | +0.66 |
| base | full | 59.02 | 59.54 | +1.07 |
| base | student | **57.94** | 57.75 | 0 |
| base | random10 | **60.89** | 61.51 | +2.95 |
(analysis/teacher_size_comparison.csv; interaction: Random10 이득 small +0.66 → base +2.95, 변화 +2.29%p)
- **[중립]** 더 큰 teacher에서 MaskedKD는 오히려 −1.12%p(57.94 vs 59.07), Random10 이득은 커짐. 1 seed.

#### (c) DINO attention selector 파일럿 (docs/DINO_ATTENTION_PILOT.md, reports/20260925_041944_932793/analysis/dino_*.csv/json; 커밋 1c8e3d8 09-25 06:09, 79d3bb4 13:19)
- 논문 §5.1/Table 5 재적용: 고정 DINO v1 ViT-S/16 attention top-98로 Base teacher 입력 선택. 조건 dino / dino_random_rescue_10 / dino_paper_late(51–100: top78 + 나머지 118 중 무작위 20).
| selection | method | last macro | best macro (ep) |
|---|---|---:|---:|
| student | full | 59.02 | 59.54 (83) |
| student | student | 57.94 | 57.75 (87) |
| student | random10 | 60.89 | 61.51 (79) |
| dino | dino | 60.47 | 57.16 (57) |
| dino | dino_random10 | 57.93 | 57.93 (96) |
| dino | dino_paper_late | 59.07 | 58.94 (71) |
- Random10 이득: student attention last +2.95 / best +3.76; DINO attention last **−2.54** / best +0.77; paper_late 이득 last −1.40 / best +1.78 (dino_random10_effect.csv).
- **[실패]** "DINO에서도 양수이면 … 지지. 0 또는 음수이면 모든 selector로 일반화된다고 주장할 수 없다" (문서의 사전 기준) → last 기준 음수. best/last 부호 불일치. 1 seed.
- **[중립]** DINO top-98(고정 selector)이 last 기준 student MaskedKD보다 +2.53%p 높음.

#### (d) `codex/deletion-server`: "학습효과를 검사하며 teacher 패치를 제거" (audited deletion) (docs/DELETION_METHOD_PROPOSAL.md, SERVER_DELETION.md, LOCAL_DELETION_5080.md; 커밋 e6758db 09-26 03:29, 0ee46e4 11:12, bb35601 09-27 04:19)
- 연구 질문: "현재 학생에게 줄 학습 신호를 유지하면서 teacher 입력에서 제거할 수 있는 패치 집합을 찾을 수 있는가?"
- 기준: student logits z에서 가상 1-step 업데이트의 reference loss 감소량 Δ_C(η) ≥ (1−ε)Δ_B(η), ε=0.05, η∈{0.1,0.5,1.0}. 방법 A `rescue_audit`(Random10 추가분을 보호하고 A에서 제거할 10개를 audit; 후보 = 무작위/저attention/feature 중복; k∈{10,5,0} fallback), 방법 B `deterministic_audit`(무작위 추가 없이 자동 중단 제거).
- 문헌 겹침 표(Sufficient Input Subsets, Overinterpretation, DynamicViT, EViT, ToMe, DFR, RRR, LeaF NeurIPS 2025 등) — "가장 가까운 충돌"로 LeaF 명시, "novelty를 주장할 수 없다".
- 문서 근거 표(3 seed, scratch, last100): MaskedKD macro 59.95 / overall 60.48, Random10 60.77/61.29, FG Rescue10 59.51/59.66 → "'전경을 더 보존하면 증류 성능도 오른다'는 단순 가설은 현재 결과로 지지되지 않는다."
- 로컬 RTX 5080(16GB, Ryzen 7 9800X3D) 환경 별도 구성(PyTorch 2.7.1+cu128, sm_120), 120분 세션 제한·duty 0.65·온도 78°C 중단 등 자원 보호. 시간 추정: 최초 teacher30 0.79h, MaskedKD 1.34h, Random10 1.31h, rescue_audit 5.41h, **deterministic_audit 56.15h**, 합 약 65h; 최적화 후 rescue_audit 2.18h, deterministic 12.78h, 합 16.49h (LOCAL_DELETION_5080.md). "실제 COCO 학습은 아직 시작하지 않았다"(로컬).
- 서버 실행 결과(deletion_quick10_results.tar.gz → outputs/deletion_quick10; Base teacher, scratch, seed 0, 1 job):
  - 계획 추정: train-only 42.64h, planning 53.3–74.6h (parallel_plan.json).
  - rescue_audit: 10 epoch 완료, epoch당 ≈ 304–313 s, val macro epoch1→10: 0.265, 0.327, 0.374, 0.398, 0.369, 0.437, 0.477, 0.461, 0.501, 0.513.
  - deterministic_audit: epoch당 ≈ 1,353–1,382 s(약 23분), 7 epoch 완료 후 **중단**: `STOPPED.json` reason "GPU telemetry unavailable", traceback `ResourceStop` (seed_0/worker.log). val macro epoch1→7: 0.261, 0.325, 0.354, 0.370, 0.396, 0.417, 0.458.
  - calibration: rescue_audit 0.0374 s/img, deterministic 0.218 s/img (_calibration/jobs_1/worker_0/worker.log). 비교: 기존 MaskedKD scratch epoch ≈ 93.5 s 학습(seed_0/scratch/student/history.json, epoch_seconds_with_probe 118 s).
- **[실패/인프라]** 효율화 연구인데 audit 방법이 MaskedKD 대비 epoch당 약 3배(rescue) / 약 14배(deterministic) 느림. 문서도 "여러 teacher forward를 쓰므로 기존 Random10보다 느릴 수 있다… 시간 개선용 경량 selector는 아직 구현하지 않았다." 
- **[버그/인프라]** 자원 감시(nvidia-smi telemetry) 실패가 학습 중단으로 이어짐; 자동 재시작 안 함(설계상).
- **[미완]** 12-run 계획(4방법×3 seed, SERVER_DELETION.md) 미완. MaskedKD/Random10 기준선도 이 새 환경에서 미실행. 100 epoch 결과·test 없음.

### 2.8 aim-lab-test-2 실패 정리와 이유
- 본 실험: 7방법 차이가 노이즈 수준 → "정보 제한이 병목" 가설 지지 실패. 레포 해석은 §2.5 인용 참조.
- adaptive gate: 1 seed 긍정이 2 seed에서 반대 → 과적합/우연 (추정). 레포는 사전에 "schedules were chosen after inspecting seed-0 results; exploratory" 경고.
- test set 재사용: 모든 후속 파일럿 문서가 "already inspected test set" 경고. 독립 holdout 없음 (설계 문서 §7 "COCO는 가능한 미사용 이미지로 독립 holdout을 확보").
- 마스킹으로 학습 시간 절감 미관측 (벤치마크 2회).
- n=533 test에서 1%p ≈ 5장 (설계 문서 §8).

### 2.9 넘어간 이유
- aim-lab-test-3 설계 문서(09-26): "기존 네 정책을 더 반복하는 것은 지금 단계의 우선 과제가 아니다… 먼저 이 절의 진단으로 연구 방향을 선택한다." → token budget(98/49/25) 효율 질문으로 전환. README: "같은 98-token에서 Random10/Low10 차이를 반복하기보다, teacher 입력을 줄였을 때 정확도를 유지할 수 있는지 확인합니다."
- deletion 방법은 너무 느리고 서버 중단 → 이후 레포에서 이어지지 않음(추정).

---

## 3. aim-lab-test-3 — MaskedKD token-budget lab

### 3.1 기본 정보
- 기간: 2026-09-26 23:03:58 단일 커밋 047cab8 "Add MaskedKD token-budget experiments and VRAM-aware parallel runner". GitHub 생성 2026-09-26T14:01Z.
- 내용: 코드 + README + `MaskedKD_후속실험_설계.md`(2026-09-26, "설계와 공개 결과 재분석이며, 새 GPU 실험 결과가 아니다"). **결과 파일 없음.**

### 3.2 계획된 실험 (README.md)
- 기본: MaskedKD98 / MaskedKD49 / Random5@49 (`configs/screen.json`: ImageNet init, seeds 0,1, 6 student, wall_hours 4.5).
- 기타 config: confirm(9, 3 seed), controls(15, +CE/FullKD), transfer(4, scratch K49 mask × {logit KD, logit+token-feature KD} 2×2), full_grid(54, 2 init × 3 seed × K98/49/25 × Masked/Random/Low), waterbirds(6), probe(고정 checkpoint에서 K=98/49/25 × student/random_rescue/low_rescue/foreground_oracle/random_matched, q≈10% = 10/5/3).
- 효율 성공 기준(설계 문서): "새 방법 49-token이 기존 MaskedKD 98-token의 정확도를 유지하면서 전체 비용을 줄이는 것".
- 인프라: VRAM 예산 큐(`--gpu-budget-gib 20 --reserve-gib 2.5`), 처리량 95% 내 최소 jobs 자동 선택, OOM 시 1회 재시도, 사용자별 lock, 4.5h 예산 초과 시 exit 75로 일시정지·재개, `profile`(isolated cost). aim-lab-test-2 commit 8ebf7af의 코드 재사용(vendor/SOURCES.json).

### 3.3 설계 문서의 추가 계획 (모두 **[미완]**, 결과 없음)
- 실험 A: 신뢰도 기반 outgoing 정책 gate r=σ(b0+b1·C+b2·A_h) (C = top98 attention 질량, A_h = head 간 일치도), R/L 선택. 6 runs 개발 묶음.
- 실험 B: incoming patch attribution veto (마지막 블록 attention×value 기여의 margin 투영), Waterbirds ImageNet-init 4방법×3 seed, DFR 진단.
- 확장 순서: COCO 독립 test 확대 → 10→20 클래스 → multilabel → 고해상도.
- 판정 기준: 정확도·실제 비용 Pareto 개선; "유의한 하락 없음 ≠ 비열등성".

### 3.4 실패/미완
- **[미완]** 어떤 config도 실행 기록 없음(레포 안 reports/ 없음, 이후 커밋 없음). (추정: 다음 날 kshs-aimlab-benchmarks로 작업이 옮겨감)

---

## 4. kshs-aimlab-benchmarks — KSHS × AIM Lab 공유 벤치마크

### 4.1 기본 정보
- 기간: main 2026-09-27 00:48 (52a0867 "Set up shared MaskedKD research workspace") ~ 14:55 (e81cc30). 브랜치 `codex/maskedkd-reference-runs` 03:55 ~ 14:55. GitHub 생성 2026-09-26T15:56Z, public.
- 목적 (docs/ko/README.md): "MaskedKD와 새로운 방법의 성능을 비교하기 위한 벤치마크". COCO single(macro acc), Waterbirds(WGA), ImageNet-1K(사전학습·검증 top-1/5).
- AGENTS.md: 고정 split, test로 선택 금지, run당 1행에 data/manifest SHA256·init·teacher ckpt·seed·patch budget·metric·code commit 기록, 데이터·원시 출력 커밋 금지, GPU 여유 확인 등 협업 규칙.
- 커밋 다수(약 25개)가 로고·배너·README 번역·문서 정리(1f82410~7e04c83, 0b7c867 등) **[중립: 문서/브랜딩 작업]**.

### 4.2 데이터 재정의
- COCO single 재정의 (3e160c4 "Require exactly one annotated COCO object per image", 79f1ac2): **이미지당 주석 객체 정확히 1개**, `cow` → `stop sign`. 클래스: giraffe, airplane, clock, zebra, train, bird, elephant, toilet, stop sign, bear. train 321/class(3,210), val 53/class(530), probe 20/class, test 297. split seed 20260922 (docs/ko/datasets/coco_single/README.md). 준비 코드는 aim-lab-test-2 commit 0ee46e4 기반.
- **[중립/중요]** "예전 aim-lab-test-2 COCO 부분집합은 호환되지 않습니다" (reference README) → aim-lab-test-2 결과와 직접 비교 불가. 데이터 크기 약 절반(6,000→3,210 train).
- Waterbirds: 원본 split 유지, CUB segmentation 별도.
- ImageNet-1K: 공식 archive에서 train/val 준비 스크립트(258b24f, b2bb779), DeiT 공식 가중치 다운로드(3d68d87, scripts/fetch_deit_imagenet.py). 실제 ImageNet 학습 결과는 없음.
- `scripts/gpu_capacity.py`: 측정 peak VRAM으로 병렬 수 계산, 전역 2.5 GiB + job당 25%+0.5 GiB 여유 (GPU.md).

### 4.3 MaskedKD 기준 결과 (브랜치 reference runner; results/*; 커밋 92511b1 09-27 11:45, 55c7877 13:40)
설정: DeiT-S teacher(ImageNet init, 30 ep) → **ImageNet-init DeiT-Tiny student**, 100 ep, keep 98, seeds 0/1/2, A5000. seed 0 단독, seed 1·2 병렬(parallel_jobs 2). 체크포인트 선택 = val macro(COCO) / val WGA(Waterbirds).

COCO (results/coco/runs.csv, summary.csv; test n=297):
| run | best ep | val | test macro (best) | test overall | last macro | train h | wall h | peak VRAM GiB | samples/s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| teacher | 17 | 98.68 | 98.54 | 98.99 | 98.30 | 0.338 | 0.388 | 2.11 | 79.2 |
| MaskedKD s0 | 29 | 96.42 | 98.24 | 97.98 | 98.57 | 1.170 | 1.343 | 1.24 | 76.2 |
| MaskedKD s1 | 23 | 96.42 | 98.27 | 98.65 | 97.73 | 1.169 | 1.343 | 1.24 | 76.3 |
| MaskedKD s2 | 44 | 96.60 | 97.21 | 98.32 | 97.57 | 1.173 | 1.347 | 1.24 | 76.0 |
- 요약: test macro 97.91 ± 0.60, overall 98.32 ± 0.34.
- mask_test (best ckpt): teacher full 98.99%, masked 98.65/98.65/98.32%, full→masked disagreement 1.7/0.3/1.7%, FG recall 0.907–0.909, FG precision ≈ 0.297 (results/coco/mask_test.csv).

Waterbirds (results/waterbirds/runs.csv, summary.csv, per_group.csv; test n=5,794):
| run | best ep | val WGA | test WGA (best) | test overall | last WGA | train h | samples/s |
|---|---:|---:|---:|---:|---:|---:|---:|
| teacher | 13 | 78.20 | 78.82 | 90.89 | 73.68 | 0.320 | 124.7 |
| MaskedKD s0 | 27 | 73.39 | 74.90 | 86.97 | 65.11 | 1.120 | 118.9 |
| MaskedKD s1 | 11 | 72.93 | 73.30 | 85.66 | 68.38 | 1.131 | 117.8 |
| MaskedKD s2 | 20 | 72.18 | 70.25 | 85.99 | 61.53 | 1.128 | 118.1 |
- 요약: test WGA **72.82 ± 2.36**, overall 86.20 ± 0.68.
- 그룹별(seed0): LL 98.76, LW 74.90 (worst), WL 78.66, WW 96.26. teacher: LL 99.65, LW 83.77, WL 78.82, WW 97.20.
- mask_test: masked teacher acc 0.902/0.900/0.886 vs full 0.909; FG recall 0.926/0.914/0.870, precision 0.36–0.39.
- **[긍정]** ImageNet-init student로 바꾸자 Waterbirds WGA가 aim-lab-test-1 scratch(≈19%)에서 ≈73%로 상승 → floor 문제 해소. (같은 데이터지만 코드·전처리 다름, 직접 비교 주의)
- **[중립]** last-epoch WGA(61.5–68.4)가 best(70.3–74.9)보다 크게 낮음 → 후반 과적합/불안정 (추정).
- **[중립]** student samples/s 76 vs teacher 79 (COCO) — 이 runner에서도 MaskedKD 학습이 teacher 단독 fine-tune보다 빠르지 않음(비교 조건 다름, 참고만).
- 체크포인트: `checkpoints/coco/maskedkd_coco.pt`, `checkpoints/waterbirds/maskedkd_waterbirds.pt`(seed 0 student) 커밋(c6d34c5).
- **[미완]** DeiT-Small student 체크포인트 "추후 추가할 예정" — 미추가. 다른 방법(CE/Full KD/Random 등) 비교 결과 없음(MaskedKD만). ImageNet-1K 실험 없음.

---

## 5. HKD-with-MaskedKD — HKD + teacher masking 파일럿

### 5.1 기본 정보
- 기간: 2026-09-29 15:17 (7494fef "feat: add paired HKD masking experiment") ~ 16:17 (0db549c "docs: update repository clone URL"). public. 중간 47bbc7c "build: isolate runtime and caches with uv".
- 목적 (README.md): **DeiT-B → 보조 CNN → 학생 CNN** 파이프라인(Passalis et al., CVPR 2020 HKD)에서 교사 토큰 제거 영향 비교. 예산 3~5시간, GPU VRAM 2~4 GiB.

### 5.2 설정 (README)
- 조건: `hkd`(1단계 DeiT-B 196 토큰+CLS) vs `hkd_masked`(중요도 상위 98 토큰+CLS). 2단계(보조→학생)는 동일.
- 원래 교사: ImageNet pretrained non-distilled DeiT-B/16, 전체 고정, COCO fine-tune 안 함, 1000-class logits 증류 안 함.
- 보조 교사 CNN-1-A 변형 Conv 16/32/64 + FC 128, 57,994 params; 학생 CNN-1 변형 Conv 8/16/32 + FC 64, 15,050 params. 입력 224, adaptive pool 2×2.
- 마스크: MaskedKD의 CLS attention 대신 보조 CNN 마지막 공간 특징의 mean(channel, feature²)를 14×14로 pool → **CNN-guided 변형**.
- 손실: penultimate cosine + Student-t 관계 분포 Jeffreys divergence, 2단계 4개 표현 가중 100·0.7^epoch, Adam 1e-3, 학생에 CE 추가. self-pair 제외(공식 코드와 차이).
- 데이터: kshs-aimlab-benchmarks COCO single (train 3,210 / val 530 / test 297). 주 지표 test macro.
- 자동 예산: 공유 warmup 5 epoch + (보조, 학생) epoch을 (20,50)→(15,50)→(10,50)→(10,30) 중 시간에 맞게 선택, 안 맞으면 `incomplete_budget`.
- 탐색 기준: "일반 HKD 대비 정확도 하락 1%p 이내이면서 실제 시간이 줄어드는가".
- 무작위 마스크 대조군은 "이번 최소 비교에 포함하지 않았습니다".

### 5.3 인프라
- uv 격리 wrapper `uv.sh`, Python 3.12.12, PyTorch 2.8.0, CUDA 12.6 wheel, 모든 캐시 프로젝트 내부. `scripts/check_isolation.py`.
- VALIDATION.md (2026-09-29, macOS CPU): pytest **18 passed**, smoke 성공, isolation 확인, DeiT-B wrapper feature 일치, 197→99 토큰, NumPy 관계 손실 일치 등.

### 5.4 결과/미완
- **[미완]** "측정하지 않은 항목: 실제 COCO 정확도, CUDA AMP 동작, GPU VRAM, 목표 GPU 학습 시간, 실제 pretrained teacher checkpoint 다운로드/로드 및 전체 데이터 학습." 결과 파일 없음.
- 실패 이유 기록 없음. (추정: 이 시점 이후 다른 방향으로 이동 — 이 문서 범위 밖 레포에서 확인 필요)

## 6. hkd-maskedkd — 중복 레포
- 기간: 2026-09-29 15:17 ~ 16:04 (2 commits: 7494fef, 47bbc7c — HKD-with-MaskedKD와 같은 해시). private, description "Paired HKD experiments with DeiT-B teacher masking under a small GPU budget". GitHub 생성 2026-09-29T06:17:13Z (HKD-with-MaskedKD는 06:15:29Z).
- `diff -rq` 결과 README.md의 clone URL 2줄만 다름. HKD-with-MaskedKD가 0db549c로 URL을 자기 이름으로 바꾼 1커밋 앞선 상태.
- 결과 없음. **[중립]** 같은 작업을 두 레포에 올린 흔적(이름 변경/공개 여부 정리 과정으로 추정).

---

## 7. 레포를 관통하는 관찰 (원자료 정리, 해석은 추정 표시)
1. **teacher 신호 개선 ≠ student 개선**: Waterbirds(test-1)와 COCO(test-2) 모두에서 FG rescue가 고정 checkpoint teacher 정답률·KL을 개선했지만, 그 정책으로 학습한 student의 최종 성능은 MaskedKD와 차이 없음.
2. **scratch student attention은 전경을 학습하지 않음**: Waterbirds FG 선택비 ≈ 면적비, COCO scratch BG excess ≈ 0, FG missing ≈ 46–52%가 epoch 100까지 유지. ImageNet-init은 FG missing ≈ 10%.
3. **Random10 > MaskedKD (scratch COCO)**: 3 seed 모두 +0.6~+1.2%p, Base teacher에서 +2.95%p. 그러나 DINO selector에서는 −2.54%p, 구간 0 근처. 유일하게 반복된 약한 신호.
4. **1-seed 긍정의 재현 실패**: adaptive Random→Low(+2.22 → −1.49, −2.98).
5. **효율 미관측**: 두 번의 벤치마크(Small, Base)에서 MaskedKD 학습 처리량이 Full KD와 같음. audit 방법은 3–14배 느림.
6. **평가 설계 문제**: 같은 test 반복 확인, n=533/297 작은 test, best vs last 불일치, 80% 수렴 지표 변별력 0, per-image 예측 미저장(test-1).
7. **인프라 이슈 목록**: CUDA device index ValueError, 데이터 경로 누락, CUB 403, DataLoader 중첩 multiprocessing 중단 → num_workers=0, pretrained 가중치 병렬 캐시, legacy history 읽기 버그, GPU telemetry 실패로 학습 중단, uv cache 59 GiB, GitHub 웹 업로드 분할 파일.
