# 56장. VLSI 컴퓨터 (VLSI Computers)

- 원서: 56장, 368–373쪽 (1993년판)
- 상태: 전제 바뀜, 기록 경신
- 한 줄 요약: 원서가 설명한 알루미늄 배선, 폴리실리콘 게이트, 평면 트랜지스터는 첨단 칩에서 모두 다른 것으로 바뀌었다.

## 원서의 말

원서는 VLSI 칩을 세 층으로 설명한다. 맨 위는 알루미늄 같은 금속, 가운데는 폴리실리콘, 맨 아래는 불순물을 넣은 단결정 실리콘(확산층)이다. 층 사이에는 이산화규소($\text{SiO}_2$) 절연막이 있다(368쪽). 폴리실리콘 길이 확산층의 길을 가로지르면 트랜지스터가 되고, 이것을 모아 인버터와 NAND 게이트를 만든다(369–371쪽).

웨이퍼(칩을 찍어 내는 얇은 실리콘 판)는 폭이 몇 센티미터, 두께가 몇 밀리미터다. 여기에 사진 마스크로 빛을 쬐어 같은 회로 수백 개를 새긴다. 회로 하나는 폭이 몇 밀리미터에 불과해도 논리 부품 수천 개를 담을 수 있다(372쪽). 다 만든 웨이퍼는 회로별로 잘라 플라스틱 패키지에 붙이고 가는 전선으로 핀에 잇는다(373쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1997 | IBM이 알루미늄(368, 373쪽) 대신 구리로 배선한 칩을 양산하겠다고 발표했다. 구리는 알루미늄보다 저항이 약 40% 낮다. 이후 구리 배선은 업계 표준이 되었다. | [IBM, Copper interconnects](https://www.ibm.com/history/copper-interconnects) | 원문 확인 |
| 2002 | Intel이 지름 300mm 웨이퍼로 만든 프로세서를 출하했다고 발표했다. 200mm 웨이퍼를 쓸 때보다 프로세서 하나의 생산비가 30% 적다고 했다. 웨이퍼 폭이 원서의 "몇 센티미터"(372쪽)에서 30센티미터로 커졌다. | [Intel 발표 (2002-02-25)](https://intel.com/pressroom/archive/releases/2002/20020225manf.htm) | 원문 확인 |
| 2007 | Intel이 45nm 공정에서 게이트 절연막을 이산화규소에서 하프늄 계열 재료로, 게이트를 폴리실리콘에서 금속으로 바꾼다고 발표했다. 절연막이 너무 얇아져 전류가 새는 문제를 줄이기 위해서였다. 이산화규소와 폴리실리콘은 원서 368–370쪽에 나오는 재료다. | [Intel 발표 (2007-01)](https://www.intc.com/news-events/press-releases/detail/1065/intels-transistor-technology-breakthrough-represents) | 원문 확인 |
| 2011 | Intel이 22nm 공정에 3차원 트랜지스터(Tri-Gate, FinFET의 한 가지)를 쓴다고 발표했다. 전류가 흐르는 길을 지느러미처럼 세우고 게이트가 세 면을 감싼다. 원서의 트랜지스터는 두 길이 납작하게 겹친 구조다(369–370쪽). | [Intel 발표문 전재 (EE Journal, 2011-05)](https://eejournal.com/industry_news/20110509-01) | 원문 확인 |
| 2018–2019 | 삼성전자(2018년 10월 생산 시작)와 TSMC(2019년 10월 대량 출하 발표)가 극자외선(EUV)으로 무늬를 새기는 7nm급 공정을 내놓았다. 마스크를 써서 빛으로 무늬를 옮기는 원리(372쪽)는 같지만 빛의 파장이 훨씬 짧아졌다. | [Samsung Newsroom (2018-10-18)](https://news.samsung.com/global/samsung-electronics-starts-production-of-euv-based-7nm-lpp-process), [TSMC 발표 (2019-10-07)](https://pr.tsmc.com/english/news/2010) | 원문 확인 |
| 2022 | 삼성전자가 GAA 트랜지스터를 적용한 3nm 공정으로 초기 생산을 시작했다. 이 트랜지스터에서는 전류가 흐르는 길(채널)의 네 면을 게이트가 모두 감싼다. | [Samsung Newsroom (2022-06-30)](https://news.samsung.com/global/samsung-begins-chip-production-using-3nm-process-technology-with-gaa-architecture) | 원문 확인 |
| 2024 | Cerebras가 웨이퍼 한 장 크기의 칩 WSE-3를 발표했다. 트랜지스터는 4조 개다. 웨이퍼를 작은 회로로 자르는 단계(373쪽)를 건너뛴 칩이며, 첫 제품은 2019년에 나왔다. 같은 달 NVIDIA는 큰 칩 두 개를 이어 트랜지스터가 2,080억 개인 Blackwell GPU를 발표했다. | [Cerebras, WSE-3 (2024-03)](https://www.cerebras.ai/press-release/cerebras-announces-third-generation-wafer-scale-engine), [첫 WSE (2019-08)](https://www.cerebras.ai/press-release/cerebras-systems-unveils-the-industrys-first-trillion-transistor-chip), [NVIDIA, Blackwell (2024-03)](https://nvidianews.nvidia.com/news/nvidia-blackwell-platform-arrives-to-power-a-new-era-of-computing) | 원문 확인 |
| 2024 | ASML의 EXE:5000이 도입되기 시작했다. 렌즈의 개구수(빛을 모으는 능력)를 0.55로 높인 첫 EUV 장비로, 8nm 크기의 무늬까지 구분해 새긴다. 2026년 9월 Intel은 개구수를 높인 EUV 장비로 일부 프로세서의 일부 층을 양산하고 있다고 밝혔다. | [ASML, TWINSCAN EXE:5000](https://www.asml.com/en/products/euv-lithography-systems/twinscan-exe-5000), [Intel 발표 (2026-09-08)](https://www.intc.com/news-events/press-releases/detail/1781/intel-foundry-and-asml-collaborate-to-accelerate-industry-readiness-for-high-na-euv) | 원문 확인 (성능, 양산) |
| 2025 | Intel이 18A 공정으로 만든 첫 개인용 컴퓨터 칩을 공개했다. 전력을 칩의 뒷면에서 공급한다. 원서에서는 금속 배선이 맨 위층에만 있다(368쪽). TSMC도 4분기에 GAA 구조의 2nm급 공정 N2로 양산을 시작했다. | [Intel 발표 (2025-10-09)](https://www.intc.com/news-events/press-releases/detail/1752/intel-unveils-panther-lake-architecture-first-ai-pc), [Tom's Hardware, TSMC N2](https://tomshardware.com/tech-industry/semiconductors/tsmc-begins-quietly-volume-production-of-2nm-class-chips-first-gaa-transistor-for-tsmc-claims-up-to-15-percent-improvement-at-iso-power) | 원문 확인 (Intel), 2차 출처 (TSMC) |
| 2026 | NVIDIA가 Rubin GPU의 구조를 공개했다. 계산용 칩 두 개를 이은 제품으로 트랜지스터가 3,360억 개다. 원서의 "논리 부품 수천 개"(372쪽)와 견주어 볼 숫자다. | [NVIDIA 기술 블로그 (2026-01-05)](https://developer.nvidia.com/blog/inside-the-nvidia-rubin-platform-six-new-chips-one-ai-supercomputer/) | 원문 확인 |

## 2026년 12월 현재

실리콘 위에 빛으로 무늬를 새겨 트랜지스터 스위치를 만들고, 그것으로 논리 게이트를 짠다는 원리는 그대로다. 바뀐 것은 재료와 모양이다. 첨단 칩에서 배선은 구리로, 게이트는 금속으로, 납작한 트랜지스터는 게이트가 여러 면을 감싸는 입체 구조로 바뀌었다.

회로 하나에 담는 부품은 수천 개(372쪽)에서 수천억 개로 늘었다. 원서는 논리 부품을, 요즘 발표는 트랜지스터를 세므로 배수를 정확히 따질 수는 없다. 웨이퍼를 잘라 하나씩 포장하는 방식(373쪽)도 여전히 쓰이지만, 칩 여러 개를 이어 하나처럼 쓰거나 웨이퍼 한 장을 통째로 칩 하나로 쓰는 제품도 나왔다.
