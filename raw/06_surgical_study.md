# 06. Surgical Fine-Tuning × 토큰 선택 층 연구 (2026-11-12 ~ 11-13)

작성: Claude (이 연구를 함께 진행한 세션의 기억과 레포 기록 기준). 정리 전 원자료.
출처: `Loop-Research-for-MaskedKD` 브랜치 `surgical`, `~/R2E/maskedkd_plan_surgical_1112.md`, 서버에서 사용자가 붙여 준 `surgical.table` 출력과 오프라인 스윕 출력(대화 기록).

## 1. 왜 시작했나

- 자율 루프(10/29~11/05)가 감사 PASS 0건으로 끝난 뒤, 멘토가 Slack으로 제안: Surgical Fine-Tuning(Lee et al., ICLR 2023, arXiv 2210.11466)의 관찰("분포 이동 유형에 따라 고쳐야 할 층이 다르다: 입력 이동→앞 블록, 출력 이동→뒤 블록")에서 출발해 서론을 쓰고, MaskedKD·ToMe·EViT 등 관련 연구를 조사하고, "같은 경향이 attention 기반 토큰 선택에도 나타나는가"를 간단한 실험으로 보라.
- 목표: 국내 학회 논문. 사용자는 "서베이만이 아니라 유의미하게" 가고 싶어 함.
- 질문: MaskedKD는 항상 student 마지막 층(블록 11) head 평균 CLS attention을 쓴다. 이동 유형에 따라 "어느 블록의 attention으로 teacher 토큰을 고를지"가 달라지는가.
- 경쟁 가설 (결과 전에 둘 다 결과로 적기로 함):
  - H-반대: 이동이 사는 층의 attention이 가장 못 믿을 신호다.
  - H-따라가기: 이동이 사는 층이 가장 좋은 신호다.
  - (암묵적 세 번째) H-무관: 최적 층이 이동 유형과 무관하다.

## 2. 설계 (사전 고정)

- 하네스: 기존 1단 구조 그대로. ImageNet 사전학습 DeiT-Ti student, 데이터셋별로 미세조정한 DeiT-B teacher, KD α=0.5 τ=1, K=29 (196 패치 중 15%).
- 선택기 `selectors/layerroll.py`: attention rollout(Abnar & Zuidema 2020: head 평균, 0.5A+0.5I, 행 정규화, 앞 블록부터 곱함, CLS 행 상위 K)에서 곱하는 블록 집합만 바꿈. 동치성 테스트: {11} ≡ maskedkd, 0–11 ≡ rollout, 6–11 ≡ lateroll (비트 단위 동일).
- 팔(arm) 11개: CE, Full KD, random, MaskedKD(블록 11), B1(0–2), B2(3–5), B3(6–8), B4(9–11), 전체 0–11(rollout), 마지막 빼기 0–10, 앞 빼기 3–11.
- 데이터셋: Waterbirds(출력 이동), CelebA(출력 이동, 금발×성별), CIFAR-10-C gaussian_noise severity 5(입력 이동), 깨끗한 CIFAR-10(짝 대조군). 계획에 있던 Living-17(특징 이동)은 ImageNet train이 없어서 안 함. CIFAR-10-C의 defocus_blur, frost는 config만 있고 안 돌림.
- CIFAR 분할: 공식 10,000장을 클래스별 8:1:1 (8000/1000/1000), 75 epoch, teacher 30 epoch.
- 관문 규칙: Full KD − CE 평균 > 0 이고 seed 3개 중 2개 이상 양수.
- 판정: "따라가기 − 피하기" 짝 차이, 팔별 손실 Δ(깨끗 − 손상, 또는 평균 − 최악 그룹)가 어느 블록에서 가장 큰가.
- 자동 실행 `surgical/autorun.py`: 스모크 → 데이터 → teacher 미세조정(스케줄러 hold) → 관문 + seed 1 그리드 → 관문 판정 → seed 2·3 + 오프라인 스윕 → `surgical_results.md`.

## 3. 결과

### Waterbirds (새 서버 teacher, val acc 93.91; seed 1·2·3)
- 관문: Full − CE = +1.39 [+0.33, +2.45] → 통과.
- 최악 그룹 정확도(WGA): MaskedKD 44.6, B1 36.3, B2 53.1, B3 63.4, B4 58.1, 전체 rollout 68.4, 마지막 빼기 66.9, 앞 빼기 67.7, CE 67.9, Full KD 72.9, random 32.3.
- follow − avoid (MaskedKD − 마지막 빼기, WGA): −22.31 [−38.62, −5.99]. 즉 "출력 이동이면 마지막 층을 따라가라"의 반대.
- 관찰: MaskedKD와 random은 CE(teacher 없음)보다 크게 낮음 → teacher를 가려서 쓰면 약한 그룹에서는 혼자 공부보다 해롭다.

### CIFAR-10 (깨끗, 대조군)
- 관문: Full − CE = +0.23 [−2.13, +2.59]. 자동 실행 규칙(평균>0, 2/3 양수)은 통과시켰지만 CI가 0을 넓게 포함 → 규칙이 너무 느슨했음(내 설계 실수). 학습 주장에 못 씀.
- 경향: 뒤 블록일수록 좋고 B1이 최악, 모든 가린 팔이 CE보다 낮음.

### CIFAR-10-C gaussian_noise sev 5 (입력 이동)
- 관문: +1.53 [−1.19, +4.26] (CI가 0 포함).
- 경향: CIFAR-10과 같은 모양(뒤 블록일수록 좋고 B1 최악). Surgical 예측(입력 이동 → 앞 블록이 특별)과 다름.

### 오프라인 스윕 (학습 없음, K=29, 단일 블록 하나로 고를 때 가린 teacher의 성능)
- Waterbirds WGA: 블록 0~11 = [21, 34, 27, 37, 41, 44, 52, 42, 53, **70**, 56, 46]
- CIFAR-10 acc: [41, 66, 56, 54, 56, 55, 62, 64, 60, **67**, 58, 49]
- CIFAR-10-C acc: [29, **50**, 42, 40, 40, 38, 45, 46, 41, 46, 44, 37]
- 공통: 블록 9가 최고(CIFAR-10-C는 블록 1이 최고지만 블록 9도 상위), 블록 11(MaskedKD)은 항상 블록 9보다 낮음, 블록 0이 최악. 이동 유형과 무관하게 같은 모양.

### CelebA
- 데이터 준비는 성공(train 19,532 / val 6,182 / test 6,180). 그 뒤 autorun을 다시 돌려 CelebA를 포함시켰는지, 결과가 나왔는지 **기록 없음**.
- CIFAR seed 2·3 최종 표도 이 세션 기록에는 부분만 있음.

## 4. 결론 (실패)

- Surgical 경향은 토큰 선택으로 **옮겨오지 않았다** (H-무관). 최적 선택 블록은 이동 유형과 무관하게 9 근처, 마지막 블록(MaskedKD)은 언제나 차선.
- 사용자 판단: "블록 9를 써라"는 데이터셋·모델에 매인 요령이라 연구 기여가 아니다 → 방향 폐기.
- 남은 쓸 만한 관찰(양성/중립):
  - 여러 블록 rollout이 마지막 블록 하나보다 일관되게 강건함(Waterbirds WGA 68.4 vs 44.6).
  - MaskedKD가 허위 상관 데이터에서 CE보다도 나빠짐(44.6 vs 67.9). MaskedKD 논문 영향 진술("spurious correlation을 강화할 수 있다")을 실측으로 확인한 셈.
  - 이 결과는 자율 루프 때의 "rollout 계열 > 마지막 층 attention" 결과와 일치.

## 5. 왜 실패했나 (원인 후보)

- (추정) Surgical의 논리는 "가중치를 어디서 고치나"이고, 토큰 선택은 "어느 층 attention이 정보를 잘 요약하나"라 메커니즘이 다름. 층별 attention 품질은 이동 유형보다 네트워크 깊이(뒤쪽이 의미적, 마지막은 분류에 특화돼 좁아짐)에 더 좌우됨.
- 데이터셋 구성 약점: KD 이득이 CIFAR 두 개에서 0을 포함 → 학습 결과가 잡음에 묻힘. 실제 판정은 오프라인 스윕에 기댐.
- 특징 이동(Living-17)을 못 넣어 세 유형 비교가 두 유형으로 줄어듦.

## 6. 인프라·운영 문제 (이 단계에서 겪은 것, 시간 순)

- 로컬 클론이 원격보다 뒤처져 있었음(11/1 상태) → `git fetch` 후 확인.
- 서버 `git checkout surgical`이 추적 안 된 `agent/BOOT_STATUS.md`, `agent/logs/*.log` 때문에 막힘(서버 클론이 10/29 커밋에 멈춰 있었음) → `~/backup_1029`로 옮김.
- 테스트 `test_timm_can_reach_hf_hub` 실패: 옛 환경의 huggingface_hub 버전 문제 → setup이 항상 `bash setup.sh`를 실행하게 바꿈.
- 사용자: "백그라운드로 하면 터미널 꺼도 되게" → `--go`가 tmux 세션 안에서 다시 실행되게 바꿈.
- 스모크가 `state/teacher.pt` 없어서 실패(체크포인트는 git에 없음), autorun이 Waterbirds를 탈락시킴 → 스모크는 teacher가 없으면 무작위 초기화 teacher 사용.
- 끊긴 다운로드가 완전한 파일로 취급됨(138MB CIFAR 압축 파일, 잘린 CelebA 샤드) → `.part` 저장 후 이름 변경, 한 번 재다운로드.
- relock 테스트가 GPU OOM(작업 4개 실행 중) → `CUDA_VISIBLE_DEVICES=`로 CPU에서 테스트.
- Zenodo가 CIFAR-10-C에 403 → Hugging Face 사본(`Sijiax/CIFAR-10-C`, 같은 2,918,471,680 바이트)으로 교체.
- CelebA 미러 `huggan/CelebA-faces-with-attributes`의 샤드 일부가 깨짐(parquet footer 없음, 처음 32개 중 4개) → `flwrlabs/celeba`로 교체.
- autorun이 teacher 대기 중 죽어 `agent/.state/sched_hold`가 남아 스케줄러가 멈춤 → 수동 삭제.
- 사용자 질문 "VRAM이 비는데 비효율 아니냐" → bench 기준 단독 925 img/s vs 4개 동시 합계 893 img/s, GPU 연산 병목이라 VRAM 여유는 낭비 아님.
- 관문 규칙이 CIFAR-10(+0.23, CI 0 포함)을 통과시킴 → 규칙이 너무 느슨했음.

## 7. 방법론적 교훈 (기록용)

- "어느 층이 좋은가"는 데이터셋마다 다르지 않고 거의 고정이었다. 층·head를 바꾸는 선택기 계열은 루프 435회 + 이번까지 포함해 의미 있는 노벨티를 못 만들었다.
- 관문은 평균·부호가 아니라 CI 하한으로 정해야 했다.
- 오프라인 스윕(학습 없음)이 학습 결과와 방향이 같았다 → 비싼 학습 전에 먼저 돌릴 가치가 있다. 단, 루프 때 측정한 "가린 teacher 충실도 ↔ 학습 정확도" 순위 상관은 −0.5~−0.7 정도로 거칠었다.
