# 49장. 섀넌의 이론 (Shannon's Theory)

- 원서: 49장, 329–334쪽 (1993년판)
- 상태: 풀림
- 한 줄 요약: 섀넌 정리가 알려 주지 않는다던 '좋은 부호를 만드는 법'은 1993년 터보 부호와 2008년 폴라 부호로 답이 나왔다.

## 원서의 말

원서는 클로드 섀넌(Claude Shannon)이 1948년에 증명한 정리를 소개한다. 전송률 $r$이 통신로의 용량보다 작으면, 부호어 길이 $n$을 늘릴수록 평균 오류 확률 $P(n)$이 0에 가까워지는 부호가 있다(332쪽). 그런데 "불행히도 이 정리는 그 이점을 살리는 부호를 어떻게 만드는지 아무런 힌트도 주지 않는다(Unfortunately, the theorem gives no hint of how to construct codes that exploit the advantage!)"고 적는다(332쪽).

증명에 쓰는 무작위 부호는 길이가 너무 길어 실제로 쓸 수 없다. 원서는 훨씬 짧은 길이로 충분할지도 모르지만 그런 부호는 다른 방법으로 찾아야 하고 앞으로 수십 년 동안 이론가의 숙제로 남을 것이라고 내다봤다(333쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1993 | 원서가 나온 해 5월에 베루(Berrou), 글라비외, 티티마지시마가 터보 부호(Turbo codes)를 발표했다. 간단한 부호 두 개를 섞어 번갈아 풀면서 답을 다듬는다. 비트 오류율 10만분의 1에서 섀넌 한계와 약 0.7 dB 차이였다. | [Berrou et al. (DOI:10.1109/ICC.1993.397441)](https://doi.org/10.1109/ICC.1993.397441), [Costello & Forney, *Channel Coding: The Road to Channel Capacity* (arXiv:cs/0611112)](https://arxiv.org/abs/cs/0611112) | 2차 출처 |
| 1996–2001 | 매케이(MacKay)와 닐(Neal)이 갤러거가 1960년대 초에 만든 LDPC(저밀도 패리티 검사) 부호를 다시 꺼냈다. 1963년 뒤로 거의 잊혔던 부호다. 2001년에는 정세영(Chung) 등이 LDPC 부호를 다듬어 이론값으로는 섀넌 한계에 0.0045 dB 차이까지 다가갔다. 길이 1,000만 비트 모의실험에서는 0.04 dB였다. | [MacKay & Neal (1996)](https://www.inference.org.uk/mackay/abstracts/mncEL.html), [MacKay (1999, DOI:10.1109/18.748992)](https://doi.org/10.1109/18.748992), [Chung et al. (DOI:10.1109/4234.905935)](https://doi.org/10.1109/4234.905935), [Costello & Forney (arXiv:cs/0611112)](https://arxiv.org/abs/cs/0611112) | 2차 출처 |
| 2008–2009 | 에르달 아리칸(Erdal Arıkan)이 폴라 부호(Polar codes)를 냈다. 통신로를 아주 좋은 것과 아주 나쁜 것으로 나누고 좋은 쪽으로만 정보를 보낸다. 대칭인 이진 입력 채널에서 섀넌 용량에 도달함을 증명했고, 만들고 푸는 계산은 $O(N \log N)$이다. | [Arıkan, *Channel polarization* (arXiv:0807.3917)](https://arxiv.org/abs/0807.3917) | 초록 확인 |
| 2010 | 폴랸스키(Polyanskiy), 푸어, 베르뒤가 부호어 길이가 정해져 있을 때의 한계를 계산하는 식을 냈다. 100비트처럼 짧은 길이에서도 잘 맞는다. 얼마나 짧아도 되느냐는 원서 333쪽의 물음에 답하는 결과다. | [Polyanskiy et al., *Channel Coding Rate in the Finite Blocklength Regime* (DOI:10.1109/TIT.2010.2043769)](https://doi.org/10.1109/TIT.2010.2043769) | 초록 확인 |
| 2012 | 쿠데카르(Kudekar), 리처드슨, 어뱅키가 LDPC 부호 여러 개를 사슬처럼 이어 붙이면 섀넌 용량에 원하는 만큼 다가갈 수 있음을 증명했다. 받은 비트의 확률을 거듭 고쳐 가는 실용적인 복호법을 그대로 쓴다. 부호 하나가 대칭인 이진 입력 채널 모두에서 통한다. | [Kudekar et al., *Spatially Coupled Ensembles Universally Achieve Capacity* (arXiv:1201.2999)](https://arxiv.org/abs/1201.2999) | 초록 확인 |
| 2017–2018 | 5G 이동통신 표준(`TS 38.212`)이 데이터에는 LDPC 부호를, 제어 신호에는 폴라 부호를 골랐다. 표준의 첫 정식판은 2018년 1월에 올라왔다. | [3GPP, *TS 38.212*](https://portal.3gpp.org/desktopmodules/Specifications/SpecificationDetails.aspx?specificationId=3214), [5G 부호 해설 (arXiv:2502.11053)](https://arxiv.org/abs/2502.11053) | 2차 출처 |
| 2019 | 구루스와미(Guruswami), 랴자노프, 예가 폴라 부호를 고쳐 길이 문제를 풀었다. 용량보다 $\delta$만큼 느리게 보낼 때 섀넌의 정리가 있다고 보장한 부호는 길이가 $1/\delta^2$에 비례하고, 이보다 크게 줄일 수는 없다. 이들의 부호는 길이가 그와 거의 같으면서 빠르게 만들고 풀 수 있다. | [Guruswami et al., *Arıkan meets Shannon* (arXiv:1911.03858)](https://arxiv.org/abs/1911.03858) | 초록 확인 |
| 2023 | 1954년에 나온 리드-멀러 부호(12장)도 대칭 채널에서 섀넌 용량에 도달한다는 증명이 나왔다. 리브스와 피스터가 비트 오류를, 아베와 샌던이 부호어 전체의 오류를 다루었다. | [Abbe & Sandon (arXiv:2304.02509)](https://arxiv.org/abs/2304.02509), [Reeves & Pfister (arXiv:2110.14631)](https://arxiv.org/abs/2110.14631) | 초록 확인 |

## 2026년 12월 현재

원서가 수십 년의 숙제라고 한 문제는 실용과 이론 양쪽에서 답이 나왔다. 터보 부호와 LDPC 부호는 섀넌 한계 바로 앞까지 갔고, 폴라 부호에서는 용량에 도달한다는 증명과 만드는 법이 함께 나왔다.

그래도 길이가 짧으면 섀넌 한계까지 가지 못한다. 2010년의 식은 길이마다 어디까지 가능한지 알려 준다. 그 값에 가까우면서 빨리 풀 수 있는 짧은 부호를 찾는 일은 따로 남아 있다.
