# 10. GitHub에 없고 로컬 폴더에만 남은 랩실 기록

01~09는 GitHub 레포와 대화 기록에서 모았다. 이 파일은 그 밖에 **로컬 폴더에만 있고 커밋된 적이 없는** 랩실(MaskedKD·효율 KD) 기록이다. 작성: 2026-12-01. 폴더를 직접 열어 확인한 것만 적었다.

## 1. 서베이 통제 실험의 첫 설계 (11-18 16:51~16:59 KST, 로컬 `aimlab` 폴더)

- 위치: 로컬 `Documents/ChatGPT/aimlab`. git은 초기화만 되어 있고 **커밋이 하나도 없다**. 원격 없음.
- 시점: `Efficient-KD-for-Vision` 저장소 생성(11-18 20:31, 05의 1.3절)보다 약 3.5시간 앞선다. README 첫 줄이 `paper` 저장소의 `efficient-vision-kd/experiments/PLAN.md`(커밋 `de9a755`)와 `our paper.md`를 원본으로 링크한다. 따라서 PLAN.md를 실행 가능한 코드로 옮긴 첫 판으로 보인다(추정).
- 파일: `run.py`(학습), `suite.py`(실험 행렬 실행), `summarize.py`(짝지은 집계), `kd_data.py`, `profile_kd.py`(FLOPs·시간), `eval_shift.py`(ImageNet-V2/C), `imagenet100.txt`(CMC 100클래스). 의존성 torch 2.8.0, torchvision 0.23.0, timm 1.0.19.

### 1.1 이 설계가 최종(05의 2.3절)과 다른 점

| 항목 | 이 첫 설계 (11-18 오후) | 11-24 발표 때 최종 (05) |
|---|---|---|
| teacher → student | DeiT-S/16 → DeiT-Ti/16 | DeiT-B → DeiT-Ti |
| 데이터셋 | Waterbirds, ImageNet-100 (처음부터 학습) | Waterbirds, CelebA, CUB-LT, Aircraft |
| seed | Waterbirds 11·23·37·53·71 (5개), ImageNet-100 11·23·37 (3개) | 조건별 3~5개 |
| 비교 축 | 아래 실험 행렬 (조건 ID) | Shrink / Skip / Reuse / Substitute 네 축 |

### 1.2 실험 행렬 (README 그대로 요약)

| ID | 바꾸는 것 | 무엇과 비교 |
|---|---|---|
| B0 | student CE만 | B1과 비교해 KD 자체의 이득 |
| B1 | 매 배치 전체 teacher로 온라인 KD | 모든 짝 비교의 기준 |
| B2 | Full KD, 절반 epoch, 스케줄도 절반 | K1과 비슷한 업데이트 수 |
| S1 | student 마지막 층 CLS attention 상위 98/196 패치만 teacher에 | MaskedKD 50% |
| S1-rollout | 같은 98개를 12층 rollout으로 선택 | S1과 선택 규칙만 다름 |
| K1 | seed별 무작위 고정 50% subset | 이미지 수 절약 |
| K2 | 처음 30% epoch만 KD, 이후 CE | teacher 호출 절약 |
| R1 | 이미지당 crop·flip 2개의 logits 캐시 | 재사용 |
| R-online | R1과 같은 두 view를 매번 teacher로 | R1과 짝: 재사용 자체의 효과 분리 |
| U1 | 같은 teacher 학습의 30% 시점 체크포인트 | teacher 준비 비용 |
| B-time | B1과 같은 실제 학습 시간만큼 CE | 같은 시간이면 KD 이득이 남는가 |

- 핵심 행렬 80회(Waterbirds 10조건 × 5 seed + ImageNet-100 10조건 × 3 seed), 유지율 sweep(75·25·15%)과 rollout 5회를 더하면 student 학습 109회.
- **미리 적은 주 판정:** S1 − B1의 Waterbirds 평균 차이 짝 95% 구간 전체가 ±1%p 안이고, WGA 차이 상한이 −3%p 미만이면 "평균은 유지되는데 최저 그룹이 손해"로 판정.
- 비용 정의: `train_s`(데이터 공급·teacher·student·optimizer, 검증·저장 제외), `job_s`(준비·캐시 로드·검증 포함), student N개일 때 1개당 `job_s + (teacher 준비 + 캐시 준비)/N` (N = 1, 5, 10).

### 1.3 실제로 돌린 것: CPU 연결 점검뿐

- `runs/verified/pilot/waterbirds/`: seed 11, batch 8, train 32장 / val·test 16장의 작은 분할로 B0, B1, B2, S1, S1-rollout, K1, K2, R1, R-online, U1, B-time과 test-R1을 실행.
- README 기록: 온라인 동일 view KD와 캐시 KD의 최종 가중치 최대 절대차 0. Full KD는 teacher에 이미지 64장, R1은 캐시 준비 때 64장·학습 중 0장을 넣었다.
- `summary.json`의 정확도(예: B-time 평균 50.0, WGA 0.0)는 32장 점검용이라 **성능 수치로 쓰면 안 된다.**
- ImageNet-100 실제 학습, V2/C 평가, CUDA 시간 측정은 README에 "아직 수행 전"으로 적혀 있고, 이 폴더에는 그 뒤 결과가 없다.
- 이 설계의 조건 대부분(B2 → 단축 Full KD, S1 → Shrink, K1·K2 → Skip, R1 → Reuse, 작은 teacher → Substitute)이 최종 네 축으로 이어진 것으로 보인다(추정, 대응 관계를 적은 문서는 없음).

## 2. TrustMask 그림 생성 프롬프트 (10-04 01:46~01:55 KST, 로컬 `aim lab test 4` 폴더)

- 위치: 로컬 `Documents/ChatGPT/aim lab test 4`. 바깥 폴더는 커밋 없는 git. 안의 `aim-lab-test-2/`는 `aim-lab-test-4` 원격의 `stage1-ls-gate` 브랜치를 그대로 클론한 것(마지막 커밋 `169ba72`, 10-03 01:45, 수정 없음)이라 02에서 이미 다뤘다.
- 레포에 없는 것은 `output/`과 `tmp/`이다.
  - `output/trustmask-angular/`: TrustMask 설명 그림 5장(01-problem, 02-cost, 03-method, 04-evaluation, 05-experiments)과 묶음 zip, `prompts.json`.
  - `output/trustmask-final/`, `output/trustmask-paper-v2/`: 같은 5장 구성의 `prompts.json`만 있고 그림 파일은 없음.
  - `tmp/trustmask-references/`: 참고 논문 PDF(MaskedKD, EViT, DynamicViT)와 그 그림 캡처.
- `prompts.json`은 이미지 생성 도구에 넣은 지시문이다. 내용은 "원본 인포그래픽의 색·구도·설명은 유지하고 모양만 각진 학술 스타일로"(final), "앞 판이 너무 단순해져 이해가 어려워졌다"는 수정 요청이 들어 있다.
- 패널 구성 (paper-v2 01번): "(a) MaskedKD: 고정 유지 비율"(student attention → 선택 → 이미지마다 같은 개수의 토큰) 대 TrustMask(이미지마다 다른 개수). 즉 10월 초 TrustMask는 **이미지별 예산**을 핵심으로 설명했다. 루프에서 이미지별 예산이 무작위 이하로 판정된 것(03, 탐구 2)과 이어지는 기록이다.
- 실험 결과는 이 폴더에 없다.

## 3. 확인했지만 넣지 않은 것

- 로컬 `Documents/aim lab` (Obsidian 볼트, 11-17~11-29): README·`our paper.md`·figures(overview, taxonomy)·Related Work는 `paper` 저장소(05)와 같은 내용이다. `our paper.md` 수정 시각 11-18 20:23이 커밋 `89f3e21`과 같다. 중복이라 넣지 않았다.
- 같은 볼트의 11-26 메모(스마트팜·작물 개인화 모델 주제 구상)는 랩실 연구가 아니라 다른 탐구 주제 구상이라 넣지 않았다.
- `Downloads/aim-lab-test-6`(+ tar.gz, 10-07): GitHub `aim-lab-test-6`과 같은 코드라 02에서 다뤘다.
- 학교 R&E(decap 배치, MoTT)는 랩실 연구가 아니라 제외했다.
