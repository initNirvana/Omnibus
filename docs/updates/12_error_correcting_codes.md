# 12장. 오류 정정 부호 (Error-Correcting Codes)

- 원서: 12장, 77–81쪽 (1993년판)
- 상태: `진전, 기록 경신`
- 한 줄 요약: 매리너 탐사선이 쓴 리드-멀러 부호가 섀넌 한계에 도달한다는 증명이 2023년에 나왔다. 오래 비어 있던 668차 아다마르 행렬은 2026년에 채워졌다.

## 원서의 말

원서는 화성 탐사선 매리너(Mariner)가 화소 하나를 32단계 회색(5비트)으로 나타낸 뒤 32비트 부호어로 늘려 보냈다고 설명한다(77–78쪽). 사실상 `(32, 5)` 리드-멀러(Reed-Muller) 부호다. 이 부호는 아다마르 행렬, 곧 성분이 +1과 -1이고 서로 다른 두 행이 늘 직교하는 행렬에서 나온다. 작은 행렬을 두 배씩 키우는 식 $H_{n+1} = H_n \otimes H_1$로 $H_5$를 만들고, 1을 0으로, -1을 1로 바꾸면 $M_5$가 된다. $M_5$의 행이 부호어다. 어느 두 부호어를 골라도 해밍 거리가 $d = 16$이라 오류를 최대 $\lfloor(d-1)/2\rfloor = 7$개까지 고치고 15개까지 알아챈다(78–80쪽).

신호는 초당 16,000비트가 넘게 들어왔고 화소로는 초당 500개쯤이었다. 후기 매리너 임무에서는 이산 고속 푸리에 변환(32장)을 하는 전용 컴퓨터로 부호를 풀었다(80쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1999–2011 | 우주 데이터 통신 표준을 정하는 CCSDS가 심우주 통신 표준에 터보 부호를 넣었고, 2011년 8월에는 LDPC(저밀도 패리티 검사) 부호 9종을 더했다. 둘 다 이전 부호보다 섀넌 한계에 가깝다. 2004년에 발사된 수성 탐사선 메신저가 터보 부호를 주 통신에 쓴 첫 임무다. | [심우주 통신 부호의 역사 (Entropy, 2024)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11353454/), [CCSDS 131.0-B-5 (2023-09)](https://ccsds.org/Pubs/131x0b5.pdf) | 원문 확인 |
| 2005 | 하라가니(Kharaghani)와 타이페레자이(Tayfeh-Rezaie)가 428차 아다마르 행렬을 만들었다. 이때부터 행렬이 있는지 모르는 가장 작은 차수는 668이 되었다. 원서의 두 배 키우기로는 2의 거듭제곱 차수만 나온다. 차수가 4의 배수이면 언제나 이런 행렬이 있다는 것이 아다마르 추측이다. | [Egan 등, *Recent progress in the construction of Hadamard matrices* (arXiv:2610.27175)](https://arxiv.org/abs/2610.27175) | 2차 출처 |
| 2016 | 쿠데카르(Kudekar) 등이 리드-멀러 부호가 이진 소거 채널(비트가 뒤바뀌지 않고 지워지기만 하는 통신로)에서 섀넌 용량에 도달함을 증명했다. 부호의 대칭성만으로 증명했다. 가능성이 가장 큰 부호어를 고르는 최적 복호를 쓸 때의 결과다. | [Kudekar et al., *Reed-Muller Codes Achieve Capacity on Erasure Channels* (arXiv:1601.04689)](https://arxiv.org/abs/1601.04689) | 초록 확인 |
| 2021–2023 | 리브스(Reeves)와 피스터(Pfister)가 비트가 뒤바뀌는 채널까지 결과를 넓혔다. 이진 무기억 대칭 채널(BMS)에서 전송률이 용량보다 낮기만 하면 비트 오류 확률이 0에 가까워진다. | [Reeves & Pfister, *Reed-Muller Codes on BMS Channels* (arXiv:2110.14631)](https://arxiv.org/abs/2110.14631) | 초록 확인 |
| 2023 | 아베(Abbe)와 샌던(Sandon)이 비트뿐 아니라 부호어 전체의 오류 확률도 0에 가까워진다는 증명을 냈다. 리드-멀러 부호가 대칭 채널에서 섀넌 용량에 도달한다는 오랜 추측의 증명을 마무리한 논문이다. | [Abbe & Sandon, *A proof that Reed-Muller codes achieve Shannon capacity on symmetric channels* (arXiv:2304.02509)](https://arxiv.org/abs/2304.02509) | 초록 확인 |
| 2023–2025 | NASA 프시케(Psyche) 탐사선이 레이저 통신을 시험했다. 2023년 12월에는 1,900만 마일 넘는 거리에서 최고 267 Mbps로 영상을 보냈다. 원서가 적은 매리너의 16,000 bps보다 16,000배 넘게 빠르다. 2024년 12월에는 3억 700만 마일 거리에서도 자료를 받았다. 2025년 9월에는 65번째 교신으로 시험을 마쳤다고 발표했다(모두 13.6테라비트). | [NASA, *Deep Space Communications Demo Exceeds Project Expectations* (2025-09-18)](https://www.nasa.gov/directorates/stmd/tech-demo-missions-program/deep-space-optical-communications-dsoc/nasas-deep-space-communications-demo-exceeds-project-expectations/) | 원문 확인 |
| 2026 | 8월 12일 알푀게(Alpöge) 등 세 명이 668차를 포함해 2000 아래에서 비어 있던 12개 차수의 아다마르 행렬을 모두 공개했다. Epoch AI는 사람과 AI(Claude)가 함께 푼 문제로 분류했다. 다른 수학자들이 행렬을 직접 곱해 맞는지 확인했다. | [Egan 등 (arXiv:2610.27175)](https://arxiv.org/abs/2610.27175), [Epoch AI](https://epoch.ai/frontiermath/open-problems/hadamard) | 원문 확인 |

## 2026년 12월 현재

리드-멀러 부호는 옛 우주 탐사용 부호로 끝나지 않았다. 2016년 소거 채널, 2023년 대칭 채널에서 섀넌 용량에 도달한다는 증명이 나왔다. 하지만 용량 가까이에서도 빠르게 푸는 복호법은 아직 없다. 아베와 샌던도 이를 남은 문제 가운데 가장 큰 것으로 꼽는다.

아다마르 행렬이 있는지 모르는 가장 작은 차수는 [12월 13일 판 조사 논문](https://arxiv.org/abs/2610.27175v3) 기준으로 3452다. 10,000까지는 그런 차수가 61개 남았고 아다마르 추측은 미해결이다.

[2024년에 나온 역사 논문](https://pmc.ncbi.nlm.nih.gov/articles/PMC11353454/)은 매리너 6, 7, 9호가 64단계 회색과 `(32, 6)` 부호를 썼다고 적는다. 원서의 `(32, 5)`와 다르다.
