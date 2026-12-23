# 12장. 오류 정정 부호 (Error-Correcting Codes)

- 원서: 12장, 77–81쪽 (1993년판)
- 상태: `진전, 기록 경신`
- 한 줄 요약: 원서가 소개한 마리너 탐사선의 `(32, 5)` 리드-뮬러 부호 계열은 2023년 모든 대칭 채널에서 섀넌 용량에 도달함이 증명되었고, 심우주 원격 측정은 터보·LDPC 부호와 267 Mbps 광통신으로 발전했다.

## 원서의 말

원서는 화성 정찰 탐사선 마리너(Mariner) 시리즈가 32단계 회색조 화소(5비트)를 지구로 전송할 때 32비트 부호어로 확장하는 `(32, 5)` 리드-뮬러(Reed-Muller) 부호를 사용했다고 설명한다(77–78쪽). 이 부호는 아다마르 행렬의 재귀 정의 $H_{n+1} = H_n \otimes H_1$에서 유도한 $M_5$의 행들로 구성되며, 임의의 두 부호어 사이 해밍 거리가 $d = 16$이므로 최대 $\lfloor(d-1)/2\rfloor = 7$개의 오류를 정정하고 15개까지 검출할 수 있다(78–80쪽).

또한 후기 마리너 임무의 전송 속도는 초당 16,000비트 이상(초당 500화소)에 달했으며, 지상국에서는 이산 고속 푸리에 변환(FFT, 32장)을 구현한 특수 목적 컴퓨터로 실시간 복호를 수행했다고 전한다(80쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1999–2011 | 국제 우주 데이터 시스템 자문위원회(CCSDS)가 심우주 원격 측정 표준(`CCSDS 131.0-B`)에 터보 부호(1999년 이후)와 저밀도 패리티 검사(LDPC) 부호(2006–2011년)를 편입해 기존 리드-뮬러·길쌈·리드-솔로몬 계열보다 섀넌 한계에 훨씬 가까운 심우주 채널 부호화를 표준화했다(2025년 4월 개정 `131.0-B-5` 유지). | [CCSDS, *TM Synchronization and Channel Coding* (131.0-B-5)](https://ccsds.org/Pubs/131x0b5.pdf) | 2차 출처 |
| 2016 | 쿠데카르(Kudekar)·쿠마르·몬델리·피스터·샤쇼을루·우르반케가 1954년 제안된 리드-뮬러 부호가 이중 추이 대칭성(doubly transitive symmetry)을 통해 이진 소거 채널(BEC)에서 최대 사후 확률(MAP) 복호로 섀넌 용량에 도달함을 증명했다(2017년 *IEEE Trans. Info. Theory* 게재). | [Kudekar et al., *Reed-Muller Codes Achieve Capacity on Erasure Channels* (arXiv:1601.04689)](https://arxiv.org/abs/1601.04689) | 초록 확인 |
| 2021–2023 | 리브스(Reeves)와 피스터(Pfister)가 모든 이진 무기억 대칭(BMS) 채널에서 리드-뮬러 부호가 용량 미만의 모든 전송률에 대해 비트 오류 확률이 0으로 수렴함을 증명했다(2023년 *IEEE Trans. Info. Theory* 채택). | [Reeves & Pfister, *Reed-Muller Codes on BMS Channels Achieve Vanishing Bit-Error Probability for All Rates Below Capacity* (arXiv:2110.14631)](https://arxiv.org/abs/2110.14631) | 초록 확인 |
| 2023 | 아베(Abbe)와 샌던(Sandon)이 재귀적 부스팅과 불 푸리에 해석을 이용해 리드-뮬러 부호가 모든 대칭 채널에서 블록 오류 확률까지 0으로 수렴하며 섀넌 용량에 도달한다는 70년 묵은 추측을 완전히 증명했다. | [Abbe & Sandon, *A proof that Reed-Muller codes achieve Shannon capacity on symmetric channels* (arXiv:2304.02509)](https://arxiv.org/abs/2304.02509) | 초록 확인 |
| 2023–2025 | NASA 프시케(Psyche) 탐사선의 심우주 광통신 실험(DSOC)이 2023년 12월 1,900만 마일 이상 거리에서 최고 267 Mbps로 초고화질 영상을 전송하고, 2024년 12월 3억 700만 마일 거리 다운링크를 달성한 뒤 2025년 9월 총 65회 교신(누적 13.6 테라비트)으로 임무를 마쳤다. 원서가 든 마리너의 16,000 bps보다 16,000배 이상 높은 속도다. | [NASA JPL, *NASA's Deep Space Communications Demo Exceeds Project Expectations* (2025-09-18)](https://www.nasa.gov/directorates/stmd/tech-demo-missions-program/deep-space-optical-communications-dsoc/nasas-deep-space-communications-demo-exceeds-project-expectations/) | 원문 확인 |

## 2026년 12월 현재

원서가 해밍 거리와 아다마르 행렬의 대표 사례로 든 리드-뮬러 부호는 단순한 초창기 우주 탐사 부호에 머물지 않고, 2016년 소거 채널 돌파와 2023년 일반 대칭 채널 증명을 거쳐 섀넌 용량에 도달하는 결정적 대수 부호임이 이론적으로 확정되었다. 다만 아베-샌던 등의 증명은 최대 사후 확률 복호 기준이므로, 모든 전송률에서 섀넌 용량에 도달하는 실용적 다항 시간 복호 알고리즘의 설계는 후속 연구 과제로 남아 있다.

심우주 통신 실무에서는 원서 시대의 `(32, 5)` 리드-뮬러 부호와 16,000 bps 전파 원격 측정에서 벗어나, CCSDS 표준 터보·LDPC 부호와 2023–2025년 프시케 DSOC로 검증된 수백 Mbps급 심우주 광통신으로 무게중심이 옮겨갔다.
