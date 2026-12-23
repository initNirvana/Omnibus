# 29장. CT 스캐닝 (CAT Scanning)

- 원서: 29장, 192–200쪽 (1993년판)
- 상태: `전제 바뀜, 진전`
- 한 줄 요약: 원서가 역투영과 필터 설계로 요약한 CT 재구성은 압축 센싱·반복 재구성·딥러닝으로 확장되었고, 검출기도 개별 광자 에너지를 직접 계수하는 광자계수 CT로 발전했다.

## 원서의 말

원서는 컴퓨터 축 단층촬영(CAT)을 1차원 X선 평행 빔과 검출기 배열을 회전시켜 얻은 감쇠 스냅샷들로부터 2차원 단면 영상을 재구성하는 기법으로 소개한다(192–193쪽). 검출기는 수신한 X선 강도에 비례하는 전기 신호를 생성해 디지털 컴퓨터로 보낸다(193쪽).

재구성 알고리즘에 대해 원서는 가장 단순한 기법이 역투영(back projection)이며 "다른 모든 기법은 결국 이것의 정교한 변형에 해당한다(All other techniques ... amount to sophisticated versions of the same thing)"고 단정한다(195쪽). 유한 개 투영으로 생기는 줄무늬(streak) 잡음을 제거하려면 필터링이 필요하며, "단층 재구성 기법 연구의 대부분은 다양한 필터를 탐구하는 일(the study of tomographic reconstruction techniques is very largely the investigation of various filters)"이라고 설명한다(195, 198쪽). 더 정교한 방법으로는 푸리에 변환을 이용한 역변환(필터 역투영, FBP)을 제시하고, 감마선 단층촬영과 핵자기공명영상(MRI)도 유사한 재구성 원리를 공유한다고 덧붙인다(199쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1998–1999 | 단일 1차원 검출기 배열(192쪽)을 넘어 여러 줄의 검출기를 동시에 회전시키는 다중검출기 나선형 CT(4슬라이스 MDCT)가 상용화되고, 다중 슬라이스 나선형 스캔·재구성 이론이 정립되었다. | [Hu, *Medical Physics* 26(1), 5–18 (1999)](https://doi.org/10.1118/1.598470) | 초록 확인 |
| 2006 | Candès, Romberg, Tao(2004년 프리프린트, 2006년 *IEEE Trans. Inf. Theory* 출간)가 불완전한 주파수·투영 측정에서도 신호의 희소성과 $\ell_1$ 최소화로 정확한 재구성이 가능함을 보이며 압축 센싱(Compressed Sensing)을 정립했다. 이는 투영 수가 부족하면 재구성이 나빠진다는 고전적 제약을 크게 완화해 저선량·희소뷰 CT와 고속 MRI 재구성 연구의 이론적 토대가 되었다. | [Candès, Romberg & Tao, arXiv:math/0409186](https://arxiv.org/abs/math/0409186) | 초록 확인 |
| 2011 | GE Healthcare의 Veo가 미국 FDA 510(k) 승인(K103489, 2011년 9월 9일)을 받으며 상용 완전 모델 기반 반복 재구성(MBIR)이 임상 CT에 도입되었다. 해석적 필터 역투영 대신 광학 기하와 잡음 통계를 반복 최적화로 풀어 방사선량을 크게 낮추었다. | [FDA 510(k) K103489 (openFDA API)](https://api.fda.gov/device/510k.json?search=k_number:K103489) | 원문 확인 |
| 2019 | GE의 Deep Learning Image Reconstruction(TrueFidelity, K183202, 2019년 4월 12일)과 Canon의 AiCE(K182901, 2019년 7월 5일)가 잇달아 FDA 승인을 받으며, 신경망 기반 딥러닝 CT 재구성(DLIR)이 임상 현장에 도입되었다. | [FDA 510(k) K183202 (openFDA API)](https://api.fda.gov/device/510k.json?search=k_number:K183202), [FDA 510(k) K182901 (openFDA API)](https://api.fda.gov/device/510k.json?search=k_number:K182901) | 원문 확인 |
| 2021 | Siemens Healthineers의 NAEOTOM Alpha가 FDA 510(k) 승인(K211591, 2021년 9월 30일)을 받으며 세계 최초의 임상용 광자계수 CT(PCCT)가 상용화되었다. X선 총강도만 적분하던 기존 검출기(193쪽)와 달리 반도체 검출기로 개별 광자의 수와 에너지를 직접 계수한다. | [FDA 510(k) K211591 (openFDA API)](https://api.fda.gov/device/510k.json?search=k_number:K211591) | 원문 확인 |
| 2026 | GE HealthCare의 실리콘 기반 광자계수 CT인 Photonova Spectra가 FDA 510(k) 승인(K253520, 2026년 3월 20일)을 받으며, 광자계수 CT가 단일 제조사 독점 단계를 벗어나 다수 제조사 경쟁 체제로 진입했다. | [FDA 510(k) K253520 (openFDA API)](https://api.fda.gov/device/510k.json?search=k_number:K253520) | 원문 확인 |

## 2026년 12월 현재

원서가 제시한 라돈 변환과 역투영의 수학적 구조(195–199쪽)는 여전히 CT 물리학의 기초로 남아 있다. 그러나 "모든 재구성 기법은 역투영의 변형이며 연구의 대부분은 필터 설계"라는 원서의 전제는 바뀌었다. 계산 성능 향상과 압축 센싱 이론에 힘입어 2010년대에는 통계·물리 모델을 반복 최적화하는 반복 재구성(IR/MBIR)이, 2019년 이후에는 신경망이 잡음과 해부학적 신호를 분리하는 딥러닝 재구성(DLIR)이 임상 표준으로 확산되었다.

하드웨어 역시 1차원 단일 슬라이스 스캔과 총강도 비례 전기 신호 검출기(192–193쪽)에서 다중검출기 3차원 체적 스캔을 거쳐 광자계수 CT(PCCT)로 전환되고 있다. 2021년 카드뮴 텔루라이드(CdTe) 기반 첫 상용 시스템에 이어 2026년 실리콘 기반 광자계수 CT까지 FDA 승인을 받으면서, 더 낮은 방사선량으로 초고해상도와 다중 에너지 분광 영상을 동시에 얻는 방향으로 진화하고 있다.
