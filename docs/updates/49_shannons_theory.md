# 49장. 섀넌의 이론 (Shannon's Theory)

- 원서: 49장, 329–334쪽 (1993년판)
- 상태: `풀림`
- 한 줄 요약: 원서가 "구체적 구성에 아무런 힌트를 주지 않으며 수십 년간 도전이 될 것"이라 한 섀넌 용량 도달 부호 문제는 1993년 터보 부호, 1990년대 후반 LDPC 재발견, 2009년 폴라 부호, 2023년 리드-뮬러 부호 증명으로 완전히 풀렸다.

## 원서의 말

원서는 잡음 채널에서 1948년 클로드 섀넌(Claude Shannon)이 증명한 채널 부호화 정리를 소개한다. 정보 전송률 $r$이 채널 용량보다 작으면 부호어 길이 $n \to \infty$에 따라 최대우도 복호의 평균 오류 확률 $P(n) \to 0$이 된다(332쪽). 그러나 원서는 "불행히도 이 정리는 그 이점을 활용하는 부호를 어떻게 구성해야 하는지에 대해서는 아무런 힌트도 주지 않는다(Unfortunately, the theorem gives no hint of how to construct codes that exploit the advantage!)"고 지적한다(332쪽).

또한 증명에 쓰이는 무작위 부호는 원하는 오류 확률 $\varepsilon$을 얻기 위한 길이 $n$이 실용적이지 않을 만큼 너무 크며, 따라서 "더 짧은 부호는 앞으로 수십 년 동안 이론가들의 독창성에 계속 도전할 다른 방법들로 찾아야 한다"고 내다봤다(333쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1993 | 원서가 출간된 해인 1993년 5월, 베루(Berrou)·글라비외·티티마지시마가 병렬 연접 길쌈 부호와 반복 연판정 복호를 결합한 **터보 부호(Turbo codes)**를 발표해 실용적 복잡도로 섀넌 한계에 0.7 dB 이내까지 접근했다(IEEE ICC 1993). | [Berrou, Glavieux & Thitimajshima, *Near Shannon limit error-correcting coding and decoding: Turbo-codes* (DOI:10.1109/ICC.1993.397441)](https://doi.org/10.1109/ICC.1993.397441) | 2차 출처 |
| 1999–2001 | 맥케이(MacKay)가 1962년 갤러거의 **LDPC(저밀도 패리티 검사) 부호**를 재발견·체계화했고(1999년 *IEEE Trans. Info. Theory*), 정세영(Chung)·포니·리처드슨·우르반케가 비정규 LDPC 부호로 이진 입력 AWGN 채널에서 섀넌 한계와 **0.0045 dB** 차이에 도달하는 설계를 선보였다(2001년 *IEEE Comm. Letters*). | [MacKay (DOI:10.1109/18.748992)](https://doi.org/10.1109/18.748992), [Chung et al. (DOI:10.1109/4234.905935)](https://doi.org/10.1109/4234.905935) | 2차 출처 |
| 2008–2009 | 에르달 아리칸(Erdal Arıkan)이 채널 분극화(channel polarization)에 기반한 **폴라 부호(Polar codes)**를 제안했다. 모든 대칭 이진 입력 무기억 채널(B-DMC)에서 낮은 복잡도($O(N \log N)$)로 섀넌 용량에 도달함이 수학적으로 증명된 최초의 명시적 부호 계열이다(2008년 arXiv; 2009년 *IEEE Trans. Info. Theory*). | [Arıkan, *Channel polarization: A method for constructing capacity-achieving codes for symmetric binary-input memoryless channels* (arXiv:0807.3917)](https://arxiv.org/abs/0807.3917) | 초록 확인 |
| 2010 | 폴랸스키(Polyanskiy)·푸어·베르뒤가 **유한 블록 길이(finite blocklength)** 영역의 채널 부호화율 상·하한과 채널 분산(dispersion)을 규명해(*IEEE Trans. Info. Theory*), 무한 극한이 아닌 짧은 부호어 길이 $n$에서 달성 가능한 전송률과 오류 확률의 한계를 정량화했다. | [Polyanskiy, Poor & Verdú, *Channel Coding Rate in the Finite Blocklength Regime* (DOI:10.1109/TIT.2010.2043769)](https://doi.org/10.1109/TIT.2010.2043769) | 2차 출처 |
| 2017–2018 | 3GPP가 5G NR 표준(`TS 38.212`)에서 데이터 채널에 **LDPC 부호**, 제어 채널에 **폴라 부호**를 채택하면서 섀넌 용량 근접·도달 부호가 전 세계 이동통신망의 실무 표준이 되었다. | [3GPP, *TS 38.212: NR; Multiplexing and channel coding*](https://portal.3gpp.org/desktopmodules/Specifications/SpecificationDetails.aspx?specificationId=3214) | 2차 출처 |
| 2023 | 리브스·피스터(비트 오류 확률)와 아베·샌던(블록 오류 확률)이 1954년에 만들어진 고전적 **리드-뮬러 부호**(12장) 역시 모든 이진 무기억 대칭 채널에서 섀넌 용량에 도달함을 증명했다. | [Abbe & Sandon (arXiv:2304.02509)](https://arxiv.org/abs/2304.02509), [Reeves & Pfister (arXiv:2110.14631)](https://arxiv.org/abs/2110.14631) | 초록 확인 |

## 2026년 12월 현재

원서가 1993년에 "앞으로 수십 년 동안 이론가들에게 도전이 될 것"이라던 섀넌 용량 도달 부호 구성 문제는 공학과 이론 양면에서 모두 해결되었다. 공학적으로는 원서 출간 직후 등장한 터보 부호와 재발견된 LDPC 부호가 섀넌 한계에 소수점 단위까지 근접하며 3G·4G·5G 이동통신과 위성·심우주 통신 표준을 지배했고, 이론적으로는 2009년 폴라 부호와 2023년 리드-뮬러 부호 증명이 명시적 구성으로 섀넌 용량에 도달함을 확립했다.

유한 블록 길이 이론(2010년) 덕분에 원서 333쪽이 물었던 "얼마나 짧은 $n$으로 충분한가"에 대한 정량적 기준도 확립되었으며, 2026년 현재 차세대(6G) 통신 부호 연구는 LDPC·폴라 기반을 유지하면서 초저지연·초단블록 영역의 복호 효율을 최적화하는 방향으로 이어지고 있다.
