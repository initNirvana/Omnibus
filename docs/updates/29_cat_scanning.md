# 29장. CT 스캐닝 (CAT Scanning)

- 원서: 29장, 192–200쪽 (1993년판)
- 상태: 전제 바뀜, 진전
- 한 줄 요약: 필터 설계가 중심이던 CT 재구성에 반복 계산과 신경망이 더해졌다. 검출기는 X선 광자를 하나씩 세게 되었다.

## 원서의 말

원서는 컴퓨터 축 단층촬영(CAT)을 여러 각도에서 찍은 1차원 X선 영상으로 몸의 2차원 단면을 재구성하는 기법이라고 소개한다(192–193쪽). 검출기는 받은 X선의 세기에 비례하는 전기 신호를 만들어 디지털 컴퓨터로 보낸다(193쪽).

가장 단순한 재구성법은 역투영(back projection)이다. 찍은 값을 X선이 지나온 길을 따라 되뿌려 더하는 방법이다. 원서는 다른 기법도 모두 이것을 정교하게 만든 것이라고 말한다(195쪽). 투영이 무한히 많으면 단면을 완벽하게 재구성할 수 있지만, 실제로는 투영 수가 유한해서 어려움이 생긴다(197쪽). 그래서 필터가 필요하고, 단층 재구성 연구는 대부분 여러 필터를 연구하는 일이라고 설명한다(195, 198쪽). 더 정교한 방법으로 푸리에 변환을 쓰는 재구성을 들고, 감마선 단층촬영과 핵자기공명영상(MRI)의 계산도 이와 닮았다고 덧붙인다(199쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1998–1999 | 여러 줄의 검출기로 나선을 그리며 찍는 다중 슬라이스 CT가 제품으로 나왔고, 그 스캔과 재구성 이론이 정리되었다. 원서의 장치는 한 줄짜리 검출기로 한 단면을 찍는다(192쪽). | [Hu, *Medical Physics* 26(1), 5–18 (1999)](https://doi.org/10.1118/1.598470) | 초록 확인 |
| 2002 | Katsevich가 나선 CT 자료에서 단면을 이론상 정확하게 되살리는 공식을 냈다. 2차원 검출기로 나선을 그리며 찍을 때 쓰며, 필터를 건 뒤 역투영하는 순서로 계산한다. 197쪽이 한 단면을 놓고 말한 완벽한 재구성을 나선 촬영에서 다룬 셈이다. | [Katsevich, *SIAM J. Appl. Math.* 62(6), 2012–2026 (2002)](https://stars.library.ucf.edu/facultybib2000/3280/) | 초록 확인 |
| 2004 | Candès, Romberg, Tao가 압축 센싱의 출발점이 된 논문을 공개했다(2006년 출간). 신호에 0이 아닌 값이 적으면 일부 주파수만 재고도 높은 확률로 정확히 재구성할 수 있다. 투영 수가 유한해서 어렵다던 197쪽의 문제에 조건부로 답한 셈이다. | [Candès, Romberg & Tao, arXiv:math/0409186](https://arxiv.org/abs/math/0409186) | 초록 확인 |
| 2011 | GE의 재구성 제품 Veo가 미국 FDA의 510(k) 허가를 받았다. X선 장치와 잡음의 모형을 세우고 영상을 거듭 고쳐 가는 모델 기반 반복 재구성(MBIR) 방식이다. | [FDA 510(k) K103489 (openFDA API)](https://api.fda.gov/device/510k.json?search=k_number:K103489) | 원문 확인 (허가 사실) |
| 2019 | GE의 Deep Learning Image Reconstruction(4월)과 Canon의 AiCE(6월과 7월, 두 기종)가 FDA 허가를 받았다. 사람이 설계한 필터(198쪽) 대신 학습한 신경망을 재구성에 쓴다. | [K183202](https://api.fda.gov/device/510k.json?search=k_number:K183202), [K183046](https://api.fda.gov/device/510k.json?search=k_number:K183046), [K182901](https://api.fda.gov/device/510k.json?search=k_number:K182901) (openFDA API) | 원문 확인 (허가 사실) |
| 2021 | Siemens의 NAEOTOM Alpha가 FDA 허가를 받았다. FDA는 거의 10년 만에 나온 큰 CT 기술 개선이라고 했다. 기존 검출기(193쪽)는 X선의 총에너지를 재지만, 이 제품의 광자계수 검출기는 통과한 광자를 하나씩 잰다. | [FDA 발표문 (2021-09-30)](https://content.govdelivery.com/accounts/USFDA/bulletins/2f55574), [FDA 510(k) K211591 (openFDA API)](https://api.fda.gov/device/510k.json?search=k_number:K211591) | 원문 확인 |
| 2026 | 3월에 광자계수 CT 두 가지가 FDA 허가를 받았다. GE HealthCare의 Photonova Spectra는 실리콘 검출기를 쓰고, MARS Bioimaging의 제품은 팔만 찍는다. 2022년에 허가를 받은 삼성 뉴로로지카의 OmniTom Elite까지 더하면 이 방식의 CT로 허가받은 회사는 적어도 네 곳이다. | [FDA 510(k) K253520 (openFDA API)](https://api.fda.gov/device/510k.json?search=k_number:K253520), [FDA 510(k) K252249](https://www.accessdata.fda.gov/cdrh_docs/pdf25/K252249.pdf), [삼성전자 발표 (2022-03)](https://news.samsung.com/global/neurologica-announces-fda-510k-clearance-for-photon-counting-computed-tomography-using-omnitom-elite) | 원문 확인 (허가 사실) |

## 2026년 12월 현재

원서가 설명한 투영과 역투영의 수학(195–199쪽)은 지금도 CT의 기초다. 달라진 것은 연구가 대부분 필터를 다룬다던 대목(198쪽)이다. 이제는 물리와 잡음의 모형을 세워 반복해서 계산하거나, 신경망을 학습시켜 재구성하는 제품도 병원에서 쓸 수 있다.

압축 센싱의 정확한 재구성에는 신호가 성기다는 조건이 붙는다. 아무 환자나 몇 번만 찍는다고 완벽한 영상이 나오지는 않는다. 검출기 쪽에서는 세기를 재는 방식(193쪽)에 더해 광자를 세는 방식의 제품이 늘고 있다.
